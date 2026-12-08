"""MXene library: M(n+1)X(n)T(x) slabs with set, random or reported terminations.

Geometry model
--------------
An M(n+1)X(n) sheet is a stack of 2n+1 close-packed layers (M, X, M, ...)
in rock-salt (111) order: layer k sits on site A, B or C = k mod 3, so every
X is octahedrally coordinated by M. Layer spacings follow from the M-X bond
length and the in-plane lattice constant a: ``h = sqrt(d^2 - a^2/3)``.

Terminations sit on one of three sites on each outer M layer:

* ``"fcc"`` (default): above the second M layer from the surface (the
  hollow with no X below it). This is the lowest-energy site for O, OH and F
  on Ti3C2 in most DFT studies.
* ``"hcp"``: above the outermost X atom.
* ``"top"``: on top of the outer M atom.

Data
----
Lattice constants and bond lengths are approximate PBE values collected from
the MXene literature and rounded. They are *starting points*: relax each
termination with your own DFT settings (the ``library`` job bundle does this)
and load the results with :func:`load_lattice_table`. Mixed terminations use
Vegard's law over the pure-termination lattice constants.
"""

from __future__ import annotations

import json
import math
import re
from collections.abc import Mapping
from pathlib import Path

import numpy as np
from ase import Atoms

__all__ = [
    "BOND_MT",
    "BOND_MX",
    "LATTICE",
    "MXENES",
    "REPORTED_TERMINATIONS",
    "TERMINATIONS",
    "apply_terminations",
    "assign_terminations",
    "build_mxene",
    "lattice_constant",
    "load_lattice_table",
    "parse_formula",
    "termination_counts",
]

#: MXenes in the MVP library.
MXENES = ("Ti3C2", "Ti2C", "V2C", "Nb2C", "Mo2C")

#: Supported terminations. ``"bare"`` leaves the site empty.
TERMINATIONS = ("O", "OH", "F", "Cl", "bare")

#: Approximate PBE in-plane lattice constants (Angstrom), keyed by
#: (MXene, termination). Starting values only: see module docstring.
LATTICE: dict[tuple[str, str], float] = {
    ("Ti3C2", "bare"): 3.10, ("Ti3C2", "O"): 3.03, ("Ti3C2", "OH"): 3.08,
    ("Ti3C2", "F"): 3.07, ("Ti3C2", "Cl"): 3.21,
    ("Ti2C", "bare"): 3.04, ("Ti2C", "O"): 3.03, ("Ti2C", "OH"): 3.07,
    ("Ti2C", "F"): 3.06, ("Ti2C", "Cl"): 3.20,
    ("V2C", "bare"): 2.91, ("V2C", "O"): 2.90, ("V2C", "OH"): 2.96,
    ("V2C", "F"): 2.93, ("V2C", "Cl"): 3.08,
    ("Nb2C", "bare"): 3.13, ("Nb2C", "O"): 3.13, ("Nb2C", "OH"): 3.17,
    ("Nb2C", "F"): 3.16, ("Nb2C", "Cl"): 3.30,
    ("Mo2C", "bare"): 3.00, ("Mo2C", "O"): 2.88, ("Mo2C", "OH"): 2.97,
    ("Mo2C", "F"): 2.87, ("Mo2C", "Cl"): 3.05,
}  # fmt: skip

#: Approximate M-X bond lengths (Angstrom).
BOND_MX: dict[tuple[str, str], float] = {
    ("Ti", "C"): 2.10, ("V", "C"): 2.02, ("Nb", "C"): 2.20, ("Mo", "C"): 2.12,
    ("Ti", "N"): 2.08, ("V", "N"): 2.00, ("Nb", "N"): 2.18, ("Mo", "N"): 2.10,
}  # fmt: skip

#: Approximate M-T bond lengths for a termination in a hollow site (Angstrom).
#: For OH the value is the M-O distance.
BOND_MT: dict[tuple[str, str], float] = {
    ("Ti", "O"): 1.97, ("Ti", "OH"): 2.18, ("Ti", "F"): 2.17, ("Ti", "Cl"): 2.50,
    ("V", "O"): 1.93, ("V", "OH"): 2.10, ("V", "F"): 2.08, ("V", "Cl"): 2.42,
    ("Nb", "O"): 2.10, ("Nb", "OH"): 2.26, ("Nb", "F"): 2.23, ("Nb", "Cl"): 2.55,
    ("Mo", "O"): 2.05, ("Mo", "OH"): 2.20, ("Mo", "F"): 2.15, ("Mo", "Cl"): 2.48,
}  # fmt: skip

