#!/usr/bin/env python3
"""Split locations into two halves (PCA median cut) on locations.png and register the new half everywhere.
Usage: python dev/tools/split_locations.py   (edit SPLITS)
Writes locations.png in place (LFS file: the owner commits it), named_locations, definitions, templates, yml.
Then run gen_locators.py, check_map.py."""
import re, sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
Image.MAX_IMAGE_PIXELS = None
SPLITS = {  # parent -> new half (already applied splits are listed in dev/docs/design/14: Rakverelin, Velhad_north, velhad_source, velhad_valley)
    'mahakam_mountains_loc_02': 'golden_flow',
    'mahakam_mountains_01': 'davors_depths',
}
DISPLAY = {'golden_flow': 'Golden Flow', 'davors_depths': "Davor's Depths"}
MD = 'ard-feainn/in_game/map_data/'
img = np.array(Image.open(MD + 'locations.png').convert('RGB'))
key = (img[..., 0].astype(np.int64) << 16) | (img[..., 1].astype(np.int64) << 8) | img[..., 2]
nl = open(MD + 'named_locations/00_default.txt', encoding='utf-8-sig').read()
cols = {n: int(c, 16) for n, c in re.findall(r'^(\S+) = ([0-9a-f]{6})', nl, re.M)}
used = set(cols.values()) | set(np.unique(key).tolist())
def fresh(seed):
    c = seed
    while c in used: c = (c * 1103515245 + 12345) & 0xFFFFFF
    used.add(c); return c
for parent, new in SPLITS.items():
    m = key == cols[parent]
    ys, xs = np.nonzero(m); pts = np.stack([xs, ys], 1).astype(float)
    ctr = pts.mean(0); u, s, vt = np.linalg.svd(pts - ctr, full_matrices=False)
    proj = (pts - ctr) @ vt[0]; half = proj > np.median(proj)
    lab = np.zeros(m.shape, np.int8); lab[ys[half], xs[half]] = 2; lab[ys[~half], xs[~half]] = 1
    # make both halves connected: small fragments go to the other half
    for h in (1, 2):
        cc, n = ndi.label(lab == h)
        if n > 1:
            sizes = ndi.sum(lab == h, cc, range(1, n + 1)); keep = 1 + int(np.argmax(sizes))
            lab[(cc > 0) & (cc != keep)] = 3 - h
    c_new = fresh(cols[parent] ^ 0x0F0F0F)
    key[lab == 2] = c_new
    cols[new] = c_new
    print(parent, 'px', int(m.sum()), '->', int((lab == 1).sum()), '+', int((lab == 2).sum()), 'new colour %06x' % c_new)
out = np.stack([(key >> 16) & 255, (key >> 8) & 255, key & 255], -1).astype(np.uint8)
Image.fromarray(out).save(MD + 'locations.png')
# named_locations: after the parent
txt = open(MD + 'named_locations/00_default.txt', encoding='utf-8', newline='').read()
for parent, new in SPLITS.items():
    line = re.search(r'^%s = [0-9a-f]{6}(\r?\n|$)' % re.escape(parent), txt, re.M)
    nlc = '' if line.group(1) else '\n'
    txt = txt[:line.end()] + nlc + '%s = %06x\n' % (new, cols[new]) + txt[line.end():]
open(MD + 'named_locations/00_default.txt', 'w', encoding='utf-8', newline='').write(txt)
# definitions: after the parent line
d = open(MD + 'definitions.txt', encoding='utf-8', newline='').read()
for parent, new in SPLITS.items():
    mm = re.search(r'^(\s*)%s\r?\n' % re.escape(parent), d, re.M)
    d = d[:mm.end()] + mm.group(1) + new + '\n' + d[mm.end():]
open(MD + 'definitions.txt', 'w', encoding='utf-8', newline='').write(d)
# templates: copy parent line
t = open(MD + 'location_templates.txt', encoding='utf-8', newline='').read()
for parent, new in SPLITS.items():
    mm = re.search(r'^%s = \{.*\}(\r?\n|$)' % re.escape(parent), t, re.M)
    nlc = '' if mm.group(1) else '\n'
    t = t[:mm.end()] + nlc + mm.group(0).rstrip('\r\n').replace(parent + ' =', new + ' =', 1) + '\n' + t[mm.end():]
open(MD + 'location_templates.txt', 'w', encoding='utf-8', newline='').write(t)
# localization
y = 'ard-feainn/main_menu/localization/english/gen_locations_l_english.yml'
s = open(y, encoding='utf-8', newline='').read()
for parent, new in SPLITS.items():
    disp = DISPLAY.get(new) or ' '.join(w.capitalize() for w in new.replace('_loc', '').split('_'))
    s = s.rstrip('\n') + '\n %s:0 "%s"\n' % (new, re.sub(r'(\d+)$', lambda x: str(int(x.group(1))), disp))
open(y, 'w', encoding='utf-8', newline='').write(s)
# dev data: terrain plan rows
import csv
rows = list(csv.DictReader(open('dev/data/terrain_plan.csv')))
add = []
for parent, new in SPLITS.items():
    r = next(r for r in rows if r['location'] == parent); r2 = dict(r); r2['location'] = new; r2['basis'] = 'split of ' + parent; add.append(r2)
rows += add
with open('dev/data/terrain_plan.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
