"""Registry and interlayer-distance scans with ML potentials (or any ASE calculator).

The scan keeps both layers rigid, which is how the stacking registry is
usually mapped: it is fast and isolates the interfacial term. Relax the best
few registries afterwards with :func:`relax_interface`, and treat the ML
ranking as a filter for DFT, not a result. Universal potentials are known
to have errors for open-shell metal sites, and their dispersion treatment
(D3 added on top, or learned) matters a lot at a van der Waals interface.
"""

from __future__ import annotations

from collections.abc import Callable, Iterable, Sequence
from dataclasses import dataclass, field

import numpy as np
from ase import Atoms
from ase.calculators.calculator import Calculator, all_changes

from .build import registry_shifts, split_layers, stack
from .interface import Match

__all__ = [
    "CommitteeScan",
    "InterlayerLJ",
    "ScanPoint",
    "ScanResult",
    "get_calculator",
    "committee_scan",
    "registry_scan",
    "relax_interface",
]

EV_PER_A2_TO_J_PER_M2 = 16.02176634


def get_calculator(name: str, **kwargs):
    """ASE calculator by short name.

    ``"mace-mp"`` (``pip install mace-torch``; D3(BJ) dispersion on by
    default), ``"uma"`` (``pip install fairchem-core``; needs access to the
    UMA weights), ``"lj"`` (:class:`InterlayerLJ`, a toy for tests and
    tutorials only). Uses ``reticore.calc.ml.get_calculator`` for other
    names when reticore is installed.
    """
    key = name.lower()
    if key in {"mace", "mace-mp", "mace_mp"}:
        from mace.calculators import mace_mp

        return mace_mp(**({"model": "medium", "dispersion": True, "default_dtype": "float64"} | kwargs))
    if key == "uma":
        from fairchem.core import FAIRChemCalculator, pretrained_mlip

        model = kwargs.pop("model", "uma-s-1p1")
        task = kwargs.pop("task_name", "omat")
        device = kwargs.pop("device", "cpu")
        return FAIRChemCalculator(pretrained_mlip.get_predict_unit(model, device=device), task_name=task)
    if key in {"lj", "interlayer-lj"}:
        return InterlayerLJ(**kwargs)
    try:
        from reticore.calc.ml import get_calculator as rc_get
    except ImportError:
        raise ValueError(f"unknown calculator {name!r}; pass an ASE calculator object") from None
    return rc_get(name, **kwargs)


class InterlayerLJ(Calculator):
    """Toy Lennard-Jones acting only *between* layers (``layer`` array).

    Intralayer interactions are zero, so an isolated layer has zero energy
    and the interface energy is the interlayer term alone. It gives a
    qualitatively sensible binding curve and registry map at no cost, which
    is what the tests and tutorials need. It is not a model of any real
    interface; do not report numbers from it.
    """

    implemented_properties = ["energy", "forces"]

    def __init__(self, sigma: float = 3.2, epsilon: float = 0.003, rc: float = 10.0, **kw):
        super().__init__(**kw)
        self.sigma, self.epsilon, self.rc = sigma, epsilon, rc

    def calculate(self, atoms=None, properties=("energy",), system_changes=all_changes):
        super().calculate(atoms, properties, system_changes)
        a = self.atoms
        f = np.zeros((len(a), 3))
        e = 0.0
        if "layer" in a.arrays and len(np.unique(a.get_array("layer"))) > 1:
            from ase.neighborlist import neighbor_list

            lay = a.get_array("layer")
            i, j, d, D = neighbor_list("ijdD", a, self.rc)
            sel = lay[i] != lay[j]
            i, j, d, D = i[sel], j[sel], d[sel], D[sel]
            sr6 = (self.sigma / d) ** 6
            src6 = (self.sigma / self.rc) ** 6
            e = 0.5 * float(np.sum(4 * self.epsilon * (sr6**2 - sr6) - 4 * self.epsilon * (src6**2 - src6)))
            dedr = 4 * self.epsilon * (-12 * sr6**2 + 6 * sr6) / d
            fij = (dedr / d)[:, None] * D  # D = r_j - r_i, so this is the force on i
            np.add.at(f, i, fij)
        self.results = {"energy": e, "forces": f}