#: Height of a termination directly on top of M (top site), Angstrom.
_TOP_HEIGHT = {"O": 1.70, "OH": 1.95, "F": 1.85, "Cl": 2.30}
_OH = 0.97  # O-H bond

#: Experimentally reported average terminations per formula unit, for use as
#: ``termination="hf"`` etc. Values are rounded from 19F/1H solid-state NMR
#: (Hope et al., Phys. Chem. Chem. Phys. 18, 5099 (2016)) for Ti3C2Tx. Check
#: the source and replace them with values for your own samples before
#: drawing conclusions from them.
REPORTED_TERMINATIONS: dict[str, dict[str, float]] = {
    "hf": {"O": 0.54, "OH": 0.12, "F": 0.80},
    "hcl-lif": {"O": 0.84, "OH": 0.06, "F": 0.25},
}

_SITES = np.array([[0.0, 0.0], [1 / 3, 2 / 3], [2 / 3, 1 / 3]])
ROLE_M, ROLE_X, ROLE_T, ROLE_H = 0, 1, 2, 3


def parse_formula(name: str) -> tuple[str, int, str]:
    """``"Ti3C2"`` -> ("Ti", 2, "C"); returns (M, n, X) for M(n+1)X(n)."""
    m = re.fullmatch(r"([A-Z][a-z]?)(\d*)([CN])(\d*)", name)
    if not m:
        raise ValueError(f"not an M(n+1)X(n) formula: {name!r}")
    M, nm, X, nx = m.groups()
    nm = int(nm or 1)
    nx = int(nx or 1)
    if nm != nx + 1:
        raise ValueError(f"{name}: expected M(n+1)X(n)")
    return M, nx, X


def _normalise(termination: str | Mapping[str, float]) -> dict[str, float]:
    if isinstance(termination, str):
        key = termination.lower()
        if key in REPORTED_TERMINATIONS:
            termination = REPORTED_TERMINATIONS[key]
        else:
            if termination not in TERMINATIONS:
                raise ValueError(f"unknown termination {termination!r}")
            return {termination: 1.0}
    t = {k: float(v) for k, v in termination.items() if v > 0}
    for k in t:
        if k not in TERMINATIONS:
            raise ValueError(f"unknown termination {k!r}")
    total = sum(t.values())
    if total <= 0:
        raise ValueError("termination fractions must sum to > 0")
    # Fractions per site. A formula-unit composition (sums to ~2, e.g. NMR
    # values) is divided by 2; anything short of full coverage is bare.
    scale = 2.0 if total > 1.0 + 1e-9 else 1.0
    t = {k: v / scale for k, v in t.items()}
    covered = sum(t.values())
    if covered < 1 - 1e-9:
        t["bare"] = t.get("bare", 0.0) + 1.0 - covered
    s = sum(t.values())
    return {k: v / s for k, v in t.items()}


def lattice_constant(mxene: str, termination: str | Mapping[str, float] = "O") -> float:
    """In-plane lattice constant, Vegard-averaged for mixed terminations."""
    frac = _normalise(termination)
    try:
        return float(sum(f * LATTICE[(mxene, t)] for t, f in frac.items()))
    except KeyError as e:
        raise KeyError(f"no lattice constant for {e.args[0]}; add it with load_lattice_table") from None


def load_lattice_table(path_or_dict: str | Path | Mapping) -> None:
    """Update :data:`LATTICE` from ``{"Ti3C2": {"O": 3.035, ...}, ...}`` (JSON or dict).

    Use it to replace the default values with your own relaxed lattice
    constants (the ``collect`` step of the library bundle writes this file).
    """
    data = path_or_dict
    if not isinstance(data, Mapping):
        data = json.loads(Path(data).read_text())
    for mx, row in data.items():
        for t, a in row.items():
            LATTICE[(mx, t)] = float(a)


def _height(bond: float, a: float, site: str) -> float:
    if site == "top":
        return bond
    h2 = bond**2 - a**2 / 3
    return math.sqrt(h2) if h2 > 0.25 else 0.5


