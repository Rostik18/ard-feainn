# P2.5: removing dead vanilla content

Why: the mod folder is a full copy of vanilla definitions. Most of it talks about countries, religions and cultures that do not exist in our world, so it produces ~100,000 log errors and probably the crashes (a crash can hide in any of those scripts). Files in the mod folder replace vanilla by path, so deleting a file here removes it from the game only if no vanilla copy loads instead. In practice the game loads the mod's tree as the whole tree, which is what has worked so far (`events/DHE`).

## Important rule (found Dec 2026): delete = blank, not remove

The game also reads vanilla files from its own install folder. A mod hides a vanilla file only by providing a file **with the same path**. If a file is merely deleted from the mod folder, the vanilla copy loads again (this is why deleting `common/holy_sites` did not stop the `constantinople_holy_city_gnostic` crash, and why earlier event and situation deletions changed nothing). So "removing" a file means replacing it with a **blank file of the same name**. `dev/tools/blank_deleted_vanilla.py [base_commit]` does that for every deleted vanilla `.txt` file. Folder-wide replacement through `replace_paths` is the other way, but its path format is not yet confirmed.

## Method (small batches, one test each)

1. Delete one batch of files (list below), start a new game, play ~3 in-game years, read `error.log` count and note crashes.
2. If a batch causes **new** errors that name our content or a crash, restore it from git (`git checkout <commit> -- <path>`) and look inside.
3. One commit per batch, message "Cleanup N: ...", so bisecting is one `git checkout`.
4. The owner deletes or approves the deletions; Claude lists exact paths.

## Batches, safest first

| # | Batch | Files | Why it is dead |
|---|---|---|---|
| 1 | `in_game/events/` vanilla flavour and religion events (`religion/`, `disaster/`, `situations/` except `af_*`, `mercs`, others) | ~120 | Fired only by vanilla countries, religions, situations |
| 2 | `common/situations/` except `af_*` | 22 | Vanilla historical situations (Hundred Years' War, Western Schism ...) |
| 3 | `common/disasters/` | 39 | Generic ones reference vanilla religions or ages |
| 4 | `common/country_interactions/`, `scripted_relations/` for vanilla religions (`catholic_*`, `prussian_crusade`, `wako_sponsorship`, ...) | ~45 | Source of the commonest log errors |
| 5 | `common/generic_actions/` and `generic_action_ai_lists/` for vanilla situations | ~110 | Same |
| 6 | `common/religions/` and `religion_groups/` except `af_*` | ~30 | Needs batches 1-5 first, because they reference these religions |
| 7 | `common/cultures/`, `languages/`, `culture_groups/` except `af_*` | ~110 | Needs the pops of other tags to be gone (already true in `setup/1000`) |
| 8 | `common/advances/` except unlock files; our own tree later | 227 | Replace, not just delete (the game needs advances) |
| 9 | `common/unit_types/` unique units of vanilla countries | ~20 | Keep generic age templates |
| 10 | `in_game/setup/countries/` vanilla tags | 46 | Only our 5 tags are used. Last, because other scripts name vanilla tags |

Things to **keep** untouched for now: `age`, `goods`, `building_types`, `production_methods`, `institution`, `government_*`, `parliament_types`, `estates`, `laws`, `unit_categories`, `road_types`, `on_action`, `scripted_*` helper files, `named_colors`.

## Rule of thumb
Delete in order of how many other files refer to it: events and interactions first (nothing refers to them), religions and cultures last (everything refers to them).
