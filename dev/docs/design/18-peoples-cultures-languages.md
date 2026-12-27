# 18. Peoples, cultures, languages and religions: population model for 1000

Status: draft for owner review (Dec 2026). Extends doc 05 (concepts) with numbers; totals come from doc 16
(about 3.0 million (reduced from 5.28M by owner decision, 28 Dec 2026) people). Data: `dev/data/culture_plan.csv`; generator: `dev/tools/plan_cultures.py`.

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
| Humans, Northern (Nordlings) | temerian, redanian, kaedweni, aedirnian, lyrian, cintran, cidarian, verdenese, velenese, kovirian, caingornese, maechtish | Term "Nordlings" is mostly Nilfgaardian. Only Rivians (Rivs), Vizimans, Caingornese, Barefielders and Kerack people are named `[fan]`. Common Speech `[fan]` | ~36% |
| Humans, Insular | skelliger | Clans, Freya, Skellige jargon of Hen Llinge `[fan]` | 0.5% |
| Humans, Southern and Eastern fringe | nilfgaardian, ymlacian, vicovaran, etolian, gemmeran, gesoan, veldan, toussaintois, nazairi, metinnese, magturgan | Names of lands are canon, names of peoples are `[mod]` | ~46% |
| Elves (Aen Seidhe) | aen_seidhe | Hen Llinge; Dol Blathanna and Kaedwen foothills last free lands (13th c.) `[fan]`; at 1000 they are more widespread | 10.4% |
| Dwarves | dwarf | Mahakam clans, Dwarven Speech, smiths and bankers in cities `[fan]` | 2.2% |
| Gnomes | gnome | Mahakam and Tir Tochair `[fan]` | 1.6% |
| Halflings | halfling | Assimilated in human settlements `[fan]` | 2.3% |
| Dryads | dryad | Brokilon only `[books]` | 0.1% |

Not modelled in phase 1 (no land on the map): Aen Elle (left through the Sphere), Zerrikanians, Ofiri,
Zangvebari, sirens, nereids, bruxae and other monsters.
Non-humans are **16.5%** in total (about one in six). Owner decision (27 Dec 2026): at 1000 the Landings are only
~240 years old, so native peoples are much more numerous than in the late period, humans are fewer and
some lands are still thinly settled (Velda valley population halved). Persecution starts only in the
13th century `[fan]`. Elves are 15 to 18% in Aedirn, Kaedwen, Nilfgaard and Toussaint (Nilfgaard's own roots
are partly Black Seidhe `[fan]`).

## 2. Cultures: size and homeland

Population in thousands at 1000 (sum 2,998k). Share = percent of mod total.

| Culture | Pop (k) | % | Homeland | Confidence |
|---|---|---|---|---|
| aen_seidhe | 311 | 10.4 | everywhere; 86% of Dol Blathanna, 15 to 18% of Aedirn, Kaedwen, Nilfgaard and Toussaint | Medium |
| temerian | 279 | 9.3 | maribor, vizima, carcano | Medium |
| nilfgaardian | 263 | 8.8 | winneburg, lower_alba, rowan | Medium |
| redanian | 217 | 7.3 | knotgrass, tretogor, gelibol | Medium (includes Novigrad) |
| cintran | 207 | 6.9 | riverdell, cintra, armush | Low |
| toussaintois | 205 | 6.8 | glevitzingen, beauclair, fiery_mountains_foothills | Low |
| gesoan | 124 | 4.1 | glyswen, amarillo, sarda | Low |
| gemmeran | 123 | 4.1 | gemmera, baccala | Low |
| metinnese | 120 | 4.0 | north_metinna, south_metinna, thurn | Low |
| vicovaran | 117 | 3.9 | vicovaro, baccala, winneburg | Low |
| etolian | 111 | 3.7 | etolia, baccala | Low |
| aedirnian | 100 | 3.3 | vengerberg, upper_aedirn, asheberg | Low |
| ymlacian | 89 | 3.0 | ymlac | Low |
| kaedweni | 87 | 2.9 | beaches_fields, gwenllech_lixela, shaerrawedd | Low |
| veldan | 76 | 2.5 | lete, salm, claremont | Low |
| halfling | 68 | 2.3 | towns and farms everywhere | Low |
| dwarf | 64 | 2.2 | Mahakam, craftsmen in cities | Medium |
| lyrian | 52 | 1.7 | lyria, rivia, sodden | Low |
| gnome | 47 | 1.6 | Mahakam, Tir Tochair, cities | Low |
| verdenese | 46 | 1.5 | verden, bremervoord, kerack | Low |
| nazairi | 45 | 1.5 | nazair, tergano | Low |
| magturgan | 44 | 1.5 | mag_turga, sudduth, tergano | Low |
| kovirian | 41 | 1.4 | lan_exeter, narok, poviss | Low |
| caingornese | 39 | 1.3 | creyden, caingorn, yamurlak | Low |
| maechtish | 39 | 1.3 | thurn, maecht, jealousy | Low |
| cidarian | 33 | 1.1 | cidaris, verden, kerack | Low |
| ebbingian | 16 | 0.5 | ebbing | Low |
| velenese | 15 | 0.5 | velen | Low |
| skelliger | 14 | 0.5 | east_skellige, verden, west_skellige | High on identity, Low on numbers |
| dryad | 3 | 0.1 | Brokilon | High |

