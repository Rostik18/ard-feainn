# 08. The map and provinces

Status: first draft. Scope: the year 1000 start and the following ~270 years.
Tags: `[books]`, `[games]`, `[fan]` (wiki, unverified), `[map]` (read off the reference map), `[mod]` (our decision).
Confidence: High / Medium / Low. EU5 mapping: Verified / To verify / Risk.

Related: [02-world-state-1000.md](02-world-state-1000.md) (polities and phases), [03-mechanics.md](03-mechanics.md),
[06-government-economy.md](06-government-economy.md) (trade, roads, great cities).

**Reference map.** "The Continent" by Nolan Kotulan, a fan-made map found online and supplied by the project owner.
It is the base for planning the world. It is **not stored in this repository**: its licence is unknown, and the mod
must use original assets only. We trace it privately for geography and draw our own map (section 8). Names below were
read off the image by eye. A few may be misread, so every name is checked before it goes into game files `[map]`.

---

## 1. What the map shows

The map covers the western half of the Continent: the whole North, the Alba and the Nilfgaardian south, Skellige,
and the edge of the eastern desert. North is at the top.

### 1.1 Regions read off the map

| Zone | Regions and notable places on the map |
|---|---|
| **Far North** | Kovir, Poviss (Narok, Lan Exeter, Tridam), the Hengfors League (Hengfors), the Dragon Mountains along the top edge `[map]` |
| **North-central** | Redania (Novigrad, Tretogor, coastal and river towns), Kaedwen (large, inland, with Kaer Morhen in the north-east mountains), Aedirn (with the Dol Blathanna enclave beside it) `[map]` |
| **Centre** | Temeria (Vizima, Ellander, Brugge, Sodden), the grey mountain region of Mahakam on its north-east side, Lyria and Rivia (east, near the mountains) `[map]` |
| **North-west coast** | Cidaris, Kerack, Verden, and the green forest of Brokilon `[map]` |
| **West sea** | Skellige archipelago (Ard Skellig, Kaer Trolde and the other islands), the Isle of Mists `[map]` |
| **Amell line** | Cintra on the coast, the Amell Mountains inland, Mag Turga marshes, Toussaint to the east, Nazair to the south-west `[map]` |
| **South** | Metinna, Maecht, Geso, Ebbing, Gemmera, Etolia, Vicovaro, and the Alba river leading down to Nilfgaard at the southern edge `[map]` |
| **East edge** | Korath Desert, Zerrikania and Hakland (pointers only), the eastern mountain ranges (Blue and Fiery mountains) `[map]` |
| **Seas** | Gulf of Praxeda, North Sea, Great Sea `[map]` |

### 1.2 Rivers and mountains

- **Pontar:** the great east-west river through the centre, dividing the North; its crossings are strategic `[map]` / `[fan]` (doc 06).
- **Yaruga:** the river south of Temeria; later the Nilfgaardian frontier `[map]` / `[fan]`.
- **Alba:** the southern river leading to the heart of Nilfgaard; the lower Alba is the Empire's cradle `[map]` / `[fan]`.
- **Buina and other northern streams:** minor but visible in Redania and Kaedwen `[map]`.
- **Dragon Mountains** (north), **Blue Mountains** and **Fiery Mountains** (east), **Mahakam** (dwarven massif in the
  centre), **Amell Mountains** (divide the North from the Empire) `[map]` / `[fan]`.
- **Forests and marshes:** Brokilon, Mag Turga marshes, the Mil Trachta area, Velen marshland near the Temerian border `[map]`.

### 1.3 Scale

The map has a scale note (tiles on a grid of a few hundred kilometres per tile) `[map]`. We treat the map as a
**continent roughly Europe-sized in its west**: Nilfgaard to Kovir is about 15 to 20 of the large Witcher distance
units. For design we use relative sizes, not kilometres.

---

## 2. The map is a 13th-century map

The reference shows the world around 1270: Lyria and Rivia as one realm, the Hengfors League, a united Kaedwen,
Toussaint as a duchy, and the Nilfgaardian south already fully named. For 1000 this needs **projection**.

