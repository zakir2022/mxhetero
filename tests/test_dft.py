import json

import numpy as np
import pytest

from mxhetero import best_match, stack, write_interface_set
from mxhetero.dft import slab_dipole_center, write_slab


@pytest.fixture
def hetero(ti3c2o, gr):
    m = best_match(ti3c2o, gr, max_strain=0.01, max_top_det=30, stiffness_top=340)
    return stack(ti3c2o, gr, m)


def incar(path):
    out = {}
    for line in (path / "INCAR").read_text().splitlines():
        if "=" in line and not line.startswith("#"):
            k, v = line.split("=", 1)
            out[k.strip()] = v.strip()
    return out


def test_vasp_interface_set(hetero, tmp_path):
    d = write_interface_set(hetero, tmp_path, code="vasp", task="scf")
    assert set(d) == {"interface", "mxene", "framework"}
    tags = incar(d["interface"])
    assert tags["IVDW"] == "12"
    assert tags["LDIPOL"] == ".TRUE." and tags["IDIPOL"] == "3"
    assert tags["LVHAR"] == ".TRUE." and tags["LAECHG"] == ".TRUE."
    from ase.io import read

    for k in d:
        a = read(d[k] / "POSCAR")
        assert np.allclose(a.cell, hetero.cell)
    meta = json.loads((d["interface"] / "mxhetero.json").read_text())
    assert meta["n_atoms"] == len(hetero) and meta["dipole"]
    assert len(np.loadtxt(d["interface"] / "layers.txt")) == len(hetero)


def test_vasp_d4_and_relax(hetero, tmp_path):
    write_slab(hetero, tmp_path, "vasp", "relax", dispersion="D4")
    tags = incar(tmp_path)
    assert tags["IVDW"] == "13" and tags["IBRION"] == "2" and tags["ISIF"] == "2"
    with pytest.raises(ValueError):
        write_slab(hetero, tmp_path / "x", "vasp", "cellrelax")


def test_qe(hetero, tmp_path):
    write_slab(hetero, tmp_path, "qe", "relax")
    txt = (tmp_path / "pw.in").read_text()
    for key in ("tefield", "dipfield", "edir", "emaxpos", "dft-d3"):
        assert key in txt
    with pytest.raises(ValueError):
        write_slab(hetero, tmp_path / "x", "qe", dispersion="D4")


def test_cp2k(hetero, tmp_path):
    write_slab(hetero, tmp_path, "cp2k", "scf")
    txt = (tmp_path / "cp2k.inp").read_text()
    assert "SURFACE_DIPOLE_CORRECTION .TRUE." in txt
    assert "DFTD3(BJ)" in txt and "E_DENSITY_CUBE" in txt
    assert txt.count("&KIND") == 3


def test_dipole_center_is_slab_middle(hetero):
    c = slab_dipole_center(hetero)
    z = hetero.get_scaled_positions()[:, 2]
    assert c[2] == pytest.approx(0.5 * (z.min() + z.max()), abs=1e-3)
