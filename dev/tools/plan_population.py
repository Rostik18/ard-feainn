#!/usr/bin/env python3
"""Plan population per location for the year-1000 start (design doc 16).

Inputs : dev/data/terrain_plan.csv (planned terrain/climate), locations.png (area in px)
Output : dev/data/population_plan.csv
Model  : rural = px * climate * vegetation * topography * area_factor, normalised so that the
         rural part sums to RURAL_TARGET (thousands); settlements are explicit (SETTLEMENTS).
Run    : python dev/tools/plan_population.py
"""
import csv, re, sys, collections
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None

MD = 'ard-feainn/in_game/map_data/'
RURAL_TARGET = 6000.0          # thousands of people in the countryside (all passable locations)
POP_SCALE = 0.568              # owner decision 27 Dec 2026: total about 3.0 million (was 5.28M)
SIZE_EXP = 0.7                 # sub-linear: very large steppe/forest locations are not proportionally fuller

CLIMATE = {'mediterranean': 1.7, 'oceanic': 1.4, 'subtropical': 1.4, 'continental': 1.0,
           'cold_semi_arid': 0.75, 'subpolar': 0.6, 'arctic': 0.4, 'arid': 0.3,
           'hot_semi_arid': 0.4, 'cold_arid': 0.3, 'tropical': 1.0}
VEG = {'farmland': 1.3, 'grasslands': 1.0, 'woods': 0.6, 'forest': 0.35, 'sparse': 0.2,
       'jungle': 0.2, 'desert': 0.05}
TOPO = {'flatland': 1.0, 'hills': 0.7, 'plateau': 0.8, 'wetlands': 0.5, 'mountains': 0.3}
# Development of the area around 1000 (judgement, see doc 16 section 3)
AREA = {'nilfgaard_area': 1.0, 'gorgon_area': 1.3, 'etolian_plain_area': 0.8, 'maecht_area': 1.0,
        'velda_valley_area': 0.5, 'yelena_area': 0.9, 'geso_area': 0.8, 'cintra_area': 1.0,
        'coast_kingdoms_area': 0.7, 'temeria_area': 1.1, 'redania_area': 1.0, 'aedirn_area': 0.9,
        'kaedwen_area': 0.6, 'kovir_area': 0.8, 'hengfors_league_area': 0.7}

# name: (total thousands, burgher share). Everything else is countryside.
SETTLEMENTS = {
 # capitals / great cities
 'nilfgaard': (30, .30), 'beauclair': (14, .28), 'vizima_loc': (12, .28), 'novigrad_loc': (12, .32),
 'cintra_loc': (9, .28), 'tretogor': (8, .25), 'cidaris': (8, .30), 'lan_exeter': (7, .30),
 'vengerberg_loc': (7, .25), 'vicovaro': (7, .28), 'ellander': (6, .25), 'castel_graupain': (6, .28),
 'oxenfurt_loc': (6, .28), 'hengfors': (6, .30),
 # cities
 'ard_carraigh': (5, .22), 'gors_velen': (5, .28), 'maecht': (5, .22), 'loredo': (4, .25),
 'claremont': (4, .22), 'belhaven': (4, .22), 'brugge': (4, .25), 'gemmera': (4, .22),
 'ban_ard': (3.5, .22), 'carreras': (3, .20), 'gulet': (3, .20), 'rivia': (3, .20), 'fano': (3, .20),
 'rinde': (3, .20), 'ban_glean': (3, .20), 'kaer_trolde': (3, .20), 'tarnhann': (3, .20),
 'winnerburg': (3, .22), 'darn_rowan_loc': (3, .20), 'darn_ymlac': (3, .18), 'metinna': (3, .18),
 'mag_deira': (3, .18), 'assengard': (3, .18), 'pomerol': (3, .20), 'castel_ravello': (2.5, .18),
 'dillinger': (2.5, .18), 'flotsam': (2.5, .22), 'novigrad_island_loc': (2.5, .25),
 'thanedd_island': (2, .10), 'tegamo': (2.5, .18), 'rocayne': (2.5, .18), 'forgeham': (2, .15),
 'dun_dare': (2, .15), 'murivel': (2, .15), 'tergano': (2, .15), 'tor_zirael_loc': (2, .12),
 'pereplut': (2, .15), 'attre': (3, .20), 'white_bridge': (2, .15), 'vidort': (2, .15),
 'armeria': (2, .15), 'vole': (2, .20), 'kerack': (2.5, .20), 'an_skellig': (3, .15),
 'hindersfiall': (2, .15), 'luton': (2, .18), 'blaviken': (2.5, .22), 'creyden_town': (2, .18),
 'malleore_town': (2, .18), 'barefield_town': (2, .18), 'toina_source': (1.5, .10),
 'pont_vanis': (3, .25), 'talgar': (2, .18), 'inis_porhoet': (2, .15), 'denesle': (2, .15),
 'baldhorn': (2, .15), 'egremont': (2, .12), 'drakenborg': (2, .12), 'zgraggen': (1.5, .10),
 'coppertown': (2.5, .12), 'vergen': (3, .20), 'tiel': (2, .15), 'hagge': (1.5, .10),
 'ratsburg': (2, .15), 'scala': (2, .15), 'spalla': (1.5, .12), 'kaer_morhen': (0.4, .00),
 'est_haemlet': (1.5, .10), 'leyda': (1.5, .10), 'ortagor': (1.5, .10), 'tigg': (1.5, .10),
 'cizmar': (1.5, .12), 'brenna': (2, .15), 'moen': (1.5, .10), 'dorian': (2, .12),
 'golden_flow': (1.5, .10), 'davors_depths': (2, .12), 'new_forge': (2, .12), 'sarda': (2, .12), 'magne': (2, .12), 'karkhiv': (2, .15),
}

