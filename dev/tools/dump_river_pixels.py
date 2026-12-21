#!/usr/bin/env python3
"""Print index grids around special river pixels. Works on the huge vanilla rivers.png.
usage: dump_river_pixels.py rivers.png [count_per_kind=6] [radius=5]  > dump.txt"""
import sys
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
a = np.array(Image.open(sys.argv[1]))
n = int(sys.argv[2]) if len(sys.argv) > 2 else 6
r = int(sys.argv[3]) if len(sys.argv) > 3 else 5
H, W = a.shape
for idx, name in ((1, "tributary"), (2, "split"), (0, "source")):
    ys, xs = np.nonzero(a == idx)
    pick = np.linspace(0, len(xs) - 1, n).astype(int)
    for i in pick:
        x, y = int(xs[i]), int(ys[i])
        if x < r or y < r or x >= W - r or y >= H - r: continue
        print(f"{name} at x={x} y={y}")
        for yy in range(y - r, y + r + 1):
            print(" ".join("." if a[yy, xx] >= 254 else f"{a[yy, xx]:2d}"[-2:].strip().rjust(2) for xx in range(x - r, x + r + 1)))
        print()