| Feature on the map | At 1000 (proposal) | Basis |
|---|---|---|
| **Lyria and Rivia** (one realm) | **Two separate realms.** Berric unites them in 1113 (doc 01) | `[fan]` Low / `[mod]` |
| **Hengfors League** | Not yet formed; Hengfors is a local town or small power. The league arises later | `[mod]` |
| **Kaedwen** | Present as a kingdom; its borders with Aedirn and Redania are not fixed | `[fan]` Low |
| **Novigrad** | A city of Redania at 1000; Temeria takes it in the Seven Years' War (doc 01) and it later returns to a free-city status | `[mod]` |
| **Toussaint** | Exists as a small region or ducal territory from the beginning; its status as an Imperial vassal comes later | `[mod]` |
| **Nazair, Metinna, Maecht, Ebbing, Geso, Gemmera, Etolia, Vicovaro** | Independent states in the south, kept at 1000 (doc 02, decided) | `[mod]` |
| **Nilfgaard** | A tiny kingdom on the lower Alba, with the Alba cities as its neighbours | doc 02 |
| **Cintra** | Present, Elder Blood seat; borders to Skellige and the Amell coast | `[games]` |
| **Verden, Kerack, Cidaris** | Present as small coastal realms; Verden is later absorbed (the late-period map shows it as one region) | `[mod]` |
| **Mahakam** | Dwarven holds in the Mahakam mountains | doc 02 |
| **Dol Blathanna, Brokilon** | Elven and dryad enclaves, larger at 1000 than on the 13th-century map | `[mod]` |
| **Sodden and Brugge** | Treat as small realms or Temerian-controlled territories (check doc 02) | `[games]` Low |

Rule: **region shapes follow the reference map; political ownership follows doc 02.** The map is the geography,
not the 1000 political map.

---

## 3. EU5 map structure (what we must build)

EU5 divides the world into a hierarchy of units. From public descriptions and doc 03:

| Level | What it is | Confidence |
|---|---|---|
| **Location** | The smallest unit; each has terrain, goods, pops, buildings, control and proximity | Verified in general, details To verify |
| **Province, area, region** | Higher groups of locations used for war, trade, UI and scripting | To verify |
| **Sub-continent, continent** | Largest groups; used by scripts and some mechanics | To verify |
| **Sea zones** | Water areas for navies and trade | To verify |
| **Rivers, roads** | Features crossing locations; rivers affect movement and trade; roads are infrastructure | Verified (roads, doc 06) |
| **Heightmap, terrain painting, decals** | The visual and terrain map | Verified (doc 03: map editor, needs 32 GB RAM) |

**Verified from the vanilla files** (see `dev/docs/research/04-map-economy.md`): the hierarchy is continent, sub-continent, region, area,
province, location; each location has a colour on `locations.png`, a template (topography, vegetation, climate, culture, religion, one
`raw_material`) and optionally a port. Vanilla has about 28,500 entries, so our ~750 locations are a small map by comparison.

Our map must therefore define: location borders, their names, their terrain, their goods and the pops (doc 06),
plus sea zones, rivers, ports and wasteland.

---

## 4. Size budget

The base game map is huge. A fantasy continent of this size does not need that detail. A small, dense map is also
the only realistic scope for one developer.

| Phase (doc 02) | Area | Locations (target, `[mod]`) |
|---|---|---|
| **Phase 1** | Nilfgaard, Metinna, Nazair, Maecht, Ebbing, Geso, Vicovaro, Etolia, Gemmera, Toussaint, Alba cities | about 250 |
| **Phase 2** | Temeria, Redania, Kaedwen, Aedirn, Cintra, Skellige, Mahakam, Dol Blathanna, Brokilon, Lyria, Rivia, Verden, Kerack, Cidaris | about 350 |
| **Phase 3** | Kovir, Poviss, Hengfors, far north and the eastern edge | about 150 |
| **Total** | The whole mapped Continent | about **750** |

