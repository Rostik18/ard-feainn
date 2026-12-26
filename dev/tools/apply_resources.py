#!/usr/bin/env python3
"""Write the proposed raw_material from dev/data/resource_plan.csv into location_templates.txt.

Run plan_resources.py first. Only locations listed in the CSV are touched; sea and wasteland lines are left alone.
Usage: python dev/tools/apply_resources.py [repo_root]
"""
import csv, re, sys
root = sys.argv[1] if len(sys.argv) > 1 else '.'
path = root + '/ard-feainn/in_game/map_data/location_templates.txt'
plan = {r['location']: r['proposed'] for r in csv.DictReader(open(root + '/dev/data/resource_plan.csv', encoding='utf-8'))}
out, n = [], 0
for line in open(path, encoding='utf-8').read().split('\n'):
    m = re.match(r'^(\S+) = \{(.*)\}(\s*)$', line)
    if m and m.group(1) in plan:
        body = re.sub(r'raw_material = \S+', 'raw_material = ' + plan[m.group(1)], m.group(2))
        if 'raw_material' not in body: body = body.rstrip() + ' raw_material = ' + plan[m.group(1)] + ' '
        line = '%s = {%s}%s' % (m.group(1), body, m.group(3)); n += 1
    out.append(line)
open(path, 'w', encoding='utf-8').write('\n'.join(out))
print(n, 'templates updated')
