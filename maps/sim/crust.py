"""The crust: markers that carry it, and the one set of laws that moves it.

Thin viscous sheet (England & McKenzie 1982) on the sphere. Balance per node:
internal stress + drag against the mantle + weight of high ground = 0.
"""
from dataclasses import dataclass

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import LinearOperator, cg, splu

import data as D
import mesh as M

G = 9.81
RHO_C, RHO_M, RHO_W = 2800.0, 3300.0, 1030.0
AIRY = 1 - RHO_C / RHO_M                        # m of height per m of crust
SEA = (RHO_M - RHO_W) / RHO_M                   # water load: depths stretch by 1/SEA
GPE = 0.5 * G * RHO_C * AIRY                    # N/m per m^2 of thickness
MYR = 1e6                                       # years
YEAR = 3.156e7                                  # s


@dataclass
class Params:
    """One set for the whole globe. Where each number comes from: see the report/log."""
    B0: float = 1e28          # depth-integrated viscosity at E0, strength 0 (Pa s m)
    n: float = 3.0            # power law
    E0: float = 1e-15         # 1/s
    B_floor: float = 1e25
    B_cap: float = 1e29
    C: float = 5e15           # basal drag (Pa s/m)
    weak_strain: float = 0.5  # strain that weakens fully
    weak_to: float = -1.5     # log10 strength of fully weakened ground
    heal_myr: float = 200.0
    subduction: bool = True
    subduct_rate: float = 1e-15  # compression (1/s) at which sea floor counts as subducting
    yield_ocean: float = 8e12    # compressive strength of intact sea floor (N/m)
    yield_trench: float = 1e12   # the same along an active trench
    tension: float = 0.25        # sea floor breaks in tension at this share of it (friction of rock: a quarter to a third)
    slab_pull: float = 5e12      # pull of a slab of sea floor 80 Myr or older (N/m)
    slab_myr: float = 5.0        # how long a slab goes on pulling after consumption stops
    ocean_h: float = 7e3
    break_h: float = 10e3
    ridge_push: float = 2e12  # ridge above old sea floor in GPE (N/m)
    ref_h: float = 33e3       # continental column with the same GPE as old sea floor
    cfl: float = 0.4          # of the node spacing per step
    dt_max: float = 1.0       # Myr
    yield_cont: float = 3e13  # tensile strength of continent at strength 0 (N/m); 1e13 spreads tearing (out/tuning_log.md)
    picard: int = 10          # at most; stops when velocity changes less than tol
    tol: float = 0.001        # m/yr


def gdh1_depth(age):
    """Stein & Stein 1992; age in Myr."""
    return np.where(age < 20, 2600 + 365 * np.sqrt(np.maximum(age, 0)),
                    5651 - 2473 * np.exp(-0.0278 * age))


def age_from_depth(d):
    young = ((np.clip(d, 2600, None) - 2600) / 365) ** 2
    old = -np.log(np.clip((5651 - d) / 2473, 0.01, None)) / 0.0278
    return np.clip(np.where(young < 20, young, np.maximum(old, 20)), 0, 160)


def _bilinear(grid, p):
    """Sample a lat/lon grid (row 0 north, column 0 at 180 W) at unit vectors."""
    h, w = grid.shape
    y = np.clip((90 - np.degrees(np.arcsin(np.clip(p[:, 2], -1, 1)))) * h / 180 - 0.5, 0, h - 1)
    x = ((np.degrees(np.arctan2(p[:, 1], p[:, 0])) + 180) * w / 360 - 0.5) % w
    y0, x0 = np.minimum(y.astype(int), h - 2), x.astype(int)
    fy, fx = y - y0, x - x0
    x1 = (x0 + 1) % w
    return ((grid[y0, x0] * (1 - fx) + grid[y0, x1] * fx) * (1 - fy)
            + (grid[y0 + 1, x0] * (1 - fx) + grid[y0 + 1, x1] * fx) * fy)


def earth_markers(mesh, per_node=5, strength="strength.npy"):
    """Present-day Earth as marker arrays (a dict, so scripts can edit starting data).
    strength_start.npy includes the author's hand changes."""
    p = M.fibonacci(per_node * mesh.n + 1)
    idx, recs = D.provinces(720)
    row = np.clip(((90 - np.degrees(np.arcsin(p[:, 2]))) * 4).astype(int), 0, 719)
    col = ((np.degrees(np.arctan2(p[:, 1], p[:, 0])) + 180) * 4).astype(int) % 1440
    kind = np.array([r["crust_type"] != "oceanic" for r in recs] + [False])
    cont = kind[idx[row, col]]
    z = _bilinear(D.elevation(720), p)
    H = np.clip(_bilinear(D.crust_thickness(), p), 1, None) * 1e3
    s = _bilinear(np.load(D.DATA / strength), p)
    n = len(p)
    cont &= H >= Params.break_h
    H[~cont] = Params.ocean_h
    return dict(pos=p, src=p.copy(), area=np.full(n, 4 * np.pi * M.R ** 2 / n), h=H, h0=H.copy(),
                z0=z, s0=s, weak=np.zeros(n), slab=np.zeros(n), cont=cont, age=np.where(cont, 0.0, age_from_depth(-z)))


