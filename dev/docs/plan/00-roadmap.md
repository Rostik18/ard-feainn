# Roadmap: how development starts

Status: first draft. This plan turns design docs 01 to 10 into work, in an order that removes risk first.

Related: [design docs](../design/), [setup guide (M0)](01-setup-guide-m0.md), [reconnaissance checklist](02-recon-checklist.md).

---

## 1. The key idea

We have ten design documents and **almost no verified facts about the game's files**. Every "To verify" row in docs 03 to 10
is a guess until someone reads the installed game. Writing more design now would add more guesses.

So development starts with **reconnaissance**, not with content:

1. Get a mod loading and logging errors (M0).
2. **Read the vanilla files** and answer the open questions (recon checklist).
3. Update the design docs where reality differs (a decision gate).
4. Build a **vertical slice** on the vanilla map: one country, one situation, one event (M1 to M5).
5. Only then start the big work: the map, then content phase by phase.

The reason: the three largest risks (start date and ages, estates and religion systems, a map without vanilla content) decide
whether the design is buildable. Finding that out after months of content work is the most expensive way to learn it.

---

## 2. Phases and gates

Sizes are relative effort for one developer: **S** a few evenings, **M** a few weeks of evenings, **L** months. They are estimates, not promises.

| Phase | Goal | Output | Size |
|---|---|---|---|
| **P0 Setup** | Mod loads, logs readable, tools installed | M0 done ([guide](01-setup-guide-m0.md)) | S |
| **P1 Reconnaissance** | Answer the critical questions from vanilla files | Notes in `dev/docs/research/` | M |
| **Gate A** | Decide what changes in the design | Updated docs; go or no-go on each risky idea | S |
| **P2 Vertical slice** | One playable corner on the vanilla map | M1 to M5 (doc 03), plus the first events | M |
| **Gate B** | Does the slice work in the game? | List of surprises; update plan | S |
| **P3 Map** | The Continent as our own map | A loadable map with locations, rivers, seas | L |
| **P4 Phase 1 content (South)** | Nilfgaard campaign playable 1000 to ~1100 | Countries, pops, cultures, religions, events | L |
| **P5 Phase 2 content (North)** | Four Kingdoms, Skellige, elves, dwarves | More countries, wars, situations | L |
| **P6 Later ages** | Ages II to IV, units, magic, Northern Wars | Full 270-year arc | L |
| **P7 Polish** | Balance, localisation, art, thumbnail, release | v1.0 | M |

Order of **P3 and P4** may change after Gate A: if a small custom map is easy, we do the map first. If not, we build the
South on the vanilla map first, then swap the map.

---

## 3. P1 Reconnaissance (the most important phase)

Goal: **answer the seven critical questions** below by reading the installed game, and record the answers.

| # | Question | Why it blocks us |
|---|---|---|
| R1 | How is the start date set, and can it be 1000? (docs 03, 07) | Everything starts here |
| R2 | How are ages, advances and institutions defined; can ages be four and renamed? (doc 07) | Decides the whole tech tree |
| R3 | How are religion, culture and pops defined, and can religions appear mid-game? (doc 05) | Great Sun, Eternal Fire, Nordling cults |
| R4 | How are governments, estates and laws defined; can a Senate exist? (doc 06) | Nilfgaard's arc |
| R5 | How are locations, regions, markets and goods defined; can the map shrink? (docs 06, 08) | Map and economy |
| R6 | How are unit types and casus belli defined? (doc 09) | Armies, wars |
| R7 | How does the Hundred Years' War situation work? (docs 03, 10) | Seven Years' War |

The full list (about 60 questions) is in the [reconnaissance checklist](02-recon-checklist.md), with a place to record each answer.

Rules:

- **Do not commit vanilla game files** to the repository. Write short notes in our own words, with file names but without large quotes.
- Record findings in `dev/docs/research/NN-topic.md` (new folder), one file per topic.
- Mark each answer **Verified** with the game version.

---

## 4. Gate A: what we decide after P1

For each risky idea we answer: **possible as designed / possible with changes / not possible**.

| Idea | If not possible | Fallback |
|---|---|---|
| Start in 1000 | Use the nearest supported start and shift dates | Rewrite dates in docs |
| Four ages | One long age plus institutions and situations (doc 07) | Already designed |
| Senate as estate | Restyle the nobility or use privileges and laws | Doc 06 |
| Great Sun as religion that spreads | Use a pop-level modifier plus events | Doc 05 |
| Eternal Fire appears mid-game | Pre-create it, hide it and enable by event | Doc 05 |
| Custom unit types | Rename and re-skin vanilla ones | Doc 09 |
| New estates, goods, categories | Reuse vanilla ones with new names | Docs 06, 07 |
| Smaller map | Keep the world size, leave areas as wasteland | Doc 08 |
| Disasters moddable | Use situations only | Doc 10 |

Gate A produces a short **"What the game actually allows"** document and edits to docs 03 to 10.

---

## 5. P2 Vertical slice

