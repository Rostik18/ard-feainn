# 06. Government, the Senate, economy, cities, resources, trade and roads

Status: first draft. Scope: the year 1000 start and the following ~270 years.
Tags: `[books]`, `[games]`, `[fan]` (wiki, unverified), `[mod]` (our decision).
Confidence: High / Medium / Low. EU5 mapping: Verified / To verify / Risk.

Related: [02-world-state-1000.md](02-world-state-1000.md), [03-mechanics.md](03-mechanics.md),
[05-cultures-religions.md](05-cultures-religions.md).

---

## 1. Core problem

Canon gives us almost no economics. What it does give is a few strong **images**: Nilfgaard as an
absolute empire with a secret police, Novigrad as the trade heart of the North, Redania as the granary of the
Continent, Mahakam as the source of the best iron, the Pontar as a highway of trade and a cause of wars. The mod
needs a working economy from 1000, so we **project** these images backwards and mark every number `[mod]`.

The EU5 economy is the most complex part of the game (population classes, markets, goods, control, roads).
This doc maps the Witcher world onto it at design level. Exact script work is blocked until we read the game files
(section 9).

---

## 2. Government

### 2.1 Canon

| Realm | Facts | Source / confidence |
|---|---|---|
| **Nilfgaard (13th c.)** | Absolute emperor; secret police and military intelligence watch the nobles. Provinces run by governors; some lands keep local kings as formal "advisors". | `[fan]` / `[games]` Medium |
| **Nilfgaard (earlier)** | The **Senate** began as a council of advisors to the monarchs, grew into a legislative body, and **Torres var Emreis overthrew it** and took absolute power. One source places this in the early 12th century, while our doc 01 puts Torres and the Great Sun before the 1150s. | `[fan]` Low; **conflict logged** |
| **Administration** | Three units: **Province** (governor), **Palatinate** (palatine), **Prefecture** (a city and its land, prefect). Provinces split into "marches". The Empire has more than a dozen provinces. Maecht, Lyria and Rivia keep local monarchs under governors. | `[fan]` Medium |
| **Temeria** | King holds titles (King of Sodden, Sovereign of Pontar and Mahakam, Senior Protector of Ellander and Brugge); powerful dukes; a constable commands the army. | `[games]` Medium |
| **Redania** | Capital Tretogor is an administrative city, not a trade city. | `[fan]` Medium |
| **Novigrad** | Free city, not part of a kingdom in the games; the trade and church centre. | `[games]` High |
| **Skellige** | Clans under jarls; a king chosen by the Moot (assembly). | `[books]` / `[games]` High |
| **Dwarves** | Mountain holds with their own leadership. | `[books]` Low detail |

### 2.2 The mod's government plan

Decided in doc 02: **Nilfgaard is a monarchy with a strong Senate** at 1000 `[mod]`. This gives the Nilfgaard
campaign a built-in arc: the Senate is strong early, and Torres-era centralisation turns Nilfgaard into
the absolute empire the player knows.

| Realm | Government at 1000 | Notes |
|---|---|---|
| Nilfgaard | Monarchy, strong Senate (oligarchic power structure) | Senate is an estate with veto-like power over succession and war. |
| Nordling kingdoms | Feudal monarchy; strong nobility and a mother-goddess-aware clergy | Dukes and barons as the main estate. |
| Novigrad | Free city with a council of merchants and temple | Becomes the Eternal Fire seat later. |
| Skellige | Tribal clan monarchy with the Moot | Elective ruler. |
| Dwarf holds | Tribal or guild-like holds | Craft-focused. |
| Elven lands (Dol Blathanna) | Council-led Aen Seidhe realm | Declining. |
| Metinna and southern realms | Monarchies and tribal chiefdoms | Differ per realm. |

### 2.3 Nilfgaard's arc: from Senate to Emperor

This is a good use of the game's mechanics: a state that **starts with a strong estate and ends without it**.

