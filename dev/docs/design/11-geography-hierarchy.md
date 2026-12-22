# 11. Geography hierarchy: continent to location

Status: draft v0.2, Dec 22, 2026 (v0.1 Dec 19). Builds on doc 08 (map and provinces). Written from canon (books `[books]`, games `[games]`) and the reference map `[map]`; every name is checked against the drawn map before it enters game files.

**Confidence.** *H* = name and rough position are well known, *M* = known, position approximate, *L* = uncertain or invented placeholder `[mod]`.

## 1. The levels and their keys

| Level | EU5 key suffix | Example | Target count |
|---|---|---|---|
| Continent | `continent` | `the_continent` | 1 |
| Sub-continent | `sub_continent` | `north`, `south` | 2 |
| Region | `_region` | `the_north_region` | 4 |
| Area | `_area` | `temeria_area` | **38** |
| Province (province_definition) | `_province` | `vizima_province` | **291** (tree in section 2) |
| Location | none (plain name) | `vizima` | **1,221 land** + 303 sea (generated map) |

Rules: keys are lower-case with underscores; a location key is the place's name in English book spelling (`vizima`, `novigrad`), and gets the suffix `_2`, `_3` when a name repeats. Provinces average 3.7 locations. The generated names `loc_0001` ... are replaced by real names from this document by a rename table (planned tool). Sea zones are outside the hierarchy.

Province count follows the tree in section 2 (291 provinces). The earlier budget of 331 (The North 85, The Northern Kingdoms 110, The Amell Marches 40, The Alba 96) came from the generated test map and no longer applies.

## 2. The tree

One tree for the whole Continent, from the reference map `map-3.webp` (Nolan Kotulan, "The Continent"), which is the **source of truth** for geopolitics `[map]`. Already drawn provinces in `locations.png` are ignored here; they are redrawn to match this tree.

How to read it:
- Every line below an area is a **province_definition**. The key in the game is the name plus `_province` (`narok` is `narok_province`). Areas end in `_area`, regions in `_region`.
- A province is named after the main settlement or feature printed on the reference map. Tags: `[capital]` the seat of the realm or area, `[port]` a coastal harbour, `[mtn]` mountains (candidate for wasteland locations, section 8), `[forest]`, `[lake]`, `[isle]`.
- Numbers in brackets are province counts.
- Names that repeat get a suffix (`roggeveen`, `roggeveen_cidaris`; `dol_angra`, `dol_angra_marches`).
- Locations (the level below a province) are not listed; they are drawn and named later.

Totals: **291 provinces**, 38 areas, 4 regions, 2 sub-continents. By region: The North 82, The Northern Kingdoms 110, The Amell Marches 44, The Alba 55.

