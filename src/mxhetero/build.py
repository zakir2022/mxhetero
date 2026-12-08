"""Assemble heterostructure cells from a lattice match."""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np
from ase import Atoms
from ase.build import make_supercell

from .interface import Match, find_matches

__all__ = [
    "LAYER_BOTTOM",
    "LAYER_TOP",
    "match_layers",
    "registry_shifts",
    "split_layers",
    "stack",
]

LAYER_BOTTOM, LAYER_TOP = 0, 1


def _check_layer(atoms: Atoms, name: str) -> None:
    c = atoms.cell[:]
    if abs(c[0, 2]) > 1e-6 or abs(c[1, 2]) > 1e-6 or np.linalg.norm(c[2, :2]) > 1e-6:
        raise ValueError(
            f"{name}: a and b must lie in the xy plane and c along z; use mxhetero.as_layer() first"
        )


def match_layers(bottom: Atoms, top: Atoms, **kw) -> list[Match]:
    """:func:`mxhetero.interface.find_matches` for two layer ``Atoms``."""
    _check_layer(bottom, "bottom")
    _check_layer(top, "top")
    return find_matches(bottom.cell[:2, :2], top.cell[:2, :2], len(bottom), len(top), **kw)


def _supercell(atoms: Atoms, M2: np.ndarray) -> Atoms:
    P = np.eye(3, dtype=int)
    P[:2, :2] = M2
    out = make_supercell(atoms, P, wrap=True)
    out.info.update(atoms.info)
    return out


def _deform_inplane(atoms: Atoms, new2: np.ndarray) -> Atoms:
    """Map the in-plane cell onto ``new2`` homogeneously; z is unchanged."""
    out = atoms.copy()
    old2 = out.cell[:2, :2]
    D = np.linalg.solve(old2, new2)
    out.positions[:, :2] = out.positions[:, :2] @ D
    cell = out.cell[:].copy()
    cell[:2, :2] = new2
    out.set_cell(cell, scale_atoms=False)
    return out


def _rotate(atoms: Atoms, angle: float) -> Atoms:
    out = atoms.copy()
    if angle:
        out.rotate(angle, "z", rotate_cell=True)
    return out


def stack(
    bottom: Atoms,
    top: Atoms,
    match: Match,
    distance: float = 3.2,
    shift: Sequence[float] = (0.0, 0.0),
    vacuum: float = 20.0,
    top_layers: int = 1,
    top_stacking: str = "AA",
    top_interlayer: float = 3.4,
    both_sides: bool = False,
) -> Atoms:
    """Build the heterostructure cell for ``match``.

    Parameters
    ----------
    bottom, top
        The same primitive layers that went into the matching (``top``
        unrotated; the rotation in ``match`` is applied here).
    distance
        Gap (Angstrom) between the highest bottom atom and the lowest top atom.
    shift
        In-plane Cartesian shift of the top layer (Angstrom). Use
        :func:`registry_shifts` for a scan grid.
    top_layers, top_stacking, top_interlayer
        Number of framework sheets and their stacking: ``"AA"`` (eclipsed) or
        ``"AB"`` (each sheet offset by half the top primitive a + b).
    both_sides
        Also put a top layer (mirrored through z) under the MXene, giving a
        symmetric sandwich that needs no dipole correction.

    The result has a per-atom ``layer`` array (0 bottom, 1, 2 ... framework
    sheets, -1 for the lower sheet of a sandwich) and the match summary in
    ``atoms.info["match"]``.
    """
    _check_layer(bottom, "bottom")
    _check_layer(top, "top")
    C = match.cell

    sb = _supercell(bottom, match.bottom_matrix)
    sb = _deform_inplane(sb, C)
    sb.set_array("layer", np.full(len(sb), LAYER_BOTTOM, dtype=int))

    tr = _rotate(top, match.angle)
    st0 = _supercell(tr, match.top_matrix)
    st0 = _deform_inplane(st0, C)
    st0.wrap()
    D_top = np.linalg.solve(match.top_cell, C)
    ab_shift = 0.5 * (tr.cell[0, :2] + tr.cell[1, :2]) @ D_top

    zb_top = sb.positions[:, 2].max()
    zb_bot = sb.positions[:, 2].min()
    t_thick = float(np.ptp(st0.positions[:, 2]))
    sheets = []
    for k in range(top_layers):
        s = st0.copy()
        s.positions[:, 2] += zb_top + distance - st0.positions[:, 2].min() + k * (t_thick + top_interlayer)
        off = np.asarray(shift, dtype=float)
        if top_stacking.upper() == "AB" and k % 2 == 1:
            off = off + ab_shift
        elif top_stacking.upper() not in ("AA", "AB"):
            raise ValueError("top_stacking must be 'AA' or 'AB'")
        s.positions[:, :2] += off
        s.set_array("layer", np.full(len(s), LAYER_TOP + k, dtype=int))
        sheets.append(s)
    if both_sides:
        s = st0.copy()
        s.positions[:, 2] = -s.positions[:, 2]
        s.positions[:, 2] += zb_bot - distance - s.positions[:, 2].max()
        s.positions[:, :2] += np.asarray(shift, dtype=float)
        s.set_array("layer", np.full(len(s), -1, dtype=int))
        sheets.append(s)

    out = sb.copy()
    for s in sheets:
        out += s
    z = out.positions[:, 2]
    cell = out.cell[:].copy()
    cell[2] = [0, 0, float(np.ptp(z)) + vacuum]
    out.set_cell(cell, scale_atoms=False)
    out.positions[:, 2] += vacuum / 2 - z.min()
    out.pbc = True
    out.wrap()
    out.info.update(bottom.info)
    out.info["match"] = match.as_dict()
    out.info["interlayer_distance"] = distance
    out.info["registry_shift"] = [float(x) for x in shift]
    return out


def split_layers(atoms: Atoms) -> tuple[Atoms, Atoms]:
    """(bottom, top) parts of a heterostructure, in the same cell.

    The "top" part holds every framework sheet (layer != 0).
    """
    layer = atoms.get_array("layer")
    return atoms[layer == LAYER_BOTTOM], atoms[layer != LAYER_BOTTOM]


def registry_shifts(bottom: Atoms, match: Match, n: int = 4, over: str = "primitive") -> np.ndarray:
    """Cartesian in-plane shifts for a registry scan.

    ``over="primitive"`` spans one strained bottom primitive cell, which is
    enough for a uniformly terminated MXene (shifting the top layer by a
    bottom lattice vector gives an equivalent structure). Use
    ``over="supercell"`` for a mixed-termination MXene, where that symmetry
    is broken. Returns an (n*n, 2) array.
    """
    if over == "primitive":
        D = np.linalg.solve(match.bottom_cell, match.cell)
        base = bottom.cell[:2, :2] @ D
    elif over == "supercell":
        base = match.cell
    else:
        raise ValueError("over must be 'primitive' or 'supercell'")
    f = np.arange(n) / n
    grid = np.array([[i, j] for i in f for j in f])
    return grid @ base


def best_match(bottom: Atoms, top: Atoms, max_atoms: int = 1000, sort: str = "balanced", **kw) -> Match:
    """Best match within the limits (raises if none).

    The default ``sort="balanced"`` trades atom count against strain (see
    :func:`mxhetero.interface.find_matches`); ``sort="atoms"`` takes the
    fewest-atom cell.
    """
    ms = match_layers(bottom, top, max_atoms=max_atoms, sort=sort, **kw)
    if not ms:
        raise ValueError("no commensurate cell within the limits; raise max_strain, max_top_det or max_atoms")
    return ms[0]


__all__.append("best_match")
