# Second session (appended notes at the end of this file)
# Step 2 tuning log (stopped early: user leaving)

## State
- Code: mesh.py, mantle.py, crust.py, plot.py, check_basics.py, check_tear.py, check_india.py. Imports OK. No commits.
- Defaults in crust.Params are NOT the tuned ones: still B0=2e27, B_floor=3e24, B_cap=3e28, C=2e15 (other fields as in the file).
  Best candidate so far, not adopted: B0=1e28, B_floor=1e26, B_cap=1e29, C=5e15.
- All numbers (B0, C, weak_strain 0.5, weak_to -1.5, heal 200 Myr, ridge_push 2e12, ref_h 33 km, subduct_rate 1e-16,
  cap sizes, gap sea-floor age 80 Myr, Tibet reset 36 km / 300 m) are chosen by us. B0 (eta 1e21..1e24 Pa s x 100 km)
  and C (asthenosphere eta/thickness) lie in published ranges as recalled from memory, NOT verified against sources.

## Main finding (India check is NOT passed in any honest sense)
- With B0=1e28, C=5e15 and the moving cap (core 1800, edge 3000 km) all pass limits are met, BUT the same plateau
  forms with India replaced by sea floor ("noindia"). So the mantle current under southern Asia builds it, not India.
  Do not report that result as a pass.
- Cause: the current that carries India also reaches under Asia, so India and Asia move together and the gap does not
  close. With a small or static current India stops short instead: the sea floor ahead of it is not consumed well.
- A "subduction" law (compressed sea floor beside a continent gets weak) was added; it changed little.
- Large static currents (tables at the end) get India within ~100-250 km; some differ from noindia, none passes all
  limits (mean height / area / max crust fail in various combinations).

## Checks run (against fixed limits)
check_india.py: its own main() and picture have NEVER been run to completion (only run() via a harness). No check_india.png.
check_basics.py: ran once, default parameters, BEFORE the subduction law. Re-run needed. out/check_basics.png.
  rotation, weight off: position miss rms 2.2 km over 1500 km (max 2.9), strain ~1e-11: good.
  rotation, weight ON (real Earth): miss rms 95 km (max 1077), thickness change rms 42%, 1.6% markers lost:
    BAD, gravity spreading is far too strong at the default B0 (stiffer B0 not yet re-tested here).
  continental volume incl. broken: change 0.0000% (limit 1%; exact by construction), broken 0.029%,
    mesh/marker volume 0.996, marker coverage 1/50/99 pct: 0.72/1.00/1.14.
  same push at 0E0N, N pole, 180E, S pole, 60E45N: crust 33.3..36.7 km, speed 1.69 cm/yr, all alike: good.
check_tear.py: ran once, default parameters, BEFORE the subduction law. out/check_tear.png (not viewed/verified).
  Africa: 8486 continental markers, 0 broken, 261 thinned below 70%. Within 300 km: central belt 62%,
  West African rift 4%, East African Rift 2%, none of the three 36% (base share of ground: 9%, 6%, 8%). 84 s.

## Deviations from the method / brief
- Thickness lives on markers (area follows nodal divergence), not on a grid: volume exact.
- GPE of continents = 0.5 g rho_c (1-rho_c/rho_m) H^2 (no separate water term); sea floor = GPE(ref_h)+ridge_push*(1-age/80).
- GPE thickening treated implicitly in the solve (stability). LU preconditioner in single precision, CG.
- Elevation and sea-floor age: age inverted from ETOPO depth with GDH1 (no age grid).
- "Greater India" added to starting data: Tibet's removed excess volume returned as ~1000 km of continent north of
  India (computed, not tuned). The brief asked for ocean in the gap; without it 2500 km of travel only closes the gap.
  In practice it made almost no difference so far (India never really arrives).
- Run time 70-130 s per 50 Myr at 150 km (target about 60 s).

## Known weaknesses / possible bugs
- India/Indian core thinning up to -25% in small-cap runs; strength map includes today's Tibet weakness (partly
  inherits the answer); gap sea floor s0=-0.2 erased the sea side of the trench weak band (not restored).
- Max crust measure ignores Pamir/Tian Shan distinction; measuring box fixed in check_india.py (NORTH), unchanged.

## Next steps
1. Decide the drive as physics, not tuning: a current with a northern limit at the trench (mantle.py helper), under
   India and its sea floor only.
