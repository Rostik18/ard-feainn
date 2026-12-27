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
a = np.array(Image.open(MD + 'locations.png').convert('RGB')).astype(np.int64)
k = (a[..., 0] << 16) | (a[..., 1] << 8) | a[..., 2]
inv = {v: n for n, v in cols.items()}
ys, xs = np.indices(k.shape)
order = np.argsort(k.ravel(), kind='stable'); ks = k.ravel()[order]
u, st = np.unique(ks, return_index=True); en = list(st[1:]) + [len(ks)]
cen = {}
for c, s, e in zip(u.tolist(), st, en):
    n = inv.get(c)
    if n: idx = order[s:e]; cen[n] = (xs.ravel()[idx].mean(), ys.ravel()[idx].mean())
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
