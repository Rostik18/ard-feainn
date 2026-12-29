#!/usr/bin/env python3
"""Place the countries of the year-1000 start (doc 19).
Writes: in_game/setup/countries/af_countries.txt (tag definitions), main_menu/setup/1000/10_countries.txt,
04_dynasties.txt, 05_characters.txt, localization af_countries_l_english.yml, dev/data/country_plan.csv.
Ownership is by province (all passable locations of the province), with LOC overrides.
Usage: python dev/tools/apply_countries.py [--write]"""
import re, sys, csv, collections
W = '--write' in sys.argv
BOM = '\ufeff'
# tag: (name, adjective, [provinces], rank, hue, capital override or None, extra locations)
C = {
 # --- South ---
 'NIL': ('Nilfgaard', 'Nilfgaardian', ['nilfgaard', 'lower_alba', 'winneburg'], 'kingdom', 50, 'nilfgaard'),
 'RWN': ('Rowan', 'Rowanese', ['rowan'], 'duchy', 35, 'darn_rowan_loc'),
 'YML': ('Ymlac', 'Ymlacian', ['ymlac'], 'kingdom', 25, 'darn_ymlac'),
 'ETL': ('Etolia', 'Etolian', ['etolia', 'baccala'], 'kingdom', 20, None),
 'GEM': ('Gemmera', 'Gemmeran', ['gemmera'], 'kingdom', 15, 'gemmera'),
 'VIC': ('Vicovaro', 'Vicovaran', ['vicovaro'], 'kingdom', 10, 'vicovaro'),
 'TOU': ('Toussaint', 'Toussaintois', ['beauclair', 'ravello', 'glevitzingen', 'elskerderg', 'solveiga_gate', 'mount_gorgon', 'fiery_mountains_foothills'], 'duchy', 330, 'beauclair'),
 'TIR': ('Tir Tochair', 'Tir Tochair', ['tir_tochair_mountains'], 'county', 300, None),
 'GES': ('Geso', 'Gesoan', ['amarillo', 'glyswen', 'sarda', 'magne_pass'], 'kingdom', 100, 'sarda'),
 'MAE': ('Maecht', 'Maechtish', ['maecht', 'jealousy', 'thurn'], 'kingdom', 160, 'maecht'),
 'MET': ('Metinna', 'Metinnese', ['north_metinna', 'south_metinna'], 'kingdom', 60, 'metinna'),
 'NAZ': ('Nazair', 'Nazairi', ['nazair'], 'kingdom', 200, None),
 'MGT': ('Mag Turga', 'Mag Turgan', ['mag_turga', 'sudduth', 'tergano'], 'kingdom', 75, 'mag_deira'),
 'EBB': ('Ebbing', 'Ebbingian', ['ebbing'], 'kingdom', 170, None),
 'VDA': ('Velda', 'Veldan', ['claremont', 'lete', 'salm'], 'kingdom', 130, 'claremont'),
 # --- North ---
 'TMX': ('Temeria', 'Temerian', ['angren', 'armeria', 'carcano', 'ellander', 'maribor', 'napeys', 'pontaria', 'vizima', 'velen'], 'kingdom', 215, 'vizima_loc'),
 'BRU': ('Brugge', 'Bruggian', ['brugge'], 'duchy', 190, 'brugge'),
 'MAH': ('Mahakam', 'Dwarven', ['mahakam'], 'kingdom', 25, 'brouver_hoog_castle_loc'),
 'RDN': ('Redania', 'Redanian', ['drakenborg', 'gelibol', 'knotgrass', 'murivel', 'novigrad', 'oxenfurt', 'tretogor'], 'kingdom', 0, 'tretogor'),
 # Kovir: Redanian appanage of Troyden's line (owner decision 2026-12-29; independent only after the 1060 Exeter treaty)
 'KOV': ('Kovir', 'Kovirian', ['lan_exeter', 'narok', 'pont_vanis', 'poviss', 'velhad'], 'duchy', 285, 'lan_exeter'),
 'AED': ('Aedirn', 'Aedirnian', ['asheberg', 'hushberg', 'upper_aedirn', 'vengerberg'], 'kingdom', 45, 'vengerberg_loc'),
 'LYR': ('Lyria', 'Lyrian', ['lyria'], 'duchy', 205, None),
 'RIV': ('Rivia', 'Rivian', ['rivia'], 'duchy', 150, 'rivia'),
 'DOL': ('Dol Blathanna', 'Elven', ['dol_blathanna'], 'duchy', 120, None),
 'KAE': ('Kaedwen', 'Kaedweni', ['ard_carraigh', 'ban_glean', 'beaches_fields', 'gwenllech_lixela', 'kaedwen_dragon_foothills', 'shaerrawedd'], 'kingdom', 240, 'ard_carraigh'),
 'HEN': ('Hengfors League', 'Hengforsian', ['barefield', 'caingorn', 'creyden', 'malleore', 'yamurlak'], 'duchy', 180, 'hengfors'),
 'CIN': ('Cintra', 'Cintran', ['armush', 'attre', 'cintra', 'riverdell', 'strept'], 'kingdom', 55, 'cintra_loc'),
 'SOD': ('Sodden', 'Soddenish', ['sodden'], 'duchy', 140, None),
 'VRD': ('Verden', 'Verdenese', ['verden', 'bremervoord'], 'kingdom', 270, None),
 'BRK': ('Brokilon', 'Brokilonian', ['brokilon'], 'county', 110, None),
 'CDR': ('Cidaris', 'Cidarian', ['cidaris'], 'kingdom', 195, 'cidaris'),
 'KRK': ('Kerack', 'Kerackian', ['kerack'], 'duchy', 175, None),
}
# Skellige by clan (location-level; clan seats are fan/game based, Low confidence)
CLANS = {
 'ACR': ('Clan an Craite', 'an Craite', ['kaer_trolde', 'blandate_loc'], 'kaer_trolde', 225),
 'TUI': ('Clan Tuirseach', 'Tuirseach', ['an_skellig', 'gedyneith_loc'], 'an_skellig', 235),
 'HEY': ('Clan Heymaey', 'Heymaey', ['hindersfiall', 'faroe'], 'hindersfiall', 185),
 'BRV': ('Clan Brokvar', 'Brokvar', ['aringbjorn', 'fayrlund_loc'], 'aringbjorn', 210),
 'DRU': ('Clan Drummond', 'Drummond', ['fyresdal_loc', 'holmsteins_loc'], 'fyresdal_loc', 195),
 'TOR': ('Clan Tordarroch', 'Tordarroch', ['undvik', 'isle_of_mists_loc'], 'undvik', 245),
 'DIM': ('Clan Dimun', 'Dimun', ['spikeroog'], 'spikeroog', 255),
}
# Dynasty display names (owner lore notes 2026-12-29, doc 19 section 4); everywhere else 'House of <country>'.
DYN_NAME = {'RDN': 'House of Sambuk', 'TMX': 'House of Desmond', 'KAE': 'House of the Unicorn', 'MAH': 'Hoog', 'KOV': 'House of Troyden'}
NAMES_M = ['name_birger', 'name_eric', 'name_magnus', 'name_albert', 'name_arnold', 'name_charles']
NAMES_F = ['name_catherine', 'name_christine']
MD = 'ard-feainn/in_game/map_data/'
# --- data ---
prov_locs = {}
cur = None; stack = []
txt = open(MD + 'definitions.txt', encoding='utf-8-sig').read()
for m in re.finditer(r'(\w+_province) = \{([^{}]*)\}', txt): prov_locs[m.group(1)[:-9]] = m.group(2).split()
plan = {r['location']: r for r in csv.DictReader(open('dev/data/population_plan.csv'))}
tpl = open(MD + 'location_templates.txt').read()
dom = {}
_cur = None; _c = collections.defaultdict(float); _r = collections.defaultdict(float)
def _flush():
    if _cur and _c: dom[_cur] = (max(_c, key=_c.get), max(_r, key=_r.get))
