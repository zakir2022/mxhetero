# DFT inputs

`write_slab` writes one calculation and `write_interface_set` writes the
interface plus the isolated MXene and framework **in the same cell**. Same
cell means the same plane-wave grid, which binding energies and
charge-density differences need.

## Settings

| Setting | VASP | Quantum ESPRESSO | CP2K |
| --- | --- | --- | --- |
| Dispersion, D3(BJ) (default) | `IVDW = 12` | `vdw_corr = 'dft-d3'`, `dftd3_version = 4` | `PAIR_POTENTIAL DFTD3(BJ)` |
| Dispersion, D4 | `IVDW = 13` | not available | `PAIR_POTENTIAL DFTD4` |
| Dipole correction | `LDIPOL`, `IDIPOL = 3`, `DIPOL` at the slab centre | `tefield`, `dipfield`, `edir = 3`, `emaxpos` mid-vacuum | `SURFACE_DIPOLE_CORRECTION` |
| `task="relax"` | `IBRION = 2`, `ISIF = 2` | `calculation = 'relax'` | `GEO_OPT` |
| `task="scf"` | writes CHGCAR, AECCAR0/2 and LOCPOT | `scf` (run `pp.x` for densities) | density and Hartree cubes |
| Spin | `ISPIN = 2`, initial moments on framework metals | `nspin = 2` | `UKS` |

Initial moments on framework metals assume M(II)-N4 porphyrin-like sites
(Mn 5, Fe 2, Co 1, Ni 0, Cu 1 unpaired electrons). Check other spin states
for your metal; reticore's spin helpers list the options.

The cut-off (500 eV for VASP, 50/400 Ry for QE, 500 Ry for CP2K), smearing
and Hubbard U are defaults to review, not recommendations. Pass `extra=` to
change INCAR tags, QE namelist entries or CP2K settings, for example
`extra={"ENCUT": 450, "LDAU": ".TRUE.", ...}`.

POTCARs and pseudopotentials are never written. Job bundles assemble POTCARs
on the server from `$VASP_PP_PATH` (semicore `_sv` variants for Ti, V, Nb and
Mo by default).

## Atom order and layers

VASP needs atoms sorted by element. Next to each POSCAR, `order.txt` maps
POSCAR atoms back to the build order, and `layers.txt` gives each atom's
layer in build order. `bader_layer_charges` uses both.

## When reticore is installed

The VASP and QE writers come from `reticore.calc`, which every tool in the
same family shares, so a fix there reaches all of them. Without reticore a
bundled copy with the same signatures is used. CP2K slab inputs are always
written by MXHetero itself because they need the dipole and dispersion
sections.
