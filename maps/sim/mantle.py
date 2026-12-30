"""Mantle flow is starting data: a function (unit positions, time in Myr) -> m/yr.

A flow may return only the sideways part (n x 3), or (sideways, rise in metres
of dynamic topography).
"""
import numpy as np

import data as D
import mesh as M


def zero():
    return lambda p, t: np.zeros_like(p)


def rotation(pole, speed_cm_yr):
    """Rigid rotation of the whole sphere; speed is the value at 90 degrees from the pole."""
    w = np.asarray(pole, float)
    w = w / np.linalg.norm(w) * speed_cm_yr * 0.01
    return lambda p, t: np.cross(w, p)


def turn(p, pole, angle):
    """Rotate points about a unit pole (radians)."""
    c, s = np.cos(angle), np.sin(angle)
    return p * c + np.cross(pole, p) * s + np.outer(p @ pole, pole).reshape(p.shape) * (1 - c)


def cap(centre, pole, speed_cm_yr, core_km, edge_km, moving=True):
    """Rigid rotation inside a cap, fading smoothly to zero between core and edge.

    With moving=True the cap travels with its own flow.
    """
    pole = np.asarray(pole, float) / np.linalg.norm(pole)
    centre = D.unit(*centre)
    base = rotation(pole, speed_cm_yr)
    rate = speed_cm_yr * 0.01 / M.R * 1e6  # rad per Myr

    def flow(p, t):
        c = turn(centre, pole, rate * t) if moving else centre
        d = np.arccos(np.clip(p @ c, -1, 1)) * D.R_KM
        x = np.clip((edge_km - d) / (edge_km - core_km), 0, 1)
        return base(p, t) * (x * x * (3 - 2 * x))[:, None]
    return flow


def add(*flows):
    return lambda p, t: sum(f(p, t) for f in flows)
