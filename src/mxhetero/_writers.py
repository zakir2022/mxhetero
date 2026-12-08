"""Bundled input writers, used when reticore is not installed.

Signatures match ``reticore.calc`` so that the two are interchangeable.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
from ase import Atoms
from ase.io import write

VASP_DEFAULTS = {
    "PREC": "Accurate",
    "ENCUT": 500,
    "EDIFF": 1e-5,
    "ISMEAR": 0,
    "SIGMA": 0.05,
    "LASPH": ".TRUE.",
    "LREAL": "Auto",
    "LORBIT": 11,
    "LCHARG": ".FALSE.",
    "LWAVE": ".FALSE.",
}


def _species_sorted(atoms: Atoms) -> np.ndarray:
    seen: list[str] = []
    for s in atoms.get_chemical_symbols():
        if s not in seen:
            seen.append(s)
    sym = np.array(atoms.get_chemical_symbols())
    return np.concatenate([np.nonzero(sym == s)[0] for s in seen])


def _fmt(v) -> str:
    if isinstance(v, bool):
        return ".TRUE." if v else ".FALSE."
    return str(v)


def _compress(vals) -> str:
    out, prev, n = [], None, 0
    for v in vals:
        v = round(float(v), 3)
        if v == prev:
            n += 1
        else:
            if prev is not None:
                out.append(f"{n}*{prev}")
            prev, n = v, 1
    if prev is not None:
        out.append(f"{n}*{prev}")
    return " ".join(out)


def write_vasp(
    atoms: Atoms,
    directory,
    metal_index=None,
    unpaired=None,
    charge: int = 0,
    incar: dict | None = None,
    kpts=None,
    magmoms=None,
    ldau=None,
) -> Path:
    """POSCAR, INCAR, KPOINTS and ``order.txt`` (no POTCAR)."""
    d = Path(directory)
    d.mkdir(parents=True, exist_ok=True)
    order = _species_sorted(atoms)
    at = atoms[order]
    write(d / "POSCAR", at, format="vasp", direct=True, sort=False)
    tags = dict(VASP_DEFAULTS)
    tags.update(incar or {})
    if unpaired is not None:
        tags["NUPDOWN"] = unpaired
    if magmoms is not None and int(tags.get("ISPIN", 1)) == 2:
        tags["MAGMOM"] = _compress(np.asarray(magmoms)[order])
    if ldau:
        els = list(dict.fromkeys(at.get_chemical_symbols()))
        tags.update({"LDAU": ".TRUE.", "LDAUTYPE": 2, "LMAXMIX": 4,
                     "LDAUL": " ".join("2" if e in ldau else "-1" for e in els),
                     "LDAUU": " ".join(str(ldau.get(e, 0.0)) for e in els),
                     "LDAUJ": " ".join("0.0" for _ in els)})  # fmt: skip
    head = "# written by mxhetero"
    if charge:
        head += f"; total charge {charge:+d}: set NELECT = sum(ZVAL) - ({charge})"
    lines = [head] + [f"{k} = {_fmt(v)}" for k, v in tags.items()]
    (d / "INCAR").write_text("\n".join(lines) + "\n")
    k = kpts or (1, 1, 1)
    (d / "KPOINTS").write_text(f"Gamma-centred\n0\nGamma\n{k[0]} {k[1]} {k[2]}\n0 0 0\n")
    np.savetxt(d / "order.txt", order, fmt="%d", header="POSCAR atom i = input atom order[i]")
    return d


def write_qe(
    atoms: Atoms,
    path,
    pseudopotentials=None,
    metal_index=None,
    unpaired=None,
    charge: int = 0,
    input_data=None,
    kpts=None,
) -> Path:
    """pw.x input via ASE. Pseudopotential file names default to ``<El>.upf``."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    data = {k: dict(v) for k, v in (input_data or {}).items()}
    sysd = data.setdefault("system", {})
    if charge:
        sysd["tot_charge"] = charge
    if unpaired is not None:
        sysd["tot_magnetization"] = unpaired
    els = sorted(set(atoms.get_chemical_symbols()))
    pp = {e: f"{e}.upf" for e in els} | (pseudopotentials or {})
    write(p, atoms, format="espresso-in", input_data=data, pseudopotentials=pp,
          kpts=tuple(kpts or (1, 1, 1)))  # fmt: skip
    return p


