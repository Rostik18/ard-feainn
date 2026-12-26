# 14. Resource placement

Status: first draft (Dec 2026). A plan only: **nothing here has been applied to `location_templates.txt` yet.**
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
| `loc_0631` | wine | Sodden vineyards |
| `sodden_steppe` | livestock | Sodden steppe is grassland |
| `loc_0905` | goods_gold | Velda Valley mountain; keeps the gold the generator placed (coinage) |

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

- **asheberg**: asheberg lumber, asheberg_gulet_fields iron, gulet wheat, loc_0414 lead, loc_0420 fur
- **dol blathanna**: dan_blathanna lumber, loc_0397 stone, lower_posada fruit, upper_posada iron
- **hushberg**: gwendeith wheat, hoshberg iron, loc_0463 millet
- **lyria**: loc_0514 wheat, lyria iron, scala millet, spalla lead
- **rivia**: dillmoor wheat, loc_0493 millet, loc_0522 lumber, ratsburg livestock, rivia legumes
- **upper aedirn**: berg_aen_dal lumber, hagge wheat, kaikar millet, loc_0369 livestock, tiel legumes, vergen fur, vergen_tiel_fields wild_game
- **vengerberg**: aldersberg lumber, eysenlaan fur, eysenlaan_vengerberg_fields wheat, loc_0467 wild_game, vengerberg_loc millet

### cintra area

- **armush**: loc_0681 wheat, loc_0694 livestock, loc_0698 fruit, loc_0699 wine, loc_0720 lumber, smallton_loc wheat
- **attre**: attre fish, loc_0748 wheat, loc_0768 wheat
- **cintra**: cintra_islands_loc fish, cintra_loc wheat, coldwater lumber, hochebuz wild_game, loc_0677 salt, loc_0700 fur, loc_0735 fish
- **riverdell**: dankwood_wild wheat, kagen livestock, kagen_east_forest fruit, kiedbrune wine, loc_0687 lumber, loc_0713 wheat, loc_0728 wild_game
- **sodden**: loc_0631 wine*, loc_0672 iron, sodden_steppe livestock*
- **strept**: loc_0775 wheat, ortagor lumber, strept_valley wild_game, tigg fur

### coast kingdoms area

- **bremervoord**: bremervood_loc fish, ravelin salt, roggeveen wheat, vole fish
- **brokilon**: brokilon_mid_forest_loc lumber, brokilon_west_forest_corridor_loc lumber, col_serrai wild_game, craag_an beeswax, duen_canell medicaments
- **cidaris**: caelf fish, cidaris salt, kerack wheat, little_marsh fish, loc_0499 lumber, vartburg wheat
- **east skellige**: an_skellig fish, blandate_loc wool, faroe salt, gedyneith_loc fish, hindersfiall wool, kaer_trolde iron
- **kerack**: ansegis wheat, cizmar livestock, loc_0524 fish, loc_0539 iron, tiberghien salt
- **verden**: bodrog fish, hamm iron, loc_0549 wheat, loc_0562 salt, loc_0591 livestock, nastrog wheat, rozrog fish
- **west skellige**: aringbjorn fish, fayrlund_loc wool, fyresdal_loc salt, holmsteins_loc fish, isle_of_mists_loc wool, spikeroog salt, undvik fish

### etolian plain area

- **baccala**: baccala_loc fish, eiddon salt, karkhiv wheat, loc_1087 horses
- **etolia**: daerlan wheat, etolia_east_steppe lumber, etolia_west_steppe horses, loc_1044 fish, tower_of_the_winds iron
- **gemmera**: eiddon_steppe olives, gemmera wine, loc_0984 wheat, loc_1003 wool, loc_1010 horses, loc_1025 iron
- **vicovaro**: darn_dyffra wheat, loc_0981 horses, loc_1011 iron, loc_1081 olives, vicovaro olives, vicovaro_east_loc livestock

### geso area

- **amarillo**: amarillo lumber, amarillo_north_hills wild_game, druigh olives, loc_0908 fruit, tyffi lumber
- **glyswen**: fen_aspra olives, glyswen wheat, loc_0872 lumber, loc_0895 wild_game
- **magne pass**: loc_0958 iron, loc_0960 wheat, magne olives
- **sarda**: loc_0861 lumber, loc_0886 wild_game, loc_0890 fruit, new_forge iron, sarda lumber

### gorgon area