A starting figure is cheaper to change than to build wrongly. Large realms (Kaedwen, Temeria, Nilfgaard) get
more locations than their raw area suggests, because the interesting gameplay (control, roads, trade) happens inside
them `[mod]`.

---

## 5. Region plan (working list; under the decision of Dec 19, 2026 these 21 entries become **areas**, see "Geographic hierarchy decision")

Proposed EU5 **regions** (the large grouping), with the phase in which they are built. Names are working names `[mod]`.

| # | Region | Contents | Phase |
|---|---|---|---|
| 1 | **Lower Alba** | Nilfgaard and the river cities, Tarnhann, Winneburg, Loc Grim, Darn Ruach, Ymlac (names `[map]`) | 1 |
| 2 | **Upper Alba / Vicovaro** | Vicovaro, the Alba east | 1 |
| 3 | **Etolia and Gemmera** | Etolia, Gemmera, Eiddon `[map]` | 1 |
| 4 | **Maecht and Geso** | Maecht, Geso, the east valleys | 1 |
| 5 | **Ebbing and the coast** | Ebbing, Salm, southern coast | 1 |
| 6 | **Metinna** | Metinna, the western plains | 1 |
| 7 | **Nazair and the marsh** | Nazair, Mag Turga, Tor Zireael `[map]` | 1 |
| 8 | **Toussaint and Amell** | Toussaint, Amell Mountains, passes | 1 |
| 9 | **Cintra and coast** | Cintra, the Amell coast | 2 |
| 10 | **Skellige** | The archipelago and the Isle of Mists | 2 |
| 11 | **Temeria** | Vizima, Ellander, Brugge, Sodden, Pontar and Yaruga valleys | 2 |
| 12 | **Mahakam** | Dwarven holds | 2 |
| 13 | **Redania** | Novigrad, Tretogor, the Pontar north bank | 2 |
| 14 | **Kaedwen** | Kaer Morhen area, central mountains | 2 |
| 15 | **Aedirn** | Aedirn, Dol Blathanna | 2 |
| 16 | **Lyria and Rivia** | Two regions or one split region | 2 |
| 17 | **Brokilon and the north-west coast** | Brokilon, Verden, Kerack, Cidaris | 2 |
| 18 | **Kovir and Poviss** | The far north | 3 |
| 19 | **Hengfors and the northern valleys** | The Hengfors area | 3 |
| 20 | **Dragon Mountains and the north-east** | Mountains, minerals | 3 |
| 21 | **The eastern edge** | Korath Desert pointer, Zerrikania, Hakland | 3 |

Locations inside each region are named later from the map and from canon `[map]`.

---

## 6. Special locations

Locations that deserve hand-made content (buildings, events, holy site status). They tie together docs 04 to 07.

| Location | Why | Doc |
|---|---|---|
| **Nilfgaard** | Capital of the player's main campaign; Senate seat | 06 |
| **Novigrad** | Great trade city; Seven Years' War; later Eternal Fire seat | 01, 05, 06 |
| **Oxenfurt** | Later academy town, on the Pontar | 06, 07 |
| **Vizima, Tretogor** | Royal capitals | 06 |
| **Ellander** | Largest sanctuary of Melitele | 05 |
| **Kaer Morhen** | Witcher keep | 04 |
| **Mahakam** (hold locations) | Dwarven steel, craft institution | 06, 07 |
| **Aretuza site, Gweision Haul** | Mage academies | 04, 07 |
| **Cintra, Kaer Trolde, Ard Skellig** | Elder Blood seat and Skellige capitals | 04 |
| **Dol Blathanna, Brokilon** | Elf and dryad strongholds | 05 |
| **Amell Pass** | Choke point between North and South; trade gate | 06 |
| **Pontar crossings** | Strategic river crossings | 06 |
| **Tor Zireael, Mag Turga** | Legendary and wild sites | 01 |

---

## 7. Geography and gameplay

- **Natural borders.** The Amell Mountains and the Yaruga/Pontar line separate the great theatres. Mountains
  create a defensive terrain and few crossing points; this suits the Northern Wars (doc 01).
