#!/usr/bin/env python3
"""Inspect rivers.png (indexed PNG) and check it against the Jomini river rules.

Usage (repo root):  python dev/tools/inspect_rivers.py [path/to/rivers.png]
Default: ard-feainn/in_game/map_data/rivers.png      Needs: pip install pillow numpy

Rules (from tiger-lib, the Paradox script validator; verified for CK3/Vic3/Imperator, EU5 assumed):
  index 0 = river source (green), 1 = tributary (red), 2 = split (yellow),
  3..15 = river body, the value is the painted width (vanilla uses up to 11), 16+ ignored.
  Rivers are 1 pixel wide; neighbours count only horizontally and vertically.
  A source has exactly 1 river neighbour; tributary and split need at least 2.
  A normal pixel has at most 2 river neighbours.
The script prints the palette, how many pixels use each index, and the number of suspicious pixels.
Run it on the VANILLA rivers.png first to confirm that the same indexes are used in EU5.
"""
import sys
from collections import Counter
from pathlib import Path
import numpy as np
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
path = Path(sys.argv[1] if len(sys.argv) > 1 else "ard-feainn/in_game/map_data/rivers.png")
im = Image.open(path)
print(f"{path}: mode={im.mode} size={im.size}")
if im.mode != "P":
    print("ERROR: rivers.png must be an indexed (palette) PNG, mode P")
    sys.exit(1)
pal = im.getpalette() or []
a = np.array(im)
cnt = Counter(a.ravel().tolist())
print("index  RGB            pixels")
for idx in sorted(cnt):
    rgb = tuple(pal[idx * 3:idx * 3 + 3]) if idx * 3 + 2 < len(pal) else None
    print(f"{idx:5d}  {str(rgb):14s} {cnt[idx]}")

river = (a >= 3) & (a <= 15)
special = a <= 2
rv = river | special  # anything that is part of a river line
rv = (a <= 15)
def neigh(m):
    n = np.zeros(m.shape, dtype=np.uint8)
    n[1:, :] += m[:-1, :]; n[:-1, :] += m[1:, :]
    n[:, 1:] += m[:, :-1]; n[:, :-1] += m[:, 1:]
    return n
n = neigh(rv)
bad_src = int(((a == 0) & (n != 1)).sum())
bad_trib = int((((a == 1) | (a == 2)) & (n < 2)).sum())
bad_body = int((river & (n > 2)).sum())
print(f"sources without exactly 1 neighbour: {bad_src}")
print(f"tributary/split pixels with fewer than 2 neighbours: {bad_trib}")
print(f"body pixels with more than 2 neighbours: {bad_body}")
print("RESULT:", "OK" if bad_src + bad_trib + bad_body == 0 else "CHECK THE COUNTS ABOVE")
