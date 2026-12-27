#!/usr/bin/env python3
"""Culture/religion population model for year 1000 (doc 18).
Reads dev/data/population_plan.csv, writes dev/data/culture_plan.csv and prints summary tables.
All shares are [mod] estimates; canon has no demographics."""
import csv, collections, sys, json
ROOT = __file__.rsplit('/dev/tools', 1)[0]
# culture -> default religion split (percent)
REL = {
 'temerian': dict(melitele=70, kreve=15, folk=15),
 'redanian': dict(melitele=40, kreve=35, folk=25),
 'kaedweni': dict(kreve=40, melitele=35, folk=25),
 'aedirnian': dict(melitele=45, kreve=25, folk=30),
 'lyrian': dict(melitele=50, kreve=20, folk=30),
 'cintran': dict(melitele=40, freya=25, kreve=15, folk=20),
 'cidarian': dict(freya=40, melitele=30, kreve=10, folk=20),
 'verdenese': dict(melitele=40, kreve=25, folk=35),
 'velenese': dict(folk=55, melitele=35, kreve=10),
 'kovirian': dict(kreve=40, melitele=30, folk=30),
 'caingornese': dict(freya=35, melitele=30, folk=35),
 'maechtish': dict(melitele=40, kreve=20, folk=40),
 'metinnese': dict(folk=60, melitele=25, great_sun=15),
 'nilfgaardian': dict(great_sun=25, melitele=40, folk=35),
 'vicovaran': dict(melitele=50, folk=40, great_sun=10),
 'etolian': dict(melitele=50, folk=45, great_sun=5),
 'gemmeran': dict(melitele=50, folk=45, great_sun=5),
 'ymlacian': dict(melitele=45, folk=40, great_sun=15),
 'nazairi': dict(melitele=40, folk=55, great_sun=5),
 'gesoan': dict(melitele=45, folk=45, great_sun=10),
 'veldan': dict(melitele=50, folk=40, kreve=10),
 'ebbingian': dict(melitele=45, folk=50, kreve=5),
 'toussaintois': dict(melitele=55, folk=40, great_sun=5),
 'magturgan': dict(folk=70, melitele=20, great_sun=10),
 'skelliger': dict(freya=90, folk=10),
 'aen_seidhe': dict(elder=95, melitele=5),
 'dwarf': dict(dwarven=100),
 'gnome': dict(dwarven=100),
 'halfling': dict(melitele=60, folk=40),
 'dryad': dict(brokilon=100),
}
# area defaults (percent). Remainder rule: shares must sum to 100.
AREA = {
 'temeria_area': dict(temerian=90, velenese=0, aen_seidhe=2, halfling=2, dwarf=1, gnome=1, redanian=4),
 'redania_area': dict(redanian=88, aen_seidhe=3, halfling=3, dwarf=2, gnome=1, temerian=3),
 'aedirn_area': dict(aedirnian=85, aen_seidhe=8, halfling=2, dwarf=2, gnome=1, lyrian=2),
 'kaedwen_area': dict(kaedweni=88, aen_seidhe=6, dwarf=3, gnome=1, halfling=2),
 'cintra_area': dict(cintran=90, lyrian=4, aen_seidhe=2, halfling=2, dwarf=1, gnome=1),
 'coast_kingdoms_area': dict(verdenese=60, cidarian=20, skelliger=10, aen_seidhe=3, halfling=3, dwarf=2, gnome=2),
 'hengfors_league_area': dict(caingornese=88, kovirian=4, aen_seidhe=3, halfling=2, dwarf=2, gnome=1),
 'kovir_area': dict(kovirian=88, aen_seidhe=4, dwarf=3, gnome=2, halfling=3),
 'maecht_area': dict(maechtish=55, metinnese=35, aen_seidhe=3, dwarf=2, gnome=2, halfling=3),
 'yelena_area': dict(metinnese=35, nazairi=20, magturgan=35, aen_seidhe=4, dwarf=2, halfling=4),
 'geso_area': dict(gesoan=92, aen_seidhe=3, halfling=3, dwarf=1, gnome=1),
 'velda_valley_area': dict(veldan=92, aen_seidhe=3, halfling=3, dwarf=1, gnome=1),
 'nilfgaard_area': dict(nilfgaardian=70, ymlacian=0, vicovaran=6, aen_seidhe=8, halfling=5, dwarf=3, gnome=3, gemmeran=5),
 'etolian_plain_area': dict(etolian=40, gemmeran=20, vicovaran=22, nilfgaardian=6, aen_seidhe=4, halfling=4, dwarf=2, gnome=2),
 'gorgon_area': dict(toussaintois=82, nilfgaardian=3, aen_seidhe=6, halfling=4, dwarf=3, gnome=2),
}
# province overrides (replace the whole area split)
PROV = {
 'dol_blathanna': dict(aen_seidhe=86, aedirnian=8, halfling=3, dwarf=2, gnome=1),
 'kaedwen_dragon_foothills': dict(kaedweni=60, dwarf=20, aen_seidhe=10, gnome=5, halfling=5),
 'mahakam': dict(dwarf=82, gnome=12, temerian=3, halfling=1, aen_seidhe=2),
 'brokilon': dict(dryad=45, aen_seidhe=40, verdenese=10, halfling=5),
 'west_skellige': dict(skelliger=100), 'east_skellige': dict(skelliger=100),
 'novigrad': dict(redanian=88, temerian=3, aen_seidhe=2, halfling=3, dwarf=3, gnome=1),
 'velen': dict(velenese=92, temerian=4, halfling=2, aen_seidhe=2),
 'lyria': dict(lyrian=88, aen_seidhe=4, halfling=3, dwarf=3, gnome=2),
 'rivia': dict(lyrian=88, aen_seidhe=4, halfling=3, dwarf=3, gnome=2),
 'sodden': dict(cintran=70, lyrian=20, aen_seidhe=3, halfling=4, dwarf=2, gnome=1),
 'brugge': dict(temerian=60, cintran=30, aen_seidhe=3, halfling=4, dwarf=2, gnome=1),
 'bremervoord': dict(verdenese=80, cidarian=10, skelliger=3, halfling=3, dwarf=2, gnome=2),
 'cidaris': dict(cidarian=86, verdenese=6, skelliger=2, halfling=3, dwarf=2, gnome=1),
 'ymlac': dict(ymlacian=80, nilfgaardian=6, aen_seidhe=6, halfling=4, dwarf=2, gnome=2),
 'nazair': dict(nazairi=88, aen_seidhe=4, halfling=4, dwarf=2, gnome=2),
 'north_metinna': dict(metinnese=90, aen_seidhe=3, halfling=4, dwarf=2, gnome=1),
 'south_metinna': dict(metinnese=90, maechtish=4, aen_seidhe=2, halfling=2, dwarf=1, gnome=1),
 'mag_turga': dict(magturgan=88, metinnese=4, aen_seidhe=4, halfling=2, dwarf=2),
 'sudduth': dict(magturgan=60, metinnese=30, aen_seidhe=3, halfling=4, dwarf=2, gnome=1),
 'tergano': dict(magturgan=70, nazairi=20, aen_seidhe=4, halfling=2, dwarf=2, gnome=2),
 'pont_vanis': dict(kovirian=80, caingornese=6, aen_seidhe=3, halfling=4, dwarf=4, gnome=3),
 'barefield': dict(caingornese=70, redanian=14, kovirian=6, aen_seidhe=4, halfling=3, dwarf=2, gnome=1),
 'oxenfurt': dict(redanian=84, temerian=3, aen_seidhe=3, halfling=4, dwarf=4, gnome=2),
 'tretogor': dict(redanian=88, aedirnian=2, aen_seidhe=3, halfling=2, dwarf=4, gnome=1),
 'vengerberg': dict(aedirnian=86, kaedweni=2, aen_seidhe=4, halfling=2, dwarf=4, gnome=2),
 'vizima': dict(temerian=88, aen_seidhe=2, halfling=4, dwarf=4, gnome=2),
 'gelibol': dict(redanian=88, aen_seidhe=3, halfling=4, dwarf=3, gnome=2),
 'drakenborg': dict(redanian=92, kaedweni=3, halfling=2, aen_seidhe=2, dwarf=1),
 'etolia': dict(etolian=84, aen_seidhe=4, halfling=4, dwarf=4, gnome=4),
 'gemmera': dict(gemmeran=84, aen_seidhe=4, halfling=4, dwarf=4, gnome=4),
 'vicovaro': dict(vicovaran=84, aen_seidhe=4, halfling=4, dwarf=4, gnome=4),
 'baccala': dict(etolian=40, gemmeran=20, vicovaran=24, nilfgaardian=4, aen_seidhe=3, halfling=3, dwarf=3, gnome=3),
 'nilfgaard': dict(nilfgaardian=82, aen_seidhe=6, halfling=4, dwarf=4, gnome=4),
 'lower_alba': dict(nilfgaardian=86, aen_seidhe=6, halfling=4, dwarf=2, gnome=2),
 'rowan': dict(nilfgaardian=88, aen_seidhe=6, halfling=3, dwarf=2, gnome=1),
 'winneburg': dict(nilfgaardian=84, vicovaran=4, aen_seidhe=6, halfling=3, dwarf=2, gnome=1),
 'ebbing': dict(ebbingian=88, veldan=4, aen_seidhe=4, halfling=2, dwarf=1, gnome=1),
 'tir_tochair_mountains': dict(toussaintois=50, gnome=15, dwarf=15, aen_seidhe=10, halfling=10),
 'fiery_mountains_foothills': dict(toussaintois=70, nilfgaardian=8, dwarf=8, gnome=4, aen_seidhe=5, halfling=5),
}
# Canon says non-humans are rare outside their holds; the draft shares above are scaled down
# for dwarf/gnome/halfling outside these provinces (difference goes to the dominant culture).
# Year 1000: the Landings are only ~240 years old, so native peoples are far more numerous
# than in the late period and many lands are still thinly settled.
ELF_MULT = 2.6
KEEP_NONHUMAN = {'mahakam', 'brokilon','tir_tochair_mountains', 'kaedwen_dragon_foothills', 'dol_blathanna'}
SCALE = {'dwarf': 0.8, 'gnome': 0.8, 'halfling': 0.7}
RELIGION_ORDER = ['melitele','kreve','folk','freya','great_sun','elder','dwarven','brokilon']
def main(write=True):
    rows = list(csv.DictReader(open(f'{ROOT}/dev/data/population_plan.csv')))
    out = []
    for r in rows:
        sh = PROV.get(r['province'], AREA[r['area']])
        assert sum(sh.values()) == 100, (r['province'], sum(sh.values()))
        if r['province'] not in KEEP_NONHUMAN:
            sh = dict(sh); top = max(sh, key=sh.get)
            if r['province'] not in ('dol_blathanna', 'brokilon') and 'aen_seidhe' in sh and sh['aen_seidhe'] * ELF_MULT < 40:
                sh['aen_seidhe'] *= ELF_MULT
                tot = sum(sh.values()); sh[top] -= tot - 100
            for c, f in SCALE.items():
                if c in sh and c != top:
                    new = sh[c] * f; sh[top] += sh[c] - new; sh[c] = new
        for c, p in sh.items():
            if p == 0: continue
            out.append(dict(location=r['location'], area=r['area'], province=r['province'], culture=c,
                            share=round(p, 2), pop_k=round(float(r['total']) * p / 100, 3)))
    if write:
        with open(f'{ROOT}/dev/data/culture_plan.csv', 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
    return out
if __name__ == '__main__':
    for a in AREA:
        assert sum(AREA[a].values()) == 100, a
    out = main()
    tot = collections.Counter(); rel = collections.Counter(); area = collections.defaultdict(collections.Counter)
    for o in out:
        tot[o['culture']] += o['pop_k']; area[o['area']][o['culture']] += o['pop_k']
        for rname, p in REL[o['culture']].items(): rel[rname] += o['pop_k'] * p / 100
    T = sum(tot.values()); print('TOTAL', round(T))
    for c, v in tot.most_common(): print(f'{c:14s}{v:9.0f}k {100*v/T:5.1f}%')
    print()
    for r, v in rel.most_common(): print(f'{r:10s}{v:9.0f}k {100*v/T:5.1f}%')
    print()
    for a, cs in area.items():
        s = sum(cs.values()); print(a, round(s), ', '.join(f'{c} {100*v/s:.0f}%' for c, v in cs.most_common(4)))
    prov_cultures = collections.defaultdict(set)
    for o in out: prov_cultures[o['province']].add(o['culture'])
    # humans vs non-humans
    nh = sum(tot[c] for c in ('aen_seidhe','dwarf','gnome','halfling','dryad')); print('nonhuman', round(nh), round(100*nh/T,1))