- **Two corridors.** The Alba valley leads from Nilfgaard to the Amell Pass and Cintra. This is the route of every
  Nilfgaardian offensive `[games]`.
- **Sea.** The Great Sea connects Skellige, Cintra and the southern ports; the North Sea links Novigrad and Skellige.
  Naval play is limited to coastal and island movement (doc 07).
- **Wilderness.** Brokilon, marshes and mountains are low-control terrain with monsters and elven or dwarven holds
  (docs 04 and 05). They are natural homes for witcher contracts and events.
- **Enclaves.** Dol Blathanna and Brokilon are small, defended territories inside human states, so they should be
  separate countries with a few locations each `[mod]`.

---

## 8. Making the map

1. **Heightmap and terrain.** Trace the reference privately for coasts, mountains, rivers and forests, then repaint
   with our own style. No copying of the reference image into the repo or the game.
2. **Location borders.** Draw borders from the region plan (section 5), city sites, rivers and terrain.
3. **Naming and data.** Each location gets a name, terrain, goods (doc 06) and pops (doc 05).
4. **Sea zones, ports and rivers.**
5. **Vanilla clean-up.** Remove vanilla mountain and volcano decals and any Earth-specific map content (doc 03).
6. **Test.** Load the map in the game on the 64 GB machine; check `error.log`.

The official map editor is the main tool, and a file-editing route exists (doc 03). Both need the files from the
installed game to be examined first (milestones M1 to M3).

---

## 9. Decisions to take

| # | Question | Recommendation |
|---|---|---|
| 1 | Map base | Our own repaint, traced privately from the reference; reference not committed |
| 2 | Total size | About 750 locations, built in three phases |
| 3 | Phase order | South first (Phase 1), then the Four Kingdoms (Phase 2), then the far North and East (Phase 3) |
| 4 | Lyria and Rivia | Two realms at 1000; union event in 1113 |
| 5 | Hengfors League | Not at 1000; later event or late-game formation |
| 6 | Sodden and Brugge | Small realms or Temerian territories, to be settled with doc 02 |
| 7 | Eastern edge | Mountains and desert pointers only; no playable east |
| 8 | Reference licence | Ask the author, or replace the reference with our own sketch |

## 10. Open questions to answer from game files

1. How exactly are locations, provinces, areas and regions defined, and in which files? Are they separate files or one map data set?
2. How does the map editor handle a **new** map and what does it export? How much of the vanilla world can be removed cleanly?
3. Can the map be much smaller than the vanilla one without breaking systems that assume a global size (markets, institutions, ages)?
4. How are rivers, ports, sea zones, impassable terrain and wasteland defined?
5. How are start ownership, control and pops assigned per location (doc 03 setup files)?
6. How much does location count affect performance and AI?
7. What is the maximum safe size for a first release?

## 11. Sources

- "The Continent" by Nolan Kotulan (fan map, supplied by the project owner): region layout and names, read by eye.
- Docs 01 to 07 for polities, timeline, religion, economy and technology.
- EU5 information from doc 03 and from third-party guides: **To verify** against the game files.

The reference map shows the 13th-century world. Everything about the 1000 map is `[mod]` projection.


## Verified in game files (1.4.10, Gate A)

- Still open after Gate A: map size, `nodes.dat` regeneration, map editor (risk item 15). Everything else about the map pipeline is data.


## Terms: location, province_definition, province (owner's finding, Dec 2026)

- **location**: the smallest map unit; one colour in `locations.png`, one name in `named_locations`.
- **province_definition**: a static group of locations written in `definitions.txt` (the `*_province` blocks).
- **province**: the dynamic in-game province, built from the locations of one `province_definition` that belong to **one owner**. If two states own locations of the same definition, it becomes two game provinces.
- `provinces.bmp` (EU4) is obsolete. `locations.png` must be RGB, 8 bits per channel, no alpha, standard size 16384 x 8192, and every colour must exist in the game data.
- **Design consequence:** our "provinces" in docs 02 and 08 are province_definitions; borders between states can cut through them.

## Verified by test T1 (Dec 2026)

