# 18. Peoples, cultures, languages and religions: population model for 1000

Status: draft for owner review (Dec 2026). Extends doc 05 (concepts) with numbers; totals come from doc 16
(about 5.29 million people). Data: `dev/data/culture_plan.csv`; generator: `dev/tools/plan_cultures.py`.

## 0. The honest base line

Research result: **no canonical population figure or demographic percentage exists** for the Witcher
world (books, games, encyclopedias, wiki). The only anchors are:
- Novigrad about 30,000 people `[books]` (13th century), Nilfgaard "a million" `[books]`, Low confidence;
- an army of about 320,000 in the Second Northern War `[fan]`;
- real Europe in 1000 as a scale model (about 38 million in total, 80 to 90 per cent rural).

So everything below is a **reasoned model**, tagged `[mod]`. Canon is used for *relative* weights only
(who is rare, who is common, where each people lives). Lore beats the numbers: if the owner knows a better
source, change the shares in `plan_cultures.py` and regenerate.

## 1. Kinds of people (races)

EU5 has no race concept (checked in game files, doc 05), so each people is a culture.

| Kind | Cultures | Canon | Share of 1000 population |
|---|---|---|---|
| Humans, Northern (Nordlings) | temerian, redanian, novigradian, kaedweni, aedirnian, lyrian, cintran, cidarian, verdenese, velenese, kovirian, caingornese, maechtish | Term "Nordlings" is mostly Nilfgaardian. Only Rivians (Rivs), Vizimans, Caingornese, Barefielders and Kerack people are named `[fan]`. Common Speech `[fan]` | ~38% |
| Humans, Insular | skelliger | Clans, Freya, Skellige jargon of Hen Llinge `[fan]` | 0.5% |
| Humans, Southern and Eastern fringe | nilfgaardian, ymlacian, vicovaran, etolian, gemmeran, gesoan, veldan, toussaintois, nazairi, metinnese, magturgan | Names of lands are canon, names of peoples are `[mod]` | ~55% |
| Elves (Aen Seidhe) | aen_seidhe | Hen Llinge; Dol Blathanna and Kaedwen foothills last free lands (13th c.) `[fan]`; at 1000 they are more widespread | 4.0% |
| Dwarves | dwarf | Mahakam clans, Dwarven Speech, smiths and bankers in cities `[fan]` | 1.1% |
| Gnomes | gnome | Mahakam and Tir Tochair `[fan]` | 0.7% |
| Halflings | halfling | Assimilated in human settlements `[fan]` | 1.0% |
| Dryads | dryad | Brokilon only `[books]` | 0.1% |

Not modelled in phase 1 (no land on the map): Aen Elle (left through the Sphere), Zerrikanians, Ofiri,
Zangvebari, sirens, nereids, bruxae and other monsters.
Non-humans are **6.8%** in total, i.e. one in fifteen. They are higher than in the late period because
persecution starts only in the 13th century `[fan]`.

## 2. Cultures: size and homeland

Population in thousands at 1000 (sum 5,289k). Share = percent of mod total.

