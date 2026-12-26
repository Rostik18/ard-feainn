#!/usr/bin/env python3
"""Propose topography, vegetation and climate for every passable land location -> dev/data/terrain_plan.csv.

Inputs: dev/data/terrain_profiles.json (area/province defaults), dev/data/terrain_overrides.csv (hand rules),
dev/data/ref_map_features.csv (ink/teal fractions measured on the reference map aligned to locations.png).
Impassable (wasteland) locations and seas are never touched. Nothing is written to the mod.
Usage: python dev/tools/plan_terrain.py [repo_root]
"""
import csv, json, re, sys, collections
root = sys.argv[1] if len(sys.argv) > 1 else '.'
src = open(root + '/dev/tools/plan_resources.py').read().split('# --- colours')[0].replace(
    "sys.argv[1] if len(sys.argv) > 1 else '.'", "root")
exec(src)  # gives MD, DD, loc_prov, tpl

# coast set: reuse resource plan (column 'coastal')
coastal = {r['location'] for r in csv.DictReader(open(DD + 'resource_plan.csv', encoding='utf-8')) if r['coastal']}
feat = {r['location']: r for r in csv.DictReader(open(DD + 'ref_map_features.csv'))}
prof = json.load(open(DD + 'terrain_profiles.json'))
over = {r['location']: r for r in csv.DictReader(open(DD + 'terrain_overrides.csv', encoding='utf-8'))}

def has(n, *w): return any(x in n.lower() for x in w)

rows = []
for n in sorted(tpl):
    t = tpl[n]
    if 'ocean' in t.get('topography', '') or 'wasteland' in t.get('topography', ''): continue
    if n not in loc_prov: continue
    area, prov = loc_prov[n]
    p = dict(prof['_default']); p.update(prof.get(area, {})); p.update(prof.get(prov, {}))
    co = n in coastal
    topo, veg, clim, basis = 'flatland', p['vegetation'], p['climate'], ['profile']
    if co and p.get('coast_climate'): clim = p['coast_climate']
    f = feat.get(n, {})
    dark, teal = float(f.get('dark', 0) or 0), float(f.get('teal', 0) or 0)
    review = ''
    # reference map
    if dark >= 0.30: topo, veg, basis = 'hills', 'sparse', basis + ['ref:dark %.2f' % dark]
    if teal >= 0.15: review = 'y'; basis.append('ref:teal %.2f (marsh or lake?)' % teal)
    # names
    if has(n, 'forest', 'woods') or n.lower().endswith('_wild'): veg = 'forest'; basis.append('name:forest')
    if has(n, 'hills', 'highlands') or has(n, 'source'): topo = 'hills'; basis.append('name:hills')
    if has(n, 'marsh', 'swamp'): topo = 'wetlands'; basis.append('name:marsh')
    if has(n, 'steppe', '_fields', '_field', '_flat', 'valley', 'plain') and 'hills' not in n: topo = 'flatland'; basis.append('name:plain')
    if has(n, '_pass'): topo = 'hills'; veg = 'sparse'; basis.append('name:pass')
    if has(n, 'foothills'): topo = 'flatland'; basis.append('name:foothills (owner: plains)')
    if veg == 'farmland' and (topo != 'flatland' or clim in ('subpolar', 'arctic')): veg = 'grasslands'
    if clim in ('subpolar', 'arctic') and veg == 'grasslands': veg = 'sparse'
    if n in over:
        o = over[n]
        topo = o['topography'] or topo; veg = o['vegetation'] or veg; clim = o['climate'] or clim
        basis = ['override:' + o['reason']]; review = ''
    rows.append(dict(location=n, area=area, province=prov, coastal='y' if co else '',
                     cur_topography=t.get('topography'), cur_vegetation=t.get('vegetation'), cur_climate=t.get('climate'),
                     topography=topo, vegetation=veg, climate=clim, basis='; '.join(basis), review=review))
with open(DD + 'terrain_plan.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
for k in ('topography', 'vegetation', 'climate'):
    print(k, dict(collections.Counter(r[k] for r in rows).most_common()))
print('review flags:', sum(1 for r in rows if r['review']), ' changed:', sum(1 for r in rows if (r['topography'], r['vegetation'], r['climate']) != (r['cur_topography'], r['cur_vegetation'], r['cur_climate'])), 'of', len(rows))
