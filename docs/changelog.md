# Changelog

## Unreleased

- Code of conduct, support section and issue templates for the public repository.
- Metal sites on the supported framework come from reticore only.
- `committee_scan` and `mxhetero scan --committee`: the same registry scan with several ML
  potentials, the spread per point, agreement on the best registry and a short list of
  registries to check with DFT.

## 0.1.0 (unreleased)

First version, covering the MVP scope:

- MXene library (Ti3C2, Ti2C, V2C, Nb2C, Mo2C; O, OH, F, Cl, bare) with
  uniform, mixed, reported and Janus terminations.
- Coincidence-lattice search with stiffness-weighted strain split, Pareto
  front and balanced ranking.
- Graphene, C2N and COF-366(-M) layer builders; any framework from CIF.
- Rigid registry and distance scans and interface relaxation with ML
  potentials.
- VASP, QE and CP2K slab inputs with D3(BJ)/D4 and dipole correction;
  interface reference sets.
- Analysis: binding energy, charge displacement, Bader per layer, two-sided
  work function, descriptor shift.
- Metal sites and intermediates on the supported framework through reticore.
- Server job bundles for the validation plan, and a results collector.