def _energy(atoms: Atoms, calc) -> float:
    a = atoms.copy()
    a.calc = calc
    return float(a.get_potential_energy())


@dataclass
class ScanPoint:
    shift: tuple[float, float]
    distance: float
    energy: float
    binding: float
    """(E_int - E_bottom - E_top) / area, eV/A^2 (negative = bound)."""

    @property
    def binding_J_m2(self) -> float:
        return self.binding * EV_PER_A2_TO_J_PER_M2


@dataclass
class ScanResult:
    points: list[ScanPoint]
    e_bottom: float
    e_top: float
    area: float
    meta: dict = field(default_factory=dict)

    @property
    def best(self) -> ScanPoint:
        return min(self.points, key=lambda p: p.energy)

    def table(self) -> list[dict]:
        return [
            {
                "shift_x": p.shift[0],
                "shift_y": p.shift[1],
                "distance": p.distance,
                "energy_eV": p.energy,
                "binding_meV_A2": 1000 * p.binding,
                "binding_J_m2": p.binding_J_m2,
            }
            for p in self.points
        ]

    def registry_map(self, distance: float | None = None) -> np.ndarray:
        """(n_shift, 3) array of x, y, binding (meV/A^2) at one distance (default: best)."""
        d = self.best.distance if distance is None else distance
        pts = [p for p in self.points if abs(p.distance - d) < 1e-6]
        return np.array([[p.shift[0], p.shift[1], 1000 * p.binding] for p in pts])

    def corrugation(self) -> float:
        """Spread of the binding energy over registries at the best distance (meV/A^2)."""
        m = self.registry_map()
        return float(np.ptp(m[:, 2])) if len(m) else 0.0

    def optimal_distance(self) -> float:
        """Parabola-refined optimum of the binding curve at the best registry."""
        b = self.best
        pts = sorted((p for p in self.points if np.allclose(p.shift, b.shift)), key=lambda p: p.distance)
        d = np.array([p.distance for p in pts])
        e = np.array([p.energy for p in pts])
        k = int(np.argmin(e))
        if 0 < k < len(d) - 1:
            c2, c1, _ = np.polyfit(d[k - 1 : k + 2], e[k - 1 : k + 2], 2)
            if c2 > 0:
                return float(-c1 / (2 * c2))
        return float(d[k])


def registry_scan(
    bottom: Atoms,
    top: Atoms,
    match: Match,
    calc,
    distances: Iterable[float] = (2.8, 3.0, 3.2, 3.4, 3.6, 3.9),
    n: int = 4,
    shifts: Sequence[Sequence[float]] | None = None,
    over: str = "primitive",
    prepare: Callable[[Atoms], Atoms] | None = None,
    progress: Callable[[int, int], None] | None = None,
    **stack_kw,
) -> ScanResult:
    """Rigid scan of in-plane registry and interlayer distance.

    ``prepare`` is applied to each built cell before the energy call (for
    example, ``lambda a: terminate_interface(a, "hf", seed=1)`` for a
    mixed-termination MXene; use the same seed for every point so the
    termination pattern is fixed). Reference energies of the isolated
    layers are taken in the same cell as the interface.
    """
    if shifts is None:
        shifts = registry_shifts(bottom, match, n=n, over=over)
    shifts = [tuple(float(x) for x in s) for s in shifts]
    distances = [float(d) for d in distances]
    ref = stack(bottom, top, match, distance=distances[0], shift=shifts[0], **stack_kw)
    if prepare:
        ref = prepare(ref)
    lb, lt = split_layers(ref)
    e_b = _energy(lb, calc)
    e_t = _energy(lt, calc)
    area = float(abs(np.linalg.det(ref.cell[:2, :2])))
    pts: list[ScanPoint] = []
    total = len(shifts) * len(distances)
    for s in shifts:
        for d in distances:
            at = stack(bottom, top, match, distance=d, shift=s, **stack_kw)
            if prepare:
                at = prepare(at)
            e = _energy(at, calc)
            pts.append(ScanPoint(s, d, e, (e - e_b - e_t) / area))
            if progress:
                progress(len(pts), total)
    return ScanResult(pts, e_b, e_t, area, {"n_atoms": len(ref), "over": over})


