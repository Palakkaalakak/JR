"""Known case: undo the India-Asia collision, push India back in, compare with the real Earth.

Region numbers below are starting data and measuring boxes only; the model never sees them.
usage: python check_india.py [push|control|noindia]   (no argument: all three, then the picture)
"""
import json
import subprocess
import sys
import time

import numpy as np
from PIL import Image, ImageDraw
from scipy.spatial import cKDTree

import data as D
import mantle
import mesh as M
import plot
from crust import Crust, Params, earth_markers, gdh1_depth

OUT = D.HERE / "out"

# --- starting data: the collision undone ---
INDIA = [(66, 25), (68, 24), (70, 31), (74, 34), (78, 31), (82, 28.5), (88, 27), (92, 27), (97, 28),
         (94, 24), (92, 22), (90, 21), (86, 19), (82, 13), (83, 6), (77, 4), (72, 9), (70, 18), (66, 21)]
TIBET = [(70, 34), (74, 34), (78, 31), (82, 28.5), (88, 27), (97, 28), (104, 30), (104, 37),
         (96, 40), (82, 43), (72, 43), (68, 37)]
TIBET_H, TIBET_Z = 36e3, 300.0
GAP_AGE = 80.0                       # Myr, the closed ocean (our guess)
CENTRE_NOW = (79.0, 22.0)
AZIMUTH = 195.0                      # India came from the south-south-west
# The plate averaged about 5 cm/yr, but it is resisted: the current under it has to be faster.
BACK_KM, SPEED, MYR = 2500.0, 7.0, 50.0
CAP_CORE, CAP_EDGE = 1800.0, 3000.0  # km
# Asia's southern margin, where Neotethys sea floor was already going down 50 Myr ago: that
# subduction zone is starting data, as is the current, which belongs to the Indian plate and
# therefore ends at the trench and at the sides of India's own track.
MARGIN = [(66, 25), (68, 24), (70, 31), (74, 34), (78, 31), (82, 28.5), (88, 27), (92, 27), (97, 28)]
TRENCH_KM = 250.0                    # width of the old trench band on the sea side
FADE_KM = 300.0                      # the current dies out over this width, centred on the trench
TRACK_CORE, TRACK_EDGE = 1500.0, 2100.0  # km either side of the line India's centre followed

# --- measuring, fixed before any run ---
NORTH = [(60, 37), (70, 31), (74, 34), (78, 31), (82, 28.5), (88, 27), (97, 28), (110, 28),
         (110, 50), (60, 50)]
INDIAN_CORE = [(73, 13), (82, 13), (85, 20), (80, 24), (74, 23)]
SIBERIAN_CORE = [(100, 58), (125, 58), (125, 68), (100, 68)]
BOX = (50, 130, -10, 60)


def inside(poly, p):
    """Which unit vectors fall in a lon/lat polygon (none here crosses 180)."""
    lon = np.degrees(np.arctan2(p[:, 1], p[:, 0]))
    lat = np.degrees(np.arcsin(np.clip(p[:, 2], -1, 1)))
    hit = np.zeros(len(p), bool)
    for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]):
        if y0 != y1:
            hit ^= ((y0 > lat) != (y1 > lat)) & (lon < x0 + (lat - y0) * (x1 - x0) / (y1 - y0))
    return hit


def path():
    """Euler pole and start centre of India's journey."""
    now = D.unit(*CENTRE_NOW)
    east = np.cross([0, 0, 1], now)
    east /= np.linalg.norm(east)
    north = np.cross(now, east)
    az = np.radians(AZIMUTH)
    heading = np.cos(az) * north + np.sin(az) * east
    d = BACK_KM / D.R_KM
    start = now * np.cos(d) + heading * np.sin(d)
    pole = np.cross(start, now)
    return pole / np.linalg.norm(pole), start, d


def south_of_margin_km(p):
    lon = np.degrees(np.arctan2(p[:, 1], p[:, 0]))
    lat = np.degrees(np.arcsin(np.clip(p[:, 2], -1, 1)))
    return (np.interp(lon, *np.array(MARGIN, float).T) - lat) * 111.2


