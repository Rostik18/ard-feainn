# 16. Population (year 1000)

Status: **applied** to the mod on 2026-12-27 (re-run `plan_population.py` and `apply_population.py --write` after terrain or settlement changes). Data: `dev/data/population_plan.csv`; tools: `dev/tools/plan_population.py` (model), `dev/tools/apply_population.py` (writes `main_menu/setup/1000/06_pops.txt`; dry run by default).
Units: EU5 pop sizes are in **thousands** (`size = 12.5` = 12,500 people).

## 1. Principles

1. The books describe the 13th century (the canon). The mod starts in 1000, so everything is scaled **down**: fewer, smaller cities, a thin countryside, a tiny Nilfgaard. [mod]
2. The world is a "quasi-Europe" (see doc 12), so real European numbers are used as a ceiling, not as a copy.
3. Pops follow the EU5 capacity rules (climate, topography, vegetation) so the game does not immediately starve or inflate them.
4. Cities come from named settlements only; every other location is countryside.

## 2. Anchors

| Anchor | Value | Source | Confidence |
|---|---|---|---|
| Europe c.1000 | about 38.5M (France/Low Countries 6, Italy 5, Spain 7, Britain 2, Germany+Scandinavia 4, Russia 6, Poland+Lithuania 2, Hungary 1.5) | Russell 1972 (Medieval Sourcebook), "quite speculative" | Medium |
| Other c.1000 estimates | France 7.2M, HRE about 12M, England 1.25M, Poland 1.0M, Bohemia 0.9M, Denmark 0.6M | Wikipedia "List of countries by population in 1000" (Avakov/Maddison) | Medium |
| Novigrad in the books | "almost 30,000 dwellers, not counting travellers" (Dandelion) | Saga, as quoted by Waypoint/Vice | Medium, 13th century |
| Nilfgaard city "one million" | **No source found.** Treated as fan or artistic exaggeration; no medieval city came near it (Constantinople c.1000 about 300-400k). | - | Low |
| Largest real cities c.1000 | Constantinople, Cordoba (hundreds of thousands); Rome, Paris, Venice at most a few tens of thousands | general | Medium |

Decision: Nilfgaard city is **about 37k** in 1000 (the biggest city of the mod, roughly Rome or Venice scale). The "million" can be a late-game or flavour target, not a start value. Novigrad is **15k** (about half of its canon 30k; Temeria has not yet taken it).

## 3. Model

Countryside, per location: `px^0.7 x climate x vegetation x topography x area_factor`, normalised so the countryside sums to 6.0M before settlements overwrite part of it.

- Climate (follows the EU5 capacity ratios, softened): mediterranean 1.7, oceanic 1.4, subtropical 1.4, continental 1.0, cold_semi_arid 0.75, subpolar 0.6, arctic 0.4, arid 0.3.
- Vegetation: farmland 1.3, grasslands 1.0, woods 0.6, forest 0.35, sparse 0.2.
- Topography: flatland 1.0, plateau 0.8, hills 0.7, wetlands 0.5, mountains 0.3.
- `px^0.7`: the southern locations are 3-5 times larger in pixels than the northern ones; a linear model would put 90k people into one steppe location.
- Area factor (judgement for 1000): gorgon 1.3, temeria 1.1, nilfgaard 1.0, cintra 1.0, redania 1.0, maecht 1.0, velda_valley 1.0, yelena 0.9, aedirn 0.9, etolian_plain 0.8 (steppe, few farmers), geso 0.8, kovir 0.8, coast_kingdoms 0.7, hengfors 0.7, kaedwen 0.6.

Terrain and climate inputs are those of doc 15 (also still only a plan).

Pop types: countryside 1.2% nobles, 0.8% clergy, rest peasants. Cities (5k and more) 4% nobles, 4% clergy; towns 2.5% each; burghers are an explicit share (18-32%) of the **settlement base**, the rest peasants. This matches vanilla, where burghers are about 1% of all pops and peasants dominate.

## 4. Result

93 settlements (14 great cities and capitals, the rest towns), 445 locations, **about 5.3M people** in total (nobles about 76k, clergy about 57k, burghers about 75k). Compare: the current placeholder file has about 10.1M, all peasants. For scale, real Europe was 38.5M on a much larger area.

| Area | Thousands | Area | Thousands |
|---|---|---|---|
| nilfgaard | 745 | maecht | 198 |
| etolian_plain | 738 | kaedwen | 184 |
| temeria | 587 | coast_kingdoms | 184 |
| gorgon | 494 | hengfors_league | 82 |
| redania | 414 | kovir | 76 |
| cintra | 394 | | |
| velda_valley | 345 | | |
| aedirn | 305 | | |
| yelena | 287 | | |
| geso | 239 | | |

Largest locations: Nilfgaard 37k, Beauclair 23k, Novigrad 15k, Vizima 15k, Tretogor 14k, Cintra 14k, Cidaris 10k (the hinterland adds to the base figures). Typical countryside location: about 10k.

## 5. Known weak spots

- Nilfgaard, Etolia and Gorgon get high numbers largely from the planned **mediterranean + farmland** terrain; that plan is not applied yet, and the current templates are nearly random. Re-run `plan_population.py` after the terrain pass.
- Pop culture/religion are still the placeholders `custom_culture` / `catholic` (`apply_population.py` keeps them) until the culture pass (doc 05).
- The settlement list is a first pass from names on the map; about 168 locations still have `loc_####` names and get only the countryside value.
- The rural model uses no data per region from the books (none exists); the area factors are judgement and the first thing to tune.
- Wasteland/impassable locations get no pops (as in vanilla); the old file had 1221 entries including such locations.
- Tribesmen/slaves/laborers are not used yet (Skellige, Brokilon, Zerrikania could use tribesmen later).


---

## Update 2026-12-27: lore rules for later (owner research)

- **Novigrad** is the largest city of the Continent (in the books about 30,000, see section 2) with the best harbour; keep it at the top of the city list together with Nilfgaard. The 1000 values in section 4 stay lower than the canon.
- **Vizima** has a manufactory (armour and weapons), so its burgher share can rise above the standard 28%; **Tretogor** is administrative (nobles and clergy above average, burghers lower).
- **Nilfgaard province** uses large manufactories with slave labour: when the slave pop rules are added, `slaves` pops belong to Nilfgaard conquests (not to the 1000 start, when conquests are small).
- **Vicovaro** has a medical academy and a magic academy, **Oxenfurt** a university: raise the clergy/scholar share there later.
- **Thanedd Island** and **Novigrad island**: tiny populations, so their goods stay small.
- **Skellige**: little farming, so the countryside model must not push the islands to the farmland average; the poor-soil factor already applies, check after the terrain pass.
- Dwarf communities (Coppertown, Mahakam, Gemmera forges) are a future culture/pop item.

Note (28 Dec 2026): all totals above were scaled by POP_SCALE 0.568 to about 3.0M (owner decision).
