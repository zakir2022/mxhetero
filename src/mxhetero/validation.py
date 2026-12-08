"""The validation and showcase calculation sets, written as server job bundles.

Each function writes one bundle (see :mod:`mxhetero.jobs`). Together they
cover the validation plan:

``library``
    E(a) scans of every MXene and termination in the library, to replace
    the starting lattice constants with values from your own DFT settings.
``benchmark``
    Graphene and C2N on Ti3C2T2 (T = O, OH, F): binding energy, charge
    transfer and work function against published MXene/graphene and
    MXene/C2N results.
``convergence``
    One interface built at several supercell sizes and strain levels, to
    show that the binding energy and charge transfer are converged.
``showcase``
    COF-366-Co on Ti3C2O2 and Ti3C2(OH)2 with the HER and CO2RR-to-CO
    intermediates, supported and free-standing, plus the gas references:
    the support shift of ``dG(*H)``, ``dG(*COOH)`` and ``dG(*CO)``.

All structures are generated here from the library, so the bundles are
reproducible from the package alone. Interlayer distances and registries
default to 3.2 A and zero shift; run the bundle's ML ``prescan`` first (on a
GPU machine) and rebuild with ``registry=...`` to start the DFT from the
ML-preferred registry.
"""

from __future__ import annotations

import json
from collections.abc import Sequence
from pathlib import Path

import numpy as np
from ase import Atoms

from . import __version__
from .build import best_match, match_layers, stack
from .dft import kpoint_grid, write_slab
from .interface import STIFFNESS_2D, pareto_front
from .jobs import Job, ServerConfig, write_bundle
from .layers import c2n, cof366, graphene
from .mxene import MXENES, build_mxene, lattice_constant

__all__ = [
    "benchmark_bundle",
    "convergence_bundle",
    "gas_molecules",
    "library_bundle",
    "showcase_bundle",
    "write_all",
]

_TOP = {
    "graphene": (graphene, STIFFNESS_2D["graphene"], 0.01, 30),
    "c2n": (c2n, STIFFNESS_2D["c2n"], 0.03, 4),
}


def _gamma(atoms: Atoms) -> bool:
    return kpoint_grid(atoms) == (1, 1, 1)


def _write(root: Path, name: str, atoms: Atoms, code: str, task: str, jobs: list, **kw) -> str:
    write_slab(atoms, root / name, code=code, task=task, **kw)
    post = []
    if task == "scf" and code == "vasp":
        post = [
            "# Bader charges (needs the Henkelman bader code and chgsum.pl)",
            "if command -v bader >/dev/null; then chgsum.pl AECCAR0 AECCAR2 >/dev/null 2>&1 && "
            "bader CHGCAR -ref CHGCAR_sum > bader.log 2>&1 || true; fi",
        ]
    jobs.append(Job(name, code, task, gamma_only=_gamma(atoms), post=post,
                    metadata={"formula": atoms.get_chemical_formula(), "n_atoms": len(atoms)}))  # fmt: skip
    return name


def gas_molecules() -> dict[str, Atoms]:
    """H2, H2O, CO and CO2 in a 15 A box (for CHE references)."""
    from ase.build import molecule

    out = {}
    for name in ("H2", "H2O", "CO", "CO2"):
        m = molecule(name)
        m.cell = [15.0, 15.5, 16.0]
        m.pbc = True
        m.center()
        out[name] = m
    return out


def _gas_jobs(root: Path, code: str, jobs: list) -> dict[str, str]:
    names = {}
    for name, m in gas_molecules().items():
        names[name] = _write(root, f"gas/{name}", m, code, "relax", jobs, dipole=False, kpts=(1, 1, 1))
    return names


# ----------------------------------------------------------------------------- library


