# 09. War, armies, unique units and magic in battle

Status: first draft. Scope: the year 1000 start and the following ~270 years.
Tags: `[books]`, `[games]`, `[fan]` (wiki, unverified), `[mod]` (our decision).
Confidence: High / Medium / Low. EU5 mapping: Verified / To verify / Risk.

Assumptions carried from earlier docs: start date 1000 is changeable, and the game has **four ages** (doc 07, decided).

Related: [01-timeline.md](01-timeline.md) (wars and dates), [04-characters.md](04-characters.md) (commanders, mages),
[05-cultures-religions.md](05-cultures-religions.md) (orders), [06-government-economy.md](06-government-economy.md) (standing armies, roads),
[07-technology-ages.md](07-technology-ages.md) (ages, military advances), [08-map-provinces.md](08-map-provinces.md) (theatres).

---

## 1. Core problem

Canon gives vivid pictures of war in the **13th century**: Nilfgaard's blitzkrieg, the Battle of Sodden Hill, the
Peace of Cintra, Verden's guerrillas. It says almost nothing about war in the 11th or 12th century. We must
design a military that:

1. **Grows** from small feudal hosts in 1000 to the very large armies of the Northern Wars (age by age).
2. Gives each state a **distinct military identity** (unique units) that matches canon.
3. Includes **magic** in war without breaking balance: rare, powerful, expensive, politically dangerous.
4. Fits EU5's war engine (levies, regiments, supply, sieges, warscore) with minimal engine-level changes.

---

## 2. Canon military picture

All entries are from the 13th century unless stated. For 1000 we project backwards (section 5).

