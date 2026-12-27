#!/usr/bin/env python3
"""Check raw_material against the goods' location_potential rules (terrain/climate) in location_templates.txt.
Rules are copied by hand from in_game/common/goods; extend when goods change."""
import re, collections
T = open('ard-feainn/in_game/map_data/location_templates.txt').read()
ANY = None
R = {
 'lumber': dict(veg={'woods', 'forest', 'jungle'}),
 'livestock': dict(noveg={'jungle', 'forest', 'woods'}, topo={'plateau', 'flatland', 'hills'}, noclim={'arctic'}),
 'millet': dict(noveg={'desert', 'jungle', 'forest'}, topo={'flatland', 'hills', 'plateau'}, noclim={'arctic', 'mediterranean_x'}),
 'wheat': dict(noveg={'desert', 'jungle', 'forest'}, topo={'flatland', 'plateau'}, noclim={'arctic', 'tropical', 'arid'}),
 'wool': dict(noveg={'jungle', 'desert'}, topo={'flatland', 'hills', 'plateau'}, noclim={'arctic', 'tropical'}),
 'wine': dict(noveg={'jungle', 'forest'}, noclim={'arctic', 'tropical', 'subtropical', 'arid'}),
 'horses': dict(noveg={'jungle', 'forest'}, topo={'plateau', 'flatland', 'hills'}, noclim={'arctic', 'tropical'}),
 'olives': dict(noveg={'desert', 'jungle', 'forest'}, topo={'flatland', 'hills', 'plateau'}, noclim={'arctic', 'tropical', 'subtropical', 'continental', 'oceanic'}),
 'potato': dict(noveg={'desert'}, noclim={'tropical', 'arid', 'cold_arid', 'arctic'}),
 'beeswax': dict(noveg={'desert'}, noclim={'arctic'}),
}
bad = collections.defaultdict(list)
for n, b in re.findall(r'^(\S+) = \{(.*)\}', T, re.M):
    d = dict(re.findall(r'(\w+) = (\S+)', b)); g = d.get('raw_material')
    if g not in R: continue
    r = R[g]; topo, veg, cl = d.get('topography'), d.get('vegetation'), d.get('climate')
    if 'veg' in r and veg not in r['veg']: bad[g].append((n, topo, veg, cl)); continue
    if veg in r.get('noveg', ()) or ('topo' in r and topo not in r['topo']) or cl in r.get('noclim', ()): bad[g].append((n, topo, veg, cl))
for g, l in bad.items(): print(g, len(l), l[:6])
print('total violations', sum(map(len, bad.values())))
