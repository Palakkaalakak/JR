"""The whole world at once: today's Earth, every continent carried by its own mantle current.

Usage: python world.py [node spacing km] [name] [pace]. The currents are starting data: broad patches that
follow fixed paths and a fixed timetable (targets.json, ROUTES). They never look at where the land is.
"""
import json
import sys
import time

import numpy as np
from PIL import Image
from scipy.spatial import cKDTree

import data as D
import mesh as M
import plot
import targets as T
from crust import Crust, Params, earth_markers

OUT = D.HERE / "out"
END = 60.0                                        # Myr of model time
FULL, FADE, BLUR = 400.0, 1200.0, 80.0            # km beyond the land: full strength, gone; softness between neighbours
# Start and end (Myr), the places a route bends towards (lon, lat) and an extra turn on the way (degrees). Searched
# beforehand with rigid outlines so that no landmass runs over another: Africa first slips south of Asia lying on its
# side while Asia bends north, Australia goes round through the Pacific, Europe turns off into the empty Atlantic.
ROUTES = {"West Africa": (1, 59, [(73, -53), (122, 15)], 52), "East Africa": (1, 59, [(73, -53), (122, 15)], 52),
          "Asia": (2, 58, [(65, 73)]), "Australia": (14, 59, [(198, 18), (183, 9)], 14),
          "North America": (3, 48, [(-123, 23)]), "South America": (3, 35, []), "Europe": (1, 38, [(-28, 33)])}
PACE = 0.4                                        # all times above are multiplied by this
SINK = -1800.0                                    # m, sinking mantle under Europe at the end (upper end of real values)
BOX = (-180, 180, -90, 90)


def path(goal, bends, lean=0.0, swing=0.0):
    """Position of a current as a rotation, for a share x of its journey. lean = extra turn halfway (degrees)."""
    a, b = np.array(goal["start"]), np.array(goal["end"])
    pts = [a, *(D.unit(*q) for q in bends), b]

    def at(x):
        q = pts
        while len(q) > 1:                          # a smooth curve that bends towards the given places
            q = [u * (1 - x) + v * x for u, v in zip(q, q[1:])]
        c = q[0] / np.linalg.norm(q[0])
        return (T.frame(c) @ T.rot([0, 0, goal["turn"] * x + np.radians(lean) * np.sin(np.pi * x) ** 2])
                @ T.frame(a).T @ T.rot(-np.radians(swing * min(1, 2 * x)) * D.unit(*T.HINGE)))
    return at


def currents(markers):
    goal = json.loads((D.HERE / "targets.json").read_text(encoding="utf-8"))
    src = markers["src"]
    lat, lon = np.degrees(np.arcsin(np.clip(src[:, 2], -1, 1))), np.degrees(np.arctan2(src[:, 1], src[:, 0]))
    dry = markers["cont"] & (markers["z0"] > -200)
    own = np.where(dry, T.owner(lon, lat), -1)
    # Coastal islands and shelves that the province map leaves nameless ride with the nearest continent.
    stray = np.flatnonzero(dry & (own < 0) & (lat > -60))
    d, near = cKDTree(src[own >= 0]).query(src[stray])
    own[stray] = np.where(d * D.R_KM < 600, own[own >= 0][near], -1)
    plates = [(n, cKDTree(src[own == i]), path(goal[n], *ROUTES[n][2:], swing=T.OPENING if n == "East Africa" else 0.0), *ROUTES[n][:2])
              for i, n in enumerate(ROUTES)]
    still = cKDTree(src[dry & (own < 0)])          # Antarctica and the rest stay where they are

    def flow(p, t):
        t = t / PACE
        num, den, top, rise = np.zeros_like(p), np.full(len(p), 1e-30), np.zeros(len(p)), np.zeros(len(p))

        def add(tree, back, spin):
            d = 2 * np.arcsin(np.clip(tree.query(back)[0] / 2, 0, 1)) * D.R_KM
            w = np.clip((FADE - d) / (FADE - FULL), 0, 1)
            w = w * w * (3 - 2 * w)
            soft = w * np.exp(-d / BLUR)
            num[:] += soft[:, None] * np.cross(spin, p) * M.R / 1e6 / PACE      # m/yr
            den[:] += soft
            np.maximum(top, w, out=top)
            return w
        add(still, p, np.zeros(3))
        for n, tree, at, t0, t1 in plates:
            ease = lambda u: (lambda x: x - np.sin(2 * np.pi * x) / (2 * np.pi))(np.clip((u - t0) / (t1 - t0), 0, 1))
            R, h = at(ease(t)), 0.05
            step = at(ease(t + h)) @ R.T
            small = np.array([step[2, 1] - step[1, 2], step[0, 2] - step[2, 0], step[1, 0] - step[0, 1]]) / 2
            w = add(tree, p @ R, small / h)
            if n == "Europe":
                rise = w * SINK * ease(t)
        return num / den[:, None] * top[:, None], rise
    return flow, own