def termination_height(M: str, term: str, a: float, site: str = "fcc") -> float:
    """Height of the termination anchor (O, F, Cl) above the outer M plane."""
    if term == "bare":
        return 0.0
    if site == "top":
        return _TOP_HEIGHT[term]
    return _height(BOND_MT[(M, term)], a, site)


def _site_index(layer: int) -> int:
    return layer % 3


def _anchor_sites(n: int, site: str) -> tuple[int, int]:
    """Site indices (A=0, B=1, C=2) for the bottom and top terminations."""
    nl = 2 * n + 1
    if site == "fcc":
        return _site_index(2), _site_index(nl - 3)
    if site == "hcp":
        return _site_index(1), _site_index(nl - 2)
    if site == "top":
        return _site_index(0), _site_index(nl - 1)
    raise ValueError(f"unknown termination site {site!r}")


def build_mxene(
    mxene: str = "Ti3C2",
    termination: str | Mapping[str, float] = "O",
    size: tuple[int, int] = (1, 1),
    a: float | None = None,
    site: str = "fcc",
    vacuum: float = 20.0,
    seed: int | None = 0,
    pattern: str = "random",
    top: str | Mapping[str, float] | None = None,
) -> Atoms:
    """Build an M(n+1)X(n)T(x) slab in a hexagonal cell (a along x, c along z).

    Parameters
    ----------
    mxene
        Formula of the bare sheet, e.g. ``"Ti3C2"``, ``"Mo2C"``, ``"V2N"``.
    termination
        One termination (``"O"``, ``"OH"``, ``"F"``, ``"Cl"``, ``"bare"``), a
        mapping of fractions (``{"O": 0.5, "OH": 0.25, "F": 0.25}``; a mapping
        that sums to 2 is read as per formula unit), or a key of
        :data:`REPORTED_TERMINATIONS`. ``top`` sets a different termination
        on the upper surface (Janus MXenes).
    size
        In-plane repetition (n1, n2). Mixed terminations need enough sites
        to realise the fractions.
    a
        Lattice constant; default from :func:`lattice_constant`.
    site
        Termination site: ``"fcc"``, ``"hcp"`` or ``"top"``.
    seed
        Random seed for mixed terminations (see :func:`assign_terminations`).
    pattern
        ``"random"`` or ``"dispersed"`` (see :func:`assign_terminations`).
    top
        Termination of the upper surface, if different (Janus MXene).

    The returned slab carries per-atom arrays ``mx_role`` (0 M, 1 X,
    2 termination anchor, 3 hydroxyl H) and ``mx_surface`` (-1 bottom,
    +1 top, 0 inner), which :func:`apply_terminations` uses to change
    terminations later, also inside a heterostructure.
    """
    M, n, X = parse_formula(mxene)
    bot_t = _normalise(termination)
    top_t = bot_t if top is None else _normalise(top)
    if a is None:
        if top is None:
            a = lattice_constant(mxene, bot_t)
        else:
            a = 0.5 * (lattice_constant(mxene, bot_t) + lattice_constant(mxene, top_t))
    h = _height(BOND_MX[(M, X)], a, "fcc")
    nl = 2 * n + 1
    cell2 = np.array([[a, 0.0], [-a / 2, a * math.sqrt(3) / 2]])

    sym, pos, role, surf = [], [], [], []
    for k in range(nl):
        el = M if k % 2 == 0 else X
        xy = _SITES[_site_index(k)] @ cell2
        sym.append(el)
        pos.append([xy[0], xy[1], k * h])
        role.append(ROLE_M if el == M else ROLE_X)
        surf.append(-1 if k == 0 else (1 if k == nl - 1 else 0))
    # placeholder anchors (O); real species set by apply_terminations
    sb, st = _anchor_sites(n, site)
    for sidx, z, s in ((sb, -1.0, -1), (st, (nl - 1) * h + 1.0, 1)):
        xy = _SITES[sidx] @ cell2
        sym.append("O")
        pos.append([xy[0], xy[1], z])
        role.append(ROLE_T)
        surf.append(s)

    thickness = (nl - 1) * h + 2 * 3.0
    cell = np.zeros((3, 3))
    cell[:2, :2] = cell2
    cell[2, 2] = thickness + vacuum
    atoms = Atoms(sym, positions=pos, cell=cell, pbc=True)
    atoms.set_array("mx_role", np.array(role, dtype=int))
    atoms.set_array("mx_surface", np.array(surf, dtype=int))
    if size != (1, 1):
        atoms = atoms.repeat((size[0], size[1], 1))
    atoms.info.update({"mxene": mxene, "mxene_a": a, "mxene_site": site})

    labels = {
        -1: assign_terminations(atoms, bot_t, surface=-1, seed=seed, pattern=pattern),
        1: assign_terminations(
            atoms, top_t, surface=1, seed=None if seed is None else seed + 1, pattern=pattern
        ),
    }
    atoms = apply_terminations(atoms, {**labels[-1], **labels[1]})
    atoms.positions[:, 2] += 5.0 - atoms.positions[:, 2].min()
    atoms.info.update({"mxene": mxene, "mxene_a": a, "mxene_site": site})
    return atoms


