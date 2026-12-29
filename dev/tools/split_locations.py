#!/usr/bin/env python3
"""Split locations into two halves (PCA median cut) on locations.png and register the new half everywhere.
Usage: python dev/tools/split_locations.py   (edit SPLITS)
Writes locations.png in place (LFS file: the owner commits it), named_locations, definitions, templates, yml.
Then run gen_locators.py, check_map.py."""
import re, sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
Image.MAX_IMAGE_PIXELS = None
SPLITS = {  # parent -> new half (already applied: Rakverelin, Velhad_north, velhad_source, velhad_valley, golden_flow, davors_depths)
    'targo_cost': 'valdrest',
}
DISPLAY = {'valdrest': 'Valdrest'}
WEST_NEW = {'targo_cost'}          # the new half is the western one (otherwise: whichever the PCA axis gives)
OVERRIDE = {'valdrest': {'raw_material': 'fish'}}   # template changes for the new half
MD = 'ard-feainn/in_game/map_data/'
LAB = {}
img = np.array(Image.open(MD + 'locations.png').convert('RGB'))   # keep it uint8 (16384x8192: int64 keys run out of memory)
nl = open(MD + 'named_locations/00_default.txt', encoding='utf-8-sig').read()
cols = {n: int(c, 16) for n, c in re.findall(r'^(\S+) = ([0-9a-f]{6})', nl, re.M)}
used = set(cols.values())
def rgb(c): return np.array([(c >> 16) & 255, (c >> 8) & 255, c & 255], np.uint8)
def mask_of(c, box=None):
    return (img == rgb(c)).all(-1)
def fresh(seed):
    c = seed
    while c in used or mask_of(c).any(): c = (c * 1103515245 + 12345) & 0xFFFFFF
    used.add(c); return c
class _K:  # tiny stand-in for the old int64 key image, only what the locator step needs
    shape = img.shape[:2]
key = _K()
for parent, new in SPLITS.items():
    m = mask_of(cols[parent])
    ys, xs = np.nonzero(m); pts = np.stack([xs, ys], 1).astype(float)
    ctr = pts.mean(0); u, s_, vt = np.linalg.svd(pts - ctr, full_matrices=False)
    proj = (pts - ctr) @ vt[0]; half = proj > np.median(proj)
    if parent in WEST_NEW and xs[half].mean() > xs[~half].mean(): half = ~half
    lab = np.zeros(m.shape, np.int8); lab[ys[half], xs[half]] = 2; lab[ys[~half], xs[~half]] = 1
    # make both halves connected: small fragments go to the other half
    for h in (1, 2):
        cc, n = ndi.label(lab == h)
        if n > 1:
            sizes = ndi.sum(lab == h, cc, range(1, n + 1)); keep = 1 + int(np.argmax(sizes))
            lab[(cc > 0) & (cc != keep)] = 3 - h
    c_new = fresh(cols[parent] ^ 0x0F0F0F)
    img[lab == 2] = rgb(c_new)
    cols[new] = c_new
    LAB[new] = lab == 2
    print(parent, 'px', int(m.sum()), '->', int((lab == 1).sum()), '+', int((lab == 2).sum()), 'new colour %06x' % c_new)
Image.fromarray(img).save(MD + 'locations.png', compress_level=7)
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
    if mm:   # one location per line
        d = d[:mm.end()] + mm.group(1) + new + '\n' + d[mm.end():]
    else:    # province written on one line: 'x = { a b parent c }'
        d, k = re.subn(r'(?<=[ {])%s(?= )' % re.escape(parent), parent + ' ' + new, d, count=1); assert k == 1
open(MD + 'definitions.txt', 'w', encoding='utf-8', newline='').write(d)
# templates: copy parent line
t = open(MD + 'location_templates.txt', encoding='utf-8', newline='').read()
for parent, new in SPLITS.items():
    mm = re.search(r'^%s = \{.*\}(\r?\n|$)' % re.escape(parent), t, re.M)
    nlc = '' if mm.group(1) else '\n'
    line = mm.group(0).rstrip('\r\n').replace(parent + ' =', new + ' =', 1)
    for k, v in OVERRIDE.get(new, {}).items(): line = re.sub(r'\b%s = \S+' % k, '%s = %s' % (k, v), line)
    t = t[:mm.end()] + nlc + line + '\n' + t[mm.end():]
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

# locators: copy the parent's blocks (city, vfx, combat, unit_stack) to the new half's deepest point
H = img.shape[0]
def deepest(mk):
    ys, xs = np.nonzero(mk); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    d = ndi.distance_transform_edt(np.pad(mk[y0:y1, x0:x1], 1)); yy, xx = np.unravel_index(d.argmax(), d.shape)
    return x0 + xx - 1 + 0.5, y0 + yy - 1 + 0.5
for parent, new in SPLITS.items():
    nx, ny = deepest(mask_of(cols[new])); px, py = deepest(mask_of(cols[parent]))
    for fn in ('generated_locators_city', 'generated_locators_vfx', 'generated_map_object_locators_combat', 'generated_map_object_locators_unit_stack'):
        path = 'ard-feainn/in_game/gfx/map/map_objects/%s.txt' % fn
        L = open(path, encoding='utf-8', newline='').read()
        blk = re.search(r'\t\t\{\r?\n\t\t\tid=%s\r?\n.*?\t\t\}\r?\n' % re.escape(parent), L, re.S)
        b = blk.group(0)
        pos = re.search(r'position=\{ ([-\d.]+) ([-\d.]+) ([-\d.]+) \}', b)
        ox, oy, oz = float(pos.group(1)), pos.group(2), float(pos.group(3))
        nxw = nx + (ox - px); nzw = (H - ny) + (oz - (H - py))   # keep the parent's offset from its centre
        nb = b.replace('id=' + parent, 'id=' + new, 1).replace(pos.group(0), 'position={ %.6f %s %.6f }' % (nxw, oy, nzw), 1)
        L = L[:blk.end()] + nb + L[blk.end():]
        open(path, 'w', encoding='utf-8', newline='').write(L)
    print('locators', new, 'at', nx, H - ny)
