"""Small map drawing with PIL for the check pictures (plain latitude/longitude)."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont

import data as D

STOPS = [(-6000, (20, 40, 90)), (-3000, (50, 100, 160)), (-1, (165, 205, 230)), (0, (90, 140, 80)),
         (500, (160, 180, 100)), (1500, (210, 190, 120)), (3000, (175, 115, 70)),
         (4500, (125, 70, 60)), (6000, (245, 245, 245))]


def font(size):
    try:
        return ImageFont.truetype("arial.ttf", size)
    except OSError:
        return ImageFont.load_default()


def grid_from_nodes(mesh, field, box, deg=0.25):
    """Node field on a lat/lon window box = (lon0, lon1, lat0, lat1)."""
    lon = np.arange(box[0] + deg / 2, box[1], deg)
    lat = np.arange(box[3] - deg / 2, box[2], -deg)
    q = D.unit(*np.meshgrid(lon, lat)).reshape(-1, 3)
    return mesh.interp(field, mesh.locate(q)).reshape(len(lat), len(lon))


def xy(lon, lat, box, size):
    return ((lon - box[0]) / (box[1] - box[0]) * size[0], (box[3] - lat) / (box[3] - box[2]) * size[1])


def coast(mask, colour, image):
    """Draw the edge of a boolean land mask."""
    m = np.asarray(Image.fromarray(mask.astype(np.uint8) * 255).resize(image.size)) > 127
    edge = np.zeros_like(m)
    edge[:-1] |= m[:-1] != m[1:]
    edge[:, :-1] |= m[:, :-1] != m[:, 1:]
    a = np.array(image)
    a[edge] = colour
    return Image.fromarray(a)


def real_land(box, deg=0.25):
    z = D.elevation(720)
    r, c = int((90 - box[3]) * 4), int((box[0] + 180) * 4)
    return z[r:r + int((box[3] - box[2]) * 4), c:c + int((box[1] - box[0]) * 4)] > 0


def panel(z, box, title, width=720, lines=()):
    """One labelled elevation map with its own coastline. lines: (list of (lon,lat), colour)."""
    size = (width, int(width * (box[3] - box[2]) / (box[1] - box[0])))
    h = np.stack([np.interp(z, [s[0] for s in STOPS], [s[1][i] for s in STOPS]) for i in range(3)], -1)
    im = Image.fromarray(h.astype(np.uint8)).resize(size, Image.BILINEAR)
    im = coast(z > 0, (0, 0, 0), im)
    draw = ImageDraw.Draw(im)
    for pts, colour in lines:
        draw.line([xy(a, b, box, size) for a, b in pts], fill=colour, width=3)
    for lon in range(int(np.ceil(box[0] / 20) * 20), int(box[1]), 20):
        draw.text((xy(lon, box[2], box, size)[0] + 2, size[1] - 16), f"{lon}E", (0, 0, 0), font(13))
    for lat in range(int(np.ceil(box[2] / 20) * 20), int(box[3]), 20):
        draw.text((2, xy(box[0], lat, box, size)[1] - 7), f"{lat}N", (0, 0, 0), font(13))
    out = Image.new("RGB", (size[0], size[1] + 30), "white")
    out.paste(im, (0, 30))
    ImageDraw.Draw(out).text((8, 6), title, (0, 0, 0), font(18))
    return out


def local(mesh, field, lon, lat, title, half_km=3000.0):
    """Undistorted (equal-area) view centred on a place, its local north up."""
    x, y = np.meshgrid(np.linspace(-1, 1, 600), np.linspace(1, -1, 600))
    r = np.hypot(x, y) * half_km / D.R_KM
    c = D.unit(lon, lat)
    e = np.cross([0, 0, 1.0], c)
    e /= np.linalg.norm(e)
    q = np.stack([x, y], -1) * (half_km / D.R_KM * np.sqrt(1 - r ** 2 / 4))[..., None]
    p = q @ np.stack([e, np.cross(c, e)]) + (1 - r ** 2 / 2)[..., None] * c
    return panel(mesh.interp(field, mesh.locate(p.reshape(-1, 3))).reshape(x.shape), (1, 2, 1, 2), title, 600)


def save(path, panels, note=""):
    w = sum(p.width for p in panels) + 8 * (len(panels) - 1)
    out = Image.new("RGB", (w, max(p.height for p in panels) + 60), "white")
    x = 0
    for p in panels:
        out.paste(p, (x, 0))
        x += p.width + 8
    draw = ImageDraw.Draw(out)
    x, y = 8, out.height - 52
    for i in range(3, len(STOPS)):
        draw.rectangle([x, y, x + 40, y + 14], fill=STOPS[i][1])
        draw.text((x, y + 16), f"{STOPS[i][0]} m", (0, 0, 0), font(12))
        x += 58
    draw.text((x + 10, y), "blue = sea; black line = coast of that map", (0, 0, 0), font(13))
    draw.text((8, out.height - 18), note, (0, 0, 0), font(13))
    path.parent.mkdir(exist_ok=True)
    out.save(path)
