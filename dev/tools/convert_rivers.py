#!/usr/bin/env python3
"""Convert a drawn RGB(A) rivers image to the indexed PNG the game reads.

usage: convert_rivers.py in.png out.png [width_w3,w4,...]   (default: blues ordered by pixel count, most common = 3)
Colour classes (nearest colour wins, so stray antialias colours are snapped):
  sources green (55,242,44) / light green (89,226,70) -> index 0
  tributary red -> 1, split yellow -> 2, five blues -> 3.. (width)
  sea pink -> 254, land white -> 255 (as in the vanilla file; 16 and 17 were read as river by EU5)
Crops to 2700 px wide (size of locations.png) if the image is 2701 wide.
"""
import sys
import numpy as np
from PIL import Image

SRC, OUT = sys.argv[1], sys.argv[2]
im = np.array(Image.open(SRC).convert("RGB"))[:, :2700]
H, W, _ = im.shape
LAND, SEA = (255, 255, 255), (255, 0, 128)
SPEC = {(55, 242, 44): 0, (89, 226, 70): 0, (251, 20, 17): 1, (255, 252, 0): 2}
BLUES = [(23, 200, 246), (22, 20, 106), (22, 155, 245), (52, 184, 216), (29, 168, 201)]
if len(sys.argv) > 3:  # explicit order of BLUE colours index 0..4 -> given widths
    widths = [int(x) for x in sys.argv[3].split(",")]
else:
    flat = im.reshape(-1, 3)
    cnt = [int((flat == np.array(b)).all(1).sum()) for b in BLUES]
    order = sorted(range(5), key=lambda i: -cnt[i])
    widths = [0] * 5
    for rank, i in enumerate(order):   # vanilla uses only 4, 5, 11, 15
        widths[i] = (4, 5, 8, 11, 15)[rank]
pal = {**SPEC, **{b: w for b, w in zip(BLUES, widths)}}
keys = list(pal)
kc = np.array(keys, dtype=int)
flat = im.reshape(-1, 3).astype(int)
out = np.full(H * W, 255, dtype=np.uint8)
sea = (flat == SEA).all(1)
land = (flat == LAND).all(1)
out[sea] = 254
rest = ~(sea | land)
d = ((flat[rest][:, None, :] - kc[None]) ** 2).sum(2)
out[rest] = np.array([pal[k] for k in keys], dtype=np.uint8)[d.argmin(1)]
out = out.reshape(H, W)
# fix diagonal-only links with a pixel of the same index
riv = out < 16
fixed = 0
for y, x in zip(*np.nonzero(riv[:-1])):
    for dx in (1, -1):
        x2 = x + dx
        if 0 <= x2 < W and riv[y + 1, x2] and not riv[y, x2] and not riv[y + 1, x]:
            out[y, x2] = out[y, x]; riv[y, x2] = True; fixed += 1
img = Image.fromarray(out, "P")
p = [0] * 768
def setc(i, c): p[3*i:3*i+3] = c
setc(0, (55, 242, 44)); setc(1, (251, 20, 17)); setc(2, (255, 252, 0))
for b, w in zip(BLUES, widths): setc(w, b)
setc(254, SEA); setc(255, LAND)
img.putpalette(p)
img.save(OUT)
print("saved", OUT, (W, H), "river px", int((out < 16).sum()), "diag fixed", fixed)
print("blue widths", dict(zip(BLUES, widths)))
print("counts", {int(i): int(c) for i, c in zip(*np.unique(out, return_counts=True))})
