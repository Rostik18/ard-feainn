# 10. Events, situations and crises

Status: first draft. Scope: the year 1000 start and the following ~270 years.
Tags: `[books]`, `[games]`, `[fan]` (wiki, unverified), `[mod]` (our decision).
Confidence: High / Medium / Low. EU5 mapping: Verified / To verify / Risk.

Assumptions carried from earlier docs: start date 1000 is changeable; four ages (doc 07, decided).

Related: [01-timeline.md](01-timeline.md) (anchor dates), [03-mechanics.md](03-mechanics.md) (events and situations basics),
[04-characters.md](04-characters.md), [05-cultures-religions.md](05-cultures-religions.md),
[06-government-economy.md](06-government-economy.md), [07-technology-ages.md](07-technology-ages.md),
[08-map-provinces.md](08-map-provinces.md), [09-war-armies.md](09-war-armies.md).

---

## 1. Core problem

Docs 01 to 09 describe a world. This doc describes **what happens in it** over 270 years. Canon only fixes a few dates
(Aelirenn's uprising, Falka, the Northern Wars). Everything else must be invented, in a game that plays itself for
decades between player decisions. Three tasks:

1. Put the **canon anchors** into the game so that the world feels like the Witcher universe, without forcing history.
2. Add **mod-invented content** for the many empty decades (generic events, local events, flavour).
3. Keep the volume small enough for one developer, so we budget events (section 9).

---

## 2. EU5 toolkit (from the modding wiki and guides)

Verified on the EU5 modding wiki unless marked otherwise. Several wiki pages say they were written for a pre-release
or early version, so check against the installed game (`script_docs`, `dump_data_types`).

### 2.1 Events

| Element | Details | Confidence |
|---|---|---|
| **Files** | `in_game/events/`, subfolders allowed | Verified |
| **IDs** | `namespace.number`, number 1 to 9999; declare the namespace at the top of each file | Verified |
| **Types** | `country_event` (default), `location_event`; others exist (`exploration_event`, `age_event` reserved for the base game's age event) | Verified |
| **Category** | `situation_event`, `io_event` (international organisation), `disaster_event`: sets the icon | Verified |
| **Main fields** | `title`, `desc` (may use `first_valid`, `random_valid`, `triggered_desc`), `trigger`, `immediate`, `option` blocks (`name`, `trigger`, `ai_will_select`, `ai_weight`, `historical_option`), `after`, `fire_only_once`, `hidden`, `major` with `major_trigger` (sends the event to other countries), `outcome`, `image`, `weight_multiplier` | Verified |
| **Scheduling** | `dynamic_historical_event = { tag = X from = date to = date monthly_chance = N }` (pair with `fire_only_once`); `on_actions` event lists; `trigger_event_silently` / `trigger_event_non_silently` effects | Verified |
| **Scopes** | `save_scope_as` in `immediate`; `scope:from` for the originator of a major event | Verified |
| **Not covered by the wiki page** | Localization file format, full `on_actions` syntax, full scope list | To verify |

### 2.2 Situations

Described in doc 03, section 3, and the wiki's Situation modding page.

- Fields: `can_start`, `monthly_spawn_chance`, `can_end`, `visible`, `on_start`, `on_monthly`, `on_ending`, `on_ended`,
  map colours, tooltip, legend, optional `.gui` panel (`gui/panels/situation/<key>.gui`).
- Situations hold variables and are a valid scope; `activate_situation` and `end_situation` force changes.
- Events with `category = situation` need a namespace equal to the situation key.
- **Several situations can run at once for a country**, unlike disasters `[EU5, dev diary]`.
- A vanilla example: the Hook and Cod Wars are a situation that starts from a succession gap, makes the player pick a
  side, and ends when one side reaches **20 points** earned through events `[EU5, guides]`. This **point-race model** is
  a good template for our wars of succession and civil conflicts `[mod]`.
- The wiki does not describe how countries "join" a situation beyond `visible`, nor special actions in detail. **To verify**
  by reading the vanilla Hundred Years' War files.

### 2.3 Disasters and crises

- Disasters are almost always negative, tied to one country, **one at a time** per country, either **historical
  narratives** (War of the Roses) or **generic** ones (Court and Country, Religious Turmoil). Each has triggers, unique
  player actions and ways to resolve it `[EU5, dev diary]`.
- The Disasters modding guide has not been read (the wiki lists it; **To verify**).
- Self-inflicted crises in vanilla: inflation, bankruptcy, estate revolts, coalitions, succession disputes `[EU5, guides]`.
  All are reusable as generic Witcher crises.

### 2.4 What this means

| Need | Best vehicle |
|---|---|
| A big multi-country war with ongoing choices (Seven Years' War, Northern Wars) | **Situation** |
| A bad thing that happens to one realm (Falka's rebellion in Redania, a witch-hunt crisis) | **Disaster** (if moddable) or a situation limited by `visible` |
| A single scripted historical moment (Thanedd coup, birth of a character) | `dynamic_historical_event` |
| A decision chain with consequences (Senate dissolution, Great Sun becoming state religion) | Event chain with `option` choices, started by a decision or a situation |
| Flavour, monsters, local colour | Random event pools through `on_actions` and `weight_multiplier` |

---

## 3. Design principles

1. **Likely, not forced.** Canon events are anchors that the game nudges, not scripts (doc 01, section 4). A canon event
   fires only if its **conditions** hold, with a monthly chance inside a date window. If the player changes history,
   canon events can fail or change.
2. **Conditions over dates.** Use `from`/`to` windows and conditions (who owns what, who rules, religion share) rather than
   exact dates, so the world can diverge.
3. **Tiers of content** (section 5): Tier 1 situations, Tier 2 event chains, Tier 3 flavour and local events, Tier 4
   generic pools. Build tiers 1 and 2 first.
4. **Choices matter.** Every anchor event offers at least two real options with different long-term effects. Options use
   `historical_option = yes` on the canon path, which lets the AI prefer history `[EU5 wiki]`.
5. **Characters drive stories.** Mages, witchers, rulers and dynasties (doc 04) are the protagonists; events use the
   character system for spawns and fates, so late-game canon people can appear through bridge lineages.
6. **Consistency with systems.** Events should use the mod's own systems: Senate laws (doc 06), cult spread (doc 05),
   institutions (doc 07), unit unlocks and mage support (doc 09), map choke points (doc 08).
7. **Honest uncertainty.** Every invented event is tagged `[mod]` in comments and in this doc; canon events keep their
   source tags and confidence.

---

## 4. Event system plan

### 4.1 Namespaces

One namespace per system, so IDs stay short and the files stay navigable. All names are working names `[mod]`.

| Namespace | System | Examples |
|---|---|---|
| `af_start` | Opening events per start country | "The Kingdom on the Alba" (Nilfgaard) |
| `af_age` | Age transition and institution events | Age I to II, "The Chapter convenes" |
| `af_swy` | Seven Years' War situation | Declaration, Novigrad choices |
| `af_aelirenn` | Aelirenn's uprising | Shaerrawedd |
| `af_falka` | Falka's rebellion | Redania and Temeria |
| `af_nilf` | Nilfgaard: Senate, Torres, Great Sun | The Torres moment |
| `af_north` | Northern wars chain | Ebbing 1239, First, Second, Third Wars |
| `af_mage` | Chapter, academies, witch hunts, Thanedd | |
| `af_witcher` | Schools, contracts, monsters | Kaer Morhen, Kaer Seren |
| `af_elf` | Elves, dwarves, Scoia'tael | Decline, guerrillas |
| `af_skel` | Skellige: Moot, raids, Elder Blood | |
| `af_gen` | Generic pools | Famine, plague, succession, monsters |
| `af_end` | Epilogue and game-event tie-ins | 1270 to 1272 |

### 4.2 Naming and localization

- Event keys: `namespace.number`; localization keys: `<event>.t` (title), `<event>.d` (description), `<event>.a`, `.b`, `.c`
  (options). Fixed pattern for easy search `[mod]`.
- First language: **English**. A Ukrainian translation can follow later (see decision 7).
- All text must be original; no copying from the books, games or the show (README policy).

### 4.3 Event skeleton (illustrative)

Based on the wiki's field list; exact placement of fields must be checked against the game's `script_docs`.

```
namespace = af_aelirenn

af_aelirenn.1 = {
    type = country_event
    dynamic_historical_event = {
        tag = <a northern or elven tag>
        from = 1055.1.1
        to = 1080.1.1
        monthly_chance = 4
    }
    fire_only_once = yes
    title = af_aelirenn.1.t
    desc  = af_aelirenn.1.d
    option = { name = af_aelirenn.1.a historical_option = yes }
    option = { name = af_aelirenn.1.b }
}
```

---

## 5. Catalogue: situations and chains

Legend: **S** situation, **C** chain (several events), **H** historical one-off, **D** disaster (if moddable).
Ages from doc 07: I = 1000 to 1100, II = 1100 to 1180, III = 1180 to 1240, IV = 1240 to 1272.

### 5.1 Tier 1: situations and disasters

| ID | Name | Type | Age | Participants | Start condition (idea) | Core mechanic | Basis |
|---|---|---|---|---|---|---|---|
| S01 | **Seven Years' War** | S | I (late 11th c.) | Temeria, Redania; neighbours join or stay out | Both realms strong, Novigrad rich, border tension; date window plus monthly chance | Point race (like Hook and Cod) or war-score race; goal Novigrad and the Pontar delta; capital shift for the loser | `[fan]` Low; decided important (doc 02) |
| S02 | **Aelirenn's Uprising** | S or D | I (~1060s) | Elven lands, northern realms | Elven pressure high, human expansion near Shaerrawedd | Elf rebels rise; outcome either massacre (canon, default) or elven revival; permanent effect on elf numbers and human-elf opinion | `[books]` mention, `[fan]` details; Medium |
| S03 | **Rise of the Great Sun** | C | I to III | Nilfgaard | Alba cult adherence thresholds, strong ruler, Senate support | Spread mechanic then decision to make it state religion (doc 05) | `[mod]` |
| S04 | **The Senate and the Crown** | C | II to III | Nilfgaard | Conquest progress, crown power, Senate strength | Dissolve or break the Senate, or keep it; player-triggered (doc 06) | `[fan]` Low; `[mod]` |
| S05 | **Kovir's Independence** | S | II (1140s) | Redania, Kovir | Redanian tax on Kovir, Kovir wealth | A rebellion-war ending in a Treaty of Lan Exeter | `[fan]` Medium |
| S06 | **Falka's Rebellion** | D | II (~1150) | Redania, Temeria | Dynastic instability and a rebel claimant | Rebel princess storyline; occupation, the cost of civil war | `[books]` mention, `[fan]` Medium |
| S07 | **The Mage Schism / Chapter Crisis** | S | II to III | Realms with courts mages; the Chapter | Chapter law, mage influence, church hostility | Neutrality vs service, split of mage factions (doc 09 neutrality pact) | `[mod]` |
| S08 | **The Northern Wars** | S (three parts) | IV (1239 to 1272) | Nilfgaard, the Four Kingdoms, Skellige, elves | 1239 Ebbing annexation, then thresholds | Phases: annexations, First War (1263), Second War (1267), Third War (1271) | `[fan]` High for the dates |
| S09 | **Rise of the Eternal Fire** | S | IV | Redania, Novigrad | Kreve clergy strength, anti-magic mood | New religion appears; witch hunts; pressure on mages and non-humans (doc 05) | `[games]` Medium; `[mod]` |
| S10 | **The Kingslayers and Loc Muinne** | S | IV (1271) | Aedirn, Temeria, Kaedwen, Nilfgaard, the Lodge | Late-game state | Assassinations, failed summit, spread of witch hunts (doc 01 section 2.4) | `[games]` High |
| S11 | **The Elven Decline / Scoia'tael** | D | III to IV | Elves, dwarves, human realms | Human-elf hatred high after Aelirenn | Guerrillas as rebels; human reaction ranges from pogroms to peace | `[games]` / `[mod]` |
| S12 | **The Usurper's Wars** | S | III to IV (~1230s to 1250s) | Nilfgaard and the southern realms | A strong non-dynastic commander | Coup, conquest of Metinna, Nazair, Maecht (doc 01) | `[fan]` High |

### 5.1a Planned disasters (owner request, Dec 2026)

Vanilla `common/disasters` was deleted from the mod (it referenced vanilla religions and ages), so **all disasters are ours**. File format (verified from the vanilla readme before deletion): `image`, `monthly_spawn_chance`, `can_start`, `can_end`, `modifier`, plus events with the `disaster_event` category. One disaster per country at a time.

| ID | Disaster | Scope | Idea | Tier |
|---|---|---|---|---|
| D1 | **Wild Hunt** (Eredin's riders) | A realm in the north, any age, rare | Spectral raiders strike a country: pop loss, army morale penalty, omens. Ends by an event chain or after a set time. Recurs on a low spawn chance. | 1 |
| D2 | **Conjunction of the Spheres echoes** | A location or region (Continent, any age) | Planar rifts: monsters appear, witcher contracts spike, mage unrest. A local reminder of the original Conjunction (230 B.R.). Fires more often near ancient ruins. | 1 |
| D3 | **Plague (Catriona)** | Port countries, ages 2 and 3 | Deadly sickness from the sea: pop loss in ports, trade penalty. Can use the disease system. | 1 |
| D4 | **Witch hunts** | Realms with mage persecution, age 3 and 4 | Crisis between crown and mages: stability penalty, flight of mages, possible Scoia'tael-style rebels. Ties to the Eternal Fire. | 2 |
| D5 | **Great famine / long winter** | Northern realms | Harvest failure: food and pop penalties. Preview of the White Frost at the campaign end. | 2 |
| D6 | **Nilfgaardian succession crisis** | Nilfgaard | Senate against the crown after a ruler's death. | 2 |
| D7 | **Falka's rebellion** | Redania, age 3 or 4 | Civil war from the Redanian canon; see C-chains. | 1 |
| D8 | **Monster infestation** | Any frontier region | Local monsters (leshen, griffin, drowner packs) until a witcher arrives; fed by the witcher company system. | 3 |

Technical notes for the implementer: age gating uses `current_age`; disasters must name only our own tags, cultures and religions; the **Eternal Fire** and **Great Sun** are checked with `religion:` triggers.

### 5.2 Tier 2: event chains

| ID | Name | Age | What happens | Link |
|---|---|---|---|---|
| C01 | **Witchers Appear** | I | The first witcher schools form; realms may hire or ignore them; Kaer Morhen and others are founded | Doc 04, 09 |
| C02 | **Berric's Union (Lyria and Rivia)** | II (1113) | Two realms unite through marriage or war; cultures merge (doc 05) | `[fan]` Low |
| C03 | **Dol Blathanna Falls** | II | Aedirn conquers the elven valley; elves lose a core homeland | `[books]` / `[fan]` |
| C04 | **Torres and the Empire** | II to III | The emperor's claim, the Sun cult as state religion, imperial title | Doc 05, 06 |
| C05 | **The Cintran Succession** | III | Calanthe's marriage and line; Elder Blood fate | `[fan]` Medium |
| C06 | **Fergus and the Fall of Etolia** | III (1216) | Nilfgaard subdues Etolia and Gemmera; Vicovaro joins | `[fan]` Medium |
| C07 | **Schools in Peril** | II to III (~1170s) | Griffin school destroyed at Kaer Seren; Kaer Morhen attacked | `[fan]` Low |
| C08 | **Ebbing and the First Annexations** | IV (1239) | Nilfgaard annexes Ebbing, then moves on | `[fan]` High |
| C09 | **The Thanedd Coup** | IV (1267) | Lodge of Sorceresses forms; assassination; Second War | `[books]` High |
| C10 | **Sodden Hill** | IV (1263) | The mage-and-army battle (doc 09) | `[books]` / `[fan]` |
| C11 | **Peace of Cintra** | IV (1268) | The treaty and its terms | `[books]` High |
| C12 | **Salamandra and the Frost** | IV (1270) | Conspiracy around witchers and mutation; hint of the games' plot | `[games]` Medium |
| C13 | **Novigrad's Fate** | I to IV | The city passes between Redania, Temeria and free status; church seat | Doc 06 |
| C14 | **Skellige Moot** | any | Succession of the Skellige king; clan events | `[games]` Medium |
| C15 | **Age transitions** | I to II, II to III, III to IV | Narrative events that mark each age; show what is new (institutions, units) | Doc 07 |

### 5.3 Canon anchors by age (summary for planning)

| Age | Anchors (doc 01) |
|---|---|
| I (1000 to 1100) | Witcher schools (late 10th c.), Aelirenn (~1060s), Vesemir's birth (1095, character), Seven Years' War (late 11th c.) |
| II (1100 to 1180) | Berric (1113), Kovir (1140s), Cregennan and Lara (~1140 to 1150), Falka (~1150), Torres before 1150s, Griffin and Kaer Morhen (1169 to 1170s), Yennefer (1173, character) |
| III (1180 to 1240) | Fergus (1216), Emhyr's birth (1220), the Usurper (1230s), Calanthe and Roegner (1235 to 1237) |
| IV (1240 to 1272) | Ebbing (1239), Usurper's conquests (1250s), Emhyr (~1257), Ciri (~1252), First War (1263), Thanedd and Second War (1267), Brenna and Peace of Cintra (1268), game events (1270 to 1272) |

Conflicts in the dates (Lara and Cregennan 1060 vs 1140; Torres timing; the Senate's end) are handled by **loose windows** and
conditions (doc 01 section 3, doc 06 section 2.3).

---

## 6. Mod-invented content

Canon leaves 270 years mostly empty, so we add **original** events, in these groups (all `[mod]`).

### 6.1 Opening events

On the start date each major country gets a short, in-fiction opening event that sets the scene and offers early choices
(for example, Nilfgaard: ally with a river lord, sponsor the Sun cult, or build the Senate's favour). These replace a
tutorial and show how mod-specific systems work.

### 6.2 Age and institution events

Each age transition and each institution spawn (doc 07, section 6) gets a narrative event, for example "The Chapter
convenes", "The Legions are raised", "Dwarven forges at Mahakam". These explain progress in the setting's terms.

### 6.3 Witcher contracts and monsters (Tier 3)

Short local events: a monster threatens a location, the ruler can hire a witcher company, send troops or ignore it.
Effects: development, control, unrest, a small gold cost, a chance to meet a witcher character (doc 04). The monster set
comes from the bestiary themes of the books and games, written in original text `[mod]`.

### 6.4 Magic and church events

Court-mage requests, academy foundations, failed experiments, curses and church reactions, plus witch-hunt escalation
(docs 05, 09). These raise tension between mages and the church long before the Eternal Fire exists.

### 6.5 Succession and dynastic events

Dynastic crises are the best generic story engine in EU5 (Hook and Cod, vanilla succession disputes). For us: Elder Blood
claims in Cintra, Temerian and Redanian rival lines, Nilfgaard's imperial succession (doc 04). Use the **point-race model**.

### 6.6 Economy and nature

Grain famine in Redania, Pontar floods, Mahakam mining accidents, Novigrad market panics, Alba storms (docs 06, 08).
Small, frequent, and tied to goods and locations.

### 6.7 Elves, dwarves, Skellige

- Elves: refugee waves, abandoned forts, Brokilon incidents, elven council debates (doc 05).
- Dwarves: forge discoveries, mountain pass closure after Shaerrawedd (doc 01), dwarf-human trade deals.
- Skellige: Moot elections, raids, Hemdall and Heulyn myths, longship launches.

### 6.8 Game-event tie-ins (end of the campaign)

The games' plot elements are **late-campaign material**, 270 years after the start (doc 01 section 2.4). Planned as an
optional crisis chain that begins about 1270 (`af_end`): Salamandra, the Kingslayers, Loc Muinne, witch hunts, the
Third Northern War. The campaign does not stop in 1272, so this chain ends with an open epilogue rather than a game over.
An option to turn the chain off or keep it light should exist for players who want a pure sandbox.

---

## 7. Control over history

| Feature | Idea | Confidence |
|---|---|---|
| **Historical bias** | Options marked `historical_option` for the canon path; the AI favours them `[EU5 wiki]` | Verified |
| **Free history mode** | A game rule that disables or randomises canon anchors; implement through a trigger that checks a rule | To verify (game rules in files) |
| **Event frequency** | A rule that scales the monthly chance of generic events | To verify |
| **Variables** | Store world-history flags (for example `af_swy_novigrad_owner`) so later events adapt to what actually happened | Verified (situations hold variables) |
| **Fate of canon characters** | If history diverges, bridge lineages (doc 04) can still produce the late-game characters, or not | `[mod]` |

---

## 8. Dependencies and order of work

| Order | Task | Needs |
|---|---|---|
| 1 | M4 stub situation (doc 03 prototype) | Prototype M0 to M3 |
| 2 | S01 Seven Years' War with one test event | M4 |
| 3 | Age transition events and one institution event | Doc 07 files |
| 4 | Nilfgaard chain (S03, S04, C04) | Doc 05 and 06 mapping |
| 5 | Northern Wars (S08, C08 to C11) | Doc 09 units |
| 6 | Generic pools (contracts, succession, economy) | Characters and goods |
| 7 | Game tie-ins (S10, C12) | Everything above |

---

## 9. Volume budget

Rough targets for a first playable version, to stay realistic for one developer `[mod]`:

| Group | Target number of events |
|---|---|
| Situations (Tier 1) | 6 to 8, each with 5 to 15 events |
| Chains (Tier 2) | 10 to 15, each with 3 to 6 events |
| Opening and age events | 15 to 25 |
| Generic pools (Tier 3 and 4) | 40 to 80 |
| **Total** | about **250 to 400 events** for v1 |

Every event needs localization (title, description, options), so the real work is about three times the count in text
entries. Start with 30 high-quality events, then grow.

---

## 10. Decisions to take

| # | Question | Recommendation |
|---|---|---|
| 1 | Canon anchors | Likely-not-forced: windows plus conditions, `historical_option` on canon paths |
| 2 | Situations vs disasters | Situations for multi-country wars; disasters for single-country crises if moddable |
| 3 | Seven Years' War model | Point race with events, as in Hook and Cod, plus normal war |
| 4 | Namespace plan | The 13 namespaces in section 4.1 |
| 5 | Free history | A game rule, if the files allow it |
| 6 | Game tie-ins | Late optional chain, off or light on request |
| 7 | Languages | English first, Ukrainian later if wanted |
| 8 | v1 event count | 30 high-quality events first, grow towards 250 to 400 |

## 11. Open questions to answer from game files

1. How exactly is the vanilla Hundred Years' War built (casus belli, actions, ending)? Copy its structure for the Seven Years' War.
2. Can we define **disasters**? How are triggers, player actions and resolution scripted?
3. How do countries "join" a situation, and how are special situation actions defined?
4. What are the base game's `on_actions` and which ones fit (monthly pulses, ruler death, war start)?
5. Can game rules be added to switch history on or off?
6. What is the localization file format and the naming rules?
7. How do `dynamic_historical_event` and `fire_only_once` behave in a 1000 start?
8. Can events create characters, dynasties and rebels (Scoia'tael, Falka) at runtime?
9. How large can the event set be before load time or save size suffers?

## 12. Sources

- EU5 wiki, "Event modding": event types, fields, `dynamic_historical_event`, chaining, overriding.
- EU5 wiki, "Situation modding": fields, lifecycle, map modes, `activate_situation`, event category.
- Paradox developer diary (Tinto Talks 42): disasters versus situations.
- Deltia's Gaming, Hook and Cod Wars guide: point-race situation example.
- Guild Order, late-game crises: self-inflicted crises, succession.
- Docs 01 to 09 for dates, characters, religion, economy, ages, map and war.

Dates and canon events keep the confidence tags of doc 01 (mostly `[fan]`, Low to Medium for the early period).
All EU5 field names come from the wiki and are **To verify** against the game's own documentation.


## Verified in game files (1.4.10, Gate A)

- Event format: `events/readme.txt` (namespace first; types country/location/unit/exploration/age event; `dynamic_historical_event = { tag from to monthly_chance }`; options with `ai_chance`). On-actions: `common/on_action/on_actions.info`.
- Localisation: `main_menu/localization/english/<topic>/*_l_english.yml` (UTF-8 BOM, `l_english:`, keys like `ns.1.title`); `in_game/localization` holds only script-system strings.
- Situations: 23 files; special actions in `common/generic_actions` with `type = situation`; disasters: 40 event files in `events/disaster`.
- Hard dates exist inside vanilla content; we do not keep those files.