def library_bundle(
    root: str | Path,
    mxenes: Sequence[str] = MXENES,
    terminations: Sequence[str] = ("O", "OH", "F", "bare"),
    strains: Sequence[float] = (-0.03, -0.02, -0.01, 0.0, 0.01, 0.02, 0.03),
    code: str = "vasp",
    config: ServerConfig | None = None,
) -> Path:
    """E(a) scans (fixed a, relaxed atoms) for the MXene library."""
    root = Path(root)
    jobs: list[Job] = []
    groups: dict = {}
    if code == "atk":
        return _atk_library_bundle(root, mxenes, terminations, config)
    for mx in mxenes:
        for t in terminations:
            a0 = lattice_constant(mx, t)
            names, avals = [], []
            for s in strains:
                a = round(a0 * (1 + s), 4)
                slab = build_mxene(mx, t, a=a)
                n = _write(root, f"{mx}_{t}/a_{a:.4f}", slab, code, "relax", jobs, kpt_density=40.0)
                names.append(n)
                avals.append(a)
            groups[f"{mx}_{t}"] = {
                "kind": "lattice",
                "jobs": names,
                "a": avals,
                "mxene": mx,
                "termination": t,
            }
    readme = _readme(
        "MXene library lattice constants",
        f"{len(jobs)} small slab relaxations ({len(groups)} MXene/termination pairs x {len(strains)} lattice constants).",
        "Run `mxhetero collect .` when done: it fits E(a) and writes `lattice_table.json`. "
        "Load it with `mxhetero.mxene.load_lattice_table('lattice_table.json')` (or the "
        "`--lattice-table` CLI option) before building interfaces, so every later bundle uses "
        "your own relaxed lattice constants.",
    )
    return write_bundle(root, jobs, config, "library", readme, groups)


def _atk_library_bundle(root: Path, mxenes, terminations, config) -> Path:
    """QuantumATK relaxes the in-plane cell directly (c axis fixed): one job per
    MXene/termination instead of a seven-point E(a) scan."""
    jobs: list[Job] = []
    groups: dict = {}
    for mx in mxenes:
        for t in terminations:
            slab = build_mxene(mx, t, a=lattice_constant(mx, t))
            n = _write(root, f"{mx}_{t}/cellrelax", slab, "atk", "cellrelax", jobs, kpt_density=40.0)
            groups[f"{mx}_{t}"] = {"kind": "cellrelax", "job": n, "mxene": mx, "termination": t}
    readme = _readme(
        "MXene library lattice constants (QuantumATK)",
        f"{len(jobs)} in-plane cell relaxations (c axis fixed), one per MXene/termination pair.",
        "Run `mxhetero collect .` when done: it reads the relaxed cells and writes "
        "`lattice_table.json`. Load it with `mxhetero.mxene.load_lattice_table('lattice_table.json')` "
        "(or the `--lattice-table` CLI option) before building interfaces.",
    )
    return write_bundle(root, jobs, config, "library", readme, groups)


# ----------------------------------------------------------------------------- benchmark


def _interface_group(root: Path, tag: str, hetero: Atoms, code: str, task: str, jobs: list) -> dict:
    from .build import split_layers

    b, t = split_layers(hetero)
    for part in (b, t):
        part.info = dict(hetero.info)
    g = {
        "kind": "interface",
        "interface": _write(root, f"{tag}/interface", hetero, code, task, jobs),
        "mxene": _write(root, f"{tag}/mxene", b, code, task, jobs),
        "framework": _write(root, f"{tag}/framework", t, code, task, jobs),
        "area": float(abs(np.linalg.det(hetero.cell[:2, :2]))),
        "match": hetero.info.get("match"),
    }
    return g


def benchmark_bundle(
    root: str | Path,
    top: str = "graphene",
    supports: Sequence[tuple[str, str]] = (("Ti3C2", "O"), ("Ti3C2", "OH"), ("Ti3C2", "F")),
    distance: float = 3.2,
    code: str = "vasp",
    scf: bool = True,
    config: ServerConfig | None = None,
) -> Path:
    """Graphene or C2N on MXenes: relaxed binding energies plus SCF charge/WF runs.

    The SCF runs use the unrelaxed interface geometry; re-run them on the
    relaxed CONTCARs for production numbers (``mxhetero rescf``).
    """
    root = Path(root)
    builder, ytop, maxs, maxdet = _TOP[top]
    layer = builder()
    jobs: list[Job] = []
    groups: dict = {}
    for mx, t in supports:
        sub = build_mxene(mx, t)
        m = best_match(sub, layer, max_strain=maxs, max_top_det=maxdet, stiffness_top=ytop, max_atoms=600)
        h = stack(sub, layer, m, distance=distance)
        tag = f"{top}_on_{mx}{t}"
        groups[tag] = _interface_group(root, tag, h, code, "relax", jobs)
        if scf:
            groups[tag + "_scf"] = _interface_group(root, tag + "_scf", h, code, "scf", jobs)
    readme = _readme(
        f"{top} on MXene benchmark",
        f"{len(jobs)} jobs: for each support, interface + isolated layers (relax), and the same "
        "three as single points that write CHGCAR/LOCPOT for charge transfer and work function.",
        "Compare the binding energies (results.json) and the charge transfer / work function "
        "(docs: Analysis) with the published values listed in the manual's validation chapter.",
    )
    return write_bundle(root, jobs, config, f"benchmark-{top}", readme, groups)


