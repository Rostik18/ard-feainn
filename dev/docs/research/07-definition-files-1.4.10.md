# Research 07: how the game defines its content (read from vanilla files, 1.4.10)

Source: the vanilla folders the owner added to `ard-feainn/` (`in_game/common`, `in_game/setup`, `main_menu/common`, `main_menu/setup`).
Everything here was read directly from those files. Short field lists only; no vanilla text is copied beyond names.

## 1. Start dates: bookmarks, scenarios, setup folders (A1)

| Piece | Where | What it does |
|---|---|---|
| **Bookmark** | `main_menu/common/bookmarks/*.txt` | `bookmark_1337 = { start_date = 1337.4.1  end_date = 1836.12.31  setup_folder = "setup/1337" }`. The start date **belongs to the bookmark**, not to the engine. |
| **Scenario** | `main_menu/common/scenarios/*.txt` | A playable start entry: `country = TAG`, `flag`, `player_playstyle` (MILITARY, ADMINISTRATIVE, DIPLOMATIC), `player_proficiency` (NOVICE ... ADVANCED), `bookmark = <bookmark>`. |
| **Setup folder** | `main_menu/setup/<name>/` | A numbered set of files that builds the world at that date (list below). |
| **Include and override** | the disabled `bookmark_1658` test in `00_bookmarks.txt` | Its setup files are one-line `include = "setup/1337/..."` entries plus overrides, so a setup file can reuse another and override parts. Whether an override can *remove* a location from a country is **unverified** (test in M2). |

**Answer to A1.1:** a 1000 start is (per the bookmark format) **a new bookmark** (`start_date = 1000.1.1`, own `setup_folder`) plus a scenario per playable country. No engine change is needed. This removes the largest risk of doc 03.

### Files of a setup folder (`setup/1337`, sizes show the work involved)

| File | Content | Size in vanilla |
|---|---|---|
| `02_core.txt` | institution manager (`institutions = { feudalism = { active = yes birth_place = aachen } ... }`), religion manager (relations between schools) | 1.6 KB |
| `03_markets.txt` | `market_manager = { add_market = <location> ... }` | 3.7 KB |
| `04_dynasties.txt` | `dynasty_manager`: dynasty key, name, home location, male and female name lists | 239 KB |
| `04_religious_orders.txt` | religious orders | 4 KB |
| `05_characters.txt` | `character_db`: key, first_name, culture, religion, adm/dip/mil, birth_date, death_date, birth (location), traits, dynasty, father/mother, tag. Rule: write children after their parents | 2.5 MB |
| `06_pops.txt` | `locations = { <loc> = { define_pop = { type = nobles/clergy/burghers/peasants size = 0.031 culture = ... religion = ... } } }`; sizes are in thousands | 5.2 MB |
| `07_cities_and_buildings.txt` | city levels and buildings | 261 KB |
| `08_institutions.txt` | per-location institution progress | 662 KB |
| `09_roads.txt` | starting roads | 33 KB |
| `10_countries.txt` | first line `current_age = age_1_traditions`, then `countries = { countries = { TAG = { own_control_core = { <locations> } ... } } }` with ownership categories (own_control_core, own_control_integrated, own_core, control, etc.) | 1.6 MB |
| `11_art`, `12_diplomacy`, `13_religion` (cardinal seats, religion modifiers), `14_development`, `15_international_organizations`, `16_wars`, `18_opinions`, `19_diseases`, `20_rivals`, `21_locations`, `22_situations` (initial situation states), `23_colonies`, `24_town_rights`, `25_area_preferences`, `26_ai_personalities`, `27_armies` (`unit_manager` with `army = { country location sub_units = { a_footmen = { strength = 0.94 } } morale leader }` and `levy`) | various | |

Vanilla's 1337 setup is about **10 MB of data**. Ours will be much smaller: a Witcher world of ~750 locations.

### Country definitions

