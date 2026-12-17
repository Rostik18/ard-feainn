# 07. Technology, ages and institutions

Status: first draft, updated after decisions. Scope: the year 1000 start and the following ~270 years.

**Decided (user):** (1) the mod uses **four ages tied to world events** (option B in section 4); (2) the **start date can be changed**, according to the user's reading, so docs are built on a 1000 start. We have not yet found the mechanism in the files, so it stays a milestone (M2) but is no longer a blocker for design `[mod]`.
Tags: `[books]`, `[games]`, `[fan]` (wiki, unverified), `[mod]` (our decision).
Confidence: High / Medium / Low. EU5 mapping: Verified / To verify / Risk.

Related: [03-mechanics.md](03-mechanics.md) (start-date risk), [05-cultures-religions.md](05-cultures-religions.md),
[06-government-economy.md](06-government-economy.md).

---

## 1. Core problem

Vanilla EU5 runs on six global **ages** of about 100 years, fixed to real history (starting 1337) `[EU5, guides]`.
Our game covers roughly 270 years in a low-technology fantasy world. So:

1. The vanilla age calendar does not fit our dates. The start date is reported to be changeable; whether age
   dates and counts are moddable too is still **to verify** (milestone M2 in doc 03).
2. Most vanilla advances and institutions (printing press, oceanic navigation, pike and shot, global trade) have
   no place in the setting.
3. Canon has almost no technology timeline. It is a **medieval world** whose major "tech" changes are political
   and magical, not industrial `[games]`.

The design answer: **keep EU5's structure (ages, advances, institutions) but fill it with setting-specific content,
and shrink it to a size one developer can finish.**

---

## 2. What EU5 does (from public guides)

| Element | How it works | Confidence |
|---|---|---|
| **Ages** | Six global ages on fixed dates: Traditions, Renaissance, Discovery, Reformation, Absolutism, Revolutions. Nations do not research ages; each advance is adopted individually. | `[EU5, guides]` To verify |
| **Age dates** | **Sources disagree.** One guide says Traditions 1337–1450, Renaissance 1450–1530, Discovery 1530–1600, Reformation 1600–1650, Absolutism 1650–1710, Revolutions 1710–1821. Another says ages start 1337, 1342, 1437, 1537, 1637, 1737. We do not rely on either until read from files. | Conflict; **To verify** |
| **Advances** | They replace technology levels and national ideas. Each age gives a country a tree of about 100 advances. At age start you choose a focus (Administrative, Diplomatic or Military), which adds that focus's advances. About 70% of a tree is common; the rest depends on culture, religion, government type and whether the country can own locations. | `[EU5, dev diary]` To verify |
| **What they unlock** | Units, buildings, laws, estate privileges, casus belli, stats, mechanics. | `[EU5]` |
| **Categories** | Military, Economic, Administrative, Naval and Exploration, Cultural and Religious. | `[EU5, guides]` |
| **Research** | No research currency. Advance Points come monthly from literacy, universities, development, some reforms and golden ages; a queue is available. Reported base cost 100 points; adopting before the age starts costs +50%; neighbours having it reduces the cost 10–30%. | `[EU5, guides]` To verify |
| **Institutions** | Major shifts that spawn in a specific location under conditions and **spread** by adjacency, trade and shared culture group. Embracing one unlocks branches and cuts costs. Examples: Feudalism (Aachen), Legalism (Rome), Meritocracy (Khanbaliq) in the first age. | `[EU5, guides]` To verify |
| **Age one starting points** | Metallurgy, Agriculture, Written Alphabet, Ship Building, Meritocracy. | `[EU5, dev diary]` To verify |
| **Age effects** | Each age changes global settings (control impact on warscore, expected army size, levy rules). | `[EU5, guides]` To verify |

Important consequence: advances and institutions are **data, not code**, so a total conversion can replace
them with files. But their spawn conditions, spread and age tables may use hardcoded hooks. That is the open
question.

---

## 3. Technology in the Witcher world