# ----------------------------------------------------------------------------- convergence


def convergence_bundle(
    root: str | Path,
    support: tuple[str, str] = ("Ti3C2", "O"),
    top: str = "graphene",
    n_cells: int = 4,
    code: str = "vasp",
    config: ServerConfig | None = None,
) -> Path:
    """Single points for the same interface at increasing cell size / decreasing strain."""
    root = Path(root)
    builder, ytop, _, _ = _TOP[top]
    layer = builder()
    sub = build_mxene(*support)
    ms = match_layers(sub, layer, max_strain=0.03, max_top_det=49, stiffness_top=ytop, max_atoms=700)
    front = pareto_front(ms)
    # spread the chosen matches over the front
    pick = [front[int(round(k))] for k in np.linspace(0, len(front) - 1, min(n_cells, len(front)))]
    jobs: list[Job] = []
    groups: dict = {}
    seen = set()
    for m in pick:
        if id(m) in seen:
            continue
        seen.add(id(m))
        h = stack(sub, layer, m, distance=3.2)
        tag = f"{top}_{len(h)}atoms_strain{100 * m.max_strain_top:.2f}"
        groups[tag] = _interface_group(root, tag, h, code, "scf", jobs)
    readme = _readme(
        "Supercell and strain convergence",
        f"{len(jobs)} single points: {len(groups)} cells of the same interface from the "
        "fewest-atom match to the lowest-strain one.",
        "Plot E_b (meV/A^2) and the charge transfer against the top-layer strain; the plateau "
        "shows which strain tolerance is safe for production cells.",
    )
    return write_bundle(root, jobs, config, "convergence", readme, groups)


# ----------------------------------------------------------------------------- showcase

_STATE_REFS = {
    # dE for the CHE step from CO2 (+ H+/e- as 1/2 H2), before ZPE/TS corrections
    "*H": {"gas/H2": 0.5},
    "*COOH": {"gas/CO2": 1.0, "gas/H2": 0.5},
    "*CO": {"gas/CO2": 1.0, "gas/H2": 1.0, "gas/H2O": -1.0},
}


