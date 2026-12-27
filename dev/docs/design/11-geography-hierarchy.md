# 11. Geography hierarchy: continent to location

Status: draft v0.2, Dec 22, 2026 (v0.1 Dec 19). Builds on doc 08 (map and provinces). Written from canon (books `[books]`, games `[games]`) and the reference map `[map]`; every name is checked against the drawn map before it enters game files.

**Confidence.** *H* = name and rough position are well known, *M* = known, position approximate, *L* = uncertain or invented placeholder `[mod]`.

## 1. The levels and their keys

| Level | EU5 key suffix | Example | Target count |
|---|---|---|---|
| Continent | `continent` | `the_continent` | 1 |
| Sub-continent | `sub_continent` | `north_sub_continent`, `south_sub_continent` | 2 |
| Region | `_region` | `the_north_region` | 4 |
| Area | `_area` | `temeria_area` | **14** |
| Province (province_definition) | `_province` | `vizima_province` | **130** (tree in section 2) |
| Location | none (plain name) | `vizima` | **1,221 land** + 303 sea (generated map) |

Sea locations are in the tree too (section 2.2). Rules: keys are lower-case with underscores; a location key is the place's name in English book spelling (`vizima`, `novigrad`), and gets the suffix `_2`, `_3` when a name repeats. Provinces average 3.7 locations. The generated names `loc_0001` ... are replaced by real names from this document by a rename table (planned tool). Sea zones are outside the hierarchy.

Province count follows the tree in section 2 (130 provinces). The earlier budget of 331 (The North 85, The Northern Kingdoms 110, The Amell Marches 40, The Alba 96) came from the generated test map and no longer applies.

## 2. The tree

Land only in this section; seas are in 2.2. Machine-readable copy: `dev/data/geography_tree.json`. `dev/tools/gen_definitions.py` turns it into `definitions.txt` (provinces empty, known locations as comments). Edit the JSON, not the generated file.

One tree for the whole Continent, built from the reference map `map-3.webp` (Nolan Kotulan, "The Continent"), the **source of truth** for geopolitics `[map]`. Already drawn provinces in `locations.png` are ignored; they are redrawn to match this tree.