- **beauclair**: beauclair wine*, corvo wine*, pomerol wine*, toussaint_vineyards wine*
- **elskerderg**: elskerderg_loc_01 wheat, loc_0795 livestock, loc_0813 lumber, loc_0818 wild_game, loc_0835 fur, zerrikania_desert_pass_loc fruit
- **fiery mountains foothills**: fiery_mountains_foothills_loc_01 wheat, fiery_mountains_foothills_loc_02 livestock, loc_0670 lumber, loc_0704 fruit, loc_0706 wild_game, loc_0724 legumes, loc_0767 iron, solveriga_gate_south_loc wheat
- **glevitzingen**: glevitzingen wheat, loc_0544 livestock, loc_0589 fruit, loc_0599 lumber, loc_0628 legumes, loc_0680 wild_game, loc_0697 wheat
- **mount gorgon**: belhaven wheat, caed_myrkvid_loc livestock, dun_tynne fruit, gervanted_pass legumes, loc_0780 lumber, vedette wheat
- **ravello**: castel_ravello wine*, fox_hollow_loc wine, malheur_pass olives
- **solveiga gate**: loc_0495 wheat, loc_0518 livestock, loc_0525 lumber, loc_0559 wild_game, loc_0581 fruit, solveriga_gate_north_loc fur
- **tir tochair mountains**: loc_0833 lumber, loc_0837 fur, loc_0842 lumber, loc_0856 fur, loc_0858 lumber

### hengfors league area

- **barefield**: Barefield_Town millet, Barefield_corridor legumes, Braa_flat livestock, Chiava_flat wheat
- **caingorn**: crinfrid millet, hengfors iron, loc_0155 livestock
- **creyden**: Creyden_Brea_Bank millet, Creyden_forest legumes, Creyden_town livestock, Tancarville wheat, creyden_flat millet
- **malleore**: Creigiau millet, Malleore_Corridor legumes, Malleore_forest livestock, Malleore_town wheat
- **yamurlak**: blaviken fish, jamurlak livestock, loc_0123 millet, luton salt, yspaden fish

### kaedwen area

- **ard carraigh**: ard_carraigh wool, daevon livestock, kaer_morhen silver*, loc_0085 millet
- **ban glean**: ban_ard millet, ban_glean lumber, est_haemlet fur, loc_0306 livestock, loc_muinne legumes
- **beaches fields**: beeches millet, loc_0159 wool, loc_0298 livestock, loc_0304 legumes, loc_0339 wheat, ravine_of_the_hydra fur
- **gwenllech lixela**: loc_0099 millet, loc_0153 livestock, loc_0203 legumes, loc_0207 wheat
- **kaedwen dragon foothills**: loc_0006 iron, loc_0017 stone, loc_0022 wool, loc_0024 millet, loc_0051 livestock, loc_0065 legumes, loc_0077 wheat, loc_0128 fur, wattweir millet
- **shaerrawedd**: leyda millet, loc_0256 iron, loc_0283 livestock, loc_0284 legumes, shaerrawedd wheat

### kovir area

- **lan exeter**: Exeter_field legumes, Velhad_north silver*, lan_exeter fish, targo_cost fiber_crops, velhad_source dimeritium*, velhad_valley legumes
- **narok**: Rakverelin silver*, inis_porhoet silver*, narok_flat tin*, narok_west_coast fish, toina_source dimeritium*
- **pont vanis**: Pont_Vanis salt*, Talgar_flat salt, talgar fish
- **poviss**: aedd_gynvael amber*, aedd_neck dimeritium*, proviss_flat salt*, tridam dimeritium*

### maecht area

- **jealousy**: jealousy wine, loc_0943 livestock
- **maecht**: dudno wheat, loc_0953 wine, maecht horses
- **south metinna**: forgeham lumber, loc_0843 wild_game, loc_0891 lumber, loc_0892 wild_game, loc_0911 lumber, loc_0927 wild_game, loredo lumber, tegamo iron
- **thurn**: loc_0926 wheat, loc_0936 wine, loc_0956 livestock, rocayne horses, thurn lumber

### nilfgaard area

- **lower alba**: loc_1116 marble, loc_1138 wheat, loc_1155 clay, viroleda fiber_crops
- **nilfgaard**: castel_graupain fish, loc_1094 marble, nilfgaard iron, tarnhann lumber
- **rowan**: darn_rowan_loc wheat, loc_1080 olives, loc_1141 horses
- **winneburg**: loc_1196 marble, loc_1214 olives, loc_1218 wheat, winnerburg fish
- **ymlac**: darn_ruach wheat, darn_ymlac horses, liddertal marble, loc_1106 olives, loc_grim fruit, ymlac_steppe fiber_crops

