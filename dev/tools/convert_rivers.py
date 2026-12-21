#!/usr/bin/env python3
"""Convert a drawn RGB(A) rivers image to the indexed PNG the game reads, re-deriving the
special pixels from the river topology so that they follow the vanilla conventions.

usage: convert_rivers.py in.png out.png

Input colours (only the BODY colour matters, specials are recomputed):
  five blues = widths (ordered by pixel count to 4,5,8,11,15; vanilla uses 4,5,11,15)
  green / red / yellow pixels are treated as plain body of the width of their neighbours
  white = land, pink (255,0,128) = sea
Output (indexed): 0 source, 1 tributary, 2 split, 3..15 width, 254 sea, 255 land.
Vanilla conventions (derived from the vanilla file, see docs):
  * 0 only at the upstream end of the MAIN stem of each river system (leaf ends of tributary arms stay plain)
  * 1 (tributary) = first pixel of the narrower upstream arm next to a junction pixel (3 neighbours)
  * 2 (split)     = first pixel of the second downstream arm next to a junction pixel
"""
import sys
from collections import deque
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

SRC, OUT = sys.argv[1], sys.argv[2]
im = np.array(Image.open(SRC).convert("RGB"))[:, :2700]
H, W, _ = im.shape
LAND, SEA = (255, 255, 255), (255, 0, 128)
BLUES = [(23, 200, 246), (22, 20, 106), (22, 155, 245), (52, 184, 216), (29, 168, 201)]
SPECIAL = [(55, 242, 44), (89, 226, 70), (251, 20, 17), (255, 252, 0), (97, 236, 82)]
flat = im.reshape(-1, 3).astype(int)
cnt = [int((flat == np.array(b)).all(1).sum()) for b in BLUES]
widths = [0] * 5
for rank, i in enumerate(sorted(range(5), key=lambda i: -cnt[i])):
    widths[i] = (4, 5, 8, 11, 15)[rank]
sea = (im == SEA).all(2)
land = (im == LAND).all(2)
cols = np.array(BLUES + SPECIAL, dtype=int)
wid_of = np.array(widths + [0] * len(SPECIAL))
rest = ~(sea | land)
d = ((flat[rest.ravel()][:, None, :] - cols[None]) ** 2).sum(2)
k = d.argmin(1)
W_ = np.zeros(H * W, dtype=np.int16)
W_[rest.ravel()] = wid_of[k] + 1000 * (k >= 5)          # +1000 marks a former special pixel
W_ = W_.reshape(H, W)
riv = W_ > 0
width = np.where(W_ >= 1000, 0, W_)

pts = [tuple(p) for p in np.argwhere(riv)]               # (y, x)
S = set(pts)
def nb(p):
    y, x = p
    return [q for q in ((y, x + 1), (y, x - 1), (y + 1, x), (y - 1, x)) if q in S]
adj = {p: nb(p) for p in pts}
# former specials take the width of their widest neighbour
for p in pts:
    if width[p] == 0:
        width[p] = max([width[q] for q in adj[p] if width[q] > 0] or [4])

near_sea = ndi.binary_dilation(sea, iterations=3)
res = np.full((H, W), 255, dtype=np.uint8)
res[sea] = 254
for p in pts: res[p] = width[p]
warn = []

seen = set()
for start in pts:
    if start in seen: continue
    comp = []; dq = deque([start]); seen.add(start)
    while dq:
        p = dq.popleft(); comp.append(p)
        for q in adj[p]:
            if q not in seen: seen.add(q); dq.append(q)
    cs = set(comp)
    leaves = [p for p in comp if len(adj[p]) == 1]
    outlets = [p for p in leaves if near_sea[p]]
    if not outlets:                                       # river that does not reach the sea: widest leaf
        outlets = [max(leaves, key=lambda p: width[p])] if leaves else [comp[0]]
        warn.append(f"component at x={comp[0][1]} y={comp[0][0]} ({len(comp)} px) does not reach the sea, outlet guessed at x={outlets[0][1]} y={outlets[0][0]}")
    dist = {p: 0 for p in outlets}; dq = deque(outlets)
    while dq:
        p = dq.popleft()
        for q in adj[p]:
            if q not in dist: dist[q] = dist[p] + 1; dq.append(q)
    # upstream size of every pixel (pixels reachable going up, i.e. larger dist, counted once)
    order = sorted(comp, key=lambda p: -dist[p]); size = {p: 1 for p in comp}
    for p in order:
        par = [q for q in adj[p] if dist[q] < dist[p]]
        if par: size[par[0]] += size[p]
    special = {}
    for m in comp:
        if len(adj[m]) != 3: continue
        par = [q for q in adj[m] if dist[q] < dist[m]]
        chi = [q for q in adj[m] if dist[q] > dist[m]]
        if len(par) == 1 and len(chi) == 2:
            trib = min(chi, key=lambda q: (width[q], size[q]))   # narrower, then smaller, arm
            special[trib] = 1
        elif len(par) == 2 and len(chi) == 1:
            sp = min(par, key=lambda q: (width[q], -dist[q]))
            special[sp] = 2
        else:
            warn.append(f"junction at x={m[1]} y={m[0]} has an unusual shape, left without special pixel")
    for p, v in special.items():
        if len(adj[p]) != 2: warn.append(f"special {v} at x={p[1]} y={p[0]} has {len(adj[p])} neighbours")
        res[p] = v
    tribs = {p for p, v in special.items() if v == 1}
    for o in outlets:                                      # walk up the main stem, mark the source
        p = o; prev = None
        while True:
            ch = [q for q in adj[p] if dist[q] > dist[p] and q not in tribs]
            if not ch: break
            p = max(ch, key=lambda q: (width[q], size[q]))
        if len(adj[p]) == 1 and p not in outlets and res[p] > 15:
            pass
        if len(adj[p]) == 1 and p != o: res[p] = 0

img = Image.fromarray(res, "P")
pal = [0] * 768
def setc(i, c): pal[3*i:3*i+3] = c
setc(0, (0, 255, 0)); setc(1, (255, 0, 0)); setc(2, (255, 252, 0))
for b, w in zip(BLUES, widths): setc(w, b)
setc(254, SEA); setc(255, LAND)
img.putpalette(pal); img.save(OUT)
u, c = np.unique(res, return_counts=True)
print("saved", OUT, (W, H)); print("counts", dict(zip(map(int, u), map(int, c))))
print("widths", dict(zip(BLUES, widths)))
for w in warn[:40]: print("WARN", w)
print(len(warn), "warnings")
