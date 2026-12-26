# 05. Cultures, languages and religions

Status: first draft. Scope: the year 1000 start and the following ~270 years.
Tags: `[books]`, `[games]`, `[fan]` (wiki, unverified), `[mod]` (our decision).
Confidence: High / Medium / Low. EU5 mapping: Verified / To verify / Risk.

Related: [02-world-state-1000.md](02-world-state-1000.md) (polities, short culture and religion tables),
[03-mechanics.md](03-mechanics.md) (EU5 technical foundation), [04-characters.md](04-characters.md),
[12-real-world-analogues.md](12-real-world-analogues.md) (real-world parallels and vanilla graphics reuse).

---

## 1. Core problem

Canon describes cultures and faiths as they are in the 13th century. For 1000 we have almost nothing.
Three consequences:

1. Most **culture names do not exist in canon**. Temerians, Redanians, Kaedweni and so on are modern
   political labels. At 1000 the Northern kingdoms are young (Landings began in the 760s), so we treat them as
   **regional sub-cultures of one Nordling group** that slowly drift apart `[mod]`.
2. Religions are **loose and decentralised** (Nordling pantheon). EU5 expects religions with clear
   identities. We have to group many gods into a few playable faiths `[mod]`.
3. The late-game faiths (Eternal Fire, a state Great Sun) must **appear during play**, not exist at the start.

---

## 2. Languages

| Language | Speakers | Notes | Source / confidence |
|---|---|---|---|
| **Elder Speech (Hen Llinge)** | Aen Seidhe, Aen Elle, mages and scholars; sung forms among dryads, sirens, nereids | Celtic-flavoured. Nilfgaardian, Skellige and Zerrikanian dialects are said to derive from it. | `[books]` High |
| **Common Speech** | Nordlings; later most of the Continent | Created by the Nordlings from the languages of settlers and non-human neighbours. Several dialects; two scripts (First Runes, a modern alphabet). One wiki claims it is "endangered or possibly dead" in the encyclopedia frame. | `[fan]` Medium |
| **Nilfgaardian (Nilfgaardian dialect)** | Nilfgaard and its subjects | Related to Elder Speech; sounds partly Elven. Words like "thu" (you). | `[fan]` Medium |
| **Skellige dialect** | Skelligers | A dialect rooted in Elder Speech; Norse-flavoured naming. | `[fan]` Medium |
| **Dwarvish** | Dwarves and gnomes | Almost nothing in canon. Short word list at most. | `[mod]` Low |
| **Zerrikanian and other eastern tongues** | Far East | Out of scope for phase 1. | `[fan]` Low |

**Design note.** EU5 gives every culture a language. Sharing a language or culture group makes accepting
another culture cheaper (see section 7). That is useful for us:

- Nordling regional cultures share Common Speech, so the Northern realms merge or assimilate easily.
- Nilfgaardians, Skelligers and elves are language relatives through Elder Speech. We can model this as a
  **language family**, giving mild proximity between Nilfgaard and the elves, which fits canon where Nilfgaard
  has mixed human and elven roots `[mod]`.

---

## 3. Cultures at 1000

### 3.1 Culture groups (proposal)

| Group | Cultures in it | Basis |
|---|---|---|
| **Nordling** | Regional cultures listed in 3.2 | Humans of the Landings, Common Speech. `[fan]` |
| **Alba** (Nilfgaardian) | Nilfgaardian, plus later subject cultures (see 3.3) | Natives of the lower Alba, mixed ancestry. `[fan]` |
| **Metinnese** | Markee / Metinnese | Nomad horsemen turned traders. `[fan]` |
| **Insular** | Skelligers | Clan culture with its own gods. `[fan]` |
| **Elder** | Aen Seidhe, Aen Elle | Elves. Aen Elle live beyond the Sphere and are mostly off-map. `[books]` |
| **Mountain** | Dwarves, gnomes | Mahakam holds, plus dwarven communities in human cities. `[books]` |
| **Woodland** | Dryads (Brokilon) | Tiny; essentially one location. `[books]` |
| **Eastern** | Zerrikanian, Ofiri, Zangvebari | Phase 3. `[fan]` |

### 3.2 Nordling regional cultures (all `[mod]`)

