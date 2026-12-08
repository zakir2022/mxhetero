# Validation plan

MXHetero's own checks (unit tests) cover geometry, matching, strain, file
writing and analysis on synthetic data. The physical validation needs DFT
and runs through the server bundles. This chapter says what each bundle is
compared against. Reference values go into this chapter when the DFT runs
are done, together with the exact settings used.

## 1. MXene library

The fitted lattice constants (`01_library`) are compared with published PBE
values for each MXene and termination. Differences of about 0.02 A are
expected from POTCAR and cut-off choices; larger ones point to a wrong
termination site or magnetic state.

## 2. MXene/graphene and MXene/C2N benchmarks

`02_benchmark_graphene` and `03_benchmark_c2n` give the binding energy,
interlayer distance, charge transfer and work function for graphene and C2N
on Ti3C2O2, Ti3C2(OH)2 and Ti3C2F2. They are compared with published
heterostructure studies that use PBE with D2 or D3 dispersion, and for C2N
with the author's own MXene-C2N HER work. The trends to reproduce are the
order of binding strengths across terminations and the direction of charge
transfer (OH-terminated MXenes have low work functions and donate electrons
to the overlayer; O-terminated ones accept them).

## 3. Convergence

`04_convergence` computes the same graphene/Ti3C2O2 interface in cells from
the smallest to the lowest-strain match. The binding energy per area and the
charge transfer per area should change by less than a few percent once the
top-layer strain is below about 0.5 %; this sets the strain tolerance for
production cells.

## 4. Showcase: support shift on COF-366-Co

`05_showcase` puts COF-366-Co on Ti3C2O2 and on Ti3C2(OH)2 and computes the
*H, *COOH and *CO reaction energies on the supported COF, on the free COF in
the same cell, and on the free COF in its own cell. The two free references
separate the electronic effect of the support from the effect of strain. The
expected direction is that the electron-donating OH-terminated support
weakens binding at the Co site more than the O-terminated one, but the
point of the calculation is to measure it.

## Compute estimate

About 30-40 periodic cells of 300-900 atoms for the showcase and
benchmarks, roughly 50,000-100,000 core-hours with VASP at the default
settings (an estimate). The library and convergence bundles are small.
