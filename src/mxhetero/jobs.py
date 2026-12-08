"""Server job bundles: self-contained folders you copy to a cluster and submit.

A bundle is a directory tree with one folder per calculation, each holding
the DFT inputs and a ``run.sh`` for the scheduler, plus at the top:

* ``server.toml``: scheduler, queue, cores, modules and run commands. Edit
  it once; ``configure.sh`` (or ``mxhetero bundle-config``) rewrites every
  ``run.sh`` from it.
* ``submit_all.sh``: submits every job that has not finished yet (a job
  writes ``DONE`` when its code exits normally), so it is safe to re-run.
* ``manifest.json``: what each job is and how results combine (binding
  energies, lattice fits), read by :func:`collect`.

POTCARs are not shipped: ``run.sh`` assembles them on the server from
``$VASP_PP_PATH`` (``potpaw_PBE``) and the element list in ``POTCAR.spec``.
"""

from __future__ import annotations

import json
import os
import shutil
import stat
from collections.abc import Iterable
from dataclasses import asdict, dataclass, field
from pathlib import Path

import numpy as np

__all__ = ["Job", "ServerConfig", "collect", "write_bundle"]

try:  # Python 3.11+
    import tomllib
except ModuleNotFoundError:  # pragma: no cover
    tomllib = None  # type: ignore


@dataclass
class ServerConfig:
    """Scheduler settings. Fill these in for your cluster in ``server.toml``."""

    scheduler: str = "slurm"  # slurm | pbs | none
    partition: str = "normal"
    account: str = ""
    nodes: int = 1
    ntasks_per_node: int = 32
    walltime: str = "48:00:00"
    modules: list[str] = field(default_factory=lambda: ["vasp/6.4"])
    vasp_cmd: str = "mpirun vasp_std"
    vasp_gamma_cmd: str = "mpirun vasp_gam"
    qe_cmd: str = "mpirun pw.x -nk 1"
    cp2k_cmd: str = "mpirun cp2k.psmp"
    atk_cmd: str = 'mpiexec -n "${SLURM_NTASKS:-${NCPUS:-1}}" atkpython'
    bader_cmd: str = "bader"
    chgsum_cmd: str = "chgsum.pl"
    pp_variant: dict[str, str] = field(
        default_factory=lambda: {
            "Ti": "Ti_sv",
            "V": "V_sv",
            "Nb": "Nb_sv",
            "Mo": "Mo_sv",
            "Co": "Co",
            "Fe": "Fe",
            "Ni": "Ni",
            "Cu": "Cu",
        }  # fmt: skip
    )
    """POTCAR variant per element (VASP-recommended semicore for early TMs)."""

    @classmethod
    def load(cls, path: str | Path) -> ServerConfig:
        if tomllib is None:  # pragma: no cover
            raise RuntimeError("reading server.toml needs Python 3.11+")
        data = tomllib.loads(Path(path).read_text())
        return cls(**data.get("server", data))

    def to_toml(self) -> str:
        lines = ["# Edit for your cluster, then run ./configure.sh", "[server]"]
        for k, v in asdict(self).items():
            if isinstance(v, dict):
                continue
            lines.append(f"{k} = {json.dumps(v)}")
        lines.append("")
        lines.append("[server.pp_variant]")
        for k, v in self.pp_variant.items():
            lines.append(f"{k} = {json.dumps(v)}")
        return "\n".join(lines) + "\n"


@dataclass
class Job:
    name: str
    """Relative folder inside the bundle (may contain ``/``)."""
    code: str
    kind: str = "relax"
    gamma_only: bool = False
    post: list[str] = field(default_factory=list)
    """Extra shell lines run after the code (e.g. Bader)."""
    metadata: dict = field(default_factory=dict)


def _header(cfg: ServerConfig, name: str) -> str:
    jn = name.replace("/", "_")[-60:]
    if cfg.scheduler == "slurm":
        h = [
            "#!/bin/bash",
            f"#SBATCH --job-name={jn}",
            f"#SBATCH --partition={cfg.partition}",
            f"#SBATCH --nodes={cfg.nodes}",
            f"#SBATCH --ntasks-per-node={cfg.ntasks_per_node}",
            f"#SBATCH --time={cfg.walltime}",
            "#SBATCH --output=job.%j.out",
        ]
        if cfg.account:
            h.append(f"#SBATCH --account={cfg.account}")
        return "\n".join(h)
    if cfg.scheduler == "pbs":
        h = [
            "#!/bin/bash",
            f"#PBS -N {jn}",
            f"#PBS -q {cfg.partition}",
            f"#PBS -l select={cfg.nodes}:ncpus={cfg.ntasks_per_node}:mpiprocs={cfg.ntasks_per_node}",
            f"#PBS -l walltime={cfg.walltime}",
            "#PBS -j oe",
        ]
        if cfg.account:
            h.append(f"#PBS -A {cfg.account}")
        return "\n".join(h) + "\ncd $PBS_O_WORKDIR"
    return "#!/bin/bash"


