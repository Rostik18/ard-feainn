# 12. Real-world analogues and vanilla asset reuse

Status: first draft (Dec 2026). Scope: which real countries the Witcher realms resemble, and which vanilla EU5
graphics we borrow for them.
Tags: `[books]`, `[games]`, `[fan]` (articles, wikis, forums), `[map]`, `[mod]` (our decision).
Confidence: High / Medium / Low. EU5 mapping: Verified (checked in this repo) / To verify (needs a game test).

Related: [05-cultures-religions.md](05-cultures-religions.md) (cultures and groups),
[02-world-state-1000.md](02-world-state-1000.md) (polities), [11-geography-hierarchy.md](11-geography-hierarchy.md).

---

## 1. Read this first: what the analogues are, and are not

Two separate things live in this document, and they must not be mixed up:

1. **Evidence.** Where critics, fans or the games themselves point to a real-world parallel (section 2).
2. **Proxy.** Which vanilla EU5 graphics, flags and name lists we reuse for each realm (sections 3 and 4).
   This is a **design decision `[mod]`**. It needs a parallel to be *useful*, not to be *true*.

Caveats about the evidence:

- Sapkowski himself calls his world "a quasi-world; it's merely a background", and says fantasy is "grounded in
  medieval reality, but who says it is the medieval reality?" `[fan]` Medium (quoted in a Gamepressure editorial).
  He has also reportedly denied that the setting is built on Slavic mythology, and that Nilfgaard copies Rome
  `[fan]` Low (secondhand: GamesRadar relays a Reddit translation of an interview).
- Even the article most often cited for "Redania = Poland" concludes the similarities are **incidental** and that
  Sapkowski denied any political intent `[fan]`.
- The Witcher's setting at 1000 has no canon of its own; every realm is a young Landings-era state `[mod]`.
  Real parallels belong to the 13th century (the canon period), so they are loose flavour for us, not a template.

So: Redania looks like Poland(-Lithuania) strongly enough to justify borrowing Polish graphics, but it is **not** a
claim that Sapkowski wrote Redania as Poland, and we do not copy Polish history one to one.

---

## 2. Evidence by realm

| Witcher place | Real-world parallel | Evidence | Source / confidence |
|---|---|---|---|
| **Redania** | Poland, and the Polish-Lithuanian Commonwealth | Crowned eagle on red, close to the Polish eagle. Sea in the west, mountains in the east, lowland between (rotated 90 degrees it resembles Poland). Pontar plays the Vistula's role, carrying grain to Novigrad. Redanian anthem adapts the medieval Polish hymn *Gaude Mater Polonia*. Noble-dominated society with bound peasants, like the 17th-century Commonwealth. Royal names (Radovid, Dambor, Sambuk) and place names (Lukomorze, Holopole) sound Polish. Union with Yamurlak is compared to the 1569 Union of Lublin. | `[fan]` Gamepressure editorial. High for the look, Medium for the politics |
| **Novigrad** | Gdansk / the Free City of Danzig | A free city inside a kingdom, similar arms, and a dock crane said to copy Gdansk's *Krantor*. The name likely echoes Novgorod, another independent trade republic. | `[fan]` TheGamer, Gamepressure. Medium-High |
| **Oxenfurt** | Krakow (architecture) and Oxford (name) | The articles disagree. TheGamer says its look matches Wawel Castle and Piasek Island in Krakow. The Witcher wiki trivia says the Academy is likely modelled on Oxford or Cambridge. Our reading: **Oxford in the name, Krakow in the stone**. | `[fan]` Medium. We use the Krakow side for graphics |
| **Velen** | Poland's countryside in miniature (windmills, forests, marsh); a fan guess adds the Netherlands | Lucian's windmill matches a museum windmill in Maurzyce, Poland. Lindenvale resembles Zalipie, which the Polish edition names Zalipie. | `[fan]` TheGamer. Medium (Poland), Low (Netherlands) |
| **Temeria** | France | Heraldry, political and military structure (fan list). Gamepressure notes that southern Temerian villages sound Polish (Wronce, Podgaje, Zalipie, Glinsk), so the parallel is not clean. | `[fan]` TV Tropes (speculation). Low-Medium |
| **Toussaint** | Gothic France with Mediterranean (Italian, Spanish) touches; Provence and Occitan fit best | Architecture and armour; wine and food references. | `[fan]` TheGamer, TV Tropes. Medium |
| **Skellige** | Celtic Ireland and Scotland, with a Norse layer (Norse-Gael Hebrides) | The name comes from Ireland's Skellig Isles, the clan names are Irish. TheGamer says the usual "Vikings" reading is only half right. | `[fan]` TheGamer. Medium |
| **Nilfgaard** | Rome (a small southern republic that grows into an empire); a Nazi-Germany reading of the 1939 invasion; Germany or the Ottomans (forum guess) | Looper lists the Rome and Germany comparisons and says none is author-confirmed. | `[fan]` Looper, TV Tropes. Low-Medium |
| **Kaedwen** | Russia (forum guess) | No evidence beyond the guess; it is a cold, mountainous, militarised kingdom. | `[fan]` TV Tropes. Low |
| **Cintra** | England (heraldry); Byzantium or Hungary (forum guesses). **Our note:** the name matches Sintra in Portugal. | Name only. | `[fan]` TV Tropes Low; the Sintra link is `[mod]` Low |
| **Kovir and Poviss** | Pre-WWI USA (forum guess, an anachronism for us). Our reading for 1000: Baltic and Hanseatic merchants. | Mercantile expansion; the Hengfors name sounds like Swedish *-fors* places (our inference). | `[fan]` TV Tropes Low; the Hansa link is `[mod]` Low |
| **Aedirn** | None found. | Not covered by any source. | `[mod]` Low (proposal in 3.2) |
| **Aen Seidhe, Skellige, Nilfgaard languages** | Celtic | Elder Speech is Celtic-flavoured; Nilfgaardian and Skellige dialects descend from it. | `[books]` High (already in doc 05) |

