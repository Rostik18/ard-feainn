#!/usr/bin/env python3
"""Upscale rivers.png (palette image: indices 0..15 rivers, 255 land without river, 254 sea) to a larger size.

The engine wants 1-pixel rivers where every pixel has at most 2 orthogonal neighbours (junction pixels may have 3).
So the river is traced as a graph of 4-connected pixels, every edge is redrawn as a straight orthogonal run between
the scaled pixel centres, and the result is verified.
  python dev/tools/upscale_rivers.py SRC.png DST.png [target_w target_h]"""
import sys
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
src, dst = sys.argv[1], sys.argv[2]
TW = int(sys.argv[3]) if len(sys.argv) > 3 else 16384
TH = int(sys.argv[4]) if len(sys.argv) > 4 else 8192
im = Image.open(src); pal = im.getpalette(); r = np.array(im); H, W = r.shape
sx, sy = TW / W, TH / H
ys = np.arange(TH) * H // TH; xs = np.arange(TW) * W // TW
big = r[ys][:, xs].copy(); big[big < 250] = 255
yy, xx = np.nonzero(r < 250)
pts = {(int(x), int(y)): int(r[y, x]) for y, x in zip(yy, xx)}
C = lambda x, y: (min(int((x + .5) * sx), TW - 1), min(int((y + .5) * sy), TH - 1))
def draw(a, b, v):
    (x0, y0), (x1, y1) = a, b
    if y0 == y1: big[y0, min(x0, x1):max(x0, x1) + 1] = v
    elif x0 == x1: big[min(y0, y1):max(y0, y1) + 1, x0] = v
    else:                                            # diagonal link: one orthogonal elbow
        big[y0, min(x0, x1):max(x0, x1) + 1] = v; big[min(y0, y1):max(y0, y1) + 1, x1] = v
width = lambda v: v if v >= 3 else None
for (x, y), v in pts.items():
    for dx, dy in ((1, 0), (0, 1)):
        q = (x + dx, y + dy)
        if q in pts:
            w = pts[q]; val = v if v >= 3 else (w if w >= 3 else 4)
            draw(C(x, y), C(*q), val)
# diagonal-only links (no shared orthogonal neighbour) keep the river connected
for (x, y), v in pts.items():
    for dx, dy in ((1, 1), (-1, 1)):
        q = (x + dx, y + dy)
        if q in pts and (x + dx, y) not in pts and (x, y + dy) not in pts:
            w = pts[q]; draw(C(x, y), C(*q), v if v >= 3 else (w if w >= 3 else 4))
for (x, y), v in pts.items():                        # source / junction markers on top
    if v < 3: X, Y = C(x, y); big[Y, X] = v
m = big < 250; p = np.pad(m, 1); n4 = np.zeros(m.shape, np.uint8)
for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)): n4 += p[1 + dy:1 + dy + TH, 1 + dx:1 + dx + TW]
n4 *= m
bad = m & (n4 > 2)
bad_nonjunction = bad & (big >= 3)
print('river pixels', int(m.sum()), 'orthogonal neighbour histogram', np.bincount(n4[m]).tolist())
print('pixels with more than 2 neighbours:', int(bad.sum()), '(of which not on marker pixels:', int(bad_nonjunction.sum()), ')')
o = Image.fromarray(big, 'P'); o.putpalette(pal); o.save(dst)
print('saved', dst)
