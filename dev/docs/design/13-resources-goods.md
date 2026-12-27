# 13. Resources and goods

Status: first draft (Dec 2026). Scope: which goods the mod keeps, drops or adds, with Dimeritium as the first new good.
Tags: `[books]`, `[games]`, `[fan]` (wikis, articles), `[map]`, `[mod]` (our decision).
Confidence: High / Medium / Low. EU5 mapping: Verified (checked in this repo) / To verify (needs a game test).

Related: [12-real-world-analogues.md](12-real-world-analogues.md), [03-mechanics.md](03-mechanics.md),
[07-technology-ages.md](07-technology-ages.md) (ages), [06-government-economy.md](06-government-economy.md), [11-geography-hierarchy.md](11-geography-hierarchy.md).

---

## 1. Summary

1. Vanilla goods cover a medieval economy well. Our problem is not a lack of goods but the **wrong goods in the wrong
   places**: the generated location templates give maize, rice and camels to 40 locations of a northern-temperate map.
   This is fixed by the template pass (section 5), not by new content.
2. **Dimeritium** is the one lore good the game lacks. Proposal in section 3.
3. **Firearms and artillery are not unreachable.** Our age 2 starts in 1100 and the vanilla gunpowder advance sits in age 2,
   with artillery in age 4 (1240). Section 4.
4. Few other lore resources need a new good. Silver, amber, salt, iron, wine and medicaments already exist; what they
   need is placement.

---

## 2. What the lore says about resources

| Resource | Where, and what for | Source / confidence |
|---|---|---|
| **Dimeritium** | A rare bluish mineral that blocks the flow of magical energy (bracelets, collars, shackles for mages). Mostly mined in Kovir and Poviss. Alloyed with iron. Some very powerful sorcerers can overcome it. | `[fan]` Looper (cites an in-game book). Medium |
| **Silver** | Kovir's wealth. A rich vein was found in the Tir Tochair valley around 720, before which the northern dwarves mined only modest tin and iron. Silver is also the monster-slaying metal of the witchers. | `[fan]` PPE (Polish article, partly speculative), `[games]`. Medium |
| **Iron and steel** | Mahakam is the largest exporter of iron and steel to the Northern Kingdoms and Nilfgaard; its iron is "considered the best in the world". Mount Carbon is the capital. | `[fan]` Witcher wiki. Medium |
| **Amber and salt (brine)** | Poviss: "rich in amber and brine". Port Vanis has a salt market. | `[fan]` PPE. Medium |
| **Wine** | Toussaint, and the Sodden vineyards. | `[fan]` fables.gg. Medium |
| **Grain, river trade** | Pontar valley (Redania, Temeria, Kaedwen), Novigrad as the grain port. | `[fan]` Medium |
| **Ships and timber** | Skellige longships; Skellige wood and fur. | `[fan]` Medium |
| **Herbs and alchemy** | Herbal and alchemical ingredients are everywhere in the games. Oxenfurt and Novigrad run medical schools. | `[games]` Medium |
| **Monster parts** | Trophies and ingredients are the witchers' trade, not a mass commodity. | `[games]` Medium |

No other metal or mineral appears often enough to need its own good. Meteoric iron, elven steel and "witcher steel" are crafted
goods or items, not resources a province mines `[mod]`.

---

## 3. New good: Dimeritium

### 3.1 Design

| Field | Proposal | Why |
|---|---|---|
| id | `dimeritium` | Matches the in-game English name. |
| `method` | `mining` | It is a mineral. |
| `category` | `raw_material` | Mined by RGOs (resource-gathering operations). |
| `default_market_price` | 10 (vanilla gems 4, gold 8) | Rare and strategic; just above gold. Tune in playtest. |
| `transport_cost` | 0.5 (as gems) | Small, valuable. |
| `demand_add` | `nobles = 0.05` at first (as gems) | Gives the market something to buy it. A mage-control mechanic can replace this later. |
| `location_potential` | Mountain topographies only (static triggers) | Matches the lore. Verify the syntax in a game test. |
| Placement | 3 to 6 mountain locations in Kovir and Poviss, rarely elsewhere (mountains near Aedirn) | Lore says "mostly Kovir and Poviss". |

