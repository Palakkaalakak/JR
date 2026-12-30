"""Does the machinery behave? Rigid rotation, volume bookkeeping, no special places.

usage: python check_basics.py [rotation|volume|places|trench|still]   (no argument: all in parallel)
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
from crust import MYR, Crust, earth_markers

OUT = D.HERE / "out"


def rotation():
    """A mantle turning as one piece must carry the crust as one piece (weight switched off)."""
    mesh = M.Mesh(150.0)
    pole = D.unit(40, 35)
    res = {}
    for label, gravity in (("weight off", False), ("weight on", True)):
        k = earth_markers(mesh)
        h0 = k["h"].copy()
        c = Crust(mesh, k, mantle.rotation(pole, 5.0), gravity=gravity)
        total = np.zeros(len(mesh.t))
        t = [0.0]

        def each(c):
            total[:] += c.strain_rate(c.u)[0] * (c.t - t[0]) * MYR * 3.156e7
            t[0] = c.t
        c.run(30, each)
        src = ~np.isnan(c.k["src"][:, 0])
        want = mantle.turn(c.k["src"][src], pole, 0.05 / M.R * 30e6)
        miss = np.arccos(np.clip((c.k["pos"][src] * want).sum(1), -1, 1)) * D.R_KM
        cont = c.k["cont"][src]
        res[label] = dict(moved_km=0.05 * 30e6 / 1e3, miss_rms_km=float(np.sqrt((miss ** 2).mean())),
                          miss_max_km=float(miss.max()), strain_mean=float(total.mean()),
                          strain_max=float(total.max()),
                          markers_lost_pct=float((1 - src.sum() / len(h0)) * 100),
                          new_markers=int((~src).sum()),
                          thickness_change_rms_pct=float(np.sqrt(np.mean(
                              (c.k["h"][src][cont] / c.k["h0"][src][cont] - 1) ** 2)) * 100))
    return res


def volume():
    """Push two regions apart and together; count the continental volume."""
    mesh = M.Mesh(150.0)
    flow = mantle.add(mantle.cap((20, 10), D.unit(110, 0), 5, 1500, 3000),
                      mantle.cap((85, 45), D.unit(175, 0), 5, 1500, 3000))
    c = Crust(mesh, earth_markers(mesh), flow)
    v0 = c.cont_volume()
    series = [(0.0, 0.0, 0.0)]
    c.run(30, lambda c: series.append((c.t, (c.cont_volume() + c.broken) / v0 - 1, c.broken / v0)))
    # How well do the markers' own areas tile the mesh? (1 = exactly)
    cover = c.m.deposit(c.k["area"], c.where) / mesh.area
    f = c.fields()
    on_mesh = (f["H"] * f["fc"] * mesh.area).sum() / c.cont_volume()
    return dict(change_incl_broken_pct=series[-1][1] * 100, broken_pct=series[-1][2] * 100,
                cover_percentiles_1_50_99=np.percentile(cover, [1, 50, 99]).tolist(),
                mesh_volume_over_marker_volume=float(on_mesh), series=series)


def places():
    """The same push on a uniform sheet at the poles, at 180 degrees and elsewhere."""
    mesh = M.Mesh(150.0)
    res = {}
    for name, (lon, lat) in (("0E 0N", (0, 0)), ("north pole", (0, 90)), ("180E 0N", (180, 0)),
                             ("south pole", (0, -90)), ("60E 45N", (60, 45))):
        k = earth_markers(mesh)
        n = len(k["h"])
        k.update(h=np.full(n, 35e3), h0=np.full(n, 35e3), z0=np.full(n, 300.0),
                 s0=np.full(n, -0.3), cont=np.ones(n, bool), age=np.zeros(n))
        c = D.unit(lon, lat)
        axis = np.cross(c, [0.3, 0.5, 0.8])
        c_ll = (lon, lat)
        sheet = Crust(mesh, k, mantle.cap(c_ll, axis, 5, 1000, 2500, moving=False))
        sheet.run(10)
        f = sheet.fields()
        res[name] = dict(max_crust_km=float(np.percentile(f["H"], 99.8) / 1e3),
                         min_crust_km=float(np.percentile(f["H"], 0.2) / 1e3),
                         max_speed_cm_yr=float(np.linalg.norm(mesh.vectors(sheet.u), axis=1).max()
                                               * 3.156e7 * 100))
    return res


def trench():
    """An ocean plate against a continent: the sea floor must go down at the margin, the gap
    close, and the continent stay nearly undeformed until the two meet."""
    mesh = M.Mesh(150.0)
    k = earth_markers(mesh)
    n = len(k["h"])
    lon = np.degrees(np.arctan2(k["pos"][:, 1], k["pos"][:, 0]))
    lat = np.degrees(np.arcsin(k["pos"][:, 2]))
    a = (lon > 60) & (lon < 110) & (lat > 20) & (lat < 50)
    b = (lon > 70) & (lon < 100) & (lat > -35) & (lat < -10)
    cont = a | b
    k.update(cont=cont, h=np.where(cont, 35e3, 7e3), h0=np.where(cont, 35e3, 7e3),
             z0=np.where(cont, 300.0, -5300.0), s0=np.where(cont, -0.3, -0.2),
             age=np.where(cont, 0.0, 80.0), tag=np.where(a, 2.0, np.where(b, 1.0, 0.0)))
    band = ~cont & (lon > 60) & (lon < 110) & (lat > 17.5) & (lat <= 20)
    k["slab"][band] = k["weak"][band] = 1
    cap = mantle.cap((85, -22), D.unit(-5, 0), 8.0, 2000, 3000)

    def flow(p, t):  # the current ends at the trench
        x = np.clip((20 - np.degrees(np.arcsin(p[:, 2]))) / 3 + 0.5, 0, 1)
        return cap(p, t) * (x * x * (3 - 2 * x))[:, None]

    c = Crust(mesh, k, flow)
    contact = [None]

    def strain_of_a(c):
        own = c.k["tag"] == 2
        return float(np.sqrt(np.average((c.k["h"][own] / 35e3 - 1) ** 2, weights=c.k["area"][own])) * 100)

    def gap(c):
        A, B = (c.k["pos"][(c.k["tag"] == t) & c.k["cont"]] for t in (2, 1))
        return float(cKDTree(A).query(B)[0].min() * D.R_KM)

    start = gap(c)

    def each(c):
        if contact[0] is None and gap(c) < 500:
            contact[0] = dict(myr=c.t, continent_thickness_rms_pct=strain_of_a(c))
    c.run(60, each)
    sea_lat = np.degrees(np.arcsin(mesh.p[:, 2]))
    near = np.abs(sea_lat - 20) < 5
    return dict(gap_start_km=start, gap_end_km=gap(c), at_contact=contact[0],
                consumed_within_550km_of_margin_pct=float(c.subducted[near].sum() / c.subducted.sum() * 100),
                continent_thickness_rms_end_pct=strain_of_a(c))


def still():
    """The present-day Earth with no current for 50 Myr: mountains must not collapse."""
    mesh = M.Mesh(150.0)
    c = Crust(mesh, earth_markers(mesh), mantle.zero())

    def stats():
        z, f = c.node_elevation(), c.fields()
        return dict(area_above_3000m_mkm2=float(mesh.area[z > 3000].sum() / 1e12),
                    max_crust_km=float(f["H"][f["fc"] > 0.5].max() / 1e3))
    before = stats()
    c.run(50)
    k = c.k
    own = ~np.isnan(k["src"][:, 0]) & k["cont"]
    r, w = k["h"][own] / k["h0"][own] - 1, (k["area"] * k["h"] / k["h0"])[own]
    high = k["h0"][own] > 45e3
    return dict(thickness_change_rms_pct=float(np.sqrt(np.average(r ** 2, weights=w)) * 100),
                mean_change_where_over_45km_pct=float(np.average(r[high], weights=w[high]) * 100),
                before=before, after=stats())


def picture(res):
    im = Image.new("RGB", (1100, 780), "white")
    d = ImageDraw.Draw(im)
    y = 14

    def line(text, size=15):
        nonlocal y
        d.text((20, y), text, (0, 0, 0), plot.font(size))
        y += size + 8

    line("1. Rigid rotation, 30 Myr, 1500 km of travel", 20)
    for k, v in res["rotation"].items():
        line(f"{k}: position miss rms {v['miss_rms_km']:.1f} km (max {v['miss_max_km']:.0f}), "
             f"mean strain {v['strain_mean']:.4f}, thickness change rms {v['thickness_change_rms_pct']:.2f}%")
    v = res["volume"]
    line("2. Continental volume under push (kept + broken into sea floor) - change in %", 20)
    line(f"final {v['change_incl_broken_pct']:.4f}%, broken {v['broken_pct']:.3f}%, mesh/marker volume "
         f"{v['mesh_volume_over_marker_volume']:.3f}, marker coverage 1/50/99%: "
         + " ".join(f"{a:.2f}" for a in v["cover_percentiles_1_50_99"]))
    s = np.array(v["series"])
    x0, y0, w, h = 80, y + 20, 500, 140
    d.rectangle([x0, y0, x0 + w, y0 + h], outline=(0, 0, 0))
    for col, i, colour in (("change (limit +-1%)", 1, (0, 90, 200)), ("broken", 2, (200, 60, 0))):
        d.line([(x0 + t / 30 * w, y0 + h / 2 - a * 100 * h / 2) for t, a in zip(s[:, 0], s[:, i])],
               fill=colour, width=3)
        d.text((x0 + w + 12, y0 + 20 * i), col, colour, plot.font(14))
    d.text((x0 - 50, y0 - 6), "+1%", (0, 0, 0), plot.font(13))
    d.text((x0 - 50, y0 + h - 8), "-1%", (0, 0, 0), plot.font(13))
    d.text((x0, y0 + h + 4), "0 to 30 Myr", (0, 0, 0), plot.font(13))
    y = y0 + h + 34
    line("3. The same push at different places (uniform sheet, 10 Myr)", 20)
    for k, v in res["places"].items():
        line(f"{k:11s}: crust {v['min_crust_km']:.2f} to {v['max_crust_km']:.2f} km, "
             f"fastest {v['max_speed_cm_yr']:.2f} cm/yr")
    line("4. Ocean plate against a continent, 60 Myr", 20)
    v = res["trench"]
    at = v["at_contact"] or dict(myr=float("nan"), continent_thickness_rms_pct=float("nan"))
    line(f"gap {v['gap_start_km']:.0f} -> {v['gap_end_km']:.0f} km, 500 km left at {at['myr']:.0f} Myr; "
         f"{v['consumed_within_550km_of_margin_pct']:.0f}% of sea floor consumed within 550 km of the margin")
    line(f"continent thickness change rms: {at['continent_thickness_rms_pct']:.2f}% with 500 km left, "
         f"{v['continent_thickness_rms_end_pct']:.2f}% at the end")
    line("5. Present-day Earth, no current, 50 Myr (limit: under 10% rms)", 20)
    v = res["still"]
    line(f"continent thickness change rms {v['thickness_change_rms_pct']:.1f}%, where over 45 km mean "
         f"{v['mean_change_where_over_45km_pct']:.1f}%; area above 3000 m "
         f"{v['before']['area_above_3000m_mkm2']:.1f} -> {v['after']['area_above_3000m_mkm2']:.1f} million km2")
    OUT.mkdir(exist_ok=True)
    im.save(OUT / "check_basics.png")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        t = time.time()
        r = globals()[sys.argv[1]]()
        (OUT / f"basics_{sys.argv[1]}.json").write_text(json.dumps(r))
        print(sys.argv[1], round(time.time() - t), "s")
    else:
        names = ("rotation", "volume", "places", "trench", "still")
        jobs = [subprocess.Popen([sys.executable, __file__, n]) for n in names]
        assert not any(j.wait() for j in jobs)
        res = {n: json.loads((OUT / f"basics_{n}.json").read_text()) for n in names}
        print(json.dumps({n: {k: v for k, v in r.items() if k != "series"} for n, r in res.items()},
                         indent=1))
        picture(res)
