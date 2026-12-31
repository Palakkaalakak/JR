"""The whole world at once: today's Earth, every continent carried by its own mantle current.

Usage: python world.py [node spacing km] [name]. The currents are starting data: broad patches that
follow fixed paths and a fixed timetable (targets.json, TIMES). They never look at where the land is.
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
FULL, FADE = 600.0, 1600.0                        # km beyond the land: current at full strength, current gone
TIMES = {"West Africa": (12, 58), "East Africa": (10, 56), "Asia": (0, 45), "Australia": (0, 46),
         "North America": (0, 45), "South America": (0, 40)}      # start and end; Australia clears the way first
BOX = (-180, 180, -90, 90)


def currents(markers):
    goal = json.loads((D.HERE / "targets.json").read_text(encoding="utf-8"))
    lat, lon = np.degrees(np.arcsin(np.clip(markers["src"][:, 2], -1, 1))), np.degrees(np.arctan2(*markers["src"].T[[1, 0]]))
    own = np.where(markers["cont"] & (markers["z0"] > -200), T.owner(lon, lat), -1)
    plates = [(cKDTree(markers["src"][own == i]), np.array(goal[n]["rotvec"]), *TIMES[n]) for i, n in enumerate(T.NAMES)]

    def flow(p, t):
        total, weight = np.zeros_like(p), np.zeros(len(p))
        for tree, v, t0, t1 in plates:
            x = np.clip((t - t0) / (t1 - t0), 0, 1)
            if x in (0, 1) and not (x == 0 and t == t0):
                continue
            done, rate = x - np.sin(2 * np.pi * x) / (2 * np.pi), (1 - np.cos(2 * np.pi * x)) / (t1 - t0)
            d = 2 * np.arcsin(np.clip(tree.query(p @ T.rot(v * done))[0] / 2, 0, 1)) * D.R_KM
            w = np.clip((FADE - d) / (FADE - FULL), 0, 1)
            w = w * w * (3 - 2 * w)
            total += w[:, None] * np.cross(v * rate, p) * M.R / 1e6         # m/yr
            weight += w
        return total / np.maximum(weight, 1)[:, None]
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


def main(spacing=250.0, name="world"):
    t0 = time.time()
    mesh = M.Mesh(spacing)
    k = earth_markers(mesh, strength="strength_start.npy")
    flow, own = currents(k)
    k["own"] = own
    c = Crust(mesh, k, flow, Params())
    z = c.marker_elevation()
    c.start_land = [k["area"][(own == i) & k["cont"] & (z > 0)].sum() / 1e12 for i in range(len(T.NAMES))]
    rough = T.rough_masks()
    panels = []
    for stop in (0, 15, 30, 45, END + 2):
        if stop:
            c.run(stop)
        print(f"t = {c.t:.0f} Myr, {time.time() - t0:.0f} s", flush=True)
        report(c, own, rough)
        panels.append(plot.panel(plot.grid_from_nodes(mesh, c.node_elevation(), BOX), BOX, f"After {c.t:.0f} million model years", 1000))
        plot.save(OUT / f"{name}_{stop:.0f}.png", [panels[-1]])
        np.savez_compressed(OUT / f"{name}_last.npz", **c.k)
    m = np.any(list(rough.values()), 0)
    e = np.load(T.ROUGH)
    target = plot.panel(np.where(e[::2, ::2] > 0, np.where(m[::2, ::2], 900.0, 100.0), -3000.0), BOX, "Rough map (target)", 1000)
    w, h = target.size
    sheet = Image.new("RGB", (2 * w + 10, 3 * h + 20), "white")
    for i, p in enumerate(panels + [target]):
        sheet.paste(p, (i % 2 * (w + 10), i // 2 * (h + 10)))
    sheet.save(OUT / f"{name}.png")


if __name__ == "__main__":
    main(float(sys.argv[1]) if len(sys.argv) > 1 else 250.0, sys.argv[2] if len(sys.argv) > 2 else "world")