`in_game/setup/countries/*.txt` define each tag's look and basics: `color`, `color2`, `male_regnal_names`, `female_regnal_names`, `description_category`, `difficulty` (1 to 5). A template file explains the fields.

## 2. Ages (A2.1)

`in_game/common/age/00_default.txt`: six ages, each a block with a **`year`** field that sets when it starts:

| Age key | Starts (`year`) |
|---|---|
| `age_1_traditions` | **1** |
| `age_2_renaissance` | 1342 |
| `age_3_discovery` | 1437 |
| `age_4_reformation` | 1537 |
| `age_5_absolutism` | 1637 |
| `age_6_revolutions` | 1737 |

An age block carries economy settings (`price_stability`, `max_price`, `burgher_max_trade_range`, `bureaucracy_maintenance_multiplier`), `modifier` (`expected_army_size_modifier`, `expected_navy_size_modifier`, `lack_of_control_impact_on_warscore`, ...), `goods_demand` adjustments, `mercenary_starting_experience`, `max_ai_privilege_per_estate` and `unique` modifiers.

**Findings:**

- Ages are **data**, with start years. The first age already starts at **year 1**, so a 1000 start sits inside it with no change.
- There is no explicit end: an age lasts until the next one's `year`. **Four ages = four blocks** with our years (1, 1100, 1180, 1240, doc 07).
- Other content refers to ages by key (advances use `age = age_x`; institutions use `age`; disasters check `current_age`). All such files must be rewritten for our four age keys. They can be replaced by path (metadata `replace_paths`).
- Content is gated by age: vanilla's `coup_attempt` disaster requires `NOT current_age = age_1_traditions`, so a single long age would disable much generic content. **Four ages are better.**

## 3. Advances (A2.2)

`in_game/common/advances/` has **227 files**: per-age trees (`0_age_of_traditions.txt` ... `0_age_of_revolutions.txt`), unlock files (`1_building_unlocks`, `2_army_unlocks`, `2_ship_unlocks`, `3_cabinet_actions_unlocks`, `3_character_interaction_unlocks`, `3_fort_level`, `3_production_method_unlocks`, `3_reform_unlocks`, `3_road_unlocks`, `3_supply_limit`), choice files (`4_choices_adm/dip/mil`), and **per-country files** (`country_*.txt`, one per nation, and some per culture or event).

Structure of one advance: key, `age`, optional `requires = <advance>` (several allowed), `allow = { trigger }`, `potential = { has_or_had_tag = TAG }` for national ones, `depth`, `icon`, `ai_weight`, and effects such as stat modifiers, `unlock_building`, `unlock_policy`. A template file documents the per-country pattern.

**Consequence:** per-country advances are first-class. Unique tracks (Nilfgaard, Mahakam, Skellige) are normal data. The volume problem remains: replace the 227 files with a small set of ours.

## 4. Institutions (A2.3)

`in_game/common/institution/age_N_..._institutions.txt`, one file per age, plus a readme. Fields: `age`, `can_spawn` (trigger, root = location, e.g. continent and pop conditions), `promote_chance`, many `spread_*` values (from coast neighbours, imports and exports, owner embrace, capital, market member, market center), `spread` speed. The **birth place** is set in the setup folder (`02_core.txt`: `feudalism = { active = yes birth_place = aachen }`).

So an institution is defined by age, rules to spawn and spread values; we set which are active and where born. Our Witcher institutions (doc 07, section 6) are directly expressible.

## 5. Religion and culture (B1)

