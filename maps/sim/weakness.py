"""Strength of the real Earth's plates, one formula everywhere.

The value is log10 of relative strength: 0 = ancient core, -1 = ten times
weaker. The numbers are chosen by us in the order geology suggests; they are
not measurements.
"""
import numpy as np
from scipy.ndimage import map_coordinates
from scipy.spatial import cKDTree

import data as D

H = 720  # 0.25 degree

# Strength of ordinary ground by type of province.
TYPE = {
    "craton": 0.0, "shield": -0.15, "basin": -0.35, "foredeep basin": -0.5,
    "magmatic province": -0.5, "oceanic crust": -0.2, "passive margin": -0.6,
    "volcanic arc": -1.0, "accretionary complex": -1.0, "ophiolite complex": -1.0,
    "back-arc basin": -1.0, "oceanic back-arc basin": -0.8,
    "wide rift": -1.1, "narrow rift": -1.4,
}
# Mountain belts: the younger, the weaker.
BELT = {
    "Alpine-Himalayan": -1.1, "Cordilleran": -1.0, "Afar": -1.2, "Antilles": -1.0,
    "Indo-Sinian": -0.8, "Mongol": -0.8, "Kazakh": -0.75, "Variscan-Hercynian": -0.75,
    "Uralian": -0.75, "Tasmanides": -0.7, "Caledonian": -0.7,
    "Kuunga": -0.55, "East African": -0.55, "Brasiliano": -0.55, "Saharide": -0.55,
}
BELT_OLD = -0.35
FAILED_RIFT = -1.1          # long dead, partly healed
ACCRETED = ("volcanic arc", "accretionary complex", "ophiolite complex", "back-arc basin")
ACTIVE_RIFT = ("Afar", "Baikal", "Cordilleran", "")
OCEAN = -0.2                # cold sea floor away from boundaries

PLATE = {"OSR": 1.6, "CRB": 1.6, "SUB": 1.5, "OTF": 1.3, "CTF": 1.3, "CCB": 1.2, "OCB": 1.2}
TRACED = {"rift": 1.1, "suture": 0.8, "fault": 0.9}
PLATE_KM, TRACED_KM = 90.0, 90.0


def _points(lon0, lat0, lon1, lat1, step_km=15.0):
    a, b = D.unit(lon0, lat0), D.unit(lon1, lat1)
    n = max(2, int(np.arccos(np.clip(a @ b, -1, 1)) * D.R_KM / step_km) + 1)
    p = a + (b - a) * np.linspace(0, 1, n)[:, None]
    return p / np.linalg.norm(p, axis=1, keepdims=True)


def _band(cells, segments, width_km):
    """Bell-shaped weakening (0..1) around a set of segments."""
    pts = np.concatenate([_points(*s) for s in segments])
    d, _ = cKDTree(pts).query(cells, distance_upper_bound=4 * width_km / D.R_KM, workers=-1)
    return np.exp(-(np.minimum(d, 9) * D.R_KM / width_km) ** 2)


def build(h=H, traced=True):
    lat, lon = D.grid(h)
    cells = D.unit(*np.meshgrid(lon, lat)).reshape(-1, 3)
    idx, recs = D.provinces(h)

    base = np.array([_ground(r) for r in recs] + [OCEAN])
    ground = base[idx]                      # idx -1 picks OCEAN

    # Continental crust thinner than 30 km has been stretched before.
    thick = np.kron(D.crust_thickness(), np.ones((h // 180, h // 180)))
    cont = np.array([r["crust_type"] != "oceanic" for r in recs] + [False])[idx]
    ground = ground - 0.3 * cont * np.clip((30 - thick) / 15, 0, 1)

    weak = np.zeros(h * 2 * h)
    steps = D.plate_steps()
    for cls, amount in PLATE.items():
        weak = np.maximum(weak, amount * _band(cells, [s[1:] for s in steps if s[0] == cls], PLATE_KM))
    if traced:
        for ln in D.traced_lines():
            segs = [(*p, *q) for p, q in zip(ln["pts"], ln["pts"][1:])]
            amount = TRACED[ln["kind"]] * (1.0 if ln["sure"] else 0.5)
            weak = np.maximum(weak, amount * _band(cells, segs, TRACED_KM))

    # A weak line caps strength at its own level, so weaknesses do not add up twice.
    return np.minimum(ground, -weak.reshape(h, 2 * h)), idx, recs


def _ground(r):
    t = r["prov_type"]
    # Arcs and accreted ground harden with age like any belt, so an ancient arc
    # must not be as weak as Japan. Those without a recorded age use TYPE.
    if t == "orogenic belt" or (t in ACCRETED and r["lastorogen"]):
        return BELT.get(r["lastorogen"], BELT_OLD)
    if t == "narrow rift" and r["lastorogen"] not in ACTIVE_RIFT:
        return FAILED_RIFT
    return TYPE[t]


def _noise(cells, scales_km, weights, seed):
    """Seeded smooth noise on the sphere with unit spread: random values on 3-D lattices, one per feature size."""
    rng = np.random.default_rng(seed)
    total = np.zeros(len(cells))
    for km, weight in zip(scales_km, weights):
        x = (cells + 1) * D.R_KM / (km / 2)      # features of this size = two lattice steps
        lattice = rng.standard_normal((int(x.max()) + 4,) * 3)
        n = map_coordinates(lattice, x.T + 1, order=3)
        total += weight * (n - n.mean()) / n.std()
    return total / total.std()


def apply_hand_changes(s, idx, recs, amplitude=None):
    """The author's edits to the starting data: firm ground, one weak zone.

    Inside the zone the real strength is lowered by an offset, so its own contrasts
    (hard cores, old cracks) stay and steer the tear. Outside it the ground is firm."""
    lat, lon = D.grid(s.shape[0])
    cells = D.unit(*np.meshgrid(lon, lat)).reshape(-1, 3)
    for ch in D.hand_changes():
        here = np.array([r["continent"] == ch["region"] for r in recs] + [False])[idx]
        segs = [(*p, *q) for p, q in zip(ch["pts"], ch["pts"][1:])]
        zone = _band(cells, segs, ch["width_km"] / 2).reshape(s.shape)
        firm = np.where(here, np.maximum(s, ch["ground"]), s)
        s = zone * (s - ch["offset"]) + (1 - zone) * firm

    # Small uneven strength on all continental crust, so that coasts are not smooth copies of the zone.
    q = D.hand_noise()
    amplitude = q["amplitude"] if amplitude is None else amplitude
    cont = np.array([r["crust_type"] != "oceanic" for r in recs] + [False])[idx].ravel()
    if amplitude:
        s = s.ravel().copy()
        s[cont] += amplitude * _noise(cells[cont], q["scales_km"], q["weights"], q["seed"])
        s = s.reshape(len(lat), len(lon))
    for f in D.hand_firm():
        w, e, south, north = f["box"]
        inside = (lon > w) & (lon < e) & ((lat > south) & (lat < north))[:, None]
        if "east_of" in f:  # the western side is a drawn line, [lon, lat] south to north, not the box edge
            line = np.array(f["east_of"], float)
            inside = inside & (lon[None, :] >= np.interp(lat, line[:, 1], line[:, 0])[:, None])
        s = np.where(inside & cont.reshape(s.shape), f["strength"], s)
    return s


if __name__ == "__main__":
    s, idx, recs = build()
    np.save(D.DATA / "strength.npy", s.astype(np.float32))
    np.save(D.DATA / "strength_start.npy", apply_hand_changes(s, idx, recs).astype(np.float32))
    print("range", s.min(), s.max(), "cells without a province", (idx < 0).mean())
