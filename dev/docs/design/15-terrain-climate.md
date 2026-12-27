# 15. Terrain and climate

Status: first draft (Dec 2026). A plan only: **nothing here has been applied to `location_templates.txt`.**
Impassable locations (wasteland topographies, `impassable_mountains`) are **not touched**, as the owner asked.
Tags: `[books]`, `[games]`, `[fan]`, `[map]`, `[mod]`. Confidence: High / Medium / Low. EU5 mapping: Verified (checked in this repo) / To verify.

Related: [08-map-provinces.md](08-map-provinces.md), [11-geography-hierarchy.md](11-geography-hierarchy.md),
[14-resource-placement.md](14-resource-placement.md) (resources depend on terrain).

---

## 1. What the engine offers (Verified in this repo)

Each passable location has three terrain fields in its template: `topography`, `vegetation` and `climate`.

**Topographies we use** (`in_game/common/topography`): `flatland` (move 1.0), `hills` (move 1.5, defender +1, development -25%),
`plateau` (1.25, defender +1, development -10%), `wetlands` (1.5, defender +1, development -30%),
`mountains` (move 2, defender +2, population capacity -50%, development -50%, blocked in winter).
Wasteland versions (`mountain_wasteland` and so on) are the impassable ones.

**Vegetation** (`in_game/common/vegetation`): `sparse`, `grasslands` (food bonus), `farmland` (largest food bonus), `woods` (move 1.25, defender +1),
`forest` (move 1.5, defender +1, no food bonus), `jungle` (not used), plus `desert`.

**Climates** (`in_game/common/climates`), with the numbers that matter for balance:

| Climate | Winter | Population capacity | Use for |
|---|---|---|---|
| `subpolar` | severe | -5% (development -5%) | Kovir, Poviss, Hengfors, Kaedwen |
| `continental` | normal | +50% | most of the North and Marches |
| `oceanic` | mild | +100% | west coast, Skellige, Cintra, Brokilon |
| `cold_semi_arid` | mild | +15% | Metinna steppe |
| `mediterranean` | none | +150% | Toussaint, Geso, Etolia, Nilfgaard |
| `subtropical` | none | +100% | Lower Alba delta |
| `arid`, `arctic`, `tropical`, `hot_semi_arid`, `cold_arid` | | | edge cases only |

**Balance warning:** `mediterranean` adds +150% population capacity against +50% for `continental`, so a Mediterranean location holds about 1.7 times the people of a continental one. Making all of the South mediterranean
makes Nilfgaard a population giant by design. That fits "a rich empire of the south" but it should be a choice, not an accident. Tune in playtest.

---

## 2. How this plan was made

1. **Reference map `map-3.webp`.** I aligned it to `locations.png` automatically by fitting its land mask to ours (scale about 1.07; checked by eye on the Redania and Temeria coast, where the outlines coincide).
   Then I measured, inside every location, the fraction of dark ink (mountain, forest and city icons) and of teal (marsh and lakes).
   Results are in `dev/data/ref_map_features.csv`. A location with at least 30% ink becomes `hills` (the passable ones are mostly flat; mountains were made impassable).
2. **Names.** Words such as forest, hills, marsh, steppe, valley and pass in the owner's new names set the terrain (a name is the owner's own description).
3. **Area profiles** (`dev/data/terrain_profiles.json`): default climate and vegetation for each area and province.
4. **Hand rules** (`dev/data/terrain_overrides.csv`): facts the owner stated (passable forests, plains named after mountains) and lore sites. These win over everything else.

Method limits: the reference map draws forests with dark icons that look like mountain ink, so **forests are found mostly from names and lore, not from the image**.
The template values from the old generator are close to random, so I do not use them (only 54 of 445 passable locations keep their old values).

Files: `terrain_plan.csv` (one row per location, with current and proposed values and the basis), `plan_terrain.py` (regenerates it).

---

## 3. Region summary