### 3.2 What to add (EU5 mapping)

Vanilla goods are declared in `in_game/common/goods/00_raw_materials.txt` (Verified). A new good needs:

1. A definition in a new file, for example `in_game/common/goods/af_goods.txt`.
2. A map colour `goods_dimeritium` in `main_menu/common/named_colors/02_map.txt` (vanilla `goods_gems` is defined there).
3. Localization keys `dimeritium` and `dimeritium_desc` in `main_menu/localization/english/goods_l_english.yml`
   (vanilla `gems` and `gems_desc` are on lines 48-49).
4. A goods icon. The vanilla icon files are not in this repo, so we do not know the path. **To verify.**
5. `raw_material = dimeritium` in the chosen location templates.

### 3.3 What makes it matter

A bare raw material changes only income. Real use comes from a purpose. Options, cheapest first:

- **A. Luxury only.** Nobles demand it (3.1). Costs nothing, but does not feel like Dimeritium.
- **B. Mage-control building or law.** A building or government reform that consumes Dimeritium to suppress mages in a state
  (`Chapter` or `Witch hunters`; see doc 04 and the Chapter work). The vanilla `production_methods` and `building_types`
  show how goods are consumed (the weapon guild takes `lumber`, `coal`, `tools`). **To verify** how to attach a
  mage-related modifier to a consumed good.
- **C. Export as a diplomatic lever.** Kovir and Poviss sell it to Nilfgaard, Redania and others; an embargo is a casus belli.
  Needs events.

Recommendation: ship A with the good, add B when the mages and Chapter mechanics exist `[mod]`.

---

## 4. Firearms and artillery

Our ages are 1 (year 1), 2 (1100), 3 (1180), 4 (1240); ages 5 and 6 never begin (see `in_game/common/age`, Verified).
Vanilla advances keep their age keys, so:

- `gunpowder_advance` is in **age 2** (1100). Early arquebusiers (`unlock_early_arquebusiers_advance`) and the
  `cannon_maker` building follow.
- `artillery_institution_advance` is in **age 4** (1240); musketeers, cannons and the firearms and cannon factories hang off it.
- Goods `firearms`, `cannons` and `saltpeter` exist and are used by production methods and buildings.

The Witcher setting has no gunpowder in the books, so these are out of place. Dwarven explosives and bombs appear in the games,
which can stay as flavour `[games]` Medium.

**Proposal** `[mod]`: do not delete vanilla files (the rule of the repo is "mod overrides vanilla file with the same path", and
deleted files are not removed). Instead:

1. Override `advances/2_army_unlocks.txt`, `1_building_unlocks.txt` and `0_age_of_renaissance.txt` so gunpowder and
   artillery advances unlock nothing, or are blank.
2. Optionally keep a dwarven "siege engineer" unit as a replacement.
3. Keep the goods `firearms`, `cannons` and `saltpeter` defined (so the code that references them keeps loading), but give no location
   those as a raw material.

Scope: a separate task. It needs a list of every reference, because some vanilla files require these advances.

---

## 5. Placement: the template pass

Every vanilla `raw_material` that appears in `location_templates.txt` today (counts from the file):

| Group | Count today | Plan |
|---|---|---|
| wheat 43, wild_game 28, lumber 27, wool 22, livestock 20, legumes 14, fiber_crops 15, fruit 11, fish 7, fur 15, beeswax 12, wine 15, millet 18 | | Keep. Reassign by region and terrain. |
| iron 14, copper 12, tin 7, stone 6, marble 6, lead 4, silver 3, coal 3, goods_gold 5, salt 4, clay 4, gems 1, dyes 2, olives 4, horses 7 | | Keep. Mountains and rivers decide placement. |
| **maize 19, rice 17, camels 4** | 40 | **Wrong for this setting. Replace.** |
| cotton 3, sugar 3, incense 1 | 7 | Remove or keep for the far south in phase 3. |