def report(c, own, rough):
    goal = json.loads((D.HERE / "targets.json").read_text(encoding="utf-8"))
    k, z = c.k, c.marker_elevation()
    for i, n in enumerate(T.NAMES):
        mine = k["own"] == i
        land = mine & k["cont"] & (z > 0)
        want = k["src"][land] @ T.rot(goal[n]["rotvec"]).T
        miss = np.linalg.norm(want - k["pos"][land], axis=1) * D.R_KM
        p = k["pos"][land]
        y = np.clip(((90 - np.degrees(np.arcsin(p[:, 2]))) * 1100 / 180).astype(int), 0, 1099)
        x = ((np.degrees(np.arctan2(p[:, 1], p[:, 0])) + 180) * 2200 / 360).astype(int) % 2200
        print(f"  {n:14} dry land {k['area'][land].sum() / 1e12:5.1f} Mkm2 (began {c.start_land[i]:5.1f}), median miss "
              f"{np.median(miss):5.0f} km, on its rough shape {100 * rough[n][y, x].mean():3.0f}%")


def main(spacing=250.0, name="world", pace=PACE):
    global PACE
    PACE = pace
    t0 = time.time()
    mesh = M.Mesh(spacing)
    k = earth_markers(mesh, strength="strength_start.npy")
    flow, own = currents(k)
    k["own"] = own
    c = Crust(mesh, k, flow, Params())
    z = c.marker_elevation()
    c.start_land = [k["area"][(own == i) & k["cont"] & (z > 0)].sum() / 1e12 for i in range(len(T.NAMES))]
    rough = T.rough_masks()
    panels, aus = [], [plot.local(mesh, c.node_elevation(), 134, -25, "Australia today")]
    for stop in (0, 15, 30, 45, END + 2):
        if stop:
            c.run(stop * PACE)
        print(f"t = {c.t:.0f} Myr, {time.time() - t0:.0f} s", flush=True)
        report(c, own, rough)
        panels.append(plot.panel(plot.grid_from_nodes(mesh, c.node_elevation(), BOX), BOX, f"After {c.t:.0f} million model years", 1000))
        plot.save(OUT / f"{name}_{stop:.0f}.png", [panels[-1]])
        np.savez_compressed(OUT / f"{name}_last.npz", **c.k)
    x, y, _ = T.PLACE["Australia"]
    plot.save(OUT / "australia.png", aus + [plot.local(mesh, c.node_elevation(), x, y, "Australia at the end")], "Equal-area view centred on Australia, local north up.")
    m = np.any(list(rough.values()), 0)
    e = np.load(T.ROUGH)
    target = plot.panel(np.where(e[::2, ::2] > 0, np.where(m[::2, ::2], 900.0, 100.0), -3000.0), BOX, "Rough map (target)", 1000)
    w, h = target.size
    sheet = Image.new("RGB", (2 * w + 10, 3 * h + 20), "white")
    for i, p in enumerate(panels + [target]):
        sheet.paste(p, (i % 2 * (w + 10), i // 2 * (h + 10)))
    sheet.save(OUT / f"{name}.png")


if __name__ == "__main__":
    main(float(sys.argv[1]) if len(sys.argv) > 1 else 250.0, sys.argv[2] if len(sys.argv) > 2 else "world",
         float(sys.argv[3]) if len(sys.argv) > 3 else PACE)
