"""Interface analysis: binding, charge transfer, work function, descriptor shifts.

Everything here works on plain NumPy arrays, so it does not care which DFT
code produced the data. Readers are provided for VASP files (CHGCAR,
LOCPOT, ACF.dat from the Henkelman Bader code, OUTCAR) and Gaussian cube
files (CP2K, QE ``pp.x``).

Conventions
-----------
* Binding (adhesion) energy per area: ``E_b = (E_int - E_MXene - E_framework) / A``;
  negative means bound.
* Charge-density difference: ``drho = rho_int - rho_MXene - rho_framework``,
  in electrons per A^3 (electron density, so positive = electron gain).
* Charge displacement curve ``dQ(z) = integral_0^z drho_xy(z') dz'`` (electrons
  gained below z). :class:`ChargeTransfer` reports ``transferred = -dQ`` at
  the interface plane: the electrons moved from the MXene to the framework,
  positive when the framework gains electrons.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from ase import Atoms

from .scan import EV_PER_A2_TO_J_PER_M2

__all__ = [
    "BindingEnergy",
    "ChargeTransfer",
    "WorkFunction",
    "bader_layer_charges",
    "binding_energy",
    "charge_transfer",
    "descriptor_shift",
    "interface_plane",
    "planar_average",
    "read_bader_acf",
    "read_chgcar",
    "read_cube",
    "read_fermi_vasp",
    "read_locpot",
    "work_function",
]


@dataclass
class BindingEnergy:
    eV: float
    area: float
    n_top_atoms: int | None = None

    @property
    def eV_per_A2(self) -> float:
        return self.eV / self.area

    @property
    def meV_per_A2(self) -> float:
        return 1000 * self.eV / self.area

    @property
    def J_per_m2(self) -> float:
        return self.eV / self.area * EV_PER_A2_TO_J_PER_M2

    @property
    def meV_per_top_atom(self) -> float | None:
        return None if not self.n_top_atoms else 1000 * self.eV / self.n_top_atoms

    def as_dict(self) -> dict:
        return {
            "E_b_eV": self.eV,
            "area_A2": self.area,
            "E_b_meV_A2": self.meV_per_A2,
            "E_b_J_m2": self.J_per_m2,
            "E_b_meV_per_framework_atom": self.meV_per_top_atom,
        }


def binding_energy(
    e_interface: float,
    e_mxene: float,
    e_framework: float,
    area: float | Atoms,
    n_framework_atoms: int | None = None,
) -> BindingEnergy:
    """Binding energy of the framework on the MXene."""
    if isinstance(area, Atoms):
        area = float(abs(np.linalg.det(area.cell[:2, :2])))
    return BindingEnergy(e_interface - e_mxene - e_framework, float(area), n_framework_atoms)


# ----------------------------------------------------------------------------- volumetric


def planar_average(data: np.ndarray, axis: int = 2) -> np.ndarray:
    """Mean of a 3D grid over the two axes other than ``axis``."""
    other = tuple(i for i in range(3) if i != axis)
    return np.asarray(data).mean(axis=other)


def _z_grid(cell, n: int) -> np.ndarray:
    c = float(np.asarray(cell)[2, 2])
    return np.arange(n) * c / n


def interface_plane(atoms: Atoms) -> float:
    """z midway between the top MXene atom and the lowest framework atom."""
    layer = atoms.get_array("layer")
    z = atoms.positions[:, 2]
    return 0.5 * (z[layer == 0].max() + z[layer >= 1].min())


@dataclass
class ChargeTransfer:
    z: np.ndarray
    drho_z: np.ndarray
    """Plane-integrated density difference (electrons per A along z)."""
    dQ: np.ndarray
    """Charge displacement curve (electrons)."""
    z_plane: float
    transferred: float
    """Electrons moved from the MXene to the framework (``-dQ`` at the plane)."""

    def as_dict(self) -> dict:
        return {"z_plane": self.z_plane, "dQ_at_plane_e": self.transferred}


def charge_transfer(
    rho_int: np.ndarray,
    rho_mxene: np.ndarray,
    rho_framework: np.ndarray,
    cell,
    z_plane: float | None = None,
    atoms: Atoms | None = None,
) -> ChargeTransfer:
    """Plane-averaged charge-density difference and charge displacement.

    Densities are electron densities (e/A^3) on the same grid. ``z_plane``
    defaults to :func:`interface_plane` of ``atoms``. The returned
    ``transferred`` is ``-dQ(z_plane)``: the number of electrons that moved
    from the MXene side (below the plane) to the framework side (above it).
    It is positive when the framework gains electrons.
    """
    drho = np.asarray(rho_int) - np.asarray(rho_mxene) - np.asarray(rho_framework)
    cell = np.asarray(cell)
    area = float(abs(np.linalg.det(cell[:2, :2])))
    n = drho.shape[2]
    z = _z_grid(cell, n)
    dz = cell[2, 2] / n
    drho_z = planar_average(drho) * area  # e / A
    dQ = np.cumsum(drho_z) * dz
    if z_plane is None:
        if atoms is None:
            raise ValueError("give z_plane or atoms")
        z_plane = interface_plane(atoms)
    k = int(np.clip(np.searchsorted(z, z_plane), 0, n - 1))
    # electrons below the plane gained = dQ(z_plane); they came from above
    gained_below = float(dQ[k])
    return ChargeTransfer(z, drho_z, dQ, float(z_plane), -gained_below)


@dataclass
class WorkFunction:
    vacuum_top: float
    vacuum_bottom: float
    fermi: float

    @property
    def top(self) -> float:
        """Work function of the side above the slab (framework side)."""
        return self.vacuum_top - self.fermi

    @property
    def bottom(self) -> float:
        """Work function of the side below the slab (bare MXene side)."""
        return self.vacuum_bottom - self.fermi

    @property
    def dipole_step(self) -> float:
        return self.vacuum_top - self.vacuum_bottom

    def as_dict(self) -> dict:
        return {"WF_top_eV": self.top, "WF_bottom_eV": self.bottom,
                "vacuum_step_eV": self.dipole_step, "E_fermi_eV": self.fermi}  # fmt: skip


def work_function(
    potential: np.ndarray,
    cell,
    fermi: float,
    atoms: Atoms,
    margin: float = 3.0,
) -> WorkFunction:
    """Work functions on both sides of a dipole-corrected slab.

    ``potential`` is the local electrostatic potential (eV) on a 3D grid
    (VASP LOCPOT with ``LVHAR = .TRUE.``). The vacuum region starts
    ``margin`` A away from the outermost atoms. With the dipole correction
    the potential has a step in the middle of the vacuum; the plateau just
    above the slab gives the top vacuum level and the plateau just below
    (through the periodic boundary) gives the bottom one.
    """
    cell = np.asarray(cell)
    v = planar_average(potential)
    n = len(v)
    c = float(cell[2, 2])
    z = _z_grid(cell, n)
    za = np.mod(atoms.positions[:, 2], c)
    top, bot = za.max(), za.min()
    start, end = top + margin, bot + c - margin  # vacuum, possibly wrapping
    if end <= start:
        raise ValueError("vacuum region too thin for the margin")
    mid = 0.5 * (start + end)
    zz = np.where(z < top, z + c, z)  # unwrap so the vacuum is contiguous
    upper = (zz >= start) & (zz <= mid - 0.5)
    lower = (zz >= mid + 0.5) & (zz <= end)
    if not upper.any() or not lower.any():
        raise ValueError("no grid points in the vacuum windows")
    return WorkFunction(float(np.median(v[upper])), float(np.median(v[lower])), float(fermi))


def descriptor_shift(free: Mapping[str, float], supported: Mapping[str, float]) -> dict[str, float]:
    """``supported - free`` for every key present in both (e.g. dG_*H, U_L)."""
    return {k: float(supported[k] - free[k]) for k in free if k in supported}


# ----------------------------------------------------------------------------- readers


def read_chgcar(path: str | Path) -> tuple[Atoms, np.ndarray]:
    """(atoms, electron density in e/A^3) from a VASP CHGCAR (total density)."""
    from ase.calculators.vasp import VaspChargeDensity

    vcd = VaspChargeDensity(str(path))
    return vcd.atoms[-1], np.asarray(vcd.chg[-1])


def read_locpot(path: str | Path) -> tuple[Atoms, np.ndarray]:
    """(atoms, potential in eV) from a VASP LOCPOT.

    ASE's reader divides every grid by the cell volume (correct for CHGCAR);
    that is undone here.
    """
    from ase.calculators.vasp import VaspChargeDensity

    vcd = VaspChargeDensity(str(path))
    at = vcd.atoms[-1]
    return at, np.asarray(vcd.chg[-1]) * at.get_volume()


def read_cube(path: str | Path) -> tuple[Atoms, np.ndarray]:
    """(atoms, data) from a Gaussian cube file; units are those in the file
    (CP2K densities are e/bohr^3, convert with ``/ 0.529177**3``)."""
    from ase.io.cube import read_cube_data

    data, atoms = read_cube_data(str(path))
    return atoms, data


def read_fermi_vasp(outcar: str | Path) -> float:
    """Last ``E-fermi`` value in a VASP OUTCAR."""
    ef = None
    for line in Path(outcar).read_text(errors="replace").splitlines():
        if "E-fermi" in line:
            ef = float(line.split()[2])
    if ef is None:
        raise ValueError(f"no E-fermi in {outcar}")
    return ef


def read_bader_acf(path: str | Path) -> np.ndarray:
    """Electron counts per atom from a Bader ``ACF.dat`` (file order)."""
    q = []
    for line in Path(path).read_text().splitlines():
        parts = line.split()
        if len(parts) >= 5 and parts[0].isdigit():
            q.append(float(parts[4]))
    return np.array(q)


def bader_layer_charges(
    electrons: Sequence[float],
    atoms: Atoms,
    valence: Mapping[str, float],
    order: Sequence[int] | None = None,
) -> dict[int, float]:
    """Net Bader charge (valence - electrons, in e) summed per layer.

    ``electrons`` follow the POSCAR order; ``order`` (``order.txt`` written
    next to the POSCAR) maps them back to the ``atoms`` order. ``valence``
    is ZVAL per element from your POTCARs. A negative layer total means
    that layer gained electrons.
    """
    e = np.asarray(electrons, dtype=float)
    if order is not None:
        tmp = np.empty_like(e)
        tmp[np.asarray(order)] = e
        e = tmp
    layer = atoms.get_array("layer")
    net = np.array([valence[a.symbol] for a in atoms]) - e
    return {int(k): float(net[layer == k].sum()) for k in np.unique(layer)}