| Area | Climate | Terrain character | Source / confidence |
|---|---|---|---|
| Kovir, Poviss | subpolar | Coast, low hills, forest; Dragon Mountains to the north | `[map]` Medium |
| Hengfors League | subpolar (north), continental (Creyden, Caingorn) | Forested lowland | `[map]` Medium |
| Kaedwen | subpolar (north), continental (south valleys) | Mountain kingdom; passable valleys | `[map]` Medium |
| Redania | continental, oceanic on the coast | Rolling lowland, farmland; the Pontar valley | `[map]` `[fan]` Medium |
| Temeria | continental, oceanic on the coast | Lowland, river valleys, Jay Forest; Mahakam in the east | `[map]` Medium |
| Velen | oceanic | Marsh, woods, low hills (the most swampy region in the games) | `[games]` Medium |
| Aedirn, Lyria, Rivia | continental | Hills and valleys under the Blue Mountains | `[map]` Medium |
| Dol Blathanna | continental | Wooded valley | `[map]` Medium |
| Cidaris, Kerack, Verden | oceanic | Coastal plain | `[map]` Medium |
| Brokilon | oceanic | Dense forest (`forest`, the slowest terrain) | `[books]` `[games]` High |
| Skellige | oceanic | Rocky islands, sparse vegetation | `[games]` High |
| Cintra, Sodden | oceanic | Coastal hills and valleys, vineyards in Sodden | `[map]` Medium |
| Amell Marches (Yelena) | continental | Mountain valleys and the Mag Turga lakes | `[map]` Medium |
| North and South Metinna | cold semi-arid | Steppe | `[fan]` Medium |
| Toussaint (Beauclair, Ravello) | mediterranean | Vineyards and farmland | `[fan]` Medium |
| Velda, Maecht | continental, oceanic on the coast | Green valleys | `[map]` Low |
| Geso, Etolia, Nilfgaard | mediterranean | Plains and olive hills | `[map]` Medium |
| Lower Alba | subtropical | River delta | `[map]` Low |

Rough picture of the plan: **412 flatland, 30 hills, 2 mountains, 1 wetlands.**
Almost all passable land is flat because the owner made the mountains impassable.

| Topography | Locations |
|---|---|
| flatland | 412 |
| hills | 30 |
| mountains | 2 |
| wetlands | 1 |

| Vegetation | Locations |
|---|---|
| grasslands | 242 |
| farmland | 78 |
| woods | 73 |
| sparse | 38 |
| forest | 14 |

| Climate | Locations |
|---|---|
| continental | 225 |
| oceanic | 96 |
| mediterranean | 62 |
| subpolar | 44 |
| cold_semi_arid | 13 |
| subtropical | 4 |
| arid | 1 |

---

## 4. Hand rules

| Location | Topography / vegetation / climate | Reason |
|---|---|---|
| `Creyden_forest` | flatland / forest / - | owner: passable forest |
| `Malleore_forest` | flatland / forest / - | owner: passable forest |
| `fiery_mountains_foothills_loc_01` | flatland / grasslands / - | owner: plain |
| `fiery_mountains_foothills_loc_02` | flatland / grasslands / - | owner: plain |
| `velhad_valley` | flatland / grasslands / - | owner: plain between mountains |
| `zerrikania_desert_pass_loc` | flatland / sparse / arid | owner: passable pass |
| `carreras_eysenlaan_pass_loc` | hills / sparse / - | passable corridor through the impassable block |
| `mahakam_mountains_01` | mountains / sparse / - | Mahakam |
| `mahakam_mountains_loc_02` | mountains / sparse / - | Mahakam |
| `thanedd_island` | hills / sparse / oceanic | island with the mages' towers |
| `brokilon_forest_south_loc` | flatland / forest / oceanic | Brokilon |
| `brokilon_forest_north_loc` | flatland / forest / oceanic | Brokilon |
| `brokilon_mid_forest_loc` | flatland / forest / oceanic | Brokilon |
| `brokilon_west_forest_corridor_loc` | flatland / forest / oceanic | Brokilon |
| `craag_an` | flatland / forest / oceanic | Brokilon |
| `duen_canell` | flatland / forest / oceanic | Brokilon |
| `col_serrai` | hills / forest / oceanic | Brokilon pass |
| `dan_blathanna` | hills / forest / continental | Dol Blathanna |
| `lower_posada` | flatland / forest / continental | Dol Blathanna |
| `upper_posada` | hills / forest / continental | Dol Blathanna |
| `dol_blathanna_mountains_loc` | hills / forest / continental | Dol Blathanna |
| `little_marsh` | wetlands / grasslands / oceanic | marsh name |
| `velen_hills_loc` | hills / forest / oceanic | Jay Forest |