What is the world's actual technological level between 1000 and 1272? Canon is vague, so we use the **games and books'
13th-century state as a ceiling** and project backwards.

| Area | Level in canon (13th c.) | Source / confidence |
|---|---|---|
| Warfare | Knights, heavy cavalry, crossbows and archers, siege engines (catapults, trebuchets, rams), fortified castles; plate armour is present by the late period. Firearms are rare to absent in the Northern Wars. | `[books]` / `[games]` Medium |
| Naval | Sailing ships and longships; Skellige seafaring; no ocean exploration. | `[games]` Medium |
| Engineering | Dwarven metallurgy is the high point ("best iron and steel"). | `[fan]` Medium |
| Learning | Academies for mages and scholars: Aretuza and the Oxenfurt Academy; Gweision Haul in the Empire; the Chapter of Sorcerers since 835. | `[fan]` Medium |
| Medicine and alchemy | Alchemists, temple healers (Melitele), witchers' mutagens and potions. | `[books]` High |
| Administration | Feudal courts, imperial prefects and governors; secret police in the Empire. | `[fan]` / `[games]` Medium |
| Magic | Real, powerful, institutional (Chapter, Council, academies). | `[books]` High |

**Design principle:** the key developments are not "industrial" but
**state organisation, military doctrine, craft/metallurgy and institutionalised magic**. A fantasy total
conversion on EU5 should drop Age of Discovery, printing and industry entirely `[mod]`.

---

## 4. Ages for the mod

### 4.1 Three options

| Option | Description | Pros | Cons |
|---|---|---|---|
| **A. One long age** | A single "Age" for 1000–1272, with institutions spawning inside it | Cheapest; good for the first prototype; least risk if the age table is hardcoded | Little sense of progress; the whole tree is one block |
| **B. Four mod ages** | Ages tied to world events (see 4.2) | Matches the story arc; each age has a new focus | Needs the age system to be moddable; four trees to author |
| **C. Keep vanilla six ages** | Re-skin | Least engine risk | Dates and content mismatch; huge unused content |

**Decision: B.** The mod is designed around four ages. Because the start date is reported to be changeable, we
assume the age calendar can be changed with it and design all content per age. Fallback only if the files prove
otherwise: one long age (A) with the four eras delivered through **institutions and situations**, so the content
written for B is not wasted `[mod]`. Option C is dropped.

### 4.2 Proposed four ages (all `[mod]`, names and dates provisional)

| # | Age (working name) | Years | Defining events | Theme |
|---|---|---|---|---|
| I | **Age of the Landings' Heirs** | 1000–1100 | Young kingdoms; witchers appear; Seven Years' War in the late 11th c. (doc 01) | Feudal order, settlement, crafts |
| II | **Age of Crowns and Chapters** | 1100–1180 | Berric's union of Lyria and Rivia (1113); Torres-era Nilfgaard; mage institutions mature | Centralisation, bureaucracy, magic institutions |
| III | **Age of Empire** | 1180–1240 | Nilfgaard expands; the Senate falls or survives; Great Sun becomes the state religion | Standing armies, imperial law, academies |
| IV | **Age of the Northern Wars** | 1240–1272 | Eternal Fire emerges in Novigrad; the first two Northern Wars; the game events of 1270–1272 | Total war, siegecraft, religious polarisation |

The dates follow the timeline (doc 01) and are shifted if that document changes. Ages should end by **events or
conditions** if EU5 allows it, not only by date; if only dates work, they stay as listed.

### 4.3 Where the Netflix and game timeline ends

The campaign ends around 1272, so Age IV is short (about 30 years) and heavy on events. That is acceptable: it is the
climax. The reworked age length also reduces the number of advances we need in the last tree.

---

## 5. Advances

### 5.1 Volume problem

Vanilla gives about 100 advances per age per country, with about 70% common. Writing 400 advances from scratch is
not realistic for a solo developer. Plan:

| Step | Content |
|---|---|
| 1 | **Reuse vanilla advances from the first age** where they fit (Agriculture, Metallurgy, Written Alphabet, Horse Riding, Codified Laws, and so on) and rename or retext them. **To verify** which ones exist and how many. |
| 2 | **Remove** gunpowder, printing, oceanic, colonial and industrial advances. Possible only if the files let us replace the list `[mod]`. |
| 3 | **Add** about 30–40 setting-specific advances for the first age (see 5.2) and a smaller set per later age. |
| 4 | **Unique tracks** for a few cultures (see 5.3). |

Target for v1: **a single tree of ~60–80 advances** in total, not 400 `[mod]`.

### 5.2 Categories and Witcher content (all `[mod]`)

| EU5 category | Witcher content | Example advances |
|---|---|---|
| **Military** | Heavy cavalry, crossbows, siege engines, fortification, later standing army | Chain mail, Siege towers, Trebuchets, Plate armour, Impera-style guard units |
| **Economic** | Farming, mining, metallurgy, river trade, guilds | Three-field rotation, Dwarven forges, River barges, Market charters |
| **Administrative** | Feudal courts, prefectures and governors, imperial law, secret police | Written charters, Provincial governors, Imperial roads, Intelligence service |
| **Cultural and Religious** | Temples, academies, healing, runes and scripts | First Runes, Temple healers, Academies, Imperial cult of the Sun |
| **Naval** | Longships, harbours, coastal trade (no exploration) | Longship refinements, Harbour works, Escort fleets |
| **Magic (new)** | Institutionalised magic: Chapter, academies, battle mages, anti-magic metals | Chapter law, Aretuza-style academies, Battle sorcery, Dimeritium shackles |

A **Magic category** is a mod-specific addition. It may need to be folded into Cultural or Administrative if EU5
only supports its fixed categories (**To verify**).

### 5.3 Unique tracks (examples, `[mod]`)

| Realm | Track |
|---|---|
| **Nilfgaard** | Senate to Empire: legalism, centralised army, conquest logistics, secret police, Great Sun cult. This is the **main mod track**. |
| **Mahakam (dwarves)** | Metallurgy and engineering; unique steel advances |
| **Skellige** | Longship and raiding; Moot and clan institutions |
| **Northern kingdoms** | Feudal chivalry; later Kreve-style knightly orders (doc 05) and the Eternal Fire track after its event |
| **Aen Seidhe (elves)** | Slow-growth tracks; defensive, forest warfare; decline modifiers |
| **Kovir and Poviss** | Mining and later banking, from the Dragon Mountains (doc 06) |

---

## 6. Institutions

EU5 institutions spawn in a named location and spread. The base game has three per age `[EU5, guides]`. For the mod
we propose **about two or three per age**, each tied to a **Witcher place and story** `[mod]`:

| Age | Institution (working) | Spawn place | Idea |
|---|---|---|---|
| I | **Feudal Order** (reuse Feudalism) | A northern royal city (Vizima or Tretogor) | Knights, dukes, castles |
| I | **Imperial Law** (reuse Legalism) | Nilfgaard | Written law; later basis of the Empire |
| I | **Dwarven Craft** | Mahakam | Metallurgy, tools, arms |
| II | **Sorcerous Chapter** | A northern academy city (Aretuza site, or Oxenfurt) | Magic as an institution: mage advisers, academies |
| II | **Guild and Market** | Novigrad | Charters, banking, market expansion |
| III | **Standing Legions** | Nilfgaard | Professional imperial army |
| III | **Academies** | Oxenfurt, Gweision Haul | Scholarship, universities |
| IV | **Faith Militant** | Novigrad (Eternal Fire) | Religious orders; ties to doc 05 section 5.3 |
| IV | **Siegecraft and Steel** | Mahakam or the Empire | Late siege engineering, heavy armour |

Spread uses **geography, trade routes and shared culture group**, which our docs already structure (docs 05 and 06):
the Nilfgaardian track spreads along the Alba and through conquered lands; the dwarven craft spreads along the Pontar
and Mahakam trade roads; the Chapter follows mage influence.

**Special rules (mod flavour):**

