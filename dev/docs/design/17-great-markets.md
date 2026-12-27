# 17. Great markets (market centres)

Status: **plan only**. `ard-feainn/main_menu/setup/1337/03_markets.txt` is **not changed** (it still holds 8 placeholder markets from the map generator, one of them with the dead location `loc_0075`).
Data: `dev/data/market_plan.csv`; tool: `dev/tools/plan_markets.py`. Owner's list of centres, 2026-12-27.

## 1. Centres

Thirteen market centres, each a location that gets `add_market = <location>` in the start setup:
`Pont_Vanis`, `hengfors`, `ard_carraigh`, `novigrad_loc`, `vizima_loc`, `vengerberg_loc`, `kaer_trolde`, `cidaris`, `cintra_loc`, `beauclair`, `metinna`, `maecht`, `nilfgaard`.

Proposed `03_markets.txt` (to apply later):

```
market_manager = {
	add_market = Pont_Vanis
	add_market = hengfors
	add_market = ard_carraigh
	add_market = novigrad_loc
	add_market = vizima_loc
	add_market = vengerberg_loc
	add_market = kaer_trolde
	add_market = cidaris
	add_market = cintra_loc
	add_market = beauclair
	add_market = metinna
	add_market = maecht
	add_market = nilfgaard
}
```

## 2. Hinterland by centre

Every passable land location is assigned to the nearest centre by distance between location centroids on `locations.png`. A centre
outside the location's own area counts 1.5 times farther (so countries keep their own market); Skellige is forced to Kaer Trolde.
This only **seeds** the idea of the market; in game, market membership follows proximity, rivers, roads, ports and trade.

| Centre | Locations | By area | Role (lore) |
|---|---|---|---|
| `Pont_Vanis` | 18 | kovir 18 | Kovir: neutral, ice-free port with breakwaters; glass, salt, gold and silver; imports Malleore timber. Harbour 0.9. |
| `hengfors` | 32 | hengfors_league 21, redania 11 | Hengfors League: neutral transit trade and fur hub of trappers and hunters from the Dragon and Kestrel mountains. |
| `ard_carraigh` | 33 | kaedwen 33 | Kaedwen: military-administrative and trade centre; timber, hides and furs. |
| `novigrad_loc` | 19 | redania 15, temeria 4 | Largest city of the Continent, best harbour (1.0); Redanian and Temerian grain, fish and river trade. |
| `vizima_loc` | 56 | temeria 52, redania 4 | Temeria: capital, Vizima Manufactory (arms and armour), mills and kmet farms. |
| `vengerberg_loc` | 39 | aedirn 33, gorgon 5, temeria 1 | Aedirn: one of the richest craft and trade cities; textiles, dyes, malt, spirits; Otok foundries behind it. |
| `kaer_trolde` | 13 | coast_kingdoms 13 | Skellige: the islands' market; good harbour (0.9); fish, pearls, wool, silver of Blandate. |
| `cidaris` | 23 | coast_kingdoms 21, temeria 2 | Coast Kingdoms (Verden, Cidaris, Kerack): sea trade of the southern coast. |
| `cintra_loc` | 38 | cintra 28, coast_kingdoms 6, temeria 4 | Cintra: river-mouth port, market for the neighbouring kingdoms; fish, Yaruga valley grain. Harbour 0.85. |
| `beauclair` | 50 | gorgon 40, geso 6, cintra 2, yelena 2 | Toussaint: wine, olives, wool, slate; also serves Gorgon. |
| `metinna` | 50 | yelena 28, velda_valley 17, maecht 4, geso 1 | Metinna and the Velda valley: wine, horses, cattle, trade. |
| `maecht` | 43 | maecht 14, etolian_plain 11, geso 10, velda_valley 8 | Maecht: dwarf-influenced arms trade from Tir Tochair, timber and river fish; it also takes the Tir Tochair foothills. |
| `nilfgaard` | 31 | nilfgaard 21, etolian_plain 10 | Imperial heartland: large manufactories, fibre crops, mandrake; poor harbour (0.25), so Baccala acts as the sea gate. |

## 3. Observations

- **Pont Vanis** is the only Kovir market: Lan Exeter belongs to it, though it is the main export port of Kovir goods; the two may become one big market with two ports.
- **Hengfors** also takes eleven north-eastern Redanian locations (Gelibol, Drakenborg, Knotgrass, Buina valley, Mirt, Montecalvo, Pindal). If Redania should keep them, add a Tretogor-side centre or move them to Novigrad in the CSV.
- **Maecht** is the market of everything that is not near Nilfgaard, Metinna or Beauclair: Geso, the Velda valley's southern part, Gemmera and Vicovaro. This is a weak spot: Gemmera and Vicovaro are better served by a southern centre such as Baccala or Vicovaro itself.
- **Nilfgaard** is far from its southern coast (Winneburg and Rowan: more than 800 px); a southern port market (Baccala) would help once the south is placed.
- Gaps: no centre for the Etolian Plain, Geso or the Velda valley; Lan Exeter and Baccala are candidate extra markets.
- The Cidaris market and Kaer Trolde are both in the Coast Kingdoms area; Cidaris takes the mainland, Kaer Trolde the islands.

## 4. Next steps

1. Decide on extra markets (Lan Exeter, Baccala) and re-run `plan_markets.py` with the longer list.
2. Replace `03_markets.txt` from the list above.
3. Check market goods and prices in game; with potato now allowed from day one (doc 13) the food balance of the south needs a look.

## 5. Applied (2026-12-27)

`03_markets.txt` now holds the 13 centres above (centres unchanged by the owner decision). With it the mod also received: the resource plan (doc 14, validated against goods `location_potential` by `dev/tools/check_resources.py`: 0 violations), harbour values (doc 15), the population plan (doc 16, `06_pops.txt`) and settlement ranks in `07_cities_and_buildings.txt` (14 cities, 79 towns; German town setups as placeholders).
