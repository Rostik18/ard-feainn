#!/usr/bin/env python3
"""Recreate every deleted vanilla file as a BLANK file with the same name.

Why: the game loads vanilla files from its own install folder too. A mod only hides a vanilla
file by providing a file with the SAME PATH. Deleting the file from the mod folder therefore
brings the vanilla version back. A blank file with the same path overrides it with nothing.

Run from the repo root:  python dev/tools/blank_deleted_vanilla.py [base_commit]
base_commit defaults to e87a0a0 (the owner's import of the vanilla definition files).
Only .txt files under ard-feainn/in_game|main_menu are blanked; run `git status` afterwards.
"""
import subprocess, sys
from pathlib import Path

base = sys.argv[1] if len(sys.argv) > 1 else "e87a0a0"
out = subprocess.run(["git", "diff", "--name-status", "--diff-filter=D", base, "HEAD", "--", "ard-feainn/in_game", "ard-feainn/main_menu"],
                     capture_output=True, text=True, check=True).stdout
n = 0
for line in out.splitlines():
    _, path = line.split("\t", 1)
    p = Path(path)
    if p.suffix != ".txt" or p.name == "readme.txt" or p.exists():
        continue
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("# Ard Feainn: intentionally blank. Overrides the vanilla file of the same path.\n", encoding="utf-8")
    n += 1
print("blanked", n, "files")