Vanilla goods we should not place anywhere in phase 1 (out of the setting): maize, rice, potato, sugar, tobacco, cocoa, coffee, tea,
pepper, cloves, chili, saffron, elephants, ivory, incense, silk, cotton, camels (the last six may return for Ofier and
Zerrikania in phase 3).

Draft assignment by region `[mod]` Low (to be edited by the map owner):

| Region | Main goods |
|---|---|
| Kovir and Poviss | silver, **dimeritium**, tin, amber, salt, fish, lumber, fur |
| Mahakam and the Blue Mountains | iron, copper, coal, stone, marble, gems, tin |
| Redania and the Pontar valley | wheat, livestock, lumber, wool, beeswax, fiber_crops, fish |
| Temeria, Velen, Sodden | wheat, legumes, livestock, wine (Sodden), fruit, wild_game |
| Kaedwen, Aedirn | wheat, millet, livestock, fur, iron, lumber |
| Skellige | fish, wool, fur, lumber, wild_game, salt |
| Brokilon and the forests | lumber, fur, wild_game, beeswax, medicaments |
| Alba and Nilfgaard | wheat, olives, wine, fruit, horses, clay, marble, dyes |
| Toussaint | wine, olives, fruit, wheat |

---

## 6. Next steps

1. Create `af_goods.txt` with `dimeritium`, add the colour and localization (3.2), and put it in a few Kovir and Poviss mountain templates.
2. Replace maize, rice and camels in the 40 affected location templates.
3. Decide the firearms cleanup (section 4): list the references first.
4. Later: the mage-control use of Dimeritium (3.3 B), with the Chapter and witch-hunter work.

---

## Sources

- [What is Dimeritium in the world of The Witcher? (Looper)](https://www.looper.com/718073/what-is-dimeritium-in-the-world-of-the-witcher)
- [Mahakam (Witcher wiki)](https://witcher-games.fandom.com/wiki/Mahakam)
- [Overview, state of the world (fables.gg)](https://fables.gg/worlds/witcher-qf0w02e2rjwh/lore/state-of-the-world)
- [Kovir, the richest land of the Continent (PPE, in Polish)](https://www.ppe.pl/publicystyka/371600/wyruszamy-do-koviru-najbogatszej-krainy-kontynentu-ktora-w-wiedzminie-4-moze-skrasc-kazde-serce.html)


---

## Update 2026-12-27 (owner research)

- **Dimeritium has a fourth site in Gemmera** (Tir Tochair foothills): the only southern source, and the stated reason for Emperor Fergus var Emreis conquering Gemmera in 1226. In the year 1000 Gemmera is not yet Nilfgaardian, so the first Nilfgaardian dimeritium comes with that conquest. `[books/fan]` Medium.
- **Kovir mines over 80% of the Continent's gold**, plus silver, iron and dimeritium; glass and salt are its traditional monopolies. Gold is therefore placed in Kovir (3 locations) and removed from Mahakam and Lete. Kovir has no timber.
- Potatoes: the lore names them in Gemmera. **Decision 2026-12-27: potatoes are allowed from day one.** The vanilla good is a New World good (`origin_in_new_world = yes`, tag `new_world_goods`, spread by the Columbian Exchange); the mod copy of `03_food.txt` drops both lines. To verify in game: whether the good now appears in markets from the start and what else keys on that tag.
- Mandrake is written as `medicaments` for now (Vicovaro, Ymlac).
- New goods planned: `fisstech` (industrial good made in special buildings, a geopolitical weapon like opium; icon exists). Design to follow.
- Details and placements: doc 14, section 6.


Update 2026-12-27 (2): **gems** have one site, Davor's Depths (Mahakam), which floods in 1267 and becomes a fishery (doc 14, section 7.1).