Canon gives no culture list. The proposal keeps the number small and ties each culture to a core region
so that the Seven Years' War and later unions have visible cultural effects.

| Culture | Core area | Why |
|---|---|---|
| Temerian | Temeria and Vizima region | Temeria is a central northern realm. |
| Redanian | Redania | Rival of Temeria; Novigrad contested in the Seven Years' War. |
| Novigradian | Novigrad and the lower Pontar | Optional split. Lets the war change culture control; may be merged into Redanian or Temerian if it adds no gameplay. |
| Kaedweni | Kaedwen | Separate from Aedirn by the mountains. |
| Aedirnian | Aedirn | The only realm with an Aen Seidhe border. |
| Lyrian / Rivian | Lyria and Rivia | Rivians are the one named Nordling subgroup in canon (called "Rivs") `[fan]`. Berric's union of Lyria and Rivia (1113, Low) can merge them. |
| Cidarian | Cidaris | A "Northern Kingdom" by name `[fan]`. |
| Velenian | Velen, Ebbing borders | Marsh country; Verna cult area. |
| Kovirian / Pontarian | Kovir and Poviss | Northern merchants; treat as separate from Nordling mainstream if needed. `[mod]` |
| Cintran | Cintra | Elder Blood dynasty seat. Cintra is a Nordling culture here, not part of Skellige. |
| Sodden / Brugge | Small southern northern-states | Group under Lyrian or Cintran if too small. `[mod]` |

Start with **6 to 8** Nordling cultures for phase 2 (Temerian, Redanian, Kaedweni, Aedirnian, Lyrian,
Cintran, Kovirian, plus Novigradian if needed). More cultures cost more localization and balance work.

### 3.3 The South and Nilfgaard

| Culture | Description | Source / confidence |
|---|---|---|
| **Nilfgaardian** | Natives of the lower Alba. In the strict canon sense, only people of Nilfgaard proper are "Nilfgaardians"; other Imperial subjects keep their own identities. Mixed human-elven origin ("Black Seidhe"). | `[fan]` / `[games]` Medium |
| **Nazairi, Maecht, Ebbing, Geso, Vicovaro, Etolia, Gemmera, Toussaint** | Southern realms in phase 1. | `[mod]` Low |
| **Metinnese** | Metinna's own culture (Markee nomads). | `[fan]` Medium |

Southern cultures are `[mod]` inventions since canon names provinces, not peoples. Proposed approach:
each southern realm starts with its own culture in a shared **southern group** (Alba group). As Nilfgaard
conquers, the **culture capacity and accepted-culture** system (section 7) provides the "empire of many
peoples" feel: provinces keep local cultures, and only the core assimilates. That fits canon, where
subjects are not strictly Nilfgaardians `[games]`.

### 3.4 Non-humans

- **Aen Seidhe** in Dol Blathanna, the mountains and scattered holdings; losing land as humans grow `[fan]`.
- **Dwarves and gnomes** in Mahakam and in human cities as craftsmen `[books]`.
- **Halflings** inside human states, small farming communities `[mod]`.
- **Dryads** in Brokilon `[books]`.

Non-humans face xenophobia and fewer legal rights in the north; Nordlings do not use slavery, while Nilfgaard
and the Aen Elle do `[fan]`. This difference becomes a clean game mechanic (see section 7.4).

---

## 4. Religions

### 4.1 Overview

Nordling religion has **no central head**. Authority sits with regional hierarchs, archpriests of individual
deities and charismatic prophets. Settled priests usually serve one deity while respecting others `[fan]`.
Followers may accept other gods and worship them differently. That makes a poor fit for EU5's single
"state religion" model, so we group the pantheon into a **small number of faiths with local flavour** `[mod]`.

### 4.2 Faiths for the mod

