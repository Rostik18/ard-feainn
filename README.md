# Ard Feainn

**Ard Feainn: A Witcher Mod for EU5**

A total conversion for Europa Universalis V set on the Continent of the Witcher universe.

- **Start date:** year 1000 (planned)
- **Scope:** roughly 270+ years of play, from a small kingdom on the river Alba to the Northern Wars
- **Status:** early planning, not playable

The name is Old Speech for "Great Sun", the cult that Nilfgaard's emperors built their rule on.

## Disclaimer

This is an unofficial, non-commercial fan project. It is not affiliated with or endorsed by CD PROJEKT RED, Andrzej Sapkowski or Paradox Interactive. Only original assets should be committed to this repository.

## Lore policy

Canon comes first: Sapkowski's books, then the games. Where canon is silent, which is most of the 11th century, the mod invents its own history and records it in `dev/docs/lore-chronicle.md`. Every fact there is tagged by origin: `[books]`, `[games]`, `[fan]` or `[mod]`.

## Layout

```
ard-feainn/               everything the game loads: this folder is the mod
  .metadata/              mod metadata
  in_game/                game content (common scripts, gfx, map)
  main_menu/              main menu assets
  loading_screen/         loading screens
dev/                      everything else (not loaded by the game)
  docs/design/            design documents
  docs/plan/              roadmap, M0 setup guide, reconnaissance checklist
  docs/pictures/          reference pictures
  docs/lore-chronicle.md  lore chronicle
README.md, .gitignore, .gitattributes   repository files (must stay in the root)
```

Only `ard-feainn/` goes into the game's mod folder (see the setup guide). Game paths such as `in_game/common` in the docs are relative to `ard-feainn/`.

## Large files

Maps, textures and other binaries are tracked with Git LFS (see `.gitattributes`). Install LFS before cloning or adding such files:

```
git lfs install
```

## Development

Check `error.log` in the game's `logs` folder after every change. Use the Steam launch option `-debug_mode` for the console (`~`) and the reference commands `script_docs` and `dump_data_types`. The map editor needs about 32 GB of RAM. Design documents are in `dev/docs/design/` (timeline, world state at 1000, mechanics, characters, cultures and religions, government and economy, technology and ages, map and provinces, war and armies, events and situations). Do not commit vanilla game files.
| `11-geography-hierarchy.md` | Continent, sub-continents, regions, areas, provinces, locations (draft tree) |
