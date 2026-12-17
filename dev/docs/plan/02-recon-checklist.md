# Reconnaissance checklist

Status: first draft. Every open "To verify" question from design docs 03 to 10, in one place, ordered by how much it blocks.
Use it during phase P1 of the [roadmap](00-roadmap.md).

How to use:

1. Work top to bottom. **Priority A** blocks the vertical slice; **B** blocks a whole system; **C** can wait.
2. For each question, read the installed game's files (or the generated reference from `script_docs` and `dump_data_types`, see
   the [setup guide](01-setup-guide-m0.md)) and write the answer in your own words in `dev/docs/research/NN-topic.md`.
3. Mark the result: **Yes** (works as designed), **Changes** (works with changes), **No** (not possible), and add the game version.
4. Vanilla definition files are committed on purpose (owner's decision), so read them in `ard-feainn/`. In notes still record file names, field names and short findings rather than long quotes.
5. Where the table says "Doc", that design doc holds the plan that depends on the answer.

Suggested notes files: `01-start-date-ages.md`, `02-religion-culture.md`, `03-government-estates.md`, `04-map-economy.md`,
`05-military.md`, `06-events-situations.md`, `07-misc.md`.

---

## A. Blocks the vertical slice

### A1. Start date and setup (notes file 01)

| # | Question | Doc | Result |
|---|---|---|---|
| A1.1 | Where does the game define its start date and bookmarks? Can we add a 1000 start? | 03, 07 | **Yes.** New `bookmark_1000` + `setup/1000` + scenario. [research 07 §1] |
| A1.2 | Which files assume 1337 or a fixed date (ages, advances, institutions, events, setup)? | 03, 07 | **Changes.** Hard dates sit in content (e.g. `current_date > 1337.5.1` in the 100 Years' War, `dynamic_historical_event` windows). Our files carry our dates; vanilla ones are replaced. |
| A1.3 | How does a country definition and start entry work in `main_menu/setup/start` and `in_game/setup/countries`? Minimum fields for a playable tag? | 03 | **Yes.** Tag look in `in_game/setup/countries`, land in `setup/<x>/10_countries.txt`. Exact minimum: test in M2. |
| A1.4 | How are characters, dynasties and rulers defined; can a character have a birth date after the start date (born during play)? | 03, 04 | **Yes (partly).** `character_db` has `birth_date`/`death_date`; children after parents. Birth after start date: test in M2. |
| A1.5 | How are pops defined per location, and what is the minimum for a location to work? | 03, 05 | **Yes.** `06_pops.txt`: `define_pop` per location, size in thousands. Minimum per location: test in M2. |
| A1.6 | Does the game start with only a small number of countries and a small map without errors? | 03, 08 | **Open.** Test in M2. |

### A2. Ages, advances, institutions (notes file 01)

| # | Question | Doc | Result |
|---|---|---|---|
| A2.1 | Where are ages defined (dates, count, names, global settings)? Can there be four? | 07 | **Yes.** `common/age/00_default.txt`, `year` per age; age 1 starts at year 1. Four ages = four blocks. [07 §2] |
| A2.2 | Where are advances defined; fields `age`, `requires`; categories; how trees per country are built? | 07 | **Yes.** 227 files in `common/advances`; `age`, `requires`, `allow`, `potential` for national ones. [07 §3] |
| A2.3 | How do institutions spawn and spread; can we place them in our cities? | 07 | **Yes.** `common/institution/age_N_*`; birth place in setup `02_core.txt`. [07 §4] |
| A2.4 | Can we remove or hide vanilla advances (gunpowder, printing, oceanic, industrial) without breaking references? | 07, 09 | **Changes.** Data, but the files reference each other: replace the folder by path, write our own set, check error.log for dangling references. |
| A2.5 | Can we add a new advance category (Magic), or only use the five existing ones? | 07 | **Open.** Categories come from advance files and `4_choices_adm/dip/mil`; a new one needs a test. |
| A2.6 | How do the age settings (expected army size, control impact on warscore) interact with a 1000 start? | 07, 09 | **Changes.** Age blocks carry army-size expectations and warscore impact; tune per our four ages. |

### A3. Events and situations (notes file 06)

| # | Question | Doc | Result |
|---|---|---|---|
| A3.1 | How is the vanilla Hundred Years' War built (files, casus belli, actions, endings)? | 03, 10 | **Yes.** `situations/hundred_years_war.txt` + `casus_belli/`, `wargoals/`, `generic_actions/`, `generic_action_ai_lists/`, `scripted_triggers/situation_triggers.txt`, events in `events/situations`. See Gate A. |
| A3.2 | How do countries join a situation, and how are special situation actions defined? | 10 | **Yes.** Special actions are `generic_actions/*.txt` with `type = situation`, `potential`, `allow`. |
| A3.3 | Which `on_actions` exist (monthly pulse, ruler death, war start, age change)? | 10 | **Yes.** `common/on_action/` (30 files; `_hardcoded.txt` has `on_new_age`, `on_new_age_global`, pulses); format in `on_actions.info`: `events`, `random_events`, `first_valid`, `delay`. |
| A3.4 | What is the localisation file format and naming? | 10 | **Yes.** `main_menu/localization/english/**/*_l_english.yml` (UTF-8 with BOM, header `l_english:`, entries ` key: "text"`); `in_game/localization` holds only `jomini` script-system strings. |
| A3.5 | Does `dynamic_historical_event` work with a 1000 start? | 10 | **Yes (format).** `dynamic_historical_event = { tag from to monthly_chance }` inside an event; any dates. |

---

## B. Blocks a whole system

### B1. Religion and culture (notes file 02)

| # | Question | Doc | Result |
|---|---|---|---|
| B1.1 | How are religious groups, religions, aspects, heresies, holy sites and religious heads defined? | 05 | **Yes.** [07 §5] |
| B1.2 | Can a religion appear mid-game by event or script (Eternal Fire)? | 05 | **Yes.** `enable = <date>` and `enable_religion`. |
| B1.3 | How are culture groups, languages and cultural opinion defined? Can we seed opinion? | 05 | **Yes.** Cultures carry `opinions`; groups, languages, families in own folders. |
| B1.4 | How are culture ranks (Primary, Accepted, Tolerated, Discriminated) assigned at start? | 05 | **Open.** Probably in setup pops/country files; read `10_countries.txt` categories. |
| B1.5 | Is there a race concept for elves, dwarves and halflings, or do cultures carry it? | 03, 05 | **No race concept found**; cultures carry it (elves, dwarves as cultures with own groups). |
| B1.6 | How much Christian, Muslim and other vanilla religion content is hardcoded (events, UI, advances)? | 05 | **Open.** Partly data; Christian/Muslim content also in events and actions (`catholic.txt`, `council_of_trent.txt`), which we drop. |
| B1.7 | Is there a religious head or similar mechanism we can reuse for the emperor as head of the Great Sun? | 05 | **Likely.** `religious_figures`, `canonization`, `church_power` exist; test. |
| B1.8 | Which effect changes a country's state religion? | 03, 05 | **Open.** Search effects in `dev/reference/vanilla-1.4.10/script_docs`. |

### B2. Government, estates, laws (notes file 03)

| # | Question | Doc | Result |
|---|---|---|---|
| B2.1 | How are government types, reforms, laws and estates defined? | 06 | **Yes.** [07 §6] |
| B2.2 | Can estates be added, renamed or removed (Senate)? | 06 | **Open (likely yes).** Estates are data blocks; also add to age `max_ai_privilege_per_estate`. Test. |
| B2.3 | Can a power structure and estate balance be set at start for Nilfgaard? | 06 | **Open.** Check estate setup in `10_countries.txt`. |
| B2.4 | Are slavery and legal-status laws moddable (non-human status)? | 05, 06 | **Open.** `laws/`, `estate_privileges/` exist. |
| B2.5 | How do subject types, marches and "advisor king" relationships work? | 06 | **Yes.** `subject_types/` (appanage and others). |
| B2.6 | Does an international organisation exist that we can reuse for the Chapter of Mages? | 03, 10 | **Yes.** `international_organizations/` + setup `15_international_organizations.txt`. |

### B3. Map and economy (notes file 04)

| # | Question | Doc | Result |
|---|---|---|---|
| B3.1 | How are locations, provinces, areas, regions and sub-continents defined? | 08 | **Yes.** research/04, 05. |
| B3.2 | How does the map editor create a new map, and what does it export? Which tool do we use? | 08 | **Open.** Map editor unknown. |
| B3.3 | Can the map be much smaller than vanilla without breaking markets, institutions or ages? | 08 | **Partly.** Adding a location works (T1). Shrinking: test T2. |
| B3.4 | How are rivers, ports, sea zones, impassable terrain and wasteland defined? | 08 | **Yes.** research/04. |
| B3.5 | How are markets, market centres and market attraction defined? Can we place centres by hand? | 06 | **Yes.** `03_markets.txt` / `create_market`; centres by hand. |
| B3.6 | How are goods, resource gathering and buildings defined; how hard is a new good? | 06 | **Yes.** `goods/` (3 files); production methods separate. |
| B3.7 | How are roads and infrastructure defined? Can we remove the rail and modern tiers? | 06 | **Yes.** `road_types/00_generic.txt`; rail tier removable (check `3_road_unlocks`). |
| B3.8 | How are control, proximity and starting production/wealth seeded? | 06 | **Yes.** Setup `09_roads`, `14_development`, `07_cities_and_buildings`. |
| B3.9 | How many locations can the game handle for performance and AI? | 08 | **Open.** Test. |

### B4. Military (notes file 05)

| # | Question | Doc | Result |
|---|---|---|---|
| B4.1 | Where are unit types, regiment sizes, levy rules and maintenance defined? | 09 | **Yes.** `unit_types/`, `unit_categories/`. |
| B4.2 | Can a unit be exclusive to a country or culture (as Janissaries are)? | 09 | **Yes.** `country_potential` / `location_potential`. |
| B4.3 | How do advances and institutions unlock units? | 07, 09 | **Yes.** `2_army_unlocks` advances and unit fields. |
| B4.4 | Can the artillery category be repurposed for siege engines? | 09 | **Likely.** Artillery is a category; siege engines can be a unit type. |
| B4.5 | How are casus belli, war goals and warscore defined? Can we add new ones? | 09, 10 | **Yes.** `casus_belli/` (70 files), `wargoals/`. |
| B4.6 | Is there a mercenary system to reuse for free companies and witcher companies? | 09 | **Yes.** Mercenary effects and `events/mercs.txt`. |
| B4.7 | How are fort levels and sieges defined? Can Mahakam holds be extreme fortresses? | 09 | **Yes (data).** `3_fort_level` advances. |
| B4.8 | Can leaders have custom traits (mage support)? | 09, 04 | **Open.** Traits folder; test. |

---

## C. Can wait

| # | Question | Doc | Result |
|---|---|---|---|
| C1 | Can we define disasters (Falka, Scoia'tael)? How are triggers and actions scripted? | 10 | **Yes.** `disasters/` + `events/disaster`. |
| C2 | Can game rules be added (free history on or off, event frequency)? | 10 | **Yes.** `main_menu/common/game_rules/`. |
| C3 | Can events create characters, dynasties and rebels at runtime? | 10, 04 | **Yes.** `create_character`, `create_rebel` effects. |
| C4 | Can we add traits, cabinet roles or modifiers for mages and witchers? | 04 | **Likely.** Traits are data. |
| C5 | How do the GUI files for situations and custom screens work (`gui/panels/situation/`)? | 10 | **Open.** `in_game/gui` not copied. |
| C6 | How do we replace the loading screen, main menu, flags and icons with original art? | README | **Open.** |
| C7 | Are there compatibility problems with other total conversions (exclusive playsets)? | 03 | **Open.** |
| C8 | How large can the event set be before load time or save size suffers? | 10 | **Open.** |
| C9 | What does the game do with a mod `supported_game_version` after patches? | 03 | **Open.** `supported_game_version` left empty for now. |

---

## Order of work (suggested)

1. A1 and A2 together (start date, ages): one session of reading, a decision note.
2. A3.1 (Hundred Years' War): a model for the Seven Years' War.
3. B1 and B2 (religion, culture, government): Nilfgaard's core arc.
4. B3 and B4 (map, economy, military).
5. C items as they come up.

After A1 to A3 and B1 to B2, hold **Gate A** (see the roadmap).