2. Make sea floor subduct: keep the trench weak band on the gap markers (s0=-1.5 along Asia's old margin) or a yield
   law for compressed sea floor; verify ocean share in the gap reaches 0 and India touches Asia.
3. Require noindia to give NO plateau before calling any pass; add that control to check_india.py main().
4. Put the chosen parameters into crust.Params (one set), then, from maps/sim:
   python check_basics.py ; python check_tear.py ; python check_india.py   (each 2-5 min)
5. Then delete __pycache__.
Harness (scratchpad, may be lost): call check_india.run(mode, params=Params(...), save=False) and monkeypatch
check_india.starting_markers / mantle.cap for variants.

## Early runs (from the session, approximate)
- B0=2e27 C=2e15, ref_h 35 km, ridge_push below ref, cap 1800/3000, cfl 0.25, picard 3: area 0, max crust 46 km,
  Indian core -20% (thinning; fixed by ref_h=33 and ridge-above-old-floor GPE), Siberia -4%, 181 s.
- Next batch (B0=2e27 C=2e15, new GPE): push area 0.12, max 55; control max 44; static cap 1500/2500: area 0, max 54;
  B0=1e28 static: area 0.06, max 54.

## All later runs (only non-default settings listed; "push"/"control" first)
Settings: SPEED cm/yr (default 5), CAP_CORE/CAP_EDGE km (1800/3000), static = current fixed in space (centre = lon,lat,
default path midpoint), gi=false = no Greater India, noindia = India replaced by sea floor.
area = million km2 above 3000 m (1..5); mean km (3.5..5.5); off = km from 33N 88E (<=700); max crust km (55..85);
ind/sib = core thickening % (<15); short = India short of its journey km (2500 = did not move).
Subduction law: rows are in run order; all rows up to and including the five noindia-only rows that follow the first
ZeroDivisionError crashes ran WITHOUT it; every row after those five ran WITH it.

| mode | settings | area | mean | off | max | ind | sib | short |
|---|---|---|---|---|---|---|---|---|
| push | defaults | 0.1 | 3.38 | 2089.3 | 54.89 | -2.1 | -0.99 | 407.0 |
| push | gi=False | 0.12 | 3.18 | 2047.33 | 55.35 | -2.59 | -0.99 | 404.06 |
| push | static=True, CAP_CORE=1500, CAP_EDGE=2500 | 0.0 | - | - | 53.41 | 4.74 | -1.13 | 524.22 |
| push | SPEED=6 | 0.33 | 3.2 | 1297.41 | 57.49 | -0.77 | -0.83 | 115.04 |
| control | defaults | 0.0 | - | - | 44.44 | -1.75 | -1.27 | 2507.87 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26 | 0.27 | 3.45 | 1362.6 | 61.75 | -7.6 | -0.19 | 2047.0 |
| push | B0=3e+28, B_cap=3e+29, B_floor=1e+26 | 0.08 | 3.1 | 523.27 | 57.33 | -0.56 | 0.02 | 2320.07 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15 | 2.14 | 4.22 | 637.53 | 83.51 | -3.94 | -0.09 | 1078.88 |
| push | B0=3e+28, B_cap=3e+29, B_floor=1e+26, C=5e+15 | 0.37 | 3.58 | 924.47 | 61.17 | -5.02 | 0.15 | 2154.12 |
| control | B0=1e+28, B_cap=1e+29, B_floor=1e+26 | 0.0 | - | - | 50.54 | -0.27 | -0.49 | 2497.22 |
| control | B0=3e+28, B_cap=3e+29, B_floor=1e+26 | 0.04 | 3.04 | 374.62 | 54.45 | -0.04 | -0.13 | 2499.37 |
| control | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15 | 0.0 | - | - | 50.72 | -0.27 | -0.49 | 2498.05 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, gi=False | 2.1 | 4.23 | 651.98 | 83.55 | -4.08 | -0.08 | 1101.7 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=4e+15 | 1.93 | 4.13 | 689.79 | 81.38 | -5.42 | -0.09 | 1316.59 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=7e+15 | 2.24 | 4.41 | 624.2 | 82.79 | -2.6 | -0.09 | 769.36 |
| push | B0=5e+27, B_cap=5e+28, B_floor=5e+25, C=5e+15 | 1.7 | 3.52 | 788.22 | 63.27 | -2.47 | -0.64 | 499.72 |
| push | B0=2e+28, B_cap=2e+29, B_floor=2e+26, C=5e+15 | 1.56 | 4.22 | 587.83 | 82.26 | -10.14 | 0.14 | 1857.13 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=1e+16 | 2.53 | 4.57 | 601.91 | 78.26 | -1.84 | -0.11 | 515.22 |
| control | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=1e+16 | 0.0 | - | - | 51.0 | -0.26 | -0.47 | 2498.6 |
| push | crashed (India core empty): ZeroDivisionError: Weights sum to zero, can't be normalized |||||||| 
| push | static=True, B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, CAP_CORE=1500, CAP_EDGE=2500 | 1.01 | 3.76 | 693.25 | 73.32 | -8.02 | -0.21 | 1206.1 |
| push | static=True, B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, centre=[75, 0], CAP_CORE=2500, CAP_EDGE=3800 | 1.09 | 3.81 | 822.78 | 74.62 | -0.53 | -0.11 | 727.8 |
| push | static=True, B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, centre=[75, 0], CAP_CORE=2500, CAP_EDGE=3800, gi=False | 1.19 | 3.93 | 785.82 | 78.68 | 1.44 | -0.1 | 788.44 |
| push | crashed (India core empty): ZeroDivisionError: Weights sum to zero, can't be normalized |||||||| 
| push | static=True, B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, centre=[75, 0], CAP_CORE=2800, CAP_EDGE=3800, SPEED=6 | 1.71 | 3.94 | 639.6 | 76.16 | 1.12 | -0.06 | 169.96 |
| push | static=True, B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, centre=[75, -5], CAP_CORE=3000, CAP_EDGE=4000 | 0.72 | 3.76 | 676.59 | 70.37 | 0.37 | -0.12 | 631.19 |
| push | static=True, B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=1e+16, centre=[75, 0], CAP_CORE=2500, CAP_EDGE=3800 | 0.84 | 3.76 | 763.24 | 70.14 | 0.82 | -0.18 | 338.59 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, CAP_CORE=1000, CAP_EDGE=1800 | 0.31 | 3.44 | 1032.87 | 62.93 | -18.9 | -0.32 | 2196.14 |
| push | crashed (India core empty): ZeroDivisionError: Weights sum to zero, can't be normalized |||||||| 
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, noindia=True | 2.05 | 4.21 | 700.07 | 82.86 | - | -0.09 | 1154.17 |
| push | static=True, B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, centre=[75, 0], CAP_EDGE=3800, CAP_CORE=2500, noindia=True | 1.21 | 3.98 | 802.47 | 79.4 | - | -0.1 | 834.84 |
| push | static=True, B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, centre=[75, 0], CAP_EDGE=3800, CAP_CORE=2800, SPEED=6, noindia=True | 1.64 | 3.86 | 665.47 | 80.98 | - | -0.04 | 276.66 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, CAP_CORE=1000, CAP_EDGE=1800, noindia=True | 0.08 | 3.19 | 1658.74 | 55.87 | - | -0.33 | 2220.71 |
| push | static=True, B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, CAP_CORE=1500, CAP_EDGE=2500, noindia=True | 1.15 | 3.87 | 618.98 | 76.31 | - | -0.21 | 1391.44 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, noindia=False | 1.89 | 4.13 | 729.49 | 80.59 | -4.2 | -0.13 | 982.95 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, noindia=True | 1.89 | 4.08 | 716.58 | 79.8 | - | -0.13 | 1045.27 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, CAP_CORE=1000, CAP_EDGE=1800, noindia=False | 0.12 | 3.26 | 1117.38 | 57.01 | -25.47 | -0.34 | 2177.8 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, CAP_CORE=1000, CAP_EDGE=1800, noindia=True | 0.04 | 3.22 | 2002.73 | 53.89 | - | -0.34 | 2211.59 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, static=True, CAP_CORE=1500, CAP_EDGE=2500, noindia=False | 0.57 | 3.73 | 971.0 | 74.93 | -8.71 | -0.27 | 1112.07 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, static=True, CAP_CORE=1500, CAP_EDGE=2500, noindia=True | 0.74 | 3.94 | 803.03 | 78.83 | - | -0.27 | 1263.98 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, static=True, centre=[75, 0], CAP_CORE=2500, CAP_EDGE=3800, noindia=False | 0.66 | 3.71 | 849.96 | 75.24 | -0.65 | -0.17 | 669.21 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, static=True, centre=[75, 0], CAP_CORE=2500, CAP_EDGE=3800, noindia=True | 1.13 | 3.94 | 813.19 | 85.0 | - | -0.15 | 766.24 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, static=True, centre=[75, -10], CAP_CORE=2800, CAP_EDGE=3800, noindia=False | 0.1 | 3.2 | 785.78 | 55.47 | 3.5 | -0.27 | 688.76 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, static=True, centre=[75, -10], CAP_CORE=2800, CAP_EDGE=3800, noindia=True | 0.35 | 3.5 | 964.58 | 68.21 | - | -0.24 | 834.16 |
| control | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15 | 0.0 | - | - | 50.71 | -0.27 | -0.49 | 2498.11 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, static=True, centre=[75, -20], CAP_CORE=4000, CAP_EDGE=5500, noindia=False | 0.23 | 3.61 | 755.82 | 65.74 | 3.82 | -0.13 | 438.73 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, static=True, centre=[75, -20], CAP_CORE=4000, CAP_EDGE=5500, noindia=True | 0.49 | 3.87 | 943.2 | 71.33 | - | -0.11 | 511.9 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, static=True, centre=[75, -20], CAP_CORE=4000, CAP_EDGE=5500, SPEED=6.5, noindia=False | 0.68 | 3.73 | 672.13 | 81.95 | 13.8 | -0.09 | 104.06 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, static=True, centre=[75, -20], CAP_CORE=4000, CAP_EDGE=5500, SPEED=6.5, noindia=True | 0.25 | 3.47 | 924.89 | 63.1 | - | -0.09 | 195.06 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, static=True, centre=[75, -25], CAP_CORE=4000, CAP_EDGE=5500, SPEED=6.5, noindia=False | 0.14 | 3.25 | 899.87 | 58.41 | 24.43 | -0.18 | 173.23 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, static=True, centre=[75, -25], CAP_CORE=4000, CAP_EDGE=5500, SPEED=6.5, noindia=True | 0.18 | 3.33 | 1097.53 | 60.24 | - | -0.17 | 94.7 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=1e+16, static=True, centre=[75, -20], CAP_CORE=4000, CAP_EDGE=5500, noindia=False | 0.21 | 3.25 | 739.85 | 78.93 | 7.99 | -0.2 | 263.34 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=1e+16, static=True, centre=[75, -20], CAP_CORE=4000, CAP_EDGE=5500, noindia=True | 0.16 | 3.15 | 1003.52 | 58.7 | - | -0.21 | 281.34 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=1e+16, static=True, centre=[75, -20], CAP_CORE=4000, CAP_EDGE=5500, SPEED=6.5, noindia=False | 0.66 | 3.8 | 425.45 | 82.57 | 24.99 | -0.17 | 255.19 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=1e+16, static=True, centre=[75, -20], CAP_CORE=4000, CAP_EDGE=5500, SPEED=6.5, noindia=True | 0.1 | 3.5 | 815.73 | 65.4 | - | -0.19 | 366.95 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, static=True, centre=[75, -15], CAP_CORE=3500, CAP_EDGE=5000, SPEED=6.5, noindia=False | 0.74 | 3.74 | 676.21 | 79.93 | 12.06 | -0.12 | 92.38 |
| push | B0=1e+28, B_cap=1e+29, B_floor=1e+26, C=5e+15, static=True, centre=[75, -15], CAP_CORE=3500, CAP_EDGE=5000, SPEED=6.5, noindia=True | 0.23 | 3.56 | 1331.58 | 65.35 | - | -0.12 | 123.87 |

## Second session: new laws (yield stress on sea floor, slab pull, trench starting band, current ends at trench)
Defaults now: B0=1e28 B_floor=1e25 B_cap=1e29 C=5e15 subduct_rate=1e-15 yield_ocean=8e12 yield_trench=1e12 slab_pull=5e12 slab_myr=5.
Still Earth, no flow, 50 Myr (continent thickness rms / mean change where >45 km / area>3000 m Mkm2 / max H km):
- default B0=1e28: 3.9% / -6.8% / 6.9->4.3 / 74->55
- B0=3e28 B_cap=3e29: 0.6% / -1.1% / 6.9->6.9 / 74->69 ; with weak_to=-1.0 same ; B0=1e29: 0.1%, 74->73
India runs (area Mkm2 / mean km / centre km / maxH / India short km / India-Asia gap km; noindia area):
- run1-2 A default: 0.14 / 3.40 / 840 / 61 / 798 / 57 ; noindia 0.0   -> sea floor now consumed, India touches
- run3-4 B B0=3e28: 0.10 / 3.27 / 637 / 59 / 2208 / 1020 (noindia 0.1: present-day-strength ground, not made by India)
- run5-6 C yield_trench=5e11 slab_pull=1e13: 0.37 / 3.22 / 779 / 60 / 689 / 31 ; noindia 0.0
Current fade centred on the trench (not ending 300 km short). Push runs (area/mean/centre/maxH/short/gap):
- run7 D default: 0.39/3.41/724/64/771/52
- run8 E C=1e16: 1.44/3.91/472/71/407/53   (all push limits met)
- run9 F yield_trench=5e11 slab=1e13: 0.74/3.40/733/62/672/36
- run10 G C=1e16 + F: 1.52/3.91/497/70/351/28 (slab/yield values matter little)
- run11 H SPEED=7 cm/yr, default physics: 2.53/4.11/347/71/88/52  (all push limits met; India reaches its present place)
- run12 I SPEED=9: 3.78/4.38/284/80/745 (overshoot)/52
- run13 trench unit test, current 6 cm/yr 60 Myr: gap 3305->883 km, 93% consumed within 550 km of margin, continent A rms 5.6%
FINAL set = current defaults + SPEED=7 (starting data). check_india.py main(): ALL limits pass
 push 2.53 Mkm2 / 4.11 km / 347 km / maxH 70.8 / cores -3.2,-0.3% / gap 52 km ; control 0.0 ; noindia 0.039 (1.5% of push). Real Earth 2.88/4.33/138/73.8.
Basics final: rotation weight on miss rms 14 km, thick 2.3%; still Earth 3.3% rms, area>3000 6.9->4.3; volume 0.0%; places alike;
 trench test (8 cm/yr 60 Myr): gap 3305->21, 79% consumed within 550 km, continent rms 5.9% with 500 km left, 14.6% end.
Tear (5 cm/yr 30 Myr): broken 3, thinned<70% 664 (central belt 68%). (8,40): broken 168/thinned 1951; (8,80): 294/2073.
Tear connectivity (dry land, north to south Africa): (5,30) and (8,40) both cut by a seaway; (8,40) breaks Africa into islands.
Weak points: pass depends on SPEED (5 cm/yr: area 0.39, India 770 km short, FAIL; 7 and 9 meet push limits, C=1e16 at 5 too);
B0=3e28 stalls India (2200 km short); strength map holds today's Tibet weakness; still Earth loses 37% of area>3000 m.
Model runs this session: about 40. No processes left running.

## Africa with the hand change (hand_changes.json, strength_start.npy), main session, 2026-12-30
- check_tear.py now starts from strength_start.npy. Same crust.Params as before.
- 5 cm/yr, 30 Myr: broken 41, thinned below 70% 315, seaway crosses; 98% of torn ground within 300 km of the chosen line. 49 s.
- 8 cm/yr, 40 Myr: broken 157, thinned 1114, seaway crosses; only 34% on the line, 61% near no line: too strong a pull shreds Africa.

## North-south break (author's correction; replaces the east-west line above), main session, 2026-12-30
- hand_changes.json now holds the line Libya, Chad, Darfur, great lakes, Okavango, Cape. check_tear.py pulls west and east Africa apart.
- 5 cm/yr, 30 Myr, caps 2000/3300 km at (3E,5N) and (47E,5S): broken 81, thinned below 70% 476; 100% of torn ground within
  300 km of the chosen line; the script says west and east are still joined by dry land, but the picture shows a complete seaway,
  so the join is probably the way round through Europe and Turkey (not verified; the test should look at Africa only). 57 s.
- Not tried yet: longer pull, or caps reaching further north and south.

## Narrower sea and clean tear (author: natural path, clean tearing, narrower sea), subagent, 2026-12-30
- New since the last entry: weak zone 400 km wide, offset 1.2, real strength contrasts kept (weakness.py rerun); crust.py: continental
  tensile yield, marker splitting, converged picard loop (rtol 1e-5), symmetric coast rule for d_c. Seaway width below = median over
  latitudes of the nearest dry-land distance between the two African pieces ("south" 15S-35S / "all" 30S-30N).
- 5 cm/yr, 30 Myr, 150 km: yield_cont 1e13 / 3e12: only 57% / 40% of torn ground near the chosen line, 45-61% of Africa below sea.
  1e20 (off): 98% on the line, 32% below sea, south 1056 km.
- check_journey_part.py part 200 (test continent): still smears, 78% below sea at 60 Myr. Not fixed, not rerun after these choices.
- 5 cm/yr, 150 km, yield 1e20: 3 and 5 Myr still joined (5 Myr: 100% on the line); 8 Myr broken 3, thinned 477, south 515, all 626.
  Sweep in one run (4, 5, 5.5, 6, 6.5, 7 Myr): first separated at 5.5 (south 358, all 505); 7 Myr 436 / 558.
- 8 Myr: yield 3e13, 150 km: 100% on the line, south 539, all 649.  yield 1e20, 100 km: 100% on the line, south 459, all 563.
- 5 cm/yr, 100 km, yield 1e20: 3.5 and 4 Myr joined; separated at 4.5 (south 325, all 414), 5 (335 / 439), 5.5 (359 / 468).
- 100 km, 4.5 Myr: yield 1e13: 100% on the line, south 412, all 496 (too wide). yield 3e13: 100% on the line, south 338, all 424.
  So yield_cont default is 3e13 (almost inactive over this short pull; 1e13 widens the sea here and spreads tearing on long pulls).
  3e13 has not been tried on a 30 Myr pull.
- FINAL check_tear.py defaults: 5 cm/yr, 4.5 Myr (fixed beforehand), 75 km, yield 3e13: broken 0, thinned<70% 1528, 17% below sea,
  seaway crosses, pieces 17118/10668 (62/38), south 329, all 412; 100% of torn ground within 300 km of the chosen line. 370-395 s
  (run twice, same numbers). out/tear_compare.png shows it under the previous split.
- check_basics.py (yield 3e13): rotation miss rms 14 km, thick 2.3%; still Earth 3.3% rms, area>3000 6.9->4.3; volume 0.0%; places alike;
  trench: gap 3305->12, 70% consumed within 550 km (was 79%), continent rms 5.0% at contact, 20.7% at end (was 14.6%).
- check_india.py: all limits pass (push 2.75 Mkm2 / 4.10 km / 371 km / maxH 70.9, gap 38 km; control 0.0; no-India 0.71%).
- Still wrong: sea over all latitudes is 412 km (only the southern median is near the 280 aim); separation needs about 4.5 Myr and the
  400 km weak zone floods, so a shorter pull leaves Africa joined. Width depends on node spacing (finer gives narrower).

## Rougher Africa splits: seeded strength variation on all continental crust, 2026-12-30
Same Params, zone, pull (5 cm/yr, 4.5 Myr) and 75 km nodes as the smooth split; seed 7, sizes 900/400/150 km. Picture: tear_variants.png.
- A, amplitude 0.25: seaway; median gap 349 km (15S-35S), 406 all; 100% of torn ground within 300 km of the line. 411 s.
- B, 0.5: seaway; 315 / 380; 99%; side branch near 15N, small sea in Somalia. 443 s.
- C, 0.8: seaway; 288 / 354; 95%; long side branch, an island, stray lakes in West Africa. 473 s.
Not checked: other seeds; basics and India were not rerun (India does not use the variation; crust.py is unchanged).

## Tilting East Africa, 2026-12-30 (split C chosen; strength_start.npy rebuilt with amplitude 0.8)
Tilt = clockwise turn of the east piece from its best rigid fit. Pull 5 cm/yr, 4.5 Myr.
- Push under the north only, centre (36,16), 900/2200 km, 75 km nodes: 0 gives -1.0 degrees; 5 gives 1.6; 10 gives 3.7; 15 gives 6.7. Egypt tears off as a third block in all three. Rejected.
- Swing about the southern tip (24,-34), current centre (45,8), 3000/3800 km, 150 km nodes: 0 leaves Africa joined at this coarse grid; 10 gives 2.3 degrees, one piece, gap 197 km at 30S to 1008 km at 30N; 20 gives 7.1 and 30 gives 11.0, but West Africa is torn up (current reaches under it).
- 75 km nodes, three at once: out of memory, no result.
- 75 km nodes, one at a time (picture tear_tilt.png; gaps at 30S / 30N; torn ground within 300 km of the line):
  swing 10, centre (45,8), 3000/3800: 2.3 degrees, 193/822 km, 81%, Egypt joined, inlets in Cameroon and Ghana. 938 s.
  swing 15, centre (52,10), 3300/3800: 5.9 degrees, 185/2173 km (measured without Egypt, which is an island), 74%. 1129 s.
  swing 20, same centre: 7.9 degrees, 184/2344 km (without Egypt), 70%. 1416 s.

## Whole world together (world.py, 250 km nodes, 62 Myr), 2026-12-31
Dry land in million km2, start to end; share of the surviving land on its rough shape.
- Run 1, shortest single rotations, currents reach 600/1600 km: W Africa 17.5 to 2.4, 1%; E Africa 12.2 to 3.8, 11%; Asia 41.6 to 27.9, 33%; Australia 7.7 to 3.9, 26%; N America 24.2 to 23.3, 85%; S America 17.8 to 15.8, 64%. 971 s.
- Run 2, bent routes, Africa before Asia, reach 400/1200 km, softer borders between currents, Europe with Asia and sinking 1800 m, New Guinea with Australia: W Africa 17.5 to 10.7, 84%; E Africa 12.2 to 8.3, 71%; Asia 41.5 to 38.3, 73%; Australia 8.6 to 6.3, 32%; N America 24.2 to 23.3, 83%; S America 17.8 to 14.5, 79%. 1345 s.

## World base: why land drowned, and routes that keep clear, 2026-12-31 (350 km nodes unless said; dry land by marker, W Africa / E Africa / Asia / Australia / N America / S America, Mkm2, from 17.6 / 12.3 / 41.6 / 8.6 / 24.4 / 17.7)
- No currents, 25 Myr: nothing lost (h/h0 1.00 everywhere). Gravity is not the cause.
- PACE 0.4, old routes: 9.9 / 8.0 / 38.0 / 6.3 / 23.6 / 15.2. W Africa already 14.3 after 6 Myr. Rigid outlines laid on the old routes run over each other: Africa over Indonesia and Antarctica, Australia over Alaska and Europe.
- Same, sea floor yields in tension as it does in compression (crust.py; before, it had no limit in tension and pulled the continents apart behind them): 11.5 / 8.2 / 38.3 / 6.7 / 24.1 / 15.3. No loss in the first 6 Myr any more; what is left comes from collisions.
- Same, nameless coastal land (Alaska, Novaya Zemlya, Cyprus, Georgia) rides with its neighbour instead of holding a patch of still mantle: 11.6 / 8.7 / 38.9 / 6.5 / 24.3 / 15.3.
- r1: routes searched for clearance, Australia upright at 86W 65N: 10.3 / 8.8 / 35.5 / 7.8 / 24.1 / 16.5. N Africa still catches Indonesia (2 Mkm2 of it stays with Asia) because the land lags behind its current; Australia runs into Europe (high range).
- r1slow: same with PACE 1.0: 10.1 / 9.3 / 34.6 / 7.8 / 22.8 / 15.3; S America breaks in three. PACE 0.4 kept.
- r2: Africa's and Asia's routes searched again with 1000 km clearance, Asia bends north; Europe swings aside: 11.2 / 9.4 / 34.1; Corridor open along its whole length; Europe sweeps Turkey and Arabia off Asia.
- r3: Europe gets a route of its own into the empty Atlantic (1E 7N): grid-dry land 10.0 / 7.3 / 35.5 / 5.9 / 22.1 / 15.6 (start on the grid 15.8 / 10.1 / 40.1 / 7.0 / 21.8 / 15.8); every continent in one large piece; Corridor 810-1410 km.
- r3blur: r3 with BLUR 80 instead of 200 km: 10.8 / 7.5 / 36.6 / 6.6 / 22.2 / 16.2. Better everywhere, kept.
- r4 / r4blur: sea floor breaks in tension at a quarter of its compressive strength (BLUR 200 / 80): grid-dry 11.7 / 8.1 / 36.4 / 6.8 / 22.3 / 16.3 and 12.2 / 8.1 / 37.4 / 7.1 / 22.4 / 16.9. Best so far, but the Corridor closes at 25-30S at this coarse grid.
- f250: r4blur at 250 km, 740 s: by marker 14.8 / 10.1 / 41.4 / 8.6 / 25.3 / 18.4, on the grid 13.4 / 9.0 / 38.9 / 7.9 / 23.6 / 17.5, on the rough shape 81 / 65 / 70 / 29 / 88 / 83%. Australia whole, upright, with Tasmania. Corridor 550-1070 km, 241 at 30S, closed by a bridge at 35S. The Egyptian coast north of 27N smears away towards Asia.
- check_india.py after both law changes (sea floor yields in tension; at a quarter): all nine limits pass (2.98 Mkm2 / 4.28 km / 293 km / 74.0 km, gap 36 km, no-India 2.6%).
- h250: other routes (Africa and Asia part sooner), OPENING 5.0: on the grid 12.2 / 8.4 / 38.0 / 8.1 / 23.6 / 17.4, Asia in two; Africa brushes Indonesia. h250o6: same with OPENING 6.5: 12.0 / 7.9, Corridor up to 2100 km, too wide. Rejected; back to the routes of f250, OPENING 5.0.
- k250: routes of f250, OPENING 5.0, 250 km: by marker 14.7 / 9.9 / 41.3 / 8.7 / 25.3 / 18.4, on the grid 13.2 / 8.6 / 38.8 / 8.0 / 23.6 / 17.5, on the rough shape 81 / 65 / 70 / 29 / 88 / 83%. Corridor open from end to end, 530 km at 30S to 1180 at 15N. Good base.
- k190 (FINAL, `python world.py 190`, 2285 s, out/world.png, out/australia.png, out/world_last.npz): same settings as k250: by marker 15.1 / 10.0 / 41.5 / 8.5 / 25.5 / 18.5, on the grid 13.9 / 9.0 / 40.1 / 8.1 / 24.1 / 18.0 (start on this grid 16.8 / 11.3 / 40.8 / 8.0 / 23.4 / 17.2), on the rough shape 79 / 63 / 70 / 28 / 88 / 83%. Corridor open from end to end: about 46 km at 35S, 482 at 30S, 605-890 from 25S to the equator, 940-1070 at 5N-20N.
- check_basics.py with the new sea-floor law: rotation, still Earth and volume as before. Trench case is worse in one number: the ocean still closes (gap 17 km), but only 25% of the sea floor goes down within 550 km of the margin (was 70%), continent rms 23.9% at the end (was 20.7). With tension 0.5: 32%, with 1.0: 33%, so any tension limit causes it. Not solved. check_tear.py was not rerun.

## Asia and Australia recognisable, all recognisable Europe drowned, 2026-12-31 (250 km nodes)
- k190 fault: drowned Europe ended on top of western India and crushed it. Australia at 65N is stretched by the flat map.
- n5: Europe drowns west of a line from the Sea of Azov to the White Sea; Asia set upright at (41,44), Australia (-86,53), Europe (8,-14); routes as k250. By marker W Africa 13.4, E Africa 9.6, Asia 43.1 (of 46.9, the edge of the Russian plain sinks with Europe), Australia 8.5, N America 25.4, S America 18.4. 715 s. India, Arabia, Turkey and Indochina all clear. Faults: Indonesia catches North Africa at 12 Myr and drags its coast off; Australia's south-east tip hits Alaska at 18 Myr and ends squeezed against Greenland.
- n6: Australia at (-88,57); routes searched again with rigid outlines, now also with the land lagging 1.6 Myr behind its current and a 1500 km margin: Africa (1,59) by (88,-65),(91,2) lean 63; Asia (8,57) by (0,73); Australia (0,59) by (245,-36),(159,-2) lean 30. Stopped at 6 Myr, replaced by n7.
- n7: as n6, with Australia upright at (-88,55) and its continental crust one even strength 1.0 instead of the random variation (`firm` in hand_changes.json). By marker W Africa 14.9 (one piece, northern coast whole), E Africa 10.1, Asia 43.5, Australia 8.1, N America 25.2, S America 18.4; 652 s. Asia clear. Australia's own outline is good, but its route pushed the drowned shelf around New Zealand (1.45 Mkm2) onto its east side as a mountain range.
- n8 (rigid only): New Zealand riding with Australia ends on Greenland. Rejected.
- n9: as n7, Australia passes north of New Zealand's shelf, which the route search now treats as an obstacle: (10,59) by (141,50),(182,-1), lean -18. Four searches agree. Stopped at 12 Myr because the author had to leave; no result.
