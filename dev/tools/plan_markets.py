#!/usr/bin/env python3
"""Assign every passable land location to the nearest market centre (doc 17).
Distance: Euclidean (x1.5 for a centre outside the location's own area) between location centroids on locations.png; Skellige is forced to Kaer Trolde.
Output: dev/data/market_plan.csv. The mod (03_markets.txt) is not changed."""
import csv, re, collections
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
MD = 'ard-feainn/in_game/map_data/'
CENTRES = ['Pont_Vanis', 'hengfors', 'ard_carraigh', 'novigrad_loc', 'vizima_loc', 'vengerberg_loc', 'kaer_trolde',
           'cidaris', 'cintra_loc', 'beauclair', 'metinna', 'maecht', 'nilfgaard']
HOME = {'Pont_Vanis': 'kovir_area', 'hengfors': 'hengfors_league_area', 'ard_carraigh': 'kaedwen_area',
        'novigrad_loc': 'redania_area', 'vizima_loc': 'temeria_area', 'vengerberg_loc': 'aedirn_area',
        'kaer_trolde': 'coast_kingdoms_area', 'cidaris': 'coast_kingdoms_area', 'cintra_loc': 'cintra_area',
        'beauclair': 'gorgon_area', 'metinna': 'yelena_area', 'maecht': 'maecht_area', 'nilfgaard': 'nilfgaard_area'}
FOREIGN = 1.5   # distance penalty for a centre outside the location's own area (areas without a centre use plain distance)
FORCE = {'east_skellige': 'kaer_trolde', 'west_skellige': 'kaer_trolde'}
cols = {}
for l in open(MD + 'named_locations/00_default.txt'):
    m = re.match(r'\s*(\S+)\s*=\s*"?([0-9a-fA-F]{6})', l)
    if m: cols[m.group(1)] = int(m.group(2), 16)
a = np.array(Image.open(MD + 'locations.png').convert('RGB'))   # uint8; processed in row chunks (16384x8192 does not fit int64)
inv = {v: n for n, v in cols.items()}
acc = {}
for y0 in range(0, a.shape[0], 256):
    ch = a[y0:y0 + 256].astype(np.int64); k = (ch[..., 0] << 16) | (ch[..., 1] << 8) | ch[..., 2]
    yy, xx = np.indices(k.shape); yy += y0
    u, ix = np.unique(k, return_inverse=True); ix = ix.ravel()
    cnt = np.bincount(ix); sx = np.bincount(ix, xx.ravel()); sy = np.bincount(ix, yy.ravel())
    for c, n_, x_, y_ in zip(u.tolist(), cnt, sx, sy):
        if c in inv:
            t = acc.setdefault(inv[c], [0, 0.0, 0.0]); t[0] += n_; t[1] += x_; t[2] += y_
cen = {n: (t[1] / t[0], t[2] / t[0]) for n, t in acc.items()}
plan = list(csv.DictReader(open('dev/data/terrain_plan.csv')))
assert all(c in cen for c in CENTRES)
out = []
for r in plan:
    n = r['location']; x, y = cen[n]
    d = {c: np.hypot(x - cen[c][0], y - cen[c][1]) for c in CENTRES}
    w = {c: d[c] * (1 if HOME[c] == r['area'] else FOREIGN) for c in CENTRES}
    best = FORCE.get(r['province']) or min(w, key=w.get)
    out.append(dict(location=n, area=r['area'], province=r['province'], market=best, dist=round(d[best])))
with open('dev/data/market_plan.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
cnt = collections.Counter(o['market'] for o in out)
for c in CENTRES:
    ar = collections.Counter(o['area'][:-5] for o in out if o['market'] == c)
    print(f'{c:15s} {cnt[c]:3d}  ', dict(ar.most_common(4)))
far = sorted(out, key=lambda o: -o['dist'])[:6]; print('farthest:', [(o['location'], o['market'], o['dist']) for o in far])
