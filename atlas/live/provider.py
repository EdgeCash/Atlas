"""Live odds capture.

Atlas needs a source that publishes, for an upcoming game, both the number a
book opened on and the number it is quoting right now. ESPN's public
scoreboard does exactly that, and the book it quotes - DraftKings - is one of
the four that Phase 4 found ever posts an opening number at all
(`reports/opening_line_feasibility.md`). That is not a coincidence worth
relying on forever, so the provider is an interface with one implementation
rather than a hard-coded fetch.

Orientation matches the rest of Atlas: ``margin`` is home-oriented, so a home
favourite by 7 is ``+7``, and a total is a total. The NHL's puck line is its
``margin`` (a home favourite at -1.5 is ``+1.5``), and its moneyline is a
``moneyline`` row with no line: ``price`` is the home side's, ``other_price``
the away side's.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, date, datetime
from typing import Protocol

import pandas as pd

from atlas.live.books import canonical
from atlas.util import _guard_offline, get_logger, http_get, session

LOG = get_logger(__name__)

SCOREBOARD = (
    "https://site.api.espn.com/apis/site/v2/sports/football/college-football/scoreboard"
)
SCOREBOARDS = {
    "ncaaf": SCOREBOARD,
    "nfl": "https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard",
    "nhl": "https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/scoreboard",
    "nba": "https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard",
}

#: ESPN groups: 80 is all FBS. Without it the feed is mostly FCS noise.
FBS_GROUP = "80"


class OddsProvider(Protocol):
    """Anything that can report the current and opening line for a game."""

    name: str

    def fetch(self, days: list[date]) -> pd.DataFrame:  # pragma: no cover - protocol
        ...


def _to_float(value: object, *, even: float | None = None) -> float | None:
    """A number from ESPN's text. ``even`` is what "EVEN" or "PK" means here:
    +100 for a price, 0 for a pick'em spread, nothing for a score."""
    if value is None:
        return None
    text = str(value).strip().replace("+", "")
    if text.upper() in ("EVEN", "PK", "PICK"):
        return even
    if text in ("", "OFF", "off", "None", "nan"):
        return None
    try:
        return float(text)
    except ValueError:
        return None


def _line_block(block: dict | None, key: str) -> tuple[float | None, float | None]:
    """Pull (line, price) out of one of ESPN's open/close sub-blocks."""
    if not isinstance(block, dict):
        return None, None
    inner = block.get(key)
    if not isinstance(inner, dict):
        return None, None
    raw_line = inner.get("line")
    if isinstance(raw_line, str):
        raw_line = raw_line.lstrip("ou")
    return _to_float(raw_line, even=0.0), _to_float(inner.get("odds"), even=100.0)


def _season(event: dict, sport: str) -> int | None:
    """The season as Atlas numbers it: the year it starts. ESPN numbers a hockey or basketball season
    by the year it ends (2026-27 is 2027); football's start and end in the same year."""
    year = int((event.get("season") or {}).get("year") or 0) or None
    return year - 1 if year and sport in ("nhl", "nba") else year


