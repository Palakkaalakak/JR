"""Pull western and eastern Africa apart and see where it gives way. No pass limit."""
import time

import numpy as np
from PIL import ImageDraw
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree

import data as D
import mantle
import mesh as M
import plot
from crust import Crust, Params, earth_markers

OUT = D.HERE / "out"
WEST, EAST = (3, 5), (47, -5)     # cap centres (starting data)
SPEED, MYR, CORE, EDGE = 5.0, 4.5, 2000.0, 3300.0
# Uneven extra push on the east: a clockwise swing about the southern tip, slow in the south, fast in the north.
HINGE, SWING_CENTRE, SWING, SWING_CORE, SWING_EDGE = (24, -34), (52, 10), 20.0, 3300.0, 3800.0
SPACING = 75.0                          # node spacing, km
STRENGTH = "strength_start.npy"         # with the hand changes; strength.npy is the real Earth
BOX = (-30, 65, -42, 42)
LINES = {   # the hand-made line, then real rifts from out/breaks.png and the traced lines
    "chosen line": [tuple(p) for p in D.hand_changes()[0]["pts"]],
    "central belt": [(9, 5), (11, 7), (18, 9), (26, 12), (30, 6), (36, 5), (42, 12)],
    "West African rift": [(6.5, 4.5), (10.5, 18.5), (17.5, 28.5), (18.5, 31)],
    "East African Rift": [(41, 12), (36, 5), (30, -3), (30.5, -9), (35, -15), (35, -20)],
}


def pull(centre, east, speed=SPEED):
    """Cap moving due east (+1) or west (-1)."""
    c = D.unit(*centre)
    heading = np.cross([0, 0, 1.0], c)
    heading *= east / np.linalg.norm(heading)
    return mantle.cap(centre, np.cross(c, heading), speed, CORE, EDGE)


def distance_km(p, line):
    pts = np.concatenate([D.unit(*np.array(a, float)) + (D.unit(*np.array(b, float)) - D.unit(*np.array(a, float)))
                          * np.linspace(0, 1, 100)[:, None] for a, b in zip(line, line[1:])])
    pts /= np.linalg.norm(pts, axis=1, keepdims=True)
    return np.arccos(np.clip((p @ pts.T).max(1), -1, 1)) * D.R_KM


def lonlat(p):
    return (np.degrees(np.arctan2(p[:, 1], p[:, 0])), np.degrees(np.arcsin(np.clip(p[:, 2], -1, 1))))


def gaps(c, k, ours):
    """Is African dry land still one piece, and how wide is the sea between the two big pieces?"""
    land = ours & k["cont"] & (c.marker_elevation() > 0)
    pos, old = k["pos"][land], k["src"][land]
    pairs = cKDTree(pos).query_pairs(150 / D.R_KM, output_type="ndarray")
    part = connected_components(coo_matrix((np.ones(len(pairs)), pairs.T), (len(pos),) * 2), directed=False)[1]
    a, b = (part[np.argmax(old @ D.unit(*at))] for at in ((0, 20), (35, 0)))
    if a == b:
        print("west and east Africa still joined by African dry land: yes")
        return
    west, east = pos[part == a], pos[part == b]
    print(f"west and east Africa joined: NO, a seaway crosses. pieces {len(west)}/{len(east)} markers")
    for side, name in ((west, "west"), (east, "east")):
        x = old[part == (a if side is west else b)]
        u, _, vt = np.linalg.svd(x.T @ side)
        q = u @ np.diag([1, 1, np.sign(np.linalg.det(u @ vt))]) @ vt      # best rigid move, side = x @ q
        c0 = x.mean(0) / np.linalg.norm(x.mean(0))
        c1, n0 = c0 @ q, (np.array([0, 0, 1.0]) - c0[2] * c0) @ q
        print(f"  {name} piece tilt {np.degrees(np.arctan2(n0 @ np.cross([0, 0, 1.0], c1), n0[2])):.1f} degrees "
              f"(+ = top leans east), misfit {np.sqrt(((side - x @ q) ** 2).sum(1).mean()) * D.R_KM:.0f} km")
    tree = cKDTree(east)
    lat = lonlat(west)[1]
    widths = {}
    for y in range(-30, 31, 5):
        band = west[np.abs(lat - y) < 2]
        if len(band):
            chord = tree.query(band)[0].min()
            widths[y] = 2 * np.arcsin(min(chord / 2, 1)) * D.R_KM
    print("  gap km by latitude:", " ".join(f"{y}:{w:.0f}" for y, w in widths.items()))
    print(f"  median gap 15S-35S {np.median([w for y, w in widths.items() if -35 <= y <= -15] or [0]):.0f} km, "
          f"all latitudes {np.median(list(widths.values())):.0f} km")


