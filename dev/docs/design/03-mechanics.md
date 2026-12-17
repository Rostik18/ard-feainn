# 03. Mechanics: mapping the design onto EU5

How the decisions in documents [01](01-timeline.md) and [02](02-world-state-1000.md) can be built with the tools EU5 gives modders. This is a plan, not a finished design: it names the mechanism for each idea and says how sure we are that it works.

## How to read this document

**Confidence**

- **Verified**: described on the EU5 modding wiki. Several pages say they were last checked against a pre-release or 1.0 version, so names may have changed. Check against the current game before relying on them.
- **To verify**: the wiki lists a guide for the topic (Estates, Laws, Religion, Culture, Disasters and others), but it has not been read yet, so the design below is a guess about how the system works.
- **Risk**: something that may block or badly complicate the plan.

## 1. Technical foundation (verified)

**Mod folder.** One folder per mod in `Documents/Paradox Interactive/Europa Universalis V/mod`. Inside it:

```
.metadata/metadata.json   required; a mod without it causes an error
.metadata/thumbnail.png   under 1 MB, 512x512 recommended
loading_screen/           read first
main_menu/                main menu and lobby data
in_game/                  gameplay files
    common/  events/  gui/  gfx/  localization/  setup/
```

Common mistakes: an extra `game` folder, a missing top folder, a missing `common` inside `in_game`. **Misspelled folder names are silently ignored**, so a mod that "does nothing" is often a typo.

**`metadata.json` fields:** `name`, `id`, `version`, `supported_game_version`, `short_description`, `tags`, `relationships` (dependencies), and `game_custom_data.replace_paths` (the only supported key under `game_custom_data`).

**Overriding.** A file with the same path and name as a vanilla file replaces it entirely, even if empty. For database entries in `common` there are prefixes that make changes safer than a full replace: `INJECT:`, `REPLACE:`, `TRY_INJECT:`, `TRY_REPLACE:`, `INJECT_OR_CREATE:`, `REPLACE_OR_CREATE:`. `INJECT` does not work on scripted effects and triggers. A total conversion will use `replace_paths` and fresh files for most things.

**Debugging.** Game errors go to `error.log` in the `logs` folder. The output of `dump_data_types` (in `logs/data_types`) and `script_docs` (in the `docs` folder) gives reference data about scopes, triggers and effects. These are generated from the installed game and are the authoritative reference for exact names.

**Tools.** Paradox Highlight (VS Code syntax highlighting), Arcanum (map and data editor), the official map editor, EU5 Map Maker, Location Definition Tool, GIMP heightmap filter, a community Git guide. See the Modding page of the EU5 wiki.

## 2. Mapping design to mechanism