```
the_continent
├── north (sub-continent, north of the Yaruga)
│   ├── the_north_region (82)
│   │   ├── poviss_area (9)
│   │   │   ├── narok  [port]
│   │   │   ├── toina_source
│   │   │   ├── aedd_gynvael
│   │   │   ├── rakverelin
│   │   │   ├── poviss  [capital]
│   │   │   ├── tridam  [port]
│   │   │   ├── velhad
│   │   │   ├── velhad_west
│   │   │   └── western_mountain_range  [mountains]
│   │   ├── kovir_area (9)
│   │   │   ├── lan_exeter  [capital]
│   │   │   ├── talgar
│   │   │   ├── tancarville
│   │   │   ├── yspaden
│   │   │   ├── pont_vanis  [port]
│   │   │   ├── targo
│   │   │   ├── creyden
│   │   │   ├── kovir_marches
│   │   │   └── inis_porhoet  [island]
│   │   ├── dragon_mountains_area (5)
│   │   │   ├── dragon_mountains_west  [mountains]
│   │   │   ├── dragon_mountains_kovir  [mountains]
│   │   │   ├── dragon_mountains_central  [mountains]
│   │   │   ├── dragon_mountains_hengfors  [mountains]
│   │   │   └── dragon_mountains_kaedwen  [mountains]
│   │   ├── hengfors_area (15)
│   │   │   ├── hengfors  [capital]
│   │   │   ├── caingorn
│   │   │   ├── crinfrid
│   │   │   ├── malleore
│   │   │   ├── creigiau
│   │   │   ├── chiava
│   │   │   ├── barefield
│   │   │   ├── braa
│   │   │   ├── kestrel_mountains  [mountains]
│   │   │   ├── great_kestrel  [mountains]
│   │   │   ├── arcsea
│   │   │   ├── luton
│   │   │   ├── yamurlak
│   │   │   ├── jamurlak
│   │   │   └── blaviken  [port]
│   │   ├── redania_area (22)
│   │   │   ├── tretogor  [capital]
│   │   │   ├── oxenfurt
│   │   │   ├── rinde
│   │   │   ├── devils_ford
│   │   │   ├── foam
│   │   │   ├── zgraggen
│   │   │   ├── denesle
│   │   │   ├── guamez
│   │   │   ├── roggeveen
│   │   │   ├── coppertown
│   │   │   ├── duppa
│   │   │   ├── baldhorn  [port]
│   │   │   ├── pindal
│   │   │   ├── knotgrass_meadow
│   │   │   ├── drakenborg
│   │   │   ├── gelibol
│   │   │   ├── esteken_manor
│   │   │   ├── mirt
│   │   │   ├── montecalvo
│   │   │   ├── murivel
│   │   │   ├── egremont
│   │   │   └── redanian_forests  [forest]
│   │   ├── novigrad_area (3)
│   │   │   ├── novigrad  [capital, port]
│   │   │   ├── novigrad_hinterland
│   │   │   └── temple_isle
│   │   ├── kaedwen_area (15)
│   │   │   ├── ard_carraigh  [capital]
│   │   │   ├── vattweir
│   │   │   ├── daevon
│   │   │   ├── leyda
│   │   │   ├── beeches
│   │   │   ├── shaerrawedd  [forest]
│   │   │   ├── kaer_morhen
│   │   │   ├── ban_glean
│   │   │   ├── ban_ard
│   │   │   ├── loc_muinne
│   │   │   ├── est_haemlet
│   │   │   ├── ravine_of_the_hydra  [mountains]
│   │   │   ├── kalkar
│   │   │   ├── tiel
│   │   │   └── kaedwen_dragon_foothills  [mountains]
│   │   └── blue_mountains_area (4)
│   │       ├── blue_mountains_north  [mountains]
│   │       ├── blue_mountains_kaedwen  [mountains]
│   │       ├── blue_mountains_aedirn  [mountains]
│   │       └── blue_mountains_dol_blathanna  [mountains]
│   └── the_northern_kingdoms_region (110)
│       ├── temeria_area (21)
│       │   ├── vizima  [capital]
│       │   ├── white_orchard
│       │   ├── burdorff
│       │   ├── carreras
│       │   ├── zavada
│       │   ├── old_bottoms
│       │   ├── cleves
│       │   ├── mortara
│       │   ├── brenna
│       │   ├── magena
│       │   ├── armeria
│       │   ├── kazwan
│       │   ├── ina
│       │   ├── macibor
│       │   ├── sodden_hill
│       │   ├── keil_fort
│       │   ├── napeus
│       │   ├── vorune
│       │   ├── tukai_hills  [mountains]
│       │   ├── murky_waters
│       │   └── jay_forest  [forest]
│       ├── ellander_area (7)
│       │   ├── ellander
│       │   ├── moen
│       │   ├── dorndal
│       │   ├── houtborg
│       │   ├── white_bridge
│       │   ├── flotsam
│       │   └── temple_of_melitele
│       ├── temerian_pontar_area (6)
│       │   ├── la_valette
│       │   ├── pontaria
│       │   ├── windleg
│       │   ├── findetann
│       │   ├── chippira
│       │   └── tegmond
│       ├── velen_area (9)
│       │   ├── velen
│       │   ├── gors_velen
│       │   ├── crows_perch
│       │   ├── acorn_bay
│       │   ├── dorian
│       │   ├── anchor  [port]
│       │   ├── thanedd_island  [island]
│       │   ├── kissberg
│       │   └── petelsteun
│       ├── brugge_area (8)
│       │   ├── brugge  [capital]
│       │   ├── vidort
│       │   ├── carcano
│       │   ├── burnt_stump
│       │   ├── owl_hills
│       │   ├── kernow
│       │   ├── dillingen
│       │   └── turlough_hills  [mountains]
│       ├── mahakam_area (7)
│       │   ├── mahakam  [mountains]
│       │   ├── mount_carbon  [mountains]
│       │   ├── pass_of_klamat
│       │   ├── angren
│       │   ├── ysgith
│       │   ├── caed_dhu
│       │   └── groenwald_forest  [forest]
│       ├── cidaris_area (10)
│       │   ├── cidaris  [capital, port]
│       │   ├── bremervoord
│       │   ├── roggeveen_cidaris
│       │   ├── vole
│       │   ├── ravelin
│       │   ├── vartburg
│       │   ├── little_marsh
│       │   ├── caelf
│       │   ├── hirundum
│       │   └── adalatte
│       ├── kerack_area (3)
│       │   ├── kerack  [port]
│       │   ├── tiberghien
│       │   └── ansegis
│       ├── verden_area (5)
│       │   ├── verden  [capital]
│       │   ├── hamm
│       │   ├── nastrog
│       │   ├── rozrog
│       │   └── bodrog
│       ├── brokilon_area (4)
│       │   ├── brokilon  [forest]
│       │   ├── duen_canell
│       │   ├── craag_an
│       │   └── col_serrat  [mountains]
│       ├── aedirn_area (11)
│       │   ├── vengerberg  [capital]
│       │   ├── aldersberg
│       │   ├── gulet
│       │   ├── hoshberg
│       │   ├── gwendeith
│       │   ├── eysenlaan
│       │   ├── asheberg
│       │   ├── vergen
│       │   ├── hagge
│       │   ├── upper_aedirn
│       │   └── dol_angra
│       ├── dol_blathanna_area (6)
│       │   ├── dol_blathanna
│       │   ├── upper_posada
│       │   ├── lower_posada
│       │   ├── ban_blathanna
│       │   ├── derg
│       │   └── aen_dal
│       ├── lyria_area (3)
│       │   ├── lyria  [capital]
│       │   ├── ratsburg
│       │   └── spalla
│       ├── rivia_area (3)
│       │   ├── rivia  [capital]
│       │   ├── dillmoor
│       │   └── scala
│       └── skellige_area (7)
│           ├── ard_skellig  [capital]
│           ├── an_skellig
│           ├── spikeroog
│           ├── hindarsfjall
│           ├── undvik
│           ├── faroe
│           └── isle_of_mists  [island]
└── south (sub-continent, south of the Yaruga)
    ├── the_amell_marches_region (44)
    │   ├── cintra_area (8)
    │   │   ├── cintra  [capital, port]
    │   │   ├── coldwater
    │   │   ├── smallton
    │   │   ├── hochebuz
    │   │   ├── ortagor
    │   │   ├── tigg
    │   │   ├── strept
    │   │   └── marnadal
    │   ├── attre_area (3)
    │   │   ├── attre  [port]
    │   │   ├── marnadal_stairs  [mountains]
    │   │   └── armush_mountains  [mountains]
    │   ├── riverdell_area (6)
    │   │   ├── riverdell
    │   │   ├── kagen
    │   │   ├── riedbrune
    │   │   ├── dol_angra_marches
    │   │   ├── slopes
    │   │   └── lac_mondulim  [lake]
    │   ├── amell_range_area (7)
    │   │   ├── amell_range  [mountains]
    │   │   ├── mount_gorgon  [mountains]
    │   │   ├── belhaven
    │   │   ├── vedette
    │   │   ├── fomerol
    │   │   ├── tir_tochair_north  [mountains]
    │   │   └── solveiga_gate
    │   ├── toussaint_area (7)
    │   │   ├── beauclair  [capital]
    │   │   ├── castel_ravello
    │   │   ├── fox_hollow
    │   │   ├── corvo
    │   │   ├── malheur_pass  [mountains]
    │   │   ├── sansretour_pass  [mountains]
    │   │   └── tir_tochair_toussaint  [mountains]
    │   ├── nazair_area (6)
    │   │   ├── nazair  [capital, port]
    │   │   ├── rhys_rhun
    │   │   ├── lake_muredach  [lake]
    │   │   ├── assengard
    │   │   ├── neunreuth
    │   │   └── yelena
    │   └── mag_turga_area (7)
    │       ├── mag_turga
    │       ├── tor_zireael
    │       ├── tarn_mira  [lake]
    │       ├── mil_trachta  [lake]
    │       ├── caravista
    │       ├── mag_deira
    │       └── sudduth
    └── the_alba_region (55)
        ├── metinna_area (7)
        │   ├── metinna  [capital, port]
        │   ├── forgeron
        │   ├── tegamo
        │   ├── lete
        │   ├── unicorn
        │   ├── claremont
        │   └── fano
        ├── ebbing_area (6)
        │   ├── ebbing  [capital]
        │   ├── dun_dare  [port]
        │   ├── tonnerre
        │   ├── salm  [port]
        │   ├── stygga_castle
        │   └── arete
        ├── maecht_area (8)
        │   ├── maecht  [capital]
        │   ├── dudno
        │   ├── malhoun
        │   ├── jealousy
        │   ├── rocayne
        │   ├── im_lebar
        │   ├── thurn
        │   └── loredo
        ├── geso_area (10)
        │   ├── geso  [capital]
        │   ├── amarillo
        │   ├── druigh
        │   ├── tyffi
        │   ├── fen_aspra
        │   ├── sarda
        │   ├── new_forge
        │   ├── glyswen
        │   ├── mount_hnat  [mountains]
        │   └── tir_tochair_geso  [mountains]
        ├── gemmera_area (4)
        │   ├── gemmera  [capital]
        │   ├── daerlan
        │   ├── dyffra
        │   └── darn_dyffra
        ├── etolia_area (5)
        │   ├── etolia  [capital]
        │   ├── eiddon
        │   ├── karkhiv
        │   ├── tower_of_the_winds
        │   └── baccala  [port]
        ├── vicovaro_area (5)
        │   ├── vicovaro  [capital]
        │   ├── ymlac
        │   ├── loc_grim
        │   ├── darn_ymlac
        │   └── tir_tochair_south  [mountains]
        └── nilfgaard_area (10)
            ├── nilfgaard  [capital, port]
            ├── castel_graupian
            ├── tarnhann
            ├── winneburg  [port]
            ├── viroleda
            ├── rowan
            ├── darn_rowan
            ├── ruach
            ├── darn_ruach
            └── lower_alba
```

