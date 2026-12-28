# 20. Why the map is flat and how to bake the terrain

Status: diagnosis (29 Dec 2026). Source: [EU5 wiki, Map modding](https://eu5.paradoxwikis.com/Map_modding) and the files in the repo.

## Finding

The game reads the 3D terrain from four **baked** files in `in_game/gfx/terrain2/terrain_cache/`:
`heightmap.bin`, `heightmap.info`, `materials.bin`, `materials.info`. Our mod folder has only `ingame_decals.json` there
(the Province Map Generator writes decals and masks, not the baked cache). With no baked heightmap the whole map sits at seabed
level and the ground is one flat colour. That is the symptom seen in the game and in `-map_editor`.

## Bake steps (from the wiki; the editor needs about 32 GB RAM)

1. Start the game with `-map_editor` (the wiki spells the Steam launch option `-map-editor`; try both).
2. Set an output folder for every section of the editor, even unused ones, and fix every red alert before saving.
3. Choose "userdir" for the bake output: files go to `baked_streaming_data` in the Paradox documents folder.
4. Open "Decals editor", select the set `pmg_terrain_1_1` and click "Reprocess materials". Copy the produced bitmask into the decal folder.
5. In `Instance(s) Properties` set the baking state to `Baked`, then click "Bake decals".
6. Copy the new `heightmap.bin/.info` and `materials.bin/.info` into `in_game/gfx/terrain2/terrain_cache/` of the mod.
   The game then loads them without `-map_editor`.

Note: until baked heightmaps exist, some editor buttons may crash the editor.

## Other requirements from the same page (check against our files)

- `locations.png` must be 8-bit RGB without alpha, saved at PNG compression level 7, otherwise the game can loop on loading.
- Sea level comes from `WATER_LEVEL_PERCENTAGE` in `loading_screen/common/defines/` (default 8.34 percent).
- Every sea-coastal location needs a port.
- Mountain and volcano decals are used hundreds of times in vanilla; the page recommends removing vanilla's instances for total conversions
  (the generator already drops them).
