"""Draw the strength map and test where each continent would tear.

The test: pull two ancient cores apart and find the cheapest line that
separates them (a minimum cut through the strength grid). Nothing tells it
which known rift to follow. This is a check of the data, not the simulation.
"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import breadth_first_order, maximum_flow

import data as D
import weakness as W

ASIA = ("Asia", "India and Middle East", "Southeast Asia")
# continent regions, name of the pull, core A, core B (matched on province group or name)
PULLS = [
    (("Africa",), "West Africa | Congo", ["West African Craton"], ["Congo Craton"]),
    (("Africa",), "Sahara | Congo", ["Sahara Metacraton"], ["Congo Craton"]),
    (("Africa",), "West Africa + Sahara | Congo", ["West African Craton", "Sahara Metacraton"], ["Congo Craton"]),
    (("Africa",), "West Africa | Sahara", ["West African Craton"], ["Sahara Metacraton"]),
    (("Africa",), "Congo | Kalahari", ["Congo Craton"], ["Kalahari Craton"]),
    (ASIA, "Siberia | North China", ["Siberian Craton"], ["North China Craton"]),
    (ASIA, "North | South China", ["North China Craton"], ["South China Craton"]),
    (ASIA, "India | South China", ["Dharwar Craton"], ["South China Craton"]),
    (("Europe",) + ASIA, "Baltic | Siberia", ["Baltic Shield"], ["Siberian Craton"]),
    (("North America",), "Superior | Colorado", ["Superior Craton"], ["Colorado Plateau"]),
    (("North America",), "Superior | Slave", ["Superior Craton"], ["Slave Craton"]),
    (("South America",), "Amazon | Sao Francisco", ["Brazil Shield"], ["Saõ Francisco Craton"]),
    (("Australia",), "West | North", ["West Australian Craton"], ["North Australian Craton"]),
    (("Australia",), "West | South", ["West Australian Craton"], ["South Australian Craton"]),
    (("Antarctica",), "Mawson | Ruker", ["Mawson Craton"], ["Ruker Craton"]),
]


def cut(s, idx, recs, land, regions, a, b):
    """Returns (cells torn, share of land on side A), or None if a core is missing."""
    h = s.shape[0]
    lat, _ = D.grid(h)
    region = np.array([r["continent"] in regions for r in recs] + [False])[idx] & land
    lab, _ = ndimage.label(region)
    region = lab == np.argmax(np.bincount(lab[lab > 0]))  # the mainland only

    def core(names):
        ok = [r["prov_type"] in ("craton", "shield") and
              (r["prov_group"] in names or r["prov_name"] in names) for r in recs]
        return np.array(ok + [False])[idx] & region

    A, B = core(a), core(b)
    if not A.any() or not B.any():
        return None
    node = np.full(s.shape, -1)
    n = region.sum()
    node[region] = np.arange(n)
    # Eight neighbours with Boykov-Kolmogorov weights, so that the cost of a
    # line depends on its length and not on its direction on the grid.
    dy = 180 / h * 111.2
    dx = dy * np.cos(np.radians(lat))[:, None]
    theta = np.arctan2(dy, dx)
    diag = np.hypot(dx, dy)
    rows, cols, caps = [], [], []
    for sy, sx, length, dphi in ((0, 1, dx, theta), (1, 0, dy, np.pi / 2 - theta),
                                 (1, 1, diag, np.pi / 4), (1, -1, diag, np.pi / 4)):
        nb = np.roll(node, (-sy, -sx), (0, 1))
        ok = (node >= 0) & (nb >= 0)
        if sy:
            ok[-1] = False
        c = dx * dy * dphi / (2 * length) * 10 ** ((s + np.roll(s, (-sy, -sx), (0, 1))) / 2)
        rows.append(node[ok]); cols.append(nb[ok]); caps.append(np.broadcast_to(c, s.shape)[ok] * 100)
    big = 10 ** 8
    r = np.concatenate(rows); c = np.concatenate(cols); k = np.concatenate(caps)
    na, nb_ = node[A], node[B]
    R = np.concatenate([r, c, np.full(na.size, n), nb_])
    C = np.concatenate([c, r, na, np.full(nb_.size, n + 1)])
    K = np.concatenate([k, k, np.full(na.size + nb_.size, big)]).astype(np.int32)
    g = coo_matrix((K, (R, C)), shape=(n + 2, n + 2)).tocsr()
    flow = maximum_flow(g, n, n + 1).flow
    left = (g - flow)
    left.data[left.data <= 0] = 0
    left.eliminate_zeros()
    reach = np.zeros(n + 2, bool)
    reach[breadth_first_order(left, n, return_predecessors=False)] = True
    side = np.zeros(s.shape, bool)
    side[region] = reach[:n]
    other = region & ~side
    line = side & ndimage.binary_dilation(other)
    w = np.cos(np.radians(lat))[:, None]
    return line, (side * w).sum() / (region * w).sum()


RAMP = np.array([(150, 20, 20), (214, 72, 36), (240, 150, 60), (247, 214, 120),
                 (196, 214, 170), (110, 160, 160), (52, 92, 120)], float)


def colour(s):
    t = np.clip((s + 1.5) / 1.5, 0, 1) * (len(RAMP) - 1)
    i = np.minimum(t.astype(int), len(RAMP) - 2)
    return RAMP[i] + (RAMP[i + 1] - RAMP[i]) * (t - i)[..., None]


def legend(im):
    out = Image.new("RGB", (im.width, im.height + 70), "white")
    out.paste(im)
    d, f = ImageDraw.Draw(out), ImageFont.truetype("arial.ttf", 26)
    y = im.height + 20
    d.text((30, y), "Weak", fill="black", font=f)
    bar = colour(np.linspace(-1.6, 0, 500))[None].repeat(30, 0).astype(np.uint8)
    out.paste(Image.fromarray(bar), (110, y))
    d.text((625, y), "Strong (ancient cores)", fill="black", font=f)
    d.line((1010, y + 15, 1090, y + 15), fill="black", width=6)
    d.text((1105, y), "Easiest break between two cores. Land in full colour, sea floor pale.", fill="black", font=f)
    return out


def main(out):
    s, idx, recs = W.build()
    np.save(D.DATA / "strength.npy", s.astype(np.float32))
    z = D.elevation(W.H)
    land = z > 0

    k = 3
    rgb = np.kron(colour(s), np.ones((k, k, 1)))
    zf = np.kron(z, np.ones((k, k)))
    zf = ndimage.gaussian_filter(zf, k / 2)
    sea = zf <= 0
    rgb[sea] = rgb[sea] * 0.35 + np.array([225, 230, 235]) * 0.65
    rgb[sea & ndimage.binary_dilation(~sea, iterations=2)] = 40

    c = slice(None, None, 2)                       # cuts on a 0.5 degree grid
    results = []
    with ProcessPoolExecutor(8) as pool:
        jobs = [pool.submit(cut, s[c, c], idx[c, c], recs, land[c, c], regions, a, b)
                for regions, _, a, b in PULLS]
        cuts = [j.result() for j in jobs]
    for (regions, name, a, b), got in zip(PULLS, cuts):
        if got is None:
            print(f"{name}: core not found")
            continue
        line, share = got
        ys, xs = np.where(line)
        results.append((name, share, ys, xs))
        print(f"{'/'.join(regions)[:14]:14} {name:30} {share:5.0%} / {1 - share:4.0%}")
    im = Image.fromarray(rgb.astype(np.uint8))
    im.save(Path(out) / "strength.png")
    d = ImageDraw.Draw(im)
    for _, _, ys, xs in results:
        for y, x in zip(ys, xs):
            d.ellipse((x * 2 * k - 1, y * 2 * k - 1, x * 2 * k + 6, y * 2 * k + 6), fill=(20, 20, 20))
    legend(im.resize((2160, 1080), Image.LANCZOS)).save(Path(out) / "breaks.png")
    return results


if __name__ == "__main__":
    main(sys.argv[1])
