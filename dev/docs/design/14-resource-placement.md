# 14. Resource placement

Status: applied to `location_templates.txt` on 2026-12-27 (445 locations) with `apply_resources.py`. Lore sites come first; the terrain plan (doc 15) is mostly flat, so mountain provinces use the `ore` rule (every Nth location of a mountain province is a mine, see `resource_profiles.json`).
Tags: `[books]`, `[games]`, `[fan]`, `[map]`, `[mod]`. Confidence: High / Medium / Low.

Related: [13-resources-goods.md](13-resources-goods.md) (which goods exist and why),
[11-geography-hierarchy.md](11-geography-hierarchy.md) (areas and provinces), [08-map-provinces.md](08-map-provinces.md).

---

## 1. How this plan was made

Each of the 445 passable land locations gets one `raw_material`. A script proposes it from three inputs:

1. **Lore sites placed by hand** (section 3): Kovir silver, Poviss amber and salt, Mahakam iron, Toussaint wine, Dimeritium and so on.
2. **Area and province profiles** (`dev/data/resource_profiles.json`): for each area (and some provinces) a list of goods per
   terrain class: mountain, hill, flat, forest and coast. The script cycles through the list in alphabetical order of the
   location names inside a province, so a province gets a mix and not one good.
3. **Terrain** from `location_templates.txt` (topography and vegetation) and **coast** (the location touches a sea location on
   `locations.png`).

Files:

| File | Role |
|---|---|
| `dev/data/resource_profiles.json` | Goods per area, province and terrain. Edit this to change the pattern. |
| `dev/data/resource_overrides.csv` | Hand-placed locations (section 3). Edit this to move a lore site. |
| `dev/data/resource_plan.csv` | Output: one row per location with `current` and `proposed` goods and the reason. |
| `dev/tools/plan_resources.py` | Regenerates the plan. Run after editing the two inputs. |
| `dev/tools/apply_resources.py` | Writes `proposed` into `location_templates.txt`. Not run yet. |

---

## 2. Known weak spots

- **The terrain data is unreliable.** Templates come from the old generator: Kovir and Poviss are `flatland` everywhere, and
  193 locations have `climate = tropical`. A rule such as "mountains give metals" therefore finds almost no mountains
  in Kovir. Dimeritium and silver sit on named flatland locations until the owner repaints mountains or fixes topography.
  Re-run `plan_resources.py` after the topography pass.
- **Mount Carbon and most of Skellige are impassable wasteland**, which cannot hold a raw material. Mahakam's mines are
  the passable mountain locations (`mahakam_mountains_01`, `mahakam_mountains_loc_02`) and the south-west Carbon location.
- **Wine is spread widely** (17 locations) because the template data has no wine climate; trim it when climates are fixed.
- **Gold:** the lore gives no gold mine. Two locations keep gold so that coinage works `[mod]` Low.
- All regional profiles are `[mod]` Low to Medium: lore names few goods per region (see doc 13, section 2).

---

## 3. Hand-placed sites

Marked with `*` in section 5. Confidence: Dimeritium, silver, amber, salt, iron: Medium (doc 13). The rest: Low.

| Location | Good | Reason |
|---|---|---|
| `toina_source` | dimeritium | Kovir mountain foothills; placeholder until Kovir mountains are repainted passable |
| `tridam` | dimeritium | Poviss |
| `aedd_neck` | dimeritium | Poviss |
| `velhad_source` | dimeritium | Kovir mountain foothills; Lan Exeter province |
| `Rakverelin` | silver | Kovir silver (Tir Tochair valley story) |
| `inis_porhoet` | silver | Kovir silver |
| `Velhad_north` | silver | Kovir silver |
| `narok_flat` | tin | northern dwarven tin and iron before the silver find |
| `aedd_gynvael` | amber | Poviss amber |
| `proviss_flat` | salt | Poviss brine |
| `Pont_Vanis` | salt | Port Vanis salt market |
| `mahakam_mountains_01` | iron | Mahakam iron and steel |
| `mahakam_mountains_loc_02` | goods_gold | Mahakam gold (the game needs some gold for coinage) |
| `carbon_south_west_loc` | coal | Mount Carbon coal |
| `carreras_eysenlaan_pass_loc` | stone | Mahakam pass |
| `toussaint_vineyards` | wine | Toussaint wine |
| `beauclair` | wine | Toussaint capital |
| `corvo` | wine | Toussaint |
| `pomerol` | wine | Toussaint (real Pomerol is a wine region) |
| `castel_ravello` | wine | Toussaint |
| `oxenfurt_loc` | medicaments | Oxenfurt Academy: Medicine and Herbology |
| `novigrad_loc` | fish | Novigrad: grain port and harbour |
| `kaer_morhen` | silver | Kaer Morhen: witcher stronghold |
| `thanedd_island` | stone | Thanedd Island |
| `sodden_steppe_loc` | wine | Sodden vineyards |
| `sodden_steppe` | livestock | Sodden steppe is grassland |
| `lete_mountains_loc` | goods_gold | Velda Valley mountain; keeps the gold the generator placed (coinage) |