def showcase_bundle(
    root: str | Path,
    metal: str = "Co",
    supports: Sequence[tuple[str, str]] = (("Ti3C2", "O"), ("Ti3C2", "OH")),
    reactions: Sequence[str] = ("HER", "CO2RR_CO"),
    distance: float = 3.2,
    registry: dict | None = None,
    max_strain: float = 0.04,
    code: str = "vasp",
    config: ServerConfig | None = None,
    prescan: bool = True,
) -> Path:
    """COF-366-M on MXene supports: support shift of HER/CO2RR intermediates.

    ``registry`` maps a support tag (``"Ti3C2O"``) to ``{"shift": [x, y],
    "distance": d}`` from an ML prescan; missing entries use zero shift and
    ``distance``.

    A square COF cannot match a hexagonal MXene exactly in a small cell, so
    the single-COF-cell matches carry 2-4 % strain on the COF. The bundle
    therefore has two free-standing references: the COF in the same
    strained cell (isolates the electronic effect of the support) and the
    COF in its own cell (adds the strain effect).
    """
    from .sites import supported_intermediates

    root = Path(root)
    cof = cof366(metal)
    jobs: list[Job] = []
    groups: dict = {}
    _gas_jobs(root, code, jobs)
    # free COF in its own cell: clean site and intermediates
    from .sites import _add_adsorbate, _core

    _, _, ads_mod, rx_mod = _core()
    own = cof.copy()
    own.set_array("layer", np.ones(len(own), dtype=int))
    mi = [i for i, a in enumerate(own) if a.symbol == metal][0]
    own_states = ["*"] + [f"*{a}" for rx in reactions for a in rx_mod.get_pathway(rx).adsorbates]
    own_names = {}
    for state in dict.fromkeys(own_states):
        st = "clean" if state == "*" else state.lstrip("*")
        at = own if state == "*" else _add_adsorbate(ads_mod, own, mi, state[1:], np.array([0, 0, 1.0]))
        own_names[state] = _write(root, f"COF366{metal}_free_own_cell/{st}", at, code, "relax", jobs)
    for state in own_names:
        if state != "*":
            groups[f"dE_{state}_own_cell"] = {
                "kind": "dG", "clean": own_names["*"], "ads": own_names[state],
                "refs": _STATE_REFS.get(state, {}), "correction": 0.0,
            }  # fmt: skip
    states_needed: list[str] = ["*"]
    scan_spec = {}
    for mx, t in supports:
        sub = build_mxene(mx, t)
        m = best_match(sub, cof, max_strain=max_strain, max_top_det=1, max_atoms=1000)
        tag = f"{mx}{t}"
        reg = (registry or {}).get(tag, {})
        h = stack(sub, cof, m, distance=reg.get("distance", distance), shift=reg.get("shift", (0.0, 0.0)))
        scan_spec[tag] = {"mxene": mx, "termination": t, "match": m.as_dict()}
        models: dict[str, object] = {}
        for rx in reactions:
            for sm in supported_intermediates(h, rx, metal=metal):
                models.setdefault(sm.state, sm)
        names = {}
        for state, sm in models.items():
            st = "clean" if state == "*" else state.lstrip("*")
            names[(state, "sup")] = _write(
                root, f"COF366{metal}_on_{tag}/{st}", sm.supported, code, "relax", jobs
            )
            names[(state, "free")] = _write(
                root, f"COF366{metal}_free_strained_as_{tag}/{st}", sm.free, code, "relax", jobs
            )
            if state not in states_needed:
                states_needed.append(state)
        from .build import split_layers

        b, _ = split_layers(h)
        b.info = dict(h.info)
        mx_job = _write(root, f"{tag}_alone_in_COFcell", b, code, "relax", jobs)
        groups[f"binding_{tag}"] = {
            "kind": "interface", "interface": names[("*", "sup")], "mxene": mx_job,
            "framework": names[("*", "free")], "area": float(abs(np.linalg.det(h.cell[:2, :2]))),
            "match": m.as_dict(),
        }  # fmt: skip
        for state in models:
            if state == "*":
                continue
            for side in ("sup", "free"):
                groups[f"dE_{state}_{tag}_{side}"] = {
                    "kind": "dG", "clean": names[("*", side)], "ads": names[(state, side)],
                    "refs": _STATE_REFS.get(state, {}), "correction": 0.0,
                }  # fmt: skip
            groups[f"shift_{state}_{tag}"] = {
                "kind": "shift", "free": f"dE_{state}_{tag}_free", "supported": f"dE_{state}_{tag}_sup",
            }  # fmt: skip
        groups[f"charge_{tag}"] = _interface_group(root, f"COF366{metal}_on_{tag}_scf", h, code, "scf", jobs)
        groups[f"charge_{tag}"]["kind"] = "interface"

    if prescan:
        _write_prescan(root, metal, supports, reactions, max_strain, code, scan_spec)
        jobs.insert(0, Job("prescan", "python", "ml-prescan"))
    readme = _readme(
        f"Showcase: COF-366-{metal} on MXene supports",
        f"{len(jobs)} jobs. For each support: the clean site and each intermediate on the "
        "supported COF and on the free COF in the same (strained) cell, the MXene alone in the "
        "same cell, an SCF set for charge transfer and work function, and the gas references.",
        "Optional first step: `cd prescan && sbatch run.sh` (GPU, needs mace-torch) runs the ML "
        "registry and distance scan and rebuilds this bundle at the preferred registry. Then "
        "`./submit_all.sh`. When done, `mxhetero collect .` gives binding energies, the "
        "reaction energies dE (CHE references, no ZPE/TS yet) on both, and their support shift.",
    )
    groups["_states"] = {"kind": "info", "states": states_needed}
    return write_bundle(root, jobs, config, f"showcase-COF366{metal}", readme, groups)