### redania area

- **drakenborg**: drakenborg wheat, loc_0262 wheat, loc_0294 lumber
- **gelibol**: buina_valley wheat, esteken_manor wheat, gelibol livestock, mirt lumber, montecalvo fiber_crops
- **knotgrass**: baldhorn fish, coppertown lumber, knotgrass_meadow_loc wheat, loc_0296 iron, loc_0349 wheat, pindal beeswax
- **murivel**: egremont wheat, loc_0387 lumber, murivel wheat, rinde beeswax
- **novigrad**: loc_0417 fish, novigrad_island_loc wheat, novigrad_loc fish*
- **oxenfurt**: devils_ford lumber, foam beeswax, loc_0422 wheat, oxenfurt_loc medicaments*, zgraggen wild_game
- **tretogor**: denesle fish, guamez_loc wheat, roggeven wheat, tretogor wheat

### temeria area

- **angren**: caed_dhu iron, dregsdon lumber, dregsdon_east_fields wild_game, groundcherry_forest fur, loc_0535 lumber, loc_0541 wheat
- **armeria**: armeria wheat, brenna livestock, loc_0533 legumes, mayena fruit, old_bottoms_loc wheat
- **brugge**: brugge wheat, burnt_stump livestock, dillinger iron, kernow fish, loc_0527 legumes, loc_0625 fruit, vidort wheat
- **carcano**: carcano iron, pass_of_klamat lumber, razwan wild_game, red_port stone, sodden_hill wheat
- **ellander**: bondar wheat, ellander livestock, flotsam legumes, houtborg fruit, moen lumber, temple_of_melitele wheat, white_bridge wild_game
- **mahakam**: carbon_south_west_loc coal*, carreras_eysenlaan_pass_loc stone*, mahakam_mountains_01 iron*, mahakam_mountains_loc_02 goods_gold*
- **maribor**: burdorff wheat, carreras livestock, cleves legumes, dorndal fruit, loc_0441 lumber, loc_0475 wheat, maribor wild_game, mortara_loc fiber_crops, zavada fur
- **napeys**: loc_0470 wheat, napeys livestock, petrelsteyn legumes, rissberg fruit, vorune wheat
- **pontaria**: acorn_bay iron, chippira lumber, crows_perch fish, findetann wheat, tegmond stone, windley livestock
- **velen**: anchor fish, dorian lumber, gors_velen wheat, thanedd_island stone*
- **vizima**: la_valette iron, loc_0413 lumber, morky_waters stone, vizima_loc wheat, white_orchard livestock

### velda valley area

- **claremont**: claremont wine, claremont_highlands_loc wheat, fano wool, loc_0901 lumber, loc_0933 iron, loc_0951 livestock, unicorn horses
- **ebbing**: ebbing_valley_east wheat, ebbing_valley_west horses, loc_0976 wine, malhoun livestock
- **lete**: dun_dare wine, late_highlands_loc wheat, loc_0887 fish, loc_0896 lumber, loc_0905 goods_gold*, loc_0918 wild_game, loc_0932 wheat, loc_0939 salt
- **salm**: loc_0977 wheat, loc_0987 horses, pereplut fish, salm wheat, stygga_castle wine, tonnerre salt

### yelena area

- **mag turga**: assengard wheat, loc_0751 livestock, loc_0779 horses, mag_deira lumber, neunreuth fiber_crops, tor_zirael_loc fruit
- **nazair**: loc_0796 lumber, loc_0802 fish, loc_0807 wild_game, loc_0812 wheat, loc_0819 fur, loc_0822 lumber, loc_0825 wild_game, rhys_rhun fur
- **north metinna**: loc_0834 iron, loc_0841 fish, loc_0849 lumber, loc_0853 copper, loc_0870 wild_game, metinna fur, metinna_north_hills lumber
- **sudduth**: curavista_loc wheat, loc_0811 livestock, loc_0824 lumber, martblanc_and_sansmerci_pass wild_game, sudduth_fields iron, sudduth_fields_east fur
- **tergano**: loc_0808 lumber, tergano wheat, theodula_pass livestock

---

## 6. Next steps

1. The owner reads sections 3 and 5 and edits `resource_overrides.csv` and `resource_profiles.json`.
2. Fix topography and climate in the templates, then re-run `plan_resources.py`.
3. Run `apply_resources.py`, check the game log for `raw_material` errors, and test the map mode that shows goods.
4. Add the `dimeritium` good (doc 13, section 3.2) **before** applying, because templates that name an unknown good are an error.
