import json

import numpy as np
import pytest

from mxhetero import jobs
from mxhetero.jobs import Job, ServerConfig, collect, reconfigure, write_bundle


def _job(root, name):
    d = root / name
    d.mkdir(parents=True)
    (d / "INCAR").write_text("IBRION = 2\n")
    return Job(name, "vasp")


def test_bundle_files_and_reconfigure(tmp_path):
    js = [_job(tmp_path, "a"), _job(tmp_path, "b/c"), Job("pre", "python")]
    (tmp_path / "pre").mkdir()
    write_bundle(tmp_path, js, ServerConfig(partition="gpu", account="proj1"), "t", "# t\n")
    for f in ("submit_all.sh", "status.sh", "configure.sh", "server.toml", "manifest.json", "README.md"):
        assert (tmp_path / f).exists()
    assert (tmp_path / "jobs.txt").read_text().split() == ["a", "b/c"]
    run = (tmp_path / "b/c/run.sh").read_text()
    assert "#SBATCH --partition=gpu" in run and "#SBATCH --account=proj1" in run
    assert "mpirun vasp_std" in run and "touch DONE" in run
    cfg = ServerConfig.load(tmp_path / "server.toml")
    assert cfg.partition == "gpu" and cfg.pp_variant["Ti"] == "Ti_sv"
    cfg.scheduler = "pbs"
    assert reconfigure(tmp_path, cfg) == 3
    assert "#PBS -q gpu" in (tmp_path / "a/run.sh").read_text()
    assert "qsub" in (tmp_path / "submit_all.sh").read_text()


def test_collect_groups(tmp_path, monkeypatch):
    names = ["i", "m", "f", "a1", "a2", "a3", "a4", "clean", "ads", "h2", "fclean", "fads"]
    js = [_job(tmp_path, n) for n in names]
    a = [3.0, 3.05, 3.1, 3.15]
    groups = {
        "bind": {"kind": "interface", "interface": "i", "mxene": "m", "framework": "f", "area": 100.0},
        "lat": {
            "kind": "lattice",
            "jobs": ["a1", "a2", "a3", "a4"],
            "a": a,
            "mxene": "Ti3C2",
            "termination": "O",
        },
        "dH_sup": {"kind": "dG", "clean": "clean", "ads": "ads", "refs": {"h2": 0.5}, "correction": 0.24},
        "dH_free": {"kind": "dG", "clean": "fclean", "ads": "fads", "refs": {"h2": 0.5}, "correction": 0.24},
        "shift": {"kind": "shift", "free": "dH_free", "supported": "dH_sup"},
    }
    write_bundle(tmp_path, js, groups=groups)
    E = {
        "i": -101.0,
        "m": -60.0,
        "f": -40.0,
        "clean": -50.0,
        "ads": -53.6,
        "h2": -6.8,
        "fclean": -40.0,
        "fads": -43.4,
    }
    for k, x in zip(["a1", "a2", "a3", "a4"], a):
        E[k] = 2.0 * (x - 3.07) ** 2 - 10.0
    monkeypatch.setattr(jobs, "_read_energy", lambda d, code: (E[d.name], True))
    res = collect(tmp_path)
    g = res["groups"]
    assert g["bind"]["E_b_meV_A2"] == pytest.approx(-10.0)
    assert g["lat"]["a0"] == pytest.approx(3.07, abs=1e-6)
    assert g["dH_sup"]["dG_eV"] == pytest.approx(-53.6 + 50.0 + 3.4 + 0.24)
    assert g["shift"]["dG_shift_eV"] == pytest.approx(-0.2)
    table = json.loads((tmp_path / "lattice_table.json").read_text())
    assert table["Ti3C2"]["O"] == pytest.approx(3.07, abs=1e-4)
    assert (tmp_path / "results.csv").exists()


def test_missing_inputs(tmp_path):
    with pytest.raises(FileNotFoundError):
        write_bundle(tmp_path, [Job("nope", "vasp")])


def test_np_default():
    assert json.dumps({"x": np.int64(2)}, default=jobs._np_default) == '{"x": 2}'