def main(speed=SPEED, myr=MYR, swing=SWING, spacing=SPACING, name="check_tear.png", **params):
    t0 = time.time()
    mesh = M.Mesh(spacing)
    c = Crust(mesh, earth_markers(mesh, strength=STRENGTH),
              mantle.add(pull(WEST, -1, speed), pull(EAST, 1, speed),
                         mantle.cap(SWING_CENTRE, -D.unit(*HINGE), swing, SWING_CORE, SWING_EDGE)),
              Params(**params))
    c.run(myr)
    k = c.k
    src = k["src"]
    africa = ~np.isnan(src[:, 0])
    lon, lat = lonlat(src[africa])
    africa[africa] = (lon > -18) & (lon < 52) & (lat > -35) & (lat < 37) & ~((lon > 35) & (lat > 14))
    was_cont = africa & (k["h0"] > 10e3)
    ratio = k["h"] / k["h0"]
    broke = was_cont & ~k["cont"]
    thin = was_cont & k["cont"] & (ratio < 0.7)
    print(f"Africa continental markers {was_cont.sum()}: broken {broke.sum()}, thinned below 70% {thin.sum()}")
    sunk = was_cont & k["cont"] & (c.marker_elevation() < 0)
    print(f"  area of surviving African continent {k['area'][was_cont & k['cont']].sum() / (k['area'][was_cont].sum()):.2f}x "
          f"of its own start-size markers, below the sea {100 * sunk.sum() / was_cont.sum():.0f}%")
    gaps(c, k, was_cont)
    hit = broke | thin
    if hit.any():
        d = np.stack([distance_km(src[hit], v) for v in LINES.values()], 1)
        for i, label in enumerate(LINES):
            print(f"  torn ground within 300 km of {label}: {100 * np.mean(d[:, i] < 300):.0f}%")
        print(f"  near none of them: {100 * np.mean(d.min(1) >= 300):.0f}%")
    everywhere = np.stack([distance_km(src[was_cont], v) for v in LINES.values()], 1)
    print("  (share of all African ground within 300 km:",
          ", ".join(f"{n} {100 * np.mean(everywhere[:, i] < 300):.0f}%" for i, n in enumerate(LINES)) + ")")

    # Picture at source positions, so the lines and the damage share one frame.
    size_w = 640
    z = D.elevation(720)
    q = D.unit(*np.meshgrid(np.arange(BOX[0], BOX[1], 0.25) + 0.125, np.arange(BOX[3], BOX[2], -0.25) - 0.125))
    r, col = int((90 - BOX[3]) * 4), int((BOX[0] + 180) * 4)
    zbox = z[r:r + q.shape[0], col:col + q.shape[1]]
    left = plot.panel(np.where(zbox > 0, 300.0, -2000.0), BOX, "Damage, drawn on the old map", size_w,
                      [(LINES["chosen line"], (0, 0, 0)), (LINES["central belt"], (90, 90, 90)), (LINES["West African rift"], (120, 120, 120)),
                       (LINES["East African Rift"], (90, 0, 140))])
    draw = ImageDraw.Draw(left)
    for mask, colour in ((was_cont & (ratio < 0.85) & k["cont"], (255, 190, 0)), (thin, (255, 110, 0)),
                         (broke, (220, 0, 0))):
        x, y = plot.xy(*lonlat(src[mask]), BOX, (left.width, left.height - 30))
        for a, b in zip(x, y):
            draw.ellipse([a - 2, b + 28, a + 2, b + 32], fill=colour)
    after = plot.panel(plot.grid_from_nodes(mesh, c.node_elevation(), BOX), BOX,
                       f"Simulated surface after {myr:g} Myr", size_w)
    OUT.mkdir(exist_ok=True)
    plot.save(OUT / name, [left, after],
              "Yellow/orange/red dots: thinned below 85% / 70% / broken.  Black: chosen line; greys: central belt and West "
              "African rift; purple: East African Rift.")
    print(f"{time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
