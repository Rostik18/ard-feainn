# Reconnaissance checklist

Status: first draft. Every open "To verify" question from design docs 03 to 10, in one place, ordered by how much it blocks.
Use it during phase P1 of the [roadmap](00-roadmap.md).

How to use:

1. Work top to bottom. **Priority A** blocks the vertical slice; **B** blocks a whole system; **C** can wait.
2. For each question, read the installed game's files (or the generated reference from `script_docs` and `dump_data_types`, see
   the [setup guide](01-setup-guide-m0.md)) and write the answer in your own words in `dev/docs/research/NN-topic.md`.
3. Mark the result: **Yes** (works as designed), **Changes** (works with changes), **No** (not possible), and add the game version.
4. **Never commit vanilla game files or large quotes.** Record file names, field names and short findings.
5. Where the table says "Doc", that design doc holds the plan that depends on the answer.

Suggested notes files: `01-start-date-ages.md`, `02-religion-culture.md`, `03-government-estates.md`, `04-map-economy.md`,
`05-military.md`, `06-events-situations.md`, `07-misc.md`.

---

## A. Blocks the vertical slice

### A1. Start date and setup (notes file 01)

| # | Question | Doc | Result |
|---|---|---|---|
| A1.1 | Where does the game define its start date and bookmarks? Can we add a 1000 start? | 03, 07 | |
| A1.2 | Which files assume 1337 or a fixed date (ages, advances, institutions, events, setup)? | 03, 07 | |
| A1.3 | How does a country definition and start entry work in `main_menu/setup/start` and `in_game/setup/countries`? Minimum fields for a playable tag? | 03 | |
| A1.4 | How are characters, dynasties and rulers defined; can a character have a birth date after the start date (born during play)? | 03, 04 | |
| A1.5 | How are pops defined per location, and what is the minimum for a location to work? | 03, 05 | |
| A1.6 | Does the game start with only a small number of countries and a small map without errors? | 03, 08 | |

### A2. Ages, advances, institutions (notes file 01)

| # | Question | Doc | Result |
|---|---|---|---|
| A2.1 | Where are ages defined (dates, count, names, global settings)? Can there be four? | 07 | |
| A2.2 | Where are advances defined; fields `age`, `requires`; categories; how trees per country are built? | 07 | |
| A2.3 | How do institutions spawn and spread; can we place them in our cities? | 07 | |
| A2.4 | Can we remove or hide vanilla advances (gunpowder, printing, oceanic, industrial) without breaking references? | 07, 09 | |
| A2.5 | Can we add a new advance category (Magic), or only use the five existing ones? | 07 | |
| A2.6 | How do the age settings (expected army size, control impact on warscore) interact with a 1000 start? | 07, 09 | |

### A3. Events and situations (notes file 06)

| # | Question | Doc | Result |
|---|---|---|---|
| A3.1 | How is the vanilla Hundred Years' War built (files, casus belli, actions, endings)? | 03, 10 | |
| A3.2 | How do countries join a situation, and how are special situation actions defined? | 10 | |
| A3.3 | Which `on_actions` exist (monthly pulse, ruler death, war start, age change)? | 10 | |
| A3.4 | What is the localisation file format and naming? | 10 | |
| A3.5 | Does `dynamic_historical_event` work with a 1000 start? | 10 | |

---

## B. Blocks a whole system

### B1. Religion and culture (notes file 02)

| # | Question | Doc | Result |
|---|---|---|---|
| B1.1 | How are religious groups, religions, aspects, heresies, holy sites and religious heads defined? | 05 | |
| B1.2 | Can a religion appear mid-game by event or script (Eternal Fire)? | 05 | |
| B1.3 | How are culture groups, languages and cultural opinion defined? Can we seed opinion? | 05 | |
| B1.4 | How are culture ranks (Primary, Accepted, Tolerated, Discriminated) assigned at start? | 05 | |
| B1.5 | Is there a race concept for elves, dwarves and halflings, or do cultures carry it? | 03, 05 | |
| B1.6 | How much Christian, Muslim and other vanilla religion content is hardcoded (events, UI, advances)? | 05 | |
| B1.7 | Is there a religious head or similar mechanism we can reuse for the emperor as head of the Great Sun? | 05 | |
| B1.8 | Which effect changes a country's state religion? | 03, 05 | |