- **Mage spread:** the Sorcerous Chapter spreads faster in realms with court mages and academies; the Eternal
  Fire institution **fights** it (rivalry), reflecting canon `[fan]`.
- **Isolation:** institutions reach the elves slowly, the dwarves quickly through craft and trade.
- **Nilfgaard's edge:** the Empire's institution-linked advances bring the standing army and imperial law
  earlier than the North gets them. This is the game's "tech gap" that powers the Northern Wars.

---

## 7. Interaction with other systems

| System | Link |
|---|---|
| **Government (doc 06)** | Advances unlock reforms and laws; Senate-to-Empire reforms can be advance-gated. |
| **Religion (doc 05)** | Great Sun and Eternal Fire come with institutions and advances; Melitele gives healing advances. |
| **Economy (doc 06)** | Metallurgy and river-barge advances raise production and market reach; roads are advance-gated (gravel and paved only). |
| **Characters (doc 04)** | Mages and witchers are **characters**, not tech. Chapter advances improve court mage effects. |
| **Events (later doc)** | Age transitions and institution events are mod events (e.g., "The Chapter convenes"). |

---

## 8. Decisions to take

| # | Question | Recommendation |
|---|---|---|
| 1 | One age or four? | **Decided: four ages (B).** Fallback to one age plus situations only if files forbid it |
| 2 | Magic as a separate category? | Try it; fall back to Cultural or Administrative |
| 3 | How many advances in v1? | About 60–80 total |
| 4 | Reuse vanilla advances? | Yes for neutral ones (farming, metallurgy, laws); remove gunpowder, printing, oceanic, industrial |
| 5 | Age end by date or by event? | By event or condition if supported; otherwise by date |
| 6 | Eternal Fire institution | Spawn through the Novigrad event chain, not by date alone |
| 7 | Firearms | Excluded in v1; possible rare late "alchemical powder" idea only if requested `[mod]` |

## 9. Open questions to answer from game files

1. Where are ages, advances and institutions defined (`common/advances`, `common/ages`, `common/institutions`
   or similar)? What are the exact fields and the `age` and `requires` syntax?
2. Are age **dates** and the age **count** defined in data, and can they be changed or reduced?
3. How is the start date changed (reported possible), and does any engine logic still assume 1337 or a fixed
   number of ages? How does a 1000 start work with "adopting before the age starts costs +50%"?
4. Can we define new advance **categories** (Magic), or only use the five fixed ones?
5. How are the per-country trees built (common 70%, culture, religion and government branches)? Can we author a
   unique Nilfgaard tree as a branch?
6. How do **institutions** spawn and spread (location, conditions, spread rules) and can we assign them to our
   cities?
7. Which vanilla advances are needed by other systems (units, buildings, laws)? Removing them may break references.
8. How do **units** unlock (military advances) and how do we define our own unit types (knights, crossbowmen,
   siege engines, Impera guard)? Doc 08 on war should answer this.

## 10. Sources

- EU5 wiki "Technology and Advances System": six ages and dates, advance points, categories, institution spread. Dates conflict with another guide.
- Common Sense Gamer, "Europa Universalis V: Complete Guide to Ages and Institutions": institutions per age, age abilities.
- Paradox developer diary (Tinto Talks 20): advance trees per age, focus choice, 70% common, institution starting points.
- Doc 01, 03, 05, 06 for timeline, mechanics, religion, government and economy.

The age dates and many mechanics come from third-party guides that disagree, so the whole of section 2 is **To verify** against the game files.
Witcher technology levels in section 3 are `[fan]`/`[games]` impressions and not canon tables.


## Verified in game files (1.4.10, Gate A)

- Ages are blocks in `common/age/00_default.txt` with a `year` field; age 1 starts at year 1. Our four ages are four blocks (1, 1100, 1180, 1240). Generic content is age-gated (e.g. the coup disaster needs not-age-1), so one long age would disable much of it.
- Advances: 227 vanilla files; national tracks are `country_*.txt` with `potential = { has_or_had_tag }`. Replace the folder with our own set.
- Institutions: one file per age, birth place set in setup `02_core.txt`.