_PRESCAN = '''"""ML registry/distance prescan for the showcase interfaces (mxhetero {version}).

Runs a rigid registry x distance scan with MACE-MP(+D3) for each support,
relaxes the best registry, writes best_registry.json and rebuilds the DFT
inputs of this bundle at that registry.
"""
import json
from pathlib import Path

from mxhetero import build_mxene, cof366, registry_scan, get_calculator
from mxhetero.interface import Match
from mxhetero.build import best_match
from mxhetero.validation import showcase_bundle
from mxhetero.jobs import ServerConfig

SPEC = json.loads(Path("spec.json").read_text())
calc = get_calculator("mace-mp", device=SPEC.get("device", "cuda"))
cof = cof366(SPEC["metal"])
best = {{}}
for tag, s in SPEC["supports"].items():
    sub = build_mxene(s["mxene"], s["termination"])
    m = best_match(sub, cof, max_strain=SPEC["max_strain"], max_top_det=1, max_atoms=1000)
    res = registry_scan(sub, cof, m, calc, distances=(2.8, 3.0, 3.2, 3.4, 3.6, 3.9), n=4)
    b = res.best
    best[tag] = {{"shift": list(b.shift), "distance": round(res.optimal_distance(), 3),
                 "binding_meV_A2": 1000 * b.binding, "corrugation_meV_A2": res.corrugation()}}
    Path(f"scan_{{tag}}.json").write_text(json.dumps(res.table(), indent=1))
    print(tag, best[tag], flush=True)
Path("best_registry.json").write_text(json.dumps(best, indent=2))
cfg = ServerConfig.load("../server.toml")
showcase_bundle("..", metal=SPEC["metal"], supports=[tuple(x) for x in SPEC["support_list"]],
                reactions=SPEC["reactions"], registry=best, max_strain=SPEC["max_strain"],
                code=SPEC["code"], config=cfg, prescan=True)
print("bundle rebuilt at the ML registry")
'''


def _write_prescan(root: Path, metal, supports, reactions, max_strain, code, scan_spec) -> None:
    d = root / "prescan"
    d.mkdir(parents=True, exist_ok=True)
    spec = {
        "metal": metal,
        "supports": scan_spec,
        "support_list": [list(s) for s in supports],
        "reactions": list(reactions),
        "max_strain": max_strain,
        "code": code,
        "device": "cuda",
    }
    (d / "spec.json").write_text(json.dumps(spec, indent=2))
    (d / "run.py").write_text(_PRESCAN.format(version=__version__))


# ----------------------------------------------------------------------------- all


def _readme(title: str, what: str, after: str) -> str:
    return f"""# {title}

Generated by mxhetero {__version__}.

{what}

## Run

1. Copy this folder to the cluster.
2. Edit `server.toml` (scheduler, partition, cores, modules, run commands) and run
   `./configure.sh`, or edit the `run.sh` files directly.
3. VASP only: `export VASP_PP_PATH=/path/to/potentials` (the folder that holds `potpaw_PBE`).
   QuantumATK: put the site's module (e.g. `quantumatk`) under `modules` in `server.toml`;
   each job runs `atkpython atk.py` and writes `atk_result.json`.
4. `./submit_all.sh` and check progress with `./status.sh`. Re-running `submit_all.sh`
   only resubmits unfinished jobs.

## After

{after}

Every job folder has `mxhetero.json` (settings and the structure's provenance) and, for
VASP, `order.txt` (POSCAR order -> build order) and `layers.txt` (layer of each atom).
"""


def write_all(root: str | Path, code: str = "vasp", config: ServerConfig | None = None) -> dict[str, Path]:
    """Write every validation bundle under ``root``."""
    root = Path(root)
    out = {
        "01_library": library_bundle(root / "01_library", code=code, config=config),
        "02_benchmark_graphene": benchmark_bundle(
            root / "02_benchmark_graphene", "graphene", code=code, config=config
        ),
        "03_benchmark_c2n": benchmark_bundle(root / "03_benchmark_c2n", "c2n", code=code, config=config),
        "04_convergence": convergence_bundle(root / "04_convergence", code=code, config=config),
        "05_showcase": showcase_bundle(root / "05_showcase", code=code, config=config),
    }
    return out