| Faith (working name) | Present at 1000? | Where | Basis | Role in game |
|---|---|---|---|---|
| **Cult of Melitele** | Yes | Temeria and the central north (largest sanctuary at Ellander), Nordling lands broadly | Mother goddess in three aspects; most widespread Nordling faith; remnant of matriarchy `[games]`. Healers travel widely `[games]`. | Default faith of most Nordling realms. Healing and tolerance flavour. |
| **Nordling Pantheon (folk gods)** | Yes | Everywhere in the north | Many gods and local powers: Kreve, Pereplut, Verna, Veyopatis, Lilvani, Lebioda and others `[fan]`. | See 4.3 on how to split. |
| **Faith of Freya / Skellige gods** | Yes | Skellige, some northern coasts | Freya goddess of the Skellige; Gods of the Sea; druids; heroes Hemdall and Heulyn `[fan]`. Freya's worship spread to some Northern coasts `[fan]`. | Skellige's identity; naval and clan flavour. |
| **Great Sun (Ard Feainn)** | Yes, minor cult | Lower Alba | Rooted in older beliefs near the Alba; Torres's emperor-as-incarnation claim comes later `[fan]`. **Decided:** a minor cult at 1000 that later becomes the state religion `[mod]`. | Nilfgaard's rise engine (see 5.1). |
| **Elder beliefs** | Yes | Aen Seidhe lands | Thin in canon. Nature and ancestor reverence, Lady of the Lake legend, the Ladies of the Woods `[fan]`. Keep short. | Elf flavour; tolerance penalties only. |
| **Dwarven beliefs** | Yes | Mahakam | Almost no canon. Ancestor and craft reverence `[mod]`. | Minor. |
| **Brokilon faith** | Yes | Brokilon | Dryad forest religion, Ladies of the Woods `[fan]`. | One-location folk faith. |
| **Eternal Fire** | **No** | Novigrad, Redania | Emerged "in recent years" in the 13th century `[games]`. Closely allied to the cult of Kreve (see below) `[fan]`. | Appears via a late event (5.3). |

### 4.3 What to do with the Nordling pantheon

Three options; we recommend **B**:

| Option | Description | Pros | Cons |
|---|---|---|---|
| A. One faith, no gods | Single "Nordling Pantheon" religion | Simplest | No religious drama |
| **B. One faith, several cults as aspects** | Pantheon is one religion group; Melitele and Kreve are **separate religions inside it** (heresy-like relation); local gods are flavour | Enables Eternal Fire as a Kreve-descended offshoot; matches canon where Melitele and Kreve priests feud but sometimes cooperate | Needs good localization |
| C. Every god a religion | Maximum detail | Faithful | Dozens of religions, empty content, balance trouble |

Under B:

- **Melitele**: priestess-led, healing, mildly tolerant, anti-militant.
- **Kreve** (sky father, thunder god): soldiers, knights, monarchs, merchants `[fan]`. Clergy are exorcists and
  missionaries, oppose mages and sectarian cults and can be prejudiced against non-humans `[fan]`. His clergy
  are closely tied to the Eternal Fire later `[fan]`. At 1000 he is the **royal and knightly** cult in
  some northern courts `[mod]`.
- **Local gods** (Verna in Velen, Pereplut, Veyopatis) are cultural flavour in events and buildings,
  not separate religions `[mod]`.

Eternal Fire then appears from the **Kreve cult plus the "powers" tradition** (Chaos, Destiny, Eternal Fire,
Order, White Frost are listed as Nordling powers `[fan]`): a reformed, militant movement
`[mod]`. The Order of the White Rose (Kreve) and Order of the Flaming Rose (Eternal Fire) can be represented as
military orders with similar mechanics.

### 4.4 Chronology of faiths (proposal)

| Period | Event | Basis |
|---|---|---|
| 1000 | Melitele widespread; Kreve cult in courts; Great Sun a minor cult on the Alba; Skellige gods intact | `[mod]` |
| 1000s to 1100s | Freya's cult spreads along northern coasts | `[fan]` |
| ~1060s | Aelirenn's rebellion in the north; Kreve's military order is later linked to its suppression `[fan]` | Low confidence; order of events is uncertain |
| 1100s | Great Sun gains the imperial court of Nilfgaard (see 5.1) | `[mod]` |
| 1100s to 1200s | Kreve clergy radicalise; Order of the White Rose forms | `[mod]` |
| Late 1200s (before 1272) | Eternal Fire emerges in Novigrad | `[games]` |
| After First Northern War | Great Sun preachers spread north; some Nordlings see Emhyr as a saviour | `[fan]` (beyond our window except as a hook) |

