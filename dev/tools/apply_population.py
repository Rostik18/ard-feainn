#!/usr/bin/env python3
"""Write dev/data/population_plan.csv into main_menu/setup/1000/06_pops.txt (used by setup/1000 too).
NOT run by default; use --write. Culture/religion stay placeholders until the culture pass (doc 05)."""
import csv, sys
OUT = 'ard-feainn/main_menu/setup/1000/06_pops.txt'
CUL, REL = 'custom_culture', 'catholic'
rows = list(csv.DictReader(open('dev/data/population_plan.csv')))
lines = ['locations = {']
for r in sorted(rows, key=lambda r: r['location']):
    lines.append(f"\t{r['location']} = {{")
    for t in ('nobles', 'clergy', 'burghers', 'peasants'):
        s = float(r[t])
        if s >= 0.001:
            lines.append(f"\t\tdefine_pop = {{ culture = {CUL} religion = {REL} type = {t} size = {s:g} }}")
    lines.append('\t}')
lines.append('}')
txt = '\n'.join(lines) + '\n'
if '--write' in sys.argv: open(OUT, 'w').write(txt); print('written', OUT)
else: print(f'dry run: {len(rows)} locations, {len(lines)} lines (use --write)')
