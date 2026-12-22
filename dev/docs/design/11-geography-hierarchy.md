# 11. Geography hierarchy: continent to location

Status: draft v0.2, Dec 22, 2026 (v0.1 Dec 19). Builds on doc 08 (map and provinces). Written from canon (books `[books]`, games `[games]`) and the reference map `[map]`; every name is checked against the drawn map before it enters game files.

**Confidence.** *H* = name and rough position are well known, *M* = known, position approximate, *L* = uncertain or invented placeholder `[mod]`.

## 1. The levels and their keys

| Level | EU5 key suffix | Example | Target count |
|---|---|---|---|
| Continent | `continent` | `the_continent` | 1 |
| Sub-continent | `sub_continent` | `north`, `south` | 2 |
| Region | `_region` | `the_north_region` | 4 |
| Area | `_area` | `temeria_area` | about 45 |
| Province (province_definition) | `_province` | `vizima_province` | **331** (current generated map) |
| Location | none (plain name) | `vizima` | **1,221 land** + 303 sea (generated map) |

Rules: keys are lower-case with underscores; a location key is the place's name in English book spelling (`vizima`, `novigrad`), and gets the suffix `_2`, `_3` when a name repeats. Provinces average 3.7 locations. The generated names `loc_0001` ... are replaced by real names from this document by a rename table (planned tool). Sea zones are outside the hierarchy.

Province budget by region (sums to 331): **The North 85**, **The Northern Kingdoms 110**, **The Amell Marches 40**, **The Alba 96**.

## 2. The tree

Short form:

```
the_continent
├── north (sub-continent, north of the Yaruga)
│   ├── the_north_region ................ 85 provinces
│   └── the_northern_kingdoms_region .... 110 provinces
└── south (sub-continent, south of the Yaruga)
    ├── the_amell_marches_region ........ 40 provinces
    └── the_alba_region ................. 96 provinces
```

Full form down to locations (example for the first area; the same shape for every area). Keys use the suffixes of section 1; the `(...)` notes are not part of the keys:

```
the_continent
├── north (sub-continent, north of the Yaruga)
│   ├── the_north_region
│   │   ├── kovir_area
│   │   │   ├── narok_province
│   │   │   │   ├── narok_flatland        (location, painted)
│   │   │   │   ├── narok_horn            (location, painted)
│   │   │   │   └── narok_west_cost       (location, painted)
│   │   │   ├── lan_exeter_province
│   │   │   │   ├── lan_exeter            (location, painted, capital)
│   │   │   │   └── exeter_field          (location, painted)
│   │   │   └── tridam_province
│   │   │       └── tridam                (location, painted)
│   │   ├── poviss_area
│   │   ├── hengfors_area
│   │   └── ...
│   └── the_northern_kingdoms_region
│       └── ...
└── south (sub-continent, south of the Yaruga)
    └── ...
```

Location keys in the drawn map still mix cases (`Lan_Exeter`, `creyden_flat`); the rename step (section 8) makes them lower-case.

## 3. Region 1: The North (north of the Pontar)