How the levels work (owner's definition, Dec 22):
- A **location** is one colour in `locations.png`: a town, a castle, or just an empty field (`rakverelin`, `narok`).
- Several locations form a **province** (`narok`, `poviss`, `yamurlak`).
- Provinces form an **area**. An area can have the same name as one of its provinces (`kovir_area` and `lan_exeter`...).
- The areas (owner's list): **The North**: Kovir, Hengfors League, Kaedwen, Redania. **The Northern Kingdoms**: Temeria, Aedirn, Coast Kingdoms (Skellige, Cidaris...). **The Amell Marches**: Cintra, Yelena, Gorgon. **The Alba**: Velda Valley, Maecht, Etolian Plain, Nilfgaard.

In the tree below the last level is the **province**. A province key in the game is the name plus `_province` (`narok` is `narok_province`). Tags: `[capital]` the seat of a realm or area, `[port]`, `[mountains]` (candidate for wasteland locations, section 8), `[forest]`, `[lake]`, `[island]`.

Totals: **130 provinces**, 14 areas, 4 regions, 2 sub-continents. By region: The North 35, The Northern Kingdoms 48, The Amell Marches 21, The Alba 26.

```
the_continent
├── north (sub-continent, north of the Yaruga)
│   ├── the_north_region (35)
│   │   ├── kovir_area (10)
│   │   │   ├── narok
│   │   │   ├── poviss
│   │   │   ├── tridam
│   │   │   ├── lan_exeter
│   │   │   ├── pont_vanis
│   │   │   ├── creyden
│   │   │   ├── inis_porhoet  [island]
│   │   │   ├── kovir_western_mountains  [mountains]
│   │   │   ├── dragon_mountains_west  [mountains]
│   │   │   └── dragon_mountains_kovir  [mountains]
│   │   ├── hengfors_league_area (7)
│   │   │   ├── hengfors  [capital]
│   │   │   ├── malleore
│   │   │   ├── barefield
│   │   │   ├── kestrel_mountains  [mountains]
│   │   │   ├── arcsea
│   │   │   ├── yamurlak
│   │   │   └── dragon_mountains_central  [mountains]
│   │   ├── kaedwen_area (10)
│   │   │   ├── ard_carraigh  [capital]
│   │   │   ├── shaerrawedd  [forest]
│   │   │   ├── kaer_morhen
│   │   │   ├── ban_glean
│   │   │   ├── ban_ard
│   │   │   ├── kalkar
│   │   │   ├── kaedwen_dragon_foothills  [mountains]
│   │   │   ├── blue_mountains_north  [mountains]
│   │   │   ├── blue_mountains_kaedwen  [mountains]
│   │   │   └── dragon_mountains_kaedwen  [mountains]
│   │   └── redania_area (8)
│   │       ├── tretogor  [capital]
│   │       ├── novigrad  [port]
│   │       ├── oxenfurt
│   │       ├── roggeveen  [port]
│   │       ├── baldhorn  [port]
│   │       ├── drakenborg
│   │       ├── gelibol
│   │       └── redanian_forests  [forest]
│   └── the_northern_kingdoms_region (48)
│       ├── temeria_area (22)
│       │   ├── vizima  [capital]
│       │   ├── zavada
│       │   ├── mortara
│       │   ├── armeria
│       │   ├── macibor
│       │   ├── murky_waters
│       │   ├── jay_forest  [forest]
│       │   ├── ellander
│       │   ├── houtborg
│       │   ├── flotsam
│       │   ├── la_valette
│       │   ├── findetann
│       │   ├── velen
│       │   ├── acorn_bay  [port]
│       │   ├── thanedd_island  [island]
│       │   ├── kissberg
│       │   ├── brugge
│       │   ├── burnt_stump
│       │   ├── turlough_hills  [mountains]
│       │   ├── mahakam  [mountains]
│       │   ├── pass_of_klamat
│       │   └── caed_dhu
│       ├── aedirn_area (11)
│       │   ├── vengerberg  [capital]
│       │   ├── hoshberg
│       │   ├── eysenlaan
│       │   ├── vergen
│       │   ├── upper_aedirn
│       │   ├── dol_blathanna
│       │   ├── ban_blathanna
│       │   ├── lyria
│       │   ├── rivia
│       │   ├── blue_mountains_aedirn  [mountains]
│       │   └── blue_mountains_dol_blathanna  [mountains]
│       └── coast_kingdoms_area (15)
│           ├── cidaris  [port]
│           ├── vole
│           ├── little_marsh
│           ├── kerack  [port]
│           ├── verden
│           ├── rozrog
│           ├── brokilon  [forest]
│           ├── craag_an
│           ├── ard_skellig  [island]
│           ├── an_skellig  [island]
│           ├── spikeroog  [island]
│           ├── hindarsfjall  [island]
│           ├── undvik  [island]
│           ├── faroe  [island]
│           └── isle_of_mists  [island]
└── south (sub-continent, south of the Yaruga)
    ├── the_amell_marches_region (21)
    │   ├── cintra_area (6)
    │   │   ├── cintra  [capital]
    │   │   ├── hochebuz
    │   │   ├── strept
    │   │   ├── attre  [port]
    │   │   ├── marnadal_stairs  [mountains]
    │   │   └── armush_mountains  [mountains]
    │   ├── yelena_area (6)
    │   │   ├── nazair  [port]
    │   │   ├── rhys_rhun
    │   │   ├── assengard
    │   │   ├── mag_turga
    │   │   ├── tor_zireael  [lake]
    │   │   └── mag_deira
    │   └── gorgon_area (9)
    │       ├── riverdell
    │       ├── riedbrune
    │       ├── amell_range  [mountains]
    │       ├── mount_gorgon  [mountains]
    │       ├── vedette
    │       ├── tir_tochair_north  [mountains]
    │       ├── beauclair  [capital]
    │       ├── fox_hollow
    │       └── tir_tochair_toussaint  [mountains]
    └── the_alba_region (26)
        ├── velda_valley_area (6)
        │   ├── metinna  [port]
        │   ├── lete
        │   ├── claremont
        │   ├── ebbing  [capital]
        │   ├── tonnerre
        │   └── salm  [port]
        ├── maecht_area (8)
        │   ├── maecht  [capital]
        │   ├── malhoun
        │   ├── thurn
        │   ├── geso
        │   ├── tyffi
        │   ├── sarda
        │   ├── mount_hnat  [mountains]
        │   └── tir_tochair_geso  [mountains]
        ├── etolian_plain_area (8)
        │   ├── gemmera  [capital]
        │   ├── dyffra
        │   ├── etolia
        │   ├── karkhiv
        │   ├── baccala  [port]
        │   ├── vicovaro
        │   ├── loc_grim
        │   └── tir_tochair_south  [mountains]
        └── nilfgaard_area (4)
            ├── nilfgaard  [capital]
            ├── tarnhann
            ├── viroleda
            └── darn_rowan
```

Placing decisions `[map]` (change any of them freely):
- **Gorgon** is the owner's "Gordon" taken as Mount Gorgon. The area also holds the Amell Range, Riverdell, Riedbrune and Toussaint (Beauclair, Fox Hollow).
- **Yelena** holds the Nazair coast, Rhys-Rhun, Assengard, Mag Turga and Tor Zireael.
- **Temeria** holds Velen, Ellander, Brugge and Mahakam as provinces; **Aedirn** holds Dol Blathanna, Lyria and Rivia and the south-east Blue Mountains.
- **Coast Kingdoms** holds Cidaris, Kerack, Verden, Brokilon and the six Skellige islands plus the Isle of Mists.
- **Poviss and Narok** are provinces of the Kovir area. Pont Vanis and Inis Porhoet are Kovir too.
- **Vicovaro, Ymlac and Loc Grim** are placed in the Etolian Plain; **Metinna** and **Ebbing** in the Velda Valley. The Nilfgaard area is small on purpose (the Nilfgaard of year 1000 is a tiny kingdom).
- **Mountain ranges** (Dragon, Blue, Tir Tochair, Amell, Kestrel) are cut into province-sized slices and given to the nearest area; the number of slices will change when the real map is drawn.
- **Korath Desert, Zerrikania and Hakland** are only pointers on the east edge, not provinces.

### 2.1 Provinces and the locations known from the map

Every settlement or feature printed on the reference map is listed under the province that should hold it. These are the **named** locations; the empty-field locations in between are added while drawing. Names in `locations.png` follow these lower-case keys.

**kovir_area** (the_north_region)

| Province | Locations known from the map |
|---|---|
| `narok` | narok, toina_source, aedd_gynvael, rakverelin |
| `poviss` | poviss, velhad, velhad_west |
| `tridam` | tridam, targo |
| `lan_exeter` | lan_exeter, talgar, tancarville, yspaden |
| `pont_vanis` | pont_vanis |
| `creyden` | creyden, kovir_marches |
| `inis_porhoet` | inis_porhoet |
| `kovir_western_mountains` | western_mountain_range |
| `dragon_mountains_west` | dragon_mountains_west |
| `dragon_mountains_kovir` | dragon_mountains_kovir |

**hengfors_league_area** (the_north_region)

| Province | Locations known from the map |
|---|---|
| `hengfors` | hengfors, caingorn, crinfrid |
| `malleore` | malleore, creigiau, great_kestrel |
| `barefield` | barefield, braa, chiava |
| `kestrel_mountains` | kestrel_mountains |
| `arcsea` | arcsea, luton |
| `yamurlak` | yamurlak, jamurlak, blaviken |
| `dragon_mountains_central` | dragon_mountains_central |

**kaedwen_area** (the_north_region)

| Province | Locations known from the map |
|---|---|
| `ard_carraigh` | ard_carraigh, vattweir, daevon, leyda |
| `shaerrawedd` | shaerrawedd, beeches |
| `kaer_morhen` | kaer_morhen, ravine_of_the_hydra |
| `ban_glean` | ban_glean |
| `ban_ard` | ban_ard, loc_muinne, est_haemlet |
| `kalkar` | kalkar, tiel |
| `kaedwen_dragon_foothills` | kaedwen_dragon_foothills |
| `blue_mountains_north` | blue_mountains_north |
| `blue_mountains_kaedwen` | blue_mountains_kaedwen |
| `dragon_mountains_kaedwen` | dragon_mountains_kaedwen |

**redania_area** (the_north_region)

| Province | Locations known from the map |
|---|---|
| `tretogor` | tretogor, coppertown, duppa |
| `novigrad` | novigrad, temple_isle, novigrad_hinterland |
| `oxenfurt` | oxenfurt, foam, rinde, devils_ford |
| `roggeveen` | roggeveen, guamez, denesle, zgraggen |
| `baldhorn` | baldhorn, pindal, knotgrass_meadow |
| `drakenborg` | drakenborg, murivel, egremont |
| `gelibol` | gelibol, esteken_manor, mirt, montecalvo |
| `redanian_forests` | redanian_forests |

**temeria_area** (the_northern_kingdoms_region)

| Province | Locations known from the map |
|---|---|
| `vizima` | vizima, white_orchard, burdorff, carreras |
| `zavada` | zavada, old_bottoms, cleves |
| `mortara` | mortara, brenna, magena |
| `armeria` | armeria, kazwan, ina |
| `macibor` | macibor, sodden_hill, keil_fort |
| `murky_waters` | murky_waters, napeus, vorune |
| `jay_forest` | jay_forest |
| `ellander` | ellander, moen, dorndal |
| `houtborg` | houtborg, white_bridge, temple_of_melitele |
| `flotsam` | flotsam |
| `la_valette` | la_valette, pontaria, windleg |
| `findetann` | findetann, chippira, tegmond |
| `velen` | velen, gors_velen, crows_perch |
| `acorn_bay` | acorn_bay, dorian, anchor |
| `thanedd_island` | thanedd_island |
| `kissberg` | kissberg, petelsteun, tukai_hills |
| `brugge` | brugge, vidort, carcano |
| `burnt_stump` | burnt_stump, owl_hills, kernow, dillingen |
| `turlough_hills` | turlough_hills |
| `mahakam` | mahakam, mount_carbon |
| `pass_of_klamat` | pass_of_klamat, angren, ysgith |
| `caed_dhu` | caed_dhu, groenwald_forest |

**aedirn_area** (the_northern_kingdoms_region)

| Province | Locations known from the map |
|---|---|
| `vengerberg` | vengerberg, aldersberg, gulet |
| `hoshberg` | hoshberg, gwendeith |
| `eysenlaan` | eysenlaan, asheberg |
| `vergen` | vergen, hagge |
| `upper_aedirn` | upper_aedirn, dol_angra |
| `dol_blathanna` | dol_blathanna, upper_posada, lower_posada |
| `ban_blathanna` | ban_blathanna, derg, aen_dal |
| `lyria` | lyria, ratsburg, spalla |
| `rivia` | rivia, dillmoor, scala |
| `blue_mountains_aedirn` | blue_mountains_aedirn |
| `blue_mountains_dol_blathanna` | blue_mountains_dol_blathanna |

**coast_kingdoms_area** (the_northern_kingdoms_region)

| Province | Locations known from the map |
|---|---|
| `cidaris` | cidaris, bremervoord, roggeveen_cidaris |
| `vole` | vole, ravelin, vartburg |
| `little_marsh` | little_marsh, caelf, hirundum, adalatte |
| `kerack` | kerack, tiberghien, ansegis |
| `verden` | verden, hamm, nastrog |
| `rozrog` | rozrog, bodrog |
| `brokilon` | brokilon, duen_canell |
| `craag_an` | craag_an, col_serrat |
| `ard_skellig` | ard_skellig |
| `an_skellig` | an_skellig |
| `spikeroog` | spikeroog |
| `hindarsfjall` | hindarsfjall |
| `undvik` | undvik |
| `faroe` | faroe |
| `isle_of_mists` | isle_of_mists |

**cintra_area** (the_amell_marches_region)

| Province | Locations known from the map |
|---|---|
| `cintra` | cintra, coldwater, smallton |
| `hochebuz` | hochebuz, ortagor, tigg |
| `strept` | strept, marnadal |
| `attre` | attre |
| `marnadal_stairs` | marnadal_stairs |
| `armush_mountains` | armush_mountains |

**yelena_area** (the_amell_marches_region)

| Province | Locations known from the map |
|---|---|
| `nazair` | nazair, yelena |
| `rhys_rhun` | rhys_rhun, lake_muredach |
| `assengard` | assengard, neunreuth |
| `mag_turga` | mag_turga, caravista, sudduth |
| `tor_zireael` | tor_zireael, tarn_mira, mil_trachta |
| `mag_deira` | mag_deira |

**gorgon_area** (the_amell_marches_region)

| Province | Locations known from the map |
|---|---|
| `riverdell` | riverdell, kagen, lac_mondulim |
| `riedbrune` | riedbrune, dol_angra_marches, slopes |
| `amell_range` | amell_range |
| `mount_gorgon` | mount_gorgon, belhaven |
| `vedette` | vedette, fomerol |
| `tir_tochair_north` | tir_tochair_north, solveiga_gate |
| `beauclair` | beauclair, corvo, castel_ravello |
| `fox_hollow` | fox_hollow, malheur_pass, sansretour_pass |
| `tir_tochair_toussaint` | tir_tochair_toussaint |

**velda_valley_area** (the_alba_region)

| Province | Locations known from the map |
|---|---|
| `metinna` | metinna, forgeron, tegamo |
| `lete` | lete, unicorn |
| `claremont` | claremont, fano |
| `ebbing` | ebbing, dun_dare |
| `tonnerre` | tonnerre, arete |
| `salm` | salm, stygga_castle |

**maecht_area** (the_alba_region)

| Province | Locations known from the map |
|---|---|
| `maecht` | maecht, dudno, im_lebar |
| `malhoun` | malhoun, jealousy, rocayne |
| `thurn` | thurn, loredo |
| `geso` | geso, amarillo, druigh |
| `tyffi` | tyffi, fen_aspra, glyswen |
| `sarda` | sarda, new_forge |
| `mount_hnat` | mount_hnat |
| `tir_tochair_geso` | tir_tochair_geso |

**etolian_plain_area** (the_alba_region)

| Province | Locations known from the map |
|---|---|
| `gemmera` | gemmera, daerlan |
| `dyffra` | dyffra, darn_dyffra |
| `etolia` | etolia, eiddon |
| `karkhiv` | karkhiv, tower_of_the_winds |
| `baccala` | baccala |
| `vicovaro` | vicovaro, ymlac |
| `loc_grim` | loc_grim, darn_ymlac |
| `tir_tochair_south` | tir_tochair_south |

**nilfgaard_area** (the_alba_region)

| Province | Locations known from the map |
|---|---|
| `nilfgaard` | nilfgaard, castel_graupian, lower_alba |
| `tarnhann` | tarnhann, winneburg |
| `viroleda` | viroleda, rowan |
| `darn_rowan` | darn_rowan, ruach, darn_ruach |


### 2.2 Seas

All **260** painted sea locations (`sea_####`) now belong to the tree, as in vanilla (vanilla keeps its oceans in the same `definitions.txt`, in separate "ocean continents").

- **Coastal waters** are provinces inside the land area they touch, named `<area>_coast_N_province` (24 provinces, 97 locations). They are tagged `sea` in the JSON. Areas without sea (Kaedwen, Aedirn, Maecht, Gorgon, Hengfors League in the drawn part) have none.
- **Deep sea** is a separate continent, `great_sea_continent`: sub-continents `northern_waters` and `great_sea`, regions `northern_waters_region` and `great_sea_region`, five areas, 33 provinces (163 locations), named `<sea>_waters_N_province`.

| Coastal area | Sea provinces | Sea locations |
|---|---|---|
| `kovir_area` | 8 | 34 |
| `redania_area` | 2 | 9 |
| `temeria_area` | 1 | 3 |
| `coast_kingdoms_area` | 3 | 13 |
| `cintra_area` | 1 | 4 |
| `yelena_area` | 2 | 7 |
| `velda_valley_area` | 3 | 11 |
| `etolian_plain_area` | 3 | 11 |
| `nilfgaard_area` | 1 | 5 |

| Deep-sea area (region) | Sea provinces | Sea locations |
|---|---|---|
| `gulf_of_praxeda_area` (northern_waters_region) | 1 | 4 |
| `north_sea_area` (northern_waters_region) | 6 | 30 |
| `great_sea_north_area` (great_sea_region) | 8 | 39 |
| `great_sea_middle_area` (great_sea_region) | 10 | 48 |
| `great_sea_south_area` (great_sea_region) | 8 | 42 |

The assignment is **provisional**. It is made by script from the position of each sea location: the drawn map is mapped onto the reference map (scale 1.9, x offset 530 px), a sea location within about 110 reference pixels of an anchor point on the coast of an area becomes coastal water of that area, every other one is deep sea, and the groups of about 4 (coast) and 5 (deep) are cut by k-means clustering. Expect to move some locations by hand when the sea is final. `default.map` `sea_zones` is rewritten from the same list (260 names; names without pixels are no longer listed).

## 7. Counts so far

| Level | Counted in this draft |
|---|---|
| Continent | 1 |
| Sub-continents | 2 |
| Regions | 4 |
| Areas | 4 (North) + 3 (Northern Kingdoms) + 3 (Marches) + 4 (Alba) = **14** |
| Provinces | **130** (section 2) |
| Named locations (from the map, section 2.1) | **290**; empty-field locations are added when drawing |

### 7.1 Drawn map status (locations.png at commit 6c9598a, Dec 22)

The map image is now **6000 x 3840** (it was 2700 x 3840); the new width holds the east. Colours in the image: **852**.

| Item | Painted now | Target / note |
|---|---|---|
| Land locations with a name in `named_locations` | **479** (406 generated `loc_####`, 37 hand-named, 36 `wasteland_####`) | 1,016 names remain after the dead-location clean-up |
| Sea locations | **260** | |
| Colours with no name (anti-aliasing or unfinished) | **113** | must be merged or named |
| Province definitions in `definitions.txt` | 331 entries; **92 are empty**, 26 list only unpainted locations | the new tree has 130; the file will be regenerated from it |
| Provinces with at least one painted location | **213** | |
| Provinces whose locations are all painted | **164** | |
| Painted locations missing from any province | **41** (the 37 hand-named ones and 4 wastelands) | add to `definitions.txt` |

The hand-named locations show where the north is drawn (map x 780 to 2300, y 50 to 670, top-left of the image): Kovir (Narok, Lan Exeter, Tridam, Exeter field, Targo coast, Aedd Gynvael, Rakverelin), Poviss (`proviss_dm`, Proviss flatland, Proviss midterr, Velhad), the Kovir and Dragon mountain ranges, Creyden, Malleore, Barefield, Talgar, Tancarville, Pont Vanis, the Western Mountain Range and the isle `inis_porhoet`. Everything south of y = 700 is still generated `loc_####`.

## 8. Impassable mountains: separate province or part of a passable one?

The question: do mountains that nobody can cross get their own province, or are they added to the provinces of the passable land next to them?

What we know `[mod]` from the files in the repository:
- The unit that is blocked is the **location**, not the province. `default.map` has an `impassable_mountains` list of location names, and a `non_ownable` list; both are lists of locations (research doc 04).
- Location templates have wasteland topographies (`mountain_wasteland`, `hills_wasteland`, ...) and the generated map already puts `wasteland_####` locations **inside** the province definitions next to normal locations (46 cases, e.g. `province_001 = { loc_0001 kaedwen_dragon_foothills_mountains_loc_02 wasteland_0004 }`).
- A province in the game is made of the locations of one `province_definition` that one state owns. A wasteland location nobody can own would then be left out of that province in play. We have not seen this tested in game.

Recommendation (to confirm with a small test, section 9):

| Case | Do this | Why |
|---|---|---|
| A thin ridge or a pass between two lands (Blue Mountains, Mahakam rim) | One **wasteland location** (`impassable_mountains`) listed inside the province of its more important neighbour | Keeps province count down; the border stays blocked; no empty province |
| A wide impassable massif (Dragon Mountains core) | Its own `province_definition` with only wasteland locations, in `dragon_mountains_area` | Easy to find, easy to colour on the map, never owned |
| Passable but hard mountains (Kaedwen highlands, Amell passes) | **Not** wasteland. Normal locations with `mountains` topography and high development cost, inside a normal province | Players must be able to own, tax and march through them |

Rule of thumb: if units must be able to walk across it (a pass), it is not impassable; the pass is a normal location, and the walls on both sides are wasteland.

Test before we draw all mountains: put one `wasteland_####` location inside a province with two normal locations, give the province to a country, and check (1) whether the country gets the wasteland location, (2) whether armies can cross it, (3) whether the wasteland location needs to be in `non_ownable` as well.

## 9. Next steps

1. Mark areas and provinces on the drawn map (tool: EU5 Map Maker or the generator), so each filler province gets its place.
2. Write `definitions.txt` from this tree (a script reads the tree and a CSV `province, locations`).
3. Rename `loc_####` locations to real names (lower-case) with a rename table; the generated names file `gen_locations_l_english.yml` follows.
4. Check the doubtful positions (Ban Ard, Gors Velen, Tor Zireael) against the reference map, and add Cintra's neighbours, Kovir's islands and the eastern edge (Korath, Zerrikania, Hakland as a later phase, doc 08 phase 3).
5. Run the wasteland test of section 8.

Update 2026-12-27: four locations were split in Kovir (`narok_province`: `narok_mines_loc_01`; `lan_exeter_province`: `lan_exeter_mines_loc_01..03`); the map now has 859 named locations, 449 passable land locations.

Update 2026-12-27 (2): two Mahakam locations were split: `golden_flow` and `davors_depths` (`mahakam_province`); `mag_turga_steppe_loc_01` is now `yelena_source_loc`. The map has 861 named locations, 451 passable land locations.