New locations can be added to the vanilla map by editing four things consistently: a new colour in `locations.png`, a line in `named_locations`, membership in a `*_province` in `definitions.txt` and a `location_templates` entry. The vanilla `nodes.dat` was not touched and did not stop the game. Plan: continue with T2 (removing locations by painting sea over them) before choosing the drawing tool, so the tool must at least output a 16384 x 8192 RGB PNG with unique colours per location. Image changes go through the owner's machine (LFS).

## Map v0.1 (generated, Dec 2026)

First map made with the owner's Province Map Generator for EU5 (commit "Add map v0.1"):

- **1,221 land locations** (`loc_0001` ...), **331 province_definitions**, **303 sea locations**, 139 ports, 8 market centres (about one per 150 land locations), 8 towns, no cities, no countries placed yet.
- The generator replaced vanilla's setup files (characters, dynasties, pops, countries, wars, diplomacy, buildings, roads, armies ...), vanilla country definitions, holy sites, formable countries, scripted geography, expeditions, area preferences and tutorial scenarios with empty or generic versions for this map. Generated names are in `gen_locations_l_english.yml`.
- `locations.png` is a 16384 x 8192-class bitmap that uses `loc_####` names, so our earlier test setup (Sevilla, Stockholm, ...) is invalid; `setup/1000` is reduced to include-only stubs until countries are placed on the new map.
- Terrain: the generator only writes a stub heightmap. In-game terrain, textures and the baked `heightmap.bin` come from the official map editor (`-map_editor`), see `HEIGHTMAP_README.txt` in `map_data`. Rivers are generated from the 3D terrain.
- Test of `replace_paths` is running (`in_game/gfx/map/locators_override`, `common/holy_sites`); result to be read from the game log.

### Skellige model (decision)

The archipelago follows the **Witcher 3 game map**, not the book geography (where Skellige is a smaller group north-west of the Continent). Consequences:

