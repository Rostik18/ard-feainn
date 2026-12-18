Heightmap stub handoff (Province Map Generator)
==============================================

heightmap_stub.png is an 8-bit grayscale preview at locations.png resolution.
EU5's in-game terrain uses baked 16-bit heightmaps + texture masks created in
the official map editor (-map_editor), then copied to:
  game/in_game/gfx/terrain2/terrain_cache/heightmap.bin (+ .info)

Suggested workflow:
1. Use heightmap_stub.png as a reference or upscale/convert to 16-bit grayscale.
2. Open the EU5 map editor and place/edit heightmap decals for your mod map.
3. Bake decals and copy the generated cache files into your mod's terrain_cache.
4. Create terrain mask PNGs for climate/topo/veg blends; reprocess materials in editor.

rivers.png in this folder is generated from the 3D terrain (water runs downhill to the sea),
in the game's river format: one pixel wide, a green source per river system, red where a
tributary joins. Edit it in an image editor if you like; exports keep your version.
