# M0 setup guide: get an empty mod loading

Status: first draft. Goal: the mod appears in the launcher, loads without new errors, and you can read the log.
Confidence tags: **Verified** (on the EU5 modding wiki) or **Check** (not confirmed; look at your own installation).

Related: [roadmap](00-roadmap.md), [doc 03](../design/03-mechanics.md) (technical foundation).

---

## 1. What you need

| Item | Notes |
|---|---|
| EU5 installed | Any store version; note the **game version** (Check in the launcher or main menu) |
| This repository on your computer | `git clone https://github.com/Rostik18/ard-feainn`; Git LFS installed (`git lfs install`) |
| A text editor | VS Code recommended, with **Paradox Highlight** (syntax highlighting for Paradox script; listed on the EU5 Modding wiki page) |
| Optional | Arcanum and other tools from the wiki's Modding page, later for the map |

---

## 2. Find the three folders

You will need to know these locations on your machine:

1. **Game folder.** In your game launcher/store, use "Browse local files". Inside it look for the `game` folder, which holds the
   vanilla `in_game`, `main_menu` and `loading_screen` data (Check). This is where you **read** vanilla files. Never edit them or commit them.
2. **User data folder.** The wiki gives the mod location as `Documents/Paradox Interactive/Europa Universalis V/mod` (**Verified**).
   The same `Europa Universalis V` folder holds the `logs` folder (**Verified**).
3. **The repository.** Wherever you cloned it, for example `~/projects/ard-feainn`.

---

## 3. Make the repository the mod

The game's mod folder must contain `.metadata/metadata.json` at the mod's root (**Verified**, doc 03). In our repository the mod
lives in the **`ard-feainn/`** subfolder, which already has `.metadata/metadata.json`. Everything else (`dev/`, README) is not part of the mod.
So the **`ard-feainn/` folder**, not the repository root, must appear inside the game's mod folder.

**Link `ard-feainn/` into the game's mod folder.** Create a directory link named `ard_feainn` inside the game's `mod` folder that points to
`<repository>/ard-feainn`.

- Windows (Command Prompt, run as a normal user): `mklink /J "%USERPROFILE%\Documents\Paradox Interactive\Europa Universalis V\mod\ard_feainn" "C:\path\to\ard-feainn\ard-feainn"`
- Linux or macOS: `ln -s /path/to/ard-feainn/ard-feainn "<user data folder>/mod/ard_feainn"`

Cloning the repository straight into the game's mod folder no longer works, because the repository root is not the mod root.

Rules:

- The folder inside `mod` may use any name; the mod's identity is `id` in `metadata.json` (`ard_feainn`).
- Do **not** add an extra `game` folder level (a common mistake in doc 03).
- Because the link points at `ard-feainn/`, the game never sees `dev/` or the README.

---

## 4. Check the mod files

Open `ard-feainn/.metadata/metadata.json`. It should look like this (fields **Verified**):

```
{
  "name": "Ard Feainn",
  "id": "ard_feainn",
  "version": "0.0.1",
  "supported_game_version": "*",
  "short_description": "A Witcher total conversion for Europa Universalis V, starting in the year 1000.",
  "tags": ["Total Conversion", "Fantasy"],
  "relationships": []
}
```

Also check that the folder skeleton exists inside `ard-feainn/`: `in_game/common`, `in_game/gfx`, `main_menu`, `loading_screen` (kept in Git with `.gitkeep`).
Misspelled folder names are silently ignored, so keep the exact names.

---

## 5. Launch and test

1. Start the game launcher.
2. Open the mod or playset management screen and look for **Ard Feainn** (Check where the launcher lists local mods).
3. Enable it in a playset and start the game. An empty mod should change nothing yet.
4. Quit the game and open **`logs/error.log`** in the user data folder.

**M0 is done when:** the mod appears in the launcher, the game starts with it enabled, and `error.log` shows no new errors that mention the mod.

---

## 6. Learn to read the log

- Write down a **baseline**: how many lines does `error.log` have with the mod off and with the mod on? Later errors are the difference.
- Each error tells you a file and line; fix the first error first, because later ones are often consequences.
- A mod that "does nothing" is usually a typo in a folder or file name (**Verified**, doc 03).

---

## 7. Generate reference data (the key tool)

**Verified on the EU5 modding wiki:**

- Add the Steam launch option **`-debug_mode`** (Steam, game Properties, Launch Options). It activates the console and in-game developer tools,
  and hotloads most mod file changes (a few files, such as `on_action`, are not covered).
- In the game, open the console with **`~`** while debug mode is active.
- Run **`script_docs`**: writes effects, triggers and scopes to `Documents\Paradox Interactive\Europa Universalis V\docs`.
- Run **`dump_data_types`**: writes to `Documents\Paradox Interactive\Europa Universalis V\logs\data_types`. The wiki calls it "the most reliable
  technical documentation you can get".
- With debug mode there is a button that opens `error.log` and shows its line count.
- Optional launch option `--ignore-disable-mods-on-crash`: after a crash during loading the game normally disables all mods next time; this keeps the playset.

These commands do not exist without debug mode, which is why they could not be found before. Keep the output folders **out of the repository**
(they derive from the game); use them locally to answer questions.

Steps:

1. Set `-debug_mode` and start the game with the mod enabled.
2. Press `~`, run `script_docs`, then `dump_data_types`.
3. Open the two output folders and note what is inside.
4. Send Claude a **listing of file names** from those folders (see the vanilla tree listing in section 11).

## 8. First tiny change (M1 preview)

Once M0 works, the smallest visible test is a new event file that shows a message at the start. Claude will provide the file; the
shape comes from doc 10 (`events/` folder, a namespace, one `country_event`, one option, a localization file). After you pull and
launch, the event should appear or an error will name the problem.

---

## 9. If something fails

| Symptom | Likely cause | What to do |
|---|---|---|
| Mod not listed | Link points at the repository root instead of `ard-feainn/`; missing `.metadata/metadata.json` | Check the path; no extra `game` folder |
| Game errors at start | JSON typo | Validate `metadata.json` |
| Mod listed but nothing happens | Expected for an empty mod; or misspelled folder | Compare names with doc 03 |
| Link not working | Wrong path | Use an absolute path; recreate the link |
| Errors mention missing files | We replaced vanilla paths | Not expected at M0; send the lines to Claude |

---

## 10. What to send back

After M0 or when stuck, copy into the chat:

1. Your **game version** and operating system.
2. The path style of your mod folder (without private details).
3. The first **20 lines** of `error.log` that mention the mod, or "no errors".
4. A listing of the **top-level folders** inside the game's `game` folder (names only).

Then we continue with the [reconnaissance checklist](02-recon-checklist.md).

---

## 11. Save name-only listings of the vanilla game (for Claude)

File and folder **names** let Claude find the right place without reading vanilla contents. In the game's `game` folder, create text files with names only,
for example:

- Windows PowerShell: `Get-ChildItem -Recurse -Name .\in_game | Out-File tree_in_game.txt` and the same for `main_menu`.
- Linux or macOS: `find in_game -type f | sort > tree_in_game.txt`.

Do the same for the output of `script_docs` and `dump_data_types`. Put the listings in `dev/docs/research/` (for example `vanilla-tree-in_game.txt`) and
commit them. They contain names only, no game content.
