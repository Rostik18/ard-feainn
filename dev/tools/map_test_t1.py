#!/usr/bin/env python3
"""Map test T1: add one new location `af_test_loc` (12x12 px) inside vanilla Sevilla.

Run from the repo root:  python dev/tools/map_test_t1.py
Needs: pip install pillow numpy   (and `git lfs pull` so locations.png is real data)
Idempotent: refuses to run twice. Revert with: git checkout -- ard-feainn/in_game/map_data
"""
from pathlib import Path
from PIL import Image
import numpy as np

Image.MAX_IMAGE_PIXELS = None
D = Path("ard-feainn/in_game/map_data")
NEW = (0x12, 0x34, 0x56)          # colour of the new location
SEV = np.array([0xDD, 0x87, 0x42])  # vanilla sevilla colour

named = D / "named_locations/00_default.txt"
if "af_test_loc" in named.read_text(encoding="utf-8-sig"):
    raise SystemExit("already applied")

a = np.array(Image.open(D / "locations.png").convert("RGB"))
assert not (a == np.array(NEW)).all(axis=2).any(), "colour already in use"
m = (a == SEV).all(axis=2)
ys, xs = np.nonzero(m)
cx, cy = int(xs.mean()), int(ys.mean())
done = False
for dx in range(-30, 31, 3):
    for dy in range(-30, 31, 3):
        x, y = cx + dx, cy + dy
        if m[y - 6:y + 6, x - 6:x + 6].all():
            a[y - 6:y + 6, x - 6:x + 6] = NEW
            done = True
            break
    if done:
        break
assert done, "no free block inside sevilla"
Image.fromarray(a).save(D / "locations.png", optimize=False)

with open(named, "a", encoding="utf-8") as f:
    f.write("\naf_test_loc = 123456\n")
p = D / "definitions.txt"
t = p.read_text(encoding="utf-8")
old = "sevilla_province = { not_eligible_for_dynamic_country_name = yes sevilla "
assert old in t
p.write_text(t.replace(old, old + "af_test_loc ", 1), encoding="utf-8")
with open(D / "location_templates.txt", "a", encoding="utf-8") as f:
    f.write("\naf_test_loc = { topography = flatland vegetation = farmland climate = mediterranean religion = catholic culture = castilian raw_material = wheat}\n")
print("done: painted at", x, y)