The tolerance system in EU5 splits faiths by **same group vs different group** (section 7.2), so these
relationships directly give us difficult neighbours: a Melitele-Kreve rivalry inside the Nordling group,
and a larger gap between Nordlings and Great Sun.

---

## 5. Religion as gameplay

### 5.1 Great Sun and Nilfgaard (the main arc)

Decision: Great Sun starts as a minor cult and can grow into the state religion, like Christianity in Rome `[mod]`.

What canon gives us `[fan]`:

- Torres var Emreis's followers claimed he was an incarnation of the Sun. Later the dynasty was seen as
  *blessed* by the Sun rather than descended from it.
- Beliefs: bravery, loyalty, cooperation, family devotion, community, respect for nature.
- Emperor is the Head of the Church by tradition. Priests are not trained by the Emperor.
- Priests wear black with gold or silver; white enamelled masks with sun imagery at services.
- Political power of the church is limited; banners carry its emblem.

Proposed mod mechanics:

1. **Start:** Nilfgaard's pops are mostly the local Alba folk cult, with Great Sun as a **growing minority**.
2. **Spread:** each Alba location has a "Great Sun adherence" that rises by events, buildings (sun temples) and
   court actions. This is simpler than creating a new religion for each province.
3. **Adoption:** a decision/event chain "Torres's Sun" lets the ruler **make Great Sun the state religion**
   when conditions are met (enough adherents, Senate support, a strong ruler) `[mod]`.
4. **Senate link:** Nilfgaard's strong Senate (decided in doc 02) would have a stance on the cult; a Senate
   faction can back or oppose it. This is a mod-specific estate-like content to be modelled (see section 7.5).
5. **Result:** the Emperor-as-head-of-church effect: a modifier for rulers with a state religion matching
   dynasty, boosting legitimacy.

### 5.2 Melitele

- Widely accepted by all northern realms; Ellander as the holy site `[games]`.
- Priestesses as advisors; healing and plague response `[mod]`.
- Skellige's version differs, which can be a separate, related religion or a local variant `[games]`.

### 5.3 Eternal Fire (late event chain)

- Not present at 1000.
- Trigger: Redania and Novigrad conditions in the 13th century, with rising Kreve clergy influence `[mod]`.
- Effects: new religion appears in Novigrad, anti-magic unrest, witch-hunt mechanics and pressure on mages
  and non-humans, aligned with canon (burning of mages, near-medieval cruelty) `[games]`.
- It can be implemented as a **religious reform / heresy event**, the way new faiths arise in EU5
  (see 7.3, To verify).

### 5.4 Skellige

- Freya and Gods of the Sea; druids; the Svalblod cult in later canon `[fan]`.
- Clan and jarl structure is covered in the polities doc; religion supports raid and naval flavour.

### 5.5 Mages and witchers

Mages and the witcher order are not religions, but **mages' attitudes** (neutral advisors) and church hostility
are central to the north's politics. Kreve and Eternal Fire clergy oppose mages `[fan]`, which gives religion a
real role in the mage-vs-church conflict (see doc 04, section 4.1).

---

## 6. Naming and flavour

- **Elder Speech** fits names of Nilfgaardian, Skelliger and elven locations and titles; avoid inventing deep
  grammar. Netflix's Elder Speech by David J. Peterson is a creative work of that show; we do **not** reuse it `[mod]`.
- Use **Common Speech** forms (Slavic-flavoured in the games) for Nordling names `[games]`.
- The elven calendar of eight *savaed* periods (Saovine, Imbaelk, Birke, Velen and others) gives holiday and
  month flavour `[fan]`. Only four are named in our sources, so we would need the rest.
- Original names only for new characters and places. Official game art, music and text are not reused.

---

## 7. Mapping to EU5

What we know about EU5 from public guides (confidence: **To verify** until checked in the game files).

### 7.1 Cultures

- Each culture has a **language** and a **culture group** `[EU5, guides]`.
- Cultures rank in a location: **Primary, Accepted, Tolerated, Discriminated**, with satisfaction effects
  (about +25%, +10%, +5%, none) `[EU5, guides]`.
- **Cultural capacity** limits how many cultures a state can accept `[EU5, guides]`. Reported base: 2 to 3,
  raised by laws, reforms and advances. This is exactly the "empire of many peoples" lever.
