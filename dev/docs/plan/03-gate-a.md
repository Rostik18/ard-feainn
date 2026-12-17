# Gate A: go/no-go after reading the definition files

Game version 1.4.10. Basis: [research 07](../research/07-definition-files-1.4.10.md), [research 06](../research/06-script-reference-findings.md), checklist results in [02](02-recon-checklist.md).
Verdicts: **GO** (data supports it), **GO, test** (data suggests yes, one experiment needed), **RISK** (unknown that could force a redesign).

| # | Design idea (doc) | Verdict | Evidence | Experiment |
|---|---|---|---|---|
| 1 | Start in year 1000 (03, 07) | **GO, test** | Start date lives in a `bookmark`; setup folder per bookmark; `include` reuse | M2 |
| 2 | Four ages tied to world events (07) | **GO** | Ages are data blocks with `year`; age 1 already starts at 1 | M2: change years |
| 3 | Own advance trees, national tracks (07, 09) | **GO** | `country_*.txt` advances with `potential = { has_or_had_tag }`; replace folder | M3 |
| 4 | Great Sun / Eternal Fire appear later (05) | **GO** | `enable = <date>`, `enable_religion` | M4 |
| 5 | Nordling pantheon with gods (05) | **GO** | `gods/` per religion with `country_modifier` | M4 |
| 6 | Senate in Nilfgaard (06) | **GO, test** | `assembly` / `council` parliament types; a new estate is probably possible but must also appear in age privilege lists | M5 |
| 7 | Seven Years' War as a situation (03, 10) | **GO** | HYW pattern: situation + CB + wargoal + generic actions + events | M6 |
| 8 | Unique units per country and age (09) | **GO** | `unit_types` with `copy_from`, `country_potential` | M7 |
| 9 | Free companies, witcher companies (09) | **GO** | mercenary system, `events/mercs.txt` | M7 |
| 10 | Knightly orders (09) | **GO** | `chivalric_orders/` | later |
| 11 | No rail / modern roads (06) | **GO** | `road_types` data; check `3_road_unlocks` | M3 |
| 12 | Disasters: Falka, Scoia'tael, plague (10) | **GO** | `disasters/` + events; generic ones gated by age | M6 |
| 13 | Game rules (free history) (10) | **GO** | `game_rules` file | later |
| 14 | Events with `dynamic_historical_event` (10) | **GO** | format verified, any dates | M1 |
| 15 | Small custom map (~750 locations) (08) | **RISK** | color-keyed pipeline verified, but map size, `nodes.dat` and editor unknown | M8 |
| 16 | Magic as an advance category (07, 09) | **RISK** | categories come from advance files; a new one is untested | M3 |
| 17 | Removing a location from a country in an override (03) | **RISK** | unverified; fall back to full per-country files | M2 |

## Verdict

**GO for the whole design.** There is no no-go item. The three risks are all about *how much we must rebuild*, not *whether*.
Order of work stays: events and localisation first (M1), start date and setup (M2), then content systems, map last.

## What the new files changed in the plan

1. **Events and localisation are readable**: formats are in `events/readme.txt` (event fields) and `common/on_action/on_actions.info`. Localisation goes to `main_menu/localization/english/<topic>/*_l_english.yml`.
2. **M1 becomes concrete**: one `country_event` in our namespace fired from `on_game_start` or a `dynamic_historical_event`, plus a yml file. Success means the event appears in play.
3. **Vanilla content has to be shut off**: about 40 disaster event files, 116 generic actions and flavor events for vanilla tags (`DHE/flavor_*.txt`) assume vanilla countries and Christian/Muslim systems. With a tiny map they either never fire or log errors. The mod should override these paths (`replace_paths`) with empty sets as early as M2 to keep error.log readable.
4. **Hard dates in vanilla** (e.g. the 100 Years' War `can_start`) need no change if we simply do not keep those files.

## Next
1. M1: one event + yml; check the error log.
2. M2: `bookmark_1000`, scenario, minimal `setup/1000`, age years.
