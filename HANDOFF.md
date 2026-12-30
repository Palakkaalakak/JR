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
5. `05-states/` (including `05-states/arstiren.md`), `03-peoples/`, `07-reference/in-world-texts.md` (the myth of the Throne of Thalassus, its distortions, the poem), `07-reference/canon-from-manuscript.md`, `07-reference/seeded-mysteries.md`.

### Decisions that override anything older

- **Name:** the project and repository are **JR**. The only trace of the old repository name (a Roblox app) was in `.claude/settings.local.json`, which has been cleaned. The git remote is `https://github.com/Palakkaalakak/JR`.
- **Cataclysm, not Doom.** Everywhere.
- **Dating:** BR/AR are the common notation, AC/BC the older and more disputed one. The Arstian interpretation is used: 0 AC = 400 BR, and the Rediscovery begins at 0 AR = 400 AC. The present, about 1500 AC, is about 1100 AR. The first era is **The Lonely Years** (0–400 AC), no longer "the Dark Age".
- **Narrator of the encyclopedia:** the historian of the Grand Duchy of Arstiren, headed by House Arstian. In-universe, flawed, with blind spots. Language (grammar, phonetics) is excluded from the encyclopedia.
- **Academy location and funding:** the Academy is located in the Fenlands of neutral Arstiren. Grand Duke Adran holds the title of Patron and Protector, but the role is mostly ceremonial. All participating nations contribute equally to the Academy's funding.
- **No fractures.** The "Drowned Fractures" web of channels is gone from canon and its document was deleted. Land is continuous within continents. The Almani Corridor stays: a natural strait separating East and West Réselia, internal to Réselia.
- **Cevine's mound** is about Greater Tokyo's urban area (about 8,500 km²), not 80,000 km². Only a small part is inhabited. One entrance, near (1968, 528) on the 2200×1100 map; Thalassus's ships are in the bay to the west, which should keep about its present size but be naturally shaped.
- **Deferred, do not raise unless I do:** who murdered Queen Renilda; who proposed the Academy; "Laurevinism" (do not mention).
- **Still undecided** (see the "open" sections of the docs): the Elsring's society before the extermination; present-day military detail; which Elsring lands are free; the native Elsring name for Avaresse; Aitra's exact location and status; the name of the remaining unnamed non-polar continent; the basis of the Arstian five-continent count; the continent size-ranking discrepancy in `02-geography/continents.md`; Robert's exact parentage.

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

*Last updated 2026-12-30. Work in `C:\Users\ingap\Downloads\JR\.claude\worktrees\repo-sync-github-b039f4`, branch `claude/repo-sync-github-b039f4`. Everything is committed and pushed to GitHub `master`. Data (not in the repo): `C:\Users\ingap\Downloads\JR_map_data`. Python 3.15 with numpy, scipy, numba, pillow; nothing more to install.*

**Goal.** A realistic world map made by simulating the Cataclysm on TODAY's Earth, ending close to the layout of `maps/WORLD_sundered_shifted.png`: left = Americas fused (Lidia), top = Asia (probably Avaresse), right pair = Africa split by the Almani Corridor (Réselia), small top-left = Australia, bottom = Antarctica, Europe drowned. All older terrain (V1 to V3 too) is rejected; only positions and rough outlines count. The design is approved: `docs/superpowers/specs/2026-12-30-cataclysm-map-sim-design.md`.

**My rules, in my words**
- "I'd rather it all be put inside the simulation as data rather than cheating changes": nothing is moved, cut or sunk during a run. The push is a map of mantle currents, given as input and found by running, comparing and rerunning.
- "cheat a little and move the eastern fault line a bit with some realistic-ish excuse. Also, this initial hand-changing can be done to other sides of the map too": the STARTING data may be edited anywhere, with a reason, listed in design 5.2 and `maps/sim/hand_changes.json`.
- "The fault line tear can only be vertical not horizontal": Africa breaks north to south, because the Corridor separates East and West Réselia.
- "the crust failure catastrophe is what makes everything move at insane speeds" (design 5.5).
- "i want the same detail youre using for africa for everything". Avaresse being the largest inhabited continent is to be ignored for now.
- "just do everything you have full permission. use subagents tho" (said for step 2). Work may go past the 94% usage limit if this file is updated after every step.
- "obv always commit to github main": after every finished step, commit and push to `master` (the main branch here) without asking.
- Talk to me briefly and plainly. Say what a test is for; the India test confused me.

**Built, in `maps/sim/`**
- `data.py` loaders; `weakness.py` strength of the real crust (writes `strength.npy` = real Earth and `strength_start.npy` = with my hand changes); `traced_weak_lines.json` 28 approximate old rifts and joins; `weakness_check.py` picture of it.
- `mesh.py`, `mantle.py`, `crust.py`: low-resolution (150 km) moving crust that drifts, tears, collides and swallows sea floor. `plot.py`; `check_basics.py`, `check_india.py`, `check_tear.py` (run from `maps/sim`, 1 to 5 minutes each). Pictures and `tuning_log.md` (every run) in `maps/sim/out/`.