| Area | Provinces (province_definitions) | Key locations | Conf. |
|---|---|---|---|
| `kovir_area` | `lan_exeter_province` (capital), `narok_province` (port), `tridam_province`, `kovir_coast_province`, `kovir_fjords_province`, `kovir_pass_province`, `kovir_highlands_province` | Lan Exeter, Narok, Tridam | M |
| `poviss_area` | `poviss_lowlands_province`, `poviss_mountains_province`, `poviss_river_province`, `poviss_marches_province` | Poviss towns (names from the map) | M |
| `hengfors_area` | `hengfors_province`, `hengfors_valleys_province`, `hengfors_lake_province` | Hengfors | M |
| `dragon_mountains_area` | `dragon_peaks_north_province`, `dragon_peaks_west_province`, `dragon_pass_province`, `dragon_foothills_province` | mountain passes (names from the map) | M |
| `redania_area` | `tretogor_province` (capital), `oxenfurt_province` (university on the Pontar), `rinde_province`, `redanian_pontar_province`, `redanian_coast_province`, `redanian_forests_province`, `redanian_marches_province`, `redanian_plains_province` | Tretogor, Oxenfurt, Rinde | H |
| `novigrad_area` | `novigrad_province` (city, Temple Isle, Hierarch Square), `novigrad_hinterland_province`, `novigrad_harbour_province` | Novigrad, Temple Isle | H |
| `kaedwen_area` | `ard_carraigh_province` (capital), `kaer_morhen_province`, `kaedwen_highlands_province`, `kaedwen_plains_province`, `kaedwen_foothills_province`, `kaedwen_border_province`, `kaedwen_northern_province` | Ard Carraigh, Kaer Morhen, Gors Velen *(position L)* | H/M |
| `blue_mountains_area` | `blue_mountains_north_province`, `blue_mountains_south_province`, `blue_pass_province` | passes (names from the map) | M |
| `north_pontar_area` | provinces along the north bank of the Pontar between Redania and Kaedwen | river towns | L |

### 3.1 Full tree of the_north_region (85 provinces)

Down to provinces only. Names are keys without the `_province` suffix to keep the lines short. `*` = name taken from the drawn map (`locations.png`), `[F]` = filler province named by pattern `<area>_N`, to be renamed when the map is finished. Confidence of the area grouping is in section 3. This table sets the per-area counts and replaces the rough ones above; the sum is **85**.

```
the_north_region (85)
├── kovir_area (10)
│   ├── narok *
│   ├── lan_exeter *            (capital)
│   ├── tridam *
│   ├── targo_coast *
│   ├── aedd_gynvael *
│   ├── rakverelin *
│   ├── kovir_coast
│   ├── kovir_fjords
│   ├── kovir_pass
│   └── kovir_highlands
├── poviss_area (8)
│   ├── poviss_lowlands
│   ├── poviss_mountains
│   ├── poviss_river
│   ├── poviss_marches
│   ├── poviss_midlands *
│   ├── velhad_north *
│   ├── velhad_west *
│   └── velhad_mountains *
├── hengfors_area (5)
│   ├── hengfors
│   ├── hengfors_valleys
│   ├── hengfors_lake
│   ├── hengfors_4 [F]
│   └── hengfors_5 [F]
├── creyden_area (8)            (drawn names, area grouping L)
│   ├── creyden *
│   ├── malleore *
│   ├── barefield *
│   ├── talgar *
│   ├── tancarville *
│   ├── chiava *
│   ├── braa *
│   └── great_kestrel *
├── dragon_mountains_area (10)
│   ├── dragon_peaks_north
│   ├── dragon_peaks_west
│   ├── dragon_pass
│   ├── dragon_foothills
│   ├── kovir_mountain_range *
│   ├── north_dragon_mountains *
│   ├── dragon_mountains_7 [F]
│   ├── dragon_mountains_8 [F]
│   ├── dragon_mountains_9 [F]
│   └── dragon_mountains_10 [F]
├── redania_area (12)
│   ├── tretogor                (capital)
│   ├── oxenfurt
│   ├── rinde
│   ├── redanian_pontar
│   ├── redanian_coast
│   ├── redanian_forests
│   ├── redanian_marches
│   ├── redanian_plains
│   ├── redania_9 [F]
│   ├── redania_10 [F]
│   ├── redania_11 [F]
│   └── redania_12 [F]
├── novigrad_area (4)
│   ├── novigrad                (city, Temple Isle)
│   ├── novigrad_hinterland
│   ├── novigrad_harbour
│   └── novigrad_4 [F]
├── kaedwen_area (12)
│   ├── ard_carraigh            (capital)
│   ├── kaer_morhen
│   ├── kaedwen_highlands
│   ├── kaedwen_plains
│   ├── kaedwen_foothills
│   ├── kaedwen_border
│   ├── kaedwen_northern
│   ├── kaedwen_8 [F]
│   ├── kaedwen_9 [F]
│   ├── kaedwen_10 [F]
│   ├── kaedwen_11 [F]
│   └── kaedwen_12 [F]
├── blue_mountains_area (6)
│   ├── blue_mountains_north
│   ├── blue_mountains_south
│   ├── blue_pass
│   ├── blue_mountains_4 [F]
│   ├── blue_mountains_5 [F]
│   └── blue_mountains_6 [F]
└── north_pontar_area (10)
    ├── north_pontar_1 [F]
    ├── north_pontar_2 [F]
    ├── ...
    └── north_pontar_10 [F]
```

