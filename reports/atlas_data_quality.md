# Atlas Data Quality

*Generated 2026-12-20 17:39 UTC by `python -m atlas.live check`. Regenerated on every
tracker run against the live record in `tracking/`.*

---

## Verdict

**620 blocking exception(s). The record is not clean and the scorecard should not be read until they are resolved.**

| | |
|---|---|
| Signals checked | 1,744 |
| Grades checked | 1,124 |
| Checks run | 19 |
| Blocking exceptions | 620 |
| Warnings | 0 |

---

## Every check, whether or not it fired

A clean bill needs proof that the checks ran, not just an absence of
complaints. Every check is listed here on every run.

| Check | Severity | Scope | Rows checked | Exceptions | Clean |
|---|---|---|---|---|---|
| game exists | blocking | signals | 1,744 | 0 | yes |
| market exists | blocking | signals | 1,744 | 0 | yes |
| opening line exists | warning | signals | 1,744 | 0 | yes |
| entry line exists | blocking | signals | 1,744 | 0 | yes |
| line history exists | blocking | signals | 1,744 | 0 | yes |
| closing line exists | warning | signals | 1,744 | 0 | yes |
| entry line in range | blocking | signals | 1,744 | 0 | yes |
| opening line in range | warning | signals | 1,744 | 0 | yes |
| entry price in range | warning | signals | 1,744 | 0 | yes |
| disagreement is consistent | blocking | signals | 1,744 | 0 | yes |
| signal is an opinion | blocking | signals | 1,744 | 0 | yes |
| signal id is unique | blocking | signals | 1,744 | 620 | no |
| model version recorded | warning | signals | 1,744 | 0 | yes |
| grade references a signal | blocking | grades | 1,124 | 0 | yes |
| clv is consistent | blocking | grades | 1,124 | 0 | yes |
| result matches clv | blocking | grades | 1,124 | 0 | yes |
| one grade per signal | blocking | grades | 1,124 | 0 | yes |
| probabilities in range | blocking | grades | 1,124 | 0 | yes |
| clv_prob is consistent | blocking | grades | 1,124 | 0 | yes |

### What each severity means

**`blocking`** — the row is not evidence. It must not reach the scorecard, and
a blocking exception outranks the kill criteria: the dashboard reports
`SUSPECT` rather than a status derived from a record it cannot trust.

**`warning`** — the row is usable and something is off. An opening line that
never arrived, for instance, costs the comparison with the historical study
but not the CLV grade, which is taken from the entry line.

---

## Exceptions