@dataclass(frozen=True)
class EspnScoreboard:
    """ESPN's public scoreboard. No key, no quota, one book.

    The same feed serves college (``sport="ncaaf"``, FBS only), the NFL, the
    NHL and the NBA; event ids are ESPN's and unique across the four.
    """

    name: str = "espn"
    group: str = FBS_GROUP

    sport: str = "ncaaf"

    def __post_init__(self) -> None:
        if self.sport not in SCOREBOARDS:
            raise KeyError(f"unknown sport {self.sport!r}; have {sorted(SCOREBOARDS)}")
        # A frozen dataclass: the derived fields go in through the back door.
        object.__setattr__(self, "name", "espn" if self.sport == "ncaaf" else f"espn-{self.sport}")

    @property
    def url(self) -> str:
        return SCOREBOARDS[self.sport]

    def fetch(self, days: list[date]) -> pd.DataFrame:
        _guard_offline(self.url)
        sess = session()
        rows: list[dict] = []
        for day in days:
            params = {"limit": 200, "dates": day.strftime("%Y%m%d")}
            if self.sport == "ncaaf":
                params["groups"] = self.group
            payload = http_get(self.url, sess=sess, params=params, timeout=30).json()
            captured = datetime.now(UTC).replace(microsecond=0).isoformat()
            rows.extend(self._events(payload, captured))
        frame = pd.DataFrame(rows)
        # ESPN has answered one day's request with another day's board (13 December 2026: the college
        # bowl slate for each of ten dates), so the same game, book and market came back once per day
        # asked. A quote is one row per poll whatever the board repeats; the first sighting stands.
        if len(frame) and {"game_id", "book", "market"} <= set(frame.columns):
            kept = frame.drop_duplicates(subset=["game_id", "book", "market"], keep="first")
            if len(kept) < len(frame):
                LOG.warning("%s: %d quotes repeated across the %d days asked; one kept each",
                            self.name, len(frame) - len(kept), len(days))
                frame = kept.reset_index(drop=True)
        LOG.info("%s: %d quotes over %d days", self.name, len(frame), len(days))
        return frame

    def _events(self, payload: dict, captured: str) -> list[dict]:
        out = []
        for event in payload.get("events", []) or []:
            competitions = event.get("competitions") or []
            if not competitions:
                continue
            comp = competitions[0]
            teams = {c.get("homeAway"): c for c in comp.get("competitors", [])}
            home, away = teams.get("home"), teams.get("away")
            if not home or not away:
                continue

            state = comp.get("status", {}) or {}
            status = (state.get("type", {}) or {}).get("name", "")
            base = {
                "captured_at": captured,
                "game_id": int(event["id"]),
                "kickoff": event.get("date"),
                "season": _season(event, self.sport),
                "week": int((event.get("week") or {}).get("number") or 0) or None,
                "home_team": (home.get("team") or {}).get("displayName"),
                "away_team": (away.get("team") or {}).get("displayName"),
                "home_team_id": int((home.get("team") or {}).get("id") or 0) or None,
                "away_team_id": int((away.get("team") or {}).get("id") or 0) or None,
                "home_score": _to_float(home.get("score")),
                "away_score": _to_float(away.get("score")),
                "status": status,
                "completed": bool((state.get("type", {}) or {}).get("completed", False)),
                # Where the game stands when the board was read: the period and the clock on it.
                "period": int(state.get("period") or 0) or None,
                "clock": state.get("displayClock"),
                "sport": self.sport,
            }

            before = len(out)
            for odds in comp.get("odds", []) or []:
                # One name per book: the feed has spelled DraftKings two ways.
                book = canonical((odds.get("provider") or {}).get("name") or "unknown")
                spread = odds.get("pointSpread") or {}
                total = odds.get("total") or {}

                # ESPN quotes the spread from each side; the home block is the
                # home handicap, so the home-oriented margin is its negation.
                home_now, home_price = _line_block(spread.get("home"), "close")
                home_open, home_open_price = _line_block(spread.get("home"), "open")
                # The other side's price: the away side's, the under's. Its line is the same number.
                _, away_price = _line_block(spread.get("away"), "close")
                if home_now is not None or home_open is not None:
                    out.append({
                        **base, "book": book, "market": "margin",
                        "line": -home_now if home_now is not None else None,
                        "price": home_price, "other_price": away_price,
                        "open_line": -home_open if home_open is not None else None,
                        "open_price": home_open_price,
                    })

                over_now, over_price = _line_block(total.get("over"), "close")
                over_open, over_open_price = _line_block(total.get("over"), "open")
                _, under_price = _line_block(total.get("under"), "close")
                if over_now is not None or over_open is not None:
                    out.append({
                        **base, "book": book, "market": "total",
                        "line": over_now, "price": over_price, "other_price": under_price,
                        "open_line": over_open, "open_price": over_open_price,
                    })

                # The moneyline has no line; ESPN quotes it on the NHL, and on football too.
                moneyline = odds.get("moneyline") or {}
                _, ml_home = _line_block(moneyline.get("home"), "close")
                _, ml_home_open = _line_block(moneyline.get("home"), "open")
                _, ml_away = _line_block(moneyline.get("away"), "close")
                if self.sport in MONEYLINE_SPORTS and (ml_home is not None or ml_home_open is not None):
                    out.append({
                        **base, "book": book, "market": "moneyline",
                        "line": None, "price": ml_home, "other_price": ml_away,
                        "open_line": None, "open_price": ml_home_open,
                    })
            # ESPN takes a game's odds down at kickoff. Without this row a game that has started
            # would never be read again: its status, score, period and clock would stay as they
            # were when it was last quoted. A state row has no book and no market, and the poll
            # keeps it out of the snapshots and the signals (atlas/live/__main__.py).
            if len(out) == before:
                out.append({**base, "book": None, "market": None, "line": None, "price": None,
                            "other_price": None, "open_line": None, "open_price": None})
        return out


#: The sports whose moneyline is captured. Football's is left out: nothing reads it, and every
#: new stream is a row per change in the committed record.
MONEYLINE_SPORTS = frozenset({"nhl"})

PROVIDERS: dict[str, OddsProvider] = {"espn": EspnScoreboard(sport="ncaaf"), "espn-nfl": EspnScoreboard(sport="nfl"),
                                      "espn-nhl": EspnScoreboard(sport="nhl"), "espn-nba": EspnScoreboard(sport="nba")}

#: What one poll captures: every sport Atlas publishes a card for, the NHL, whose closing
#: lines are kept from opening night so its model has a market to be measured against
#: (docs/MODEL_PLAN_NHL.md, step 0), and the NBA, whose games and finals the Polymarket
#: model matches and grades by (ESPN quotes no NBA odds; its close is Polymarket's).
POLLED: tuple[str, ...] = ("espn", "espn-nfl", "espn-nhl", "espn-nba")


def get_provider(name: str = "espn") -> OddsProvider:
    if name not in PROVIDERS:
        raise KeyError(f"unknown odds provider {name!r}; have {sorted(PROVIDERS)}")
    return PROVIDERS[name]