- **Religion groups:** `religion_groups/00_default.txt` (`christian`, `muslim`, `dharmic`, ... each with `color`, slave rules, goods-demand modifiers).
- **Religions:** `religions/*.txt` (christian, muslim, buddhist, dharmic, many `folk_*` files for regional paganism). A religion has `color`, `group`, `language`, `religious_aspects = N`, optional `has_omens`, `has_canonization`, `has_religious_influence`, `saints_concept`, `definition_modifier` (tolerance, army power, goods), `opinions` toward other religions (kindred, enemy, negative...), `tags` (graphics), and for Islamic types `religious_school` lists.
- **`enable = <date>`:** a religion can carry an enable date. Christian branches use `enable = 9999.1.1` ("never until scripted", with a comment such as "historically 1534") or a real date such as `enable = 1100.1.1` (with the comment "happened around the XIIth century"). **A religion can appear on a date or by `enable_religion`.** This is exactly the Eternal Fire and Great Sun mechanism.
- **Gods:** `gods/*.txt` (norse, hellenism, hindu, folk_default ...): each god belongs to a religion (`religion = { religion = norse name_key = odin_god }`), has an `icon` and a `country_modifier`. A religion can therefore hold **several gods with modifiers** (Odin, Thor, Tyr). The Nordling pantheon can be one religion with gods (Melitele, Kreve, Veyopatis).
- **Aspects, factions, figures, focuses, schools, orders:** each has its own folder (`religious_aspects`, `religious_factions`, `religious_figures`, `religious_focuses`, `religious_schools`, `religious_order_types`).
- **Cultures:** `cultures/<region>.txt`: `language = <dialect>`, `color`, `tags` (graphics), `opinions` (kindred etc.), `culture_groups = { ... }` (several groups per culture). **Culture groups:** `culture_groups/00_culture_groups.txt` (modifiers and goods demand per group). **Languages and families:** `languages/` (54 region files) and `language_families/` (`celtic_language_family`, `romance_...`, `germanic_...`, `slavic_...`, `semitic_...`).
- A culture's **bonus advances** come from its definition (`grant_culture_bonus_advances`, research 06).

**Answers:** B1.1 (structure) Yes; B1.2 (appear mid-game) **Yes**; B1.3 (culture groups, languages, opinion) Yes: `opinions` per culture are plain data, so Nilfgaard-elf kinship is one line.

## 6. Government, estates, parliament (B2)

- **Estate types** are defined in `estates/00_default.txt`: `crown_estate`, `nobles_estate`, `clergy_estate`, `burghers_estate`, `peasants_estate`, `dhimmi_estate`, `tribes_estate`, `cossacks_estate`. Each has `color`, `power` modifiers, satisfaction rules, privileges (`estate_privileges/`). Because estates are plain data, **a new estate (for example a Senate) can be added** by defining another block (needs testing). The age file lists `max_ai_privilege_per_estate` per estate, so a new estate must also be added there.
- **Government types:** `government_types/00_default.txt` (monarchy, republic, theocracy, steppe_horde, tribe) plus `government_reforms/`, `bureaucracies/`, `heir_selections/`, `employment_systems/`.
- **Parliament types:** `parliament_types/00_default.txt`: `assembly`, `council`, `estate_parliament`, `dutch_parliament`, `plc_parliament`, `autocratic_parliament`, `constitutional_parliament`, `majlis_ammi_said_council`. Each has `potential`, `allow`, `locked` and a country `modifier`. **`assembly` and `council` are natural candidates for a Senate**, and the type can be changed by script, which models dissolving it.
- **Laws and policies:** `laws/`, `policies/`.
- **Formable countries:** `formable_countries/` with a readme: `level`, `required_locations_fraction`, `potential`, `allow`, `form_effect`, `name`, `flag`, `tag`, `color`, required continents, regions and areas, and a **`rule = historical/plausible/fantasy`** field. A "fantasy" level exists, and the Nilfgaardian Empire is a clean formable.
- **Game rules:** `main_menu/common/game_rules/00_game_rules.txt`: rule groups with options (difficulty and others). New rules can be defined, for a "free history" switch.

## 7. Map economy, roads, goods (B3)

- **Roads:** `road_types/00_generic.txt` defines `paved_road`, `modern_road`, `railroad` (and a basic type before them). They are data, so **the rail and modern tiers can be removed** (check dependants such as `3_road_unlocks` advances).
- **Goods:** `goods/00_raw_materials.txt` (about 134 entries), `01_plantation_goods.txt`, `02_produced_goods.txt`. New goods are new blocks, with production methods in `production_methods/`.
- **Markets** are created in the setup folder (`03_markets.txt`) or by script `create_market`.

