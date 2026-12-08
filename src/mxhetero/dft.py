"""DFT inputs for heterostructure slabs: dispersion, dipole correction, references.

Writers follow the ``reticore.calc`` signatures and use reticore when it is
installed (VASP and Quantum ESPRESSO); otherwise a bundled copy is used.
Slab-specific settings are added here:

* Dispersion: D3(BJ) by default, D4 on request (VASP ``IVDW = 13``, CP2K
  via its DFT-D4 library build). QE uses ``vdw_corr = "dft-d3"`` with
  ``dftd3_version = 4`` (BJ damping).
* Dipole correction along z, centred on the slab, so that the asymmetric
  interface does not create an artificial field (VASP ``LDIPOL``/``IDIPOL``,
  QE ``tefield``/``dipfield``, CP2K ``SURFACE_DIPOLE_CORRECTION``).
* A reference set: the interface plus each isolated layer in the same
  cell, for binding energies and charge-density differences.

POTCARs and pseudopotentials are not shipped. Review the defaults (cut-off,
smearing, Hubbard U, spin) for your system before production runs.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
from ase import Atoms

from . import _writers
from .build import split_layers

__all__ = [
    "DISPERSION",
    "kpoint_grid",
    "slab_dipole_center",
    "write_interface_set",
    "write_slab",
]

#: VASP IVDW codes.
DISPERSION = {"D3BJ": 12, "D3": 11, "D4": 13, "none": None}

_3D = {"Sc", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn"}
#: Initial moments for framework metals, set for M(II)-N4 porphyrin-like sites
#: (Mn S=5/2, Fe S=1, Co S=1/2, Ni S=0, Cu S=1/2). Check other spin states.
_INIT_MAG = {"Mn": 5.0, "Fe": 2.0, "Co": 1.0, "Ni": 0.0, "Cu": 1.0, "Cr": 4.0, "V": 3.0}


def _backend(code: str):
    if code in ("vasp", "qe"):
        try:
            from reticore import calc as rc  # type: ignore

            return rc
        except ImportError:
            pass
    return _writers


def kpoint_grid(atoms: Atoms, density: float = 25.0) -> tuple[int, int, int]:
    """Gamma-centred grid, ``n_i = ceil(density / |a_i|)`` in-plane and 1 along z."""
    L = atoms.cell.lengths()
    return (max(1, math.ceil(density / L[0])), max(1, math.ceil(density / L[1])), 1)


def slab_dipole_center(atoms: Atoms) -> list[float]:
    """Fractional centre of the slab (for VASP DIPOL); the jump sits mid-vacuum."""
    z = atoms.get_scaled_positions(wrap=True)[:, 2]
    # unwrap around the largest gap
    zs = np.sort(z)
    gaps = np.diff(np.concatenate([zs, [zs[0] + 1]]))
    k = int(np.argmax(gaps))
    lo, hi = zs[(k + 1) % len(zs)], zs[k]
    if hi < lo:
        hi += 1
    c = (0.5 * (lo + hi)) % 1.0
    return [0.5, 0.5, round(float(c), 4)]


def _magmoms(atoms: Atoms) -> np.ndarray:
    layer = atoms.get_array("layer") if "layer" in atoms.arrays else np.zeros(len(atoms), int)
    m = np.zeros(len(atoms))
    for i, a in enumerate(atoms):
        if a.symbol in _3D and layer[i] != 0:
            m[i] = _INIT_MAG.get(a.symbol, 1.0)
        elif layer[i] == 0 and a.symbol in _3D | {"Nb", "Mo"}:
            m[i] = 0.5
    return m


def write_slab(
    atoms: Atoms,
    directory: str | Path,
    code: str = "vasp",
    task: str = "relax",
    dispersion: str = "D3BJ",
    dipole: bool = True,
    kpts: tuple[int, int, int] | None = None,
    kpt_density: float = 25.0,
    charge: int = 0,
    unpaired: int | None = None,
    extra: dict | None = None,
    pseudopotentials: dict | None = None,
) -> Path:
    """Write one slab calculation.

    ``task`` is ``"relax"`` (ions only, fixed cell), ``"scf"`` (single
    point that also writes the charge density and local potential for
    Bader, charge-difference and work-function analysis) or ``"cellrelax"``
    (in-plane cell relaxation: ``cell_dofree = "2Dxy"`` in QE, a fixed c
    axis in QuantumATK; use an E(a) scan with VASP).
    ``extra`` overrides INCAR tags (VASP), ``input_data`` sections (QE), is
    a dict of CP2K settings (``cutoff``, ``basis``, ``potential``) or of
    :data:`reticore.calc.ATK_DEFAULTS` overrides (QuantumATK).

    QuantumATK (``code="atk"``, needs reticore>=0.3.1) runs LCAO PBE with the
    PseudoDojo Medium basis and D3(BJ); the dipole correction becomes Neumann
    boundary conditions at both vacuum ends.
    """
    d = Path(directory)
    d.mkdir(parents=True, exist_ok=True)
    kpts = kpts or kpoint_grid(atoms, kpt_density)
    if dispersion not in DISPERSION:
        raise ValueError(f"dispersion must be one of {list(DISPERSION)}")
    if code == "vasp":
        incar = {"ISYM": 0, "ISPIN": 2, "NELM": 200, "ALGO": "Normal"}
        if DISPERSION[dispersion]:
            incar["IVDW"] = DISPERSION[dispersion]
        if dipole:
            dc = slab_dipole_center(atoms)
            incar.update({"LDIPOL": ".TRUE.", "IDIPOL": 3, "DIPOL": " ".join(map(str, dc))})
        if task == "relax":
            incar.update({"IBRION": 2, "ISIF": 2, "NSW": 400, "EDIFFG": -0.03})
        elif task == "scf":
            incar.update({"IBRION": -1, "NSW": 0, "LCHARG": ".TRUE.", "LAECHG": ".TRUE.", "LVHAR": ".TRUE."})
        elif task == "cellrelax":
            raise ValueError(
                "standard VASP cannot relax only the in-plane cell of a slab; "
                "use mxhetero.jobs.lattice_scan_jobs (E vs a) instead"
            )
        else:
            raise ValueError("task must be 'relax', 'scf' or 'cellrelax'")
        incar.update(extra or {})
        mag = _magmoms(atoms)
        be = _backend("vasp")
        be.write_vasp(atoms, d, charge=charge, unpaired=unpaired, incar=incar, kpts=kpts, magmoms=mag)
    elif code == "qe":
        layer_center = slab_dipole_center(atoms)[2]
        calc = {"relax": "relax", "scf": "scf", "cellrelax": "vc-relax"}[task]
        input_data = {
            "control": {"calculation": calc, "tprnfor": True, "tstress": True, "forc_conv_thr": 1e-3},
            "system": {"ecutwfc": 50, "ecutrho": 400, "occupations": "smearing",
                       "smearing": "gaussian", "degauss": 0.005, "nspin": 2},
            "electrons": {"conv_thr": 1e-7, "mixing_beta": 0.2},
        }  # fmt: skip
        if dispersion != "none":
            if dispersion == "D4":
                raise ValueError("QE has no native D4; use D3BJ or VASP/CP2K")
            input_data["system"].update(
                {"vdw_corr": "dft-d3", "dftd3_version": 4 if dispersion == "D3BJ" else 3}
            )
        if dipole:
            emax = (layer_center + 0.5 - 0.025) % 1.0
            input_data["control"]["tefield"] = True
            input_data["control"]["dipfield"] = True
            input_data["system"].update({"edir": 3, "emaxpos": round(emax, 4), "eopreg": 0.05, "eamp": 0.0})
        if task == "cellrelax":
            input_data["cell"] = {"cell_dofree": "2Dxy"}
        for sec, vals in (extra or {}).items():
            input_data.setdefault(sec, {}).update(vals)
        qa = atoms.copy()
        qa.set_initial_magnetic_moments(_magmoms(atoms))
        _backend("qe").write_qe(
            qa, d / "pw.in", pseudopotentials=pseudopotentials, charge=charge,
            unpaired=unpaired, input_data=input_data, kpts=kpts,
        )  # fmt: skip
    elif code == "cp2k":
        _writers.write_cp2k_slab(
            atoms, d / "cp2k.inp", task=task, dispersion=dispersion, dipole=dipole,
            charge=charge, unpaired=unpaired, settings=extra or {},
        )  # fmt: skip
    elif code == "atk":
        if dispersion == "D4":
            raise ValueError("QuantumATK has Grimme D3 only; use D3BJ or D3")
        try:
            from reticore.calc import write_atk
        except ImportError as e:  # pragma: no cover - optional dependency
            raise ImportError("QuantumATK inputs need reticore>=0.3.1: pip install 'mxhetero[atk]'") from e
        write_atk(
            atoms, d / "atk.py", charge=charge, unpaired=unpaired, kpts=kpts, magmoms=_magmoms(atoms),
            task=task, dispersion=dispersion != "none", slab=dipole or task == "cellrelax",
            settings=extra or {},
        )  # fmt: skip
    else:
        raise ValueError("code must be 'vasp', 'qe', 'cp2k' or 'atk'")
    meta = {
        "code": code, "task": task, "dispersion": dispersion, "dipole": dipole,
        "kpts": list(kpts), "charge": charge, "n_atoms": len(atoms),
        "formula": atoms.get_chemical_formula(),
        "info": {k: v for k, v in atoms.info.items() if _jsonable(v)},
    }  # fmt: skip
    (d / "mxhetero.json").write_text(json.dumps(meta, indent=2))
    if "layer" in atoms.arrays:
        np.savetxt(d / "layers.txt", atoms.get_array("layer"), fmt="%d",
                   header="layer of each atom in input order (0 = MXene)")  # fmt: skip
    return d


def _jsonable(v) -> bool:
    try:
        json.dumps(v)
        return True
    except TypeError:
        return False


def write_interface_set(
    atoms: Atoms,
    directory: str | Path,
    code: str = "vasp",
    task: str = "relax",
    references: bool = True,
    **kw,
) -> dict[str, Path]:
    """Interface plus isolated layers in the same cell.

    Writes ``interface/``, ``mxene/`` and ``framework/`` under
    ``directory``. With ``task="scf"`` the three charge densities give the
    charge-density difference and the interface's local potential gives the
    work function; with ``task="relax"`` the references are relaxed in the
    same cell for the binding (adhesion) energy.
    """
    root = Path(directory)
    out = {"interface": write_slab(atoms, root / "interface", code, task, **kw)}
    if references:
        b, t = split_layers(atoms)
        b.info = dict(atoms.info)
        t.info = dict(atoms.info)
        out["mxene"] = write_slab(b, root / "mxene", code, task, **kw)
        out["framework"] = write_slab(t, root / "framework", code, task, **kw)
    return out