1. **1000:** weak crown, strong Senate. Conquest needs Senate approval and funding.
2. **Expansion phase:** conquests give the crown loot, clients and a military base independent of the Senate.
3. **Crisis:** a Senate-vs-crown event chain (the "Torres moment") where the ruler can **dissolve or break the
   Senate**, adopt the Great Sun as state religion (doc 05, section 5.1) and move to autocracy. Failure means a
   republican drift or civil war. The player chooses, so the outcome is not scripted `[mod]`.
4. **Imperial phase:** autocracy, the Emperor as head of the Church, provinces and governors, secret police
   (Imperial Military Intelligence) as a government mechanic.

The Torres timing conflict (early 12th century vs before 1150s) is irrelevant in play because the event is
**player-triggered with conditions**, not date-forced. We keep the conditions loose: strength, conquest,
religious adherence, Senate support.

### 2.4 Mapping to EU5

From public guides (confidence **To verify** against game files):

- **Government types (tier 1):** Monarchy, Republic, Theocracy, Tribal `[EU5, guides]`.
- **Power structure (tier 2):** Autocracy, Oligarchy, Democracy. Autocracy raises Crown Power and cuts estate
  influence `[EU5, guides]`.
- **Regional administration:** Centralised, Decentralised, Federal `[EU5, guides]`. Useful for the imperial
  "province with local king as advisor" model (a federal/decentralised setup).
- **Military, economy tiers:** Standing Army, Feudal Levies, Mercenary Focus; Mercantilist, Free Trade, Guild
  Economy `[EU5, guides]`.
- **Laws:** Estate, Tax, Military, Economic, Social categories; each change costs stability `[EU5, guides]`.
  A law like "Favor the Estates / Favor the Ruler" maps well onto Senate vs Emperor.
- **Crown Power and estates:** reforms need Crown Power; estate satisfaction affects rebellion `[EU5, guides]`.

Mapping choices:

| Idea | EU5 mechanism | Confidence |
|---|---|---|
| Strong Senate at 1000 | Oligarchy power structure plus a strong estate setting | To verify |
| Dissolving the Senate | Reform or event that removes/weakens an estate and moves to Autocracy | To verify; **Risk** if estates are hardcoded |
| Marches and prefectures | Subject types, locations and regions, not new game objects | To verify |
| Local kings as "advisors" | Subject type with a custom label | To verify |
| Secret police | Cabinet or institution-like modifier, or flavour event chain | To verify |

If new estates cannot be added, we rename and restyle an existing estate (for example the nobility becomes the
Senate in Nilfgaard) `[mod]`.

---

## 3. Economy at 1000

### 3.1 Principles

- Use EU5's own economy as the engine; our work is **content** (goods, locations, buildings, names) not rules.
- Canon gives **identity**, not numbers. Numbers are balanced by playtest.
- The starting economy should be small and early-medieval. The Witcher North of 1000 is young and the Landings
  were only ~240 years ago `[fan]`, so towns are few and mostly agrarian.

### 3.2 Regional economic roles (all projected, `[mod]` unless noted)

| Region | Role | Basis |
|---|---|---|
| **Redania** | Grain basket; fine horses; river trade on the Pontar | "Granary of the Continent", steeds, Pontar highway `[fan]` Medium |
| **Temeria and Velen** | Mixed farming, river trade on the Pontar, Ribbon and Yaruga; Mahakam trade link | Pontar and tributaries as "highways for valuable trade" `[fan]` Medium |
| **Mahakam** | Iron, steel, stone, craft | "Best iron and steel in the world" `[fan]` Medium |
| **Kovir and Poviss** | Minerals (Dragon Mountains), later finance | Mineral wealth `[fan]` Medium; finance is a later canon trait, so for 1000 only mining and northern trade `[mod]` |
| **Skellige** | Seafaring, fishing, raiding, shipbuilding | Seafaring clans `[fan]` / `[games]` High |
| **Nilfgaard and the Alba** | Grain, river trade on the Alba, later food exports to the North | Food sold to the North after the Peace of Cintra `[fan]` Medium; early-period version is `[mod]` |
| **Toussaint** | Wine and luxury agriculture | Duchy known for wine `[games]` High; at 1000 the duchy may not exist, so it is `[mod]` |
| **Metinna and Maecht** | Horses, caravans, pastoral trade | Nomads turned traders `[fan]` |
| **Elven lands** | Forest goods, crafts; the elves decline as humans expand | `[mod]` |
| **Cintra** | Coastal port trade between the Sea and the Pontar mouth | `[mod]` |