### B2. Government, estates, laws (notes file 03)

| # | Question | Doc | Result |
|---|---|---|---|
| B2.1 | How are government types, reforms, laws and estates defined? | 06 | |
| B2.2 | Can estates be added, renamed or removed (Senate)? | 06 | |
| B2.3 | Can a power structure and estate balance be set at start for Nilfgaard? | 06 | |
| B2.4 | Are slavery and legal-status laws moddable (non-human status)? | 05, 06 | |
| B2.5 | How do subject types, marches and "advisor king" relationships work? | 06 | |
| B2.6 | Does an international organisation exist that we can reuse for the Chapter of Mages? | 03, 10 | |

### B3. Map and economy (notes file 04)

| # | Question | Doc | Result |
|---|---|---|---|
| B3.1 | How are locations, provinces, areas, regions and sub-continents defined? | 08 | Partial: see research/04 (hierarchy continent to location). |
| B3.2 | How does the map editor create a new map, and what does it export? Which tool do we use? | 08 | |
| B3.3 | Can the map be much smaller than vanilla without breaking markets, institutions or ages? | 08 | |
| B3.4 | How are rivers, ports, sea zones, impassable terrain and wasteland defined? | 08 | Partial: see research/04 (lists in default.map). |
| B3.5 | How are markets, market centres and market attraction defined? Can we place centres by hand? | 06 | |
| B3.6 | How are goods, resource gathering and buildings defined; how hard is a new good? | 06 | Partial: see research/04 (raw_material per location). |
| B3.7 | How are roads and infrastructure defined? Can we remove the rail and modern tiers? | 06 | |
| B3.8 | How are control, proximity and starting production/wealth seeded? | 06 | |
| B3.9 | How many locations can the game handle for performance and AI? | 08 | |

### B4. Military (notes file 05)

| # | Question | Doc | Result |
|---|---|---|---|
| B4.1 | Where are unit types, regiment sizes, levy rules and maintenance defined? | 09 | |
| B4.2 | Can a unit be exclusive to a country or culture (as Janissaries are)? | 09 | |
| B4.3 | How do advances and institutions unlock units? | 07, 09 | |
| B4.4 | Can the artillery category be repurposed for siege engines? | 09 | |
| B4.5 | How are casus belli, war goals and warscore defined? Can we add new ones? | 09, 10 | |
| B4.6 | Is there a mercenary system to reuse for free companies and witcher companies? | 09 | |
| B4.7 | How are fort levels and sieges defined? Can Mahakam holds be extreme fortresses? | 09 | |
| B4.8 | Can leaders have custom traits (mage support)? | 09, 04 | |

---

## C. Can wait

| # | Question | Doc | Result |
|---|---|---|---|
| C1 | Can we define disasters (Falka, Scoia'tael)? How are triggers and actions scripted? | 10 | |
| C2 | Can game rules be added (free history on or off, event frequency)? | 10 | |
| C3 | Can events create characters, dynasties and rebels at runtime? | 10, 04 | |
| C4 | Can we add traits, cabinet roles or modifiers for mages and witchers? | 04 | |
| C5 | How do the GUI files for situations and custom screens work (`gui/panels/situation/`)? | 10 | |
| C6 | How do we replace the loading screen, main menu, flags and icons with original art? | README | |
| C7 | Are there compatibility problems with other total conversions (exclusive playsets)? | 03 | |
| C8 | How large can the event set be before load time or save size suffers? | 10 | |
| C9 | What does the game do with a mod `supported_game_version` after patches? | 03 | |

---

## Order of work (suggested)

1. A1 and A2 together (start date, ages): one session of reading, a decision note.
2. A3.1 (Hundred Years' War): a model for the Seven Years' War.
3. B1 and B2 (religion, culture, government): Nilfgaard's core arc.
4. B3 and B4 (map, economy, military).
5. C items as they come up.

After A1 to A3 and B1 to B2, hold **Gate A** (see the roadmap).