def step01(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def india_current():
    pole, start, _ = path()
    lonlat = (np.degrees(np.arctan2(start[1], start[0])), np.degrees(np.arcsin(start[2])))
    cap = mantle.cap(lonlat, pole, SPEED, CAP_CORE, CAP_EDGE)
    track = np.arcsin(start @ pole)

    def flow(p, t):
        off = np.abs(np.arcsin(np.clip(p @ pole, -1, 1)) - track) * D.R_KM
        w = step01(south_of_margin_km(p) / FADE_KM + 0.5) * step01((TRACK_EDGE - off) / (TRACK_EDGE - TRACK_CORE))
        return cap(p, t) * w[:, None]
    return flow


def starting_markers(mesh, greater_india=True, with_india=True):
    k = earth_markers(mesh)
    pole, _, d = path()
    p = k["pos"]
    tib = inside(TIBET, p) & k["cont"] & (k["h"] > 38e3)
    excess = (k["area"][tib] * (k["h"][tib] - TIBET_H)).sum()  # m^3
    k["h"][tib] = k["h0"][tib] = TIBET_H
    k["z0"][tib] = TIBET_Z

    # The crust taken out of Tibet must have been somewhere, or there is nothing to build it
    # from again: it goes back as a northward extension of India ("Greater India").
    front = D.unit(*np.array([INDIA[1], INDIA[9]], float).T)
    reach = excess / TIBET_H / (np.arccos(front[0] @ front[1]) * M.R) if greater_india else 0.0
    india = inside(INDIA, p)
    ext = inside(INDIA, mantle.turn(p, pole, -reach / M.R)) & ~india

    def body(q):
        return inside(INDIA, q) | inside(INDIA, mantle.turn(q, pole, -reach / M.R))

    landed = body(mantle.turn(p, pole, d))  # ground the moved block now covers
    moved = {n: v[india | ext].copy() for n, v in k.items()}
    new = ext[india | ext]
    moved["h"][new] = moved["h0"][new] = TIBET_H
    moved["z0"][new] = TIBET_Z
    moved["s0"][new] = -0.6  # ordinary passive margin
    moved["cont"][new] = True
    moved["age"][new] = 0
    moved["src"][new] = np.nan  # this ground no longer exists on the real Earth
    moved["pos"] = mantle.turn(moved["pos"], pole, -d)

    gap = {n: v[india & ~landed].copy() for n, v in k.items()}
    num = len(gap["pos"])
    gap.update(h=np.full(num, Params.ocean_h), h0=np.full(num, Params.ocean_h),
               cont=np.zeros(num, bool), age=np.full(num, GAP_AGE),
               z0=np.full(num, -float(gdh1_depth(GAP_AGE))), s0=np.full(num, -0.2),
               src=np.full((num, 3), np.nan))
    rest = {n: v[~india & ~landed] for n, v in k.items()}

    d_margin = south_of_margin_km(gap["pos"])
    trench = (d_margin > -100) & (d_margin < TRENCH_KM)
    gap["slab"][trench] = gap["weak"][trench] = 1

    if not with_india:  # control: the same moved ground, but all of it sea floor
        c = moved["cont"].copy()
        moved["cont"][c] = False
        moved["h"][c] = moved["h0"][c] = Params.ocean_h
        moved["age"][c] = GAP_AGE
        moved["z0"][c] = -float(gdh1_depth(GAP_AGE))
        moved["s0"][c] = -0.2

    # tags, only for measuring whether India touches Asia: 1 India, 2 Asia
    rest["tag"] = np.where(rest["cont"] & inside(NORTH, rest["pos"]), 2.0, 0.0)
    moved["tag"] = np.where(moved["cont"], 1.0, 0.0)
    gap["tag"] = np.zeros(num)
    return {n: np.concatenate([rest[n], moved[n], gap[n]]) for n in rest}


def measure(c):
    m = c.m
    z = c.node_elevation()
    f = c.fields()
    north = inside(NORTH, m.p)
    high = north & (z > 3000)
    area = m.area[high].sum() / 1e12
    res = dict(area_mkm2=float(area))
    if area > 0:
        res["mean_km"] = float(np.average(z[high], weights=m.area[high]) / 1e3)
        cen = (m.p[high] * m.area[high][:, None]).sum(0)
        cen /= np.linalg.norm(cen)
        res["centre"] = [float(np.degrees(np.arctan2(cen[1], cen[0]))),
                         float(np.degrees(np.arcsin(cen[2])))]
        res["centre_km"] = float(np.arccos(cen @ D.unit(88, 33)) * D.R_KM)
    res["max_crust_km"] = float(f["H"][north & (f["fc"] > 0.5)].max() / 1e3)
    k = c.k
    for name, poly in (("indian", INDIAN_CORE), ("siberian", SIBERIAN_CORE)):
        own = ~np.isnan(k["src"][:, 0]) & k["cont"]
        own[own] = inside(poly, k["src"][own])
        if not own.any():
            continue
        res[f"{name}_thicken_pct"] = float(
            (np.average(k["h"][own], weights=k["area"][own] * k["h0"][own] / k["h"][own])
             / np.average(k["h0"][own], weights=k["area"][own] * k["h0"][own] / k["h"][own]) - 1) * 100)
    return res, z


def run(mode, params=None, spacing=150.0, save=True):
    t0 = time.time()
    mesh = M.Mesh(spacing)
    pole = path()[0]
    flow = mantle.zero() if mode == "control" else india_current()
    c = Crust(mesh, starting_markers(mesh, with_india=mode != "noindia"), flow, params)
    first, z_start = measure(c)
    v0 = c.cont_volume()
    steps = [0]
    c.run(MYR, lambda c: steps.__setitem__(0, steps[0] + 1))
    res, z = measure(c)
    pos = c.k["pos"][~np.isnan(c.k["src"][:, 0])]
    src = c.k["src"][~np.isnan(c.k["src"][:, 0])]
    core = inside(INDIAN_CORE, src)
    a, b = pos[core].mean(0), src[core].mean(0)  # nan if a test variant has no India
    # India now sits where its source says it started minus the shortfall of its journey.
    want = mantle.turn(b, pole, 0)
    res["india_short_km"] = float(np.arccos(np.clip(a @ want / np.linalg.norm(a) / np.linalg.norm(want), -1, 1)) * D.R_KM)
    ind, asia = c.k["pos"][c.k["tag"] == 1], c.k["pos"][c.k["tag"] == 2]
    if len(ind):
        near = cKDTree(asia).query(ind)[0] * D.R_KM
        res["india_asia_gap_km"] = float(near.min())
        res["touching_markers"] = int((near < spacing).sum())
    res["cont_volume_change_pct"] = float(((c.cont_volume() + c.broken) / v0 - 1) * 100)
    res["broken_pct"] = float(c.broken / v0 * 100)
    res["steps"], res["seconds"] = steps[0], round(time.time() - t0, 1)
    res["start"] = first
    if save:
        OUT.mkdir(exist_ok=True)
        np.savez(OUT / f"india_{mode}.npz", z=z, z_start=z_start)
        (OUT / f"india_{mode}.json").write_text(json.dumps(res, indent=1))
    return res


def judge(push, control, noindia):
    rows = [("area >3000 m, million km2 (1..5)", push["area_mkm2"], 1 <= push["area_mkm2"] <= 5),
            ("mean height km (3.5..5.5)", push.get("mean_km", 0), 3.5 <= push.get("mean_km", 0) <= 5.5),
            ("centre from 33N 88E, km (<=700)", push.get("centre_km", 1e9), push.get("centre_km", 1e9) <= 700),
            ("max crust km (55..85)", push["max_crust_km"], 55 <= push["max_crust_km"] <= 85),
            ("Indian core thickening % (<15)", push["indian_thicken_pct"], push["indian_thicken_pct"] < 15),
            ("Siberian core thickening % (<15)", push["siberian_thicken_pct"], push["siberian_thicken_pct"] < 15),
            ("control area >3000 m (<1)", control["area_mkm2"], control["area_mkm2"] < 1),
            ("no-India area / India area % (<25)", 100 * noindia["area_mkm2"] / max(push["area_mkm2"], 1e-9),
             noindia["area_mkm2"] < 0.25 * push["area_mkm2"]),
            ("India to Asia, km (touching <=150)", push["india_asia_gap_km"], push["india_asia_gap_km"] <= 150)]
    for name, value, ok in rows:
        print(f"{name:36s} {value:8.2f}  {'PASS' if ok else 'FAIL'}")


def picture(push):
    mesh = M.Mesh(150.0)
    real = Crust(mesh, earth_markers(mesh), mantle.zero())
    res, z_real = measure(real)
    print("real Earth, same measure:", {k: np.round(v, 2).tolist() for k, v in res.items()})
    data = np.load(OUT / "india_push.npz")
    ctl = np.load(OUT / "india_control.npz")
    line = [(NORTH + NORTH[:1], (200, 0, 0))]
    panels = [plot.panel(plot.grid_from_nodes(mesh, z, BOX), BOX, title, 560, line)
              for z, title in ((data["z_start"], "Start: collision undone"),
                               (data["z"], "Simulated after 50 Myr of push"),
                               (z_real, "Real Earth (same 150 km grid)"),
                               (ctl["z"], "Control: no push"))]
    plot.save(OUT / "check_india.png", panels,
              "Red outline: measuring area north of India.  Simulated: "
              f"{push['area_mkm2']:.1f} million km2 above 3000 m, mean {push.get('mean_km', 0):.1f} km.  Real: "
              f"{res['area_mkm2']:.1f} million km2, mean {res.get('mean_km', 0):.1f} km.")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(json.dumps(run(sys.argv[1])))
    else:
        jobs = [subprocess.Popen([sys.executable, __file__, mode], stdout=subprocess.DEVNULL)
                for mode in ("push", "control", "noindia")]
        assert not any(j.wait() for j in jobs)
        push, control, noindia = (json.loads((OUT / f"india_{m}.json").read_text())
                                  for m in ("push", "control", "noindia"))
        print(json.dumps(push, indent=1))
        print("control:", {k: v for k, v in control.items() if k != "start"})
        print("noindia:", {k: v for k, v in noindia.items() if k != "start"})
        judge(push, control, noindia)
        picture(push)
