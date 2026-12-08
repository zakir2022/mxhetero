"""Top layers: benchmark sheets, a COF-366 model, and reading layers from CIF.

All builders return a single layer in the xy plane with ``a`` along x and a
vacuum-padded c axis along z, which is what :func:`mxhetero.build.stack`
expects. :func:`as_layer` brings any framework structure into that form.

The COF-366 model is built geometrically from standard bond lengths (no
force field), so relax it with an ML potential or DFT before you use its
energies. Its porphyrin core uses idealised D4h coordinates.
"""

from __future__ import annotations

import math
from pathlib import Path

import numpy as np
from ase import Atoms
from ase.io import read

__all__ = ["as_layer", "c2n", "cof366", "graphene", "read_layer"]


def _hex_cell(a: float, c: float) -> np.ndarray:
    return np.array([[a, 0, 0], [-a / 2, a * math.sqrt(3) / 2, 0], [0, 0, c]])


def graphene(a: float = 2.467, vacuum: float = 20.0) -> Atoms:
    """Graphene primitive cell (2 atoms)."""
    cell = _hex_cell(a, vacuum)
    frac = np.array([[1 / 3, 2 / 3, 0.5], [2 / 3, 1 / 3, 0.5]])
    return Atoms("C2", scaled_positions=frac, cell=cell, pbc=True)


def c2n(a: float = 8.33, vacuum: float = 20.0) -> Atoms:
    """Holey C2N-h2D sheet (C12N6), as in Mahmood et al., Nat. Commun. 6, 6486 (2015).

    Benzene rings sit on a honeycomb; each pair of neighbouring rings is
    fused through a pyrazine ring, so every hole is lined by six N.
    Geometry from standard aromatic bond lengths (C-C 1.40, C-N 1.33 A
    approximately); relax before use.
    """
    cell = _hex_cell(a, vacuum)
    cart = lambda f: np.asarray(f) @ cell[:2, :2]  # noqa: E731
    centers = [cart([1 / 3, 2 / 3]), cart([2 / 3, 1 / 3])]
    r_ring = 1.40
    sym: list[str] = []
    pos: list[np.ndarray] = []
    # benzene carbons: six per ring, at 60k degrees, so that one C-C bond
    # faces each of the three neighbours (directions -30, 90, 210 and
    # 30, 150, 270 for the two sublattices)
    for c in centers:
        for k in range(6):
            t = math.radians(60 * k)
            sym.append("C")
            pos.append(c + r_ring * np.array([math.cos(t), math.sin(t)]))
    # pyrazine N: two per edge, on the perpendicular through the edge midpoint
    c0 = centers[0]
    d = a / math.sqrt(3)
    along = d / 2 - r_ring * math.cos(math.radians(30))
    y_n = r_ring / 2 + math.sqrt(max(1.33**2 - along**2, 0.0))
    for nb in (centers[1], centers[1] - cell[0, :2], centers[1] + cell[1, :2]):
        mid = 0.5 * (c0 + nb)
        e = (nb - c0) / np.linalg.norm(nb - c0)
        perp = np.array([-e[1], e[0]])
        for s in (1, -1):
            sym.append("N")
            pos.append(mid + s * y_n * perp)
    xyz = np.array([[p[0], p[1], vacuum / 2] for p in pos])
    at = Atoms(sym, positions=xyz, cell=cell, pbc=True)
    at.wrap()
    return at