@dataclass
class CommitteeScan:
    """The same registry scan with several potentials, and how much they agree."""

    results: dict[str, ScanResult]
    threshold: float = 1.0
    """Spread of the binding energy (meV/A^2) above which a point is flagged."""

    def _binding(self) -> np.ndarray:
        return np.array([[1000 * p.binding for p in r.points] for r in self.results.values()])

    @property
    def points(self) -> list[ScanPoint]:
        return next(iter(self.results.values())).points

    @property
    def mean(self) -> np.ndarray:
        """Mean binding energy per scan point (meV/A^2)."""
        return self._binding().mean(axis=0)

    @property
    def std(self) -> np.ndarray:
        """Spread (sample standard deviation) per scan point (meV/A^2)."""
        return self._binding().std(axis=0, ddof=1)

    def best_shifts(self) -> dict[str, tuple[float, float]]:
        return {k: r.best.shift for k, r in self.results.items()}

    def agree(self) -> bool:
        """True when every potential puts the best registry at the same shift."""
        b = list(self.best_shifts().values())
        return all(np.allclose(x, b[0]) for x in b[1:])

    def rank_correlation(self) -> float:
        """Smallest Spearman correlation between two potentials over the registries.

        Uses the binding at each potential's own best distance, so a shared
        offset or a shifted binding curve does not count as disagreement.
        """
        maps = [r.registry_map()[:, 2] for r in self.results.values()]
        if len(maps[0]) < 3:
            return float("nan")
        ranks = [np.argsort(np.argsort(m)) for m in maps]
        return float(min(np.corrcoef(a, b)[0, 1] for i, a in enumerate(ranks) for b in ranks[i + 1 :]))

    def flagged(self) -> list[int]:
        """Indices of scan points whose spread exceeds ``threshold``."""
        return [int(i) for i in np.flatnonzero(self.std > self.threshold)]

    def dft_candidates(self, k: int = 2) -> list[tuple[float, float]]:
        """Registries worth a DFT check: each potential's ``k`` best, without duplicates.

        When the potentials agree this is ``k`` shifts; when they do not, the
        union keeps every registry one of them prefers.
        """
        out: list[tuple[float, float]] = []
        for r in self.results.values():
            m = r.registry_map()
            for x, y, _ in m[np.argsort(m[:, 2])][:k]:
                if not any(np.allclose((x, y), s) for s in out):
                    out.append((float(x), float(y)))
        return out

    def table(self) -> list[dict]:
        mean, std = self.mean, self.std
        rows = []
        for i, p in enumerate(self.points):
            row = {
                "shift_x": p.shift[0],
                "shift_y": p.shift[1],
                "distance": p.distance,
                "binding_mean_meV_A2": float(mean[i]),
                "binding_std_meV_A2": float(std[i]),
                "flag": bool(std[i] > self.threshold),
            }
            row |= {f"binding_{k}_meV_A2": 1000 * r.points[i].binding for k, r in self.results.items()}
            rows.append(row)
        return rows

    def summary(self) -> dict:
        return {
            "potentials": list(self.results),
            "threshold_meV_A2": self.threshold,
            "best_shifts": {k: list(v) for k, v in self.best_shifts().items()},
            "optimal_distances": {k: r.optimal_distance() for k, r in self.results.items()},
            "agree_on_best": self.agree(),
            "rank_correlation": self.rank_correlation(),
            "n_flagged": len(self.flagged()),
            "max_std_meV_A2": float(self.std.max()),
            "dft_candidates": [list(s) for s in self.dft_candidates()],
        }


