#!/usr/bin/env python3
"""Apply dev/data/terrain_plan.csv (topography, vegetation, climate) to location_templates.txt.
Only the three fields of planned (passable) locations change; everything else is left as is."""
import csv, re
P = 'ard-feainn/in_game/map_data/location_templates.txt'
plan = {r['location']: r for r in csv.DictReader(open('dev/data/terrain_plan.csv'))}
s = open(P, encoding='utf-8', newline='').read()
done = set()
def fix(m):
    n = m.group(1)
    if n not in plan: return m.group(0)
    r = plan[n]; b = m.group(2)
    for k in ('topography', 'vegetation', 'climate'):
        b, c = re.subn(rf'\b{k} = \w+', f'{k} = {r[k]}', b)
        assert c == 1, (n, k)
    done.add(n)
    return f'{n} = {{{b}}}'
s = re.sub(r'^(\S+) = \{([^}]*)\}', fix, s, flags=re.M)
open(P, 'w', encoding='utf-8', newline='').write(s)
print('updated', len(done), 'of', len(plan), 'missing:', sorted(set(plan) - done))