---

## 4. Totals

| Good | Locations |
|---|---|
| wheat | 85 |
| lumber | 55 |
| livestock | 39 |
| fish | 35 |
| iron | 29 |
| wild_game | 26 |
| legumes | 20 |
| fur | 18 |
| millet | 18 |
| fruit | 17 |
| wine | 17 |
| salt | 15 |
| horses | 12 |
| olives | 10 |
| wool | 9 |
| stone | 7 |
| fiber_crops | 6 |
| beeswax | 4 |
| silver | 4 |
| dimeritium | 4 |
| marble | 4 |
| lead | 2 |
| medicaments | 2 |
| goods_gold | 2 |
| tin | 1 |
| amber | 1 |
| clay | 1 |
| coal | 1 |
| copper | 1 |

Compare with the 40 locations that currently carry maize, rice or camels: after the plan none does.

---

## 5. Placement by location

Format: `location good`. A trailing `*` marks a hand-placed site. The same data, with terrain and reasons, is in
`dev/data/resource_plan.csv`.

### aedirn area

- **asheberg**: asheberg lumber, asheberg_gulet_fields iron, gulet wheat, asheberg_mountains_loc lead, asheberg_plateau_loc_02 fur
- **dol blathanna**: dan_blathanna lumber, dol_blathanna_mountains_loc stone, lower_posada fruit, upper_posada iron
- **hushberg**: gwendeith wheat, hoshberg iron, hushberg_steppe_loc millet
- **lyria**: lyria_steppe_loc wheat, lyria iron, scala millet, spalla lead
- **rivia**: dillmoor wheat, rivia_steppe_loc millet, otok_loc lumber, ratsburg livestock, rivia legumes
- **upper aedirn**: berg_aen_dal lumber, hagge wheat, kaikar millet, upper_aedirn_steppe_loc livestock, tiel legumes, vergen fur, vergen_tiel_fields wild_game
- **vengerberg**: aldersberg lumber, eysenlaan fur, eysenlaan_vengerberg_fields wheat, vengerberg_hills_loc wild_game, vengerberg_loc millet

### cintra area

- **armush**: armush_steppe_loc_01 wheat, armush_steppe_loc_02 livestock, armush_steppe_loc_03 fruit, armush_steppe_loc_04 wine, armush_plateau_loc lumber, smallton_loc wheat
- **attre**: attre fish, attre_steppe_loc wheat, attre_hills_loc wheat
- **cintra**: cintra_islands_loc fish, cintra_loc wheat, coldwater lumber, hochebuz wild_game, cintra_steppe_loc salt, cintra_plateau_loc_01 fur, cintra_plateau_loc_02 fish
- **riverdell**: dankwood_wild wheat, kagen livestock, kagen_east_forest fruit, kiedbrune wine, riverdell_hills_loc_01 lumber, riverdell_steppe_loc wheat, riverdell_hills_loc_02 wild_game
- **sodden**: sodden_steppe_loc wine*, sodden_mountains_loc iron, sodden_steppe livestock*
- **strept**: strept_steppe_loc wheat, ortagor lumber, strept_valley wild_game, tigg fur

### coast kingdoms area

- **bremervoord**: bremervood_loc fish, ravelin salt, roggeveen wheat, vole fish
- **brokilon**: brokilon_mid_forest_loc lumber, brokilon_west_forest_corridor_loc lumber, col_serrai wild_game, craag_an beeswax, duen_canell medicaments
- **cidaris**: caelf fish, cidaris salt, kerack wheat, little_marsh fish, cidaris_plateau_loc lumber, vartburg wheat
- **east skellige**: an_skellig fish, blandate_loc wool, faroe salt, gedyneith_loc fish, hindersfiall wool, kaer_trolde iron
- **kerack**: ansegis wheat, cizmar livestock, kerack_steppe_loc fish, kerack_mountains_loc iron, tiberghien salt
- **verden**: bodrog fish, hamm iron, verden_steppe_loc_01 wheat, verden_steppe_loc_02 salt, verden_steppe_loc_03 livestock, nastrog wheat, rozrog fish
- **west skellige**: aringbjorn fish, fayrlund_loc wool, fyresdal_loc salt, holmsteins_loc fish, isle_of_mists_loc wool, spikeroog salt, undvik fish