| Power | What canon says | Source / confidence |
|---|---|---|
| **Nilfgaard** | Huge professional, disciplined imperial armies: about 300,000 troops in the Second Northern War (one source also says the central army alone was over 100,000, so figures conflict). Cavalry heavy (a field army had ~46,000 horse). Named formations: Impera Brigade (emperor's guard, 5,000), Black Infantry, 4th Cavalry Army, III Army, Daerlan cavalry brigades, Nausicaa Cavalry (third war), the elven Vrihedd Brigade. Provincial armies are less disciplined. Imperial Military Intelligence supports operations. | `[fan]` / `[games]` Medium |
| **Redania** | Royal army, strong cavalry (famous steeds); a well-funded intelligence corps; the Order of the Flaming Rose (Eternal Fire) in the late period. | `[fan]` / `[games]` Medium |
| **Temeria** | City infantry (Vizima, Maribor), professional Landsknechts, feudal levies, nobles and knights; Cintran volunteers (about 8,000 under Marshal Vissegerd) after Cintra's fall; trebuchets, catapults, ballistae, towers and rams; the Blue Stripes special unit (game period). | `[fan]` / `[games]` Medium |
| **Kaedwen** | Aggressive royal army; Dun Banner light cavalry; the king often fights at the front. | `[fan]` / `[games]` Medium |
| **Aedirn** | Feudal army; special forces to hunt the Scoia'tael. | `[games]` Medium |
| **Lyria and Rivia** | Royal army; fought at the Yaruga. | `[games]` Medium |
| **Kovir and Poviss** | Mercenaries, notably the cavalry of the Free Company in the Second Northern War. | `[fan]` Low |
| **Skellige** | Clan fleets of longships; raiders; at times fights both Nilfgaard and the North. | `[games]` Medium |
| **Elves** | In the 13th century: guerrilla "commandos" (Scoia'tael, Brokilon raiders), the Vrihedd Brigade (elves in Nilfgaardian service). Earlier: archers and forest warriors `[mod]`. | `[books]` / `[fan]` Medium |
| **Dwarves** | Mahakam's dwarves fight alongside the North; famous heavy armour and arms. | `[fan]` Medium |
| **Cintra** | Strong coastal power before its fall in the First Northern War (1263), with Elder Blood royal troops. | `[games]` Medium |
| **Orders** | Order of the White Rose (Kreve), Order of the Flaming Rose (Eternal Fire); witch hunters. | `[fan]` Medium |
| **Witchers and mages** | Witchers hunt monsters, not wars; mages are advisers and, rarely, fighters (see section 7). | `[books]` High |

### 2.1 Named wars and battles (our campaign window)

From doc 01 and the sources: Nilfgaard annexes Ebbing (1239); First Northern War (1262–1263) with the Battle of
Marnadal Valley, the fall of Cintra and the Battle of Sodden Hill; Second Northern War (1267–1268) with Brenna,
Aldersberg and the Peace of Cintra (1268); the Third Northern War (1271 onward, game continuity). The campaign ends
around 1272. Dates are `[fan]` Medium; some pages disagree on details.

---

## 3. How EU5 war works (public descriptions)

| Element | Description | Confidence |
|---|---|---|
| **Levies and standing armies** | Early wars use levies drawn from real pops, who leave their jobs and die in numbers; losses are not replenished mid-campaign. Standing armies come later from dedicated soldier pops. | `[EU5, guides]` To verify |
| **Regiments** | Start around 100 men and grow to about 3,000. | `[EU5, guides]` |
| **Unit categories** | Infantry, Cavalry, Artillery, Auxiliary. First-age infantry: Footmen, Footmen Levies, Archers, Crossbowmen, Halberdiers. Institutions and advances unlock new unit variants; some units are exclusive to one country (Janissaries). | `[EU5, guides]` To verify |
| **Army layout** | Regiments sit on the left flank, centre, right flank and reserves; initiative decides who engages first. | `[EU5, guides]` |
| **Leaders** | A general (usually from the court) whose stats affect siege skill, logistics, morale, discipline. | `[EU5, guides]` |
| **Supply and attrition** | Armies eat food; depots, foraging and naval resupply matter; shortage causes attrition and morale loss. | `[EU5, guides]` |
| **Terrain** | Hills and forests help smaller armies; plains favour large formations. | `[EU5, guides]` |
| **Sieges** | Progress depends on army size, siege equipment and leaders; zones of control prevent bypassing; assault is fast and costly. | `[EU5, guides]` |
| **Naval** | Ships need sailors; blockades and supply. | `[EU5, guides]` |
| **War declaration and goals** | Casus belli (CB) give war goals and a way to earn warscore. Wars without CB cost stability. Occupying forts matters. Only war leaders negotiate peace; a truce follows. | `[EU5, guides]` To verify |
| **Age settings** | Each age changes global modifiers such as expected army size and control impact on warscore. | `[EU5, guides]` (doc 07) |

Not covered by the sources we found: **mercenaries** and **maintenance** details. Both are **To verify**.

Consequences for us:

- The vanilla progression is **cavalry, then infantry, then artillery**, driven by gunpowder. Our world has no gunpowder
  in the campaign window `[mod]`, so we must keep "heavy cavalry vs disciplined infantry" and "siege engines" as the
  axis. The Artillery category becomes **siege engines** (section 4).
- The structure (levies first, standing armies later, institutions unlocking units) matches the Nilfgaard arc
  of doc 07 very well.

---

## 4. Unit categories for the mod

### 4.1 Mapping to EU5 categories

| EU5 category | Mod meaning | Notes |
|---|---|---|
| **Infantry** | Levies, spearmen, crossbowmen, heavy infantry | Core of every army |
| **Cavalry** | Light horse, knights, heavy imperial cavalry | Decisive in open terrain |
| **Artillery** | **Siege engines**: catapults, ballistae, trebuchets, siege towers, rams; later mage-assisted siegecraft | No gunpowder `[mod]` |
| **Auxiliary** | Skirmishers, scouts, elven archers, dwarven axemen, free companies, **battle mages**, witcher companies | Rare, specialised |
| **Naval** | Longships, cogs, galleys, escort ships | Coastal play only |

### 4.2 The generic ladder (available to most states as advances arrive)

| Age (doc 07) | Infantry | Cavalry | Siege | Auxiliary |
|---|---|---|---|---|
| **I. 1000–1100** | Levy spearmen, militia archers, footmen | Mounted retainers, light horse | Rams, ladders, simple catapults | Scouts, hunters |
| **II. 1100–1180** | Crossbowmen, halberdiers, city militias | Knights (heavy cavalry) | Ballistae, siege towers | Mercenary companies |
| **III. 1180–1240** | Professional heavy infantry, pike formations (standing army for those with the institution) | Heavy knights, regimented cavalry | Trebuchets, siege trains | Specialist skirmishers, early battle mages |
| **IV. 1240–1272** | Veteran line infantry with crossbows, guard infantry | Armoured heavy horse, shock cavalry | Heavy trebuchets and fortress-busters | Battle mages, anti-magic units |

All `[mod]`. The ladder deliberately peaks at **late medieval heavy cavalry and crossbows**, matching canon
fighting at the Northern Wars (heavy horse, towers and engines) `[fan]`.

### 4.3 Army scale (to balance later)

| Age | Typical major army | Largest realm total |
|---|---|---|
| I | a few thousand | about 10,000 |
| II | around ten thousand | about 25,000 |
| III | tens of thousands | about 60,000 |
| IV | up to a hundred thousand | about 300,000 (Nilfgaard, to match canon) |

All `[mod]`, Low. These numbers must follow EU5's regiment and "expected army size" settings (doc 07); the
absolute values come after balance testing.

---

## 5. Unique units by state and age

A unique unit is exclusive to a country or culture, as EU5 already does for some nations `[EU5, guides]` (To verify
how exclusivity is expressed in data). Names marked `[games]` or `[fan]` are canon names; `[mod]` names are our
inventions. Each state gets a few, not a full roster, to keep the volume manageable.

### 5.1 Nilfgaard (the main campaign)

| Age | Unit | Category | Idea | Basis |
|---|---|---|---|---|
| I | **Alba River Levies** | Infantry | Levy infantry from the river villages | `[mod]` |
| I | **Sun Riders** | Cavalry | Local light cavalry, early retinue of the Nilfgaardian king | `[mod]` |
| II | **Senate Guard** | Infantry | Disciplined city guard answering to the Senate; weakens when the Senate falls | `[mod]` |
| II | **Daerlan Cavalry** | Cavalry | Heavy provincial cavalry, named for the Daerlan region | `[fan]` Low |
| III | **Legionary Phalanx** | Infantry | First standing infantry; unlocked by the Standing Legions institution (doc 07) | `[mod]` |
| III | **Black Infantry** | Infantry | Elite professional infantry | `[fan]` Low |
| III | **Impera Brigade** | Guard | The emperor's 5,000-strong guard, created in the Torres centralisation; replaces the Senate Guard | `[games]` Medium |
| IV | **Imperial Heavy Cavalry (Nausicaa style)** | Cavalry | Elite shock cavalry | `[games]` Medium |
| IV | **Vrihedd Brigade** | Auxiliary | Elven cavalry auxiliaries in imperial service | `[books]` Medium |
| IV | **Imperial Military Intelligence agents** | Auxiliary/modifier | Spy support, not a fighting unit (doc 06) | `[fan]` Medium |

### 5.2 Northern kingdoms

| State | Age | Unit | Category | Basis |
|---|---|---|---|---|
| **Redania** | II | **Redanian Steeds** (heavy horse) | Cavalry | Redanian horses "unsurpassed" `[fan]` |
| | IV | **Order of the Flaming Rose** | Auxiliary (military order) | Appears with Eternal Fire (doc 05) `[games]` |
| **Temeria** | II | **Vizima Pikes** (city infantry) | Infantry | `[fan]` Medium |
| | III | **Temerian Landsknechts** | Infantry | `[fan]` Medium |
| | IV | **Blue Stripes** | Auxiliary (special forces) | `[games]` Medium |
| **Kaedwen** | II | **Dun Banner** | Cavalry (light) | `[fan]` Medium |
| | IV | **Royal Vanguard** | Cavalry | Henselt-style front-line king `[games]` / `[mod]` |
| **Aedirn** | III | **Aedirnian Rangers** | Auxiliary | Anti-Scoia'tael forces `[games]` |
| **Lyria and Rivia** | III | **Lyrian Yaruga Levy** | Infantry | `[mod]` |
| **Cintra** | II | **Elder Blood Household** | Cavalry | Royal retinue `[mod]` |
| | IV | **Cintran Volunteers** | Infantry | After the fall (1263) `[fan]` |
| **Kovir and Poviss** | III | **Free Company (mercenary cavalry)** | Auxiliary/mercenary | `[fan]` Low |
| **Novigrad (free city)** | II | **City Watch Companies** | Infantry | `[mod]` |

### 5.3 Other powers

| Power | Age | Unit | Category | Basis |
|---|---|---|---|---|
| **Skellige** | I | **Clan Raiders** | Infantry | Clan warbands `[mod]` |
| | II | **Skellige Longship Fleets** | Naval | `[fan]` / `[games]` |
| | III | **Berserker Bands** | Infantry | Berserkers of the bear and other cults `[games]` Medium |
| **Mahakam (dwarves)** | I | **Mountain Axemen** | Infantry | `[mod]` |
| | III | **Dwarven Heavy Guard** | Infantry | Famous heavy armour `[fan]` |
| | IV | **Dwarven Siege Crews** | Siege | Engineering reputation `[mod]` |
| **Aen Seidhe (Dol Blathanna)** | I | **Elven Longbow Archers** | Auxiliary | `[mod]` |
| | III | **Forest Raiders (early Scoia'tael roots)** | Auxiliary | The commandos come later; at 1000 only forest bands `[fan]` |
| **Brokilon** | I | **Dryad Archers** | Auxiliary | `[books]` Medium |
| **Metinna and Maecht** | I | **Markee Horse Archers** | Cavalry | Nomad horsemen `[fan]` |
| **Nazair, Ebbing, southern states** | II | **Southern Spear Banners** | Infantry | `[mod]` |
| **Toussaint** | III | **Ducal Knights** | Cavalry | `[mod]` |
| **Witchers (order)** | III | **Witcher Company** | Auxiliary | Tiny, anti-monster, hired by realms (doc 04) `[mod]` |

Rules of thumb for volume: **3 to 4 unique units per major state, 1 to 2 for minor states**. Anything more is
post-v1 work.

---

## 6. War mechanics specific to the mod

### 6.1 Casus belli and war goals (all `[mod]`, mapped to EU5 CB logic)

| CB / war type | Who | Idea |
|---|---|---|
| **Conquest** | Any | Vanilla-style land grab |
| **Press the Elder Blood claim** | Cintra and its relatives | Dynastic claim (doc 04) |
| **Seven Years' War (situation)** | Temeria, Redania | War over Novigrad, a global situation (doc 03) |
| **Pontar crossing dispute** | Northern states | Fight for river crossings (doc 06) |
| **Imperial annexation** | Nilfgaard | CB generated by conquest progress and the Great Sun's spread (doc 05) |
| **Raid** | Skellige, pirates | Small-scale plunder CB |
| **Reconquest of Elder lands** | Aen Seidhe | Elven claim on lost territory |
| **Holy war** | Great Sun, Kreve, Eternal Fire | Late CBs tied to doc 05 |
| **Rebel suppression** | Any | Vs Scoia'tael risings and peasant revolts (Age IV) |

### 6.2 Total war and scorched earth

Canon: in the First Northern War Nilfgaard waged "total war" on Upper Sodden `[fan]`, and in Verden de Wett's
brutality turned the population against Nilfgaard `[fan]`. Design `[mod]`:

- In **Age IV**, an optional "scorched earth" action reduces local pops and control but also cuts supply and
  raises revolt risk later (the Verden effect).
- Guerrilla resistance appears as rebels after harsh occupation (Verden, Aedirn).
- Mass atrocities carry diplomatic and unrest costs.

### 6.3 Theatres and choke points

From doc 08:

- **Amell Pass and the Alba valley** are the main route from the South to the North; heavy supply strain.
- **Pontar and Yaruga crossings** decide the Northern campaign.
- **Mountains and forests (Mahakam, Brokilon, Kaedwen mountains)** favour defenders and guerrillas.
- **Coasts and islands** favour Skellige raiders and naval supply.

### 6.4 Sieges and fortresses

Canon sieges use trebuchets, catapults, ballistae, towers and rams `[fan]`, plus mages' portals once (Thanedd) `[fan]`.
For the mod: castle and city levels map to fort strength; **Mahakam holds** are very strong; **mage-assisted
siege** is an Age III–IV upgrade (section 7).

### 6.5 Leaders

Generals come from the court (doc 04). Canon commanders (Coehoorn, de Wett, Natalis, Vissegerd, and others) belong to
the 13th century, so for 1000 to 1230 we need **invented or ancestral generals** with traits, while the late-game canon
generals appear as spawn characters `[mod]`. Leader stats must feed siege skill, logistics and morale (EU5) `[EU5, guides]`.

### 6.6 Standing armies and the Nilfgaard edge

Levy-based states fight short, local wars; the Nilfgaardian **Standing Legions** institution (doc 07, Age III)
gives disciplined professionals earlier than the North. This is the game's tech gap behind the Northern Wars.

---

## 7. Magic in war

### 7.1 Canon

- **Sodden Hill** (First Northern War): mages fought on the hill; one source says 14 of 22 mages died and about 100,000
  took part, with at least 30,000 killed or wounded, a humiliating defeat for Nilfgaard `[fan]` Low (figures vary).
- **Portals:** in the Second Northern War, Nilfgaard used mage-made portals to put troops inside Thanedd during the
  coup `[fan]`.
- **Counter-intelligence:** Redania's Intelligence Corps hunted Nilfgaardian magic users afterwards `[fan]`.
- **Neutrality:** the Chapter of Sorcerers claims neutrality and mages generally advise rulers rather than fight
  `[books]` Medium. Individual mages choose sides.
- **Backlash:** in the Third Northern War, Nilfgaard framed the Lodge of Sorceresses, starting a witch hunt; Kovir opened
  its borders to mages `[games]`.
- **Anti-magic:** dimeritium shackles and the Church's hostility to mages (docs 05, 06) `[fan]`.

### 7.2 Design principle

Magic in war must be **rare, powerful, costly and politically risky**. It should shape big battles and sieges,
not fill every army. Mages are **characters first** (doc 04), not mass units `[mod]`.

### 7.3 Proposed mechanics (all `[mod]`)

| Mechanism | Description | EU5 vehicle (To verify) |
|---|---|---|
| **Court mage as commander support** | A mage character attached to an army adds modifiers: morale, fire/shock bonus, siege skill, counter-magic | General or advisor modifier / character trait |
| **Battle Mage Circle** | A tiny auxiliary regiment (Age III–IV), very expensive, high shock damage, vulnerable to dimeritium and low morale | Auxiliary unit type with special upkeep |
| **Mage-assisted siege** | Reduces fort defence or siege time for a limited time | Siege modifier from a mage leader |
| **Portals** | One-off event or rare decision: move or reinforce an army across a distance; not a general mechanic | Event or situation action |
| **Weather and terrain working** | Small chance events (fog, storm) from mages; flavour | Events |
| **Dimeritium and anti-magic troops** | Counter units and shackles; cheap counter to battle mages | Auxiliary unit or modifier; good dependency on doc 06 goods |
| **Neutrality pact** | A Chapter law that makes mages refuse or limit service; rulers can break it at a political cost | Law or decision (doc 06) |
| **Witch hunts** | Eternal Fire states can purge mages: kills magic advantage, raises unrest | Late events (doc 05) |

### 7.4 Magic across the four ages

| Age | State of military magic |
|---|---|
| **I** | A few mages advise courts; almost no battlefield role |
| **II** | The Chapter matures; mage advisers, healing and small battlefield support |
| **III** | Battle mage groups appear in some realms; first mage-assisted sieges; Nilfgaard builds its own academy track (Gweision Haul, doc 06) |
| **IV** | Sodden Hill and the great magical clashes; witch hunts and anti-magic units rise; Thanedd-style coup events |

### 7.5 Balance guardrails

- Cap the number of mages per army to one or two characters and a small circle.
- Mages are lost in battle (the Sodden effect: many die), so every use has a real cost.
- Anti-magic counters exist so that magic does not dominate the endgame.
- Nilfgaard and the North get **different** magical styles: the Chapter's tradition versus imperial controlled magic.

---

## 8. Mapping to EU5 and engine risks

| Need | Plan | Risk |
|---|---|---|
| New unit types | Define unit types in data files and unlock them via advances and institutions | To verify file layout; Verified that advances unlock units in general |
| Country- or culture-exclusive units | Use the exclusivity mechanism that vanilla uses for unique units | To verify |
| Removing gunpowder units | Remove or replace the vanilla list | **Risk**: hidden references |
| Siege engines in the Artillery category | Reuse the category with new unit data | To verify |
| Battle mages as an auxiliary | New auxiliary unit with special upkeep | To verify upkeep and caps |
| Mercenaries and free companies | Use EU5's mercenary system if available | To verify (not documented in the sources) |
| New CBs | Add CBs through the war-goal definitions | To verify |
| Casualty and levy scale | Tune with age settings | Balance, not engine |
| Standing army from Age III | Tie to the Standing Legions institution | To verify |

---

## 9. Decisions to take

| # | Question | Recommendation |
|---|---|---|
| 1 | Gunpowder | None in the campaign window; Artillery slot = siege engines |
| 2 | Mages in war | Characters plus a small battle-mage auxiliary from Age III; no mage-heavy armies |
| 3 | Number of unique units | 3 to 4 per major state, 1 to 2 per minor state, for v1 |
| 4 | Army scale | Start small in Age I, canon-sized only in Age IV |
| 5 | Total war | Scorched earth available in Age IV with long-term rebel cost |
| 6 | Portals | One-off events, not a system |
| 7 | Anti-magic | Dimeritium units and Church hostility, tied to docs 05 and 06 |
| 8 | Witcher Company | Include as a tiny hired auxiliary, or leave as characters and events only |

## 10. Open questions to answer from game files

1. Where and how are unit types, regiment sizes, levy rules and maintenance defined?
2. Can a unit be exclusive to one country or culture, and how are unlocks tied to advances and institutions?
3. How are leaders' stats applied, and can we add traits for mage support?
4. How are casus belli, war goals and warscore defined and can we add new CBs?
5. Are mercenaries a system we can reuse, and how are they paid?
6. How are fort levels, sieges and zones of control defined; can Mahakam holds be made extreme fortresses?
7. Can the Artillery category be repurposed for siege engines without code changes?
8. How do age settings (expected army size, control impact on warscore) scale with a 1000 start?

## 11. Sources

- PCGamesN, "War in Europa Universalis 5...": levies, unit types, army management, supply.
- GuildOrder, "Military tech timing and force comp": unit categories, infantry sub-types, unlocks.
- DTGRE EU5 warfare guide: supply, attrition, morale, sieges, leaders.
- Plitch, "Europa Universalis 5 diplomacy and warfare": CBs, war goals, peace, allies.
- Witcher wiki pages: Northern War II and III, Temerian Army, Impera Brigade, Battle of Sodden Hill, Northern Wars.
- TV Tropes (Northern Kingdoms): Blue Stripes, Free Company, Flaming Rose, Redanian, Kaedwenian and Aedirnian forces.
- Docs 01 to 08 for timeline, characters, religion, economy, ages and map.

Wiki figures for army sizes and battle losses conflict between pages, so all numbers here are `[fan]` Low and are replaced by balance values later.
Everything about unit mapping into EU5 is **To verify** against the game files.


## Verified in game files (1.4.10, Gate A)

- Unit types use `copy_from` templates per category and age; exclusivity via `country_potential` / `location_potential`. Artillery is a category (siege engines can reuse it).
- Mercenaries exist (effects and `events/mercs.txt`); chivalric orders have their own folder; casus belli: 70 files + `wargoals/`.
