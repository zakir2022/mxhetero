import numpy as np
import pytest
from ase import Atoms

from mxhetero.analysis import (
    bader_layer_charges,
    binding_energy,
    charge_transfer,
    descriptor_shift,
    planar_average,
    read_bader_acf,
    work_function,
)


def gauss(z, z0, w=0.5):
    return np.exp(-((z - z0) ** 2) / (2 * w**2))


def test_binding_units():
    b = binding_energy(-101.0, -60.0, -40.0, 100.0, n_framework_atoms=20)
    assert b.eV == pytest.approx(-1.0)
    assert b.meV_per_A2 == pytest.approx(-10.0)
    assert b.J_per_m2 == pytest.approx(-0.1602176634)
    assert b.meV_per_top_atom == pytest.approx(-50.0)


def test_charge_transfer_synthetic():
    cell = np.diag([5.0, 5.0, 40.0])
    nz = 400
    z = np.arange(nz) * 40.0 / nz
    area = 25.0
    dz = 40.0 / nz
    # move 0.2 e from a blob at z=10 (MXene side) to a blob at z=20 (framework side)
    prof = 0.2 * (gauss(z, 20) / (gauss(z, 20).sum() * dz) - gauss(z, 10) / (gauss(z, 10).sum() * dz))
    drho = np.broadcast_to(prof / area, (4, 4, nz)).copy()
    zero = np.zeros_like(drho)
    ct = charge_transfer(drho, zero, zero, cell, z_plane=15.0)
    assert ct.transferred == pytest.approx(0.2, abs=1e-6)
    assert planar_average(drho).shape == (nz,)


def test_work_function_synthetic():
    c = 40.0
    nz = 400
    z = np.arange(nz) * c / nz
    atoms = Atoms("C2", positions=[[0, 0, 15.0], [0, 0, 25.0]], cell=[5, 5, c], pbc=True)
    # vacuum above the slab (25..37.5 and wrap) at 4.5 eV, below at 5.0 eV; step at z ~ 0/40
    v = np.where((z > 25) & (z < 37.5), 4.5, 0.0)
    v = np.where(z < 15, 5.0, v)
    v = np.where((z >= 37.5), 5.0, v)
    pot = np.broadcast_to(v, (3, 3, nz)).copy()
    wf = work_function(pot, atoms.cell[:], fermi=-1.0, atoms=atoms, margin=2.0)
    assert wf.top == pytest.approx(5.5)
    assert wf.bottom == pytest.approx(6.0)
    assert wf.dipole_step == pytest.approx(-0.5)


def test_bader(tmp_path):
    acf = tmp_path / "ACF.dat"
    acf.write_text(
        "    #         X           Y           Z       CHARGE      MIN DIST   ATOMIC VOL\n"
        " --------------------------------------------------------------------------------\n"
        "    1    0.0 0.0 0.0     10.5     1.0   10.0\n"
        "    2    0.0 0.0 1.0      4.3     1.0   10.0\n"
        "    3    0.0 0.0 2.0      4.2     1.0   10.0\n"
        " --------------------------------------------------------------------------------\n"
    )
    q = read_bader_acf(acf)
    assert np.allclose(q, [10.5, 4.3, 4.2])
    atoms = Atoms("CTiC", positions=np.zeros((3, 3)))
    atoms.set_array("layer", np.array([1, 0, 1]))
    # POSCAR order Ti, C, C -> input order [1, 0, 2]
    net = bader_layer_charges(q, atoms, {"Ti": 12, "C": 4}, order=[1, 0, 2])
    assert net[0] == pytest.approx(1.5)
    assert net[1] == pytest.approx(-0.5)


def test_descriptor_shift():
    assert descriptor_shift({"dG_H": 0.3, "U_L": -0.5}, {"dG_H": 0.1}) == {"dG_H": pytest.approx(-0.2)}
