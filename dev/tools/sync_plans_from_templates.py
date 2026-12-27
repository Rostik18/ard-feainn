#!/usr/bin/env python3
"""The owner edits location_templates.txt by hand. This brings the dev plans back in line with the templates:
- terrain_plan.csv: rows for passable locations only (adds new ones, drops wasteland, takes terrain/climate from the template);
- resource_overrides.csv: an override wherever the template resource differs from resource_plan.csv.
Run, then plan_resources.py (it must reproduce the templates), plan_population.py, plan_markets.py."""
import csv, re
MD = 'ard-feainn/in_game/map_data/'
T = {}
for n, b in re.findall(r'^(\S+) = \{(.*)\}', open(MD + 'location_templates.txt', encoding='utf-8').read(), re.M):
    T[n] = dict(re.findall(r'(\w+) = (\S+)', b))
# hierarchy
area = prov = None; hier = {}
for l in open(MD + 'definitions.txt', encoding='utf-8'):
    s = l.strip()
    m = re.match(r'(\w+_area) = \{', s)
    if m: area = m.group(1); continue
    m = re.match(r'(\w+)_province = \{', s)
    if m: prov = m.group(1); continue
    if re.fullmatch(r'[A-Za-z0-9_]+', s) and area and prov: hier[s] = (area, prov)
ports = {l.split(';')[0] for l in open(MD + 'ports.csv', encoding='utf-8')}
passable = lambda t: t.get('topography') and 'wasteland' not in t['topography'] and 'ocean' not in t['topography'] and t['topography'] not in ('lakes', 'inland_sea', 'deep_ocean', 'ocean', 'narrow_strait') and t['topography'] != '?'
rows = list(csv.DictReader(open('dev/data/terrain_plan.csv'))); fields = list(rows[0]); by = {r['location']: r for r in rows}
out = []; added = []; dropped = []
for r in rows:
    t = T.get(r['location'])
    if not t or not passable(t): dropped.append(r['location']); continue
    for k in ('topography', 'vegetation', 'climate'):
        if t.get(k) and t[k] != r[k]: r[k] = t[k]; r['basis'] = (r['basis'] + '; owner template').strip('; ')
    out.append(r)
for n, t in T.items():
    if n in by or not passable(t) or n not in hier: continue
    a, p = hier[n]
    out.append({**{k: '' for k in fields}, 'location': n, 'area': a, 'province': p[:-0] if False else p, 'coastal': 'x' if n in ports else '', 'topography': t['topography'], 'vegetation': t['vegetation'], 'climate': t['climate'], 'basis': 'owner template (new location)'}); added.append(n)
with open('dev/data/terrain_plan.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(out)
plan = {r['location']: r for r in csv.DictReader(open('dev/data/resource_plan.csv'))}
P = 'dev/data/resource_overrides.csv'
ov = {r['location']: r for r in csv.DictReader(open(P, encoding='utf-8'))}
changed = []
for r in out:
    n = r['location']; cur = T[n].get('raw_material', '')
    if cur and (n not in plan or plan[n]['proposed'] != cur):
        ov[n] = dict(location=n, raw_material=cur, reason='owner edit of the template'); changed.append(n)
with open(P, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=['location', 'raw_material', 'reason']); w.writeheader(); w.writerows(ov.values())
print('added', added); print('dropped', dropped); print('resource overrides from templates', len(changed), changed)