### etolian plain area

- **baccala**: baccala_loc fish, eiddon salt, karkhiv wheat, baccala_fields_loc horses
- **etolia**: daerlan wheat, etolia_east_steppe lumber, etolia_west_steppe horses, etolia_fields_loc fish, tower_of_the_winds iron
- **gemmera**: eiddon_steppe olives, gemmera wine, gemmera_fields_loc_01 wheat, gemmera_hills_loc wool, gemmera_fields_loc_02 horses, gemmera_fields_loc iron
- **vicovaro**: darn_dyffra wheat, vicovaro_fields_loc horses, vicovaro_mountains_loc iron, vicovaro_hills_loc olives, vicovaro olives, vicovaro_east_loc livestock

### geso area

- **amarillo**: amarillo lumber, amarillo_north_hills wild_game, druigh olives, amarillo_forest_loc fruit, tyffi lumber
- **glyswen**: fen_aspra olives, glyswen wheat, glyswen_plateau_loc lumber, glyswen_forest_loc wild_game
- **magne pass**: magne_pass_mountains_loc iron, magne_pass_fields_loc wheat, magne olives
- **sarda**: sarda_hills_loc lumber, sarda_forest_loc wild_game, sarda_plateau_loc fruit, new_forge iron, sarda lumber

### gorgon area

- **beauclair**: beauclair wine*, corvo wine*, pomerol wine*, toussaint_vineyards wine*
- **elskerderg**: elskerderg_loc_01 wheat, elskerderg_steppe_loc livestock, elskerderg_forest_loc lumber, elskerderg_plateau_loc_01 wild_game, elskerderg_plateau_loc_02 fur, zerrikania_desert_pass_loc fruit
- **fiery mountains foothills**: fiery_mountains_foothills_loc_01 wheat, fiery_mountains_foothills_loc_02 livestock, fiery_mountains_foothills_hills_loc lumber, fiery_mountains_foothills_steppe_loc_01 fruit, fiery_mountains_foothills_plateau_loc wild_game, fiery_mountains_foothills_steppe_loc_02 legumes, fiery_mountains_foothills_mountains_loc iron, solveriga_gate_south_loc wheat
- **glevitzingen**: glevitzingen wheat, glevitzingen_steppe_loc_01 livestock, glevitzingen_steppe_loc_02 fruit, glevitzingen_hills_loc_01 lumber, glevitzingen_steppe_loc_03 legumes, glevitzingen_hills_loc_02 wild_game, glevitzingen_steppe_loc_04 wheat
- **mount gorgon**: belhaven wheat, caed_myrkvid_loc livestock, dun_tynne fruit, gervanted_pass legumes, mount_gorgon_hills_loc lumber, vedette wheat
- **ravello**: castel_ravello wine*, fox_hollow_loc wine, malheur_pass olives
- **solveiga gate**: solveiga_gate_steppe_loc_01 wheat, solveiga_gate_steppe_loc_02 livestock, solveiga_gate_plateau_loc lumber, solveiga_gate_hills_loc wild_game, solveiga_gate_steppe_loc_03 fruit, solveriga_gate_north_loc fur
- **tir tochair mountains**: tir_tochair_mountains_forest_loc_01 lumber, tir_tochair_mountains_forest_loc_02 fur, tir_tochair_mountains_hills_loc_01 lumber, tir_tochair_mountains_forest_loc_03 fur, tir_tochair_mountains_hills_loc_02 lumber

### hengfors league area

- **barefield**: Barefield_Town millet, Barefield_corridor legumes, Braa_flat livestock, Chiava_flat wheat
- **caingorn**: crinfrid millet, hengfors iron, caingorn_plateau_loc livestock
- **creyden**: Creyden_Brea_Bank millet, Creyden_forest legumes, Creyden_town livestock, Tancarville wheat, creyden_flat millet
- **malleore**: Creigiau millet, Malleore_Corridor legumes, Malleore_forest livestock, Malleore_town wheat
- **yamurlak**: blaviken fish, jamurlak livestock, yamurlak_barrens_loc millet, luton salt, yspaden fish

### kaedwen area

