"""Where each landmass has to go: the turn on the globe that best lays today's outline on the rough map.

Writes targets.json (rotation vectors, radians). These are inputs for the mantle currents in world.py.
"""
import json

import numpy as np
from scipy import ndimage
from scipy.optimize import minimize

import data as D

ROUGH = D.HERE.parent / "V1_defractured_elevation.npy"
SEEDS = {"West Africa": (1910, 678), "East Africa": (2100, 741), "Asia": (1361, 256), "Australia": (600, 110),
         "North America": (600, 520), "South America": (860, 560)}   # a point of each piece on the rough map (pixels)
SEAM = [(735, 530), (715, 600), (640, 720), (610, 800)]     # between the two Americas on the rough map (pixels)


# East Africa travels with West Africa and swings away from it: clockwise about a point south of the Cape, so
# the Almani Corridor is open along its whole length and wider in the north (author: East Africa leans right).
HINGE, OPENING = (24, -64), 5.0                 # lon, lat; degrees
# Set by hand: Australia stands upright on its rough piece (author). The piece is far smaller than the real
# outline, so the overlap cannot tell which way round it goes. Europe is not on the rough map; it goes where it
# is in nobody's way. End centre (lon, lat), degrees clockwise.
PLACE = {"Asia": (41,44,0), "Australia": (-168, 68, 0), "Europe": (8, -14, -99)}

# Everything recognisable of Europe drowns, Scandinavia included (author). The author drew the cut: from the
# eastern Mediterranean to the Caspian, then up the Urals (lon, lat, south to north). West of it sinks.
# The sea eats about one node past the break, so the break is set this far west of the drawn line.
MARGIN = 3.0
EUROPE_EDGE = [(36, 36), (39, 38), (44, 41.5), (48.5, 43), (50, 47), (55, 52), (59, 61), (60, 70), (62, 78)]


def rot(v):
    a = np.linalg.norm(v) + 1e-12
    x, y, z = np.asarray(v) / a
    K = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])
    return np.eye(3) + np.sin(a) * K + (1 - np.cos(a)) * K @ K


def rotvec(R):
    a = np.arccos(np.clip((np.trace(R) - 1) / 2, -1, 1))
    return a / (2 * np.sin(a)) * np.array([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1]])


def frame(c):
    e = np.cross([0, 0, 1.0], c)
    e /= np.linalg.norm(e)
    return np.stack([e, np.cross(c, e), c], 1)


def placed(name, c):
    x, y, deg = PLACE[name]
    return frame(D.unit(x, y)) @ rot([0, 0, -np.radians(deg)]) @ frame(c).T


def rift_side(lon, lat):
    """True west of the chosen Africa line."""
    q = np.array(sorted(D.hand_changes()[0]["pts"], key=lambda a: a[1]), float)
    return lon < np.interp(lat, q[:, 1], q[:, 0])


def owner(lon, lat):
    """Which landmass a present-day place belongs to (-1 = none). Europe is 6."""
    idx, recs = D.provinces(720)
    h = 720
    r = np.clip(((90 - lat) * 4).astype(int), 0, h - 1)
    c = ((lon + 180) * 4).astype(int) % (2 * h)
    name = np.array([str(x["continent"]) for x in recs] + [""])[idx[r, c]]
    out = np.full(lon.shape, -1)
    west = rift_side(lon, lat)
    arabia = (lon > 34) & (lat > 12.5) & (lat < 38) & (lon < 60) & (lon - 34 > (28 - lat) * 0.6)
    out[(name == "Africa") & west] = 0
    out[(name == "Africa") & ~west] = 1
    asia = np.isin(name, ["Asia", "Southeast Asia", "India and Middle East"])
    out[(asia | arabia) & ((lon > 58) | (lat < 42) & (lon > 26) | (lon < -168))] = 2
    out[(lon > 110) & (lon < 156) & (lat < -9.5) & (lat > -45)] = np.where(
        name[(lon > 110) & (lon < 156) & (lat < -9.5) & (lat > -45)] != "", 3, -1)
    out[(lon > 129) & (lon < 160) & (lat < 1) & (lat > -45) & (name != "")] = 3      # New Guinea goes with Australia
    out[(name == "North America") & (lon < -10) & (lon > -168)] = 4
    out[name == "South America"] = 5
    europe = (name == "Europe") & (out < 0) | (name == "Asia") & (lon < 58) & (lon > -30) & (out < 0)
    q = np.array(EUROPE_EDGE, float)
    out[europe] = np.where(lon[europe] < np.interp(lat[europe], q[:, 1], q[:, 0]) - MARGIN, 6, 2)
    # The author's line: everything west of it drowns, Turkey and the Caucasus included.
    west = ((asia | (name == "Europe")) & (lat > 36) & (lon > -30)
            & (lon < np.interp(lat, q[:, 1], q[:, 0]) - MARGIN))
    out[west] = 6
    return out


