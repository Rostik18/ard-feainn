#!/usr/bin/env python3
"""Regenerate the game object locator files (city, unit_stack, combat, vfx, dock) for the CURRENT map.
usage: gen_locators.py [mod_root=ard-feainn]
Reads in_game/map_data (locations.png, named_locations, location_templates, default.map, ports.csv) and writes
in_game/gfx/map/map_objects/generated_*locators*.txt. Positions are the point of each location that lies deepest
inside it (z counts from the bottom of the image, like ports.csv). Old files are replaced completely, so locators
of removed or renamed locations cannot linger."""
import re, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
root = sys.argv[1] if len(sys.argv) > 1 else "ard-feainn"
# The game world is 16384 x 8192 units (vanilla map size). Our locations.png is smaller, so image
# pixels must be scaled up to world units, otherwise every locator (labels, icons, units, docks)
# ends up in the lower-left corner, several times too small.
WORLD_W = 16384
md = f"{root}/in_game/map_data"; out = f"{root}/in_game/gfx/map/map_objects"
names = {}
for l in open(f"{md}/named_locations/00_default.txt", encoding="utf-8-sig"):
    m = re.match(r"\s*(\S+)\s*=\s*([0-9a-fA-F]{6})", l)
    if m: names[m.group(1)] = int(m.group(2), 16)
tpl = open(f"{md}/location_templates.txt", encoding="utf-8-sig").read()
topo = {m.group(1): m.group(2) for m in re.finditer(r"^(\S+) = \{ topography = (\w+)", tpl, re.M)}
dm = open(f"{md}/default.map", encoding="utf-8-sig").read()
sea = set(re.search(r"sea_zones = \{(.*?)\n\}", dm, re.S).group(1).split())
im = np.array(Image.open(f"{md}/locations.png").convert("RGB")); H, W = im.shape[:2]
SC = WORLD_W / W
flat = (im[:, :, 0].astype(np.int64) << 16) | (im[:, :, 1].astype(np.int64) << 8) | im[:, :, 2]
uc = np.unique(flat); idx = np.searchsorted(uc, flat); sl = ndi.find_objects(idx + 1)
inv = {v: k for k, v in names.items()}
pos = {}
for i, v in enumerate(uc.tolist()):
    n = inv.get(v)
    if n is None: continue
    s = sl[i]; sub = np.pad(idx[s] == i, 1)
    d = ndi.distance_transform_edt(sub); yy, xx = np.unravel_index(d.argmax(), d.shape)
    pos[n] = (s[1].start + xx - 1 + 0.5, s[0].start + yy - 1 + 0.5)   # image coordinates
def is_waste(n): return topo.get(n, "").endswith("wasteland")
land = [n for n in pos if n not in sea and not is_waste(n)]
seas = [n for n in pos if n in sea]
waste = [n for n in pos if n not in sea and is_waste(n)]
def block(name, layer, items, rot=(0, 0, 0, 1), dz=0.0, y=0.0):
    o = ["game_object_locator={", f'\tname="{name}"', "\tclamp_to_water_level=no", "\trender_under_water=no",
         "\tgenerated_content=no", "\tdisable_transform_packing=no", "\tdisable_instance_clearing=no", f'\tlayer="{layer}"', "\tinstances={"]
    for n, x, z in items:
        o += ["\t\t{", f"\t\t\tid={n}", f"\t\t\tposition={{ {x:.6f} {y:.6f} {z + dz:.6f} }}",
              "\t\t\trotation={ %.6f %.6f %.6f %.6f }" % rot, "\t\t\tscale={ 1.000000 1.000000 1.000000 }", "\t\t}"]
    o += ["\t}", "}"]
    return "\n".join(o) + "\n"
P = lambda ns: [(n, pos[n][0] * SC, (H - pos[n][1]) * SC) for n in sorted(ns)]
def w(fn, text): open(f"{out}/{fn}", "w", encoding="utf-8-sig", newline="\n").write(text)
w("generated_locators_city.txt", block("city", "", P(land)))
w("generated_map_object_locators_unit_stack.txt", block("unit_stack", "unit_layer", P(land + seas), dz=3))
w("generated_map_object_locators_combat.txt", block("combat", "unit_layer", P(land + seas), rot=(0, -0.707107, 0, 0.707107), dz=1))
w("generated_locators_vfx.txt", block("vfx", "vfx_layer", P(land + seas + waste)))
ports = [l.split(";") for l in open(f"{md}/ports.csv").read().split("\n")[1:] if l.strip()]
w("generated_map_object_locators_dock.txt", block("dock", "ports_layer", [(p[0], (int(p[2]) + 0.5) * SC, (int(p[3]) + 0.5) * SC) for p in ports], y=1.26))
print("city", len(land), "unit_stack/combat", len(land + seas), "vfx", len(land + seas + waste), "dock", len(ports))
