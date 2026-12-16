# Research 04: map data and per-location economy seeds

Source: the files the project owner copied from the installed game into `ard-feainn/in_game/map_data/` (commit "Fix mod meta").
Game version: **not recorded**; add it here when known.
All facts below were read from those files, so they are **Verified for that version**. They answer parts of checklist items A1.5, B3.1, B3.4 and B3.6.

---

## 1. What is in the folder

| File | Size | Role |
|---|---|---|
| `default.map` | ~180 KB | Global map settings and lists of special locations |
| `definitions.txt` | ~515 KB | The location hierarchy (continent to location) |
| `location_templates.txt` | ~3.7 MB | Per-location terrain, climate, culture, religion, resource |
| `named_locations/00_default.txt` | ~940 KB | Location name to colour on the map bitmap |
| `locations.png` | ~8.7 MB (Git LFS) | The colour-coded location bitmap |
| `rivers.png` | LFS | River bitmap |
| `ports.csv` | ~155 KB | Port locations linked to sea zones, with pixel coordinates |

`default.map` also points to `adjacencies.csv`, which is **not** in the repository. It exists in the game and must be copied or recreated if we replace the map.

## 2. default.map

- Header: `provinces = "locations.png"`, `rivers = "rivers.png"`, `adjacencies = "adjacencies.csv"`, `setup = "definitions.txt"`, `ports = "ports.csv"`, `location_templates = "location_templates.txt"`.
- `equator_y = 3340` and `wrap_x = yes`: the vanilla world wraps horizontally.
- Sections, each a list of location names: `sound_toll`, `volcanoes` (with historical eruption notes), `earthquakes`, `sea_zones`, `lakes`, `impassable_mountains`, `non_ownable`.
- All names are **vanilla locations**. A custom map must replace every section, or the game will reference locations that do not exist.

## 3. Hierarchy (definitions.txt)

Nested blocks, top down: **continent, sub-continent, region, area, province, locations**. Example shape:

```
europe = { western_europe = { scandinavian_region = { svealand_area = { uppland_province = { stockholm norrtalje ... } } } } }
```

- Suffixes `_region`, `_area`, `_province` are used in the names.
- Rough counts: about 4,150 provinces, 790 areas, 80 regions and 23 sub-continent groups.
- Ocean "continents" exist too (`atlantic_ocean_continent`, `indian_ocean_continent`, `pacific_ocean_continent`, `antarctic_ocean_continent`).

## 4. Locations and the bitmap

- `named_locations/00_default.txt` maps a location name to a **hex colour**: `stockholm = dda910`. That colour is what marks the location's area in `locations.png`.
- A few colours are short (`kastelholm = 1e05`), so leading zeros are probably dropped. Check before writing our own.
- `ports.csv`: `LandProvince;SeaZone;x;y;` one row per port (about 4,420). Coordinates are bitmap pixels; Stockholm is near (8532, 6945), so the bitmap is at least ~9,000 pixels wide.

## 5. Per-location seed (location_templates.txt)

About **28,570 entries** (land, lakes and sea zones). A land entry looks like:

```
stockholm = { topography = flatland vegetation = grasslands climate = continental religion = catholic culture = swedish raw_material = clay natural_harbor_suitability = 0.75 }
```

Lakes and seas have only topography and climate.

Value sets found:

| Field | Values |
|---|---|
| **topography** (22) | flatland, hills, plateau, mountains, coastal_ocean, wetlands, ocean, inland_sea, mountain_wasteland, lakes, deep_ocean, narrows, hills_wasteland, atoll, flatland_wasteland, high_lakes, dune_wasteland, ocean_wasteland, plateau_wasteland, salt_pans, wetlands_wasteland, mesa_wasteland |
| **vegetation** (7) | forest, grasslands, woods, sparse, jungle, desert, farmland |
| **climate** (11) | tropical, continental, subtropical, subpolar, oceanic, arid, cold_semi_arid, cold_arid, hot_semi_arid, mediterranean, arctic |
| **raw_material** (about 40) | lumber, livestock, wild_game, fish, wheat, fur, legumes, fruit, millet, wool, fiber_crops, rice, clay, stone, cotton, iron, beeswax, salt, horses, medicaments, maize, sand, goods_gold, copper, wine, ivory, gems, silk, silver, dyes, sugar, lead, coal, marble, tea, olives, tin, pearls, elephants, camels |
| **religion, culture** | hundreds of religion ids and about 1,900 culture ids appear (variants included) |

## 6. Consequences for the design

| Topic | Finding | Doc |
|---|---|---|
| Map size | Vanilla has ~28.5k entries. Our target of ~750 locations is about 2.6% of that. | 08 |
| Resources | A location's resource is one `raw_material` value. The vanilla goods list already covers iron, stone, horses, wine, fish, salt, wool, fur, lumber, wild game and medicaments. A Witcher "dwarven steel" can be a renamed iron, as doc 06 proposed. | 06 |
| Culture and religion | Each location carries a starting culture and religion here. Setup of pops (A1.5) may build on this; **still to verify** how it links to `define_pop`. | 05 |
| Terrain | 22 topography types, including `*_wasteland`; wasteland and impassable lists are in `default.map`. | 08 |
| Hierarchy | Matches our region plan (doc 08, section 5): regions, areas, provinces and locations all need names and suffixes. | 08 |
| Replacement | A custom map must replace bitmap, colours, hierarchy, templates, ports, adjacencies and every list in `default.map`, **and** every other file that names vanilla locations (setup, markets and so on). | 08 |

## 7. Still unknown

- Where heightmap, terrain textures and city/object positions live (`in_game/gfx`?).
- How rivers are encoded in `rivers.png`.
- What `adjacencies.csv` contains.
- How setup files (`main_menu/setup/start`) and markets refer to locations, and how many such files exist.
- Minimum map the game accepts.

## 8. A caution about the copies

Same-path files replace vanilla ones. Identical copies of the vanilla map data freeze that part of the game at the version copied, so patches to the base game's map will not reach the mod. The files also belong to the game. Keep them in the repository only while we are editing them, and keep the repository private until they are replaced by our own data.