NAMES = list(SEEDS)


def rough_masks():
    e = np.load(ROUGH)
    h, w = e.shape
    cut = 300      # a column of open sea, so that no landmass is cut by the map edge
    land = np.roll(e > 0, -cut, 1)
    yy, xx = np.mgrid[:h, :w]
    s = np.array(sorted(SEAM, key=lambda a: a[1]), float)
    lab, _ = ndimage.label(land)
    out = {}
    for name, (x, y) in SEEDS.items():
        box = lab[y - 15:y + 15, (x - cut) % w - 15:(x - cut) % w + 15]
        m = np.roll(ndimage.binary_fill_holes(lab == np.bincount(box[box > 0]).argmax()), cut, 1)
        if "America" in name:
            m &= (xx < np.interp(yy, s[:, 1], s[:, 0])) == (name == "North America")
            m &= yy < 800
        out[name] = m
    return out


def main():
    h, w = 1100, 2200
    masks = rough_masks()
    z = D.elevation(360)
    lat, lon = D.grid(360)
    lon, lat = np.meshgrid(lon, lat)
    own = np.where(z > 0, owner(lon.ravel(), lat.ravel()).reshape(z.shape), -1)
    glat = 90 - (np.arange(h) + 0.5) * 180 / h
    G = D.unit(*np.meshgrid(-180 + (np.arange(w) + 0.5) * 360 / w, glat))
    cell = np.cos(np.radians(glat))[:, None] * (D.R_KM * np.pi / h) ** 2 / 1e6
    result, africa = {}, []
    for i, name in enumerate(NAMES):
        M, sel = masks[name], own == i
        p = D.unit(lon[sel], lat[sel])
        a = np.cos(np.radians(lat[sel])) * (D.R_KM * np.pi / 360) ** 2 / 1e6
        B = (M * cell).sum()
        t = (G * (M * cell)[..., None]).sum((0, 1)); t /= np.linalg.norm(t)
        c = (p * a[:, None]).sum(0); c /= np.linalg.norm(c)

        def score(R):
            q = p @ R.T
            y = np.clip(((90 - np.degrees(np.arcsin(np.clip(q[:, 2], -1, 1)))) * h / 180).astype(int), 0, h - 1)
            x = ((np.degrees(np.arctan2(q[:, 1], q[:, 0])) + 180) * w / 360).astype(int) % w
            return 2 * (a * M[y, x]).sum() / (a.sum() + B)
        R0 = frame(t) @ frame(c).T
        spins = []
        for lim in (60, 180):
            d = max(range(-lim, lim + 1, 5), key=lambda d: score(rot(t * np.radians(d)) @ R0))
            R1 = rot(t * np.radians(d)) @ R0
            f = minimize(lambda v: -score(rot(v) @ R1), np.zeros(3), method="Nelder-Mead",
                         options=dict(initial_simplex=np.vstack([np.zeros(3), np.eye(3) * 0.1])))
            spins.append((d, -f.fun, rot(f.x) @ R1))
        R = spins[0][2]
        if name in PLACE:
            R = placed(name, c)
        turn = frame(R @ c).T @ R @ frame(c)
        go = lambda u: (round(float(np.degrees(np.arctan2(u[1], u[0])))), round(float(np.degrees(np.arcsin(u[2])))))
        v = rotvec(R)
        print(f"{name:14} area now {a.sum():5.1f} rough {B:5.1f} Mkm2 | {go(c)} -> {go(R @ c)} | "
              f"{np.arccos(c @ R @ c) * D.R_KM:6.0f} km, turned {-spins[0][0]:4d} deg clockwise, overlap {spins[0][1]:.2f} "
              f"(any spin: {-spins[1][0]} deg {spins[1][1]:.2f})")
        if "Africa" in name:
            africa.append((p, a, M, B, R @ c))
        result[name] = dict(rotvec=[round(float(x), 5) for x in v], overlap=round(float(score(R)), 3),
                            start=[float(x) for x in c], end=[float(x) for x in R @ c],
                            turn=float(np.arctan2(turn[1, 0], turn[0, 0])))
    # Africa as a pair: one turn for both halves, East Africa with the opening added.
    swing = rot(-np.radians(OPENING) * D.unit(*HINGE))

    def pair(R, each=False):
        out = []
        for (p, a, M, B, _), extra in zip(africa, (np.eye(3), swing)):
            q = p @ (R @ extra).T
            y = np.clip(((90 - np.degrees(np.arcsin(np.clip(q[:, 2], -1, 1)))) * h / 180).astype(int), 0, h - 1)
            x = ((np.degrees(np.arctan2(q[:, 1], q[:, 0])) + 180) * w / 360).astype(int) % w
            out.append(2 * (a * M[y, x]).sum() / (a.sum() + B))
        return out if each else np.mean(out)
    P = np.concatenate([q[0] for q in africa])
    c = P.mean(0) / np.linalg.norm(P.mean(0))
    t = africa[0][4] + africa[1][4]
    t /= np.linalg.norm(t)
    R0 = frame(t) @ frame(c).T
    tries = []
    for d in range(-90, 91, 15):
        R1 = rot(t * np.radians(d)) @ R0
        f = minimize(lambda v: -pair(rot(v) @ R1), np.zeros(3), method="Nelder-Mead",
                     options=dict(initial_simplex=np.vstack([np.zeros(3), np.eye(3) * 0.15])))
        tries.append((-f.fun, d, rot(f.x) @ R1))
    fit, d, R = max(tries, key=lambda q: q[0])
    print("Africa as a pair: overlap west %.2f, east %.2f" % tuple(pair(R, True)), "| centre", go(c), "->", go(R @ c), "| turned",
          -d, "deg clockwise | all turns:", " ".join(f"{-q[1]}:{q[0]:.2f}" for q in tries))
    turn = frame(R @ c).T @ R @ frame(c)
    both = dict(start=[float(x) for x in c], end=[float(x) for x in R @ c], turn=float(np.arctan2(turn[1, 0], turn[0, 0])))
    for name, R1 in (("West Africa", R), ("East Africa", R @ swing)):
        result[name] = dict(rotvec=[round(float(x), 5) for x in rotvec(R1)], **both)
    p, w = D.unit(lon[own == 6], lat[own == 6]), np.cos(np.radians(lat[own == 6]))
    c = (p * w[:, None]).sum(0) / np.linalg.norm((p * w[:, None]).sum(0))
    R = placed("Europe", c)
    result["Europe"] = dict(rotvec=[round(float(x), 5) for x in rotvec(R)], start=[float(x) for x in c],
                            end=[float(x) for x in R @ c], turn=float(-np.radians(PLACE["Europe"][2])))
    (D.HERE / "targets.json").write_text(json.dumps(result, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