Locations flagged for review (teal on the reference map, possibly a marsh or lake):

| Location | Basis |
|---|---|
| `caed_dhu` | profile; ref:teal 0.20 (marsh or lake?) |
| `findetann` | profile; ref:dark 0.30; ref:teal 0.15 (marsh or lake?) |
| `kernow` | profile; ref:teal 0.15 (marsh or lake?) |
| `vidort` | profile; ref:teal 0.19 (marsh or lake?) |

---

## 5. Earthquakes, volcanoes and other hazards

What the engine does (Verified):

- **Earthquakes** are a pulse (`earthquake_location_pulse` in `on_action/location_pulses.txt`) that picks **one random location each month** and fires
  `earthquake_events.90`, `.91` or `.92` (minor, major, catastrophic in a 16:4:1 ratio). The event needs only an owner. Vanilla earthquakes are historical
  (Friuli, Basel, Lisbon and so on), so **nothing in the map data says where earthquakes should happen**. A `has_earthquakes` trigger exists; where it gets its data is **To verify**.
- **Volcanoes** are checked monthly for the locations listed in `default.map`. **Our `default.map` has no such list, so the mod has no volcanoes.**
- Weather fronts and storms are driven by topography (`weather_*_strength_change_percent`) and are not set per location.

Lore proposals `[mod]` (Low, the books and games name no active volcano or fault):

| Idea | Where | Mechanism |
|---|---|---|
| Earthquakes in mountain regions only | Mahakam, Blue Mountains, Tir Tochair | Restrict the minor/major/catastrophic events to `topography = mountains` or `hills`; needs an events override. |
| Silent volcano | "Fiery Mountains" foothills (gorgon area) | Only if we add a volcano list; the owner says the foothills are plains, so the name is a hint only. |
| Floods | Pontar and Velen marsh | Event, tied to `wetlands` and river locations. Later. |
| Harsh winters | Kovir, Kaedwen | Already provided by the `subpolar` climate (severe winter). |

---

## 6. Next steps

1. The owner reads sections 3 and 4 and corrects `terrain_profiles.json` and `terrain_overrides.csv`.
2. Decide whether the South stays fully `mediterranean` (section 1 warning).
3. Re-run `plan_terrain.py`, then write the plan into the templates (a small apply script, like the resource one).
4. Then re-run `plan_resources.py`, because it reads topography.
5. Re-bake the terrain textures in the official `-map_editor` so the map **looks** like the data (forests, hills, marsh). The data alone does not paint the terrain.

---

## 7. Placement by location

Format: `location topography/vegetation/climate`. `*` marks a hand rule; `?` marks a location to review. The same data, with the basis, is in `dev/data/terrain_plan.csv`.

### hengfors league area

- **barefield**: Barefield_Town flat/woods/subpol; Barefield_corridor flat/woods/subpol; Braa_flat flat/woods/subpol; Chiava_flat flat/woods/subpol
- **malleore**: Creigiau flat/woods/subpol; Malleore_Corridor flat/woods/subpol; Malleore_forest flat/forest/subpol*; Malleore_town flat/woods/subpol
- **creyden**: Creyden_Brea_Bank flat/woods/cont; Creyden_forest flat/forest/cont*; Creyden_town flat/woods/cont; Tancarville flat/woods/cont; creyden_flat flat/woods/cont
- **yamurlak**: blaviken flat/woods/subpol; jamurlak flat/woods/subpol; yamurlak_barrens_loc flat/woods/subpol; luton flat/woods/subpol; yspaden flat/woods/subpol
- **caingorn**: crinfrid flat/woods/cont; hengfors flat/woods/cont; caingorn_plateau_loc flat/woods/cont

### kovir area

- **lan exeter**: Exeter_field flat/woods/subpol; Velhad_north flat/woods/subpol; lan_exeter flat/woods/subpol; targo_cost flat/woods/subpol; velhad_source hills/woods/subpol; velhad_valley flat/grass/subpol*
- **pont vanis**: Pont_Vanis flat/woods/subpol; Talgar_flat flat/woods/subpol; talgar flat/woods/subpol
- **narok**: Rakverelin flat/woods/subpol; inis_porhoet flat/woods/subpol; narok_flat flat/woods/subpol; narok_west_coast flat/woods/subpol; toina_source hills/woods/subpol
- **poviss**: aedd_gynvael flat/woods/subpol; aedd_neck flat/woods/subpol; proviss_flat flat/woods/subpol; tridam flat/woods/subpol

