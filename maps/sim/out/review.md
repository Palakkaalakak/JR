# Independent review of the crust model, 2026-12-30

By a Sonnet subagent that did not write the code. Line numbers refer to crust.py unless stated. None of the fixes has been tried.

**Verdict:** the India result reproduces and long drift holds up well, but the model is not ready for the global run. A continent that lies only partly inside a current smears out and drowns where it should tear.

## Findings, most serious first
1. Continent partly inside a current (`check_journey_part.py part`, 200 km mesh, uniform strength -0.2, land at 150 m): after 60 Myr its area is 1.49 times larger, median crust 22 km, 84% below sea; after 100 Myr 91% below sea and it has travelled 2509 of 10,000 km. No clean tear.
2. Likely cause (from reading, not tested): continents have no tensile yield (line 172, yield is for sea floor only); markers are never split; line 225 cancels compression but not extension for continent markers in mostly-ocean cells.
3. Ragged coast and inland seas in check_india.png: low ground that thinned by about 3 km and sank about 500 m, not gaps between markers.
4. Solver not converged with picard=2 (lines 48, 169): local error up to 1.5 cm/yr; about 8 more iterations give 0.1.
5. Long drift is good: 14,000 km as a rigid rotation, shape error 12 km rms; with a cap covering the whole continent 28 km rms, area 1.03, no holes.
6. India numbers reproduce exactly. Speeds 6 and 8 cm/yr also pass the limits (1.44 and 3.37 million km2), but India ends 346 and 430 km from its place; at 7 it ends 88 km away. 5 fails according to the log.
7. No hidden steering or region-specific law in crust.py, mantle.py, mesh.py. No sign, unit or formula error found on reading.
8. The India limits are one-sided for the cores (thinning passes) and a failure does not change the exit code. Today's Tibet weakness is still in strength.npy, which helps India pass.
9. Slab pull acts on ocean nodes only (lines 152-157). Shallow ocean plateaus get age near 0 and full ridge push (lines 57-60).

## Fixes, in order
A. Continental rifting: beside line 172 add a yield for continents under extension, `eta = min(eta, Yt*10**s/(4E))` where not ocean and div > 0, so that strain weakening makes a narrow rift and strong cores hold. Split continent markers when their area passes twice the nominal. Test: `check_journey_part.py part` gives two whole pieces and new sea floor.
B. Currents: `mantle.cap(moving=True)` moves at its own speed, so a lagging continent drops out and is stretched. Use currents wide enough for the whole continent, or set paths checked against the lag. Letting the current follow the continent would be steering.
C. Convergence: loop at line 169 until the largest velocity change is below 0.1 cm/yr (at most about 10), cg rtol 1e-5; apply line 225 symmetrically or drop it; print continental area and sunken share in every run.

## Not verified
check_basics.py, long collisions, two continents at once, a real continent on a long journey, the data files and weakness.py, the cause in item 2.
