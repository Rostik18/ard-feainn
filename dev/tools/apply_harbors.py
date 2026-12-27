#!/usr/bin/env python3
"""Write natural_harbor_suitability from dev/data/harbor_rules.csv into location_templates.txt."""
import csv, re
P = 'ard-feainn/in_game/map_data/location_templates.txt'
h = {r['location']: r['natural_harbor_suitability'] for r in csv.DictReader(open('dev/data/harbor_rules.csv'))}
s = open(P, encoding='utf-8', newline='').read(); done = set()
def fix(m):
    n, b = m.group(1), m.group(2)
    if n not in h: return m.group(0)
    if 'natural_harbor_suitability' in b: b = re.sub(r'natural_harbor_suitability = [\d.]+', 'natural_harbor_suitability = ' + h[n], b)
    else: b = b.rstrip() + ' natural_harbor_suitability = ' + h[n] + ' '
    done.add(n); return '%s = {%s}' % (n, b)
s = re.sub(r'^(\S+) = \{([^}]*)\}', fix, s, flags=re.M)
open(P, 'w', encoding='utf-8', newline='').write(s)
print('harbours', len(done), 'missing', sorted(set(h) - done))