| Culture | Pop (k) | % | Homeland provinces (area) | Confidence |
|---|---|---|---|---|
| nilfgaardian | 522 | 9.9 | Nilfgaard, Lower Alba, Rowan, Winneburg | Medium (canon: core is small, `[fan]` mixed with Black Seidhe) |
| temerian | 509 | 9.6 | Temeria area, Vizima, Maribor, Ellander | Medium |
| toussaintois | 419 | 7.9 | Gorgon area: Beauclair, Ravello, Glevitzingen, Mount Gorgon | Low (only wine, knights, dukes) |
| redanian | 376 | 7.1 | Tretogor, Oxenfurt, Knotgrass, Gelibol, Murivel | Medium |
| cintran | 375 | 7.1 | Cintra, Armush, Attre, Riverdell, Strept, Sodden | Medium |
| veldan | 330 | 6.2 | Velda valley: Claremont, Ebbing, Lete, Salm | Low |
| gemmeran | 238 | 4.5 | Gemmera | Low |
| gesoan | 229 | 4.3 | Geso: Amarillo, Glyswen, Magne Pass, Sarda | Low |
| vicovaran | 224 | 4.2 | Vicovaro | Low |
| etolian | 221 | 4.2 | Etolia, Baccala | Low |
| metinnese | 215 | 4.1 | North and South Metinna | Medium (nomads become traders `[fan]`) |
| aen_seidhe | 210 | 4.0 | everywhere, 86% in Dol Blathanna | Medium |
| aedirnian | 201 | 3.8 | Aedirn area (Vengerberg, Hushberg, Asheberg) | Medium |
| ymlacian | 179 | 3.4 | Ymlac | Low |
| kaedweni | 170 | 3.2 | Kaedwen | Medium |
| lyrian | 96 | 1.8 | Lyria, Rivia | Medium (Rivs `[fan]`) |
| verdenese | 87 | 1.6 | Verden, Bremervoord, Kerack | Low |
| nazairi | 85 | 1.6 | Nazair | Medium (fan lore on coast vs highland clans) |
| magturgan | 84 | 1.6 | Mag Turga, Sudduth, Tergano | Low |
| kovirian | 79 | 1.5 | Kovir, Poviss, Pont Vanis, Narok, Lan Exeter | Medium |
| maechtish | 76 | 1.4 | Maecht, Thurn, Jealousy | Low |
| caingornese | 73 | 1.3 | Hengfors League: Caingorn, Creyden, Barefield | Medium |
| cidarian | 57 | 1.1 | Cidaris | Low |
| dwarf | 56 | 1.1 | Mahakam, craftsmen in cities | Medium |
| halfling | 55 | 1.0 | towns and farms everywhere | Low |
| gnome | 36 | 0.7 | Mahakam, Tir Tochair | Low |
| novigradian | 27 | 0.5 | Novigrad (city culture, optional) | Low |
| velenese | 26 | 0.5 | Velen marshes | Low |
| skelliger | 25 | 0.5 | West and East Skellige (the isles hold few locations) | High on identity, Low on numbers |
| dryad | 4 | 0.1 | Brokilon | High |

Notes:
- Skellige is tiny because its islands are barren with few locations, which matches canon `[fan]`.
- Dwarves in Mahakam are 82% of the province (only 5k people in Mahakam in total: five locations are
  impassable wasteland and the rest are holds). Most dwarves and gnomes live as craftsmen in human towns.
- Cultures marked `ymlacian`, `etolian`, `gemmeran`, `vicovaran`, `veldan`, `gesoan`, `toussaintois`,
  `magturgan`, `maechtish`, `cidarian`, `velenese` are **proposed names for peoples that canon does not give**.
  They can be merged if that proves too many (see section 6).

## 3. Population by area

| Area | Pop (k) | Dominant cultures |
|---|---|---|
| nilfgaard | 748 | nilfgaardian 66%, ymlacian 24%, elves 6% |
| etolian_plain | 735 | gemmeran 32%, etolian 30%, vicovaran 29% |
| temeria | 589 | temerian 85%, velenese 4% |
| gorgon (Toussaint region) | 495 | toussaintois 85% |
| redania | 415 | redanian 86%, novigradian 7% |
| cintra | 395 | cintran 90% |
| velda_valley | 346 | veldan 95% |
| aedirn | 306 | aedirnian 65%, lyrian 23%, elves 9% |
| yelena | 287 | metinnese 35%, nazairi 30%, magturgan 29% |
| geso | 240 | gesoan 95% |
| maecht | 199 | metinnese 57%, maechtish 38% |
| kaedwen | 185 | kaedweni 91%, elves 6% |
| coast_kingdoms | 184 | verdenese 47%, cidarian 31%, skelliger 13% |
| hengfors_league | 82 | caingornese 89% |
| kovir | 81 | kovirian 93% |

The South has more people than the North because the mod map places the dense, warm Alba and Etolian plains in
the south, as in doc 16.

## 4. Languages

Rule: language = what EU5 uses for acceptance costs, so it follows language families (doc 05, section 2).