### temeria area

- **pontaria**: acorn_bay flat/grass/ocean; chippira flat/grass/cont; crows_perch flat/grass/ocean; findetann hills/sparse/cont?; tegmond flat/grass/cont; windley flat/grass/cont
- **velen**: anchor flat/woods/ocean; dorian flat/woods/ocean; gors_velen flat/woods/ocean; thanedd_island hills/sparse/ocean*
- **armeria**: armeria flat/grass/cont; brenna flat/grass/cont; armeria_steppe_loc flat/grass/cont; mayena flat/grass/cont; old_bottoms_loc flat/grass/cont
- **ellander**: bondar flat/grass/cont; ellander flat/grass/cont; flotsam flat/grass/cont; houtborg flat/grass/cont; moen flat/grass/cont; temple_of_melitele flat/grass/cont; white_bridge flat/grass/cont
- **brugge**: brugge flat/grass/cont; burnt_stump flat/grass/cont; dillinger flat/grass/cont; kernow flat/grass/ocean?; brugge_steppe_loc_01 flat/grass/cont; brugge_steppe_loc_02 flat/grass/cont; vidort flat/grass/cont?
- **maribor**: burdorff flat/grass/cont; carreras flat/grass/cont; cleves flat/grass/cont; dorndal flat/grass/cont; maribor_hills_loc flat/grass/cont; maribor_steppe_loc flat/grass/cont; maribor flat/grass/cont; mortara_loc flat/grass/cont; zavada flat/grass/cont
- **angren**: caed_dhu flat/grass/cont?; dregsdon flat/grass/cont; dregsdon_east_fields flat/grass/cont; groundcherry_forest flat/forest/cont; angren_plateau_loc flat/grass/cont; angren_steppe_loc hills/sparse/cont
- **mahakam**: carbon_south_west_loc hills/sparse/cont; carreras_eysenlaan_pass_loc hills/sparse/cont*; mahakam_mountains_01 mtn/sparse/cont*; mahakam_mountains_loc_02 mtn/sparse/cont*
- **carcano**: carcano flat/grass/cont; pass_of_klamat flat/grass/cont; razwan flat/grass/cont; red_port flat/grass/cont; sodden_hill flat/grass/cont
- **vizima**: la_valette flat/grass/cont; vizima_hills_loc flat/grass/cont; morky_waters flat/grass/cont; vizima_loc flat/grass/cont; white_orchard flat/grass/cont
- **napeys**: napeys_steppe_loc flat/grass/cont; napeys flat/grass/cont; petrelsteyn flat/grass/cont; rissberg flat/grass/cont; vorune flat/grass/cont

### aedirn area

- **vengerberg**: aldersberg flat/grass/cont; eysenlaan flat/grass/cont; eysenlaan_vengerberg_fields flat/grass/cont; vengerberg_hills_loc flat/grass/cont; vengerberg_loc flat/grass/cont
- **asheberg**: asheberg flat/grass/cont; asheberg_gulet_fields flat/grass/cont; gulet flat/grass/cont; asheberg_mountains_loc flat/grass/cont; asheberg_plateau_loc_02 flat/grass/cont
- **upper aedirn**: berg_aen_dal flat/grass/cont; hagge flat/grass/cont; kaikar flat/grass/cont; upper_aedirn_steppe_loc flat/grass/cont; tiel flat/grass/cont; vergen flat/grass/cont; vergen_tiel_fields flat/grass/cont
- **dol blathanna**: dan_blathanna hills/forest/cont*; dol_blathanna_mountains_loc hills/forest/cont*; lower_posada flat/forest/cont*; upper_posada hills/forest/cont*
- **rivia**: dillmoor flat/grass/cont; rivia_steppe_loc flat/grass/cont; otok_loc flat/grass/cont; ratsburg flat/grass/cont; rivia flat/grass/cont
- **hushberg**: gwendeith flat/grass/cont; hoshberg flat/grass/cont; hushberg_steppe_loc flat/grass/cont
- **lyria**: lyria_steppe_loc flat/grass/cont; lyria flat/grass/cont; scala flat/grass/cont; spalla flat/grass/cont