---

## 3. Proxy: which vanilla graphics each culture borrows

### 3.1 How the mechanism works (Verified in this repo)

- Every vanilla culture carries `tags = { ... _gfx ... }` (for example `greater_polish` has
  `polish_gfx west_slavic_gfx slavic_gfx eastern_european_gfx european_gfx`).
- Those tags select the art set. Flag and coat-of-arms rules test `gfx_culture_applicable = <tag>` in
  `main_menu/common/flag_definitions`. Unit art takes `gfx_tags` in `in_game/common/unit_types`
  (the readme also lists `force_culture_gfx`). Buildings, clothing and portraits are expected to use the same
  tags **(To verify in game)**.
- Our four cultures in `in_game/common/cultures/af_cultures.txt` (`nilfgaardian`, `temerian`, `redanian`,
  `novigradian`) all use the generic `{ western_european_gfx european_gfx }` today. This is the file to change.
- Available vanilla tags that matter to us include: `polish_gfx`, `west_slavic_gfx`, `czech_gfx`, `east_slavic_gfx`,
  `ruthenian_gfx`, `north_german_gfx`, `south_german_gfx`, `german_gfx`, `french_gfx`, `occitan_gfx`, `iberian_gfx`,
  `portuguese_gfx`, `english_gfx`, `scottish_highland_gfx`, `gaelic_gfx`, `irish_gfx`, `celtic_gfx`, `norwegian_gfx`,
  `swedish_gfx`, `roman_gfx`, `south_italian_gfx`, `mediterranean_gfx`, `hungarian_gfx`, `finnish_gfx`.

### 3.2 Proposed tag sets

| Mod culture | Real model | Proposed `tags` (most specific first) | Confidence |
|---|---|---|---|
| `redanian` | Poland | `polish_gfx west_slavic_gfx slavic_gfx eastern_european_gfx european_gfx` (copy of `greater_polish`) | High (as a look) |
| `novigradian` | Gdansk | `polish_gfx north_german_gfx german_gfx european_gfx` (Polish and Hanseatic mix) | Medium |
| Velenian (planned) | Polish countryside | Same as `redanian` | Medium |
| `temerian` | France | `french_gfx western_european_gfx european_gfx` | Low-Medium |
| Toussaint (planned) | Provence | `occitan_gfx french_gfx western_european_gfx european_gfx` | Medium |
| Skelliger (planned) | Norse-Gael | `scottish_highland_gfx gaelic_gfx norwegian_gfx european_gfx` | Medium |
| `nilfgaardian` | Rome | `roman_gfx south_italian_gfx mediterranean_gfx european_gfx` | Low-Medium |
| Kaedweni (planned) | Russia or Ruthenia | `east_slavic_gfx ruthenian_gfx slavic_gfx eastern_european_gfx european_gfx` | Low |
| Aedirnian (planned) | Bohemia (our proposal) | `czech_gfx west_slavic_gfx slavic_gfx european_gfx` | Low |
| Kovirian (planned) | Hansa and Baltic | `swedish_gfx north_german_gfx finnish_gfx european_gfx` | Low |
| Cintran (planned) | Sintra (name) | `portuguese_gfx iberian_gfx european_gfx` (alternative: `english_gfx`) | Low |
| Lyrian and Rivian (planned) | None found | Undecided. Candidate: `south_german_gfx` or `hungarian_gfx` (a border march feel). | Low |
| Aen Seidhe (planned) | Celtic | `welsh_gfx celtic_gfx` | Low |

