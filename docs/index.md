# MXHetero

MXHetero builds DFT-ready supercells of covalent organic frameworks (COFs)
and 2D metal-organic frameworks on MXenes, and helps you analyse them as
catalyst supports.

It handles the parts that are tedious and error-prone by hand:

- **MXene library.** Ti3C2Tx, Ti2CTx, Mo2CTx, V2CTx and Nb2CTx with O, OH, F
  or Cl terminations: uniform, mixed (random or dispersed, with exact
  counts), reported experimental compositions, or Janus.
- **Lattice matching for soft-on-stiff layers.** A coincidence-lattice search
  that ranks commensurate cells by strain on each layer and atom count, and
  splits the mismatch by 2D stiffness, so that a 2-4 nm framework takes the
  strain and the MXene keeps its lattice.
- **Registry and distance scans** with universal ML potentials (MACE-MP,
  UMA, or any ASE calculator).
- **DFT inputs** for VASP, Quantum ESPRESSO and CP2K with D3(BJ) or D4
  dispersion and a dipole correction, with the isolated layers in the same
  cell for binding energies and charge-density differences.
- **Analysis**: binding energy, plane-averaged charge transfer, Bader charges
  per layer, work functions on both sides of a dipole-corrected slab, and the
  shift of catalytic descriptors such as dG(*H) caused by the support.
- **Server job bundles**: folders of ready-to-submit calculations with
  scheduler scripts, a restart-safe submit script and a results collector.

```{toctree}
:maxdepth: 2
:caption: Getting started

install
quickstart
```

```{toctree}
:maxdepth: 1
:caption: Tutorials

tutorials/01_mxene_terminations
tutorials/02_match_cof366
tutorials/03_registry_scan
tutorials/04_cobalt_site_dft
worked_example
```

```{toctree}
:maxdepth: 2
:caption: User guide

concepts
dft
bundles
analysis
validation
faq
```

```{toctree}
:maxdepth: 2
:caption: Reference

api
cli
changelog
```