- **Cultural opinion**, **assimilation** (influence vs tradition) and **integration** to **core** at 50% of
  pops belonging to Primary or Accepted cultures `[EU5, guides]`.
- Each pop has culture, religion and language `[EU5]`.
- Setup uses culture and religion in pop definitions and in `in_game/setup/countries` (`culture_definition`,
  `religion_definition`) `[EU5 wiki, doc 03]`.

### 7.2 Religions

- Religions are grouped; the base game has Christian, Muslim, Dharmic, Buddhist and others, with many folk
  "placeholder" groups for the rest of the world `[EU5, guides]`.
- Tolerance has three levels: **True Faith**, **Heretic** (same group), **Heathen** (different group)
  `[EU5, guides]`.
- Conversion through cabinet actions, buildings and missionaries `[EU5, guides]`.
- Religions have **aspects** (maximum number is per religion) `[EU5, partial]`. Details unknown.
- Religious needs unmet can cause rebellion `[EU5, guides]`.

Mapping: our groups (Nordling, Alba, Insular, Elder, Mountain, Woodland) should be new **religious groups**
so tolerance rules apply. Inside the Nordling group, Melitele and Kreve act as same-group "heretics" of each
other, matching the real relationship (feud but sometimes cooperate) `[mod]`.

### 7.3 Open questions (To verify in game files)

1. How are religious groups, religions, aspects, heresies and holy sites defined in `common/` and what are the
   file names? (Wiki pages exist but were not fetchable.)
2. Can a religion **appear mid-game** (needed for Eternal Fire) by event or script, or only through the base
   reform systems?
3. How are culture groups, language families and cultural opinion defined? Can opinion be seeded to reflect
   Nilfgaard-elf kinship?
4. How are the `Primary / Accepted / Tolerated / Discriminated` ranks assigned at start (via pops or country
   setup)?
5. Is there a religious head or similar institution we can reuse for the Great Sun's Emperor-as-head role?
6. How much of the Christian, Muslim and other vanilla religion content is hardcoded (e.g. into events, UI,
   advances)? Replacing it in a total conversion could hit hidden references. **Risk.**
7. How does EU5 handle religion-linked **advances and institutions** (e.g. Reformation-like spread)? Could we
   reuse such a mechanism for Eternal Fire and Great Sun spread? **To verify.**

### 7.4 Slavery and non-human status

- Nilfgaard and the Aen Elle use slavery; Nordlings do not `[fan]`. Non-humans face xenophobia in the north
  `[fan]`.
- In EU5 terms this suggests culture ranks (Discriminated for non-humans in Nordling lands) and a law
  difference. **To verify** whether slavery and legal-status laws are moddable. (Doc 03 lists laws as unread.)

### 7.5 Senate and the cult

The Senate-and-religion interplay needs the **estates** system (Nobility, Clergy, Burghers and similar in
EU5) `[EU5, general]`. Proposed: a "Senate" modelled as a restyled nobility or a dedicated estate; Great Sun
priests as a clergy-like estate that grows over time `[mod]`. **To verify** whether new estates can be added or
only existing ones renamed (doc 03 notes Estate modding as unread).

---

## 8. Phased scope

| Phase | Cultures | Religions |
|---|---|---|
| 1 (south, Nilfgaard first) | Nilfgaardian, Metinnese, 6 to 8 southern cultures, a few Nordling border cultures | Local Alba folk faith, Great Sun (minor), Melitele (border), basic Nordling pantheon |
| 2 (north) | Temerian, Redanian, Kaedweni, Aedirnian, Lyrian, Cintran, Kovirian, Skelligers, Aen Seidhe, dwarves, dryads | Melitele, Kreve, Nordling folk, Freya, Elder, Dwarven, Brokilon |
| 3 (east, extras) | Eastern cultures, Novigradian if needed | Eastern faiths; Eternal Fire event content |

---

## 9. Decisions to take

