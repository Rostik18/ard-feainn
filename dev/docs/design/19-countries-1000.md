# 19. Countries at 1000

Status: applied (28 Dec 2026). Generator: `dev/tools/apply_countries.py`; data: `dev/data/country_plan.csv`.
Basis: doc 02 (polities), doc 11 (geography). Owner decisions: all states at once; **Kovir, Poviss and Lan Exeter
are part of Redania** (appanage, as in doc 02); Skellige starts as seven clan jarldoms (the player can unite them).

## Result

38 tags, all 454 passable locations owned exactly once. Impassable locations stay unowned.
Ownership is by province; the only location-level split is Skellige.

| Tag | Name | Rank | Capital | Culture | Faith | Locations | Pop (k) |
|---|---|---|---|---|---|---|---|
| NIL | Nilfgaard | kingdom | nilfgaard | nilfgaardian | melitele | 12 | 257 |
| RWN | Rowan | duchy | darn_rowan_loc | nilfgaardian | melitele | 3 | 58 |
| YML | Ymlac | kingdom | darn_ymlac | ymlacian | melitele | 6 | 123 |
| ETL | Etolia | kingdom | etolia_west_steppe | etolian | melitele | 9 | 171 |
| GEM | Gemmera | kingdom | gemmera | gemmeran | melitele | 6 | 138 |
| VIC | Vicovaro | kingdom | vicovaro | vicovaran | melitele | 6 | 121 |
| TOU | Toussaint | duchy | beauclair | toussaintois | melitele | 40 | 260 |
| TIR | Tir Tochair | county | tir_tochair_mountains_hills_loc_02 | toussaintois | melitele | 5 | 30 |
| GES | Geso | kingdom | sarda | gesoan | melitele | 17 | 141 |
| MAE | Maecht | kingdom | maecht | maechtish | folk_gods | 10 | 72 |
| MET | Metinna | kingdom | metinna | metinnese | folk_gods | 15 | 97 |
| NAZ | Nazair | kingdom | nazair_hills_loc_01 | nazairi | folk_gods | 8 | 52 |
| MGT | Mag Turga | kingdom | mag_deira | magturgan | folk_gods | 15 | 64 |
| EBB | Ebbing | kingdom | ebbing_valley_west | ebbingian | folk_gods | 4 | 19 |
| VDA | Velda | kingdom | claremont | veldan | melitele | 21 | 85 |
| TMX | Temeria | kingdom | vizima_loc | temerian | melitele | 52 | 306 |
| BRU | Brugge | duchy | brugge | temerian | melitele | 7 | 36 |
| MAH | Mahakam | kingdom | brouver_hoog_castle_loc | dwarf | dwarven | 8 | 3 |
| RDN | Redania | kingdom | tretogor | redanian | melitele | 53 | 290 |
| AED | Aedirn | kingdom | vengerberg_loc | aedirnian | melitele | 20 | 131 |
| LYR | Lyria | duchy | lyria | lyrian | melitele | 4 | 21 |
| RIV | Rivia | duchy | rivia | lyrian | melitele | 5 | 21 |
| DOL | Dol Blathanna | duchy | lower_posada | aen_seidhe | elder | 4 | 6 |
| KAE | Kaedwen | kingdom | ard_carraigh | kaedweni | kreve | 33 | 108 |
| HEN | Hengfors League | duchy | hengfors | caingornese | freya | 21 | 48 |
| CIN | Cintra | kingdom | cintra_loc | cintran | melitele | 27 | 198 |
| SOD | Sodden | duchy | sodden_mountains_loc | cintran | melitele | 3 | 34 |
| VRD | Verden | kingdom | hamm | verdenese | melitele | 11 | 54 |
| BRK | Brokilon | county | duen_canell | dryad | brokilon | 5 | 6 |
| CDR | Cidaris | kingdom | cidaris | cidarian | freya | 6 | 23 |
| KRK | Kerack | duchy | ansegis | verdenese | melitele | 5 | 17 |
| ACR | Clan an Craite | county | kaer_trolde | skelliger | freya | 2 | 2 |
| TUI | Clan Tuirseach | county | an_skellig | skelliger | freya | 2 | 2 |
| HEY | Clan Heymaey | county | hindersfiall | skelliger | freya | 2 | 1 |
| BRV | Clan Brokvar | county | aringbjorn | skelliger | freya | 2 | 0 |
| DRU | Clan Drummond | county | fyresdal_loc | skelliger | freya | 2 | 1 |
| TOR | Clan Tordarroch | county | undvik | skelliger | freya | 2 | 1 |
| DIM | Clan Dimun | county | spikeroog | skelliger | freya | 1 | 0 |