Rules of thumb `[mod]`:

- **Borrow the look, not the culture.** We use graphics tags only. We do **not** make `redanian` a member of
  `polish_group` or give it `polish_dialect`, because that would pull in vanilla opinions, language
  relations, names and modifiers. Keep `nordling_group` and `common_speech_dialect`.
- The same Polish tag set can serve several Nordling cultures at once (Redanian, Velenian), which gives a
  consistent "northern realm" look; Temeria then reads as the French-style rival, as in the Seven Years' War.
- When a realm's parallel is weak (Aedirn, Cintra, Lyria), pick tags for gameplay readability: neighbours should
  look different from each other.

---

## 4. Other vanilla assets to reuse

| Asset | What to borrow | Status |
|---|---|---|
| **Flags and coats of arms** | Eagle and cross-style templates for Redania (Poland-like); lilies for Temeria; the Novigrad arms from Gdansk-like templates | To verify. Flag rules are keyed on gfx tags, so section 3 gets us part of the way. |
| **Name lists** | Polish given names for Redanian characters, French for Temerian, Irish and Norse for Skellige | To verify where name lists live. Canon names (Radovid, Foltest, Henselt) are fixed anyway. |
| **Institutions and buildings** | A Krakow-style university (vanilla university building) for Oxenfurt; free-city and trade-league content from Gdansk and the Hansa for Novigrad and the Hengfors League | To verify |
| **Historical templates** | Vanilla Poland's 1000s start (Piast duchy, later the Commonwealth) as a reference for Redanian government and estates; Gdansk and the Teutonic Order for the Novigrad conflict | Reference only `[mod]` |

---

## 5. Open questions

1. Do we want `novigradian` to stay a separate culture (see doc 05, section 3.2) now that it also has its own
   art set? A separate art set is an argument for keeping it.
2. Is `roman_gfx` enough for Nilfgaard, or do we want a distinct Alban look later (the Senate and a monarchy
   with Roman forms)? Test in game before investing.
3. Does Oxenfurt need a Krakow-style event chain (a Crown-founded university), or is the existing
   Redanian setup enough? Depends on how many Oxenfurt locations we paint.
4. Aedirn, Lyria, Rivia and Cintra have weak or no real parallels. Decide whether to give them a deliberately
   different look from their neighbours rather than a "true" one.

## Next steps

- Update `tags` for the four existing cultures in `af_cultures.txt` (section 3.2) and test in game: flags,
  unit models, city and building art, portraits.
- Record in this doc which assets actually changed (fill the "To verify" cells).
- Extend the table as more cultures are added to doc 05.

---

## Sources

- [Is Redania a Witcher-image of Poland? (Gamepressure)](https://www.gamepressure.com/e.asp?ID=1457)
- [Witcher 3 locations and their real-life inspirations (TheGamer)](https://www.thegamer.com/witcher-3-locations-real-life-inspirations/)
- [How the Witcher franchise mixes fantasy with the modern world (Gamepressure)](https://www.gamepressure.com/editorials/how-the-witcher-franchise-mixes-fantasy-with-modern-world/zb155)
- [The untold truth of the Nilfgaardian Empire (Looper)](https://looper.com/710236/the-untold-truth-of-the-witchers-nilfgaardian-empire)
- [The Witcher creator says the series was never directly based on Slavic mythology (GamesRadar)](https://www.gamesradar.com/the-witcher-creator-says-the-series-was-never-directly-based-on-slavic-mythology)
- [Oxenfurt Academy (Witcher wiki)](https://witcher.fandom.com/wiki/Oxenfurt_Academy)
- [The Witcher, "Wild Mass Guessing" (TV Tropes)](https://www.tvtropes.org/pmwiki/pmwiki.php/WMG/TheWitcher). Forum speculation only; no author confirmation.


---

## Update 2026-12-27: Rivia and Otok

The owner's lore research names the industrial centre of Aedirn as **Otok** (west of Vengerberg, near the mountains). The location `rivia_plateau_loc` should be renamed `otok` (listed in `dev/data/pending_renames.csv`; apply everywhere when the mod is next changed).
