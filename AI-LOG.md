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

### 2026-12-09 — Claude (Sonnet 5.5, Claude Code) — Canon read-through and stale-fact sweep

- **Requested by:** author
- **Files changed:**
  - `05-states/economy-and-the-council.md` — the Almani Corridor is no longer described as the strait where Lidia and Réselia touch; it is now the strait internal to Réselia, matching `02-geography/world-structure.md`
  - `02-geography/world-structure.md` — removed the dangling "(per the table above)" after the Faring/Faringale line; no such table exists in the file
  - `03-peoples/religion.md` — "Latin and Greek sacred languages" changed to English as a sacred language, matching the English-as-scholarly-language canon
  - `03-peoples/elsring.md` — "a thousand years" figures aligned to the 800-year anchor: first encounter ~900 years ago, survival/isolation periods 800 years
  - `03-peoples/names-and-languages.md` — "a thousand years" changed to roughly nine hundred (since first contact); removed the claim that Romance was the language of the preserved books and that Latin and Greek remain available to scholars; the books are in English
  - `AI-LOG.md` — created
- **Decisions logged (author's):** none new. The 800-year anchor and English as scholarly language were already canon.
- **Subagents used:** none
- **Checks run:** repo-wide grep for "thousand years", "Latin", "Greek", "touch", "table above" in the doc directories before and after the edits.
- **Open / unverified:**
  - `02-geography/continents.md` size/centroid table is flagged stale in the file and not recomputed; the "move the Elsring continent north" map edit is still listed as pending
  - `02-geography/the-lost-continent.md` does not state that the lost continent is Europe (the `01-cataclysm` version does) and some of its open questions are answered there
  - `02-geography/the-drowned-fractures.md` ("no continuous landmass anywhere") was only skimmed, not checked against the other geography files
  - `01-cataclysm/OPEN-QUESTIONS.md` is mostly answered; `HANDOFF.md` also points to a `07-reference/OPEN-QUESTIONS.md` that does not exist
  - `names-and-languages.md` coinage rule 5 of the coinage rules still says "Latin or Greek" for institutional and classical names (Thalassus); left as a naming convention, not a spoken-language claim
- **Commit:** see git log
