#!/usr/bin/env python3
"""Propose a raw_material for every land location and write dev/data/resource_plan.csv.

Rules live in dev/data/resource_profiles.json (per area/province: goods by terrain class)
and dev/data/resource_overrides.csv (hand-placed lore sites). Nothing is written to the mod.
Usage: python dev/tools/plan_resources.py [repo_root]
"""
import csv, json, re, sys, collections
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None

root = sys.argv[1] if len(sys.argv) > 1 else '.'
MD = root + '/ard-feainn/in_game/map_data/'
DD = root + '/dev/data/'

# --- hierarchy -------------------------------------------------------------
tok = re.findall(r'[{}]|[^\s{}=]+|=', open(MD + 'definitions.txt').read())
def parse(i):
    items = []
    while i < len(tok):
        if tok[i] == '}': return items, i + 1
        k = tok[i]
        if i + 1 < len(tok) and tok[i + 1] == '=':
            if tok[i + 2] == '{':
                sub, i = parse(i + 3); items.append((k, sub))
            else: items.append((k, tok[i + 2])); i += 3
        else: items.append((k, None)); i += 1
    return items, i
tree, _ = parse(0)
loc_prov = {}
def walk(n, area):
    for k, v in n:
        if isinstance(v, list):
            if k.endswith('_province'):
                for a, b in v:
                    if b is None: loc_prov[a] = (area, k[:-9])
            else: walk(v, k if k.endswith('_area') else area)
walk(tree, None)

# --- templates -------------------------------------------------------------
tpl = {}
for n, b in re.findall(r'^(\S+) = \{(.*)\}', open(MD + 'location_templates.txt').read(), re.M):
    tpl[n] = dict(re.findall(r'(\w+) = (\S+)', b))

# --- colours / coast -------------------------------------------------------
cols = {}
for l in open(MD + 'named_locations/00_default.txt'):
    m = re.match(r'\s*(\S+)\s*=\s*"?([0-9a-fA-F]{6})', l)
    if m: cols[m.group(1)] = int(m.group(2), 16)
img = np.array(Image.open(MD + 'locations.png').convert('RGB'))   # uint8; row chunks keep memory low on the 16384x8192 map
sea_keys = np.array([c for n, c in cols.items() if 'ocean' in tpl.get(n, {}).get('topography', '')], dtype=np.int64)
coastal = set()
inv = {c: n for n, c in cols.items()}
def keys(rows):
    ch = rows.astype(np.int64); return (ch[..., 0] << 16) | (ch[..., 1] << 8) | ch[..., 2]
for y0 in range(0, img.shape[0], 512):
    key = keys(img[y0:y0 + 513]); is_sea = np.isin(key, sea_keys)
    for a, b, sa, sb in ((key[:, :-1], key[:, 1:], is_sea[:, :-1], is_sea[:, 1:]),
                         (key[:-1], key[1:], is_sea[:-1], is_sea[1:])):
        m = sb & ~sa
        for c in np.unique(a[m]): coastal.add(inv.get(int(c)))
        m = sa & ~sb
        for c in np.unique(b[m]): coastal.add(inv.get(int(c)))
coastal.discard(None)

# --- rules -----------------------------------------------------------------
prof = json.load(open(DD + 'resource_profiles.json'))
over = {}
for r in csv.DictReader(open(DD + 'resource_overrides.csv', encoding='utf-8')):
    over[r['location']] = (r['raw_material'], r['reason'])

def terrain(t):
    topo, veg = t.get('topography'), t.get('vegetation')
    if topo == 'mountains': return 'mtn'
    if veg in ('woods', 'forest', 'jungle'): return 'wood'
    if topo in ('hills', 'plateau'): return 'hill'
    return 'flat'

def valid(g, t):
    # location_potential of the goods (hand-copied; see check_resources.py)
    topo, veg, cl = t.get('topography'), t.get('vegetation'), t.get('climate')
    if g == 'lumber': return veg in ('woods', 'forest', 'jungle')
    if g in ('livestock', 'millet', 'wheat', 'wool', 'horses', 'olives'):
        if veg in ('jungle', 'forest', 'desert') or (g in ('livestock', 'horses') and veg == 'woods') or (g in ('wheat', 'olives', 'millet') and veg == 'desert'): return False
        if g == 'wheat' and topo not in ('flatland', 'plateau'): return False
        if g == 'olives' and cl not in ('mediterranean', 'cold_arid', 'cold_semi_arid', 'hot_semi_arid', 'subpolar'): return False
        return cl != 'arctic'
    if g == 'wine': return veg not in ('jungle', 'forest') and cl not in ('arctic', 'tropical', 'subtropical', 'arid')
    return True

rows = []
byprov = collections.defaultdict(list)
for n in sorted(tpl):
    t = tpl[n]
    if 'ocean' in t.get('topography', '') or 'wasteland' in t.get('topography', ''): continue
    if n not in loc_prov: continue
    area, prov = loc_prov[n]
    byprov[(area, prov)].append(n)
counter = collections.defaultdict(int)
for (area, prov), locs in sorted(byprov.items()):
    p = dict(prof.get('_default', {}))
    p.update(prof.get(area, {})); p.update(prof.get(prov, {}))
    ore, every = p.get('ore'), p.get('ore_every', 3)
    for idx, n in enumerate(locs):
        t = tpl[n]; cls = terrain(t); co = n in coastal
        pool = p.get('coast') if (co and cls in ('flat', 'hill', 'wood') and p.get('coast')) else p.get(cls) or p.get('flat') or ['wheat']
        k = (area, prov, 'coast' if pool is p.get('coast') else cls)
        g = pool[counter[k] % len(pool)]; counter[k] += 1
        if not valid(g, t):   # fall back to the next good in the pool that the terrain allows
            alt = [x for x in pool if valid(x, t)] or ['fur', 'wild_game']
            g = alt[0]
        reason = 'rule:%s%s' % (cls, '+coast' if pool is p.get('coast') else '')
        if ore and idx % every == every - 1:   # mountain province: every Nth location is a mine
            g = ore[(idx // every) % len(ore)]; reason = 'rule:ore'
        if n in over: g, reason = over[n][0], 'override:' + over[n][1]
        rows.append(dict(location=n, area=area, province=prov, topography=t.get('topography'),
                         vegetation=t.get('vegetation'), coastal='y' if co else '',
                         current=t.get('raw_material', ''), proposed=g, reason=reason))
with open(DD + 'resource_plan.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
c = collections.Counter(r['proposed'] for r in rows)
print(len(rows), 'locations'); print(', '.join('%s %d' % kv for kv in c.most_common()))
unk = [n for n in over if n not in tpl]
if unk: print('override names not in templates:', unk)