def _potcar_lines(cfg: ServerConfig) -> str:
    variants = " ".join(f"{k}={v}" for k, v in cfg.pp_variant.items())
    return f"""# assemble POTCAR from $VASP_PP_PATH/potpaw_PBE (element order from POSCAR line 6)
if [ ! -s POTCAR ]; then
  : "${{VASP_PP_PATH:?set VASP_PP_PATH to the folder that holds potpaw_PBE}}"
  declare -A PPV=({" ".join(f"[{k}]={v}" for k, v in cfg.pp_variant.items())})
  for el in $(sed -n 6p POSCAR); do
    v=${{PPV[$el]:-$el}}
    cat "$VASP_PP_PATH/potpaw_PBE/$v/POTCAR" >> POTCAR
  done
fi
# variants: {variants}"""


def run_script(job: Job, cfg: ServerConfig) -> str:
    lines = [_header(cfg, job.name), "set -e", 'cd "$(dirname "$0")"' if cfg.scheduler == "none" else ""]
    for m in cfg.modules:
        lines.append(f"module load {m}")
    lines.append("rm -f DONE FAILED")
    if job.code == "vasp":
        lines.append(_potcar_lines(cfg))
        cmd = cfg.vasp_gamma_cmd if job.gamma_only else cfg.vasp_cmd
        lines.append(f"{cmd} > vasp.log 2>&1 || {{ touch FAILED; exit 1; }}")
    elif job.code == "qe":
        lines.append(f"{cfg.qe_cmd} -in pw.in > pw.out 2>&1 || {{ touch FAILED; exit 1; }}")
    elif job.code == "cp2k":
        lines.append(f"{cfg.cp2k_cmd} -i cp2k.inp -o cp2k.out || {{ touch FAILED; exit 1; }}")
    elif job.code == "atk":
        lines.append(f"{cfg.atk_cmd} atk.py > atk.log 2>&1 || {{ touch FAILED; exit 1; }}")
    elif job.code == "python":
        lines.append("python run.py > run.log 2>&1 || { touch FAILED; exit 1; }")
    else:
        raise ValueError(job.code)
    lines += job.post
    lines.append("touch DONE")
    return "\n".join(x for x in lines if x is not None) + "\n"


def _chmod_x(p: Path) -> None:
    p.chmod(p.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)


_SUBMIT = """#!/bin/bash
# Submit every job in this bundle that has not finished. Safe to re-run.
# Usage: ./submit_all.sh [subfolder-prefix]
cd "$(dirname "$0")"
SUB={submit}
n=0
while IFS= read -r d; do
  case "$d" in "$1"*) ;; *) continue ;; esac
  if [ -f "$d/DONE" ]; then continue; fi
  if [ -f "$d/SUBMITTED" ] && [ ! -f "$d/FAILED" ]; then continue; fi
  ( cd "$d" && $SUB run.sh && touch SUBMITTED ) && n=$((n+1))
done < jobs.txt
echo "submitted $n job(s)"
"""

_CONFIGURE = """#!/bin/bash
# Rewrite every run.sh from server.toml (needs mxhetero installed on this machine).
cd "$(dirname "$0")"
python -m mxhetero.cli bundle-config .
"""

_STATUS = """#!/bin/bash
# Count finished, failed and pending jobs.
cd "$(dirname "$0")"
done=0; failed=0; pending=0
while IFS= read -r d; do
  if [ -f "$d/DONE" ]; then done=$((done+1));
  elif [ -f "$d/FAILED" ]; then failed=$((failed+1)); echo "FAILED: $d";
  else pending=$((pending+1)); fi
done < jobs.txt
echo "done $done  failed $failed  pending $pending"
"""