Notes:
- Novigradian was dropped (owner: same people as the northern kingdoms); Novigrad is Redanian.
- Velda valley is split: `ebbingian` (Ebbing province) and `veldan` (Claremont, Lete, Salm); both thinly settled.
- Skellige is tiny because its islands are barren with few locations, which matches canon `[fan]`.
- Dwarves in Mahakam are 82% of the province (only 5k people in Mahakam in total: five locations are
  impassable wasteland and the rest are holds). Most dwarves and gnomes live as craftsmen in human towns.
- Cultures marked `ymlacian`, `etolian`, `gemmeran`, `vicovaran`, `veldan`, `gesoan`, `toussaintois`,
  `magturgan`, `maechtish`, `cidarian`, `velenese` are **proposed names for peoples that canon does not give**.
  They can be merged if that proves too many (see section 6).

## 3. Population by area

| Area | Pop (k) | Dominant cultures |
|---|---|---|
| nilfgaard_area | 438 | nilfgaardian 57%, ymlacian 20%, aen_seidhe 16% |
| etolian_plain_area | 431 | gemmeran 29%, vicovaran 26%, etolian 26% |
| temeria_area | 345 | temerian 80%, aen_seidhe 5%, velenese 4% |
| gorgon_area | 290 | toussaintois 71%, aen_seidhe 15%, dwarf 4% |
| redania_area | 243 | redanian 85%, aen_seidhe 7%, dwarf 2% |
| cintra_area | 231 | cintran 85%, lyrian 6%, aen_seidhe 6% |
| aedirn_area | 179 | aedirnian 56%, lyrian 21%, aen_seidhe 18% |
| yelena_area | 168 | metinnese 33%, nazairi 27%, magturgan 26% |
| geso_area | 141 | gesoan 88%, aen_seidhe 8%, halfling 2% |
| maecht_area | 116 | metinnese 55%, maechtish 34%, aen_seidhe 7% |
| kaedwen_area | 108 | kaedweni 79%, aen_seidhe 15%, dwarf 3% |
| coast_kingdoms_area | 108 | verdenese 43%, cidarian 31%, skelliger 13% |
| velda_valley_area | 105 | veldan 73%, ebbingian 15%, aen_seidhe 8% |
| hengfors_league_area | 48 | caingornese 82%, aen_seidhe 8%, kovirian 4% |
| kovir_area | 48 | kovirian 83%, aen_seidhe 10%, dwarf 3% |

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
| melitele | 1188 | 39.6 |
| folk | 890 | 29.7 |
| elder | 295 | 9.9 |
| kreve | 268 | 9.0 |
| great_sun | 150 | 5.0 |
| dwarven | 112 | 3.7 |
| freya | 92 | 3.1 |
| brokilon | 3 | 0.1 |

Regional shape: Melitele is strongest in Temeria and Ellander (70% of Temerians); Kreve is strongest among
Kaedweni, Redanian and Kovirian courts (35 to 40%); Freya in Skellige (90%), Cidaris (40%) and Caingorn (35%);
the Great Sun is concentrated at 15 to 25% in Nilfgaard and Ymlac.

## 6. Owner decisions (27 Dec 2026)

- Religions as modelled (section 5): kept. Nilfgaard's faith split stays 25% Great Sun / 40% Melitele / 35% folk.
- The 11 invented southern/steppe cultures stay as they are.
- Novigradian removed: Novigrad is Redanian.
- Toussaint is one cultural group (mountain-locked) with a sizeable elven minority (15%).
- Velda and Ebbing are separate cultures, thinly populated.
- Year-1000 balance: more native peoples (elves 10.4%), fewer humans.
- Still open: slaves in Nilfgaard come later as a pop-type rule (doc 16).

## 7. Applied to the mod (28 Dec 2026)

`dev/tools/apply_cultures.py --write` generated: `af_cultures.txt` (29 cultures), culture groups, languages (added Metinnese, Skellige jargon, Dwarven, Hen Llinge dialect), six new religions, localization, `06_pops.txt` (each location split by culture and faith) and the default culture/religion in `location_templates.txt`. Total population is now about 3.0 million (`POP_SCALE` in `plan_population.py`). Language dialects are shared inside each group for now.

## 7b. Earlier note (done)

Write the cultures into `af_cultures.txt` and languages into `af_languages.txt`, and replace
`custom_culture`/`catholic` in `06_pops.txt` with the dominant culture and religion per location
(split into several pop entries for minorities).

## 8. Sources

`[books]`: Sapkowski's novels (non-human places, Brokilon, Novigrad population). `[fan]`: Witcher wiki pages on
Nordlings, Skellige, Aen Seidhe, Mahakam, Toussaint, Kovir; World Anvil fan articles on Nilfgaard and Nazair
(Low confidence). `[mod]`: all numbers.
