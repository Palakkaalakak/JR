#!/usr/bin/env python3
"""Variant: rerun the original Earth-derived pipeline with the crazing stage off."""
import numpy as np
import generate_world as G
import build_world as B
G.fracture_network = lambda z, rng, **kw: z
z = B.build(seed=44, w=2200, verbose=True, africa_mode="sunder")
np.save("V3_earth_elevation.npy", z)
G.render_colour(z).save("V3_earth.png")