| Severity | Check | Signal | Detail |
|---|---|---|---|
| blocking | signal id is unique | 10b383b8-58f0-5ed9-98af-a22bb68223f1 | duplicate signal id |
| blocking | signal id is unique | 10b383b8-58f0-5ed9-98af-a22bb68223f1 | duplicate signal id |
| blocking | signal id is unique | 10b383b8-58f0-5ed9-98af-a22bb68223f1 | duplicate signal id |
| blocking | signal id is unique | 10b383b8-58f0-5ed9-98af-a22bb68223f1 | duplicate signal id |
| blocking | signal id is unique | 10b383b8-58f0-5ed9-98af-a22bb68223f1 | duplicate signal id |
| blocking | signal id is unique | 10b383b8-58f0-5ed9-98af-a22bb68223f1 | duplicate signal id |
| blocking | signal id is unique | 10b383b8-58f0-5ed9-98af-a22bb68223f1 | duplicate signal id |
| blocking | signal id is unique | 10b383b8-58f0-5ed9-98af-a22bb68223f1 | duplicate signal id |
| blocking | signal id is unique | 10b383b8-58f0-5ed9-98af-a22bb68223f1 | duplicate signal id |
| blocking | signal id is unique | 10b383b8-58f0-5ed9-98af-a22bb68223f1 | duplicate signal id |
| blocking | signal id is unique | 79a4e50d-eb63-50ba-a517-0ae6cd7fb5cd | duplicate signal id |
| blocking | signal id is unique | 79a4e50d-eb63-50ba-a517-0ae6cd7fb5cd | duplicate signal id |
| blocking | signal id is unique | 79a4e50d-eb63-50ba-a517-0ae6cd7fb5cd | duplicate signal id |
| blocking | signal id is unique | 79a4e50d-eb63-50ba-a517-0ae6cd7fb5cd | duplicate signal id |
| blocking | signal id is unique | 79a4e50d-eb63-50ba-a517-0ae6cd7fb5cd | duplicate signal id |
| blocking | signal id is unique | 79a4e50d-eb63-50ba-a517-0ae6cd7fb5cd | duplicate signal id |
| blocking | signal id is unique | 79a4e50d-eb63-50ba-a517-0ae6cd7fb5cd | duplicate signal id |
| blocking | signal id is unique | 79a4e50d-eb63-50ba-a517-0ae6cd7fb5cd | duplicate signal id |
| blocking | signal id is unique | 79a4e50d-eb63-50ba-a517-0ae6cd7fb5cd | duplicate signal id |
| blocking | signal id is unique | 79a4e50d-eb63-50ba-a517-0ae6cd7fb5cd | duplicate signal id |
| blocking | signal id is unique | 2fda72ec-05d9-5ced-8098-483a7c43b9de | duplicate signal id |
| blocking | signal id is unique | 2fda72ec-05d9-5ced-8098-483a7c43b9de | duplicate signal id |
| blocking | signal id is unique | 2fda72ec-05d9-5ced-8098-483a7c43b9de | duplicate signal id |
| blocking | signal id is unique | 2fda72ec-05d9-5ced-8098-483a7c43b9de | duplicate signal id |
| blocking | signal id is unique | 2fda72ec-05d9-5ced-8098-483a7c43b9de | duplicate signal id |
| blocking | signal id is unique | 2fda72ec-05d9-5ced-8098-483a7c43b9de | duplicate signal id |
| blocking | signal id is unique | 2fda72ec-05d9-5ced-8098-483a7c43b9de | duplicate signal id |
| blocking | signal id is unique | 2fda72ec-05d9-5ced-8098-483a7c43b9de | duplicate signal id |
| blocking | signal id is unique | 2fda72ec-05d9-5ced-8098-483a7c43b9de | duplicate signal id |
| blocking | signal id is unique | 2fda72ec-05d9-5ced-8098-483a7c43b9de | duplicate signal id |
| blocking | signal id is unique | 45528e28-9e9a-51c5-b162-1b4f71a1a34a | duplicate signal id |
| blocking | signal id is unique | 45528e28-9e9a-51c5-b162-1b4f71a1a34a | duplicate signal id |
| blocking | signal id is unique | 45528e28-9e9a-51c5-b162-1b4f71a1a34a | duplicate signal id |
| blocking | signal id is unique | 45528e28-9e9a-51c5-b162-1b4f71a1a34a | duplicate signal id |
| blocking | signal id is unique | 45528e28-9e9a-51c5-b162-1b4f71a1a34a | duplicate signal id |
| blocking | signal id is unique | 45528e28-9e9a-51c5-b162-1b4f71a1a34a | duplicate signal id |
| blocking | signal id is unique | 45528e28-9e9a-51c5-b162-1b4f71a1a34a | duplicate signal id |
| blocking | signal id is unique | 45528e28-9e9a-51c5-b162-1b4f71a1a34a | duplicate signal id |
| blocking | signal id is unique | 45528e28-9e9a-51c5-b162-1b4f71a1a34a | duplicate signal id |
| blocking | signal id is unique | 45528e28-9e9a-51c5-b162-1b4f71a1a34a | duplicate signal id |
| blocking | signal id is unique | 59960c9b-6867-59aa-a80e-fd4c289f4a14 | duplicate signal id |
| blocking | signal id is unique | 59960c9b-6867-59aa-a80e-fd4c289f4a14 | duplicate signal id |
| blocking | signal id is unique | 59960c9b-6867-59aa-a80e-fd4c289f4a14 | duplicate signal id |
| blocking | signal id is unique | 59960c9b-6867-59aa-a80e-fd4c289f4a14 | duplicate signal id |
| blocking | signal id is unique | 59960c9b-6867-59aa-a80e-fd4c289f4a14 | duplicate signal id |
| blocking | signal id is unique | 59960c9b-6867-59aa-a80e-fd4c289f4a14 | duplicate signal id |
| blocking | signal id is unique | 59960c9b-6867-59aa-a80e-fd4c289f4a14 | duplicate signal id |
| blocking | signal id is unique | 59960c9b-6867-59aa-a80e-fd4c289f4a14 | duplicate signal id |
| blocking | signal id is unique | 59960c9b-6867-59aa-a80e-fd4c289f4a14 | duplicate signal id |
| blocking | signal id is unique | 59960c9b-6867-59aa-a80e-fd4c289f4a14 | duplicate signal id |
| blocking | signal id is unique | 65c2ca47-69c0-5671-a5ea-dbc3a26fcc29 | duplicate signal id |
| blocking | signal id is unique | 65c2ca47-69c0-5671-a5ea-dbc3a26fcc29 | duplicate signal id |
| blocking | signal id is unique | 65c2ca47-69c0-5671-a5ea-dbc3a26fcc29 | duplicate signal id |
| blocking | signal id is unique | 65c2ca47-69c0-5671-a5ea-dbc3a26fcc29 | duplicate signal id |
| blocking | signal id is unique | 65c2ca47-69c0-5671-a5ea-dbc3a26fcc29 | duplicate signal id |
| blocking | signal id is unique | 65c2ca47-69c0-5671-a5ea-dbc3a26fcc29 | duplicate signal id |
| blocking | signal id is unique | 65c2ca47-69c0-5671-a5ea-dbc3a26fcc29 | duplicate signal id |
| blocking | signal id is unique | 65c2ca47-69c0-5671-a5ea-dbc3a26fcc29 | duplicate signal id |
| blocking | signal id is unique | 65c2ca47-69c0-5671-a5ea-dbc3a26fcc29 | duplicate signal id |
| blocking | signal id is unique | 65c2ca47-69c0-5671-a5ea-dbc3a26fcc29 | duplicate signal id |
| blocking | signal id is unique | 13726472-4419-5860-a6ad-ffc5355cbb2f | duplicate signal id |
| blocking | signal id is unique | 13726472-4419-5860-a6ad-ffc5355cbb2f | duplicate signal id |
| blocking | signal id is unique | 13726472-4419-5860-a6ad-ffc5355cbb2f | duplicate signal id |
| blocking | signal id is unique | 13726472-4419-5860-a6ad-ffc5355cbb2f | duplicate signal id |
| blocking | signal id is unique | 13726472-4419-5860-a6ad-ffc5355cbb2f | duplicate signal id |
| blocking | signal id is unique | 13726472-4419-5860-a6ad-ffc5355cbb2f | duplicate signal id |
| blocking | signal id is unique | 13726472-4419-5860-a6ad-ffc5355cbb2f | duplicate signal id |
| blocking | signal id is unique | 13726472-4419-5860-a6ad-ffc5355cbb2f | duplicate signal id |
| blocking | signal id is unique | 13726472-4419-5860-a6ad-ffc5355cbb2f | duplicate signal id |
| blocking | signal id is unique | 13726472-4419-5860-a6ad-ffc5355cbb2f | duplicate signal id |
| blocking | signal id is unique | de6ed44a-1842-5eac-9aa5-9074baff94f5 | duplicate signal id |
| blocking | signal id is unique | de6ed44a-1842-5eac-9aa5-9074baff94f5 | duplicate signal id |
| blocking | signal id is unique | de6ed44a-1842-5eac-9aa5-9074baff94f5 | duplicate signal id |
| blocking | signal id is unique | de6ed44a-1842-5eac-9aa5-9074baff94f5 | duplicate signal id |
| blocking | signal id is unique | de6ed44a-1842-5eac-9aa5-9074baff94f5 | duplicate signal id |
| blocking | signal id is unique | de6ed44a-1842-5eac-9aa5-9074baff94f5 | duplicate signal id |
| blocking | signal id is unique | de6ed44a-1842-5eac-9aa5-9074baff94f5 | duplicate signal id |
| blocking | signal id is unique | de6ed44a-1842-5eac-9aa5-9074baff94f5 | duplicate signal id |
| blocking | signal id is unique | de6ed44a-1842-5eac-9aa5-9074baff94f5 | duplicate signal id |
| blocking | signal id is unique | de6ed44a-1842-5eac-9aa5-9074baff94f5 | duplicate signal id |
| blocking | signal id is unique | 20751a65-a6b5-5a99-9f0b-f86faba409d9 | duplicate signal id |
| blocking | signal id is unique | 20751a65-a6b5-5a99-9f0b-f86faba409d9 | duplicate signal id |
| blocking | signal id is unique | 20751a65-a6b5-5a99-9f0b-f86faba409d9 | duplicate signal id |
| blocking | signal id is unique | 20751a65-a6b5-5a99-9f0b-f86faba409d9 | duplicate signal id |
| blocking | signal id is unique | 20751a65-a6b5-5a99-9f0b-f86faba409d9 | duplicate signal id |
| blocking | signal id is unique | 20751a65-a6b5-5a99-9f0b-f86faba409d9 | duplicate signal id |
| blocking | signal id is unique | 20751a65-a6b5-5a99-9f0b-f86faba409d9 | duplicate signal id |
| blocking | signal id is unique | 20751a65-a6b5-5a99-9f0b-f86faba409d9 | duplicate signal id |
| blocking | signal id is unique | 20751a65-a6b5-5a99-9f0b-f86faba409d9 | duplicate signal id |
| blocking | signal id is unique | 20751a65-a6b5-5a99-9f0b-f86faba409d9 | duplicate signal id |
| blocking | signal id is unique | 183c9c35-8bbb-50f7-8056-25279070aa01 | duplicate signal id |
| blocking | signal id is unique | 183c9c35-8bbb-50f7-8056-25279070aa01 | duplicate signal id |
| blocking | signal id is unique | 183c9c35-8bbb-50f7-8056-25279070aa01 | duplicate signal id |
| blocking | signal id is unique | 183c9c35-8bbb-50f7-8056-25279070aa01 | duplicate signal id |
| blocking | signal id is unique | 183c9c35-8bbb-50f7-8056-25279070aa01 | duplicate signal id |
| blocking | signal id is unique | 183c9c35-8bbb-50f7-8056-25279070aa01 | duplicate signal id |
| blocking | signal id is unique | 183c9c35-8bbb-50f7-8056-25279070aa01 | duplicate signal id |
| blocking | signal id is unique | 183c9c35-8bbb-50f7-8056-25279070aa01 | duplicate signal id |
| blocking | signal id is unique | 183c9c35-8bbb-50f7-8056-25279070aa01 | duplicate signal id |
| blocking | signal id is unique | 183c9c35-8bbb-50f7-8056-25279070aa01 | duplicate signal id |
| blocking | signal id is unique | 8e28bf9c-e031-5f9a-8c27-2807f6105ebc | duplicate signal id |
| blocking | signal id is unique | 8e28bf9c-e031-5f9a-8c27-2807f6105ebc | duplicate signal id |
| blocking | signal id is unique | 8e28bf9c-e031-5f9a-8c27-2807f6105ebc | duplicate signal id |
| blocking | signal id is unique | 8e28bf9c-e031-5f9a-8c27-2807f6105ebc | duplicate signal id |
| blocking | signal id is unique | 8e28bf9c-e031-5f9a-8c27-2807f6105ebc | duplicate signal id |
| blocking | signal id is unique | 8e28bf9c-e031-5f9a-8c27-2807f6105ebc | duplicate signal id |
| blocking | signal id is unique | 8e28bf9c-e031-5f9a-8c27-2807f6105ebc | duplicate signal id |
| blocking | signal id is unique | 8e28bf9c-e031-5f9a-8c27-2807f6105ebc | duplicate signal id |
| blocking | signal id is unique | 8e28bf9c-e031-5f9a-8c27-2807f6105ebc | duplicate signal id |
| blocking | signal id is unique | 8e28bf9c-e031-5f9a-8c27-2807f6105ebc | duplicate signal id |
| blocking | signal id is unique | 138b2422-8e8d-5389-8633-ee05cc199c9b | duplicate signal id |
| blocking | signal id is unique | 138b2422-8e8d-5389-8633-ee05cc199c9b | duplicate signal id |
| blocking | signal id is unique | 138b2422-8e8d-5389-8633-ee05cc199c9b | duplicate signal id |
| blocking | signal id is unique | 138b2422-8e8d-5389-8633-ee05cc199c9b | duplicate signal id |
| blocking | signal id is unique | 138b2422-8e8d-5389-8633-ee05cc199c9b | duplicate signal id |
| blocking | signal id is unique | 138b2422-8e8d-5389-8633-ee05cc199c9b | duplicate signal id |
| blocking | signal id is unique | 138b2422-8e8d-5389-8633-ee05cc199c9b | duplicate signal id |
| blocking | signal id is unique | 138b2422-8e8d-5389-8633-ee05cc199c9b | duplicate signal id |
| blocking | signal id is unique | 138b2422-8e8d-5389-8633-ee05cc199c9b | duplicate signal id |
| blocking | signal id is unique | 138b2422-8e8d-5389-8633-ee05cc199c9b | duplicate signal id |
| blocking | signal id is unique | cd0ba191-a5a0-5b1a-9317-be3c5b42a8ef | duplicate signal id |
| blocking | signal id is unique | cd0ba191-a5a0-5b1a-9317-be3c5b42a8ef | duplicate signal id |
| blocking | signal id is unique | cd0ba191-a5a0-5b1a-9317-be3c5b42a8ef | duplicate signal id |
| blocking | signal id is unique | cd0ba191-a5a0-5b1a-9317-be3c5b42a8ef | duplicate signal id |
| blocking | signal id is unique | cd0ba191-a5a0-5b1a-9317-be3c5b42a8ef | duplicate signal id |
| blocking | signal id is unique | cd0ba191-a5a0-5b1a-9317-be3c5b42a8ef | duplicate signal id |
| blocking | signal id is unique | cd0ba191-a5a0-5b1a-9317-be3c5b42a8ef | duplicate signal id |
| blocking | signal id is unique | cd0ba191-a5a0-5b1a-9317-be3c5b42a8ef | duplicate signal id |
| blocking | signal id is unique | cd0ba191-a5a0-5b1a-9317-be3c5b42a8ef | duplicate signal id |
| blocking | signal id is unique | cd0ba191-a5a0-5b1a-9317-be3c5b42a8ef | duplicate signal id |
| blocking | signal id is unique | 1f5d9d72-6a32-5da1-993c-fd637e4ba104 | duplicate signal id |
| blocking | signal id is unique | 1f5d9d72-6a32-5da1-993c-fd637e4ba104 | duplicate signal id |
| blocking | signal id is unique | 1f5d9d72-6a32-5da1-993c-fd637e4ba104 | duplicate signal id |
| blocking | signal id is unique | 1f5d9d72-6a32-5da1-993c-fd637e4ba104 | duplicate signal id |
| blocking | signal id is unique | 1f5d9d72-6a32-5da1-993c-fd637e4ba104 | duplicate signal id |
| blocking | signal id is unique | 1f5d9d72-6a32-5da1-993c-fd637e4ba104 | duplicate signal id |
| blocking | signal id is unique | 1f5d9d72-6a32-5da1-993c-fd637e4ba104 | duplicate signal id |
| blocking | signal id is unique | 1f5d9d72-6a32-5da1-993c-fd637e4ba104 | duplicate signal id |
| blocking | signal id is unique | 1f5d9d72-6a32-5da1-993c-fd637e4ba104 | duplicate signal id |
| blocking | signal id is unique | 1f5d9d72-6a32-5da1-993c-fd637e4ba104 | duplicate signal id |
| blocking | signal id is unique | 2f766052-8d61-5c0e-8b1b-5c8a7356b597 | duplicate signal id |
| blocking | signal id is unique | 2f766052-8d61-5c0e-8b1b-5c8a7356b597 | duplicate signal id |
| blocking | signal id is unique | 2f766052-8d61-5c0e-8b1b-5c8a7356b597 | duplicate signal id |
| blocking | signal id is unique | 2f766052-8d61-5c0e-8b1b-5c8a7356b597 | duplicate signal id |
| blocking | signal id is unique | 2f766052-8d61-5c0e-8b1b-5c8a7356b597 | duplicate signal id |
| blocking | signal id is unique | 2f766052-8d61-5c0e-8b1b-5c8a7356b597 | duplicate signal id |
| blocking | signal id is unique | 2f766052-8d61-5c0e-8b1b-5c8a7356b597 | duplicate signal id |
| blocking | signal id is unique | 2f766052-8d61-5c0e-8b1b-5c8a7356b597 | duplicate signal id |
| blocking | signal id is unique | 2f766052-8d61-5c0e-8b1b-5c8a7356b597 | duplicate signal id |
| blocking | signal id is unique | 2f766052-8d61-5c0e-8b1b-5c8a7356b597 | duplicate signal id |
| blocking | signal id is unique | 28b5f976-5ede-5bf3-994f-f144911b755e | duplicate signal id |
| blocking | signal id is unique | 28b5f976-5ede-5bf3-994f-f144911b755e | duplicate signal id |
| blocking | signal id is unique | 28b5f976-5ede-5bf3-994f-f144911b755e | duplicate signal id |
| blocking | signal id is unique | 28b5f976-5ede-5bf3-994f-f144911b755e | duplicate signal id |
| blocking | signal id is unique | 28b5f976-5ede-5bf3-994f-f144911b755e | duplicate signal id |
| blocking | signal id is unique | 28b5f976-5ede-5bf3-994f-f144911b755e | duplicate signal id |
| blocking | signal id is unique | 28b5f976-5ede-5bf3-994f-f144911b755e | duplicate signal id |
| blocking | signal id is unique | 28b5f976-5ede-5bf3-994f-f144911b755e | duplicate signal id |
| blocking | signal id is unique | 28b5f976-5ede-5bf3-994f-f144911b755e | duplicate signal id |
| blocking | signal id is unique | 28b5f976-5ede-5bf3-994f-f144911b755e | duplicate signal id |
| blocking | signal id is unique | b8c31673-136c-58f5-83b4-87b70f9b4cf6 | duplicate signal id |
| blocking | signal id is unique | b8c31673-136c-58f5-83b4-87b70f9b4cf6 | duplicate signal id |
| blocking | signal id is unique | b8c31673-136c-58f5-83b4-87b70f9b4cf6 | duplicate signal id |
| blocking | signal id is unique | b8c31673-136c-58f5-83b4-87b70f9b4cf6 | duplicate signal id |
| blocking | signal id is unique | b8c31673-136c-58f5-83b4-87b70f9b4cf6 | duplicate signal id |
| blocking | signal id is unique | b8c31673-136c-58f5-83b4-87b70f9b4cf6 | duplicate signal id |
| blocking | signal id is unique | b8c31673-136c-58f5-83b4-87b70f9b4cf6 | duplicate signal id |
| blocking | signal id is unique | b8c31673-136c-58f5-83b4-87b70f9b4cf6 | duplicate signal id |
| blocking | signal id is unique | b8c31673-136c-58f5-83b4-87b70f9b4cf6 | duplicate signal id |
| blocking | signal id is unique | b8c31673-136c-58f5-83b4-87b70f9b4cf6 | duplicate signal id |
| blocking | signal id is unique | 43219b8e-e7ee-5adc-889e-dec57eaa489c | duplicate signal id |
| blocking | signal id is unique | 43219b8e-e7ee-5adc-889e-dec57eaa489c | duplicate signal id |
| blocking | signal id is unique | 43219b8e-e7ee-5adc-889e-dec57eaa489c | duplicate signal id |
| blocking | signal id is unique | 43219b8e-e7ee-5adc-889e-dec57eaa489c | duplicate signal id |
| blocking | signal id is unique | 43219b8e-e7ee-5adc-889e-dec57eaa489c | duplicate signal id |
| blocking | signal id is unique | 43219b8e-e7ee-5adc-889e-dec57eaa489c | duplicate signal id |
| blocking | signal id is unique | 43219b8e-e7ee-5adc-889e-dec57eaa489c | duplicate signal id |
| blocking | signal id is unique | 43219b8e-e7ee-5adc-889e-dec57eaa489c | duplicate signal id |
| blocking | signal id is unique | 43219b8e-e7ee-5adc-889e-dec57eaa489c | duplicate signal id |
| blocking | signal id is unique | 43219b8e-e7ee-5adc-889e-dec57eaa489c | duplicate signal id |
| blocking | signal id is unique | c02dfebb-be3b-548b-bc39-c65c4c859a90 | duplicate signal id |
| blocking | signal id is unique | c02dfebb-be3b-548b-bc39-c65c4c859a90 | duplicate signal id |
| blocking | signal id is unique | c02dfebb-be3b-548b-bc39-c65c4c859a90 | duplicate signal id |
| blocking | signal id is unique | c02dfebb-be3b-548b-bc39-c65c4c859a90 | duplicate signal id |
| blocking | signal id is unique | c02dfebb-be3b-548b-bc39-c65c4c859a90 | duplicate signal id |
| blocking | signal id is unique | c02dfebb-be3b-548b-bc39-c65c4c859a90 | duplicate signal id |
| blocking | signal id is unique | c02dfebb-be3b-548b-bc39-c65c4c859a90 | duplicate signal id |
| blocking | signal id is unique | c02dfebb-be3b-548b-bc39-c65c4c859a90 | duplicate signal id |
| blocking | signal id is unique | c02dfebb-be3b-548b-bc39-c65c4c859a90 | duplicate signal id |
| blocking | signal id is unique | c02dfebb-be3b-548b-bc39-c65c4c859a90 | duplicate signal id |
| blocking | signal id is unique | 3b2ce812-7cfb-59b3-9390-5e3d6e37c926 | duplicate signal id |
| blocking | signal id is unique | 3b2ce812-7cfb-59b3-9390-5e3d6e37c926 | duplicate signal id |
| blocking | signal id is unique | 3b2ce812-7cfb-59b3-9390-5e3d6e37c926 | duplicate signal id |
| blocking | signal id is unique | 3b2ce812-7cfb-59b3-9390-5e3d6e37c926 | duplicate signal id |
| blocking | signal id is unique | 3b2ce812-7cfb-59b3-9390-5e3d6e37c926 | duplicate signal id |
| blocking | signal id is unique | 3b2ce812-7cfb-59b3-9390-5e3d6e37c926 | duplicate signal id |
| blocking | signal id is unique | 3b2ce812-7cfb-59b3-9390-5e3d6e37c926 | duplicate signal id |
| blocking | signal id is unique | 3b2ce812-7cfb-59b3-9390-5e3d6e37c926 | duplicate signal id |
| blocking | signal id is unique | 3b2ce812-7cfb-59b3-9390-5e3d6e37c926 | duplicate signal id |
| blocking | signal id is unique | 3b2ce812-7cfb-59b3-9390-5e3d6e37c926 | duplicate signal id |

---

## What the checks do not do

**Nothing here repairs anything.** A tracker that silently fixes its own
inputs cannot be trusted to report what it saw, so every exception is
recorded, counted and published, and correcting one is a human decision that
leaves its own trace in `tracking/runs.csv`.

**Nothing here drops a row.** A signal excluded from the scorecard is still in
`tracking/signals.csv` with its exception beside it. Silent exclusion is how a
record becomes flattering.
