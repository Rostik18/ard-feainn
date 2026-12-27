#!/usr/bin/env python3
"""Apply doc 18 to the mod: cultures, culture groups, languages, religions, localization,
pops (06_pops.txt) and default culture/religion in location_templates.txt.
Run after plan_population.py:  python dev/tools/apply_cultures.py --write"""
import sys, re, csv, collections
sys.path.insert(0, 'dev/tools')
import plan_cultures as pc
W = '--write' in sys.argv
C = 'ard-feainn/in_game/common/'
BOM = '\ufeff'
RID = {'melitele': 'melitele_religion', 'kreve': 'kreve_religion', 'folk': 'folk_gods_religion',
       'freya': 'freya_religion', 'great_sun': 'great_sun_religion', 'elder': 'elder_religion',
       'dwarven': 'dwarven_religion', 'brokilon': 'brokilon_religion'}
# culture: (name, group, dialect, rgb)
CUL = {
 'temerian': ('Temerian', 'nordling_group', 'common_speech_dialect', (60, 90, 200)),
 'redanian': ('Redanian', 'nordling_group', 'common_speech_dialect', (190, 50, 50)),
 'kaedweni': ('Kaedweni', 'nordling_group', 'common_speech_dialect', (150, 150, 160)),
 'aedirnian': ('Aedirnian', 'nordling_group', 'common_speech_dialect', (220, 160, 40)),
 'lyrian': ('Lyrian', 'nordling_group', 'common_speech_dialect', (70, 140, 180)),
 'cintran': ('Cintran', 'nordling_group', 'common_speech_dialect', (230, 210, 90)),
 'cidarian': ('Cidarian', 'nordling_group', 'common_speech_dialect', (60, 150, 120)),
 'verdenese': ('Verdenese', 'nordling_group', 'common_speech_dialect', (110, 90, 170)),
 'velenese': ('Velenese', 'nordling_group', 'common_speech_dialect', (100, 120, 70)),
 'kovirian': ('Kovirian', 'nordling_group', 'common_speech_dialect', (40, 70, 120)),
 'caingornese': ('Caingornese', 'nordling_group', 'common_speech_dialect', (140, 190, 210)),
 'maechtish': ('Maechtish', 'nordling_group', 'common_speech_dialect', (170, 100, 60)),
 'halfling': ('Halfling', 'nordling_group', 'common_speech_dialect', (150, 190, 100)),
 'nilfgaardian': ('Nilfgaardian', 'alba_group', 'nilfgaardian_dialect', (200, 170, 40)),
 'ymlacian': ('Ymlacian', 'alba_group', 'nilfgaardian_dialect', (170, 140, 60)),
 'vicovaran': ('Vicovaran', 'alba_group', 'nilfgaardian_dialect', (180, 90, 50)),
 'etolian': ('Etolian', 'alba_group', 'nilfgaardian_dialect', (160, 120, 90)),
 'gemmeran': ('Gemmeran', 'alba_group', 'nilfgaardian_dialect', (200, 130, 70)),
 'gesoan': ('Gesoan', 'alba_group', 'nilfgaardian_dialect', (120, 150, 80)),
 'veldan': ('Veldan', 'alba_group', 'nilfgaardian_dialect', (90, 160, 100)),
 'ebbingian': ('Ebbingian', 'alba_group', 'nilfgaardian_dialect', (80, 130, 130)),
 'toussaintois': ('Toussaintois', 'alba_group', 'nilfgaardian_dialect', (150, 60, 110)),
 'nazairi': ('Nazairi', 'alba_group', 'nilfgaardian_dialect', (60, 120, 170)),
 'metinnese': ('Metinnese', 'metinnese_group', 'metinnese_dialect', (190, 190, 80)),
 'magturgan': ('Mag Turgan', 'metinnese_group', 'metinnese_dialect', (160, 160, 110)),
 'skelliger': ('Skelligan', 'insular_group', 'skellige_dialect', (50, 100, 150)),
 'aen_seidhe': ('Aen Seidhe', 'elder_group', 'hen_llinge_dialect', (110, 200, 110)),
 'dwarf': ('Dwarven', 'mountain_group', 'dwarven_dialect', (140, 100, 70)),
 'gnome': ('Gnomish', 'mountain_group', 'dwarven_dialect', (170, 130, 150)),
 'dryad': ('Dryad', 'woodland_group', 'hen_llinge_dialect', (40, 120, 50)),
}
ADJ = {'skelliger': 'Skelligan', 'dwarf': 'Dwarven', 'gnome': 'Gnomish', 'dryad': 'Dryad'}
NAMES = {'skelliger': 'Skelliger', 'dwarf': 'Dwarf', 'gnome': 'Gnome', 'dryad': 'Dryad', 'aen_seidhe': 'Aen Seidhe', 'halfling': 'Halfling'}
GROUPS = {'alba_group': 'Alba', 'nordling_group': 'Nordling', 'metinnese_group': 'Metinnese', 'insular_group': 'Insular',
          'elder_group': 'Elder', 'mountain_group': 'Mountain', 'woodland_group': 'Woodland'}