### 3.3 Population classes

EU5 models the economy through population: guides name Nobles, Clergy and Laborers (plus burghers, peasants and
others) with their own income and political weight `[EU5, guides]`. Mod implications:

- The early world has **many peasants, few burghers**; towns grow through play.
- The Senate (Nilfgaard) and the dukes (North) are nobility-derived powers.
- Dwarven communities and elven craftsmen are small special pop groups, tied to culture (doc 05).
- Mages and witchers are **characters and institutions**, not population classes (doc 04).

---

## 4. Great cities

Which cities exist at 1000 is mostly our call. Known canon cities are 13th-century. For each we choose
**exists at 1000 / founded later / invented placeholder**.

| City | Canon role | At 1000 (proposal) | Notes |
|---|---|---|---|
| **Nilfgaard** | Capital of the Empire; Imperial Palace and Citadel | Yes, a small royal city | Starting city of the Nilfgaard campaign `[mod]` |
| **Novigrad** | Great trade city, economic heart of the North, built over an older elven city | Yes, growing; contested in the Seven Years' War | Becomes the Eternal Fire centre later. See doc 01. |
| **Oxenfurt** | University town; later Academy | Small river town at 1000; Academy later `[mod]` | Date of the Academy is unknown; **Low**. |
| **Tretogor** | Redanian capital, administrative | Yes, royal seat | Not a trade city `[fan]` |
| **Vizima** | Temerian capital on an island in Lake Vizima | Yes | Old Vizima as a later non-human ghetto `[games]` |
| **Cidaris** | Northern realm's seat | Yes | Detail unknown |
| **Ellander** | Largest Melitele sanctuary | Yes, as a holy site | `[games]` |
| **Mahakam holds** (e.g. Gors Velen as a place name) | Dwarven mountain community | Yes | `[fan]` |
| **Gweision Haul** | Magic academy in the Empire | Not at 1000 | Later; Aretuza (north) exists since 839 `[fan]` |
| **Braibant** | Imperial military academy | Not at 1000 | Later `[mod]` |
| **Kaer Morhen** | Witcher keep in the Kaedweni mountains | Possibly; the order is new at 1000 `[fan]` | See doc 04. |
| **Cintra** | Coastal kingdom; Elder Blood dynasty seat | Yes | `[games]` |
| **Skellige ports** (Kaer Trolde, Ard Skellig) | Clan seats and ports | Yes | `[games]` |

