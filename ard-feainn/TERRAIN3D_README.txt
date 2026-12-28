3D terrain (Province Map Generator)
===================================

3D terrain: 4096×2048 heightmap and 3223 mountain decals, 33 MB.

Written to in_game/gfx/terrain2 in this mod:
  decals/pmg_terrain_*/            heightmap + material decals (.info/.bin are what the game reads;
                                   _height.png and _mask_NN.png, when written, are the sources for
                                   the map editor; enlarged "Game" detail skips them)
  decals/decal_definitions.txt     lists only this map's decals (and the game's own mountain
                                   decals it uses; their files stay in the game)
  terrain_cache/ingame_decals.json places them over the whole world (and drops vanilla's
                                   Earth mountains and height tiles)

Heights follow the game's own map: sea floor 2234 right off the coast, water line about 5350,
land by topography as high as vanilla's (median above the water: flatland ~1700, hills ~5600,
plateaus ~9000, mountains ~11500), and the game's sculpted mountain decals (mountain_01-03)
placed on mountains as densely as vanilla places them (at most 3700 of them, larger ones
on a very mountainous map: the game draws decals past a few thousand as squares of water).
Rivers (in_game/map_data/rivers.png) run in valleys cut into the terrain, about as deep as
vanilla's; a map without rivers gets them from the terrain (water runs downhill to the sea).
Ground textures come from each location's climate / vegetation / topography biome
(terrain2/materials.txt); the decals pick which of the biome's 16 materials shows where
(coast, transitions, variations).

heightmap_stub.png in map_data is an 8-bit preview of the same terrain.