def committee_scan(
    bottom: Atoms, top: Atoms, match: Match, calcs: dict, threshold: float = 1.0, **kwargs
) -> CommitteeScan:
    """Run :func:`registry_scan` with every potential in ``calcs`` on the same grid.

    ``calcs`` maps a name to an ASE calculator or to a name for
    :func:`get_calculator`. Disagreement between potentials is a cheap
    warning that a registry ranking is outside what they learned (open-shell
    metal sites, unusual terminations): see :meth:`CommitteeScan.agree`,
    :meth:`CommitteeScan.flagged` and :meth:`CommitteeScan.dft_candidates`.
    """
    if len(calcs) < 2:
        raise ValueError("a committee needs at least two potentials")
    if kwargs.get("shifts") is None:
        kwargs["shifts"] = registry_shifts(
            bottom, match, n=kwargs.pop("n", 4), over=kwargs.get("over", "primitive")
        )
    results = {}
    for name, calc in calcs.items():
        if isinstance(calc, str):
            calc = get_calculator(calc)
        results[name] = registry_scan(bottom, top, match, calc, **kwargs)
    return CommitteeScan(results, threshold)


@dataclass
class RelaxedInterface:
    atoms: Atoms
    energy: float
    binding: float
    converged: bool
    e_bottom: float
    e_top: float


def relax_interface(
    atoms: Atoms,
    calc,
    fmax: float = 0.05,
    steps: int = 500,
    fix_bottom_layers: int = 0,
    relax_references: bool = True,
    optimizer: str = "FIRE",
) -> RelaxedInterface:
    """Relax a heterostructure (fixed cell) and report the binding energy.

    ``fix_bottom_layers`` freezes that many of the lowest atomic planes of
    the MXene (by z, within 0.5 A), mimicking a thicker support. With
    ``relax_references`` the isolated layers are relaxed separately (in the
    same cell), giving an adhesion energy that includes deformation;
    otherwise they are evaluated frozen at the interface geometry.
    """
    from ase.constraints import FixAtoms
    from ase.optimize import BFGS, FIRE

    Opt = {"FIRE": FIRE, "BFGS": BFGS}[optimizer.upper()]

    def _fix(a: Atoms) -> Atoms:
        if fix_bottom_layers <= 0 or "layer" not in a.arrays:
            return a
        z = a.positions[:, 2]
        bot = np.nonzero(a.get_array("layer") == 0)[0]
        if len(bot) == 0:
            return a
        planes = np.unique(np.round(z[bot] / 0.5) * 0.5)
        cut = planes[min(fix_bottom_layers, len(planes)) - 1] + 0.25
        a.set_constraint(FixAtoms(indices=bot[z[bot] <= cut]))
        return a

    def _relax(a: Atoms) -> tuple[Atoms, float, bool]:
        a = _fix(a.copy())
        a.calc = calc
        opt = Opt(a, logfile=None)
        conv = bool(opt.run(fmax=fmax, steps=steps))
        return a, float(a.get_potential_energy()), conv

    rel, e, conv = _relax(atoms)
    lb, lt = split_layers(rel)
    if relax_references:
        _, eb, cb = _relax(lb)
        _, et, ct = _relax(lt)
        conv = conv and cb and ct
    else:
        eb, et = _energy(lb, calc), _energy(lt, calc)
    area = float(abs(np.linalg.det(rel.cell[:2, :2])))
    return RelaxedInterface(rel, e, (e - eb - et) / area, conv, eb, et)


__all__ += ["RelaxedInterface", "EV_PER_A2_TO_J_PER_M2"]