_CP2K_TEMPLATE = """&GLOBAL
  PROJECT {project}
  RUN_TYPE {run_type}
  PRINT_LEVEL LOW
&END GLOBAL
&FORCE_EVAL
  METHOD QS
  &DFT
    BASIS_SET_FILE_NAME BASIS_MOLOPT
    POTENTIAL_FILE_NAME GTH_POTENTIALS
    CHARGE {charge}
    UKS .TRUE.
    MULTIPLICITY {multiplicity}
{dipole}    &MGRID
      CUTOFF {cutoff}
      REL_CUTOFF 60
    &END MGRID
    &QS
      EPS_DEFAULT 1.0E-12
    &END QS
    &SCF
      SCF_GUESS ATOMIC
      EPS_SCF 1.0E-6
      MAX_SCF 50
      &OT
        MINIMIZER DIIS
        PRECONDITIONER FULL_SINGLE_INVERSE
      &END OT
      &OUTER_SCF
        MAX_SCF 20
        EPS_SCF 1.0E-6
      &END OUTER_SCF
    &END SCF
    &XC
      &XC_FUNCTIONAL PBE
      &END XC_FUNCTIONAL
{vdw}    &END XC
{print_}  &END DFT
  &SUBSYS
    &CELL
      A {a}
      B {b}
      C {c}
      PERIODIC XYZ
    &END CELL
    &COORD
{coords}
    &END COORD
{kinds}
  &END SUBSYS
&END FORCE_EVAL
{motion}"""

_VALENCE_GTH = {"H": 1, "C": 4, "N": 5, "O": 6, "F": 7, "Cl": 7, "Ti": 12, "V": 13,
                "Nb": 13, "Mo": 14, "Co": 17, "Fe": 16, "Ni": 18, "Cu": 11, "Mn": 15,
                "Zn": 12, "B": 3, "S": 6}  # fmt: skip


def write_cp2k_slab(
    atoms: Atoms,
    path,
    task: str = "relax",
    dispersion: str = "D3BJ",
    dipole: bool = True,
    charge: int = 0,
    unpaired: int | None = None,
    settings: dict | None = None,
) -> Path:
    """CP2K Quickstep input (Gamma point, OT) for a slab."""
    s = {"cutoff": 500, "basis": "DZVP-MOLOPT-SR-GTH", "potential": "GTH-PBE"} | (settings or {})
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    nel = sum(_VALENCE_GTH.get(a.symbol, 0) for a in atoms) - charge
    if unpaired is None:
        unpaired = nel % 2
    run_type = {"relax": "GEO_OPT", "scf": "ENERGY", "cellrelax": "CELL_OPT"}[task]
    vdw = ""
    if dispersion in ("D3BJ", "D3"):
        typ = "DFTD3(BJ)" if dispersion == "D3BJ" else "DFTD3"
        vdw = (f"      &VDW_POTENTIAL\n        POTENTIAL_TYPE PAIR_POTENTIAL\n"
               f"        &PAIR_POTENTIAL\n          TYPE {typ}\n"
               f"          PARAMETER_FILE_NAME dftd3.dat\n          REFERENCE_FUNCTIONAL PBE\n"
               f"        &END PAIR_POTENTIAL\n      &END VDW_POTENTIAL\n")  # fmt: skip
    elif dispersion == "D4":
        vdw = ("      &VDW_POTENTIAL\n        POTENTIAL_TYPE PAIR_POTENTIAL\n"
               "        &PAIR_POTENTIAL\n          TYPE DFTD4\n          REFERENCE_FUNCTIONAL PBE\n"
               "        &END PAIR_POTENTIAL\n      &END VDW_POTENTIAL\n")  # fmt: skip
    dip = ""
    if dipole:
        dip = "    SURFACE_DIPOLE_CORRECTION .TRUE.\n    SURF_DIP_DIR Z\n"
    print_ = ""
    if task == "scf":
        print_ = ("    &PRINT\n      &E_DENSITY_CUBE\n      &END E_DENSITY_CUBE\n"
                  "      &V_HARTREE_CUBE\n      &END V_HARTREE_CUBE\n    &END PRINT\n")  # fmt: skip
    motion = ""
    if task in ("relax", "cellrelax"):
        motion = "&MOTION\n  &GEO_OPT\n    OPTIMIZER BFGS\n    MAX_ITER 500\n  &END GEO_OPT\n"
        if task == "cellrelax":
            motion += "  &CELL_OPT\n    KEEP_SYMMETRY .FALSE.\n    CONSTRAINT Z\n  &END CELL_OPT\n"
        motion += "&END MOTION\n"
    c = atoms.cell[:]
    coords = "\n".join(
        f"      {a.symbol:2s} {x:14.8f} {y:14.8f} {z:14.8f}" for a, (x, y, z) in zip(atoms, atoms.positions)
    )
    kinds = "\n".join(
        f"    &KIND {e}\n      BASIS_SET {s['basis']}\n      POTENTIAL {s['potential']}-q{_VALENCE_GTH.get(e, 0)}\n    &END KIND"
        for e in sorted(set(atoms.get_chemical_symbols()))
    )
    txt = _CP2K_TEMPLATE.format(
        project=p.stem, run_type=run_type, charge=charge, multiplicity=unpaired + 1,
        dipole=dip, cutoff=s["cutoff"], vdw=vdw, print_=print_,
        a=" ".join(f"{x:.8f}" for x in c[0]), b=" ".join(f"{x:.8f}" for x in c[1]),
        c=" ".join(f"{x:.8f}" for x in c[2]), coords=coords, kinds=kinds, motion=motion,
    )  # fmt: skip
    p.write_text(txt)
    return p