def write_bundle(
    root: str | Path,
    jobs: Iterable[Job],
    config: ServerConfig | None = None,
    title: str = "",
    readme: str = "",
    groups: dict | None = None,
) -> Path:
    """Write ``run.sh`` for each job (inputs must already be in place) plus
    the top-level scripts and ``manifest.json``."""
    root = Path(root)
    root.mkdir(parents=True, exist_ok=True)
    cfg = config or ServerConfig()
    jobs = list(jobs)
    for j in jobs:
        d = root / j.name
        if not d.is_dir():
            raise FileNotFoundError(f"job folder {d} has no inputs")
        if j.code == "vasp" and (d / "POSCAR").exists():
            els = (d / "POSCAR").read_text().splitlines()[5].split()
            (d / "POTCAR.spec").write_text("\n".join(els) + "\n")
        p = d / "run.sh"
        p.write_text(run_script(j, cfg))
        _chmod_x(p)
    # helper jobs (code "python", e.g. the ML prescan) are run by hand, not by submit_all
    (root / "jobs.txt").write_text("\n".join(j.name for j in jobs if j.code != "python") + "\n")
    submit = {"slurm": "sbatch", "pbs": "qsub", "none": "bash"}[cfg.scheduler]
    for name, body in (
        ("submit_all.sh", _SUBMIT.format(submit=submit)),
        ("configure.sh", _CONFIGURE),
        ("status.sh", _STATUS),
    ):
        p = root / name
        p.write_text(body)
        _chmod_x(p)
    (root / "server.toml").write_text(cfg.to_toml())
    manifest = {
        "title": title,
        "jobs": [asdict(j) for j in jobs],
        "groups": groups or {},
    }
    (root / "manifest.json").write_text(json.dumps(manifest, indent=2, default=_np_default))
    if readme:
        (root / "README.md").write_text(readme)
    return root


def _np_default(o):
    if isinstance(o, np.integer):
        return int(o)
    if isinstance(o, np.floating):
        return float(o)
    if isinstance(o, np.ndarray):
        return o.tolist()
    raise TypeError(type(o))


def reconfigure(root: str | Path, config: ServerConfig | None = None) -> int:
    """Rewrite every ``run.sh`` in a bundle from ``server.toml`` (or ``config``)."""
    root = Path(root)
    cfg = config or ServerConfig.load(root / "server.toml")
    man = json.loads((root / "manifest.json").read_text())
    n = 0
    for jd in man["jobs"]:
        j = Job(**jd)
        p = root / j.name / "run.sh"
        p.write_text(run_script(j, cfg))
        _chmod_x(p)
        n += 1
    if config is not None:
        (root / "server.toml").write_text(cfg.to_toml())
    sub = {"slurm": "sbatch", "pbs": "qsub", "none": "bash"}[cfg.scheduler]
    (root / "submit_all.sh").write_text(_SUBMIT.format(submit=sub))
    return n


# ----------------------------------------------------------------------------- collect


def _read_energy(d: Path, code: str) -> tuple[float | None, bool]:
    from ase.io import read

    try:
        if code == "vasp":
            f = d / "OUTCAR"
            if not f.exists():
                return None, False
            at = read(f, index=-1, format="vasp-out")
            e = float(at.get_potential_energy())
            txt = f.read_text(errors="replace")
            conv = "reached required accuracy" in txt or "NSW    =      0" in txt or " NSW = 0" in txt
            if not conv:
                conv = (d / "DONE").exists() and "IBRION = -1" in (d / "INCAR").read_text()
            return e, conv
        if code == "qe":
            f = d / "pw.out"
            if not f.exists():
                return None, False
            at = read(f, index=-1, format="espresso-out")
            txt = f.read_text(errors="replace")
            conv = "JOB DONE" in txt and "convergence NOT achieved" not in txt
            return float(at.get_potential_energy()), conv
        if code == "cp2k":
            f = d / "cp2k.out"
            if not f.exists():
                return None, False
            e = None
            for line in f.read_text(errors="replace").splitlines():
                if "ENERGY| Total FORCE_EVAL" in line:
                    e = float(line.split()[-1]) * 27.211386245988
            return e, e is not None
        if code == "atk":
            r = _atk_result(d)
            if r is None or r.get("energy_ev") is None:
                return None, False
            return float(r["energy_ev"]), bool(r.get("converged", True))
    except Exception:  # noqa: BLE001 - unreadable/partial output
        return None, False
    return None, False


def _atk_result(d: Path) -> dict | None:
    f = d / "atk_result.json"
    return json.loads(f.read_text()) if f.exists() else None


