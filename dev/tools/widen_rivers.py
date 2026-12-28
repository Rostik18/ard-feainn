#!/usr/bin/env python3
"""Make rivers wider and let them widen downstream.

River width is the palette index of each river pixel (vanilla: 4 narrow, 5, 11, 15 widest; 0/1/2 are markers).
The river is traced from its source marker; the width grows with the distance travelled from the source
(a proxy for water volume), side branches of a delta are one tier narrower than the main channel, and the
systems of the trunk rivers (Pontar, Yaruga) widen earlier and reach the widest tier.
  python dev/tools/widen_rivers.py SRC.png DST.png
Tune TIERS and TRUNKS below."""
import sys, re, collections
import numpy as np
from PIL import Image
from scipy import ndimage
Image.MAX_IMAGE_PIXELS = None
src, dst = sys.argv[1], sys.argv[2]
MD = 'ard-feainn/in_game/map_data'
# Vanilla palette (taken from the vanilla rivers.png, dev/data/vanilla_rivers_palette.json): the vanilla map only uses
# 4 = (0,200,255) narrow, 5 = (0,150,255), 11 = (0,0,100) and 15 = (24,206,0) widest (Danube mouth). We use the same four.
TIER_IDX = [4, 5, 11, 15]
NORMAL = [-1, 0.0, 0.30, 9.9]   # fraction of the river's length from the source at which the next tier starts (15 never reached)
TRUNK = [-1, 0.0, 0.08, 0.25]    # the trunk rivers widen earlier and reach the widest tier
TRUNKS = ['pontar_delta', 'yaruga_delta_sea_loc']   # a river system containing one of these delta locations is a trunk
im = Image.open(src); r = np.array(im); H, W = r.shape
import json; pal = json.load(open('dev/data/vanilla_rivers_palette.json'))
m = r < 250
names = {mm.group(1): mm.group(2) for mm in re.finditer(r'^\s*(\S+)\s*=\s*([0-9a-fA-F]{6})', open(f'{MD}/named_locations/00_default.txt').read(), re.M)}
loc = np.array(Image.open(f'{MD}/locations.png').convert('RGB'))
lab, k = ndimage.label(m, structure=np.ones((3, 3)))
trunk = set()
for name in TRUNKS:
    c = np.array([int(names[name][i:i + 2], 16) for i in (0, 2, 4)])
    ys, xs = np.nonzero((loc == c).all(axis=2)); cy, cx = ys.mean(), xs.mean()
    ry, rx = np.nonzero(m); j = np.argmin((ry - cy) ** 2 + (rx - cx) ** 2); trunk.add(int(lab[ry[j], rx[j]]))
print('trunk river systems:', sorted(trunk))
pts = [tuple(p) for p in np.argwhere(m)]; S = set(pts)
nbrs = lambda p: [q for q in ((p[0] + 1, p[1]), (p[0] - 1, p[1]), (p[0], p[1] + 1), (p[0], p[1] - 1)) if q in S]
sources = [tuple(p) for p in np.argwhere(r == 0)]
dist = {p: 0 for p in sources}; parent = {p: None for p in sources}; dq = collections.deque(sources)
while dq:
    p = dq.popleft()
    for q in nbrs(p):
        if q not in dist: dist[q] = dist[p] + 1; parent[q] = p; dq.append(q)
out = r.copy(); stats = collections.Counter()
for i in range(1, k + 1):
    comp = [p for p in pts if lab[p] == i]
    reach = [p for p in comp if p in dist]
    if not reach: print('system', i, 'has no source marker, left unchanged'); continue
    far = max(reach, key=dist.get); dmax = dist[far]
    main = set(); q = far
    while q is not None: main.add(q); q = parent[q]
    th = TRUNK if i in trunk else NORMAL
    for p in reach:
        if r[p] < 3: continue
        f = dist[p] / max(dmax, 1)
        t = max(n for n, lim in enumerate(th) if f >= lim)
        if p not in main: t = max(t - 1, 0)
        out[p] = TIER_IDX[t]; stats[(i in trunk, TIER_IDX[t])] += 1
print('widths (trunk?, index): pixels', dict(sorted(stats.items())))
o = Image.fromarray(out, 'P'); o.putpalette(pal); o.save(dst); print('saved', dst)
