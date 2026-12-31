"""Load the real Earth. All grids are lat/lon, row 0 at the north pole, column 0 at 180 W."""
import json
import struct
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

DATA = Path(r"C:/Users/ingap/Downloads/JR_map_data")
HERE = Path(__file__).parent
R_KM = 6371.0


def grid(h):
    """Cell-centre latitudes and longitudes of an h x 2h grid."""
    lat = 90 - (np.arange(h) + 0.5) * 180 / h
    lon = -180 + (np.arange(2 * h) + 0.5) * 180 / h
    return lat, lon


def unit(lon, lat):
    lon, lat = np.radians(lon), np.radians(lat)
    return np.stack([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)], -1)


def elevation(h):
    """ETOPO 2022 averaged down to h rows. h must divide 10800."""
    cache = DATA / f"etopo_{h}.npy"
    if cache.exists():
        return np.load(cache)
    Image.MAX_IMAGE_PIXELS = None
    f = 10800 // h
    assert f * h == 10800
    im = np.asarray(Image.open(DATA / "etopo_surface.tif"), dtype=np.float32)
    assert im.shape == (10800, 21600), im.shape
    z = im.reshape(h, f, 2 * h, f).mean((1, 3))
    np.save(cache, z)
    return z


def crust_thickness():
    """CRUST1.0 solid crust in km (Moho to base of water and ice), 180 x 360."""
    b = np.loadtxt(DATA / "crust1/crust1.bnds")
    return (b[:, 2] - b[:, 8]).reshape(180, 360)


def provinces(h):
    """Rasterise the geological provinces. Returns (index grid, list of records); -1 = none."""
    raw = (DATA / "gprv.dbf").read_bytes()
    n, head, size = struct.unpack("<IHH", raw[4:12])
    fields, o = [], 32
    while raw[o] != 13:
        fields.append((raw[o:o + 11].split(b"\0")[0].decode(), raw[o + 16]))
        o += 32
    recs = []
    for i in range(n):
        q, d = head + i * size + 1, {}
        for name, width in fields:
            d[name] = raw[q:q + width].decode("utf8", "replace").strip()
            q += width
        recs.append(d)

    shp, o, shapes = (DATA / "gprv.shp").read_bytes(), 100, []
    while o < len(shp):
        words = struct.unpack(">i", shp[o + 4:o + 8])[0]
        body = shp[o + 8:o + 8 + 2 * words]
        rings = []
        if struct.unpack("<i", body[:4])[0] in (5, 15, 25):
            nparts, npts = struct.unpack("<ii", body[36:44])
            starts = list(struct.unpack(f"<{nparts}i", body[44:44 + 4 * nparts])) + [npts]
            xy = np.frombuffer(body, "<f8", 2 * npts, 44 + 4 * nparts).reshape(-1, 2)
            rings = [xy[a:b] for a, b in zip(starts, starts[1:])]
        shapes.append(rings)
        o += 8 + 2 * words
    assert len(shapes) == n

    im = Image.new("I", (2 * h, h), 0)
    draw = ImageDraw.Draw(im)
    s = h / 180

    def area(rings):
        return sum(abs(np.sum(r[:-1, 0] * r[1:, 1] - r[1:, 0] * r[:-1, 1])) for r in rings)

    # Large provinces first, so that enclosed smaller ones are drawn on top.
    for i in sorted(range(n), key=lambda i: -area(shapes[i])):
        for r in shapes[i]:
            draw.polygon([((x + 180) * s, (90 - y) * s) for x, y in r], fill=i + 1)
    return np.asarray(im) - 1, recs


def plate_steps():
    """PB2002 boundary steps: list of (class, lon0, lat0, lon1, lat1)."""
    j = json.loads((DATA / "PB2002_steps.json").read_text())
    return [(p["STEPCLASS"], p["STARTLONG"], p["STARTLAT"], p["FINALLONG"], p["FINALLAT"])
            for p in (f["properties"] for f in j["features"])]


def traced_lines():
    return json.loads((HERE / "traced_weak_lines.json").read_text(encoding="utf-8"))["lines"]


def hand_noise():
    return json.loads((HERE / "hand_changes.json").read_text(encoding="utf-8"))["noise"]


def hand_firm():
    return json.loads((HERE / "hand_changes.json").read_text(encoding="utf-8"))["firm"]


def hand_changes():
    return json.loads((HERE / "hand_changes.json").read_text(encoding="utf-8"))["changes"]