def collect(root: str | Path, write: bool = True) -> dict:
    """Read every finished job and combine results by group.

    Groups in the manifest:

    * ``interface``: ``{"interface": job, "mxene": job, "framework": job,
      "area": A}`` -> binding energy (eV, meV/A^2, J/m^2).
    * ``lattice``: ``{"jobs": [...], "a": [...], "mxene": .., "termination": ..}``
      -> parabola fit of E(a) -> equilibrium a. All fitted lattice
      constants are also written to ``lattice_table.json``, which
      :func:`mxhetero.mxene.load_lattice_table` reads.
    * ``cellrelax``: ``{"job": .., "mxene": .., "termination": ..}`` (QuantumATK
      in-plane cell relaxation) -> lattice constant from the relaxed cell, also
      written to ``lattice_table.json``.
    * ``dG``: ``{"clean": job, "ads": job, "refs": {job: coeff, ...},
      "correction": c}`` -> dE = E(ads) - E(clean) - sum(coeff * E(job)) + c,
      e.g. ``refs={"gas/H2": 0.5}`` and ``c = 0.24`` for ``dG(*H)``. With missing
      gas jobs the plain E(ads) - E(clean) is reported as ``dE_raw_eV``.

    Writes ``results.json`` and ``results.csv`` in the bundle root.
    """
    root = Path(root)
    man = json.loads((root / "manifest.json").read_text())
    energies: dict[str, dict] = {}
    for jd in man["jobs"]:
        if jd["code"] == "python":
            continue
        e, conv = _read_energy(root / jd["name"], jd["code"])
        energies[jd["name"]] = {
            "energy_eV": e,
            "converged": conv,
            "finished": (root / jd["name"] / "DONE").exists(),
        }
    out: dict = {"jobs": energies, "groups": {}}
    table: dict[str, dict[str, float]] = {}
    for gname, g in man.get("groups", {}).items():
        kind = g.get("kind")
        res: dict = {"kind": kind}
        if kind in ("shift", "info"):
            continue
        if kind == "interface":
            es = [energies.get(g[k], {}).get("energy_eV") for k in ("interface", "mxene", "framework")]
            if None not in es:
                eb = es[0] - es[1] - es[2]
                res.update({"E_b_eV": eb, "E_b_meV_A2": 1000 * eb / g["area"],
                            "E_b_J_m2": eb / g["area"] * 16.02176634})  # fmt: skip
        elif kind == "lattice":
            a = np.array(g["a"], dtype=float)
            e = np.array([energies.get(j, {}).get("energy_eV") for j in g["jobs"]], dtype=object)
            ok = np.array([x is not None for x in e])
            if ok.sum() >= 3:
                c2, c1, c0 = np.polyfit(a[ok], e[ok].astype(float), 2)
                a0 = -c1 / (2 * c2) if c2 > 0 else float(a[ok][np.argmin(e[ok].astype(float))])
                res.update({"a0": float(a0), "points": int(ok.sum())})
                table.setdefault(g["mxene"], {})[g["termination"]] = round(float(a0), 4)
        elif kind == "cellrelax":
            r = _atk_result(root / g["job"]) if (root / g["job"]).is_dir() else None
            cell = (r or {}).get("cell")
            if cell:
                a0 = float(np.mean([np.linalg.norm(cell[0]), np.linalg.norm(cell[1])]))
                res.update({"a0": a0, "converged": bool(r.get("converged", True))})
                table.setdefault(g["mxene"], {})[g["termination"]] = round(a0, 4)
        elif kind == "dG":
            ec = energies.get(g["clean"], {}).get("energy_eV")
            ea = energies.get(g["ads"], {}).get("energy_eV")
            if ec is not None and ea is not None:
                res["dE_raw_eV"] = ea - ec
                refs = {j: energies.get(j, {}).get("energy_eV") for j in g.get("refs", {})}
                if None not in refs.values():
                    ref = sum(c * refs[j] for j, c in g.get("refs", {}).items())
                    res["dG_eV"] = ea - ec - ref + g.get("correction", 0.0)
        out["groups"][gname] = res
    for gname, g in man.get("groups", {}).items():
        if g.get("kind") == "shift":
            f = out["groups"].get(g["free"], {})
            sp = out["groups"].get(g["supported"], {})
            res = {"kind": "shift"}
            for key in ("dG_eV", "dE_raw_eV"):
                if key in f and key in sp:
                    res[key.replace("_eV", "_shift_eV")] = sp[key] - f[key]
            out["groups"][gname] = res
    if table:
        out["lattice_table"] = table
    if write:
        (root / "results.json").write_text(json.dumps(out, indent=2))
        with open(root / "results.csv", "w") as fh:
            fh.write("job,energy_eV,converged,finished\n")
            for k, v in energies.items():
                fh.write(f"{k},{v['energy_eV']},{v['converged']},{v['finished']}\n")
        if table:
            (root / "lattice_table.json").write_text(json.dumps(table, indent=2))
    return out


def copy_tree(src: str | Path, dst: str | Path) -> None:
    """Copy a prepared folder into a bundle (used for hand-made inputs)."""
    shutil.copytree(src, dst, dirs_exist_ok=True)


def is_executable(p: str | Path) -> bool:
    return os.access(p, os.X_OK)


__all__ += ["reconfigure", "run_script"]
