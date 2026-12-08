# Analysis

All analysis functions take NumPy arrays, so they work with any DFT code.
Readers are included for VASP (CHGCAR, LOCPOT, OUTCAR, Bader `ACF.dat`) and
Gaussian cube files (CP2K, QE `pp.x`).

## Binding energy

```python
from mxhetero.analysis import binding_energy

b = binding_energy(e_interface, e_mxene, e_framework, area=atoms, n_framework_atoms=105)
b.meV_per_A2, b.J_per_m2, b.meV_per_top_atom
```

$E_b = (E_{int} - E_{MXene} - E_{framework}) / A$; negative means bound. With
references relaxed separately in the same cell this is the adhesion energy
including deformation; with references frozen at the interface geometry it
is the interaction energy.

## Charge transfer

From the three SCF runs of an interface set:

```python
from mxhetero.analysis import charge_transfer, read_chgcar

atoms, rho_i = read_chgcar("interface/CHGCAR")
_, rho_m = read_chgcar("mxene/CHGCAR")
_, rho_f = read_chgcar("framework/CHGCAR")
ct = charge_transfer(rho_i, rho_m, rho_f, atoms.cell[:], atoms=layered_atoms)
ct.transferred      # electrons moved from the MXene to the framework (> 0: framework gains)
ct.z, ct.drho_z, ct.dQ   # plane-averaged difference and charge displacement curve
```

`layered_atoms` is the structure with its `layer` array (the one you built),
used to place the interface plane midway between the layers. Note that VASP
`CHGCAR` holds the total (not spin) density in its first block, which is what
`read_chgcar` returns.

Bader charges per layer, from `ACF.dat` (bundles run `bader` automatically
when it is installed):

```python
import numpy as np
from mxhetero.analysis import bader_layer_charges, read_bader_acf

q = read_bader_acf("interface/ACF.dat")
order = np.loadtxt("interface/order.txt", dtype=int)
net = bader_layer_charges(q, layered_atoms, valence={"Ti": 12, "C": 4, "O": 6, "H": 1, "N": 5, "Co": 9}, order=order)
# net[1] < 0: the framework gained electrons
```

Take the valence (ZVAL) values from your POTCARs.

## Work function

```python
from mxhetero.analysis import read_fermi_vasp, read_locpot, work_function

atoms, v = read_locpot("interface/LOCPOT")
wf = work_function(v, atoms.cell[:], read_fermi_vasp("interface/OUTCAR"), atoms)
wf.top, wf.bottom, wf.dipole_step
```

With the dipole correction the potential has a step in the middle of the
vacuum, so the slab has two vacuum levels: `top` is the work function of the
framework side, `bottom` that of the bare MXene side. Their difference is the
interface dipole.

## Support shift of catalytic descriptors

The showcase bundle computes reaction energies on the supported and the free
framework; `collect` reports the difference for every intermediate. For your
own data, `descriptor_shift(free, supported)` subtracts any matching keys,
and the CHE tools in reticore (`free_energy_diagram`, `limiting_potential`)
turn energies into free-energy diagrams and limiting potentials.