Counts: Kovir 10, Poviss 8, Hengfors 5, Creyden 8, Dragon Mountains 10, Redania 12, Novigrad 4, Kaedwen 12, Blue Mountains 6, North Pontar 10 = **85**. Named (canon or drawn-map names): **56**; filler `[F]`: **29** (all ten `north_pontar_*` and 19 in other areas).

Drawn names that are not yet placed in the tree: `Western_Mountain_Range` (x 779, y 342, near the Kovir coast), `Pont_Vanis` (x 1326, y 451) and the island `inis_porhoet` (x 897, y 665). They need an area decision from the map owner.

About 40 named provinces above; the rest of the 85 are unnamed filler provinces drawn on the map and named by the pattern `<area>_N_province`.

## 4. Region 2: The Northern Kingdoms (between the Pontar and the Yaruga, plus Skellige)

| Area | Provinces | Key locations | Conf. |
|---|---|---|---|
| `temeria_area` | `vizima_province` (capital), `ellander_province` (Great Temple of Melitele), `maribor_province`, `temerian_pontar_province`, `temerian_yaruga_province`, `temerian_forests_province`, `temerian_hills_province`, `sodden_province` | Vizima, Ellander, Maribor, Sodden | H |
| `lyria_area` | `lyria_province`, `lyrian_hills_province`, `lyrian_river_province` | Lyria | H |
| `rivia_area` | `rivia_province`, `rivian_hills_province`, `rivian_forest_province` | Rivia | H |
| `aedirn_area` | `vengerberg_province` (capital), `aedirn_plains_province`, `aedirn_pontar_province`, `aedirn_forest_province`, `ban_ard_province` *(position L: Aedirn or Kaedwen)* | Vengerberg, Ban Ard | H/M |
| `dol_blathanna_area` | `dol_blathanna_province` (elven vale), `dol_blathanna_woods_province` | Dol Blathanna | H |
| `mahakam_area` | `mount_carbon_province`, `mahakam_east_province`, `mahakam_west_province`, `gorthur_gvaed_province`, `mahakam_halls_province` | Mount Carbon, Gorthur Gvaed | M |
| `brokilon_area` | `duen_canell_province` (sacred grove), `brokilon_north_province`, `brokilon_south_province` | Duen Canell | H |
| `verden_area` | `verden_province`, `verden_coast_province`, `verden_river_province` | Verden | H |
| `kerack_area` | `kerack_province`, `kerack_coast_province` | Kerack | H |
| `cidaris_area` | `cidaris_province`, `cidaris_coast_province`, `cidaris_hills_province` | Cidaris | H |
| `brugge_area` | `brugge_province`, `brugge_coast_province` | Brugge | M |
| `yaruga_valley_area` | provinces on both banks of the Yaruga | river fords | L |
| `skellige_area` (Witcher 3 model, doc 08) | `ard_skellig_province` (Kaer Trolde, Urialla Harbour), `an_skellig_province`, `hindarsfjall_province`, `spikeroog_province`, `undvik_province`, `faroe_province` | Kaer Trolde, Urialla | H `[games]` |
| `isle_of_mists_area` | `isle_of_mists_province` | Isle of Mists | M |

Skellige clans (`[games]`): an Craite, Drummond, Tuirseach, Heymaey, Dimun, Brokvar; clan names bind to island provinces by game map.

## 5. Region 3: The Amell Marches (between the Yaruga and the Sylte)