## 8. Military (B4)

- **Unit categories** (`unit_categories/`): light infantry, heavy infantry, light cavalry, heavy cavalry, **artillery**, **auxiliary**, plus navy categories (galley, light ship, heavy ship, transport). Each has movement, frontage, initiative, flanking, supply and attrition values.
- **Unit types** (`unit_types/`): `00_age_templates_land.txt` (one template per category and age, like `a_age_1_traditions_light_infantry`), `1_uniques_for_age_N_...` files, `0_knights`, `0_tribal`, `3_janissaries`, `3_camel_units`, `3_elephant_units`, `3_cawa_regiments`. A unit uses `copy_from = <template>`, stat tweaks, `levy = yes/no`, `buildable`, `upgrades_to`, `gfx_tags`, **`country_potential` and `location_potential`** (this is how a unit is exclusive to a country, religion or place), and `use_religious_order_coa`.
- **Casus belli:** `casus_belli/*.txt` (about 70 files, one per CB or family), each with `war_goal_type`, `create_visible`, `create_enabled`, `ai_will_do`, enthusiasm; `wargoals/` holds the goal types. A readme describes the fields.
- **Chivalric orders:** `chivalric_orders/` (historical, German societies, western orders). Our knightly orders can use this.
- **Hegemons:** five files (`economic`, `naval`, `military`, `diplomatic`, `cultural`).

## 9. Situations and disasters (A3, C1)

- **Situations** (`situations/*.txt`, 23 files, plus a readme): fields `monthly_spawn_chance`, `hint_tag`, `can_start`, `can_end`, `visible`, `on_start`, `on_monthly`, `on_ending`, `on_ended`, `outcome` blocks (`name`, `trigger`, `effect`), `variables`, map colours and tooltip. The vanilla **Hundred Years' War** file shows the pattern: `can_start` checks that both countries exist and have rulers and the date; **outcomes** (English victory, French victory...) have triggers and effects that fire events; a dedicated casus belli (`cb_hundred_years_war`, `war_goal_type`) is **separate** from the situation. The Seven Years' War is a copy of this pattern.
- **Disasters** (`disasters/*.txt`, a readme): `image`, `monthly_spawn_chance`, `can_start`, `can_end`, `modifier`, and more. Many generic ones exist (court and country, crisis of faith, coup attempt), several gated by age.
- **on_actions:** `in_game/common/on_action/`. **Events** themselves are in `in_game/events/`, which has not been copied yet.

## 10. Still unknown

- Syntax of an actual *religion with gods* in play, and how a new religion's UI icons and colours are registered (`color = religion_x` refers to named colours in `main_menu/common/named_colors`).
- Estates: whether code assumes the fixed set (needs a test).
- Minimum content for a setup folder to load (the 2400-file vanilla set vs a small one).
- What `checksum_manifest.txt` does with modified files.
- How `replace_paths` in `metadata.json` interacts with the setup folders (mods replace `in_game/common/advances` and so on).
- Events folder syntax for `dynamic_historical_event` (not copied yet).

## 11. Senate finding (M5)

- A new estate type is **not** a cheap data entry: estates are tied to pop types (nobles, clergy, burghers, peasants ...), the estate block is about 270 lines of satisfaction, power and opinion scripting, and privileges, agenda and parliament rules all key on estate names. Decision: **the Senate is the nobles estate under the `assembly` parliament type** in Nilfgaard, with decentralised societal values and noble privileges. Flavour (Senate names, events, the "Torres moment" that dissolves it) is done with events and localisation.
- To test in game: parliament screen for Nilfgaard shows an assembly; nobles estate holds the power.


> Update 2026-12-27: the mod keeps only `setup/1000` (the vanilla `setup/1337` and `setup/1658` folders and bookmarks were removed; the generated files were moved to `setup/1000`).