class Crust:
    def __init__(self, mesh, markers, flow, params=None, failure=None, gravity=True):
        self.m, self.k, self.q = mesh, markers, params or Params()
        self.flow, self.failure = flow, failure or (lambda t: 1.0)
        self.gravity = gravity
        self.t = 0.0
        self.u = np.zeros(2 * mesh.n)
        self.where = mesh.locate(markers["pos"])
        self.nominal = 4 * np.pi * M.R ** 2 / len(markers["pos"])
        self.subducted = np.zeros(mesh.n)  # m^3 of oceanic crust consumed, by place
        self.broken = 0.0                  # m^3 of continental crust turned to sea floor
        self.breaks = []                   # positions and source positions where it broke
        self.rng = np.random.default_rng(1)

        # Fixed matrix pattern; only the values change between steps.
        d = mesh.dof
        rows, cols = np.repeat(d, 6, 1).ravel(), np.tile(d, (1, 6)).ravel()
        n2 = 2 * mesh.n
        key, self.slot = np.unique(rows.astype(np.int64) * n2 + cols, return_inverse=True)
        self.indices = (key % n2).astype(np.int32)
        self.indptr = np.searchsorted(key // n2, np.arange(n2 + 1)).astype(np.int32)
        self.diag = np.searchsorted(key, np.arange(n2, dtype=np.int64) * (n2 + 1))
        B = mesh.B * np.sqrt(mesh.area_t)[:, None, None]
        div = B[:, 0] + B[:, 1]
        self.K_bulk = (div[:, :, None] * div[:, None, :]).reshape(len(d), 36)
        self.K_visc = 2 * (np.einsum("eij,eik->ejk", B, B).reshape(len(d), 36) + self.K_bulk)
        self.lu = None

    # ---- markers -> nodes ----
    def fields(self):
        m, k, w = self.m, self.k, self.where
        a, c = k["area"], k["cont"]
        A = m.deposit(a, w)
        Ac = m.deposit(a * c, w)
        Ao = np.maximum(A - Ac, 0)
        H = np.where(Ac > 0, m.deposit(a * c * k["h"], w) / np.maximum(Ac, 1e-9), 0)
        age = np.where(Ao > 0, m.deposit(a * ~c * k["age"], w) / np.maximum(Ao, 1e-9), 0)
        strength = k["s0"] - np.maximum(k["s0"] - self.q.weak_to, 0) * k["weak"]
        s = m.deposit(a * strength, w) / np.maximum(A, 1e-9)
        fc = Ac / np.maximum(A, 1e-9)
        slab = m.deposit(a * ~c * k["slab"], w) / np.maximum(A, 1e-9)
        return dict(A=A, fc=fc, H=H, age=age, s=np.where(A > 0, s, -0.2), slab=slab)

    def potential(self, f):
        """Gravitational potential energy of the column, N/m."""
        q = self.q
        ocean = GPE * q.ref_h ** 2 + q.ridge_push * (1 - np.minimum(f["age"], 80) / 80)
        return f["fc"] * GPE * f["H"] ** 2 + (1 - f["fc"]) * ocean

    # ---- force balance ----
    def velocity(self, f, vm, dt):
        m, q = self.m, self.q
        s = f["s"][m.t].mean(1)
        Bm = q.B0 * 10 ** s * self.failure(self.t)
        gamma = self.potential(f)[m.t].mean(1) if self.gravity else np.zeros(len(m.t))
        gamma -= np.average(gamma, weights=m.area_t)
        B = m.B
        rhs = np.bincount(m.dof.ravel(),
                          ((B[:, 0] + B[:, 1]) * (gamma * m.area_t)[:, None]).ravel(), 2 * m.n)
        # Slab pull: a potential well along the trench, felt by the sea-floor plate only (the
        # slab's weight is carried by the mantle, not by the plate that rides over it).
        well = -q.slab_pull * f["slab"] * np.sqrt(np.minimum(f["age"], 80) / 80)
        pull = np.bincount(m.dof.ravel(),
                           ((B[:, 0] + B[:, 1]) * (well[m.t].mean(1) * m.area_t)[:, None]).ravel(), 2 * m.n)
        rhs += pull * np.repeat(f["fc"] < 0.5, 2)
        drag = np.repeat(q.C * m.area, 2)
        rhs += drag * m.components(vm / YEAR)
        # Thickening raises GPE within the step; treating that implicitly keeps the step stable.
        stiff = 0.0
        if self.gravity:
            stiff = (2 * GPE * f["fc"] * f["H"] ** 2)[m.t].mean(1) * dt * MYR * YEAR
        # Sea floor is pseudo-plastic: it cannot carry more than its yield force, much less along an
        # active trench. In tension it is weaker still: it opens a new ridge before it can tear a continent.
        ocean = f["fc"][m.t].mean(1) < 0.8
        trench = np.minimum(1, 2 * f["slab"][m.t].mean(1))
        Y = q.yield_ocean * (q.yield_trench / q.yield_ocean) ** trench
        for _ in range(q.picard):
            E, div = self.strain_rate(self.u)
            eta = np.clip(Bm * (np.maximum(E, 1e-18) / q.E0) ** (1 / q.n - 1), q.B_floor, q.B_cap)
            yields = ocean
            eta = np.where(yields, np.maximum(np.minimum(eta, np.where(div > 0, q.tension, 1) * Y / (4 * np.maximum(E, 1e-18))), q.B_floor), eta)
            # Continent under extension yields too, weak ground first, so it opens a narrow rift.
            pulls = ~ocean & (div > 0)
            Yt = q.yield_cont * 10 ** s * self.failure(self.t)
            eta = np.where(pulls, np.maximum(np.minimum(eta, Yt / (4 * np.maximum(E, 1e-18))), q.B_floor), eta)
            data = np.bincount(self.slot, (self.K_visc * eta[:, None]
                                           + self.K_bulk * np.broadcast_to(stiff, eta.shape)[:, None]).ravel(),
                               len(self.indices))
            data[self.diag] += drag
            K = csr_matrix((data, self.indices, self.indptr), shape=(2 * m.n, 2 * m.n))
            old, self.u = self.u, self._solve(K, rhs)
            if np.abs(self.u - old).max() * YEAR < q.tol:
                break
        return self.u

    def _solve(self, K, rhs):
        """CG preconditioned by an older factorisation; refactorise when it goes stale."""
        for fresh in (False, True):
            if self.lu is None or fresh:
                # Single precision is enough for a preconditioner and much faster.
                self.lu = splu(K.astype(np.float32).tocsc(), permc_spec="MMD_AT_PLUS_A",
                               diag_pivot_thresh=0, options=dict(SymmetricMode=True))
            x, info = cg(K, rhs, x0=self.u, rtol=1e-5, maxiter=60, M=LinearOperator(
                K.shape, lambda r: self.lu.solve(r.astype(np.float32))))
            if info == 0:
                return x
        return self.lu.solve(rhs.astype(np.float32))

    def strain_rate(self, u):
        """Per triangle: second invariant E and divergence, 1/s."""
        e = np.einsum("eij,ej->ei", self.m.B, u[self.m.dof])
        exx, eyy, sxy = e.T
        div = exx + eyy
        return np.sqrt(0.5 * (exx ** 2 + eyy ** 2 + div ** 2 + sxy ** 2)), div

    # ---- one time step ----
    def step(self, t_end):
        m, q, k = self.m, self.q, self.k
        vm = self.flow(m.p, self.t)
        rise = 0.0
        if isinstance(vm, tuple):
            vm, rise = vm
        self.rise = rise
        vmax = max(np.linalg.norm(vm, axis=1).max(),
                   np.linalg.norm(m.vectors(self.u), axis=1).max() * YEAR, 1e-4)
        dt = min(q.cfl * m.spacing / vmax / MYR, q.dt_max, t_end - self.t)
        f = self.fields()
        u = self.velocity(f, vm, dt)
        secs = dt * MYR * YEAR
        E, div = self.strain_rate(u)
        E_node, div_node = m.to_node(E), m.to_node(div)

        self.where_before = self.where
        d = m.interp(div_node, self.where) * secs
        strain = m.interp(E_node, self.where) * secs
        c = k["cont"]
        # Sea floor gives way first: continent meeting ocean rides over it.
        ocean_share = 1 - m.interp(f["fc"], self.where)
        d_c = d * np.clip(1 - 2 * ocean_share, 0, 1)

        # Continents: volume kept, area follows the flow.
        grow = np.exp(np.where(c, d_c, np.minimum(d, 0)))
        lost = ~c * k["area"] * (1 - grow) * k["h"]   # oceanic crust cannot thicken
        k["area"] *= grow
        k["h"] = np.where(c, k["h"] / grow, k["h"])
        self.subducted += m.deposit(lost, self.where)

        k["weak"] = np.minimum(1, k["weak"] * np.exp(-dt / q.heal_myr) + strain / q.weak_strain)
        # Subduction: sea floor being pushed under a continent slides on a weak interface.
        under = ~c & (d < -q.subduct_rate * secs)
        k["slab"] *= np.exp(-dt / q.slab_myr)
        if q.subduction:
            k["weak"][under] = 1
            k["slab"][under] = 1
        k["age"] = np.where(c, 0, k["age"] + dt)

        v = m.interp(m.vectors(u), self.where) * YEAR
        p = k["pos"] + v * (dt * MYR / M.R)
        k["pos"] = p / np.linalg.norm(p, axis=1, keepdims=True)
        self.t += dt

        # Stretched too far: the continent breaks and is sea floor from now on.
        br = c & (k["h"] < q.break_h)
        if br.any():
            self.broken += (k["area"][br] * k["h"][br]).sum()
            self.breaks.append(np.hstack([k["pos"][br], k["src"][br]]))
            k["area"][br] *= np.minimum(k["h"][br] / q.ocean_h, 1)
            k["h"][br] = q.ocean_h
            k["cont"][br] = False
            k["age"][br] = 0
            k["weak"][br] = 1
        self._split()
        self.where = m.locate(k["pos"])
        self._fill_and_consume(div_node)

    def _split(self):
        """A continental marker stretched past twice its size becomes two."""
        k = self.k
        big = np.flatnonzero(k["cont"] & (k["area"] > 2 * self.nominal))
        if not len(big):
            return
        p = k["pos"][big]
        jit = self.rng.normal(0, 1, p.shape)
        jit -= p * (jit * p).sum(1)[:, None]
        jit *= 0.35 * np.sqrt(k["area"][big])[:, None] / M.R / np.linalg.norm(jit, axis=1)[:, None]
        k["area"][big] /= 2
        for name in k:
            k[name] = np.concatenate([k[name], k[name][big]])
        for rows, q in ((big, p + jit), (np.arange(len(k["h"]) - len(big), len(k["h"])), p - jit)):
            k["pos"][rows] = q / np.linalg.norm(q, axis=1, keepdims=True)

    def _fill_and_consume(self, div_node):
        """Empty diverging cells get new sea floor; overfull converging ones lose sea floor."""
        m, q, k = self.m, self.q, self.k
        A = m.deposit(k["area"], self.where)
        Ao = m.deposit(k["area"] * ~k["cont"], self.where)
        cover = A / m.area

        over = (cover > 1.15) & (Ao > 0) & (div_node < 0)
        if over.any():
            cut = np.where(over, np.clip((A - m.area) / np.maximum(Ao, 1e-9), 0, 1), 0)
            f = m.interp(cut, self.where) * ~k["cont"]
            self.subducted += m.deposit(f * k["area"] * k["h"], self.where)
            k["area"] *= 1 - f
        keep = k["cont"] | (k["area"] > 0.2 * self.nominal)
        if not keep.all():
            self.subducted += m.deposit(~keep * k["area"] * k["h"], self.where)
            for name in k:
                k[name] = k[name][keep]
            self.where = tuple(a[keep] for a in self.where)

        empty = np.flatnonzero((cover < 0.7) & (div_node > 0))
        if len(empty):
            gap = (0.9 - cover[empty]) * m.area[empty]
            num = np.maximum(1, np.round(gap / self.nominal).astype(int))
            node = np.repeat(empty, num)
            area = np.repeat(gap / num, num)
            p = m.p[node] + self.rng.normal(0, 0.3 * m.spacing / M.R, (len(node), 3))
            p /= np.linalg.norm(p, axis=1, keepdims=True)
            z = np.zeros(len(node))
            new = dict(pos=p, src=np.full_like(p, np.nan), area=area, h=z + q.ocean_h,
                       h0=z + q.ocean_h, z0=z - 2600, s0=z - 0.2, weak=z + 1,
                       cont=z.astype(bool), age=z.copy(), slab=z.copy())
            for name in k:  # extra fields a script added (tags) start at zero
                k[name] = np.concatenate([k[name], new.get(name, np.zeros(len(p), k[name].dtype))])
            w = m.locate(p)
            self.where = tuple(np.concatenate([a, b]) for a, b in zip(self.where, w))

    def run(self, myr, each=None):
        while self.t < myr - 1e-9:
            self.step(myr)
            if each:
                each(self)
        return self

    # ---- results ----
    def marker_elevation(self):
        """Old height plus the isostatic change; sea floor from its age."""
        k = self.k
        air = np.where(k["z0"] > 0, k["z0"], k["z0"] * SEA) + AIRY * (k["h"] - k["h0"])
        z = np.where(air > 0, air, air / SEA)
        return np.where(k["cont"], z, -gdh1_depth(k["age"]))

    def node_elevation(self):
        A = self.m.deposit(self.k["area"], self.where)
        z = self.m.deposit(self.k["area"] * self.marker_elevation(), self.where)
        rise = getattr(self, "rise", 0.0)
        return z / np.maximum(A, 1e-9) + rise

    def cont_volume(self):
        k = self.k
        return (k["area"] * k["h"])[k["cont"]].sum()