def px_counts():
    cols = {}
    for l in open(MD + 'named_locations/00_default.txt'):
        m = re.match(r'\s*(\S+)\s*=\s*"?([0-9a-fA-F]{6})', l)
        if m: cols[m.group(1)] = int(m.group(2), 16)
    a = np.array(Image.open(MD + 'locations.png').convert('RGB')).astype(np.int64)
    k = (a[..., 0] << 16) | (a[..., 1] << 8) | a[..., 2]
    u, c = np.unique(k, return_counts=True); cnt = dict(zip(u.tolist(), c.tolist()))
    return {n: cnt.get(v, 0) for n, v in cols.items()}

def main():
    px = px_counts()
    rows = list(csv.DictReader(open('dev/data/terrain_plan.csv')))
    low = {r['location'].lower(): r for r in rows}
    missing = [s for s in SETTLEMENTS if s not in low]
    if missing: print('WARNING unknown settlements:', missing, file=sys.stderr)
    w = {}
    for r in rows:
        n = r['location']
        w[n] = ((px[n] / 1000) ** SIZE_EXP * CLIMATE.get(r['climate'], 1) * VEG.get(r['vegetation'], 0.5)
                * TOPO.get(r['topography'], 1) * AREA[r['area']])
    k = RURAL_TARGET / sum(w.values())
    out = []
    for r in rows:
        n = r['location']; key = n.lower()
        rural = w[n] * k
        if key in SETTLEMENTS:
            tot, bsh = SETTLEMENTS[key]
            kind = 'city' if tot >= 5 else 'town'
            # the settlement location also keeps a small hinterland on top
            tot = tot + 0.25 * rural
            b = (SETTLEMENTS[key][0] * SETTLEMENTS[key][1])
            nob = tot * (0.04 if kind == 'city' else 0.025)
            cl = tot * (0.04 if kind == 'city' else 0.025)
            pe = tot - b - nob - cl
        else:
            kind = 'rural'; tot = rural; b = 0
            nob = tot * 0.012; cl = tot * 0.008; pe = tot - nob - cl
        tot, pe, b, nob, cl = (x * POP_SCALE for x in (tot, pe, b, nob, cl))
        out.append(dict(location=n, area=r['area'], province=r['province'], kind=kind,
                        terrain=f"{r['topography']}/{r['vegetation']}/{r['climate']}", px=px[n],
                        total=round(tot, 3), peasants=round(pe, 3), burghers=round(b, 3),
                        nobles=round(nob, 3), clergy=round(cl, 3)))
    with open('dev/data/population_plan.csv', 'w', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=list(out[0])); wr.writeheader(); wr.writerows(out)
    tot = sum(o['total'] for o in out)
    print(f'locations {len(out)}  total {tot:,.0f}k  settlements {sum(o["kind"]!="rural" for o in out)}')
    by = collections.defaultdict(float)
    for o in out: by[o['area']] += o['total']
    for a, v in sorted(by.items(), key=lambda x: -x[1]): print(f'  {a:24s} {v:8,.0f}k')
    print('top:', [(o['location'], o['total']) for o in sorted(out, key=lambda o: -o['total'])[:12]])
    print('rural median', sorted(o['total'] for o in out if o['kind'] == 'rural')[len(out)//2 - 40])
if __name__ == '__main__': main()