Notes on placing `[map]`:
- **Hengfors League** (pink on the map) holds Hengfors, Caingorn, Crinfrid, the Kestrel Mountains and the Chiava, Barefield and Braa river towns; it is one area.
- **Kovir** and **Poviss** are the lavender strip in the north-west; Poviss is the western side (Narok, Toina, Velhad). Pont Vanis and Inis Porhoet belong to Kovir.
- **Dol Blathanna** and **Aedirn** are in The Northern Kingdoms (owner decision, south of the Pontar); **Kaedwen** is in The North.
- **Cidaris, Kerack, Verden, Brokilon, Brugge** are in The Northern Kingdoms. **Velen** (Gors Velen, Crow's Perch, Anchor) is an area of its own on the Temerian coast.
- **Metinna** is on the Sylte; its north-bank coast is counted in the Alba (the map prints "Metinna" on both banks).
- **Korath Desert, Zerrikania, Hakland** are only pointers on the east edge, not provinces (doc 08 phase 3).
- Positions marked `[mtn]` that run along an edge (Tir Tochair, Blue Mountains, Dragon Mountains) are long ranges; each entry is one province-sized slice, so the number of slices can change when the real map is drawn.

## 7. Counts so far

| Level | Counted in this draft |
|---|---|
| Continent | 1 |
| Sub-continents | 2 |
| Regions | 4 |
| Areas | 8 (North) + 15 (Northern Kingdoms) + 7 (Marches) + 8 (Alba) = **38** |
| Provinces | **291** (section 2) |
| Named locations | none yet; drawn after the provinces |

### 7.1 Drawn map status (locations.png at commit 6c9598a, Dec 22)

The map image is now **6000 x 3840** (it was 2700 x 3840); the new width holds the east. Colours in the image: **852**.

| Item | Painted now | Target / note |
|---|---|---|
| Land locations with a name in `named_locations` | **479** (406 generated `loc_####`, 37 hand-named, 36 `wasteland_####`) | 1,016 names remain after the dead-location clean-up |
| Sea locations | **260** | |
| Colours with no name (anti-aliasing or unfinished) | **113** | must be merged or named |
| Province definitions in `definitions.txt` | 331 entries; **92 are empty**, 26 list only unpainted locations | the new tree has 291; the file will be regenerated from it |
| Provinces with at least one painted location | **213** | |
| Provinces whose locations are all painted | **164** | |
| Painted locations missing from any province | **41** (the 37 hand-named ones and 4 wastelands) | add to `definitions.txt` |

The hand-named locations show where the north is drawn (map x 780 to 2300, y 50 to 670, top-left of the image): Kovir (Narok, Lan Exeter, Tridam, Exeter field, Targo coast, Aedd Gynvael, Rakverelin), Poviss (`proviss_dm`, Proviss flatland, Proviss midterr, Velhad), the Kovir and Dragon mountain ranges, Creyden, Malleore, Barefield, Talgar, Tancarville, Pont Vanis, the Western Mountain Range and the isle `inis_porhoet`. Everything south of y = 700 is still generated `loc_####`.

## 8. Impassable mountains: separate province or part of a passable one?

The question: do mountains that nobody can cross get their own province, or are they added to the provinces of the passable land next to them?

What we know `[mod]` from the files in the repository:
- The unit that is blocked is the **location**, not the province. `default.map` has an `impassable_mountains` list of location names, and a `non_ownable` list; both are lists of locations (research doc 04).
- Location templates have wasteland topographies (`mountain_wasteland`, `hills_wasteland`, ...) and the generated map already puts `wasteland_####` locations **inside** the province definitions next to normal locations (46 cases, e.g. `province_001 = { loc_0001 loc_0017 wasteland_0004 }`).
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
