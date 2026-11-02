#!/usr/bin/env python3
"""Remove the saltwater-fracture network from an elevation array, keeping the
continents' positions, the Corridor and the large seas, then crinkle the coasts.

Fracture footprint = (a) narrow water channels and (b) shallow crack lines on
land. Both are detected as local deficits and filled by normalised convolution
from the surrounding ground, so the underlying Earth relief is preserved."""
import numpy as np
from scipy import ndimage as ndi
import generate_world as G

def disk(r):
    y, x = np.ogrid[-r:r + 1, -r:r + 1]
    return x * x + y * y <= r * r

def wrap_pad(a, p):
    return np.pad(a, ((0, 0), (p, p)), mode="wrap")

def crack_mask(E, open_r=3, deficit=450.0, med=11):
    P = 14
    Ep = wrap_pad(E, P)
    water = Ep <= 0
    opened = ndi.binary_opening(water, structure=disk(open_r))
    narrow = water & ~opened                       # thin channels
    land = Ep > 0
    medf = ndi.median_filter(np.where(land, Ep, np.nan_to_num(Ep)), size=med, mode="nearest")
    shallow = land & (Ep < medf - deficit)         # crack troughs on land
    m = narrow | shallow
    m = ndi.binary_dilation(m, structure=disk(1))
    # never alter open ocean: keep only masked pixels that sit near land
    near_land = ndi.binary_dilation(land | narrow, structure=disk(3))
    m &= near_land
    return m[:, P:-P], narrow[:, P:-P]

def fill(E, m, iters=60, sigma=2.0):
    """Normalised-convolution inpainting of masked pixels from unmasked ones."""
    P = 14
    Ep, mp = wrap_pad(E, P), wrap_pad(m, P)
    known = ~mp
    val = np.where(known, Ep, 0.0)
    w = known.astype(float)
    num = ndi.gaussian_filter(val * w, sigma)
    den = ndi.gaussian_filter(w, sigma)
    est = np.where(den > 1e-4, num / np.maximum(den, 1e-4), Ep)
    out = np.where(known, Ep, est)
    # relax once more so seams fade rather than stair-step
    soft = ndi.gaussian_filter(out, 1.2)
    out = np.where(mp, soft, out)
    return out[:, P:-P]

def crinkle(E, rng, amp_px=1.6, scale=24.0):
    """Domain-warp the field so coasts stop following the cell geometry."""
    h, w = E.shape
    dx = G.fbm((h, w), rng, octaves=4, base=scale) * amp_px
    dy = G.fbm((h, w), rng, octaves=4, base=scale) * amp_px
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    return ndi.map_coordinates(E, [np.clip(yy + dy, 0, h - 1), (xx + dx) % w],
                               order=1, mode="nearest")

def run(src, seed=3):
    E = np.load(src)
    rng = np.random.default_rng(seed)
    m, narrow = crack_mask(E)
    F = fill(E, m)
    # land that was only ever crack-floor must become land: lift anything the
    # inpaint left under the sea where all four neighbours' land share is high
    land0 = ndi.binary_opening(E > 0, structure=disk(1))
    F = np.where(narrow & (F <= 0) & ndi.binary_closing(land0, structure=disk(4)), 120.0, F)
    F = crinkle(F, rng)
    return F, m
if __name__ == "__main__":
    import sys
    F, m = run("WORLD_sundered_shifted_elevation.npy")
    np.save("V1_defractured_elevation.npy", F)
    G.render_colour(F).save("V1_defractured.png")
    print("masked px", int(m.sum()))