- **ard carraigh**: ard_carraigh wool, daevon livestock, kaer_morhen silver*, ard_carraigh_barrens_loc millet
- **ban glean**: ban_ard millet, ban_glean lumber, est_haemlet fur, ban_glean_steppe_loc livestock, loc_muinne legumes
- **beaches fields**: beeches millet, beaches_fields_hills_loc wool, beaches_fields_steppe_loc_01 livestock, beaches_fields_steppe_loc_02 legumes, beaches_fields_steppe_loc_03 wheat, ravine_of_the_hydra fur
- **gwenllech lixela**: gwenllech_lixela_barrens_loc_01 millet, gwenllech_lixela_barrens_loc_02 livestock, gwenllech_lixela_steppe_loc_01 legumes, gwenllech_lixela_steppe_loc_02 wheat
- **kaedwen dragon foothills**: kaedwen_dragon_foothills_mountains_loc_01 iron, kaedwen_dragon_foothills_mountains_loc_02 stone, kaedwen_dragon_foothills_plateau_loc wool, kaedwen_dragon_foothills_barrens_loc_01 millet, kaedwen_dragon_foothills_barrens_loc_02 livestock, kaedwen_dragon_foothills_barrens_loc_03 legumes, kaedwen_dragon_foothills_barrens_loc_04 wheat, kaedwen_dragon_foothills_barrens_loc_05 fur, wattweir millet
- **shaerrawedd**: leyda millet, shaerrawedd_mountains_loc iron, shaerrawedd_steppe_loc_01 livestock, shaerrawedd_steppe_loc_02 legumes, shaerrawedd wheat

### kovir area

- **lan exeter**: Exeter_field legumes, Velhad_north silver*, lan_exeter fish, targo_cost fiber_crops, velhad_source dimeritium*, velhad_valley legumes
- **narok**: Rakverelin silver*, inis_porhoet silver*, narok_flat tin*, narok_west_coast fish, toina_source dimeritium*
- **pont vanis**: Pont_Vanis salt*, Talgar_flat salt, talgar fish
- **poviss**: aedd_gynvael amber*, aedd_neck dimeritium*, proviss_flat salt*, tridam dimeritium*

### maecht area

- **jealousy**: jealousy wine, jealousy_hills_loc livestock
- **maecht**: dudno wheat, maecht_hills_loc wine, maecht horses
- **south metinna**: forgeham lumber, south_metinna_plateau_loc wild_game, south_metinna_forest_loc_01 lumber, south_metinna_forest_loc_02 wild_game, south_metinna_forest_loc_03 lumber, south_metinna_forest_loc_04 wild_game, loredo lumber, tegamo iron
- **thurn**: thurn_fields_loc wheat, thurn_hills_loc_01 wine, thurn_hills_loc_02 livestock, rocayne horses, thurn lumber

### nilfgaard area

- **lower alba**: lower_alba_mountains_loc marble, lower_alba_fields_loc_01 wheat, lower_alba_fields_loc_02 clay, viroleda fiber_crops
- **nilfgaard**: castel_graupain fish, nilfgaard_mountains_loc marble, nilfgaard iron, tarnhann lumber
- **rowan**: darn_rowan_loc wheat, rowan_hills_loc olives, rowan_fields_loc horses
- **winneburg**: winneburg_mountains_loc_02 marble, winneburg_hills_loc olives, winneburg_fields_loc wheat, winnerburg fish
- **ymlac**: darn_ruach wheat, darn_ymlac horses, liddertal marble, ymlac_fields_loc olives, loc_grim fruit, ymlac_steppe fiber_crops

### redania area

- **drakenborg**: drakenborg wheat, drakenborg_steppe_loc wheat, drakenborg_hills_loc lumber
- **gelibol**: buina_valley wheat, esteken_manor wheat, gelibol livestock, mirt lumber, montecalvo fiber_crops
- **knotgrass**: baldhorn fish, coppertown lumber, knotgrass_meadow_loc wheat, knotgrass_mountains_loc iron, knotgrass_plateau_loc wheat, pindal beeswax
- **murivel**: egremont wheat, murivel_hills_loc lumber, murivel wheat, rinde beeswax
- **novigrad**: novigrad_steppe_loc fish, novigrad_island_loc wheat, novigrad_loc fish*
- **oxenfurt**: devils_ford lumber, foam beeswax, oxenfurt_steppe_loc wheat, oxenfurt_loc medicaments*, zgraggen wild_game
- **tretogor**: denesle fish, guamez_loc wheat, roggeven wheat, tretogor wheat

### temeria area