The first playable proof. Use the vanilla map; do not touch map data yet.

| Step | Goal | Done when |
|---|---|---|
| M1 | One visible change on the vanilla map | A renamed country or a new event shows in game |
| M2 | Start date 1000 working (from P1) | The game starts at the chosen date |
| M3 | New country "Nilfgaard" with ruler, dynasty and pops | Playable on the vanilla map |
| M4 | A stub situation that starts, runs and ends | Fires one event, ends cleanly |
| M5 | Age and advance approach settled | A decision note |
| M6 | Seven Years' War stub | Two test countries, one situation, one choice event |
| M7 | A custom religion with a few pops | Great Sun minor cult visible in the UI |
| M8 | One new unit type | Appears in army creation |

After M8 we have proven the engine allows the core of the design.

---

## 6. P3 Map

Heavy art and data work. Plan:

1. Choose the tool after P1 (official map editor, Arcanum, or file editing).
2. Make a **tiny test map** (about 20 locations) to learn the pipeline.
3. Scale to Phase 1 (South, about 250 locations, doc 08), then Phase 2 and 3.
4. Do **not** copy the reference map; draw our own (doc 08, section 8).

The map editor needs about 32 GB of RAM; the project owner has 64 GB.

---

## 7. How we work together

The cloud workspace used by Claude does **not** have the game installed, so Claude cannot read vanilla files directly.

Workflow:

1. **You** run the game or open a file, copy a **small snippet** or the answer to a specific question into the chat.
2. Claude writes the mod files, notes and docs, and commits them to `main`.
3. **You** pull the repository into the mod folder (see the setup guide), launch the game and send back `error.log` lines or screenshots.
4. Repeat in small steps.

Two ways to make this faster:

- **Claude Code on your computer** with the game folder available lets Claude read vanilla files itself (the Claude Code CLI can
  read local directories). This saves most copy-pasting. We can decide later.
- A **notes habit**: after every session, add findings to `dev/docs/research/`.

Safe sharing: send only the small pieces needed (a few lines, a file name, a folder listing). Do not post whole vanilla files in chat
and never commit them.

---

## 8. Project hygiene

| Topic | Decision |
|---|---|
| Branching | Commit to `main` (decided); small commits, clear messages |
| Versions | `0.0.x` until the slice works; metadata `version` updated with releases |
| Issues | Optionally track milestones as GitHub issues; Claude can create them on request |
| Thumbnail | Own art, 512x512, under 1 MB, `thumbnail.png` in `ard-feainn/.metadata/` |
| Licensing | Original assets only; no CD PROJEKT files; the reference map is not committed |
| Backups | The repository is the backup; large binaries go through Git LFS |
| Testing | Every change: launch, check `error.log`, record result in the commit message |

---

## 9. Risks to the plan

| Risk | Mitigation |
|---|---|
| Reconnaissance shows the 1000 start is impossible | Use the nearest start; the story arc survives, only dates shift |
| Total conversion needs heavy engine changes | Gate A fallbacks above; reduce ambition, keep the Nilfgaard arc |
| Content volume too big | Phase scope (docs 02, 08); events budget (doc 10, 30 first) |
| Game updates break the mod | Pin `supported_game_version`; keep a changelog; re-test after patches |
| Loss of motivation | Short milestones with visible results; M1 early; play the slice often |

---

## 10. Next actions

1. **Do the M0 guide** ([01-setup-guide-m0.md](01-setup-guide-m0.md)): link the repo into the mod folder and see the mod in the launcher.
2. **Start P1** with R1 and R2 (start date and ages), the two answers that shape the most work.
3. Send findings; Claude records them and updates the docs.

## Map experiments (P3)

| Test | Change | Question |
|---|---|---|
| T1 **PASSED (Dec 2026)** | One new 12x12 pixel location `af_test_loc` painted inside vanilla `sevilla`, added to `named_locations`, `definitions` (sevilla_province) and `location_templates` | Does the game accept a modified `locations.png` and a new location, with vanilla `nodes.dat`? **Yes:** the game started, the new location appeared, no change to `nodes.dat` was needed for a 12x12 pixel addition. |
| T2 | Remove locations (paint sea over them) | Can the world shrink? |
| T3 | Own tiny map from scratch | Full pipeline |

### Result of map v0.1 (Dec 18, 2026)

The game **loads and runs on the generated map** (1,221 land locations). Observed: all land is grey (no terrain textures or masks, no owners), and the map looks stretched horizontally. Cause candidates: only a stub heightmap exists; terrain masks and baked `heightmap.bin` must come from the official map editor (`-map_editor`); the stretch may come from the bitmap's aspect ratio or from the missing baked terrain. Next: owner learns the map tools and redraws provinces and regions in the wanted shapes; then the terrain bake; then countries are placed on `loc_####` names.
Rule learned: a deleted vanilla file reappears from the game folder, so removal means a **blank file of the same path** (`dev/tools/blank_deleted_vanilla.py`).