REL_LOC = {
 'kreve_religion': ('Cult of Kreve', 'Kreve', 'The sky father and thunder god of kings, knights and soldiers.', (90, 130, 220)),
 'folk_gods_religion': ('Old Gods of the Continent', 'Old Gods', 'Local gods and powers: Veyopatis, Pereplut, Verna, Lebioda and others.', (160, 140, 100)),
 'freya_religion': ('Faith of Freya', 'Freya', 'Freya, the great modron, and the gods of the sea; faith of the Skellige clans and the northern coasts.', (80, 150, 200)),
 'elder_religion': ('Elder Beliefs', 'Elder', 'Nature and ancestor reverence of the Aen Seidhe.', (120, 210, 150)),
 'dwarven_religion': ('Dwarven Beliefs', 'Dwarven', 'Craft and ancestor reverence of the mountain clans.', (170, 110, 60)),
 'brokilon_religion': ('Faith of the Ladies of the Woods', 'Brokilon', 'The forest faith of the dryads of Brokilon.', (40, 140, 60)),
}
LANG = {  # new languages
 'metinnese_language': ('Metinnese', 'uralic_language_family', 'metinnese_dialect', (190, 190, 80)),
 'skellige_language': ('Skellige Jargon', 'celtic_language_family', 'skellige_dialect', (50, 100, 150)),
 'dwarven_language': ('Dwarven Speech', 'germanic_language_family', 'dwarven_dialect', (140, 100, 70)),
}
def rw(path, txt):
    if W: open(path, 'w', encoding='utf-8').write(txt)
def build_cultures():
    t = [BOM + '# Ard Feainn cultures (doc 18; generated by dev/tools/apply_cultures.py)']
    for c, (n, g, d, col) in CUL.items():
        t.append(f"{c} = {{\n\tlanguage = {d}\n\n\tcolor = rgb {{ {col[0]} {col[1]} {col[2]} }}\n\n\ttags = {{ western_european_gfx european_gfx }}\n\n\topinions = {{\n\t}}\n\n\tculture_groups = {{\n\t\t{g}\n\t}}\n}}\n")
    rw(C + 'cultures/af_cultures.txt', '\n'.join(t))
    g = [BOM + '# Ard Feainn culture groups']
    for k in GROUPS:
        g.append(f"{k} = {{\n\tcountry_modifier = {{\n\t}}\n\tcharacter_modifier = {{\n\t}}\n\tlocation_modifier = {{\n\t}}\n}}\n")
    rw(C + 'culture_groups/af_culture_groups.txt', '\n'.join(g))
def build_languages():
    p = C + 'languages/af_languages.txt'; s = open(p, encoding='utf-8-sig').read()
    # Elder speech gets the pure elven dialect too
    if 'hen_llinge_dialect' not in s:
        i = s.index('\t\tnilfgaardian_dialect = {')
        s = s[:i] + """\t\then_llinge_dialect = {
\t\t\tmale_names = {
\t\t\t\tname_birger name_eric name_magnus name_albert name_arnold name_charles
\t\t\t}
\t\t\tfemale_names = {
\t\t\t\tname_catherine name_christine
\t\t\t}
\t\t\tdynasty_names = {
\t\t\t\taf_nil_dynasty
\t\t\t}
\t\t\tlowborn = {
\t\t\t\tAelirenn Eithne Filavandrel Francesca Iorveth
\t\t\t}
\t\t}
""" + s[i:]
    for k, (n, fam, dia, col) in LANG.items():
        if k + ' = {' in s: continue
        s += f"""
{k} = {{
\tcolor = rgb {{ {col[0]} {col[1]} {col[2]} }}

\tfamily = {fam}

\tmale_names = {{
\t\tname_birger name_eric name_magnus name_albert name_arnold name_charles
\t}}
\tfemale_names = {{
\t\tname_catherine name_christine
\t}}
\tpatronym_suffix_son = "patronym_suffix_swedish_son"
\tpatronym_suffix_daughter = "patronym_suffix_swedish_daughter"
\tlocation_prefix = "location_prefix_swedish"
\tdescendant_suffix = "descendant_suffix_swedish_male"

\tdialects = {{
\t\t{dia} = {{
\t\t\tmale_names = {{
\t\t\t\tname_birger name_eric name_magnus name_albert name_arnold name_charles
\t\t\t}}
\t\t\tfemale_names = {{
\t\t\t\tname_catherine name_christine
\t\t\t}}
\t\t\tdynasty_names = {{
\t\t\t\taf_swe_dynasty
\t\t\t}}
\t\t\tlowborn = {{
\t\t\t\tBran Dag Heymar Ragnar Svala
\t\t\t}}
\t\t}}
\t}}
}}
"""
    rw(p, BOM + s)
