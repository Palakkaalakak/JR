# AI log

Shared change log for every AI that works in this repository: Claude sessions, subagents, other assistants. Add an entry for every session that changes, creates, deletes or investigates anything here. The log exists so the next AI (or the author) can see what was done and why without re-reading the whole repo.

## Rules

1. **Append a new entry at the bottom** of the log when you finish a batch of work. Do not edit or delete earlier entries; if one was wrong, add a correction entry that refers to it.
2. **Log what changed, not how it felt.** Plain, factual wording, same style as the docs.
3. **Name every file touched** and say what changed in it, in one line each.
4. **Record author decisions.** If the author stated a new fact or ruling, note it and where it was written into the docs. Do not log guesses as decisions.
5. **Record subagents.** If you launched any subagent, list: the agent type, the model, the task in one line, and what it returned or changed. Anything a subagent changed counts as your change; verify it before logging it as done.
6. **Record open items and anything unverified.** Say what you did not check or did not finish.
7. **Never log secrets or personal data.**
8. **Do not use this file as canon.** Facts live in the numbered doc directories. This file only records activity.

## Entry template

```
### YYYY-MM-DD — <AI name and model> — <short title>

- **Requested by:** author / another AI / own initiative
- **Files changed:**
  - `path` — what changed
- **Decisions logged (author's):** none / list
- **Subagents used:** none / `<agent type>` (<model>) — <task> — <result>
- **Checks run:** what was verified, e.g. grep for old phrasing, counts
- **Open / unverified:** none / list
- **Commit:** short hash or "not committed"
```

## Log

### 2026-12-09 — Claude (Sonnet 5.5, Claude Code) — Canon read-through, branch consolidation, AI log

- **Requested by:** author
- **Files changed:**
  - `AI-LOG.md` — created
  - `HANDOFF.md` — added instructions to keep this log, to write the docs in plain objective encyclopaedic prose, and to keep all work on one branch
  - `.claude/settings.local.json` — merge conflict resolved by keeping the permission entries from both sides