| Language | Spoken by | Family | Source |
|---|---|---|---|
| Common Speech (northern dialects: Temerian, Redanian, Kaedweni, Aedirnian, Cintran, Caingornese, Kovirian, Verdenese) | all Nordling cultures | Common | `[fan]` |
| Alban-Southern group (Nilfgaardian, Ymlacian, Etolian, Gemmeran, Vicovaran, Gesoan, Toussaintois, Veldan, Nazairi) | southern cultures | Alba, **related to Elder Speech** (Nilfgaardian "partly Elven") | `[fan]` Medium |
| Metinnese (Markee) and Mag Turgan | steppe and Yelena | own, close to Alba group | `[mod]` Low |
| Skellige jargon | Skelligers | Elder-derived, Norse flavour | `[fan]` |
| Hen Llinge (Elder Speech) | Aen Seidhe, dryads (sung) | Elder | `[books]` |
| Dwarven Speech | dwarves, gnomes | Mountain | `[fan]`, almost nothing in canon |
| Halflings | speak the language of their host | | `[fan]` |

Mod mapping: one language *per group* (about 6), with dialect-level cultures sharing it. Fewer languages cost
less work. Proposed: `af_common`, `af_alban`, `af_metinnese`, `af_skellige`, `af_elder`, `af_dwarven`.

## 5. Religions

Defined in doc 05 (Melitele, Kreve, local folk gods as one faith group, Freya, Great Sun as a minor cult,
Elder, Dwarven, Brokilon; Eternal Fire only after 1260). Model per culture is in `plan_cultures.py` (`REL`).
Result for the whole map:

| Religion | Followers (k) | % |
|---|---|---|
| Melitele | 2,281 | 43.1 |
| Local folk gods / pantheon | 1,733 | 32.8 |
| Kreve | 521 | 9.9 |
| Great Sun (minor cult) | 292 | 5.5 |
| Elder faith | 200 | 3.8 |
| Freya / Skellige gods | 164 | 3.1 |
| Dwarven | 93 | 1.8 |
| Brokilon | 4 | 0.1 |

Regional shape: Melitele is strongest in Temeria and Ellander (70% of Temerians); Kreve is strongest among
Kaedweni, Redanian and Kovirian courts (35 to 40%); Freya in Skellige (90%), Cidaris (40%) and Caingorn (35%);
the Great Sun is concentrated at 15 to 25% in Nilfgaard and Ymlac.

## 6. Open questions for the owner

1. **Nilfgaard's faith at 1000.** Great Sun is a minor cult, so I give Nilfgaardians 25% Great Sun,
   40% Melitele, 35% folk gods. If a source says the Alba valley worshipped something else (or that
   Melitele was not there), change `REL['nilfgaardian']`.
2. **Number of southern cultures.** Eleven proposed southern/steppe cultures are invented. Which are
   distinct enough to keep? A cheap alternative is to merge Etolian, Gemmeran and Vicovaran into
   one "Etolian-Plain" culture.
3. **Novigradian** as its own culture (27k, optional) or merge into Redanian?
4. **Toussaint** has 495k people: is it right that the Gorgon area is one culture, "Toussaintois"?
5. **Ebbing / Velda valley:** one culture `veldan`, or separate Ebbing, Claremont and Lete?
6. **Non-human share:** 6.8% is my estimate; if you find hints (pogroms, elf villages) for a different
   ratio, tell me.
7. **Slaves:** Nilfgaard slavery is applied later as a pop-type rule (doc 16), not as a culture.

## 7. Next step if approved

Write the cultures into `af_cultures.txt` and languages into `af_languages.txt`, and replace
`custom_culture`/`catholic` in `06_pops.txt` with the dominant culture and religion per location
(split into several pop entries for minorities).

## 8. Sources

`[books]`: Sapkowski's novels (non-human places, Brokilon, Novigrad population). `[fan]`: Witcher wiki pages on
Nordlings, Skellige, Aen Seidhe, Mahakam, Toussaint, Kovir; World Anvil fan articles on Nilfgaard and Nazair
(Low confidence). `[mod]`: all numbers.
