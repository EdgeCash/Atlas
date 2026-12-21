"""Durable, diff-friendly storage for the live tracker.

The store is a directory of CSV files under ``tracking/``, not a database
file, for three reasons: it survives a container being thrown away, it is the
thing a scheduled job can commit, and a reviewer can read a diff of it. Every
write is atomic, every table has a deterministic column order and sort key,
and floats are formatted to a fixed precision so an unchanged row produces no
diff.

Tables
------
``runs``       one append-only row per tracker invocation (Track 2)
``numbers``    Atlas's number for every scheduled game, refreshed weekly
``games``      one row per game Atlas has seen
``snapshots``  append-on-change line observations (Track 2)
``signals``    immutable opinions (Track 1)
``grades``     one row per graded signal (Track 3)
``availability`` the SEC's and the ACC's availability reports, their quarterbacks,
               captured each heavy refresh (`atlas/sources/availability.py`)
``card_grades`` each card's grade as published before kickoff: the first
               letter it showed and the last (`atlas/site/grade_record.py`)
``other_models`` FPI, Elo and SP+ for each upcoming game, as last fetched
               before kickoff (`atlas/sources/other_models.py`)
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

import pandas as pd

from atlas import config
from atlas.util import get_logger

LOG = get_logger(__name__)

#: Float precision written to disk. Lines move in quarter-points and CLV is a
#: difference of lines, so three decimals is more than enough and keeps an
#: unchanged row byte-identical between runs.
FLOAT_FORMAT = "%.3f"

SCHEMA: dict[str, list[str]] = {
    "runs": [
        "run_id", "started_at", "finished_at", "command", "provider",
        "code_version", "quotes", "snapshots_added", "signals_added",
        "grades_added", "exceptions", "alerts", "status", "detail",
    ],
    "numbers": [
        "game_id", "season", "week", "market", "prediction", "threshold",
        "model_version", "refreshed_at",
    ],
    # The model's own projection for a scheduled game, from the weekly
    # refresh: the numbers the card shows. Keyed by model version like
    # ``numbers``, so a card can always be traced to the fit that made it.
    "projections": [
        "game_id", "sport", "season", "week", "kickoff", "home_team_id", "away_team_id", "neutral_site",
        "margin_mean", "margin_sd", "total_mean", "total_sd", "total_over_shrink", "total_over_sd", "home_mean", "away_mean", "p_home",
        "total_lo", "total_hi", "top_home", "top_away", "top_p", "hfa", "pace_adj", "wind_adj", "wind_mph",
        "home_off", "home_def", "home_net", "home_sd_off", "home_sd_def", "home_rank", "home_games",
        "away_off", "away_def", "away_net", "away_sd_off", "away_sd_def", "away_rank", "away_games",
        # The NFL's expected starter and his state (points against his team's
        # offence), by the forecast's own rule. Empty for college.
        "home_qb", "home_qb_pts", "home_qb_sd", "away_qb", "away_qb_pts", "away_qb_sd",
        "teams", "model_version", "refreshed_at",
    ],
    # The NHL's numbers for each scheduled game (`atlas/models/nhl_projection.py`):
    # each side's expected regulation goals and the grid's probabilities -
    # the win, overtime, the puck line and the totals - with the expected
    # starting goalies behind them. Keyed by ESPN's event id, as ``games`` is.
    "nhl_projections": [
        "game_id", "nhl_game_id", "season", "kickoff", "home_team", "away_team", "home_b2b", "away_b2b",
        "lambda_home", "lambda_away", "home_edge", "home_mean", "away_mean", "total_mean",
        "p_home", "p_reg_home", "p_reg_away", "p_ot", "p_ot_home", "p_home_minus_1_5", "p_away_minus_1_5",
        "p_over_4.5", "p_over_5.5", "p_over_6.5", "p_over_7.5", "top",
        "off_home", "def_home", "pp_home", "pk_home", "finish_home", "goalie_home",
        "off_away", "def_away", "pp_away", "pk_away", "finish_away", "goalie_away",
        "home_goalies", "away_goalies", "model_version", "refreshed_at",
    ],
    # The model against the closing number, walk-forward over completed
    # seasons: what the grade is computed from. Replaced whole on each refresh.
    "calibration": [
        "game_id", "sport", "season", "week", "season_type", "market", "abs_edge", "claimed", "won", "kickoff",
    ],
    # Each card's grade as the site published it before kickoff: the first
    # letter a reader could have seen and the last, with the spread it was
    # graded against, Atlas's margin and Atlas's claimed probability for its
    # own side of that spread. The public grade record is made from it.
    "card_grades": [
        "sport", "game_id", "season", "week", "kickoff", "market",
        "first_letter", "first_score", "first_at",
        "letter", "score", "line", "atlas", "claimed", "home_side", "published_at",
        # The card's page, so the reader counter's views can be read by grade.
        "path",
    ],
    # Other public models' numbers for each upcoming game, for the card's
    # panel: a home margin (positive when the home side is ahead), FPI's win
    # probability where it gives one, when the source published it and when
    # Atlas fetched it. Written only before kickoff.
    "other_models": [
        "sport", "game_id", "kickoff", "model", "home_margin", "home_win_prob", "as_of", "fetched_at", "detail",
    ],
    # Every Polymarket quote on the games Atlas projects (atlas/polymarket/source.py):
    # one row per contract per observed price, in the clear, with when it was
    # first and last seen. The point-in-time archive of the market, and the
    # close every position is graded against.
    "polymarket_quotes": [
        "captured_at", "last_seen_at", "sport", "game_id", "event_id", "event_slug", "game_start", "away", "home",
        "market_id", "market_slug", "token_id", "market", "side", "long", "line", "bid", "ask", "mid", "last", "spread",
        "liquidity", "fee_rate", "accepting", "min_size", "tick",
    ],
    "polymarket_props": [
        "captured_at", "last_seen_at", "sport", "game_id", "event_id", "event_slug", "game_start", "away", "home",
        "player", "team_side", "stat", "market_id", "market_slug", "token_id", "side", "long", "line", "bid", "ask",
        "mid", "last", "spread", "liquidity", "fee_rate", "accepting", "p_atlas", "atlas_mean", "status",
    ],
    # ESPN's NBA injury report, every run (atlas/sources/nba_availability.py): one row per player, report
    # time and status, captured_at the first run that saw it.
    "nba_availability": [
        "captured_at", "reported_at", "team_id", "team", "team_abbr", "player_id", "player", "position", "status",
        "fantasy", "injury", "return_date", "note",
    ],
    "nfl_availability": [
        "captured_at", "reported_at", "team_id", "team", "team_abbr", "player_id", "player", "position", "status",
        "fantasy", "injury", "return_date", "note",
    ],
    "nhl_availability": [
        "captured_at", "reported_at", "team_id", "team", "team_abbr", "player_id", "player", "position", "status",
        "fantasy", "injury", "return_date", "note",
    ],
    # The favorites rule (atlas/polymarket/favorites.py): a paper position on each contract the first time
    # its ask reaches each threshold, graded by the venue's settlement. A rule on public prices, in the clear.
    "favorites": [
        "formed_at", "threshold", "phase", "minutes_in", "sport", "game_id", "event_id", "event_slug", "game_start",
        "label", "market", "side", "long", "line", "market_id", "market_slug", "token_id", "ask", "bid", "spread",
        "fee_rate", "fee", "cost", "payout", "won", "profit", "graded_at",
        # Where the game stood when the position was taken, and whether that was its final period.
        "period", "clock", "late",
    ],
    # The finish-line rule (atlas/polymarket/finish.py): a paper position on the decided side of a finished
    # game before the venue settles it, graded by the settlement. A rule on public prices, in the clear.
    "finish": [
        "formed_at", "sport", "game_id", "event_id", "event_slug", "game_start", "label", "side", "long",
        "market_slug", "token_id", "ask", "bid", "spread", "ask_shares", "fee_rate", "fee", "cost", "decided",
        "period", "score", "finished_at", "minutes_after_finish", "payout", "won", "profit", "settled_at",
        "minutes_to_settle",
    ],
    # The gold and silver 15-minute rule in practice (atlas/polymarket/metals.py): a paper position on the side a
    # window's last minutes have all but decided, at each model threshold it reached, graded by the settlement.
    "metals": [
        "formed_at", "metal", "event_slug", "market_slug", "window_start", "window_end", "seconds_left",
        "price_to_beat", "spot", "sigma", "p_side", "threshold", "side", "long", "ask", "bid", "fee_rate", "fee",
        "cost", "edge", "shares_at_ask", "shares_under_cap", "fillable", "tick", "payout", "won", "profit",
        "settled_at",
    ],
    "prop_record": [
        "token_id", "game_id", "kickoff", "sport", "player", "stat", "line", "p_atlas", "p_close", "value", "played",
        "won", "graded_at",
    ],
    # The conferences' availability reports, quarterbacks only (atlas/sources/availability.py).
    "availability": [
        "captured_at", "conference", "report_id", "publish_date", "posted_time", "time_zone", "report_type",
        "team", "opponent", "number", "player", "status", "exempt",
    ],
    "games": [
        "game_id", "season", "week", "kickoff", "home_team", "away_team",
        "home_team_id", "away_team_id", "status", "completed",
        "home_score", "away_score", "first_seen_at", "updated_at",
        # The scoreboard the game came from: ncaaf, nfl or nhl. Empty on rows
        # captured before the NHL was polled (30 September 2026), all football.
        "sport",
        # Where the game stood at the last poll: the period and the clock (from 23 October 2026).
        "period", "clock",
    ],
    "snapshots": [
        "captured_at", "game_id", "book", "market", "line", "price",
        "open_line", "open_price", "status", "last_seen_at",
        # The other side's price (away, under); ``price`` is the home side's and the over's.
        "other_price",
    ],
    "signals": [
        "signal_id", "created_at", "run_id", "game_id", "season", "week", "market", "book",
        "open_line", "entry_line", "entry_price", "atlas_number", "disagreement",
        "direction", "selection", "model_version",
        # Which side ``entry_price`` is the price of. Empty on signals formed
        # before both prices were captured: theirs was always the home side's
        # or the over's, whichever way the signal ran.
        "entry_price_side",
    ],
    "grades": [
        "signal_id", "graded_at", "close_line", "clv_points", "result",
        "clv_from_open", "result_from_open", "total_move", "pre_signal_move",
        "execution_flagged",
        # CLV in probability (atlas/live/probability.py): the side's vig-free
        # chance of winning at the entry line, as the entry market and the
        # closing market each priced it, and the difference.
        # prob_assumed: a price at either end was read against the standard
        # -110 / -110 market because the book's own was not captured.
        "entry_prob", "close_prob", "clv_prob", "prob_assumed",
    ],
    # The outcome distribution the probability grade reads: each sport and
    # market's sd and, for the margin, its key-number factors. Written by the
    # weekly refresh from the fitted models, read by the hourly poll.
    "market_shape": ["sport", "market", "sigma", "point", "factor"],
}

#: The columns that identify a row. A second write with the same key updates
#: the row rather than duplicating it.
KEYS: dict[str, list[str]] = {
    "runs": ["run_id"],
    # Keyed by model version and refresh too, so neither a refit nor a
    # refresh overwrites the number a past signal was formed from. The
    # version names the model, not the games it learned from: new results
    # change every prediction under the same version, and on 27 September
    # 2026 a refresh keyed without the time rewrote 31 published signals'
    # numbers. The refresh keeps a superseded row only when a signal was
    # formed from it (`atlas.live.reproduce.keep_history`).
    "numbers": ["game_id", "market", "model_version", "refreshed_at"],
    "projections": ["sport", "game_id", "model_version"],
    "nhl_projections": ["game_id", "model_version"],
    "calibration": ["sport", "game_id", "market"],
    "card_grades": ["sport", "game_id"],
    "other_models": ["sport", "game_id", "model"],
    # One row per observed price per contract, as the snapshots are.
    "polymarket_quotes": ["token_id", "captured_at"],
    "polymarket_props": ["token_id", "captured_at"],
    "prop_record": ["token_id"],
    "favorites": ["token_id", "threshold"],
    "finish": ["token_id"],
    "metals": ["market_slug", "side", "threshold"],
    "nba_availability": ["player_id", "reported_at", "status"],
    "nfl_availability": ["player_id", "reported_at", "status"],
    "nhl_availability": ["player_id", "reported_at", "status"],
    # One row per report and player: a report re-read keeps its first capture's rows current.
    "availability": ["conference", "report_id", "team", "player"],
    "games": ["game_id"],
    # One row per observed change. captured_at is when a quote was first
    # seen and is never rewritten; later sightings move last_seen_at.
    "snapshots": ["game_id", "book", "market", "captured_at"],
    "signals": ["signal_id"],
    "grades": ["signal_id"],
    "market_shape": ["sport", "market", "point"],
}

SORT: dict[str, list[str]] = {
    "runs": ["started_at", "run_id"],
    "numbers": ["season", "week", "game_id", "market", "model_version", "refreshed_at"],
    "projections": ["sport", "season", "week", "game_id", "model_version"],
    "nhl_projections": ["kickoff", "game_id", "model_version"],
    "calibration": ["sport", "season", "week", "game_id", "market"],
    "card_grades": ["sport", "season", "week", "game_id"],
    "other_models": ["sport", "kickoff", "game_id", "model"],
    "polymarket_quotes": ["sport", "game_start", "event_id", "market", "line", "side", "captured_at"],
    "polymarket_props": ["sport", "game_start", "event_id", "player", "stat", "line", "side", "captured_at"],
    "prop_record": ["kickoff", "game_id", "player", "stat"],
    "favorites": ["game_start", "sport", "event_id", "market", "line", "side", "threshold"],
    "finish": ["formed_at", "token_id"],
    "metals": ["window_end", "metal", "side", "threshold"],
    "nba_availability": ["reported_at", "team", "player"],
    "nfl_availability": ["reported_at", "team", "player"],
    "nhl_availability": ["reported_at", "team", "player"],
    "availability": ["publish_date", "conference", "report_id", "team", "player"],
    "games": ["kickoff", "game_id"],
    "snapshots": ["game_id", "market", "book", "captured_at"],
    "signals": ["created_at", "game_id", "market", "book"],
    "grades": ["graded_at", "signal_id"],
    "market_shape": ["sport", "market", "point"],
}


#: A snapshot's stream, and what has to change in it to earn a new row.
SNAPSHOT_STREAM = ["game_id", "book", "market"]
SNAPSHOT_QUOTE = ["line", "price", "other_price"]


def _same(a, b) -> bool:
    a, b = pd.to_numeric(a, errors="coerce"), pd.to_numeric(b, errors="coerce")
    return bool(pd.isna(a) and pd.isna(b)) or bool(a == b)


def changes(existing: pd.DataFrame, incoming: pd.DataFrame) -> tuple[pd.DataFrame, int]:
    """Fold observations into a snapshot history, oldest first; append-on-change.

    Returns the new history and how many rows were appended.
    """
    history = existing.reset_index(drop=True).copy() if len(existing) else \
        pd.DataFrame(columns=incoming.columns)
    stream = lambda f: f[SNAPSHOT_STREAM].astype(str).agg("|".join, axis=1)  # noqa: E731
    when = pd.to_datetime(history["captured_at"], utc=True, errors="coerce")
    ordered = history.assign(_k=stream(history) if len(history) else [], _t=when)
    ordered = ordered.sort_values("_t", kind="stable").drop_duplicates("_k", keep="last")
    # The latest row per stream: a stored row, or one appended by this call.
    latest: dict[str, dict] = {}
    stored: dict[str, int] = dict(zip(ordered["_k"], ordered.index, strict=True))
    for key, at in stored.items():
        latest[key] = history.loc[at].to_dict()

    obs = incoming.assign(_t=pd.to_datetime(incoming["captured_at"], utc=True, errors="coerce"))
    obs = obs.sort_values("_t", kind="stable").drop(columns="_t")
    appended: list[dict] = []
    for key, row in zip(stream(obs), obs.to_dict("records"), strict=True):
        held = latest.get(key)
        if held is not None and all(_same(held.get(c), row.get(c)) for c in SNAPSHOT_QUOTE):
            for c in ("last_seen_at", "status"):
                held[c] = row.get(c)
                if key in stored:
                    history.at[stored[key], c] = row.get(c)
            continue
        new = dict(row)
        appended.append(new)
        latest[key] = new
        stored.pop(key, None)
    if appended:
        new = pd.DataFrame(appended).reindex(columns=history.columns)
        history = new if history.empty else pd.concat([history, new], ignore_index=True)
    history = history.drop_duplicates(subset=KEYS["snapshots"], keep="first")
    return history, len(appended)


#: Tables kept as a live file and an archive. The live file, tracking/<table>.csv,
#: holds the rows a run still needs - the contracts the venue is quoting, the
#: games waiting on a box score - and `Store.retire` moves the rest into
#: tracking/<table>/<date>.csv by the column named here, the start of the game
#: the row belongs to, where they are added to and never otherwise rewritten.
#: `Store.history` reads both. GitHub refuses any file over 100 MB: the props
#: table reached it on 31 October 2026, eight days after it was opened, and every
#: poll's push was rejected until its graded rows had somewhere else to go.
ARCHIVE: dict[str, str] = {"polymarket_props": "game_start"}


def tracking_dir() -> Path:
    """Where the committed tracking tables live.

    Honours ``ATLAS_TRACKING_DIR`` so a test never writes into the repo's own
    record.
    """
    override = os.environ.get("ATLAS_TRACKING_DIR")
    if override:
        return Path(override).resolve()
    return config.paths().root / "tracking"


@dataclass(frozen=True)
class Store:
    root: Path

    @classmethod
    def open(cls, root: Path | None = None) -> Store:
        path = Path(root) if root is not None else tracking_dir()
        path.mkdir(parents=True, exist_ok=True)
        return cls(path)

    def path(self, table: str, part: str | None = None) -> Path:
        """The table's live file, or the archive file named ``part`` (`ARCHIVE`)."""
        if table not in SCHEMA:
            raise KeyError(f"unknown table: {table}")
        if part is not None:
            return self.root / table / part
        return self.root / f"{table}.csv"

    def parts(self, table: str) -> list[str]:
        """The archive files the table has here, oldest first."""
        where = self.root / table
        return sorted(p.name for p in where.glob("*.csv")) if where.is_dir() else []

    def read(self, table: str, part: str | None = None) -> pd.DataFrame:
        path = self.path(table, part)
        if not path.exists():
            return pd.DataFrame(columns=SCHEMA[table])
        frame = pd.read_csv(path)
        for column in SCHEMA[table]:
            if column not in frame.columns:
                frame[column] = pd.NA
        return frame[SCHEMA[table]]

    def history(self, table: str) -> pd.DataFrame:
        """The whole table: the archive's rows, oldest file first, then the live file's."""
        frames = [self.read(table, part) for part in self.parts(table)]
        frames = [f for f in [*frames, self.read(table)] if len(f)]
        return pd.concat(frames, ignore_index=True) if frames else self.read(table)

    def write(self, table: str, frame: pd.DataFrame, part: str | None = None) -> Path:
        """Atomic, deterministic write. Never called with a partial table (or a partial archive file)."""
        columns = SCHEMA[table]
        out = frame.reindex(columns=columns)
        sort = [c for c in SORT[table] if c in out.columns]
        out = out.sort_values(sort, kind="stable").reset_index(drop=True)

        path = self.path(table, part)
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(".csv.tmp")
        out.to_csv(tmp, index=False, float_format=FLOAT_FORMAT, lineterminator="\n")
        os.replace(tmp, path)
        return path

    def retire(self, table: str, rows: pd.DataFrame) -> int:
        """Move ``rows`` of the live table (matched by the table's keys) into its archive, each under
        the date of its `ARCHIVE` column. Returns the rows moved. A row the archive already holds (two
        overlapping runs retired it, or the branch merge brought it back) is moved again and lands once.
        """
        by = ARCHIVE[table]
        live = self.read(table)
        if rows is None or rows.empty or live.empty:
            return 0
        keys = KEYS[table]
        marked = set(map(tuple, rows[keys].astype(str).to_numpy()))
        leaving = pd.Series([tuple(r) in marked for r in live[keys].astype(str).to_numpy()], index=live.index)
        going = live[leaving]
        if going.empty:
            return 0
        when = pd.to_datetime(going[by], utc=True, errors="coerce")
        for day, batch in going.groupby(when.dt.strftime("%Y-%m-%d").fillna("undated")):
            part = f"{day}.csv"
            held = self.read(table, part)
            combined = batch if held.empty else pd.concat([held, batch], ignore_index=True)
            self.write(table, combined.drop_duplicates(subset=keys, keep="last"), part=part)
        self.write(table, live[~leaving])
        LOG.info("%s: %d rows retired to the archive, %d live", table, len(going), int((~leaving).sum()))
        return int(len(going))

    def upsert(self, table: str, rows: pd.DataFrame) -> int:
        """Insert new rows and update existing ones. Returns the rows added."""
        if rows is None or rows.empty:
            return 0
        keys = KEYS[table]
        existing = self.read(table)
        incoming = rows.reindex(columns=SCHEMA[table])

        # Concatenating onto an empty frame upcasts every float column to
        # object, which defeats float_format and writes 17 digits of noise.
        combined = incoming if existing.empty else pd.concat(
            [existing, incoming], ignore_index=True
        )
        # Last write wins, which is what an updated score or status means.
        combined = combined.drop_duplicates(subset=keys, keep="last")
        added = len(combined) - len(existing)
        self.write(table, combined)
        LOG.info("%s: %d rows in, %d new, %d total", table, len(incoming), added, len(combined))
        return added

    def append_on_change(self, table: str, rows: pd.DataFrame) -> int:
        """Append a quote only when it differs from the latest one stored.

        An unchanged quote moves the stored row's ``last_seen_at`` and status
        and nothing else. Keying on the quote itself and letting the last
        write win would rewrite ``captured_at`` on every sighting: the closing
        line, seen again after kickoff, would be stamped post-kickoff and the
        grader would fall back to an earlier line; and a line that went
        A -> B -> A would lose the return to A altogether.
        """
        if rows.empty:
            return 0
        existing = self.read(table)
        incoming = rows.reindex(columns=SCHEMA[table])
        combined, added = changes(existing, incoming)
        self.write(table, combined)
        LOG.info("%s: %d rows in, %d changed, %d total", table, len(incoming), added, len(combined))
        return added

    def append_new_only(self, table: str, rows: pd.DataFrame) -> int:
        """Insert rows whose key is not present. Existing rows are untouched.

        Signals use this: an opinion, once stated, is never revised. Rewriting
        one after seeing where the line went is the single easiest way to turn
        this system into a fiction, so the store refuses to do it.
        """
        if rows is None or rows.empty:
            return 0
        keys = KEYS[table]
        existing = self.read(table)
        # A key stated twice in one batch is one row: the first. The table's identity holds against
        # the batch as well as against what is stored.
        incoming = rows.reindex(columns=SCHEMA[table]).drop_duplicates(subset=keys, keep="first")
        if not existing.empty:
            seen = set(map(tuple, existing[keys].astype(str).to_numpy()))
            mask = [tuple(r) not in seen for r in incoming[keys].astype(str).to_numpy()]
            incoming = incoming[mask]
        if incoming.empty:
            return 0
        combined = incoming if existing.empty else pd.concat(
            [existing, incoming], ignore_index=True
        )
        self.write(table, combined)
        LOG.info("%s: %d new rows appended", table, len(incoming))
        return len(incoming)