| Design element | Mechanism in EU5 | Confidence | Notes |
|---|---|---|---|
| New countries (Nilfgaard and the rest of document 02) | Country definitions in `setup/countries` (colour, culture, religion) plus a starting entry under `countries = { countries = { TAG = {...} } }` in `main_menu/setup/start`. Every tag used in setup must have a definition. | Verified | Fields include `capital`, `country_rank`, `government`, `include` templates. |
| Rulers, dynasties, characters at 1000 | `character_db` and `dynasty_manager` in the start files; dynasties and parents must be defined before they are referenced. | Verified | A 1000 start needs invented rulers for every tag: big content task. |
| Population, cultures and religions per location | `define_pop` inside each location: `culture`, `religion`, `type`, `size` (in thousands). | Verified | Every playable location needs pops. |
| Historical events (Aelirenn's uprising, Kovir's independence, Falka's rebellion) | Events in `in_game/events/` with `trigger`, `option`, `fire_only_once`, and `dynamic_historical_event` (tag, date range, monthly chance) for scripted history. | Verified | Good fit for "likely, not forced" anchors from document 01. |
| **Seven Years' War** (Temeria takes Novigrad) | A **situation**: `common/situations`, with `can_start`, `monthly_spawn_chance`, `can_end`, `on_start`, `on_monthly`, `on_ended`. Events with `category = situation` and a namespace matching the situation key. | Verified | See section 3. |
| Senate in Nilfgaard | Probably estates, privileges and laws. | To verify | Open question: is the Senate its own estate, or a set of privileges and a law? |
| Great Sun cult, later state religion | A custom religion, held by a few pops in Nilfgaard at 1000. Becoming the state religion would be scripted through an event or situation. | To verify | Needs the Religion guide and the effect used to change a country's religion. |
| Elves, dwarves, gnomes, halflings | Cultures (and cultural groups) assigned to pops. | To verify | Check whether EU5 has any "race" concept; if not, cultures carry it. |
| Scoia'tael, witch hunts | Rebels or a disaster, plus events. | To verify | EU5 has a Disasters guide, not yet read. |
| Chapter of Mages, Loc Muinne summit | An international organization, or a situation with events. | To verify | The wiki lists an International organizations guide. |
| Witcher schools and mages as bonuses | Traits, modifiers, institutions or buildings. | To verify | Defer until the core is playable. |
| Ages and technology | Advances in `common/advances`, each with an `age` and a `requires` prerequisite. | Verified for advances, **Risk** for ages | The page does not say how ages themselves are defined or whether their dates can change. |
| Start date 1000 | No global start date setting is described on the Setup page; dates appear on individual objects (births, ruler terms, truces). | **Working assumption: changeable** (user-reported; mechanism not yet found) | Where the game picks 1337 and how the 1000 start is registered still has to be found in the game files. |
| The map of the Continent | Official map editor (needs 32 GB RAM or more) or file editing: locations, rivers, heightmap; remove vanilla mountain and volcano decals. | Verified | The biggest single art and data task. |
| Localization and names | `in_game/localization/`; the wiki also has a Mod translation guide. | Verified | Every event, advance and country needs strings. |

## 3. The Seven Years' War as a situation

You asked for a "global event" like the Hundred Years' War. In EU5 the game calls these **situations**.

**How the vanilla Hundred Years' War works** (gameplay wiki): it begins on 1 July 1337 and involves countries with their capital in Western Europe. England and France become enemies and get the Throne of France casus belli on each other for four years. It ends only on victory: one side destroyed or subjugated, or England enforcing the Union with France peace treaty, or France holding England to fewer than four locations in France. While it runs, situations have monthly random events and special actions that involved countries can use, each with a cost, requirements and a cooldown.

**How a situation is defined** (modding wiki): a block named by its key in `common/situations`, with these main fields:

- `can_start` and `monthly_spawn_chance`: when it becomes eligible and the monthly roll to begin
- `can_end`: when it ends
- `visible`: which countries see it
- `on_start`, `on_monthly`, `on_ending`, `on_ended`: effects at each stage
- map colour and tooltip settings for the map mode

A situation that ended on its own will not fire again unless forced with `activate_situation`. There is no date field; start dates are checked in `can_start` with `current_year`. Events shown with `category = situation` need a namespace equal to the situation key.

**First sketch for the Seven Years' War** (all values are ours to choose `[mod]`):

| Part | Proposal |
|---|---|
| Participants | Temeria and Redania |
| Starts | Late 11th century; exact year to be chosen, by `current_year` plus a random monthly chance |
| Goal | Novigrad and the Pontar delta; Redanian capital moves to Tretogor if Temeria wins |
| Other effects | Neighbours (Kaedwen, Aedirn, Cintra and others) get events to join or stay out |
| Ends | Victory by one side, or an enforced peace after seven years |

The two details most likely to differ from my sketch are the war's casus belli and the actions available to participants. Check how the Hundred Years' War does them in the game files.

## 4. Risks

1. **The 1000 start date.** *Update: the user reports the start date can be changed, and the design docs now assume it. The mechanism is still to be confirmed at M2.* The base game is built around 1337: its ages, advances and many start files assume it. The hardest question is whether a start at 1000 needs the age system reworked or can run inside it with a different set of advances. Nobody has confirmed this yet.
2. **Content volume.** Even a small first map needs countries, rulers, dynasties, pops, cultures, religions, localization, flags and a map. The Phase 1 scope in document 02 is the right size to start with.
3. **Old documentation.** Several wiki pages carry "pre-release" or "version 1.0" notes. Use `dump_data_types` and `script_docs` from the installed game as the source of truth.
4. **Unread guides.** Estates, laws, religion, culture and disasters are listed on the wiki but not yet read. The "To verify" rows are guesses until they are.
5. **Compatibility.** Existing EU5 total conversions are described as exclusive playsets that are not Ironman or achievement compatible; expect the same here.

## 5. Prototype plan

Each step has a result you can check in game or in the log.

| Step | Goal | Done when |
|---|---|---|
| M0 | Empty mod loads | The mod appears in the launcher, `error.log` has no new errors |
| M1 | One visible change on the vanilla map | A renamed country or a new event shows in game |
| M2 | Find the start date mechanism | Written note: where 1337 is set and what a start at 1000 needs |
| M3 | One new country (Nilfgaard) with a ruler and pops | It appears and is playable, on the vanilla map at first |
| M4 | A stub situation | A test situation starts and ends on a date and fires one event |
| M5 | Decide the age and advance approach | A short decision note, then the Seven Years' War is built on M4 |

Prototyping on the vanilla map first keeps the map work separate from the rules work.

## 6. Questions to answer from the game files

1. Where is the start date (and the bookmark) defined, and can it be 1000?
2. How are ages defined, and can they be removed or renamed?
3. How do governments, estates and laws fit together? Can a Senate be built from them?
4. How is a religion defined, and which effect changes a country's state religion?
5. Is there a race concept, or do cultures carry that role?
6. Which mechanism creates rebels for the Scoia'tael, and what does the Disasters guide say?
7. How does the vanilla Hundred Years' War define its casus belli and actions?

Do not commit vanilla game files to this repository; keep notes about them instead.

## Sources

- [Modding, EU5 wiki](https://eu5.paradoxwikis.com/Modding)
- [Mod structure, EU5 wiki](https://eu5.paradoxwikis.com/Mod_structure)
- [Setup modding, EU5 wiki](https://eu5.paradoxwikis.com/Setup_modding)
- [Country modding, EU5 wiki](https://eu5.paradoxwikis.com/Country_modding)
- [Event modding, EU5 wiki](https://eu5.paradoxwikis.com/Event_modding)
- [Situation modding, EU5 wiki](https://eu5.paradoxwikis.com/Situation_modding)
- [Situations, EU5 wiki](https://eu5.paradoxwikis.com/Situations)
- [Advance modding, EU5 wiki](https://eu5.paradoxwikis.com/Advance_modding)
- [Map modding, EU5 wiki](https://eu5.paradoxwikis.com/Map_modding)


## Verified in game files (1.4.10, Gate A)

- Start date: a new `bookmark_1000` in `main_menu/common/bookmarks` with its own `setup_folder`; one scenario entry per playable country. The setup folder is a set of numbered files (core, markets, characters, pops, countries, wars, situations ...); `include` lets a file reuse another. Whether an override can remove a location from a country is untested (M2).
- Seven Years' War follows the Hundred Years' War pattern: situation + casus belli + wargoal + generic actions + events. See [Gate A](../plan/03-gate-a.md).