def _largest_remainder(frac: Mapping[str, float], n: int) -> dict[str, int]:
    raw = {k: v * n for k, v in frac.items()}
    counts = {k: int(math.floor(v)) for k, v in raw.items()}
    rest = n - sum(counts.values())
    for k in sorted(raw, key=lambda k: raw[k] - counts[k], reverse=True)[:rest]:
        counts[k] += 1
    return counts


def _anchors(atoms: Atoms, surface: int, mask: np.ndarray | None = None) -> np.ndarray:
    role = atoms.get_array("mx_role")
    surf = atoms.get_array("mx_surface")
    sel = (role == ROLE_T) & (surf == surface)
    if mask is not None:
        sel &= mask
    return np.nonzero(sel)[0]


def assign_terminations(
    atoms: Atoms,
    termination: str | Mapping[str, float],
    surface: int = 1,
    seed: int | None = 0,
    pattern: str = "random",
    mask: np.ndarray | None = None,
) -> dict[int, str]:
    """Choose a termination for every anchor site on one surface.

    Counts follow ``termination`` exactly (largest-remainder rounding).
    ``pattern="random"`` shuffles them with ``seed``; ``pattern="dispersed"``
    places each minority species by farthest-point sampling so that like
    terminations are spread out (an ordered, low-clustering arrangement).
    Returns ``{atom_index: termination}``.
    """
    frac = _normalise(termination)
    idx = _anchors(atoms, surface, mask)
    counts = _largest_remainder(frac, len(idx))
    if pattern == "random":
        labels = [t for t, c in counts.items() for _ in range(c)]
        rng = np.random.default_rng(seed)
        rng.shuffle(labels)
        return dict(zip(idx.tolist(), labels))
    if pattern != "dispersed":
        raise ValueError("pattern must be 'random' or 'dispersed'")
    from ase.geometry import get_distances

    _, D = get_distances(atoms.positions[idx], cell=atoms.cell, pbc=atoms.pbc)
    free = list(range(len(idx)))
    out: dict[int, str] = {}
    majority = max(counts, key=counts.get)
    for t in sorted(counts, key=counts.get):
        if t == majority:
            continue
        chosen: list[int] = []
        for _ in range(counts[t]):
            if not chosen:
                j = free[0]
            else:
                j = max(free, key=lambda f: min(D[f, c] for c in chosen))
            chosen.append(j)
            free.remove(j)
            out[int(idx[j])] = t
    for j in free:
        out[int(idx[j])] = majority
    return out


def _outer_plane(atoms: Atoms, surface: int, mask: np.ndarray | None = None) -> float:
    role = atoms.get_array("mx_role")
    surf = atoms.get_array("mx_surface")
    sel = (role == ROLE_M) & (surf == surface)
    if mask is not None:
        sel &= mask
    z = atoms.positions[sel, 2]
    return float(z.mean())


def _area_per_site(atoms: Atoms, surface: int, mask: np.ndarray | None) -> float:
    n = len(_anchors(atoms, surface, mask))
    return abs(np.linalg.det(atoms.cell[:2, :2])) / max(n, 1)


