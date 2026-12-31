# Cataclysm map simulation: design

Status: approved by the author on 2026-12-30, with the downloads in section 12. Building has started.

## 1. Purpose

Make a realistic world map by simulating the Cataclysm on the real Earth. The landmasses are pushed so that they end where the author's rough map puts them, but how they tear, crumple and sink on the way comes from the simulation. The terrain of every earlier map is discarded.

## 2. Rules agreed with the author

1. The final arrangement is that of `maps/WORLD_sundered_shifted.png`.
2. The events of `01-cataclysm/the-cataclysm.md` cause the change.
3. No tear is cut by hand. Land breaks where the starting data makes it weak.
4. Every landmass, and the sea floor, gets the same data, resolution, steps and checks. Africa is not a special case.
5. No cheating: everything goes in as starting data. Once a run starts, one set of laws applies everywhere, and nothing is moved, sunk, cut or corrected by hand.
   The starting data itself may be changed by hand, anywhere on the globe, to come closer to the rough map (author, 2026-12-30). Each change needs a believable geological reason and is listed in 5.2.
6. The rough map is the goal of the search for starting data (5.3), not a correction applied to the result. The program reports every difference that remains.

Not included: climate, rivers and biomes as map layers, names, borders, and changing the size of Avaresse (set aside by the author).

**What is not physical.** Continents cannot really travel thousands of kilometres within centuries. The author's cause for the speed is the crust failure itself: it makes everything move at extreme speed. The program treats it as one event with one law for the whole globe. The crust loses its grip on the rock beneath it, movement becomes very fast, and it slows again as the crust heals. The amount of failure is starting data. The program runs on a "geological clock" (about 5 cm of travel per year) to work out sea-floor depth and mountain growth, and the story simply says that it happened in centuries.

## 3. Approaches considered

| Approach | Result |
|---|---|
| Steer each continent to its place during the run | Rejected by the author: it is a correction, not a simulation. |
| Polish the existing map | Rejected by the author. |
| Run a free simulator (PlaTec) | Cannot be steered; works on a flat grid. An earlier attempt lost the layout. |
| goSPL | Moves and erodes land on a globe, but does not raise mountains from collisions, and needs Linux tools. |
| **Own guided simulation (chosen)** | The only option found that gives both the events and the layout. |

## 4. Why the earlier maps looked wrong, and the cure

| Fault | Cause | Cure |
|---|---|---|
| Blurred, flat land | Pictures were redrawn at every move | Every point remembers where on the old Earth it came from; real elevation is read once, at the end |
| Bent shapes | Continents were slid across a flat map | All movement is rotation on a sphere |
| Straight edges | Continents were cut out with boxes | Outlines follow real coasts, shelves and geological boundaries |
| Holes, dots, sea-floor patches | Fracture filling and pasted layers | Neither step exists any more |

## 5. How the program works

### 5.1 Starting Earth

Real elevation, sea floor and ice (ETOPO 2022), crust thickness, plate boundaries and geological provinces. Islands belong to the block they sit nearest to geologically.

### 5.2 Weakness map

One global grid gives each place a strength. Rifts, faults, old joins between plates, hot thin crust and present-day movement make it weaker; thick ancient cores (cratons) make it stronger. The same formula is used everywhere. Old rifts and joins missing from the public datasets are traced from published geology, for every landmass, with their sources. All candidate lines go in together; the changes made by hand are listed below.

Changes made by hand to the starting data:

| Place | Change | Reason given |
|---|---|---|
| Africa | One very weak line runs north to south: from Libya through Chad and Darfur, along the western arm of the active eastern rift past the great lakes, then south-west towards the Okavango and the Cape. The line is the centre of a weak zone 400 km wide: the real strength is lowered by 1.2 (log10) at the centre, fading to the sides. The rest of Africa keeps its real strength differences, with a lowest allowed value of -0.1. | All these parts are real rifts or branches, though the gaps between them are not. The shock of the impact joins them into one. |
| All continental crust | Small random differences in strength, with a fixed seed: feature sizes 900, 400 and 150 km, spread 0.8 (log10). The author chose this version (split C) on 2026-12-30, with the lakes it leaves in West Africa. | Real rock is uneven at scales the public datasets do not show. |
| Australia and its shelf | One even, high strength (log10 1.0) in place of the random differences. The author wants Australia to stay recognisable. | Most of Australia is some of the oldest and thickest crust on Earth. |
| East Africa (mantle current) | Besides the current that pulls East Africa east, a second one turns it clockwise about its southern tip, 10 cm a year at most, so its north leans about 2 degrees to the right (author's choice, 2026-12-31). Egypt stays attached. | The rising mantle under the north-east of Africa is uneven, stronger in the north. |

The break must run north to south, because the Almani Corridor separates East and West Réselia (author, 2026-12-30). An east-west line was tried first and rejected for that reason. Of six north-south lines compared with the rough map, this one follows the most real structures and shares the best shape match, 0.77 of 1. Its pieces are 61% in the west and 39% in the east (rough map 57% and 43%).

### 5.3 Mantle flow: the push as data

Real continents are carried by slow currents in the hot rock beneath them. The push is therefore one input map of the mantle flow under the whole globe: where it moves sideways, where it rises and where it sinks. Sideways flow drags the land above it, rising flow lifts and stretches it, and sinking flow pulls it down. These are real effects.

The program finds this map by working backwards, as geophysicists do when they fit a model to known results:

1. Start from a simple, smooth flow and the real Earth.
2. Run the simulation with no interference.
3. Compare the result with the rough map.
4. Adjust only the starting flow, and run again from the beginning.

The flow must stay smooth and within limits set beforehand, so it cannot trace a coastline or a break line. The search uses the fast low-resolution model; the full simulation then runs once from the starting data it found.

Approximate journeys: Americas 2,600 km, Asia 3,900 km, Africa 12,500 km, Australia 14,500 km. Africa ends near today's Australia, so the flow must carry Australia away first. Some differences from the rough map will remain, and the author decides whether they are acceptable.

### 5.4 Impact

The impact comes first. Crater, rim and ejecta use the scaling laws already in `maps/physics.py`. The strike point, size and angle are starting data, found by the same search, so that the basin ends near the Marreni's place on the rough map. The shock also weakens crust near the strike and at the opposite side of the globe.

### 5.5 Crust failure

The failure begins at the impact and is strongest in crust that was already weak. It greatly lowers the resistance between the crust and the mantle flow, which starts the fast movement. Resistance returns as the crust heals, and the movement dies out.

Each continent is a mesh of triangles on the sphere that behaves as a thin, very stiff fluid sheet, a standard model for continental deformation (England and McKenzie, 1982). At every step the program solves for the movement in which push, internal strength and the weight of high ground balance. Then:

- **Compression** thickens the crust, and thicker crust floats higher, so mountains rise.
- **Tension** thins the crust. Below about 10 km it breaks and sea floor forms in the gap.
- **Sliding** shears the ground along faults.
- **Sea floor in front** of a continent sinks beneath it, leaving a trench, a coastal mountain chain and volcanic arcs.
- **Sea floor behind** is new. Its depth follows a published age formula (GDH1).
- **Sinking mantle flow** pulls the land above it down, and land pushed beneath another continent bends down with it. Europe has to sink by these means or not at all.

New height is added to the real height, so the old mountains, valleys and plains survive wherever the crust was not deformed.

### 5.6 Settling, sea level and erosion

The crust bends under its new load. The amount of sea water is kept constant, and the new sea level is calculated from it. Rivers then cut the land on the sphere, using an implicit stream-power method with sediment that fills basins and builds deltas. Only natural hollows that rivers cannot drain remain as lakes. Erosion is strong on new mountains and light on old land, which is already eroded.

### 5.7 Final detail

For each point of the final map, the program looks up its place on the old Earth and reads the real terrain there. Newly made land has no old terrain, so it gets ridges aligned with the mountain belt, natural coast detail, and then erosion. Terrain Diffusion, an AI model trained on real elevation data, is an optional later upgrade for that new land.

## 6. Every landmass in the same detail

These are the zones the simulation should find and use. Weak zones and cores come from published geology, partly read through secondary sources. The "likely break" and "crumples" columns are our inference and serve only as expectations; the program is not given them.

| Landmass | Main weak zones | Strong cores that stay whole | Likely break under tension | Crumples first |
|---|---|---|---|---|
| **Africa** (Réselia) | East African Rift, active now, Afar to Mozambique. Central African belt, Gulf of Guinea through Cameroon and Sudan to Kenya. West African rift, Nigeria north towards Libya | West African, Congo, Tanzania, Kalahari | See below | North coast (Atlas), then the leading coast |
| **Asia** (Avaresse, probable) | Baikal rift, buried West Siberian rifts, Indus-Yarlung, Qinling and Solonker joins, Dead Sea fault | Siberian, North China, South China, Indian; Arabian shield less rigid | Baikal, then West Siberia | Himalaya and Tibet, the Pacific and Sunda margins |
| **North America** (Lidia) | Rio Grande rift, Reelfoot rift, buried Midcontinent Rift | Laurentia, including Greenland | Rio Grande, then Reelfoot to Midcontinent | Western mountains, then the side pressed against South America |
| **South America** (Lidia) | Amazon rift, Transbrasiliano fault belt | Guiana, Guaporé, São Francisco, Río de la Plata | Transbrasiliano, then Amazon | Andes, then the side pressed against North America |
| **Australia** | Paterson, Musgrave and Albany-Fraser belts between the old cores; the eastern edge of the old crust (disputed) | Yilgarn, Pilbara, Gawler | The Paterson to Albany-Fraser corridor | The leading coast; the eastern highlands |
| **Antarctica** | West Antarctic Rift, Lambert Graben | East Antarctica, about 73% of the continent | West Antarctic Rift | The Antarctic Peninsula |
| **Europe** (sinks) | Rhine to Rhône rifts, North Sea rift, Oslo rift, Tornquist zone; the Urals join it to Asia | East European core, Finland to Ukraine | Rhine to North Sea, then Tornquist | Alps and the Mediterranean margin |
| **Sea floor** | Mid-ocean ridges; the diffuse boundary south of India | Old, cold, thick ocean plates | Ridges | Trenches: western Americas, Sunda, Japan, Mediterranean |

**Africa's split.** Africa nearly broke apart along the western and central rifts about 130 million years ago. The shares are our rough estimates and will be measured:

| Break line | Approximate pieces | Rough map |
|---|---|---|
| East African Rift | 90% and 10% | 56% and 44% |
| **Central African belt, Guinea to Kenya** | **60% and 40%** | 56% and 44% |
| West African rift | 70% and 30% | 56% and 44% |

The central belt is the closest match, so the Almani Corridor would most likely open there if the push pulls north and south apart. The East African Rift is the weakest today, so it may open partly as well, as a long valley or gulf. The program decides.

**Europe's sinking.** Western Europe has warm, thin crust and sinks readily. The Baltic and Russian side is old, thick and strong. Two real mechanisms can lower Europe: sinking mantle flow beneath it, and Asia, which travels west towards it and can press it down. Real sinking flow lowers land by roughly one or two kilometres, enough for the plains but perhaps not for the Alps or the Scandinavian mountains. If peaks remain, they are reported as islands and not removed.

## 7. Resolution and output

| Item | Value |
|---|---|
| Test run | about 150 km between points |
| Full simulation | about 30 to 50 km between points |
| Final map | 8192 x 4096, about 5 km per pixel at the equator |

Output: 16-bit elevation, the colour map, one image per stage, an undistorted close-up and a short report for every landmass, and the settings used. The same settings and seed give the same map.

## 8. Code

New folder `maps/sim/`; old files stay untouched. Python with NumPy, SciPy and Numba.

| File | Job |
|---|---|
| `data.py` | Load the real Earth |
| `weakness.py` | Build the strength grid |
| `search.py` | Compare with the rough map and find the starting data |
| `impact.py` | Crater and shock |
| `mantle.py` | The mantle flow map |
| `crust.py` | Movement, tearing, collision, sea floor |
| `surface.py` | Settling, sea level, erosion |
| `render.py` | Final detail, images, reports |
| `run.py` | Run the stages from one settings file |

Ideas studied in open-source projects: crust stored in each plate's own moving frame, new-floor rule and uplift curves (kgsherman/tectonics); merging of collided land (PlaTec); river solver (fastscapelib, World Orogen); sediment (demiurge). The code itself will be written fresh, because some of these projects have copyleft licences or none, and this repository is on GitHub.

## 9. Checks

1. **Known case:** push India into Asia. A high plateau must form in roughly the right place and height.
2. **Break lines:** each tear is compared with section 6. A tear through a strong core, or one that follows no known weak zone, counts as a fault to investigate.
3. **Layout:** overlap score for every landmass. For Africa, also the size of the two pieces (about 56% and 44% on the rough map).
4. **Appearance, for every landmass:** no straight cuts, punched holes, dots or patches; ranges follow the lines of collision.
5. **No interference:** the finished map can be made again from the starting data alone, with the search switched off.
6. **Sea water:** the volume before and after is equal.
7. **The author's eye:** the author accepts each stage before the next is built.

## 10. Order of building

1. Load data and build the weakness map. Show it.
2. Low-resolution crust model, with the India check.
3. Search for the starting data. Show the layout, the break lines and what happened to Europe.
4. Full simulation from that data.
5. Settling, sea level, erosion.
6. Final detail and close-ups.

## 11. Calls made by the builder, open to correction

- If Africa's natural break gives pieces unlike those on the rough map, the natural break is kept.
- Canon says Europe drowned outright. If the simulation leaves islands, the author chooses between keeping them and searching for other starting data. `01-cataclysm/the-lost-continent.md` already leaves open whether any high ground survived.
- Antarctica is expected to stay near the pole. Its ice is kept.
- Detail finer than the simulation's points on newly made land is generated, because no simulation at this scale can produce it.
- The Cevine mound and bay are fitted to the new coast afterwards, as a separate step.

## 12. Needs the author's permission

| Download | Use | Size |
|---|---|---|
| ETOPO 2022, 60 arc-second, ice surface (NOAA) | Real elevation and sea floor | 466 MB |
| Hasterok et al. 2022, geological provinces (GitHub) | Cores, rifts, mountain belts | about 3 MB |
| PB2002 plate boundaries (GitHub) | Trenches, ridges, active faults | about 0.5 MB |
| CRUST1.0 (University of California San Diego) | Crust thickness | about 1.2 MB |
| SciPy, Numba, llvmlite (Python package index) | Calculation | not checked |

The datasets stay outside the repository. CRUST1.0 shows no licence.