- **Branches:** merged `origin/claude/handoff-manuscript-setup-vyrjho` (the most current canon: JR and Cataclysm renames, encyclopedia plan, currency and Bank material, Almani Corridor as a fracture between East and West Réselia) into this branch. `master` and `origin/claude/jr-worldbuilding-planning-p4utty` were already ancestors. `master` was then fast-forwarded to this branch.
- **Decisions logged (author's):** all work is kept on one branch, merged into the most up-to-date version; the docs are written in plain objective prose because they are source material for the in-universe encyclopedia.
- **Discarded work:** small edits made earlier in the session to `05-states/economy-and-the-council.md`, `02-geography/world-structure.md`, `03-peoples/religion.md`, `03-peoples/elsring.md` and `03-peoples/names-and-languages.md` were thrown away, because the handoff branch already contained its own fixes for the same stale items.
- **Subagents used:** none
- **Checks run:** `git merge-base --is-ancestor` for each remote branch and `master`; conflict markers searched for after the merge; the settings JSON parsed.
- **Open / unverified:**
  - The canon files were read before the merge, on the stale base. They have not been re-read since the merge, so any summary of canon given earlier in the session may be out of date.
  - Stale items listed in `HANDOFF.md` notes: `05-states/economy-and-the-council.md` ("Cevine taxes the world"), the size/centroid table in `02-geography/continents.md`, upper sections of `maps/README.md`.
  - Nothing has been pushed to `origin`.
- **Commit:** see git log

### 2026-12-27 — Claude (Sonnet 5.5, Claude Code) — Rename to JR and Cataclysm, dating, no fractures, summary

- **Requested by:** author
- **Files changed:**
  - All docs and map scripts — "Doom" renamed to "Cataclysm"; `01-cataclysm/the-doom.md` renamed to `the-cataclysm.md`; "Dark Age" renamed "The Lonely Years" (one possibly real-history use left in `03-peoples/names-and-languages.md`)
  - `04-history/chronology.md` — added the dating systems section (BR/AR/AC/BC, Arstian interpretation)
  - `02-geography/the-drowned-fractures.md` — deleted; `02-geography/world-structure.md` — added "No fracture network", mound size set to about Greater Tokyo's urban area (about 8,500 km²), bay note
  - `maps/README.md` — status section appended
  - `07-reference/encyclopedia-plan.md`, `07-reference/product-research-report.md` — created from the author's report (report saved verbatim)
  - `HANDOFF.md` — rewritten; `README.md` — product and start-here sections; `SUMMARY.md` — created
- **Decisions logged (author's):** Cataclysm is the official name; repository is JR; fractures removed from the world; mound size; dating system and Lonely Years from the report.
- **Subagents used:** none
- **Checks run:** grep for "Doom", "Dark Age", fracture and 80,000 references; merged `origin/master` (author's edits to `canon-from-manuscript.md`, `README.md`, `AI-LOG.md`) with no conflicts.
- **Open / unverified:** push goes to branch `claude/handoff-manuscript-setup-vyrjho` only, because this session cannot push to `master` or to the renamed JR repository. The map regeneration and climate layers, the deck update, and the stale items in `HANDOFF.md` are not done.
- **Commit:** see git log


### 2026-12-29 — ChatGPT (GPT-6) — Extract preface facts into world bible

- **Requested by:** author
- **Files changed:**
  - `05-states/arstiren.md` — created a state entry for the Grand Duchy of Arstiren, House Arstian, Adran, Mary Arstian and the limits of what the preface establishes geographically.
  - `07-reference/encyclopedia-plan.md` — recorded the title, author, patron, date, contributors, sources, editorial methods, scope, biases, uncertainties and preface discrepancies.
  - `04-history/chronology.md` — added the exact publication date, 7 Aust 1104 AR / 1504 AC, while retaining the rounded era table and flagging the four-year difference.
  - `05-states/political-order.md` — added the Academy's present scholarly status and the named contributors.
  - `03-peoples/names-and-languages.md` — recorded the encyclopedia's Arstian naming policy and the Cevinese/Thalassian distinction.
  - `README.md` — added Arstiren and the named in-world encyclopedia.
  - `SUMMARY.md` — added the new Arstiren and preface facts, including unresolved discrepancies.
  - `HANDOFF.md` — updated the reading path, active branch and preface status.
  - `AI-LOG.md` — recorded this change.
- **Decisions logged (author's):** the preface identifies *An Encyclopaedia of Men*, Sir Henry Layworth, Grand Duke Adran of House Arstian, Arstiren and its capital Arten, the named Academy contributors, and the publication date and editorial approach.
- **Subagents used:** none
- **Checks run:** verified the repository's existing state, chronology, Academy, encyclopedia-plan and summary documents before editing; checked for existing references to the new names; confirmed that the repository's only listed branch is `master`.
- **Open / unverified:** the four-year difference between the exact 1504 AC publication date and the rounded 1500 AC chronology remains; the Preface's "unanimous" Academy vote differs from the existing "almost unanimous" record; Adran's "Patron and Protector" style differs from the existing statement that the Academy has no protector; Arstiren's continent, the Fenlands' location, Mary Arstian's relationship to Adran, and the meaning/location of an Academy Alumnate are unspecified. These have not been inferred.
- **Commit:** see git log


### 2026-12-29 — ChatGPT (GPT-6) — Correct Academy location and protection record

- **Requested by:** author
- **Files changed:**
  - `05-states/arstiren.md` — located the Fenlands within Arstiren, placed the Academy there, and recorded Arstiren's neutrality and Adran's protective role.
  - `05-states/economy-and-the-council.md` — replaced the obsolete claim that the Academy has no protector; clarified that the Great Council was a one-time body and that protection rests with Arstiren; corrected "unanimity" to "near-unanimity".
  - `05-states/political-order.md` — clarified that the Preface gives no vote tally and recorded the Academy's location and protector.
  - `07-reference/encyclopedia-plan.md` — removed the false preface/political-record discrepancies and recorded the neutral Fenlands location.
  - `README.md` — corrected the vote-tally description and Academy location/protection.
  - `SUMMARY.md` — corrected the Academy's location and protection and removed the false discrepancies.
  - `HANDOFF.md` — added the Academy location and Arstiren neutrality to the operating canon.
  - `AI-LOG.md` — appended this correction entry; the earlier entry is preserved.
- **Decisions logged (author's):** the Academy is located in the Fenlands of Arstiren; Arstiren is a neutral state, comparable in role to Switzerland; Grand Duke Adran is the Academy's Patron and Protector.
- **Subagents used:** none
- **Checks run:** verified the relevant passages in the preface and existing political-history records before editing; checked the updated files after committing.
- **Open / unverified:** the preface itself does not state the Great Council's vote tally; the political-history record retains "almost unanimously". Arstiren's continent remains unspecified.
- **Commit:** see git log


### 2026-12-29 — ChatGPT (GPT-6) — Clarify the Academy's ceremonial patronage and shared funding

- **Requested by:** author
- **Files changed:**
  - `05-states/arstiren.md` — clarified that Adran's title as Patron and Protector is mostly ceremonial and that all participating nations fund the Academy equally.
  - `05-states/economy-and-the-council.md` — recorded equal national contributions and clarified that Arstiren is not the Academy's sole source of funding.
  - `05-states/political-order.md` — added the shared funding arrangement and ceremonial nature of Adran's title to the Academy's present-day status.
  - `07-reference/encyclopedia-plan.md` — updated the interpretation of the Preface's Patron and Protector wording.
  - `README.md` — updated the Academy summary.
  - `SUMMARY.md` — updated the Academy and Arstiren summaries.
  - `HANDOFF.md` — updated the continuing-canon note.
  - `AI-LOG.md` — appended this clarification.
- **Decisions logged (author's):** Adran's title as Patron and Protector is mostly ceremonial; the Academy is financed equally by all participating nations.
- **Subagents used:** none
- **Checks run:** updated all current summary and world-bible references to the Academy's patronage, protection and funding.
- **Open / unverified:** the detailed form of the Academy's budget, collection mechanism and operational security arrangements were not specified.
- **Commit:** see git log


### 2026-12-30 — ChatGPT (GPT-6) — Integrate Introduction research and update historical canon

- **Requested by:** author
- **Files changed:**
  - `04-history/chronology.md` — corrected the Cataclysm's old-calendar date to 2042; added the pre-Cataclysm population, political, industrial and AI overview; added the Introduction's account of small survivor communities; recorded the approximate 50–150 AR recovery of digital knowledge; updated references to the old calendar.
  - `01-cataclysm/the-cataclysm.md` — corrected the date to 2042; documented pre-Cataclysm AI adoption and labour disruption; clarified the destruction and later recovery of digitised knowledge; distinguished the setting's underlying asteroid impact from the uncertain scholarly explanations in the in-world Introduction.
  - `02-geography/continents.md` — recorded Avaresse and Aitra as names used in the Introduction draft; distinguished the Arstian five-continent convention from the physical inventory of six surface continents and one submerged landmass; recorded unresolved geography and size-ranking questions.
  - `02-geography/world-structure.md` — updated the principal-continent overview to include Avaresse and Aitra.
  - `01-cataclysm/the-lost-continent.md` — recorded that pre-Cataclysm Europe was connected to the western coast of Avaresse, according to the Introduction.
  - `03-peoples/names-and-languages.md` — recorded Avaresse as the Introduction's working external name and preserved the unresolved native Elsring name and competing-name premise.
  - `07-reference/encyclopedia-plan.md` — added the Introduction's new cited works and described its current scope.
  - `SUMMARY.md` — added the pre-Cataclysm overview, corrected the 2042 date and updated the continent summary.
  - `HANDOFF.md` — updated the unresolved geography questions.
  - `AI-LOG.md` — recorded this batch.
- **Decisions logged (author's):** the Cataclysm occurred in 2042 in the old Lidian calendar; the Introduction uses Avaresse for the Elsring continent and Aitra for the "secret" continent; the old world had an estimated 7–11 billion people and about 200 nations; population was concentrated in south-eastern Avaresse and Aitra while industry and economic power were concentrated farther west, in the Sunken Continent and what is now western Lidia; AI caused substantial early labour displacement, followed by productivity gains; the Introduction dates the recovery of much digital knowledge to approximately 50–150 AR; the earliest stable survivor communities were likely small groups with pre-existing social ties.
- **Subagents used:** none.
- **Checks run:** read the current chronology, Cataclysm account, continent and world-structure files, naming notes, encyclopedia plan, summary and handoff before editing; verified that the four main updates were committed to `master`.
- **Open / unverified:** the basis of the Arstian five-continent count; Aitra's location and status; whether Avaresse is a final external name or a placeholder; the native Elsring name; the old world's exact date range; the proposed 7–11 billion population estimate and approximately 200 nations; the precise AI labour-displacement and recession chronology; the 50–150 AR digital-recovery estimate; the ranking of Avaresse by area against the map-derived continent measurements; the exact relationship between the in-world scholarly theory and the underlying event remains to be reconciled with the author's intended presentation.
- **Commit:** recorded by the individual file updates in this batch.

### 2026-12-30: Cataclysm map simulation, design and steps 1 to 2 (Claude)

- **Files:**
  - `docs/superpowers/specs/2026-12-30-cataclysm-map-sim-design.md`: new, the approved design.
  - `maps/sim/`: new, the simulation code, its checks, starting-data files, pictures and `out/tuning_log.md` (every run).
  - `HANDOFF.md`: map section rewritten.
  - `.gitignore`: generated simulation arrays ignored.
- **Decisions logged (author's):** older map terrain is rejected, only the layout counts; the map is made by simulating the Cataclysm on today's Earth; every influence enters as starting data; starting data may be edited by hand with a reason; Africa breaks north to south; the crust failure causes the extreme speed; work is always committed to the main branch. No canon document was changed.
- **Subagents used:** web-fetch (Haiku, Sonnet) and web-search-agent (Sonnet) for research; general-purpose (Sonnet) twice to build and repair the crust model; general-purpose (Sonnet) for an independent review, saved as `maps/sim/out/review.md`.
- **Checks run:** India test passes at 7 cm/yr and fails at 5; Africa opens a sea along the chosen line; see `maps/sim/out/tuning_log.md`.
- **Open / unverified:** the review's three fixes are not made: a continent partly inside a current drowns where it should tear; ragged coasts; old mountains wear down too fast; many model parameters are from memory or invented; the geology is partly from secondary sources.

### 2026-12-30: more realistic Africa split (Claude)

- **Files:** `maps/sim/` (`crust.py`, `weakness.py`, `hand_changes.json`, `check_tear.py`, outputs, `out/tear_compare.png`, `out/tuning_log.md`), design section 5.2, `HANDOFF.md`.
- **Decisions logged (author's):** start the Africa split task; use subagents.
- **Subagents used:** general-purpose (Sonnet): tuned pull speed, duration and spacing, made the comparison picture, ran the checks, wrote the tuning log.
- **Checks run:** `check_tear.py` (seaway crosses, all torn ground on the chosen line, west/east 62/38); `check_india.py` passes; `check_basics.py` run, trench result worse than before.
- **Open / unverified:** sea median 412 km over all latitudes against a target of about 280; a continent partly inside a current still drowns; `yield_cont` 3e13 untested on long pulls.
- **Commit:** the commit that adds this entry.

### 2026-12-30: Rougher variants of the Africa split (Claude)

- **Files:** `maps/sim/data.py`, `maps/sim/weakness.py`, `maps/sim/hand_changes.json` (seeded strength variation, off by default); `maps/sim/out/tear_variants.png` (new); `maps/sim/out/tuning_log.md`; `HANDOFF.md`.
- **Subagents used:** none in this batch; the variation code was started in an earlier session.
- **Checks run:** three variants; all open a sea along the whole length of Africa.
- **Open / unverified:** the author has not chosen a variant; other random seeds not tried.

### 2026-12-30 — GPT-6 — Integrate expanded Lonely Years chronology and remove unsupported defensibility claim

- **Requested by:** author
- **Files changed:**
  - `04-history/chronology.md` — integrated the author's expanded chronology: absolute isolation (0–150 AC), early council governance, proto-trade (150–270 AC), expanded local trade (270–300 AC), currency adoption around 300 AC, and the Morna–Cielfiore shared-currency agreement (298–301 AC); added Trayne and Dirchester as an example of nearby settlements with divergent cultures; added the *High Climb on Roy* tradition; removed the unsupported AI-generated paragraph about settlement defensibility; removed the unsupported claim that constant violence over defensible resources was a general cause of early population loss; revised resource examples to omit defensible ground.
  - `05-states/arstiren.md` — recorded Arstiren's *High Climb on Roy* founding-community myth.
  - `SUMMARY.md` — summarised the author's more precise Lonely Years chronology and clarified the likely source of the continental-count discrepancy.
  - `HANDOFF.md` — recorded the author-established Lonely Years timeline and the correction that early settlement selection did not consider defensibility or other outsider-dependent factors.
- **Decisions logged (author's):** absolute isolation lasted approximately 0–150 AC; communities were largely self-sufficient or died out; Arstiren's *High Climb on Roy* is a founding-community origin myth; early governance was egalitarian and consensus-based, with councils and elected leaders common by around 150 AC; limited proto-trade began around 150 AC and expanded around 270 AC; currency became widespread around 300 AC; Morna and Cielfiore established an early shared currency around 298–301 AC, which remains the Kingdom of the Morning's official currency in changed form; early settlement locations were not selected according to defensibility or other outsider-dependent factors because communities had virtually no contact with outsiders.
- **Subagents used:** none.
- **Checks run:** verified all target passages before replacement; removed the standalone AI-generated defensibility paragraph; checked that the revised chronology uses the Arstian date conversion (150 AC = 250 BR); retained the earlier AI log entries unchanged.
- **Open / unverified:** original name of the Morna–Cielfiore currency; precise dates and regional variation in the stages of local political development; exact reconciliation of the Arstian five-continent convention with every element of the working physical inventory.
- **Commit:** all file updates in this batch were committed individually to `master`.

### 2026-12-31: Africa split C and the tilt of East Africa (Claude)

- **Files:** `maps/sim/hand_changes.json` (unevenness 0.8), `maps/sim/check_tear.py` (second current, tilt measurement), `maps/sim/out/tear_tilt.png` (new), `maps/sim/out/check_tear.png`, `maps/sim/out/tuning_log.md`, the map design document (section 5.2), `HANDOFF.md`.
- **Decisions logged (author's):** split C is final, stray lakes included; East Africa should tilt to the right through an uneven force on its north.
- **Subagents used:** none.
- **Checks run:** three tilts at full detail; results in the tuning log.
- **Open / unverified:** the author has not chosen a tilt; basics and India were not rerun (`crust.py` is unchanged).

### 2026-12-31: Tilt chosen, first strong, then gentle (Claude)

- **Files:** `maps/sim/check_tear.py`, `maps/sim/out/check_tear.png`, the map design document (section 5.2), `HANDOFF.md`.
- **Decisions logged (author's):** the author first chose the strong tilt, then changed to the gentle one, which is set; manual edits to the map come at the end.
- **Subagents used:** none.
- **Checks run:** none new; the picture is from the gentle-tilt run with the same settings.

### 2026-12-31: First runs of the whole world together (Claude)

- **Files:** `maps/sim/targets.py`, `maps/sim/targets.json`, `maps/sim/world.py`, `maps/sim/out/world.png`, `maps/sim/out/world_run1.png` (new); `maps/sim/out/tuning_log.md`; `HANDOFF.md`.
- **Decisions logged (author's):** landmasses are judged in the whole-world run, not in isolation; the gentle tilt of East Africa.
- **Subagents used:** none.
- **Checks run:** two world runs; the second reaches the layout of the rough map.
- **Open / unverified:** Africa, South America and Australia lose too much land; the two parts of Africa touch in the north; impact, crust failure and erosion are not included.

### 2026-12-31: Whole-world base: continents whole, Corridor open, Australia upright (Claude)

- **Files:** `maps/sim/crust.py`, `world.py`, `targets.py`, `targets.json`, `plot.py`; `maps/sim/out/` (`world.png`, `australia.png`, check results, `tuning_log.md`); `HANDOFF.md`.
- **Decisions logged (author's):** a good base is enough because manual fixes come at the end; Australia is the north-west landmass; agents stop at 95% of the 5-hour limit and the handoff is updated in full.
- **Assistant's choices, not yet approved:** Europe leaves on its own route and drowns in the equatorial Atlantic; sea floor breaks in tension at a quarter of its strength.
- **Subagents used:** one Opus agent (simulation work and test runs).
- **Checks run:** land areas and positions recomputed by the main session from the saved run, equal to the agent's; the agent's run of the India check passes.
- **Open / unverified:** the trench check got worse (25%, was 70%); the Africa-only check was not rerun; the Corridor is nearly closed at its southern tip; impact, crust failure and erosion are not included.

### 2026-12-31: Asia and Australia made recognisable, Europe fully drowned; stopped midway (Claude)

- **Files:** `maps/sim/targets.py`, `targets.json`, `world.py`, `weakness.py`, `data.py`, `hand_changes.json`; `maps/sim/out/` (`world_trial_n7.png`, `australia_trial_n7.png`, `tuning_log.md`); the map design document (section 5.2); `HANDOFF.md`.
- **Decisions logged (author's):** Asia and Australia must be recognisable; nothing recognisable of Europe may stay above water, Scandinavia included; drowned Europe stays where it is for now.
- **Assistant's choices, not yet approved:** the Russian plain stays with Asia; Australia's rock is one even strong block.
- **Subagents used:** none.
- **Checks run:** two complete world runs at 250 km (n5, n7).
- **Open / unverified:** the last run (n9, Australia's new route) was stopped before the end; no fine run yet; the India and basic checks were not rerun.


### 2027-01-01 — ChatGPT (GPT-6) — Record general settlement government model

- **Requested by:** author
- **Files changed:**
  - `05-states/settlement-government.md` — added the general late-Lonely-Years settlement-government model, covering the Community Assembly, Governing Council, elections, President, specialised offices, public finance, external relations, emergency arrangements, judiciary, enforcement and records; separated established arrangements from unresolved details.
  - `SUMMARY.md` — added a concise summary and link to the detailed government model.
  - `HANDOFF.md` — added the new government document to the reading path and clarified that its numbers and terms are guidelines rather than universal rules.
  - `AI-LOG.md` — appended this entry.
- **Decisions logged (author's):** the Assembly directly elects ordinary councillors and specialised officeholders; any single councillor can invoke the Assembly; Council provisions take effect unless the Assembly is convened to review them, and Assembly decisions can have retrospective effect; the Council consists of ordinary councillors and portfolio officeholders and elects its President annually; the general guidelines are four or five ordinary councillors, two-year ordinary councillor terms and three-year officeholder terms; the Council seeks broad consensus with majority voting when needed; specialised offices exercise delegated administrative and rulemaking powers subject to Council review *sua sponte*; judges are selected by the Assembly from former councillors on a general five-year cycle; the Assembly has an approximately 90 per cent physical-attendance quorum; government revenue comes from taxes, fines and government-organised events; the Council approves the general budget and officeholders administer their allocated budgets; workers are paid by the government; external relations involve the President and a dedicated function, formal agreements are approved by the Council, and routine commercial agreements can be concluded by the Trade office; the Records administration is a central function under the Council, not a separate elected portfolio.
- **Subagents used:** none.
- **Checks run:** compared the document against the author's answers and clarifications across the government-structure rounds; checked that the Records administration is not presented as a separately elected office; checked that settlement-specific variation and unresolved procedural questions are explicit.
- **Open / unverified:** exact petition thresholds, final quorum rule, removal supermajority, deadlock sequence, boundaries of officeholder rulemaking, formal status of the external-affairs office, emergency powers, judicial tenure and appeal hierarchy, and detailed rules for communal assets and budget changes remain undecided.
- **Commit:** recorded by the individual file updates in this batch.


### 2027-01-01 — ChatGPT (GPT-6) — Correct Assembly and Council legislative roles

- **Requested by:** author
- **Files changed:**
  - `05-states/settlement-government.md` — clarified that the Assembly does not ordinarily enact laws, that Council-approved provisions take effect immediately, and that Assembly review of Council actions requires proper invocation.
  - `SUMMARY.md` — corrected the overview of the Assembly's legislative and review role to match the detailed government model.
  - `AI-LOG.md` — recorded this correction.
- **Decisions logged (author's):** Council approval brings laws and provisions into effect immediately; the Assembly does not enact them and intervenes in Council provisions only when properly invoked.
- **Subagents used:** none
- **Checks run:** verified the updated passages against the author's latest clarification and the current Canva government diagram.
- **Open / unverified:** detailed procedural thresholds and other unresolved matters remain as identified in `05-states/settlement-government.md`.
- **Commit:** `47a8ca2` (detailed model); `94d8c6e` (summary); `142545c` (log)


### 2027-01-01 — ChatGPT (GPT-6) — Clarify ordinary taxation authority

- **Requested by:** author
- **Files changed:**
  - `05-states/settlement-government.md` — stated explicitly that the Council proposes and determines ordinary taxation.
  - `SUMMARY.md` — aligned the settlement-government summary with the Council's taxation authority.
  - `AI-LOG.md` — recorded this canon clarification.
- **Decisions logged (author's):** ordinary taxation is proposed and set by the Governing Council.
- **Subagents used:** none
- **Checks run:** checked the wording against the author's recorded answer on taxation and the settlement-government diagram.
- **Open / unverified:** none for this clarification.
- **Commit:** `be52727` (detailed model); `c4b24c1` (summary); `5b6a941` (log)

### 2027-01-01 — ChatGPT (GPT-6) — Integrate current encyclopaedia chronology and political developments

- **Requested by:** author
- **Files changed:**
  - `04-history/chronology.md` — changed era boundaries to BR/AR; recorded the Rediscovery's phases, the first verified Avaresse ship, Aitra's discovery, the Elsring population estimate and assimilation, the 700 AR and 1050 AR population estimates, the Avwandi–Coxenú war, Yetria's independence and the Modern Age.
  - `03-peoples/elsring.md` — recorded the 120 million death estimate (about 80%) and assimilation of the remaining population.
  - `02-geography/continents.md` — recorded the origin of the name Avaresse and Aitra's discovery and non-colonisation.
  - `02-geography/world-structure.md` — updated Avaresse and Aitra and clarified Parvaan's status as a province rather than a colony.
  - `05-states/political-order.md` — added the first Lidian–Réselian war and the colonial independence movements.
  - `05-states/itria.md` — created an entry for Itria, House Yttáry and Ytteran/Yetria.
  - `SUMMARY.md` — updated the chronology and new demographic and political developments.
  - `HANDOFF.md` — updated the working dates and new historical facts.
  - `AI-LOG.md` — recorded this batch.
- **Decisions logged (author's):** the Long Acceleration ends at 1050 AR; the Rediscovery runs 0–300 AR, the Colonial Age 300–700 AR and the Long Acceleration 700–1050 AR; the period after 1050 AR is provisionally the Modern Age; the Rediscovery's first phase (0–200 AR) was chiefly exploratory and its second phase (200–300 AR) increasingly exploitative; the first verified ship to reach Avaresse was `the Avaresse`, commanded by Nessey Laurgh and Ava Nestrini; Aitra was discovered around 320 AR and was not colonised; the Elsring death estimate is 120 million, approximately 80%, with the remainder absorbed into Lidian and Réselian families and bloodlines; world population was about 500 million at 700 AR and 4.5 billion at 1050 AR; the first Lidian–Réselian war was between Avwandi and Coxenú over Avaressian possessions; Ytteran (now Yetria) gained independence from House Yttáry, ruling house of Itria; Cevinese colonial revolts were suppressed; Parvaan was a Réselian province rather than a colony and gained independence.
- **Subagents used:** none.
- **Checks run:** compared additions against the supplied encyclopaedia draft; checked era boundaries and population estimates in the chronology, summary and handoff.
- **Open / unverified:** exact start and end dates of the century-long destruction of the Elsring relative to colonisation beginning around 300 AR; exact world population at 0 AR and 200 AR; detailed dates and outcomes of the Avwandi–Coxenú war and independence movements; Itria's geography, dynasty and post-independence relationship with Yetria; present-day status of former colonies.
- **Commit:** this entry's commit.

### 2027-01-01 — ChatGPT (GPT-6) — Reconcile chronology table and date conflict

- **Requested by:** author
- **Files changed:**
  - `04-history/chronology.md` — corrected the era table to show the Rediscovery as 0–300 AR, clarified the rounded present and publication anchors, and recorded the unresolved conflict between colonisation beginning around 300 AR and a century-long destruction placed in the closing century of the Rediscovery.
  - `SUMMARY.md` — updated the Avaresse naming origin and Aitra discovery entry.
  - `AI-LOG.md` — recorded this correction.
- **Decisions logged (author's):** none beyond the decisions already recorded in the preceding entry.
- **Subagents used:** none.
- **Checks run:** fetched the updated chronology, summary, handoff, Itria entry and AI log from the repository; confirmed the 1050 AR boundary, population estimates, Aitra discovery and Yetria independence are present.
- **Open / unverified:** the dating conflict between colonisation beginning around 300 AR and the century-long destruction of the Elsring; exact world population at 0 AR and 200 AR; the details of Itria and Yetria; detailed dates and outcomes of the wars and independence movements.
- **Commit:** this entry's commit.

### 2027-01-01 — ChatGPT (GPT-6) — Finalise historical entries and handoff dates

- **Requested by:** author
- **Files changed:**
  - `04-history/chronology.md` — integrated the first verified Avaresse ship and the Elsring demographic figures into the Rediscovery section; removed the temporary duplicate additions block; corrected the era table and replaced outdated Colonial Age, Long Acceleration and Present descriptions.
  - `05-states/itria.md` — clarified that Ytteran was a colony of Itria under House Yttáry.
  - `HANDOFF.md` — converted the Lonely Years milestones to BR dating and retained the new post-Rediscovery chronology.
  - `AI-LOG.md` — recorded this final pass.
- **Decisions logged (author's):** none beyond those recorded in the preceding entries.
- **Subagents used:** none.
- **Checks run:** fetched all updated canon files from `master`; confirmed the 1050 AR Long Acceleration boundary, 500 million and 4.5 billion population estimates, 120 million Elsring deaths, Aitra's discovery, Yetria's independence and the Itria entry.
- **Open / unverified:** colonisation beginning around 300 AR remains in tension with the century-long Elsring destruction being placed in the closing century of the Rediscovery; the exact dates need author confirmation. The present-day status of former colonies and the detailed histories of Itria, Yetria, Avwandi and Coxenú remain to be developed.
- **Commit:** this entry's commit.

### 2027-01-01 — ChatGPT (GPT-6) — Standardise Lonely Years dates

- **Requested by:** author
- **Files changed:**
  - `04-history/chronology.md` — changed the Lonely Years heading, table entry and dated milestones to BR/AR notation, retaining AC only as a parenthetical equivalent where useful.
  - `AI-LOG.md` — recorded this final dating correction.
- **Decisions logged (author's):** none; this applies the existing Arstian conversion (0 AC = 400 BR; 400 AC = 0 AR).
- **Subagents used:** none.
- **Checks run:** verified the updated era headings and BR/AR boundaries in the chronology.
- **Open / unverified:** the Elsring campaign dating issue recorded above remains unresolved.
- **Commit:** this entry's commit.

### 2027-01-01 — ChatGPT (GPT-6) — Align summary dates with BR/AR convention

- **Requested by:** author
- **Files changed:**
  - `SUMMARY.md` — converted the Lonely Years chronology from AC-only dates to the corresponding BR dates.
  - `AI-LOG.md` — recorded this correction.
- **Decisions logged (author's):** none; this applies the existing Arstian date conversion.
- **Subagents used:** none.
- **Checks run:** checked the chronology table and era headings against the summary's revised dates.
- **Open / unverified:** none specific to this date-formatting correction; the Elsring campaign dating conflict remains open in the chronology.
- **Commit:** this entry's commit.


### 2027-01-01 — ChatGPT (GPT-6) — Correct pre-Cataclysm industrial geography

- **Requested by:** author
- **Files changed:**
  - `04-history/chronology.md` — corrected the location of the old world's western industrial and economic concentration from what is now eastern Lidia to what is now **western Lidia**.
  - `SUMMARY.md` — made the same correction in the pre-Cataclysm overview.
  - `AI-LOG.md` — recorded this correction.
- **Decision confirmed by author:** much of the old world's industrial capacity and economic power was concentrated in the Sunken Continent and in territory that is now western Lidia, not eastern Lidia. Population remained concentrated in south-eastern Avaresse and Aitra.
- **Checks run:** fetched the affected files from `master`, checked the exact erroneous references, and verified the corrected wording after commit.
- **Commit:** recorded by the individual file updates in this batch.

### 2027-01-02: Asia's break line and Australia's place (Claude)

- **Files:** `maps/sim/` (`targets.py`, `targets.json`, `world.py`, `weakness.py`, `hand_changes.json`, trial pictures), `HANDOFF.md`.
- **Decisions logged (author's):** Asia breaks along the author's drawn line and does not drown beyond it; Australia is tried on the map's side edge.
- **Subagents used:** none.
- **Checks run:** whole-world trials n9 to n14 at 250 km; share of land sunk east of the line in n14: 11% / 8% / 2% (0-3, 3-10, 10-40 degrees).
- **Open / unverified:** false mountain range on Australia's west coast; `check_india.py` and `check_basics.py` not rerun; 190 km map not run with these settings.
- **Commit:** the commit that adds this entry.