- **angren**: caed_dhu iron, dregsdon lumber, dregsdon_east_fields wild_game, groundcherry_forest fur, angren_plateau_loc lumber, angren_steppe_loc wheat
- **armeria**: armeria wheat, brenna livestock, armeria_steppe_loc legumes, mayena fruit, old_bottoms_loc wheat
- **brugge**: brugge wheat, burnt_stump livestock, dillinger iron, kernow fish, brugge_steppe_loc_01 legumes, brugge_steppe_loc_02 fruit, vidort wheat
- **carcano**: carcano iron, pass_of_klamat lumber, razwan wild_game, red_port stone, sodden_hill wheat
- **ellander**: bondar wheat, ellander livestock, flotsam legumes, houtborg fruit, moen lumber, temple_of_melitele wheat, white_bridge wild_game
- **mahakam**: carbon_south_west_loc coal*, carreras_eysenlaan_pass_loc stone*, mahakam_mountains_01 iron*, mahakam_mountains_loc_02 goods_gold*
- **maribor**: burdorff wheat, carreras livestock, cleves legumes, dorndal fruit, maribor_hills_loc lumber, maribor_steppe_loc wheat, maribor wild_game, mortara_loc fiber_crops, zavada fur
- **napeys**: napeys_steppe_loc wheat, napeys livestock, petrelsteyn legumes, rissberg fruit, vorune wheat
- **pontaria**: acorn_bay iron, chippira lumber, crows_perch fish, findetann wheat, tegmond stone, windley livestock
- **velen**: anchor fish, dorian lumber, gors_velen wheat, thanedd_island stone*
- **vizima**: la_valette iron, vizima_hills_loc lumber, morky_waters stone, vizima_loc wheat, white_orchard livestock

### velda valley area

- **claremont**: claremont wine, claremont_highlands_loc wheat, fano wool, claremont_hills_loc_01 lumber, claremont_mountains_loc iron, claremont_hills_loc_02 livestock, unicorn horses
- **ebbing**: ebbing_valley_east wheat, ebbing_valley_west horses, ebbing_hills_loc wine, malhoun livestock
- **lete**: dun_dare wine, late_highlands_loc wheat, lete_forest_loc_01 fish, lete_hills_loc lumber, lete_mountains_loc goods_gold*, lete_forest_loc_02 wild_game, lete_fields_loc wheat, lete_plateau_loc salt
- **salm**: salm_fields_loc_01 wheat, salm_fields_loc_02 horses, pereplut fish, salm wheat, stygga_castle wine, tonnerre salt

### yelena area

- **mag turga**: assengard wheat, yelena_source_loc livestock, mag_turga_steppe_loc_02 horses, mag_deira lumber, neunreuth fiber_crops, tor_zirael_loc fruit
- **nazair**: nazair_plateau_loc_01 lumber, nazair_hills_loc_01 fish, nazair_hills_loc_02 wild_game, nazair_steppe_loc wheat, nazair_plateau_loc_02 fur, nazair_forest_loc lumber, nazair_plateau_loc_03 wild_game, rhys_rhun fur
- **north metinna**: north_metinna_mountains_loc_01 iron, north_metinna_hills_loc_01 fish, north_metinna_hills_loc_02 lumber, north_metinna_mountains_loc_02 copper, north_metinna_hills_loc_03 wild_game, metinna fur, metinna_north_hills lumber
- **sudduth**: curavista_loc wheat, sudduth_steppe_loc livestock, sudduth_hills_loc lumber, martblanc_and_sansmerci_pass wild_game, sudduth_fields iron, sudduth_fields_east fur
- **tergano**: tergano_forest_loc lumber, tergano wheat, theodula_pass livestock

---

## 6. Next steps

1. The owner reads sections 3 and 5 and edits `resource_overrides.csv` and `resource_profiles.json`.
2. Fix topography and climate in the templates, then re-run `plan_resources.py`.
3. Run `apply_resources.py`, check the game log for `raw_material` errors, and test the map mode that shows goods.
4. Add the `dimeritium` good (doc 13, section 3.2) **before** applying, because templates that name an unknown good are an error.


---

## 6. Permanent lore rules (owner research, 2026-12-27)

These rules outrank the terrain rules and the profile pools. They are written into `resource_overrides.csv` and
`resource_profiles.json`; `resource_plan.csv` is regenerated from them. **The mod files are not changed yet**; the plan is
applied later from verified documents. Rule: *lore accuracy has priority over everything else.* Source of every line below: the
owner's research (Witcher wiki and game material), confidence Medium unless noted.

