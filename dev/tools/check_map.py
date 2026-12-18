#!/usr/bin/env python3
"""Check an EU5 map folder before starting the game.

Usage (repo root):  python dev/tools/check_map.py [map_data_dir]
Default dir: ard-feainn/in_game/map_data      Needs: pip install pillow numpy

Checks
 1. locations.png: RGB, 8 bit, no alpha, size 16384x8192 (warns if the ratio is not 2:1)
 2. every colour in the image has a name in named_locations (hex = RRGGBB) and vice versa
 3. every named location is in exactly one *_province block in definitions.txt (and vice versa)
 4. every named location has a line in location_templates.txt
 5. default.map lists: sea_zones, lakes, impassable_mountains, non_ownable only name known locations
 6. ports.csv and adjacencies.csv name known locations
Exit code 1 if any ERROR was found.
"""
import re, sys
from pathlib import Path
import numpy as np
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
D = Path(sys.argv[1] if len(sys.argv) > 1 else "ard-feainn/in_game/map_data")
errors, warns = [], []
err = errors.append
warn = warns.append

def text(p):
    return p.read_text(encoding="utf-8-sig", errors="replace")

def strip(t):
    return re.sub(r"#[^\n]*", "", t)

# 1 image
img = Image.open(D / "locations.png")
if img.mode != "RGB":
    err(f"locations.png mode is {img.mode}, must be RGB (8 bit, no alpha)")
w, h = img.size
if (w, h) != (16384, 8192):
    (warn if w == 2 * h else err)(f"locations.png is {w}x{h}, standard is 16384x8192" + ("" if w == 2 * h else " and the ratio is not 2:1 (the map will look stretched)"))
a = np.array(img.convert("RGB"))
packed = (a[..., 0].astype(np.uint32) << 16) | (a[..., 1].astype(np.uint32) << 8) | a[..., 2].astype(np.uint32)
cols, counts = np.unique(packed, return_counts=True)
img_cols = {int(c): int(n) for c, n in zip(cols, counts)}

# 2 named locations
named = {}
for f in sorted((D / "named_locations").glob("*.txt")):
    for m in re.finditer(r"^\s*([A-Za-z0-9_]+)\s*=\s*([0-9a-fA-F]{6})\b", strip(text(f)), re.M):
        name, col = m.group(1), int(m.group(2), 16)
        if name in named:
            err(f"duplicate location name {name}")
        named[name] = col
by_col = {}
for n, c in named.items():
    if c in by_col:
        err(f"colour {c:06x} used by both {by_col[c]} and {n}")
    by_col[c] = n
for c, n in img_cols.items():
    if c not in by_col:
        err(f"colour {c:06x} ({n} px) in the image has no name in named_locations")
for n, c in named.items():
    if c not in img_cols:
        warn(f"{n} ({c:06x}) is named but has no pixels in the image")
small = [by_col[c] for c, n in img_cols.items() if c in by_col and n < 16]
if small:
    warn(f"{len(small)} locations have fewer than 16 pixels, e.g. {small[:5]}")

# default.map groups (sea, lakes, impassable) need no province
dm = strip(text(D / "default.map"))
exempt = set()
for key in ("sea_zones", "lakes", "impassable_mountains"):
    m = re.search(key + r"\s*=\s*\{([^}]*)\}", dm)
    exempt |= set(re.findall(r"[A-Za-z0-9_]+", m.group(1))) if m else set()

# 3 definitions
defs = strip(text(D / "definitions.txt"))
in_prov = {}
for m in re.finditer(r"([A-Za-z0-9_]+_province|province_[0-9]+)\s*=\s*\{([^{}]*)\}", defs):
    prov, body = m.group(1), m.group(2)
    for tok in re.findall(r"[A-Za-z0-9_]+", body):
        if tok in ("not_eligible_for_dynamic_country_name", "yes", "no"):
            continue
        if tok in in_prov and in_prov[tok] != prov:
            err(f"{tok} is in two provinces: {in_prov[tok]} and {prov}")
        in_prov[tok] = prov
for n in named:
    if n not in in_prov and n not in exempt:
        err(f"{n} is not in any province in definitions.txt")
for n in in_prov:
    if n not in named:
        err(f"definitions.txt names {n} which is not in named_locations")

# 4 templates
tpl = set(re.findall(r"^\s*([A-Za-z0-9_]+)\s*=\s*\{", strip(text(D / "location_templates.txt")), re.M))
for n in named:
    if n not in tpl:
        err(f"{n} has no location_templates line")

# 5 default.map
for key in ("sea_zones", "lakes", "impassable_mountains", "non_ownable"):
    m = re.search(key + r"\s*=\s*\{([^}]*)\}", dm)
    for tok in (re.findall(r"[A-Za-z0-9_]+", m.group(1)) if m else []):
        if tok not in named:
            err(f"default.map {key} names unknown location {tok}")

# 6 ports and adjacencies
for fn, cols_ in (("ports.csv", (0, 1)), ("adjacencies.csv", (0, 1, 3))):
    p = D / fn
    if p.exists():
        for i, line in enumerate(text(p).splitlines()[1:], 2):
            f = line.split(";")
            for c in cols_:
                if c < len(f) and f[c] and f[c] != "-1" and f[c] not in named:
                    err(f"{fn} line {i}: unknown location {f[c]}")

print(f"{len(named)} named locations, {len(img_cols)} colours in the image, {len(set(in_prov.values()))} provinces")
for w_ in warns:
    print("WARNING:", w_)
for e in errors[:200]:
    print("ERROR:", e)
if len(errors) > 200:
    print(f"... and {len(errors) - 200} more errors")
print("RESULT:", "FAIL" if errors else "OK")
sys.exit(1 if errors else 0)