**Results**
- **I like the north-south Africa split in `check_tear.png` ("this i like"): keep this line and this look.** Real parts: Sirte rift (Libya), western arm of the East African Rift (great lakes), its south-western branch to the Okavango. Invented joins: Chad to Darfur to the lakes, and Okavango to the Cape.
- Africa: the line runs Libya, Chad, Darfur, great lakes, Okavango, Cape, pieces 61/39 west/east (rough map 57/43). With an east-west pull of 5 cm/yr a sea opens the whole length and all torn ground is on the line. The script still prints "joined by dry land", probably the way round through Turkey and Europe (not verified). At 8 cm/yr an earlier east-west test shredded Africa: keep pulls moderate.
- India test (undo the real collision, replay it, compare with the real Tibet) passes: 2.53 million km2 above 3000 m, real 2.88; without India 0.039. But only at 7 cm/yr, chosen after seeing results; 5 fails.
- Known faults: ragged coasts and holes in India; today's high ground shrinks to 62% in 50 million simulated years; many parameters are from memory or invented (listed in the log).

**NEXT TASK: a more realistic Africa split. Not started; no code changed.** I ordered: "Do the first three. Natural path, clean tearing, narrower sea; then show it beside the current split", then "put it in the handoff dont do it now". So start here when I say to continue. Keep the route and the west and east pieces.
1. *Natural path.* Replace the thin line (110 km, strength -1.8) in `hand_changes.json` / `apply_hand_changes` with a zone about 400 km wide in total on the same points. Inside it, lower the REAL strength map by an offset and keep its contrasts, so the tear goes round hard cores and along real cracks. Today the firm-ground floor (-0.1) wipes those contrasts out; keep it only outside the zone. If the path is still too smooth, small seeded strength variation may be added to all continental crust; say so if done.
2. *Clean tearing.* Fixes A and C of `maps/sim/out/review.md`, as general laws in `crust.py` (nothing Africa-specific). Test first with `python check_journey_part.py part 200`: now 84% of the continent is below the sea at 60 Myr; it should give whole pieces and new sea floor, volume conserved.
3. *Narrower sea.* The strait on the rough map measures 126 to 450 km, mostly 240 to 330 km between 15S and 35S. Aim for a median of about 280 km. Set how long the pull lasts beforehand and find it by reruns; do not stop a run on a measured gap. 150 km spacing is probably too coarse; try 75 to 100 km in `check_tear.py`.
4. *Check and show.* `check_tear.py` should judge "joined by dry land" on African ground only and print the gap by latitude. Save `out/tear_compare.png`: before (`out/check_tear_before.png`, the split I liked, code at commit e95a424) beside now, same scale. Rerun `check_basics.py` and `check_india.py` with one shared set of parameters; report failures honestly. Log every run in `tuning_log.md`.

**Review done, read `maps/sim/out/review.md`:** India reproduces, no hidden steering, long drift is good, but a continent only partly inside a current smears and drowns where it should tear. The model is NOT ready for the global run until fixes A, B and C there are made. `check_journey_rigid.py` and `check_journey_part.py` are the reviewer's test scripts.

**Next, without waiting for me; show me pictures at each stage**
1. The Africa task above (it includes review fixes A and C), then review fix B (currents wide enough for a whole continent).
2. Step 3 of the design: today's Earth (`earth_markers(mesh, strength="strength_start.npy")`), impact, crust failure, and the search for the currents. Approximate journeys: Americas 2,600 km, Asia 3,900, Africa 12,500, Australia 14,500; Africa ends near today's Australia, so Australia must leave first.
3. Then full resolution, settling, sea level, erosion, final detail (terrain is read once from the real elevation, through each marker's source position). Climate comes last; World Orogen (GPL-3.0, imports a heightmap) is the candidate. Then a climate doc in `02-geography/`, and the Cevine mound and bay fitted to the new coast.

- `maps/README.md` is partly stale; its status section at the bottom is correct.

### Other work products

- A 31-slide summary deck (`JR_World_Summary.pptx`) was built earlier outside the repository. It still uses the old names "Doom" and "Dark Age", shows fractures and the 80,000 km² mound; it needs updating if reused.
- The encyclopedia table of contents is drafted only through "The Lonely Years" header; later chapters remain to be drafted. The Preface is now drafted: the book is titled *An Encyclopaedia of Men*, written by Sir Henry Layworth, Chief Historian of the Most High Archives, for Grand Duke Adran of House Arstian, and dated 7 Aust 1104 AR / 1504 AC. See `07-reference/encyclopedia-plan.md`, `05-states/arstiren.md` and `04-history/chronology.md` for the extracted facts and unresolved discrepancies.

Please continue from here, following all of the above.

## Paste to here

---

## Notes for the author (not for pasting)

- This file is a pointer, not a fact dump. If a fact is missing, put it in the proper doc.
- Known stale or unverified items: `05-states/economy-and-the-council.md` still says "Cevine taxes the world" and should be reviewed; `02-geography/continents.md` has a stale size/centroid table; `maps/README.md` upper sections describe the retired fracture pipeline; `06-houses/` does not exist yet; the README says application code from the old repository is preserved on `master` (not verified after the rename).