def _porphyrin_core(metal: str | None) -> tuple[list[str], list[tuple[float, float]]]:
    """D4h porphyrin core with meso carbons on the x and y axes (no meso H)."""
    quarter = {
        "N": [(2.05, 0.0)],
        "C": [(2.87, 1.10), (2.87, -1.10), (4.25, 0.68), (4.25, -0.68)],
        "H": [(5.13, 1.31), (5.13, -1.31)],
    }
    meso = (2.44, 2.44)
    rot45 = math.radians(45)
    sym: list[str] = []
    pos: list[tuple[float, float]] = []
    for k in range(4):
        t = k * math.pi / 2 + rot45
        c, s = math.cos(t), math.sin(t)
        for el, pts in quarter.items():
            for x, y in pts:
                sym.append(el)
                pos.append((c * x - s * y, s * x + c * y))
        x, y = meso
        sym.append("C")
        pos.append((c * x - s * y, s * x + c * y))
    if metal:
        sym.append(metal)
        pos.append((0.0, 0.0))
    else:
        sym += ["H", "H"]
        t = rot45
        pos += [(1.04 * math.cos(t), 1.04 * math.sin(t)), (-1.04 * math.cos(t), -1.04 * math.sin(t))]
    return sym, pos


def _ring(center: np.ndarray, axis: np.ndarray, tilt_deg: float, h_skip: tuple[int, ...] = (0, 3)):
    """Benzene ring with two para atoms on ``axis``; returns C and H positions (3D)."""
    axis = axis / np.linalg.norm(axis)
    perp = np.array([-axis[1], axis[0], 0.0])
    t = math.radians(tilt_deg)
    perp = math.cos(t) * perp + math.sin(t) * np.array([0, 0, 1.0])
    ax3 = np.array([axis[0], axis[1], 0.0])
    cs, hs = [], []
    for k in range(6):
        ang = math.radians(60 * k)
        u = math.cos(ang) * ax3 + math.sin(ang) * perp
        cs.append(center + 1.39 * u)
        if k not in h_skip:
            hs.append(center + (1.39 + 1.08) * u)
    return cs, hs


def cof366(metal: str | None = "Co", phenyl_tilt: float = 60.0, vacuum: float = 20.0) -> Atoms:
    """Single layer of the porphyrin imine COF-366(-M).

    COF-366 is the square-lattice imine COF from 5,10,15,20-tetrakis(4-
    aminophenyl)porphyrin and terephthalaldehyde (Wan et al., Chem. Mater.
    23, 4094 (2011); Co version: Lin et al., Science 349, 1208 (2015)).
    The cell holds one porphyrin and two terephthalylidene linkers
    (C60H36N8M, 105 atoms for M = Co). The four TAPP phenyl rings are tilted
    by ``phenyl_tilt`` degrees out of the porphyrin plane, as in the
    crystal; the imine linkers are planar. ``metal=None`` gives the
    free-base layer.

    This is an idealised starting geometry with a ~ 25.8 A; relax it (cell
    included) before matching it to a support.
    """
    sym, pos2 = _porphyrin_core(metal)
    pos = [np.array([x, y, 0.0]) for x, y in pos2]
    r_meso = 2.44 * math.sqrt(2)
    # half-linker geometry along +axis from the TAPP phenyl para carbon
    r_ipso = r_meso + 1.50
    r_pc = r_ipso + 1.39  # TAPP phenyl centre
    r_para = r_pc + 1.39
    # zigzag C-N=C-C: C-N at +30 deg, N=C at -30 deg, C-C(ring) along axis
    dN = np.array([1.41 * math.cos(math.radians(30)), 1.41 * math.sin(math.radians(30))])
    dC = np.array([1.28 * math.cos(math.radians(-30)), 1.28 * math.sin(math.radians(-30))])
    r_bda_ipso_rel = dN + dC + np.array([1.47, 0.0])
    half = r_para + r_bda_ipso_rel[0] + 1.39  # porphyrin centre to linker centre
    a = 2 * half

    for k in range(4):
        t = k * math.pi / 2
        ax = np.array([math.cos(t), math.sin(t)])
        pp = np.array([-ax[1], ax[0]])
        ax3 = np.array([ax[0], ax[1], 0.0])
        cs, hs = _ring(r_pc * ax3, ax, phenyl_tilt)
        sym += ["C"] * 6 + ["H"] * 4
        pos += cs + hs
    for k in range(2):  # two linkers per cell: along +x and +y, centred at half
        t = k * math.pi / 2
        ax = np.array([math.cos(t), math.sin(t)])
        pp = np.array([-ax[1], ax[0]])
        center = half * ax
        for sgn in (1, -1):  # both halves, related by inversion through center
            start = center - sgn * (half - r_para) * ax  # para C of the TAPP phenyl (on axis)
            n_xy = start + sgn * (dN[0] * ax + dN[1] * pp)
            c_xy = n_xy + sgn * (dC[0] * ax + dC[1] * pp)
            # imine H: external bisector of N=C and C-C(ring)
            u1 = (n_xy - c_xy) / np.linalg.norm(n_xy - c_xy)
            u2 = sgn * ax
            bis = -(u1 + u2) / np.linalg.norm(u1 + u2)
            h_xy = c_xy + 1.09 * bis
            sym += ["N", "C", "H"]
            pos += [np.array([*n_xy, 0.0]), np.array([*c_xy, 0.0]), np.array([*h_xy, 0.0])]
        cs, hs = _ring(np.array([*center, 0.0]), ax, 0.0)
        sym += ["C"] * 6 + ["H"] * 4
        pos += cs + hs

    cell = np.array([[a, 0, 0], [0, a, 0], [0, 0, vacuum]])
    at = Atoms(sym, positions=np.array(pos) + [0, 0, vacuum / 2], cell=cell, pbc=True)
    at.wrap()
    return at