| # | Question | Recommendation |
|---|---|---|
| 1 | How to represent the Nordling pantheon | Option B: Melitele and Kreve as separate religions in one group; local gods as flavour |
| 2 | Is Novigradian a separate culture? | Start without it; add only if the Seven Years' War needs it |
| 3 | Great Sun: religion or growing adherence? | New religion with a **spread mechanic** plus a state-religion event chain |
| 4 | Base Nilfgaardian folk faith | Create one small local faith so Great Sun can overtake it |
| 5 | Name and number of southern cultures | Draft 6 to 8 in doc 02 follow-ups |
| 6 | Elven calendar and Elder Speech naming | Use as flavour, no new conlang |

---

## 10. Sources

- Elder Speech (Witcher wiki): speakers, Celtic roots, Nilfgaardian/Skellige/Zerrikanian derivation, *savaed* calendar.
- Nordlings (Witcher wiki): Landings from the 760s, Common Speech, subgroups (Rivians), polytheism, attitudes to non-humans, no slavery.
- Nordling Pantheon (Witcher wiki): list of deities, powers, worshipped humans, decentralised organisation.
- Kreve (Witcher wiki): thunder god, Order of the White Rose, ties to Eternal Fire, opposition to mages and cults.
- Church of the Great Sun (World Anvil): origin with Torres, beliefs, clergy, spread after the First Northern War.
- Witcher TRPG religion notes (R. Talsorian blog): Eternal Fire, Melitele, Great Sun, Veyopatis, Coram Agh Tera.
- PC Gamer, "How The Witcher 3 deals with religion and belief": Eternal Fire, Allgod, village paganism.
- EU5 guides (GamesFuze culture guide; EU5 religion-culture management wiki page; Sportskeeda religions list): culture ranks, capacity, assimilation, tolerance, religion groups.
- Prior art: the EU4 mod "Witcher Universalis" (religion and culture lists), as a naming reference only.

Everything in this doc tagged `[fan]` comes from wikis and should be re-checked against the books before it is locked.


## Verified in game files (1.4.10, Gate A)

- `enable = <date>` on a religion keeps it off until that date or until `enable_religion`: use for Eternal Fire (Great Sun) timing.
- A religion can hold several gods (`common/gods`, each with `country_modifier`): the Nordling pantheon is one religion with gods, not several religions.
- Cultures carry `opinions` (kindred, etc.), so elf kinship with Nilfgaard is data. No race concept exists; races are cultures.
- Vanilla Christian/Muslim systems also live in generic actions and events; we drop those files.

## Holy sites (planned, Dec 2026)

Vanilla holy sites were blanked (they named Earth locations). Format, from the vanilla readme: `location` (a location key), `type` (see `holy_site_types`, vanilla uses `city`), `importance` 1 to 5, `religions = { ... }`, optional `god` and `avatar`. Importance 5 is the main seat of a faith. Locations will be named after the first map pass (`loc_####` names for now); the table lists the intended sites.

| Site | Faith | Importance | Notes | Source |
|---|---|---|---|---|
| **Temple of the Great Sun, Nilfgaard** | Great Sun | 5 | Seat of the cult; later the state religion. | `[mod]` |
| **Novigrad, Temple Isle and Hierarch Square** | Eternal Fire | 5 | Appears with the faith (late event); the Hierarch's seat. | `[books]` `[games]` |
| **Ellander** | Melitele | 5 | Great Temple of Melitele in Ellander, the main Nordling shrine. | `[books]` |
| **Kaer Morhen** | Melitele (minor) | 2 | Witcher stronghold; links to the Melitele cult in the Kaedwen mountains. Decide if a holy site or a plain landmark. | `[books]` |
| **Brokilon, Duen Canell** | Old elven and dryad faith | 4 | The dryads' sacred grove. | `[books]` |
| **Skellige, Freya's sanctuary (Ard Skellig)** | Skellige pantheon (Freya) | 4 | Position follows the Witcher 3 map (see doc 08). | `[games]` |
| **Mahakam, Mount Carbon area** | Dwarven ancestor cult | 3 | Optional; dwarven halls as a cultural, not religious, site. | `[mod]` |
| **Tir ná Lia / Dol Blathanna** | Elven ancestor faith | 3 | Optional; for Aen Seidhe. | `[books]` `[games]` |

Open points: which of these are separate religions in the data (Great Sun, Melitele and Eternal Fire already are), and whether elves, dwarves and Skellige get their own religion entries. All entries need `religions = { <our religion keys> }` and must be placed on real locations of the generated map.