- Islands: Ard Skellig, An Skellig, Spikeroog, Hindarsfjall, Undvik and the small islets of the game, as one island group in the north-west sea.
- Names, clans (an Craite, Drummond, Tuirseach, Heymaey, Dimun, Brokvar) and Kaer Trolde follow the game, with book lore for history.
- The overall `[map]` reference (Nolan Kotulan's Continent map) remains the base for the mainland; Skellige is the one place where the game map wins. Document 02 (world state 1000) must note this wherever Skellige is described.

## Sub-continents (owner decision, Dec 2026)

One continent, `the Continent`. **Four sub-continents**, cut by rivers so every border is readable on the map. Sub-continent keys are used by vanilla-style triggers (`sub_continent = sub_continent:<key>` in advances, casus belli, privileges), so each one is also a cultural and strategic bloc. Keys and names are working names `[mod]`; region lists use the region plan above (section 5) and the reference map `[map]`.

| # | Sub-continent (key) | Boundary | Regions (working list) |
|---|---|---|---|
| 1 | **The North** (`north`) | North of the **Pontar** | Poviss, Kovir, Hengfors and the northern valleys, Redania, Kaedwen, the Dragon Mountains and the north-east, and any other northern region |
| 2 | **The Northern Kingdoms** (`northern_kingdoms`) | Between the **Pontar** and the **Yaruga** | Temeria, Aedirn (with Dol Blathanna), Lyria and Rivia, Mahakam (if the map puts it here), Brokilon and the north-west coast (Verden, Kerack, Cidaris; to verify), and **Skellige** with the Isle of Mists (the archipelago is too small for its own sub-continent) |
| 3 | **The Amell Marches** (`amell`) | Between the **Yaruga** and the **Sylte** | Cintra and coast, Nazair and the marsh, Toussaint and Amell, and the Amell mountain passes |
| 4 | **The Alba** (`alba`) | South of the **Sylte** | Lower Alba (Nilfgaard), Upper Alba and Vicovaro, Etolia and Gemmera, Maecht and Geso, Ebbing and the coast, Metinna and everything else to the south |

The Eastern Edge (Korath Desert, Zerrikania, Hakland) is not a sub-continent. If it appears on the map, it joins the nearest river-bound block (the Alba by default).

### Notes and open points

- **Rivers decide the cuts.** The Pontar, Yaruga and Sylte must be drawn on the map so that region borders follow them. The Pontar and the Yaruga come from the reference map `[map]`; the Sylte is the southern boundary of the Marches and its exact course is to be traced on the reference map before any region is placed `[map]`.
- **Region placement is provisional.** Where a historical region straddles a river (Verden, Kerack, Cidaris, Mahakam, Sodden), the owner's drawn map decides, and the region list above is updated after the map is drawn.
- **Remark on the owner's message:** it first said "two sub-continents" (north and south of the Yaruga) and then listed four. The list of four is taken as the decision; the north/south split of the Yaruga is the main structural line between the two northern and two southern blocks.
- **Game data:** four `sub_continent` entries in `definitions.txt` under the single continent, with localisation for names and adjectives. Scripts we write use `north`, `northern_kingdoms`, `amell`, `alba`.
- **Gameplay hooks:** Alba gets imperial and Senate content; the Marches host the flashpoints (Cintra, Toussaint, Nazair); the Northern Kingdoms and the North host the Seven Years' War, the Eternal Fire and the Northern Wars; Skellige has its clan content inside the Northern Kingdoms.


## Geographic hierarchy decision (owner, Dec 19, 2026)

One continent, **the Continent**, split along the **Yaruga**:

```
Continent: the Continent
├── Sub-continent: The North            (north of the Yaruga)
│   ├── Region: The North               Kovir and Poviss (far north, by the Dragon Mountains), Hengfors, Redania, Kaedwen, Dragon Mountains ...
│   │                                   (north of the Pontar)
│   └── Region: The Northern Kingdoms   Temeria, Aedirn (with Dol Blathanna), Lyria, Rivia, Mahakam, Cidaris, Verden, Kerack, Brokilon ... and Skellige
│                                       (between the Pontar and the Yaruga; Skellige joins it because it is too small for its own bloc)
└── Sub-continent: The South            (south of the Yaruga)
    ├── Region: The Amell Marches       Cintra, Nazair, Toussaint, Amell Mountains, Mag Turga ...
    │                                   (between the Yaruga and the Sylte)
    └── Region: The Alba                everything south of the Sylte: Nilfgaard, Vicovaro, Etolia, Gemmera, Maecht, Geso, Ebbing, Metinna ...
```

Notes:

- **Two sub-continents, four regions.** This replaces the six-block plan above. The in-game hierarchy is continent, sub-continent, region, area, province, location; `sub_continent` triggers in vanilla scripts now mean simply "north of the Yaruga" and "south of the Yaruga".
- **Areas.** The 21 entries of the earlier region plan (section 5) are used as **areas** (the EU5 grouping below a region), each made of several provinces (province_definitions). Example: area "Temeria" inside the region "The Northern Kingdoms"; area "Redania" inside the region "The North". Area keys end in `_area`, regions in `_region`, sub-continents as keys of `sub_continent`.
- **Rivers.** The three dividing rivers are fixed in the layout: **Pontar** (North | Northern Kingdoms), **Yaruga** (North side | South), **Sylte** (Amell Marches | Alba). Their courses have to follow these borders on the map; location borders along rivers also give clean provinces.
- **Skellige.** Placed in the Northern Kingdoms region (Witcher 3 model of the islands). It is an island area; its cultural bloc stays separate through cultures and religion, not through the map hierarchy.
- **Size check.** About 1,221 locations over 4 regions means roughly 300 locations per region; with ~21 to 30 areas and ~331 provinces the tool output is of the right order.
- **Decided (Dec 19, 2026, from reference map-3):** Kovir lies far north by the Dragon Mountains, so it belongs to the region **The North**. Aedirn (with the Dol Blathanna enclave) lies south of the Pontar and moves to **The Northern Kingdoms**. Cidaris, Verden and Kerack stay in the Northern Kingdoms.
- **Open:** Kaedwen's exact placement (north of the Pontar on the reference, to be checked against the river course when the map is drawn).