def as_layer(atoms: Atoms, vacuum: float = 20.0, layer: int | None = 0, tol: float = 1.0) -> Atoms:
    """Turn a framework cell into one standardised layer.

    * Rotates the cell so that a lies along x and b in the xy plane, and
      makes c perpendicular to the layer.
    * For a stacked (AA, AB...) bulk 2D framework, ``layer`` picks one sheet
      by clustering the atoms along the stacking direction with gap ``tol``.
      ``layer=None`` keeps all atoms (multilayer).
    * Sets c to the layer thickness plus ``vacuum``.
    """
    at = atoms.copy()
    a, b, _ = at.cell
    # standard orientation: a || x, b in xy
    ex = a / np.linalg.norm(a)
    n = np.cross(a, b)
    ez = n / np.linalg.norm(n)
    ey = np.cross(ez, ex)
    Rm = np.array([ex, ey, ez])
    pos = at.positions @ Rm.T
    newcell = at.cell[:] @ Rm.T
    # replace c by its perpendicular component, re-wrap in-plane
    cperp = np.array([0, 0, newcell[2] @ np.array([0, 0, 1.0])])
    if layer is not None:
        z = np.mod(pos[:, 2], abs(cperp[2]))
        order = np.argsort(z)
        zs = z[order]
        gaps = np.diff(np.concatenate([zs, [zs[0] + abs(cperp[2])]]))
        cut = int(np.argmax(gaps))
        # unwrap so the largest gap is at the cell boundary
        zz = np.where(z > zs[cut], z - abs(cperp[2]), z)
        groups = np.zeros(len(at), dtype=int)
        o2 = np.argsort(zz)
        g = 0
        for k in range(1, len(o2)):
            if zz[o2[k]] - zz[o2[k - 1]] > tol:
                g += 1
            groups[o2[k]] = g
        if layer > groups.max():
            raise ValueError(f"only {groups.max() + 1} layers found")
        keep = groups == layer
        pos = np.column_stack([pos[:, 0], pos[:, 1], zz])[keep]
        at = at[keep]
    thick = float(np.ptp(pos[:, 2])) if len(pos) else 0.0
    cell = newcell.copy()
    cell[2] = [0, 0, thick + vacuum]
    out = Atoms(at.get_chemical_symbols(), positions=pos, cell=cell, pbc=True)
    out.positions[:, 2] += vacuum / 2 - pos[:, 2].min()
    out.wrap()
    return out


def read_layer(path: str | Path, vacuum: float = 20.0, layer: int | None = 0, **kw) -> Atoms:
    """Read a CIF (or any ASE format) and return one standardised layer."""
    return as_layer(read(path, **kw), vacuum=vacuum, layer=layer)