### geso area

- **amarillo**: amarillo flat/grass/medit; amarillo_north_hills hills/grass/medit; druigh flat/grass/medit; amarillo_forest_loc flat/grass/medit; tyffi flat/grass/medit
- **glyswen**: fen_aspra flat/grass/medit; glyswen flat/grass/medit; glyswen_plateau_loc flat/grass/medit; glyswen_forest_loc flat/grass/medit
- **sarda**: sarda_hills_loc flat/grass/medit; sarda_forest_loc flat/grass/medit; sarda_plateau_loc flat/grass/medit; new_forge flat/grass/medit; sarda flat/grass/medit
- **magne pass**: magne_pass_mountains_loc flat/grass/medit; magne_pass_fields_loc flat/grass/medit; magne flat/grass/medit

### coast kingdoms area

- **east skellige**: an_skellig hills/sparse/ocean; blandate_loc hills/sparse/ocean; faroe hills/sparse/ocean; gedyneith_loc flat/sparse/ocean; hindersfiall hills/sparse/ocean; kaer_trolde hills/sparse/ocean
- **kerack**: ansegis flat/grass/ocean; cizmar flat/grass/ocean; kerack_steppe_loc flat/grass/ocean; kerack_mountains_loc flat/grass/ocean; tiberghien flat/grass/ocean
- **west skellige**: aringbjorn hills/sparse/ocean; fayrlund_loc hills/sparse/ocean; fyresdal_loc flat/sparse/ocean; holmsteins_loc hills/sparse/ocean; isle_of_mists_loc hills/sparse/ocean; spikeroog hills/sparse/ocean; undvik hills/sparse/ocean
- **verden**: bodrog flat/grass/ocean; hamm flat/grass/ocean; verden_steppe_loc_01 flat/grass/ocean; verden_steppe_loc_02 flat/grass/ocean; verden_steppe_loc_03 flat/grass/ocean; nastrog flat/grass/ocean; rozrog flat/grass/ocean
- **bremervoord**: bremervood_loc flat/grass/ocean; ravelin flat/grass/ocean; roggeveen flat/grass/ocean; vole flat/grass/ocean
- **brokilon**: brokilon_mid_forest_loc flat/forest/ocean*; brokilon_west_forest_corridor_loc flat/forest/ocean*; col_serrai hills/forest/ocean*; craag_an flat/forest/ocean*; duen_canell flat/forest/ocean*
- **cidaris**: caelf flat/grass/ocean; cidaris flat/grass/ocean; kerack flat/grass/ocean; little_marsh wet/grass/ocean*; cidaris_plateau_loc flat/grass/ocean; vartburg flat/grass/ocean

### kaedwen area

- **ard carraigh**: ard_carraigh flat/sparse/subpol; daevon flat/sparse/subpol; kaer_morhen flat/sparse/subpol; ard_carraigh_barrens_loc flat/sparse/subpol
- **ban glean**: ban_ard flat/grass/cont; ban_glean flat/grass/cont; est_haemlet flat/grass/cont; ban_glean_steppe_loc flat/grass/cont; loc_muinne flat/grass/cont
- **beaches fields**: beeches flat/grass/cont; beaches_fields_hills_loc flat/grass/cont; beaches_fields_steppe_loc_01 flat/grass/cont; beaches_fields_steppe_loc_02 flat/grass/cont; beaches_fields_steppe_loc_03 flat/grass/cont; ravine_of_the_hydra flat/grass/cont
- **shaerrawedd**: leyda flat/grass/cont; shaerrawedd_mountains_loc flat/grass/cont; shaerrawedd_steppe_loc_01 flat/grass/cont; shaerrawedd_steppe_loc_02 flat/grass/cont; shaerrawedd flat/grass/cont
- **kaedwen dragon foothills**: kaedwen_dragon_foothills_mountains_loc_01 flat/sparse/subpol; kaedwen_dragon_foothills_mountains_loc_02 flat/sparse/subpol; kaedwen_dragon_foothills_plateau_loc flat/sparse/subpol; kaedwen_dragon_foothills_barrens_loc_01 flat/sparse/subpol; kaedwen_dragon_foothills_barrens_loc_02 flat/sparse/subpol; kaedwen_dragon_foothills_barrens_loc_03 flat/sparse/subpol; kaedwen_dragon_foothills_barrens_loc_04 flat/sparse/subpol; kaedwen_dragon_foothills_barrens_loc_05 flat/sparse/subpol; wattweir flat/sparse/subpol
- **gwenllech lixela**: gwenllech_lixela_barrens_loc_01 flat/grass/cont; gwenllech_lixela_barrens_loc_02 flat/grass/cont; gwenllech_lixela_steppe_loc_01 flat/grass/cont; gwenllech_lixela_steppe_loc_02 flat/grass/cont

