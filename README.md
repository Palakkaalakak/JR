# JR — World Bible

Worldbuilding, history, geography and continuity for **JR** (working title), first of a series.

The books are intended to stand on their own as story first: intriguing, alive, and enjoyable, in the register of ASOIAF.

## Premise

The story takes place on **Earth**, long after a geological catastrophe so large it reshaped the world. This is the load-bearing conceit: it grants total freedom over map, peoples and cultures while keeping Earth's inheritance — Rome, Greece, the classical languages, real history — reachable underneath.

## Structure

| Folder | Holds |
|---|---|
| `01-cataclysm/` | The disaster itself: what happened, when, what survived |
| `02-geography/` | Continents, seas, corridors, climate, resources |
| `03-peoples/` | Cultures, languages, naming phonology, the Elsring |
| `04-history/` | Chronology: Lonely Years → Rediscovery → colonial age → present |
| `05-states/` | Sovereign polities: Cevine, Parvaan, and the rest |
| `06-houses/` | Noble Houses, heraldry, vassalage, succession *(planned, not yet created)* |
| `07-reference/` | Canon extracted from the manuscript; in-world texts; the encyclopedia plan; style and continuity notes |
| `manuscript/` | The manuscript itself (work in progress) |
| `maps/` | Map generation scripts, the approved base map, regenerated candidates, Azgaar exports |

## Where to start

`SUMMARY.md` summarises everything established so far. `HANDOFF.md` is for picking the project up with another assistant, and `AI-LOG.md` records what each assistant has changed.

## The product

The in-world work is titled *An Encyclopaedia of Men*. It is written by Sir Henry Layworth, Chief Historian of the Most High Archives, under the commission of Grand Duke Adran of House Arstian. The preface dates it to 7 Aust 1104 AR / 1504 AC, at Arten. Its structure, sources, narrator and conventions are in `07-reference/encyclopedia-plan.md`; Arstiren is documented in `05-states/arstiren.md`. For picking this project up from another assistant, start with `HANDOFF.md`.

## Established canon (from the manuscript)

- **Lidia** and **Réselia** are *continents*. Both retained firearms through the collapse; during **the Rediscovery** they used that advantage to exterminate the native **Elsring** (~800 years ago) — a New World colonisation in structure and outcome.
- **Cevine** is a naval power in the mould of Venice, with the mass and strength of France. Its monarchs sit the **Throne of Thalassus**. It dominates the **Almani Corridor**.
- **Parvaan** seceded from Cevine ~15 years ago and was given the **Port of Ouspré** as a gift of goodwill — in fact a deliberate vector for *sevaravirus*, which killed roughly a third of its people.
- Technology is modern (aircraft, vaccines, cyber-attacks, wristwatches) but political order is feudal (kings, dukes, household guards, direct vassals). The uneven technological collapse after the Cataclysm is the single cause behind this.
- The **Academy** was founded by the Great Council after the murder of **Queen Renilda**, to raise the world's heirs together rather than as strangers. The political record says the vote was almost unanimous; the preface does not give a tally. The Academy is located in the Fenlands of neutral Arstiren. Grand Duke Adran's title as Patron and Protector is mostly ceremonial, and all participating nations fund the Academy equally.
- **Arstiren** is a Grand Duchy headed by House Arstian, with Arten as its capital. At the date of the preface, Grand Duke Adran is the Twentieth Grand Duke and Fourth of His Name; Mary Arstian is identified as the future Duchess.

Full extraction, including the emotional colour system and all named persons and places, is in `07-reference/canon-from-manuscript.md`.

## Tools

- **Azgaar's Fantasy Map Generator** — political maps, cultures, states, burgs, routes. Free, open source, browser-based. Exports to `maps/`.
- **Armoria** — heraldry for the Houses. Free, open source, integrates with Azgaar.
- **GPlates** — real plate-tectonics software, if the Cataclysm needs to be geologically defensible.
- **QGIS** + the *Worldbuilding Pasta* climate series — for placing deserts, rain shadows and grain belts.
- **Obsidian** or **Kanka** — for reading this as a linked wiki rather than a folder tree.
