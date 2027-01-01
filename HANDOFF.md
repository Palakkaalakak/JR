# Handoff — continuing JR with another assistant

Paste the section between the markers into a new session that has this repository (`github.com/Palakkaalakak/JR`, develop on branch `master`). It describes the project, the decisions that override older text, how the author works, and what is unfinished. The facts themselves live in the repository docs and are not repeated here, so they cannot go stale in two places.

---

## Paste from here

I am writing **JR** (working title), the first book of a series, set on Earth about 1,500 years after a catastrophe called **the Cataclysm** (formerly "the Doom"; "Cataclysm" is the only name now). This repository is the world bible. The manuscript is `manuscript/JR_WIP.docx` (about 10,200 words). The finished product is planned as an in-universe encyclopedia; its plan is in `07-reference/encyclopedia-plan.md`.

### Read first, in this order

0. `SUMMARY.md` — a plain-prose summary of everything established so far; read it for orientation, then the detailed docs.
1. `07-reference/encyclopedia-plan.md` — the product plan from my research report. It overrides older repository text where they conflict.
2. `04-history/chronology.md` — the era table, the four dating systems and the long timeline.
3. `01-cataclysm/the-cataclysm.md` — the five-process mechanism. In-world the asteroid impact is only a theory.
4. `02-geography/world-structure.md` — the main canon: Réselia, the Almani Corridor, Cevine, Thalassus and the Throne, the Karois and the Central Bank, the Marreni crater, Parvaan. Also `02-geography/continents.md` and the two `the-lost-continent.md` files (Europe, drowned).
5. `05-states/settlement-government.md` — the general model of late-Lonely-Years settlement government and its open procedural details. Its electoral numbers and terms are guidelines, not universal rules.\n6. `05-states/` (including `05-states/arstiren.md`), `03-peoples/`, `07-reference/in-world-texts.md` (the myth of the Throne of Thalassus, its distortions, the poem), `07-reference/canon-from-manuscript.md`, `07-reference/seeded-mysteries.md`.

### Decisions that override anything older

- **Name:** the project and repository are **JR**. The only trace of the old repository name (a Roblox app) was in `.claude/settings.local.json`, which has been cleaned. The git remote is `https://github.com/Palakkaalakak/JR`.
- **Cataclysm, not Doom.** Everywhere.
- **Dating:** BR/AR are the common notation, AC/BC the older and more disputed one. The Arstian interpretation is used: 0 AC = 400 BR, and the Rediscovery begins at 0 AR = 400 AC. The present is about 1100 AR / 1500 AC; the encyclopaedia is dated 1104 AR / 1504 AC. The Lonely Years run from 400 BR to 0 AR; the Rediscovery 0–300 AR; the Colonial Age 300–700 AR; the Long Acceleration 700–1050 AR; the period after 1050 AR is provisionally the Modern Age.
- **Lonely Years — author-established chronology:** 400–250 BR is a period of near-absolute isolation; most communities become self-sufficient or die out. By around 250 BR, most settlements have council-based government and an elected leader. From 250–130 BR, limited proto-trade develops between nearby settlements, mainly basic goods and barter. From 130–100 BR, local trade expands to commodities and tools. Currency becomes widespread around 100 BR; the earliest reliably verified shared-currency agreement is Morna–Cielfiore, around 102–99 BR.
- **New historical facts in the current encyclopaedia draft:** the first verified ship to reach Avaresse was *the Avaresse*, commanded by Nessey Laurgh and Ava Nestrini; Aitra was discovered around 320 AR and not colonised; colonisation of Avaresse began around 300 AR; the Elsring death estimate is 120 million (about 80%), with the rest absorbed into Lidian and Réselian families; population is estimated at 500 million around 700 AR and 4.5 billion by 1050 AR; the first Lidian–Réselian war was between Avwandi and Coxenú over Avaressian possessions; Ytteran (now Yetria) gained independence from House Yttáry, ruling house of Itria; Cevinese colonial rebellions were suppressed; Parvaan was a Réselian province, not a colony, and became independent.
- **Early settlement-site correction:** during the first 150 years, settlements did not consider defensibility or other outsider-dependent parameters when choosing locations, because there were effectively no outsiders. Do not reintroduce the earlier AI-generated claim that communities selected or defended sites according to external threats.
- **Narrator of the encyclopedia:** the historian of the Grand Duchy of Arstiren, headed by House Arstian. In-universe, flawed, with blind spots. Language (grammar, phonetics) is excluded from the encyclopedia.
- **Academy location and funding:** the Academy is located in the Fenlands of neutral Arstiren. Grand Duke Adran holds the title of Patron and Protector, but the role is mostly ceremonial. All participating nations contribute equally to the Academy's funding.
- **No fractures.** The "Drowned Fractures" web of channels is gone from canon and its document was deleted. Land is continuous within continents. The Almani Corridor stays: a natural strait separating East and West Réselia, internal to Réselia.
- **Cevine's mound** is about Greater Tokyo's urban area (about 8,500 km²), not 80,000 km². Only a small part is inhabited. One entrance, near (1968, 528) on the 2200×1100 map; Thalassus's ships are in the bay to the west, which should keep about its present size but be naturally shaped.
- **Deferred, do not raise unless I do:** who murdered Queen Renilda; who proposed the Academy; "Laurevinism" (do not mention).
- **Still undecided** (see the "open" sections of the docs): the Elsring's society before the extermination; present-day military detail; which Elsring lands are free; the native Elsring name for Avaresse; Aitra's exact location and status; the name of the remaining unnamed non-polar continent; the exact reconciliation of the Arstian five-continent convention with the working geographical inventory (the author suspects northern and southern Lidia may be counted separately in the latter); the continent size-ranking discrepancy in `02-geography/continents.md`; Robert's exact parentage.