for l in open('ard-feainn/main_menu/setup/1000/06_pops.txt'):
    m = re.match(r'\t(\S+) = \{$', l)
    if m: _flush(); _cur = m.group(1); _c.clear(); _r.clear(); continue
    m = re.search(r'culture = (\w+) religion = (\w+) type = \w+ size = ([\d.]+)', l)
    if m: _c[m.group(1)] += float(m.group(3)); _r[m.group(2)] += float(m.group(3))
_flush()
def locs_of(provs): return [l for p in provs for l in prov_locs[p] if l in plan]
countries = {}
for tag, (n, adj, provs, rank, hue, cap) in C.items():
    for p in provs: assert p in prov_locs, p
    L = locs_of(provs); assert L, tag
    countries[tag] = dict(name=n, adj=adj, locs=L, rank=rank, hue=hue, capital=cap or max(L, key=lambda l: float(plan[l]['total'])))
for tag, (n, adj, locs, cap, hue) in CLANS.items():
    for l in locs: assert l in plan, l
    countries[tag] = dict(name=n, adj=adj, locs=locs, rank='county', hue=hue, capital=cap)
# every passable location must be owned exactly once
own = collections.Counter(l for c in countries.values() for l in c['locs'])
missing = [l for l in plan if l not in own]; dup = [l for l, k in own.items() if k > 1]
assert not dup, dup
print('countries', len(countries), 'owned locations', len(own), 'unowned passable:', missing)
for t, c in countries.items(): assert c['capital'] in c['locs'] or c['capital'] in plan, (t, c['capital'])
# --- output ---
def hsv(h): return f'hsv360 {{ {h} 70 70 }}'
tags = ['# Ard Feainn country tags (generated by dev/tools/apply_countries.py, doc 19)']
for t, c in countries.items():
    tags.append(f"""{t} = {{
\tcolor = {hsv(c['hue'])}
\tcolor2 = rgb {{ 20 20 20 }}
\tunit_color0 = {hsv(c['hue'])}
\tunit_color1 = hsv360 {{ 0 0 10 }}
\tunit_color2 = hsv360 {{ 0 0 60 }}
\tmale_regnal_names = {{ {' '.join(NAMES_M)} }}
\tfemale_regnal_names = {{ {' '.join(NAMES_F)} }}
\tdescription_category = administrative
\tdifficulty = {3 if c['rank'] != 'kingdom' else 2}
}}
""")
cs = ['# Ard Feainn start 1000: country placement (generated by dev/tools/apply_countries.py, doc 19)', 'current_age = age_1_traditions', '', 'countries = {', '\tcountries = {', '']
ds = ['dynasty_manager = {', '\tdefault_dynasty = { name = { name = default_dynasty } home = nilfgaard }\t#just for default coat of arms']
chs = ['character_db = {']
loc = ['l_english:']
for i, (t, c) in enumerate(countries.items()):
    cul, rel = dom[c['capital']]
    if t == 'NIL': rel = 'great_sun_religion'  # the ruling house keeps the minor cult (doc 02)
    L = c['locs']
    rows = [' '.join(L[j:j + 6]) for j in range(0, len(L), 6)]
    gov_extra = ''
    if t == 'NIL':
        gov_extra = """
\t\t\t# The Senate: an assembly where the nobles dominate (doc 06).
\t\t\tcentralization_vs_decentralization = -40
\t\t\taristocracy_vs_plutocracy = -50
\t\t\tparliament = {
\t\t\t\tparliament_type = assembly
\t\t\t}
"""
    cs.append(f"""\t{t} = {{
\t\town_control_core = {{
\t\t\t{chr(10) + chr(9) * 3}""".rstrip() + '\n' + '\n'.join('\t\t\t' + r for r in rows) + f"""
\t\t}}
\t\tinclude = "expl_eastern_europe"
\t\tcountry_rank = rank_{c['rank']}
\t\tstarting_technology_level = 3
\t\tgovernment = {{
\t\t\ttype = monarchy
\t\t\their_selection = cognatic_primogeniture
\t\t\truler = af_{t.lower()}_ruler\n{gov_extra}\t\t}}
\t\tcapital = {c['capital']}
\t\tdynasty = af_{t.lower()}_dynasty
\t}}
""")
    ds.append(f"""\taf_{t.lower()}_dynasty = {{
\t\tname = {{ name = af_{t.lower()}_dynasty }}
\t\tdynasty_name_type = location
\t\thome = {c['capital']}
\t\tmale_names = {{ {' '.join(NAMES_M[:3])} }}
\t\tfemale_names = {{ {' '.join(NAMES_F)} }}
\t}}""")
    if t == 'KOV':   # first prince Troyden (brother of Radovid I) is dead; the ruler is a placeholder descendant (written after the parent)
        chs.append(f"""\taf_troyden = {{
\t\tfirst_name = {{ name = name_troyden }}
\t\tculture = redanian
\t\treligion = melitele_religion
\t\tadm = 60 dip = 65 mil = 50
\t\tbirth_date = 925.1.1
\t\tdeath_date = 990.1.1
\t\tbirth = novigrad_loc
\t\tdynasty = af_kov_dynasty
\t}}""")
    chs.append(f"""\taf_{t.lower()}_ruler = {{
\t\tfirst_name = {{ name = {NAMES_M[i % len(NAMES_M)]} }}
\t\tculture = {cul}
\t\treligion = {rel}
\t\tadm = {45 + (i * 7) % 30} dip = {45 + (i * 11) % 30} mil = {45 + (i * 13) % 30}
\t\tbirth_date = {955 + i % 15}.{1 + i % 12}.1
\t\tbirth = {c['capital']}
\t\tdynasty = af_{t.lower()}_dynasty{chr(10) + chr(9) + chr(9) + 'father = af_troyden' if t == 'KOV' else ''}
\t\ttag = {t}
\t}}""")
    if t == 'MAH':
        # Doc 04 section 2.7: the ruler in 1000 is Hoog's father (placeholder name), who dies in 1068; the
        # canonical Elder Brouver Hoog (born about 870) then succeeds him. The son is written AFTER the parent.
        chs[-1] = chs[-1].replace('birth_date = ' + chs[-1].split('birth_date = ')[1].split('\n')[0], 'birth_date = 670.3.1\n\t\tdeath_date = 1068.6.1')
        chs.append(f"""\taf_brouver_hoog = {{
\t\tfirst_name = {{ name = name_brouver }}
\t\tculture = dwarf
\t\treligion = dwarven_religion
\t\tadm = 75 dip = 50 mil = 40
\t\tbirth_date = 870.9.1
\t\tbirth = {c['capital']}
\t\tdynasty = af_mah_dynasty
\t\tfather = af_mah_ruler
\t\ttag = MAH
\t}}""")
    loc += [f' {t}: "{c["name"]}"', f' {t}_ADJ: "{c["adj"]}"', f' af_{t.lower()}_dynasty: "{DYN_NAME.get(t, "House of " + c["name"])}"']
    if t == 'MAH': loc.append(' name_brouver: "Brouver"')
    if t == 'KOV': loc.append(' name_troyden: "Troyden"')