### yelena area

- **mag turga**: assengard flat/grass/cont; mag_turga_steppe_loc_01 flat/grass/cont; mag_turga_steppe_loc_02 flat/grass/cont; mag_deira flat/grass/cont; neunreuth flat/grass/cont; tor_zirael_loc flat/grass/cont
- **sudduth**: curavista_loc flat/grass/cont; sudduth_steppe_loc flat/grass/cont; sudduth_hills_loc flat/grass/cont; martblanc_and_sansmerci_pass hills/sparse/cont; sudduth_fields flat/grass/cont; sudduth_fields_east flat/grass/cont
- **nazair**: nazair_plateau_loc_01 flat/grass/cont; nazair_hills_loc_01 flat/grass/ocean; nazair_hills_loc_02 flat/grass/cont; nazair_steppe_loc flat/grass/cont; nazair_plateau_loc_02 flat/grass/cont; nazair_forest_loc flat/grass/cont; nazair_plateau_loc_03 flat/grass/cont; rhys_rhun flat/grass/cont
- **tergano**: tergano_forest_loc flat/grass/cont; tergano flat/grass/cont; theodula_pass hills/sparse/cont
- **north metinna**: north_metinna_mountains_loc_01 flat/grass/cold-semi-arid; north_metinna_hills_loc_01 flat/grass/ocean; north_metinna_hills_loc_02 flat/grass/cold-semi-arid; north_metinna_mountains_loc_02 flat/grass/ocean; north_metinna_hills_loc_03 flat/grass/cold-semi-arid; metinna flat/grass/cold-semi-arid; metinna_north_hills hills/grass/cold-semi-arid

### cintra area

- **attre**: attre flat/grass/ocean; attre_steppe_loc flat/grass/ocean; attre_hills_loc flat/grass/ocean
- **cintra**: cintra_islands_loc flat/grass/ocean; cintra_loc flat/grass/ocean; coldwater flat/grass/ocean; hochebuz flat/grass/ocean; cintra_steppe_loc flat/grass/ocean; cintra_plateau_loc_01 flat/grass/ocean; cintra_plateau_loc_02 flat/grass/ocean
- **riverdell**: dankwood_wild flat/forest/ocean; kagen flat/grass/ocean; kagen_east_forest flat/forest/ocean; kiedbrune flat/grass/ocean; riverdell_hills_loc_01 flat/grass/ocean; riverdell_steppe_loc flat/grass/ocean; riverdell_hills_loc_02 flat/grass/ocean
- **sodden**: sodden_steppe_loc flat/grass/ocean; sodden_mountains_loc flat/grass/ocean; sodden_steppe flat/grass/ocean
- **armush**: armush_steppe_loc_01 flat/grass/ocean; armush_steppe_loc_02 flat/grass/ocean; armush_steppe_loc_03 flat/grass/ocean; armush_steppe_loc_04 flat/grass/ocean; armush_plateau_loc flat/grass/ocean; smallton_loc flat/grass/ocean
- **strept**: strept_steppe_loc flat/grass/ocean; ortagor flat/grass/ocean; strept_valley flat/grass/ocean; tigg flat/grass/ocean

### etolian plain area

- **baccala**: baccala_loc flat/farm/medit; eiddon flat/farm/medit; karkhiv flat/farm/medit; baccala_fields_loc flat/farm/medit
- **etolia**: daerlan flat/farm/medit; etolia_east_steppe flat/farm/medit; etolia_west_steppe flat/farm/medit; etolia_fields_loc flat/farm/medit; tower_of_the_winds flat/farm/medit
- **vicovaro**: darn_dyffra flat/farm/medit; vicovaro_fields_loc flat/farm/medit; vicovaro_mountains_loc flat/farm/medit; vicovaro_hills_loc flat/farm/medit; vicovaro flat/farm/medit; vicovaro_east_loc flat/farm/medit
- **gemmera**: eiddon_steppe flat/farm/medit; gemmera flat/farm/medit; gemmera_fields_loc_01 flat/farm/medit; gemmera_hills_loc flat/farm/medit; gemmera_fields_loc_02 flat/farm/medit; gemmera_fields_loc flat/farm/medit