| Area | Provinces | Key locations | Conf. |
|---|---|---|---|
| `cintra_area` | `cintra_province` (capital), `cintra_coast_province`, `cintra_hills_province`, `fox_hollow_province` | Cintra | H |
| `amell_mountains_area` | `amell_pass_province`, `amell_north_province`, `amell_south_province` | Amell passes | H |
| `nazair_area` | `nazair_province`, `nazair_coast_province`, `tor_zireael_province` *(position L)* | Nazair | M |
| `mag_turga_area` | `mag_turga_province`, `mag_turga_marshes_province` | Mag Turga | M |
| `toussaint_area` | `beauclair_province` (capital), `toussaint_vineyards_province`, `toussaint_coast_province`, `toussaint_hills_province` | Beauclair | H `[games]` |
| `sylte_north_area` | provinces along the north bank of the Sylte | river towns | L |

## 6. Region 4: The Alba (south of the Sylte)

| Area | Provinces | Key locations | Conf. |
|---|---|---|---|
| `nilfgaard_area` | `nilfgaard_province` (capital, Nilfgaard city), `nilfgaard_river_province`, `darn_ruach_province`, `darn_rowan_province`, `loc_grim_province`, `winneburg_province`, `tarnhann_province`, `ymlac_province` | Nilfgaard, Darn Ruach, Darn Rowan, Loc Grim, Winneburg, Tarnhann, Ymlac | M `[map]` |
| `metinna_area` | `metinna_province`, `metinna_plains_province`, `metinna_coast_province` | Metinna | M |
| `maecht_area` | `maecht_province`, `maecht_valleys_province`, `maecht_hills_province` | Maecht | M |
| `geso_area` | `geso_province`, `geso_valleys_province` | Geso | M |
| `ebbing_area` | `ebbing_province`, `ebbing_coast_province`, `salm_province` | Ebbing, Salm | M |
| `gemmera_area` | `gemmera_province`, `gemmera_hills_province` | Gemmera | M |
| `etolia_area` | `etolia_province`, `etolia_river_province`, `eiddon_province` | Etolia, Eiddon | M |
| `vicovaro_area` | `vicovaro_province`, `upper_alba_province`, `vicovaro_hills_province` | Vicovaro | M |
| `southern_coast_area` | coastal provinces on the Gulf of Praxeda | ports | L |

## 7. Counts so far

| Level | Counted in this draft |
|---|---|
| Continent | 1 |
| Sub-continents | 2 |
| Regions | 4 |
| Areas | 9 (North) + 14 (Northern Kingdoms) + 6 (Marches) + 9 (Alba) = **38** |
| Named provinces | about 150 of the 331 target; the rest are filler provinces named by pattern |
| Named locations (cities, castles, ports) | about 55 |

### 7.1 Drawn map status (locations.png at commit 6c9598a, Dec 22)

The map image is now **6000 x 3840** (it was 2700 x 3840); the new width holds the east. Colours in the image: **852**.

| Item | Painted now | Target / note |
|---|---|---|
| Land locations with a name in `named_locations` | **479** (406 generated `loc_####`, 37 hand-named, 36 `wasteland_####`) | 1,016 names remain after the dead-location clean-up |
| Sea locations | **260** | |
| Colours with no name (anti-aliasing or unfinished) | **113** | must be merged or named |
| Province definitions in `definitions.txt` | 331 entries; **92 are empty**, 26 list only unpainted locations | budget 331 |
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
2. Write `definitions.txt` from this tree (script reads a CSV `area, province, locations`).
3. Rename `loc_####` locations to real names (lower-case) with a rename table; the generated names file `gen_locations_l_english.yml` follows.
4. Check the doubtful positions (Ban Ard, Gors Velen, Tor Zireael) against the reference map, and add Cintra's neighbours, Kovir's islands and the eastern edge (Korath, Zerrikania, Hakland as a later phase, doc 08 phase 3).
5. Run the wasteland test of section 8.