Design principle: **fewer, larger-feeling cities** with strong identity rather than a long list. A small set of
named "great cities" should have special buildings (for example the Oxenfurt Academy site, Novigrad's market,
Ellander's sanctuary) `[mod]`.

---

## 5. Resources and goods

EU5 builds the economy on goods produced by Resource Gathering Operations (RGOs) and workshops, and traded
across markets `[EU5, guides]`. The base game list of goods is Earth-centred, so a total conversion reuses
most of them and adds a few Witcher ones.

### 5.1 Reuse from the base game (To verify names in game files)

Grain, livestock, fish, timber, stone, iron, copper, salt, wine, wool, cloth, furs, horses, leather, weapons and
armour, naval supplies. These cover almost everything in canon `[mod]`.

### 5.2 Possible Witcher-specific goods (all `[mod]`)

| Good | Why | Where |
|---|---|---|
| **Dwarven steel** | Canon "best iron and steel in the world" | Mahakam |
| **Monster parts / alchemical reagents** | Witcher-flavoured trade and a use for witchers | Wilds, Brokilon edge, swamps |
| **Dimeritium** | Anti-magic metal; sensitive, rare | Mahakam, northern mountains; late-game or off by default `[fan]` |
| **Mandrake and herbs** | Alchemy and healing; fits Melitele's healers | Forests, marshes |
| **Elven goods** | Crafts and fine cloth | Dol Blathanna |
| **Skellige mead and sea goods** | Fits culture identity | Skellige |

Keep this list small. Each new good needs prices, pops, buildings and localisation. Prefer reusing vanilla goods
with renamed text where a canon item is close (for example "dwarven steel" as a renamed steel).

### 5.3 Location setup

EU5 setup assigns resources per location `[EU5, doc 03]`. Plan: derive the Witcher map's goods from the regional
roles in 3.2 and from the physical geography (mountains, rivers, coast). The geography is covered in doc 02.

---

## 6. Trade

### 6.1 Canon trade geography

- **Pontar:** separates the "northern" and "southern" Northern Kingdoms; its crossings cause many wars; it is
  the highway for Redania's trade `[fan]` Medium.
- **Pontar tributaries (Ribbon, Yaruga):** valuable trade highways in Temeria `[fan]` Medium.
- **Yaruga:** flows west to the sea; marks the later Nilfgaardian boundary `[fan]` Medium.
- **Alba:** Nilfgaard's river; lower Alba is the cradle of the Empire `[fan]`.
- **Amell Mountains:** divide the North from Nilfgaard; the mountain pass is a strategic corridor
  (the Amell Pass is the route through which Nilfgaardian armies entered; for the mod it is a **choke point and
  trade gate**) `[games]` Medium.
- **Sea routes:** Skellige and the northern ports; Novigrad as the harbour city `[games]`.
- **Dragon Mountains:** northern minerals feeding Kovir and Poviss `[fan]`.

### 6.2 Market design

| Idea | Proposal |
|---|---|
| Market centres | **Novigrad** (North, river and sea), **Nilfgaard** (South, Alba), **Mahakam** or Gors Velen as a specialist metal market, **Skellige** as a sea market, **Kovir** as a northern market `[mod]` |
| Trade gates | Amell Pass and the Pontar crossings; both modelled via location control and road quality |
| Trade war | The Seven Years' War is the economic context: Novigrad's market passes to Temeria `[mod]`. See doc 01 and doc 03. |
| North-South trade | Grain from Redania and Nilfgaard meets Mahakam's steel; this encourages alliances and wars around the Pontar |
| Imperial trade | After conquest, the Empire's food exports to the North give the late-game "Peace of Cintra" economy `[fan]` |

### 6.3 Mapping to EU5

- EU5 has **markets** that "expand and retract" with **Market Attraction** and **Market Protectionism**; you need
  a market to trade and can only trade within range `[EU5, guides]`.
- Trade income depends on buying and selling across markets; longer or less secure routes lower margins
  `[EU5, guides]`.
- Economic government tiers (Mercantilist, Free Trade, Guild Economy) shape trade `[EU5, guides]`.
- Details about trade goods, merchants and shipping are **unknown** (the sources do not cover them). **To verify**
  from the game's developer diary and files.

---

## 7. Roads and infrastructure

### 7.1 EU5 roads (from public guides)

- Roads are built from the region menu; costs and affected regions are shown `[EU5, guides]`.
- Four types: **Gravel, Paved, Modern, Rail** `[EU5, guides]`.
- Roads lower **proximity cost to the capital**, which raises income, levies and assimilation; they also reduce
  movement and market access costs `[EU5, guides]`.
- Control falls with distance from the capital and roads raise it `[EU5, guides]`.

### 7.2 Mod adjustments

- **Rail has no place** in the setting. Remove or disable the rail tier; the Witcher world has no railways in the
  timeline `[mod]`. **To verify** whether a road tier can be removed or hidden without breaking other systems.
- **Modern roads** are also too advanced for 1000-1272. Cap at **gravel and paved**, maybe with a late "imperial
  road" variant for Nilfgaard (the Empire's roads and bridges) `[mod]`.
- **Canon roads:** the Gold Road and the Amell Pass are traditional names that fit a trade route and a choke
  point; verify the Gold Road's location before using it `[fan]` Low. Imperial roads appear mostly in later canon
  and can be a Nilfgaard-specific upgrade `[mod]`.
- **Gameplay:** roads are the main way for Nilfgaard to hold distant provinces (control) and for the North to
  link Novigrad, Oxenfurt and Vizima.

### 7.3 Infrastructure targets by phase

| Phase | Targets |
|---|---|
| Phase 1 (South) | Alba river towns; Nilfgaard to the Amell Pass; Nazair and Maecht links |
| Phase 2 (North) | Pontar crossings; Novigrad to Oxenfurt to Tretogor; Mahakam trade road |
| Phase 3 | Far East caravan routes; Kovir to the Dragon Mountains |

---

## 8. Decisions to take

| # | Question | Recommendation |
|---|---|---|
| 1 | Senate model | A restyled nobility or dedicated estate named "Senate", depending on what the files allow |
| 2 | Senate dissolution | Player-triggered reform/event with conditions, not a date-forced event |
| 3 | New Witcher goods | Start with at most 3: dwarven steel (renamed vanilla), monster reagents, dimeritium (late) |
| 4 | Great cities | Keep about 12 named cities with special buildings; others are generic |
| 5 | Rail and modern roads | Remove or disable |
| 6 | Novigrad status | Free city at 1000 that can be absorbed by Redania or Temeria through the Seven Years' War |
| 7 | Finance in Kovir | Defer; not at 1000 |

## 9. Open questions to answer from game files

1. How are government types, reforms, laws and estates defined? Can estates be added, renamed or removed?
2. How do **markets, market centres and market attraction** work in files? Can we place market centres by hand?
3. How are goods, RGOs and buildings defined? Is a new good a text file plus localisation, or does it need
   hardcoded hooks?
4. How are roads and infrastructure defined, and can we remove rail and modern tiers cleanly? **Risk** if hardcoded.
5. How does the game handle **control, proximity and subject types**? Needed for the imperial province model.
6. How does it seed starting production and pop wealth? Do we need a per-location economy setup for 1000?
7. How much economic balance depends on the 1337 start and age system (doc 03 risk)?

## 10. Sources

- Nilfgaardian Empire organization (World Anvil): emperor, Senate history, administrative units, army, food exports.
- Nilfgaardian administrative units (Witcher wiki): Province, Palatinate, Prefecture.
- Temeria organization and Redania location (World Anvil): government, Pontar trade, grain, steeds, iron.
- Console Pulse, "The Witcher 3 continent world explained": regions, rivers, mountains, key cities, trade hub.
- EU5 wiki "Laws and Government Reforms"; DTGRE economy guide; Sportskeeda "How to build roads"; Simulation Daily trade piece: governments, laws, markets, roads, trade.

Everything tagged `[fan]` comes from wikis or fan-written pages and is to be checked against the books before it is locked.
Most EU5 information comes from third-party guides and is **To verify** against the game files.


## Verified in game files (1.4.10, Gate A)

- Estates are data blocks (crown, nobles, clergy, burghers, peasants, dhimmi, tribes, cossacks); a Senate estate is probably possible, but must also be added to the age `max_ai_privilege_per_estate` lists (test M5).
- Parliament types `assembly` and `council` are the first candidates for the Senate; the type can be changed by script.
- Roads are data (`road_types`); rail and modern tiers can be removed. Goods: 3 files, production methods separate.