### redania area

- **knotgrass**: baldhorn flat/farm/ocean; coppertown flat/farm/cont; knotgrass_meadow_loc flat/farm/cont; knotgrass_mountains_loc flat/farm/ocean; knotgrass_plateau_loc flat/farm/ocean; pindal flat/farm/cont
- **gelibol**: buina_valley flat/farm/cont; esteken_manor flat/farm/cont; gelibol flat/farm/cont; mirt flat/farm/cont; montecalvo flat/farm/cont
- **tretogor**: denesle flat/farm/ocean; guamez_loc flat/farm/cont; roggeven flat/farm/ocean; tretogor flat/farm/cont
- **oxenfurt**: devils_ford flat/farm/cont; foam flat/farm/cont; oxenfurt_steppe_loc flat/farm/cont; oxenfurt_loc flat/farm/ocean; zgraggen flat/farm/cont
- **drakenborg**: drakenborg flat/farm/cont; drakenborg_steppe_loc flat/farm/cont; drakenborg_hills_loc flat/farm/cont
- **murivel**: egremont flat/farm/cont; murivel_hills_loc flat/farm/cont; murivel flat/farm/cont; rinde flat/farm/cont
- **novigrad**: novigrad_steppe_loc flat/farm/ocean; novigrad_island_loc flat/farm/ocean; novigrad_loc flat/farm/ocean

### gorgon area

- **beauclair**: beauclair flat/farm/medit; corvo flat/farm/medit; pomerol flat/farm/medit; toussaint_vineyards flat/farm/medit
- **mount gorgon**: belhaven flat/woods/cont; caed_myrkvid_loc flat/woods/cont; dun_tynne flat/woods/cont; gervanted_pass hills/sparse/cont; mount_gorgon_hills_loc flat/woods/cont; vedette flat/woods/cont
- **ravello**: castel_ravello flat/farm/medit; fox_hollow_loc flat/farm/medit; malheur_pass hills/sparse/medit
- **elskerderg**: elskerderg_loc_01 flat/woods/cont; elskerderg_steppe_loc flat/woods/cont; elskerderg_forest_loc flat/woods/cont; elskerderg_plateau_loc_01 flat/woods/cont; elskerderg_plateau_loc_02 flat/woods/cont; zerrikania_desert_pass_loc flat/sparse/arid*
- **fiery mountains foothills**: fiery_mountains_foothills_loc_01 flat/grass/cont*; fiery_mountains_foothills_loc_02 flat/grass/cont*; fiery_mountains_foothills_hills_loc flat/woods/cont; fiery_mountains_foothills_steppe_loc_01 flat/woods/cont; fiery_mountains_foothills_plateau_loc flat/woods/cont; fiery_mountains_foothills_steppe_loc_02 flat/woods/cont; fiery_mountains_foothills_mountains_loc flat/woods/cont; solveriga_gate_south_loc flat/woods/cont
- **glevitzingen**: glevitzingen flat/woods/cont; glevitzingen_steppe_loc_01 flat/woods/cont; glevitzingen_steppe_loc_02 flat/woods/cont; glevitzingen_hills_loc_01 flat/woods/cont; glevitzingen_steppe_loc_03 flat/woods/cont; glevitzingen_hills_loc_02 flat/woods/cont; glevitzingen_steppe_loc_04 flat/woods/cont
- **solveiga gate**: solveiga_gate_steppe_loc_01 flat/woods/cont; solveiga_gate_steppe_loc_02 flat/woods/cont; solveiga_gate_plateau_loc flat/woods/cont; solveiga_gate_hills_loc flat/woods/cont; solveiga_gate_steppe_loc_03 flat/woods/cont; solveriga_gate_north_loc flat/woods/cont
- **tir tochair mountains**: tir_tochair_mountains_forest_loc_01 flat/woods/cont; tir_tochair_mountains_forest_loc_02 flat/woods/cont; tir_tochair_mountains_hills_loc_01 flat/woods/cont; tir_tochair_mountains_forest_loc_03 flat/woods/cont; tir_tochair_mountains_hills_loc_02 flat/woods/cont