def apply_terminations(atoms: Atoms, labels: Mapping[int, str]) -> Atoms:
    """Return a copy with the anchor sites in ``labels`` set to new terminations.

    ``labels`` maps anchor atom indices (``mx_role == 2``) to ``"O"``,
    ``"OH"``, ``"F"``, ``"Cl"`` or ``"bare"``. Heights are recomputed from
    the bond-length table and the current in-plane cell, so this also works
    on a strained MXene inside a heterostructure. Bare sites are kept as
    ghost entries in ``atoms.info["mx_bare_sites"]`` so they can be filled
    again later.
    """
    out = atoms.copy()
    role = out.get_array("mx_role")
    surf = out.get_array("mx_surface")
    M = out[int(np.nonzero(role == ROLE_M)[0][0])].symbol
    site = out.info.get("mxene_site", "fcc")
    layer = out.get_array("layer") if "layer" in out.arrays else None
    keep = np.ones(len(out), dtype=bool)
    new_h: list[tuple[np.ndarray, int, int]] = []
    bare_sites = list(out.info.get("mx_bare_sites", []))

    # existing hydroxyl H attached to each anchor
    h_idx = np.nonzero(role == ROLE_H)[0]

    for i, t in labels.items():
        if role[i] != ROLE_T:
            raise ValueError(f"atom {i} is not a termination anchor")
        s = int(surf[i])
        lmask = None if layer is None else (layer == layer[i])
        a_eff = math.sqrt(2 * _area_per_site(out, s, lmask) / math.sqrt(3))
        z0 = _outer_plane(out, s, lmask)
        # drop the old H, if any
        for j in h_idx:
            if (
                keep[j]
                and surf[j] == s
                and (lmask is None or lmask[j])
                and np.linalg.norm(out.positions[j, :2] - out.positions[i, :2]) < 0.3
            ):
                keep[j] = False
        if t == "bare":
            keep[i] = False
            bare_sites.append([*out.positions[i, :2].tolist(), s])
            continue
        hgt = termination_height(M, t, a_eff, site)
        out.positions[i, 2] = z0 + s * hgt
        out[i].symbol = "O" if t == "OH" else t
        if t == "OH":
            new_h.append((out.positions[i] + [0, 0, s * _OH], s, i))

    tags_layer = layer
    out = out[keep]
    if new_h:
        extra = Atoms(["H"] * len(new_h), positions=[p for p, _, _ in new_h])
        extra.set_array("mx_role", np.full(len(new_h), ROLE_H, dtype=int))
        extra.set_array("mx_surface", np.array([s for _, s, _ in new_h], dtype=int))
        for name in out.arrays:
            if name in ("numbers", "positions", "mx_role", "mx_surface"):
                continue
            src = atoms.arrays[name]
            vals = np.array([src[i] for _, _, i in new_h])
            extra.set_array(name, vals)
        out += extra
    out.info["mx_bare_sites"] = bare_sites
    del tags_layer
    return out


def termination_counts(atoms: Atoms, surface: int | None = None) -> dict[str, int]:
    """Count terminations (``O``, ``OH``, ``F``, ``Cl``) on one or both surfaces."""
    role = atoms.get_array("mx_role")
    surf = atoms.get_array("mx_surface")
    out: dict[str, int] = {}
    for i in np.nonzero(role == ROLE_T)[0]:
        if surface is not None and surf[i] != surface:
            continue
        t = atoms[i].symbol
        hxy = atoms.positions[(role == ROLE_H) & (surf == surf[i]), :2]
        if t == "O" and len(hxy) and np.min(np.linalg.norm(hxy - atoms.positions[i, :2], axis=1)) < 0.3:
            t = "OH"
        out[t] = out.get(t, 0) + 1
    return out


def terminate_interface(
    atoms: Atoms,
    termination: str | Mapping[str, float],
    surface: str = "both",
    seed: int | None = 0,
    pattern: str = "random",
) -> Atoms:
    """Re-terminate the MXene inside a heterostructure (``layer == 0``).

    Build the interface from a uniformly terminated primitive MXene, then
    call this to get mixed, random or reported terminations on the strained
    supercell. ``surface`` is ``"interface"`` (the side facing the
    framework), ``"outer"`` or ``"both"``. Pass the same ``seed`` to get the
    same pattern for every registry.
    """
    mask = None
    if "layer" in atoms.arrays:
        mask = atoms.get_array("layer") == 0
    sides = {"interface": (1,), "outer": (-1,), "both": (-1, 1)}[surface]
    labels: dict[int, str] = {}
    for k, s in enumerate(sides):
        sd = None if seed is None else seed + k
        labels.update(assign_terminations(atoms, termination, surface=s, seed=sd, pattern=pattern, mask=mask))
    return apply_terminations(atoms, labels)


__all__.append("terminate_interface")