def build_religions():
    p = C + 'religions/af_religions.txt'; s = open(p, encoding='utf-8-sig').read()
    for rid, (n, adj, d, col) in REL_LOC.items():
        if rid + ' = {' in s: continue
        s += f"""
{rid} = {{
\tcolor = rgb {{ {col[0]} {col[1]} {col[2]} }}
\tgroup = witcher_faith_group

\treligious_aspects = 1

\tdefinition_modifier = {{
\t\tland_morale_modifier = 0.05
\t}}

\topinions = {{
\t}}

\ttags = {{ folk_european_gfx }}
}}
"""
    rw(p, BOM + s)
def build_loc():
    L = ['l_english:']
    for rid, nm, adj, d in [('great_sun_religion', 'Great Sun', 'Great Sun', 'A minor cult of the lower Alba that honours the Great Sun, Ard Feainn.'),
                            ('melitele_religion', 'Cult of Melitele', 'Melitean', 'The mother goddess in three aspects, the most widespread faith of the Nordlings.'),
                            ('eternal_fire_religion', 'Eternal Fire', 'Eternal Fire', 'A late faith of the north, born in Novigrad.')]:
        L += [f' {rid}: "{nm}"', f' {rid}_ADJ: "{adj}"', f' {rid}_desc: "{d}"']
    for rid, (n, adj, d, col) in REL_LOC.items():
        L += [f' {rid}: "{n}"', f' {rid}_ADJ: "{adj}"', f' {rid}_desc: "{d}"']
    L += [' witcher_faith_group: "Faiths of the Continent"', ' witcher_faith_group_ADJ: "Continental"', ' witcher_faith_group_desc: "The faiths of the Continent."']
    for g, n in GROUPS.items(): L += [f' {g}: "{n}"', f' {g}_ADJ: "{n}"']
    for c, (n, g, d, col) in CUL.items(): L += [f' {c}: "{NAMES.get(c, n)}"', f' {c}_ADJ: "{ADJ.get(c, n)}"']
    L += [' nilfgaardian_dialect: "Nilfgaardian"', ' elder_speech_language: "Elder Speech"', ' hen_llinge_dialect: "Hen Llinge"',
          ' common_speech_dialect: "Common Speech"', ' common_speech_language: "Common Speech"']
    for k, (n, fam, dia, col) in LANG.items(): L += [f' {k}: "{n}"', f' {dia}: "{n}"']
    rw('ard-feainn/main_menu/localization/english/af_religion_culture_l_english.yml', BOM + '\n'.join(L) + '\n')
def pops():
    rows = list(csv.DictReader(open('dev/data/population_plan.csv')))
    cp = collections.defaultdict(list)
    for o in pc.main(False): cp[o['location']].append(o)
    dom = {}; lines = ['locations = {']
    for r in sorted(rows, key=lambda r: r['location']):
        combos = collections.Counter()
        for o in cp[r['location']]:
            for rel, p in pc.REL[o['culture']].items(): combos[(o['culture'], RID[rel])] += o['share'] * p / 100
        tot = sum(combos.values()); big = {k: v / tot for k, v in combos.items() if v / tot >= 0.04}
        z = sum(big.values()); big = {k: v / z for k, v in big.items()}
        ccount = collections.Counter(); rcount = collections.Counter()
        for (c, rl), w in combos.items(): ccount[c] += w; rcount[rl] += w
        dom[r['location']] = (ccount.most_common(1)[0][0], rcount.most_common(1)[0][0])
        lines.append(f"\t{r['location']} = {{")
        for t in ('nobles', 'clergy', 'burghers', 'peasants'):
            s = float(r[t])
            for (c, rl), w in sorted(big.items(), key=lambda x: -x[1]):
                if s * w >= 0.001:
                    lines.append(f"\t\tdefine_pop = {{ culture = {c} religion = {rl} type = {t} size = {s * w:.3f} }}")
        lines.append('\t}')
    lines.append('}')
    rw('ard-feainn/main_menu/setup/1000/06_pops.txt', '\n'.join(lines) + '\n')
    p = 'ard-feainn/in_game/map_data/location_templates.txt'
    s = open(p, encoding='utf-8').read(); n = 0
    def rep(m):
        nonlocal n
        name = m.group(1)
        if name not in dom: return m.group(0)
        n += 1; return m.group(0).replace('religion = catholic culture = custom_culture', f'religion = {dom[name][1]} culture = {dom[name][0]}')
    s = re.sub(r'^(\S+) = \{[^\n]*religion = catholic culture = custom_culture[^\n]*\}', rep, s, flags=re.M)
    rw(p, s); print('templates updated', n, 'pops locations', len(rows))
    # custom_culture stays defined; allow it to have no pops
    p = C + 'cultures/pmg_cultures.txt'; s = open(p, encoding='utf-8-sig').read()
    if 'suppress_no_pops_error' not in s: s = s.replace('\topinions = {', '\tsuppress_no_pops_error = yes\n\topinions = {', 1); rw(p, BOM + s)
build_cultures(); build_languages(); build_religions(); build_loc(); pops()
print('write' if W else 'dry run')