### How I work (read carefully; I get angry when this is ignored)

- **Plain, factual, complete prose.** Full connected sentences, with enough context that an outsider could follow. No "caveman bullets", no fragments, no literary flourish, no editorialising.
- **Do not invent facts, and do not write your own proposals into the docs.** If something is open, propose and wait for my approval, ideally as a multiple-choice quiz (AskUserQuestion, 2–4 options, your recommendation first, 1–3 questions per round). Keep running rounds until I say stop.
- **Log only what I said**, in the right doc, as soon as I say it; commit and push after logging. Do not say "logged" and stop: when I give a fact, also help me explore it, with historical precedents and your own ideas, clearly labelled as such.
- **When I correct you, assume I am right.** Fix it briefly, without apology or re-argument, then grep the whole repository for the same wrong claim and fix every instance.
- **Research requests** mean real historical precedents (Venice, Genoa's Bank of Saint George, Medici, Bank of England, Capetians, Sargon and so on), explained as connected development, not scattered facts. Precedents are grounding only, never copied into canon.
- **Presentations and summaries** contain only the world, with no authoring-process content (no mention of this repository, tools or sessions).
- **Third-party briefings** (when I ask for a text another person or AI can use) must be complete, impersonal, with all the context, in one piece, never in parts.
- I write quickly and tersely and swear when frustrated; read the substance. I value token efficiency: small edits, no ceremony.

### Facts I have corrected you on before (do not reintroduce)

- The Karois were only among the strongest houses, never de facto rulers. The treasure Thalassus brought back was openly known, and a reason for the voyage. Cevine before Thalassus was a village-town (not a kingdom); the surrounding polities were some kingdoms, some chiefdoms, some nothing organised, and most united into Cevine after his reign began. Cevine is a cavern with exactly one entrance, not a walled harbour. Each state has its own currency. Cevine's Great Council is largely ceremonial today, and is not the same body as the one-time world Great Council. Lidia and Réselia were never one torn landmass.
- "Thousand years" in the myth is a round-up of about 800 years. Latin and Greek as sacred languages are possible, not necessarily common.

- **Keep the AI log.** After any batch of changes, append an entry to `AI-LOG.md` following its template: files changed, author decisions logged, subagents used (type, model, task, result), checks run, open items. Read its rules before the first entry.
- **Writing style for the docs:** plain, objective, encyclopaedic prose, no dramatic or rhetorical language. The docs are source material for the in-universe encyclopedia (`07-reference/encyclopedia-plan.md`).
- **One branch only:** merge all work into a single branch; do not leave work on separate branches.

### Map work (in progress, continue here)

*Last updated 2026-12-31, about 19:30. Nothing is running. Data (not in the repo): `C:\Users\ingap\Downloads\JR_map_data`. Python 3.15 with numpy, scipy, numba, pillow; nothing more to install. Run the scripts from `maps/sim`.*

**Goal.** A realistic world map made by simulating the Cataclysm on TODAY's Earth, ending close to the layout of `maps/WORLD_sundered_shifted.png`: left = Americas fused (Lidia), top = Asia (probably Avaresse), right pair = Africa split by the Almani Corridor (Réselia), small top-left = Australia, bottom = Antarctica, Europe drowned. All older terrain (V1 to V3 too) is rejected; only positions and rough outlines count. Design: `docs/superpowers/specs/2026-12-30-cataclysm-map-sim-design.md`.

**My rules, in my words**
- "if the range spawns because corect sim stuff makes it spawn that's ok. rememebr we're doing sim to maintani realism and natural conseuqnece" (2027-01-02): do not remove features the simulation produces by correct physics. This covers Australia's western mountain range if it comes from a real collision.
- "I'd rather it all be put inside the simulation as data rather than cheating changes": nothing is moved, cut or sunk during a run. The push is a map of mantle currents, given as input and found by running and comparing.
- "cheat a little and move the eastern fault line a bit with some realistic-ish excuse. Also, this initial hand-changing can be done to other sides of the map too": STARTING data may be edited anywhere, with a reason, listed in design 5.2 and `maps/sim/hand_changes.json`.
- "The fault line tear can only be vertical not horizontal": Africa breaks north to south.
- "the crust failure catastrophe is what makes everything move at insane speeds" (design 5.5).
- "i want the same detail youre using for africa for everything". Avaresse being the largest inhabited continent is ignored for now.
- "just do everything you have full permission. use subagents tho" and later "remember to use subagetns": delegate the legwork.
- "obv always commit to github main": commit and push to `master` after each finished step without asking.
- **"always stop agents to continue later at 95% 5hr limit and update handoff fully for other acc"** (2026-12-31; replaces the earlier permission to run past 94%). Check usage after each step and while agents run.
- Talk to me briefly and plainly. Say what a test is for.

**Latest, in order**
1. "Start the Africa split" (natural path, clean tearing, narrower sea, shown beside the old split). Done, commit `be1f769`: 400 km weak zone (offset 1.2), 5 cm/yr for 4.5 Myr, 75 km nodes, `yield_cont` 3e13. Picture `maps/sim/out/tear_compare.png`.
2. My verdict: **"the new one is too perfect compared to the older one"**. So the new one is NOT accepted. I did like the older one (`out/check_tear_before.png`, code at `e95a424`: "this i like").
3. "fully update ahndoff for other acc" (this update).

**I chose split C ("Use split C. Set the very uneven rock as final, stray lakes included").** Set: `noise` amplitude 0.8 in `hand_changes.json`, `strength_start.npy` rebuilt and equal to variant C. Pictures: `maps/sim/out/tear_variants.png`, `check_tear.png`.

**Tilt of East Africa: I chose 1, the gentle one** (first 3, then "1 actually"). Set in `check_tear.py` (`HINGE`, `SWING*`: 10 cm/yr, centre (45,8), 3000/3800 km). East Africa leans 2.3 degrees and Egypt stays attached. Pictures: `maps/sim/out/check_tear.png` (current state), `tear_tilt.png` (all tilts). Run full-detail tests one at a time (about 16 minutes each); three at once ran out of memory.

**New rule: hand edits to the finished map are allowed, but only at the end** ("we'll apply manual edits at the end"). Until then the simulation is not touched up. Collect candidates here: long inlets in Cameroon and Ghana; stray lakes in West Africa; the side branch south of Egypt; width of the strait (193 km in the south to 822 km in the north; the rough map has 126 to 450).

**Measured so far**
- New smooth split: west/east 62/38, all torn ground within 300 km of the chosen line, sea median 329 km (15S-35S) but 412 km over all latitudes (target about 280); a shorter pull leaves Africa joined.
- India test passes at 7 cm/yr, chosen after seeing results; 5 fails. It does not use the noise (it reads the real `strength.npy`).

**Known failures, still open**
- The test continent (`check_journey_part.py part 200`) still smears and sinks. Review fix A (continental tensile yield) did not solve it, and at 1e13 or 3e12 it made Africa worse (only 40-57% of tearing on the line). The whole-world run got round it with wide currents and the sea-floor law below.
- Trench result in `check_basics.py` got worse again: only 25% of the sea floor sinks within 550 km of the margin (was 70%, before that 79%). Any limit on sea-floor tension causes it. Not solved.
- Ragged coasts in India; high ground wears down too fast; many parameters are from memory or invented (see `out/tuning_log.md`).

**Built, in `maps/sim/`**: `data.py` loaders; `weakness.py` strength of the crust (writes `strength.npy` = real Earth, `strength_start.npy` = with hand changes); `traced_weak_lines.json`; `mesh.py`, `mantle.py`, `crust.py` (moving crust); `plot.py`; checks `check_basics.py`, `check_india.py`, `check_tear.py`, `check_journey_part.py`, `check_journey_rigid.py`; `out/review.md` (independent review), `out/tuning_log.md` (every run).

**CHANGE OF COURSE (my words): "Look at the final map though, all this is obsolete if it has different behaviours with everything else considered."** So nothing is tuned in isolation any more. The whole world runs together, coarse and fast, and every landmass (Africa's split and tilt too) is judged and tuned in that run. The Africa-only settings are a starting point, not final.
- `maps/sim/targets.py` lays each of today's landmasses on the rough map and writes `targets.json`. Both halves of Africa move as a pair (`HINGE`, `OPENING` 5 degrees). Australia and Europe are placed by hand (`PLACE`).
- `maps/sim/world.py [spacing km] [name]` runs everything at once: one broad current per continent on a fixed route and timetable (`ROUTES`). It never looks at where the land is. **To make the map: `python targets.py`, then `python world.py 190`** (about 38 minutes; 250 km gives the same picture faster). Run one at a time.
- **OLDER BASE, replaced by the settings below (Opus agent, finished 2026-12-31; figures recomputed by the main session):** `out/world.png`, `out/australia.png`. All main continents whole and near their places. Dry land, million km2, start to end: West Africa 17.6 to 15.1, East Africa 12.2 to 10.0, Asia 41.7 to 41.5, Australia with New Guinea 8.6 to 8.5, North America 24.4 to 25.5, South America 17.8 to 18.5. On the rough shape: 79, 63, 70, 28, 88, 83%. Australia is low because its rough piece is much smaller than the real continent, which keeps its real size.
- What fixed the land loss: sea floor now also breaks in tension (`tension` 0.25 in `crust.py`), routes no longer run over other land, nameless coastal land rides with its nearest continent.
- **Australia is the north-west landmass** (my correction: "look at the original map"): upright (place: see below).
- Europe now leaves on its own route and drowns in the equatorial Atlantic (1E 7N) as a pale shelf. This agrees with `02-geography/the-lost-continent.md` (shallows in the middle of an ocean). My answer on the place (now 8E 14S, underwater): "leave it for now". Do not ask again; it may change in the manual fixes.
- Not checked: `check_tear.py` was not rerun with the new sea-floor law; other noise seeds not tried. `check_india.py` passes with it (agent's run).
- More candidates for the final hand edits: the Corridor is almost closed at the southern tip (about 46 km at 35S in Africa's own frame) and very wide in the middle and north (600 to 1,070 km); East Africa's southern end trails too far west; Egypt's Mediterranean coast is lost; New Zealand is run into East Africa's south-east coast; loose islands south of Arabia; a bay in north-west Asia; inland seas in the Americas and Queensland; a too-high block in south-east Australia; Greenland stays as a separate piece north of the Americas.
- Earlier runs: `out/world_run1.png`, `out/tuning_log.md`.
- Missing so far: impact and crater, crust failure, erosion, fine detail, climate.

**STOPPED HERE (2026-12-31, "Stop for now cuz i gtg"). Nothing is running.**
My verdicts, in order: "18 and 25 are pretty good but asia and australia need to be more recognisable. The rest is ok"; "sink a smaller portion of europe maybe that'll help asia"; "no, europe has to be unrecognisable meaning recognisable formations like scandinavia must be gone"; of Australia turned 15 degrees: "no it isnt that recogniseable"; of Europe's underwater place: "leave it for now".

**2027-01-01.** Trial n9 (250 km) fixed Australia's false mountain range. Then I said:
- "australia should be further north": `PLACE` moved from 55N to 65N; trial n10 keeps it in one recognisable piece.
- With a red line drawn on today's Europe: "cut asia around about where the red line is, as rn you cut it too much"; "It isnt, look a lot more sunk". The line runs (lon, lat) 62/78, 60/70, 59/61, 55/52, 50/47, 48.5/43 (Caspian), 44/41.5, 39/38, 36/36. Everything west of it sinks with Europe; **everything east of it must stay dry**. In n9 and n10 much land east of the line had sunk (stretched lowlands: Russian plain, north-west Siberia, west Kazakhstan).
Then: "ensure that it tightly follows that fracture line tho and doesnt expand ebyond itlike before"; and "australi looks a little too big. 18mln yearold one is best rn. Try one where australia is in the middle eming i can see half on the right and left of map".

**Current state: trial n16 (250 km)**, `out/world_trial_n16.png`, after "make australia less strecthed and nudge it north abit": Australia at (-168, 68). The stretch comes from the flat (equirectangular) map, not from the rock, so `out/world_shapes_n16.png` also shows the same result in Kavrayskiy VII, which widens the north less. **Not decided which map shape to use** (the rough map and Cevine's coordinates are on the flat 2200x1100 map). Asia breaks on the red line. Not yet run at 190 km.

**Changed since the base:**
- All recognisable Europe drowns. Only the Russian plain east of `EUROPE_EDGE` (Azov to the White Sea) stays with Asia. Drowned Europe goes to 8E 14S, clear of India, which it crushed before.
- Asia upright at (41,44). Australia upright at (-88,55); further north the flat map stretches it too much.
- Australia's rock is one even strong block (`firm` in `hand_changes.json`); the uneven rock tore its coast. All other land keeps split C.
- New routes for Africa, Asia and Australia, searched with land lagging behind its current.

**Best result so far, trial n7 (250 km)**, `out/world_trial_n7.png`, `out/australia_trial_n7.png`: Asia clear (India, Arabia, Turkey, Southeast Asia), Africa whole with its northern coast, West Africa 14.9 million km2. Fault: Australia pushed New Zealand's shelf onto its east side as a false mountain range. n9 only changes Australia's route to avoid that. `out/world.png` and `out/australia.png` are still the older base. Letting New Zealand travel with Australia was rejected: it lands on Greenland.
- Not rerun since these changes: `check_india.py` and `check_basics.py` (`crust.py` is unchanged).

**Next; show me pictures at each stage**
1. Finish the Asia and Australia fix above.
2. Rest of design step 3: add the impact with its crater, and the crust failure, to the whole-world run.
3. Full resolution, settling, sea level, erosion, final detail (terrain read once from real elevation through each marker's source position). Climate last (World Orogen, GPL-3.0, is the candidate), then a climate doc in `02-geography/`, and the Cevine mound and bay fitted to the new coast.

- `maps/README.md` is partly stale (status section at the bottom is correct); the maps section of `SUMMARY.md` still recommends V1, which I rejected.

### Other work products

- A 31-slide summary deck (`JR_World_Summary.pptx`) was built earlier outside the repository. It still uses the old names "Doom" and "Dark Age", shows fractures and the 80,000 km² mound; it needs updating if reused.
- The encyclopedia table of contents is drafted only through "The Lonely Years" header; later chapters remain to be drafted. The Preface is now drafted: the book is titled *An Encyclopaedia of Men*, written by Sir Henry Layworth, Chief Historian of the Most High Archives, for Grand Duke Adran of House Arstian, and dated 7 Aust 1104 AR / 1504 AC. See `07-reference/encyclopedia-plan.md`, `05-states/arstiren.md` and `04-history/chronology.md` for the extracted facts and unresolved discrepancies.

Please continue from here, following all of the above.

## Paste to here

---

## Notes for the author (not for pasting)

- This file is a pointer, not a fact dump. If a fact is missing, put it in the proper doc.
- Known stale or unverified items: `05-states/economy-and-the-council.md` still says "Cevine taxes the world" and should be reviewed; `02-geography/continents.md` has a stale size/centroid table; `maps/README.md` upper sections describe the retired fracture pipeline; `06-houses/` does not exist yet; the README says application code from the old repository is preserved on `master` (not verified after the rename).
