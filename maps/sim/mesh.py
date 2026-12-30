"""Quasi-uniform triangles on the sphere: the fixed grid the velocity is solved on.

No latitude/longitude anywhere, so the poles and 180 degrees are ordinary places.
"""
import numpy as np
from numba import njit, prange
from scipy.spatial import ConvexHull, cKDTree

R = 6371e3  # m


def fibonacci(n):
    z = 1 - (2 * np.arange(n) + 1) / n
    a = np.arange(n) * np.pi * (3 - np.sqrt(5))
    r = np.sqrt(1 - z * z)
    return np.stack([r * np.cos(a), r * np.sin(a), z], 1)


@njit(parallel=True, cache=False)
def _locate(q, near, incident, inv, tris):
    tri = np.empty(len(q), np.int64)
    bary = np.empty((len(q), 3))
    for i in prange(len(q)):
        best, bt, b0, b1, b2 = -1e30, 0, 1.0, 0.0, 0.0
        for t in incident[near[i]]:
            if t < 0:
                break
            m = inv[t]
            w0 = m[0, 0] * q[i, 0] + m[0, 1] * q[i, 1] + m[0, 2] * q[i, 2]
            w1 = m[1, 0] * q[i, 0] + m[1, 1] * q[i, 1] + m[1, 2] * q[i, 2]
            w2 = m[2, 0] * q[i, 0] + m[2, 1] * q[i, 1] + m[2, 2] * q[i, 2]
            s = w0 + w1 + w2
            if s <= 0:
                continue
            w0, w1, w2 = w0 / s, w1 / s, w2 / s
            low = min(w0, w1, w2)
            if low > best:
                best, bt, b0, b1, b2 = low, t, w0, w1, w2
        tri[i] = bt
        b0, b1, b2 = max(b0, 0.0), max(b1, 0.0), max(b2, 0.0)
        s = b0 + b1 + b2
        bary[i, 0], bary[i, 1], bary[i, 2] = b0 / s, b1 / s, b2 / s
    return tri, bary


class Mesh:
    def __init__(self, spacing_km=150.0):
        n = int(round(4 * np.pi * 6371.0 ** 2 / (spacing_km ** 2 * np.sqrt(3) / 2)))
        p = fibonacci(n)
        t = ConvexHull(p).simplices
        a, b, c = p[t[:, 0]], p[t[:, 1]], p[t[:, 2]]
        nrm = np.cross(b - a, c - a)
        flip = (nrm * (a + b + c)).sum(1) < 0
        t[flip] = t[flip][:, [0, 2, 1]]
        a, b, c = p[t[:, 0]], p[t[:, 1]], p[t[:, 2]]
        nrm = np.cross(b - a, c - a)
        twice = np.linalg.norm(nrm, axis=1)
        nrm /= twice[:, None]
        self.n, self.p, self.t, self.spacing = n, p, t, spacing_km * 1e3

        flat = 0.5 * twice
        self.area_t = flat * (4 * np.pi / flat.sum()) * R ** 2
        self.area = np.bincount(t.ravel(), np.repeat(self.area_t / 3, 3), n)

        # Local tangent directions: two unknowns per node.
        ref = np.where(np.abs(p[:, 2:3]) < 0.9, [0.0, 0.0, 1.0], [1.0, 0.0, 0.0])
        e1 = np.cross(ref, p)
        e1 /= np.linalg.norm(e1, axis=1, keepdims=True)
        self.basis = np.stack([e1, np.cross(p, e1)], 1)  # n x 2 x 3

        # P1 gradients and the strain operator: 6 nodal unknowns -> (exx, eyy, sqrt2 exy).
        t1 = b - a
        t1 /= np.linalg.norm(t1, axis=1, keepdims=True)
        t2 = np.cross(nrm, t1)
        B = np.zeros((len(t), 3, 6))
        for k, edge in enumerate((c - b, a - c, b - a)):
            grad = np.cross(nrm, edge) / (twice[:, None] * R)
            g1, g2 = (grad * t1).sum(1), (grad * t2).sum(1)
            for j in range(2):
                d = self.basis[t[:, k], j]
                u1, u2 = (d * t1).sum(1), (d * t2).sum(1)
                B[:, 0, 2 * k + j] = g1 * u1
                B[:, 1, 2 * k + j] = g2 * u2
                B[:, 2, 2 * k + j] = (g2 * u1 + g1 * u2) / np.sqrt(2)
        self.B = B
        self.dof = (2 * t[:, :, None] + np.arange(2)).reshape(len(t), 6)

        self.tree = cKDTree(p)
        order = np.argsort(t.ravel(), kind="stable")
        nodes, tri = t.ravel()[order], order // 3
        start = np.searchsorted(nodes, np.arange(n))
        col = np.arange(len(nodes)) - start[nodes]
        self.incident = np.full((n, col.max() + 1), -1)
        self.incident[nodes, col] = tri
        self.inv = np.linalg.inv(np.stack([a, b, c], 2))

    def locate(self, q):
        """Triangle and barycentric weights of unit vectors q."""
        near = self.tree.query(q, workers=-1)[1]
        return _locate(q, near, self.incident, self.inv, self.t)

    def interp(self, field, where):
        """Node values to points."""
        tri, w = where
        f = field[self.t[tri]]
        return (f * w.reshape(w.shape + (1,) * (f.ndim - 2))).sum(1)

    def deposit(self, values, where):
        """Points to nodes, as a sum (the transpose of interp)."""
        tri, w = where
        return np.bincount(self.t[tri].ravel(), (w * values[:, None]).ravel(), self.n)

    def to_node(self, per_tri):
        return np.bincount(self.t.ravel(), np.repeat(per_tri * self.area_t / 3, 3), self.n) / self.area

    def vectors(self, u):
        """2 unknowns per node -> 3D tangent vectors."""
        return (u.reshape(self.n, 2, 1) * self.basis).sum(1)

    def components(self, v):
        return (self.basis * v[:, None, :]).sum(2).ravel()
