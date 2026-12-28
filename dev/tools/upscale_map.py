#!/usr/bin/env python3
"""Upscale the 7680x3840 map master to the 16384x8192 size the engine expects.

Why: EU5 computes borders, outlines and map labels from locations.png pixels in world units, and the vanilla
world is 16384 x 8192. A 7680 x 3840 png shows the colours right (UV sampling) but labels and outlines end
up 2.13 times too small and in the wrong place.

Writes (nothing in the mod is overwritten): <out>/locations.png, rivers.png, ports.csv, adjacencies.csv
  python dev/tools/upscale_map.py [mod_dir] [out_dir]
Colours are copied with nearest neighbour, so every location keeps its exact RGB colour.
Rivers are redrawn as 1-pixel wide lines between the scaled river pixels (palette indices are kept)."""
import sys, os, csv, shutil
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
mod = sys.argv[1] if len(sys.argv) > 1 else 'ard-feainn'
out = sys.argv[2] if len(sys.argv) > 2 else 'dev/map16k'
md = f'{mod}/in_game/map_data'
TW, TH = 16384, 8192
os.makedirs(out, exist_ok=True)
im = Image.open(f'{md}/locations.png').convert('RGB'); W, H = im.size
a = np.array(im)
xs = (np.arange(TW) * W // TW); ys = (np.arange(TH) * H // TH)
up = a[ys][:, xs]
# nearest neighbour only copies source pixels, so no colour can appear or disappear
Image.fromarray(up).save(f'{out}/locations.png', optimize=False, compress_level=6)
print('locations', W, H, '->', up.shape[1], up.shape[0])
sx, sy = TW / W, TH / H
# rivers: palette image; indices 0..15 are rivers, 254 land and 255 sea are background
rv = Image.open(f'{md}/rivers.png'); pal = rv.getpalette(); r = np.array(rv)
big = r[ys][:, xs].copy()          # background (255 land, 254 sea) by nearest neighbour
big[big < 250] = 255               # river pixels are redrawn below
def line(x0, y0, x1, y1, v):
    n = max(abs(x1 - x0), abs(y1 - y0), 1)
    t = np.linspace(0, 1, n + 1)
    big[np.round(y0 + (y1 - y0) * t).astype(int), np.round(x0 + (x1 - x0) * t).astype(int)] = v
yy, xx = np.nonzero(r < 250)
pts = {(int(x), int(y)): int(r[y, x]) for y, x in zip(yy, xx)}
C = lambda x, y: (int((x + .5) * sx), int((y + .5) * sy))
for (x, y), v in pts.items():
    X, Y = C(x, y); big[min(Y, TH - 1), min(X, TW - 1)] = v
    for dx, dy in ((1, 0), (0, 1), (1, 1), (-1, 1)):
        q = (x + dx, y + dy)
        if q in pts:
            X2, Y2 = C(*q); line(X, Y, X2, Y2, v)
for (x, y), v in pts.items():            # source and junction markers win over line pixels
    if True:
        X, Y = C(x, y); big[min(Y, TH - 1), min(X, TW - 1)] = v
o = Image.fromarray(big, 'P'); o.putpalette(pal); o.save(f'{out}/rivers.png')
print('rivers', len(pts), 'pixels ->', int((big < 250).sum()))
# ports.csv (LandProvince;SeaZone;x;y;) and adjacencies.csv (start_x;start_y;stop_x;stop_y)
with open(f'{md}/ports.csv') as f: lines = f.read().split('\n')
res = [lines[0]]
for l in lines[1:]:
    p = l.split(';')
    if len(p) >= 4 and p[2].isdigit(): p[2] = str(int((int(p[2]) + .5) * sx)); p[3] = str(int((int(p[3]) + .5) * sy))
    res.append(';'.join(p))
open(f'{out}/ports.csv', 'w').write('\n'.join(res))
with open(f'{md}/adjacencies.csv') as f: lines = f.read().split('\n')
res = [lines[0]]
for l in lines[1:]:
    p = l.split(';')
    if len(p) >= 8 and p[4].isdigit():
        for i, s in ((4, sx), (5, sy), (6, sx), (7, sy)): p[i] = str(int((int(p[i]) + .5) * s))
    res.append(';'.join(p))
open(f'{out}/adjacencies.csv', 'w').write('\n'.join(res))
print('csv done ->', out)
