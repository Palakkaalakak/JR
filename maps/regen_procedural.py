#!/usr/bin/env python3
"""Variant: keep the continents' outlines (taken from the defractured map) and
re-grow the land procedurally - ridged mountain belts, coastal plains, natural
coast crinkle. Sea floor is kept from the source."""
import numpy as np
from scipy import ndimage as ndi
import generate_world as G
src = np.load("V1_defractured_elevation.npy")
rng = np.random.default_rng(11)
h, w = src.shape
G.set_resolution(w)
mask = ndi.binary_opening(src > 0, structure=np.ones((2, 2)))
mask = ndi.binary_fill_holes(mask) | (src > 0)
d = ndi.distance_transform_edt(mask)
f1 = G.fbm((h, w), rng, octaves=6, base=90.0)
ridge = 1.0 - np.abs(G.fbm((h, w), rng, octaves=5, base=55.0) * 1.6)
ridge = np.clip(ridge, 0, 1) ** 2.2
belt = np.clip(G.fbm((h, w), rng, octaves=3, base=160.0) * 1.8 + 0.4, 0, 1)
inland = 1 - np.exp(-d / 16.0)
land = 60 + 1500 * inland * (0.35 + 0.9 * belt * ridge) + 380 * f1 * inland + 20 * d ** 0.5
land = ndi.gaussian_filter(land, 0.8)
z = np.where(mask, np.maximum(land, 25.0), src.clip(max=-25.0))
# coastal shelf: shallow gradient just off the coast, blended into source floor
dsea = ndi.distance_transform_edt(~mask)
shelf = -30 - 55 * np.minimum(dsea, 12)
z = np.where(mask, z, np.maximum(np.minimum(src, -30), shelf * np.exp(-dsea / 14) + src * (1 - np.exp(-dsea / 14))))
import defracture as D
z = D.crinkle(z, rng, amp_px=2.0, scale=18.0)
np.save("V2_procedural_elevation.npy", z)
G.render_colour(z).save("V2_procedural.png")
print("land frac", float((z > 0).mean()))