### nilfgaard area

- **nilfgaard**: castel_graupain flat/farm/medit; nilfgaard_mountains_loc flat/farm/medit; nilfgaard flat/farm/medit; tarnhann flat/farm/medit
- **rowan**: darn_rowan_loc flat/farm/medit; rowan_hills_loc flat/farm/medit; rowan_fields_loc flat/farm/medit
- **ymlac**: darn_ruach flat/farm/medit; darn_ymlac flat/farm/medit; liddertal flat/farm/medit; ymlac_fields_loc flat/farm/medit; loc_grim flat/farm/medit; ymlac_steppe flat/farm/medit
- **lower alba**: lower_alba_mountains_loc flat/farm/subtrop; lower_alba_fields_loc_01 flat/farm/subtrop; lower_alba_fields_loc_02 flat/farm/subtrop; viroleda flat/farm/subtrop
- **winneburg**: winneburg_mountains_loc_02 flat/farm/medit; winneburg_hills_loc flat/farm/medit; winneburg_fields_loc flat/farm/medit; winnerburg flat/farm/medit

### velda valley area

- **claremont**: claremont flat/grass/cont; claremont_highlands_loc hills/grass/cont; fano flat/grass/cont; claremont_hills_loc_01 flat/grass/cont; claremont_mountains_loc flat/grass/cont; claremont_hills_loc_02 flat/grass/cont; unicorn flat/grass/cont
- **lete**: dun_dare flat/grass/cont; late_highlands_loc hills/grass/cont; lete_forest_loc_01 flat/grass/ocean; lete_hills_loc flat/grass/cont; lete_mountains_loc flat/grass/ocean; lete_forest_loc_02 flat/grass/cont; lete_fields_loc flat/grass/ocean; lete_plateau_loc flat/grass/ocean
- **ebbing**: ebbing_valley_east flat/grass/cont; ebbing_valley_west flat/grass/cont; ebbing_hills_loc flat/grass/cont; malhoun flat/grass/cont
- **salm**: salm_fields_loc_01 flat/grass/cont; salm_fields_loc_02 flat/grass/cont; pereplut flat/grass/ocean; salm flat/grass/ocean; stygga_castle flat/grass/cont; tonnerre flat/grass/ocean

### maecht area

- **maecht**: dudno flat/grass/cont; maecht_hills_loc flat/grass/cont; maecht flat/grass/cont
- **south metinna**: forgeham flat/grass/cold-semi-arid; south_metinna_plateau_loc flat/grass/cold-semi-arid; south_metinna_forest_loc_01 flat/grass/cold-semi-arid; south_metinna_forest_loc_02 flat/grass/cold-semi-arid; south_metinna_forest_loc_03 flat/grass/cold-semi-arid; south_metinna_forest_loc_04 flat/grass/cold-semi-arid; loredo flat/grass/cold-semi-arid; tegamo flat/grass/cold-semi-arid
- **jealousy**: jealousy flat/grass/cont; jealousy_hills_loc flat/grass/cont
- **thurn**: thurn_fields_loc flat/grass/cont; thurn_hills_loc_01 flat/grass/cont; thurn_hills_loc_02 flat/grass/cont; rocayne flat/grass/cont; thurn flat/grass/cont


---

## Update 2026-12-27: harbours (owner research)

`natural_harbor_suitability` (vanilla default 0.5; Stockholm 0.75) is meant to follow lore. Planned values in `dev/data/harbor_rules.csv`, **not applied**:
Novigrad 1.0 (best harbour in the game), Baccala 0.9 (largest port of the Nilfgaard region), Pont Vanis 0.9 (ice-free, breakwaters), Lan Exeter 0.85, Cintra 0.85 (river-mouth port), Kaer Trolde 0.9 (good harbour of Skellige), Nilfgaard city 0.25 (poor harbour).

Update 2026-12-27: `bremervood_loc` harbour 0.5 (fair harbour); `karkhiv` vegetation is `woods` (owner override, `terrain_overrides.csv`); four Kovir locations were split (doc 14, section 7), the new halves copy their parent's terrain.