## Choices that need lore review

- Nilfgaard (NIL) holds nilfgaard, lower_alba and winneburg (the Senate is an `assembly` parliament). It is the largest
  southern state, which is probably more than "a tiny kingdom": Rowan and Ymlac are separate to shrink it.
- Toussaint (TOU) takes every mountain province of the Gorgon area except Tir Tochair (gnomish holds, TIR).
- The Skellige clan seats are low confidence `[games]`/`[fan]`: an Craite at Kaer Trolde, Tuirseach at An Skellig, and the rest guessed.
- Kerack city lies in the Cidaris province, so Cidaris owns it and Kerack (KRK) holds the other four locations. Move the city if needed.
- All governments are plain `monarchy`; Hengfors League, the Skellige clans and Mahakam should get fitting governments later.
- Rulers and dynasties are **placeholders** (generic names from the Scandinavian pool, ruler's culture and faith from the capital;
  the ruler of Nilfgaard follows the Great Sun). Real names come with doc 04.
- Not placed: far East and South (Zerrikania, Ofir, Zangvebar), per doc 02.
- `af_seven_years_war.txt` now uses `location:novigrad_loc`.

## Lore notes from the owner (28 Dec 2026)

- **Mahakam (MAH):** the capital is `brouver_hoog_castle_loc` (Mount Carbon). Decided: in 1000 the Elder is Brouver Hoog's unnamed father (born 670, dies 1068.6.1 via `death_date`); Brouver (born 870) is his heir and succeeds then (doc 04, section 2.7). Dynasty name: Hoog.
- **Redania (RDN):** the founder **Sambuk** is a legendary ancestor, not the ruler in 1000. The dynasty can carry his name. Desmond and Kerbin are the other two legendary first human rulers; their realms are not yet identified.
- Both notes are also in doc 04, sections 2.4 and 4.

## 4. Dynasty and ruler lore from the owner (2026-12-29)

The owner pasted dynasty summaries (an AI-written text, so every line is `[fan]`, Low–Medium until checked against the books or the wiki). Detailed rows are in doc 04, sections 2.3, 2.4, 2.5 and 2.8.

**Implemented** (`apply_countries.py`, `DYN_NAME`): dynasty names **House of Sambuk** (RDN), **House of Desmond** (TMX), **House of the Unicorn** (KAE).

**Not implemented, deliberately.** The text gives no ruler for the year 1000: it dates only Radovid I (959–977, so his son Dambor the Black may be on the throne in 1000, but that is an inference), Foltest (1231–1271) and Radovid V (born 1255). Rulers of RDN, TMX and KAE stay placeholders. To set Redania, the owner picks: Dambor the Black as ruler with Radovid I as a dead father (`death_date = 977`), written parent first.

**Conflicts to settle**
- Kovir: the text says Radovid I gave Kovir to his brother **Troyden**, who became its first prince (so about 959–977, before the start), and independence came through the *First Exeter Treaty* in **1060**. Doc 04 says Radovid III taxed Kovir in the 1140s, which caused independence. Both cannot hold. Doc 19 keeps Kovir inside Redania in 1000, which fits the 1060 date but not a prince Troyden already ruling it; a separate Kovir tag (a Redanian appanage under Troyden's line) would fit the new text better.
- Radovid V: born 1255 (text) or about 1254 (doc 04).
- Kovir's later dynasty is written *Tyssen* / *Thyssen* / *Tissen* in different sources; Tankred and Esterad belong to the book period.

### 4.1 Decision: Kovir becomes a satellite of Redania (owner, 2026-12-29)

Resolves the Kovir conflict above in favour of the pasted text. New tag **KOV** (Kovir, duchy rank, capital `lan_exeter`, provinces `lan_exeter`, `narok`, `pont_vanis`, `poviss`, `velhad`; 24 locations, about 48k people, Kovirian culture, Kreve faith) is an **appanage** of Redania (`12_diplomacy.txt`: `dependency = { first = RDN second = KOV subject_type = appanage start_date = 970.1.1 }`, the date is a guess inside Radovid I's reign 959-977; the syntax follows the [EU5 wiki Setup modding](https://eu5.paradoxwikis.com/Setup_modding) and is untested in game). Dynasty **House of Troyden**. The founder **Troyden** (`af_troyden`, born 925, died 990; both dates invented, Low) is a dead Redanian-born prince; the ruler `af_kov_ruler` (placeholder name, born 959) is his son. Redania (RDN) keeps 30 locations (about 243k). Kovir is not yet independent: the 1060 Exeter Treaty is the event that should free it (to do). The earlier remark in section 1 that Kovir is part of Redania is superseded.
