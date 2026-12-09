# MXHetero

[![PyPI](https://img.shields.io/pypi/v/mxhetero.svg)](https://pypi.org/project/mxhetero/)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24994158.svg)](https://doi.org/10.5281/zenodo.24994158)

Framework-on-MXene heterostructures for DFT: MXene slabs with mixed
terminations, coincidence-lattice matching with a stiffness-weighted strain
split, registry scans with ML potentials, and VASP / Quantum ESPRESSO / CP2K
inputs with dispersion and dipole corrections, plus the analysis and server
job bundles to go with them.

```python
from mxhetero import build_mxene, cof366, best_match, stack, terminate_interface, write_interface_set

mx = build_mxene("Ti3C2", "O")                       # Ti3C2O2 primitive cell
cof = cof366("Co")                                   # one COF-366-Co sheet
m = best_match(mx, cof, max_strain=0.04, max_top_det=1)
print(m.summary())   # theta=3.00 top x1 bottom x86 ... strain top 2.17% bottom 0.27% atoms 707
h = stack(mx, cof, m, distance=3.2)
h = terminate_interface(h, {"O": 0.6, "OH": 0.2, "F": 0.2}, seed=1)
write_interface_set(h, "dft/COF366Co_Ti3C2Tx", code="vasp", task="relax")
```

## Features

- **MXene library**: Ti3C2, Ti2C, V2C, Nb2C, Mo2C with O, OH, F, Cl or bare
  surfaces; uniform, mixed (random or dispersed, exact counts), reported
  experimental compositions, and Janus slabs; fcc, hcp or top sites.
- **Lattice matching** for soft frameworks on stiff MXenes: Hermite-normal-form
  supercell enumeration over rotations, Green-Lagrange strain per layer, strain
  split by 2D stiffness, Pareto front of atoms vs strain.
- **Layers**: graphene, C2N, COF-366(-M) builders, or any framework CIF
  (one sheet is extracted and oriented).
- **Scans**: rigid registry x distance scans and interface relaxation with
  MACE-MP, UMA or any ASE calculator.
- **DFT inputs**: D3(BJ)/D4, dipole correction, interface + reference sets in
  one cell, for VASP, QE and CP2K.
- **Analysis**: binding energy, charge displacement curves, Bader charges per
  layer, work functions on both sides, support shift of dG(*H) and other
  descriptors.
- **Server bundles**: ready-to-submit folders with scheduler scripts, a
  restart-safe `submit_all.sh` and `mxhetero collect` for the results.

## Install

```bash
pip install mxhetero                    # Python >= 3.11
pip install "mxhetero[reticore,mace]"   # + metal sites (reticore) and MACE-MP scans
```

From a clone: `pip install -e ".[dev,reticore]"`.

## Documentation

The manual is in `docs/` (Sphinx + MyST): installation, a 10-minute
quickstart, four tutorial notebooks, a worked example, the user guide and the
API reference. Build it with

```bash
pip install -e ".[docs]"
sphinx-build docs docs/_build/html          # HTML
sphinx-build -b rinoh docs docs/_build/pdf  # PDF (pip install rinohtype)
```

## Command line

```bash
mxhetero mxene Ti3C2 -t O:0.5,OH:0.25,F:0.25 --size 4 4 -o Ti3C2Tx.vasp
mxhetero match Ti3C2 cof366 --max-strain 0.04 --max-top-det 1 --pareto
mxhetero build Ti3C2 cof366 --max-strain 0.04 --max-top-det 1 --dft dft/run1
mxhetero bundle all -o bundles      # the validation calculation sets
mxhetero collect bundles/05_showcase
```

## Citing

If you use MXHetero in your research, please cite the software archive on Zenodo:

> Zakir Ullah. *MXHetero: framework-on-MXene heterostructures for DFT* (version 0.1.0).
> Zenodo, 2026. https://doi.org/10.5281/zenodo.24994158

```bibtex
@software{ullah_mxhetero_2026,
  author    = {Ullah, Zakir},
  title     = {MXHetero: framework-on-MXene heterostructures for DFT},
  version   = {0.1.0},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24994158},
  url       = {https://doi.org/10.5281/zenodo.24994158}
}
```

The citation metadata is also in `CITATION.cff` (GitHub's "Cite this repository" button).

## Contributing and support

Bug reports, questions and pull requests are welcome. See
[CONTRIBUTING.md](CONTRIBUTING.md) for how to report a problem, set up a
development install and run the tests, and the [code of conduct](CODE_OF_CONDUCT.md).

## License

MIT. See `LICENSE`.