cs.append('\t}\n}')
ds.append('}'); chs.append('}')
with open('dev/data/country_plan.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['tag', 'name', 'rank', 'capital', 'culture', 'religion', 'locations', 'pop_k'])
    for t, c in countries.items():
        w.writerow([t, c['name'], c['rank'], c['capital'], *dom[c['capital']], len(c['locs']), round(sum(float(plan[l]['total']) for l in c['locs']))])
for t, c in countries.items(): print(f"{t} {c['name']:16s} {c['rank']:8s} cap={c['capital']:24s} locs={len(c['locs']):3d} pop={sum(float(plan[l]['total']) for l in c['locs']):6.0f}k {dom[c['capital']]}")
if W:
    open('ard-feainn/in_game/setup/countries/af_countries.txt', 'w', encoding='utf-8').write(BOM + '\n'.join(tags))
    S = 'ard-feainn/main_menu/setup/1000/'
    open(S + '10_countries.txt', 'w').write('\n'.join(cs) + '\n')
    open(S + '12_diplomacy.txt', 'w').write('# Ard Feainn start 1000 (generated by dev/tools/apply_countries.py)\ndiplomacy_manager = {\n\t# Kovir: appanage of Radovid I\'s brother Troyden (about 960-977, doc 19 section 4; date is a guess)\n\tdependency = {\n\t\tfirst = RDN\n\t\tsecond = KOV\n\t\tsubject_type = appanage\n\t\tstart_date = 970.1.1\n\t}\n}\n')
    open(S + '04_dynasties.txt', 'w').write('\n'.join(ds) + '\n')
    open(S + '05_characters.txt', 'w').write('\n'.join(chs) + '\n')
    open('ard-feainn/main_menu/localization/english/af_countries_l_english.yml', 'w', encoding='utf-8').write(BOM + '\n'.join(loc) + '\n')
    print('written')