| Region | Rule | Placement in the plan |
|---|---|---|
| Kovir (all) | More than 80% of the Continent's gold, plus silver, iron, dimeritium; glass and salt are traditional export monopolies; **no timber** (Pont Vanis imports it from Malleore) | gold: `Rakverelin`, `velhad_source`, `Velhad_north`; silver: `inis_porhoet`, `Exeter_field`; iron: `narok_flat`, `velhad_valley`; dimeritium: `toina_source`; salt: `lan_exeter`, `Pont_Vanis`; sand (glass): `Talgar_flat`; no lumber anywhere |
| Poviss | amber, salt, dimeritium | `aedd_gynvael` amber, `proviss_flat` salt, `tridam`, `aedd_neck` dimeritium |
| Hengfors League | logging, mining of stone, furs, sheep, transit trade | Malleore province is the timber source (`Creigiau` is the main exporter to Kovir); `hengfors` furs (trade hub of trappers); Barefield sheep (wool); stone in Caingorn and Creyden |
| Kaedwen | wood is the main resource; hunting, tanning and fur are main exports; Ard Carraigh is a military-administrative capital, not an industrial one | lumber, fur and wild game dominate the flat and forest pools |
| Redania | Tretogor is an administrative capital; industry is copper only; Coppertown has a large dwarf mining community; copper is the main raw export | `coppertown` copper; `tretogor` fibre crops (owner decision 2026-12-27) |
| Novigrad | largest city of the Continent, best harbour; hinterland grain for Nilfgaard-style bakeries and breweries | `novigrad_loc` fish, `novigrad_steppe_loc` wheat, `novigrad_island_loc` fish (small pop); harbour 1.0 |
| Oxenfurt | university town, weak industry | `oxenfurt_loc` medicaments |
| Thanedd Island | fruit; population tiny so output stays small; political weight later through buildings | `thanedd_island` fruit |
| Temeria, Vizima | the Vizima Manufactory (merchant quarter) makes plate armour and weapons for the Order of the Flaming Rose and the court; kmets and mills feed the capital | raw: wheat, livestock; **manufactory is a building to add later** (weaponry, armour production method) |
| Aedirn, Rivia | smithing, arms, crossbows, brewing. **Otok** (the province's industrial centre, west of the capital near the mountains) has foundries | `otok_loc` iron (renamed from `rivia_plateau_loc` on 2026-12-27), `rivia` lumber, brewing grain nearby |
| Aedirn, Lyria | warm mild valleys: fruit, vegetables, meat, wine, horse breeding | `lyria` wine, `scala` fruit, `spalla` horses, `lyria_steppe_loc` livestock |
| Aedirn, Vengerberg | rich crafts city: weaving, wool processing, dye works, malt houses and distilleries | `vengerberg_loc` dyes, wool nearby, malt grain at `eysenlaan_vengerberg_fields` |
| Skellige | silver on Ard Skellige, hard to mine; fishing and pearl diving highly developed; cattle and sheep; almost no farming | `blandate_loc` silver, `faroe`, `fayrlund_loc`, `undvik` pearls, `fyresdal_loc` wool (sheep), the rest fish; **no grain, legumes or fruit on the islands** |
| Cintra | capital at the mouth of the Yaruga, one of the main ports, main market of the neighbouring kingdoms; leading fishing and fish export; fertile Yaruga valley | `cintra_loc`, `cintra_islands_loc` fish, valley locations wheat; harbour 0.85 |
| Toussaint (`mount_gorgon`, `beauclair`, `ravello`) | volcanic soils: wine; old mines in the Amell mountains turned into wine cellars in the mid 12th century; slate quarry at Ardaizo still works; olives and sheep | wine, olives, wool, stone (`malheur_pass`, `gervanted_pass`); iron is not placed |
| North Metinna | wine, horse and cattle breeding, trade | wine, horses, livestock |
| Maecht, Magne Pass | dwarf-influenced smithing (the dwarves retreated deeper into Tir Tochair after the Nilfgaardian conquest); eastern Maecht lives from forestry, river fishing (silver fish on the arms) and farming | iron: `maecht_hills_loc`, `magne_pass_mountains_loc`, `magne`; lumber and fish pools |
| Vicovaro | mandrake grown on warm hills near the source of the Alba (written as `medicaments` for now); medical academy (founded by Emperor Jan Calveit) and a magic academy | `vicovaro`, `vicovaro_hills_loc`, `vicovaro_east_loc` medicaments |
| Ymlac | duchy is a leading mandrake producer; economy rests on this specialised farming | 4 of 6 locations medicaments |
| Nilfgaard province | large manufactories (cheaper and better than the northern guilds), slave labour; **the city has a poor harbour**; Baccala is the largest port of the region (great harbour) | `nilfgaard` fiber_crops, `baccala_loc` fish; harbour: nilfgaard 0.25, baccala 0.9 |
| Gemmera | **the only southern source of dimeritium**, in the Tir Tochair foothills (Emperor Fergus var Emreis conquered it in 1226 for this); dwarven forges; potatoes and hard cheeses; pearl fishing on the coast (uncertain, `etolia_fields_loc` or Salm) | `gemmera_fields_loc` dimeritium, `gemmera_hills_loc` iron, cheese (livestock), `gemmera_fields_loc_01` **potato**; pearls at `etolia_fields_loc` `[mod]` Low. Potatoes: allowed from day one (decision 2026-12-27) |
| Lan Exeter | export port for Kovir goods (glass, salt, metals), elite jewellery houses | `lan_exeter` salt; jewellery is a produced good for later |
| Pont Vanis | strong port with breakwaters, ice-free, neutral; trades freely; glass and salt; imports timber from Malleore | `Pont_Vanis` salt, `Talgar_flat` sand; harbour 0.9 |

Notes:
- Gold moved: Kovir has 3 gold locations; Mahakam and Lete no longer hold gold. `mahakam_mountains_loc_02` is iron.
- Dimeritium is now in four places: Kovir (`toina_source`), Poviss (`tridam`, `aedd_neck`) and Gemmera (`gemmera_fields_loc`). See doc 13.
- Harbour values (incl. Kaer Trolde 0.9) are in `dev/data/harbor_rules.csv` (`natural_harbor_suitability`, vanilla default 0.5, Stockholm 0.75); not applied.
- Locations that need renames are in `dev/data/pending_renames.csv`.
- Result of the regenerated plan: wheat 91, livestock 46, fish 43, lumber 35, iron 25, fruit 23, wine 19, medicaments 11, gold 3, dimeritium 4.

---

## 7. Rare goods quotas and Kovir split (owner decision, 2026-12-27)

Permanent rules (pools in `resource_profiles.json` no longer contain gold, lead or dimeritium; only `resource_overrides.csv` places them):

| Good | Count | Where |
|---|---|---|
| Gold | exactly **5** | Kovir: `Rakverelin`, `Velhad_north`, `velhad_source`, `lan_exeter_mines_loc_02`. Fifth: `golden_flow` (Mahakam, decided 2026-12-27) |
| Dimeritium | exactly **4** | Kovir and Poviss: `toina_source`, `tridam`, `aedd_neck`; south: `daerlan` (Etolia, permanent) |
| Lead | exactly **2** | Kovir: `lan_exeter_mines_loc_03`; Mahakam foothills: `carreras_eysenlaan_pass_loc` (my reading of "2 on the whole map, one in the Mahakam foothills") |
| Iron, silver, copper, tin | at least one each in Kovir | iron `narok_flat`, `velhad_valley`; silver `inis_porhoet`, `Exeter_field`; copper `narok_mines_loc_01`; tin `lan_exeter_mines_loc_01` |

Kovir had 18 locations, too few for 4 gold, 3 dimeritium and five more metals together with amber, salt, glass sand and fish.
**Four large inland locations were split in two** (`dev/tools/split_locations.py`, median cut along the long axis):

| Parent | New half |
|---|---|
| `Rakverelin` | `narok_mines_loc_01` |
| `Velhad_north` | `lan_exeter_mines_loc_01` |
| `velhad_source` | `lan_exeter_mines_loc_02` |
| `velhad_valley` | `lan_exeter_mines_loc_03` |

Kovir now has 22 locations; the new halves copy the parent's terrain. The split changes `locations.png` (LFS: the owner commits it).

Other decisions of the same day: `daerlan` dimeritium; `gemmera_mountains_loc` renamed `gemmera_fields_loc` and holds the potatoes (`gemmera_fields_loc_01` is ordinary again); `karkhiv` lumber (its vegetation set to woods, since lumber needs woods or forest); `kaer_morhen` wild game; `bremervood_loc` fish with harbour 0.5; Vicovaro and Ymlac keep mandrake (`medicaments`) and gain wheat and spinning crops (`fiber_crops`).


### 7.1 Mahakam settlements, silver quota (owner decision, 2026-12-27)

Two settlements were added to `mahakam_province` by splitting its locations (`split_locations.py`):

| New location | Split from | Resource |
|---|---|---|
| `golden_flow` ("Golden Flow", Zolotyi Stik) | `mahakam_mountains_loc_02` | gold, the fifth gold location |
| `davors_depths` ("Davor's Depths") | `mahakam_mountains_01` | **gems**; after the 1267 flood: **fish** |

The parents are iron again. English names are my translation of the Ukrainian ones; rename if the wiki uses others.
The flood is the event `af_davor.1` (`in_game/events/af_davors_depths.txt`): it fires from the monthly country pulse for whoever owns the location from 1267 and runs `change_raw_material = goods:fish` (same effect as vanilla coal prospecting). **Unverified in game.** Limit: if nobody owns the location in 1267, the event waits until someone does.

Silver is exactly **6** locations, placed only by overrides (the Skellige silver at `blandate_loc` and the Tir Tochair silver were dropped):
Kovir `inis_porhoet`, `Exeter_field`, `targo_cost`; Kaedwen `est_haemlet`; Aedirn `gwendeith`; Yelena `yelena_source_loc` (renamed from `mag_turga_steppe_loc_01`).
Lore (owner research): Kovir and Poviss give most of the Continent's silver; Mahakam's deep mines give some (not placed: the quota is 6); smaller deposits lie in the Blue and Fiery Mountains (Kaedwen and Aedirn border) and the Amell mountains in the south.

### 7.2 Owner edits of the templates (2026-12-27, evening) — current state

The owner now edits `location_templates.txt` by hand; `dev/tools/sync_plans_from_templates.py` copies those edits back into the plan data (`terrain_plan.csv`, `resource_overrides.csv`). This section supersedes the lists in 7 and 7.1 where they differ.

- Applied by the owner: `aedd_gynvael` wheat (provincial, dirty, crafts and small trade; no amber); `Rakverelin` **amber**; `inis_porhoet` fish (small island population); `tridam` **gold**; `lan_exeter` **sand**; `targo_cost` iron; `lan_exeter_mines_loc_02` silver.
- Mahakam: `mahakam_mountains_01`, `mahakam_mountains_loc_02` and `carbon_south_west_loc` are now **impassable** wasteland. New locations: `black_brook_vale_loc` (copper), `brouver_hoog_castle_loc` (iron), `carbon_mines_loc` (coal), `mahacam_silver_mines_loc` (silver), `mahacam_lead_mines_loc` (lead); `carreras_eysenlaan_pass_loc` is tin. New Kovir location `lan_exeter_east_field_loc` (iron, in the new `velhad_province`).
- Bug fixed: the owner's edits wrote `raw_material = gold`; the good is `goods_gold` (changed back in four templates).
- Counts now: gold **4** (`tridam`, `Velhad_north`, `velhad_source`, `golden_flow`); silver **6** (Kovir `Exeter_field`, `lan_exeter_mines_loc_02`; `mahacam_silver_mines_loc`, `est_haemlet`, `gwendeith`, `yelena_source_loc`); dimeritium **3** (`toina_source`, `aedd_neck`, `daerlan`); lead 2; tin 2.
- **Quota gap against the earlier decision:** gold should be 5 (4 in Kovir: one missing) and dimeritium 4 (3 in Kovir: one missing). Candidates in Kovir: `velhad_valley`, `narok_flat`, `lan_exeter_east_field_loc`, `targo_cost` (all iron now) or `proviss_flat` (salt). Not decided.

### 7.3 Kovir quotas completed (owner decision, 2026-12-27)

The three missing Kovir slots were filled from locations that were iron: `velhad_valley` **gold**, `narok_flat` **dimeritium**, `targo_cost` **silver**. Kovir keeps iron at `lan_exeter_east_field_loc`.

Result: gold **5** (Kovir `tridam`, `Velhad_north`, `velhad_source`, `velhad_valley`; Mahakam `golden_flow`), dimeritium **4** (Kovir `toina_source`, `aedd_neck`, `narok_flat`; Etolia `daerlan`), silver **7** (Kovir `Exeter_field`, `lan_exeter_mines_loc_02`, `targo_cost`; Mahakam `mahacam_silver_mines_loc`; `est_haemlet`, `gwendeith`, `yelena_source_loc`).
Open point: the earlier quota was 6 silver; the owner's new Mahakam silver mine makes it 7. Kept as it is until the owner decides.

### 7.4 Silver back to 6 (owner decision, 2026-12-27)

`targo_cost` is **iron** again, so silver is 6: Kovir `Exeter_field`, `lan_exeter_mines_loc_02`; Mahakam `mahacam_silver_mines_loc`; `est_haemlet`, `gwendeith`, `yelena_source_loc`. Kovir has iron at `targo_cost` and `lan_exeter_east_field_loc`. Section 7.3 is superseded for silver.

## Valdrest (owner request, 2026-12-29)

`valdrest` was split off the west half of `targo_cost` (Kovir, province `velhad`) with `dev/tools/split_locations.py`: new colour `0ad413` in `locations.png` (next to the parent's `05db1c`, so the two are hard to tell apart in an editor), new entry in `named_locations`, `definitions.txt`, `location_templates.txt`, `gen_locations_l_english.yml`, the four generated locator files, the plans and `06_pops.txt` / `10_countries.txt`. Both halves are flatland / woods / subpolar Kovirian. `valdrest` is **fish** (inland river fishery; the river runs along the south edge of both halves) and `targo_cost` stays **iron** (owner decision of 2026-12-27). Fish is now 44 locations. Display name "Valdrest" is the owner's; the lore source for it is not recorded.
