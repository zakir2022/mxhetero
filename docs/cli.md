# Command line

```text
mxhetero mxene  MXENE [-t TERM] [--top TERM] [--size N1 N2] [--site fcc|hcp|top] [--pattern random|dispersed] [-o FILE]
mxhetero match  MXENE TOP [-t TERM] [--max-strain X] [--max-top-det N] [--max-atoms N] [--pareto] [--json]
mxhetero build  MXENE TOP [...match options] [--index K] [--distance D] [--shift X Y] [--mixed SPEC] [--dft DIR --code vasp|qe|cp2k --task relax|scf]
mxhetero scan   MXENE TOP [...match options] [--calculator mace-mp | --committee mace-mp,orb-v3,...] [--distances ...] [--grid N]
mxhetero bundle all|library|benchmark-graphene|benchmark-c2n|convergence|showcase [-o DIR] [--server server.toml] [--lattice-table FILE]
mxhetero bundle-config BUNDLE
mxhetero collect BUNDLE
```

`TOP` is `graphene`, `c2n`, `cof366` (with `--metal Co|Fe|...|none`) or a
path to any structure file of a framework. Terminations are written as `O`,
`OH`, `F`, `Cl`, `bare`, a mixture such as `O:0.6,OH:0.2,F:0.2`, or a
reported preset (`hf`, `hcl-lif`). Every command has `--help`.

## Do the potentials agree? (`scan --committee`)

`scan --committee mace-mp,orb-v3,mattersim` runs the same registry and distance grid with
every potential and writes, per point, the mean binding energy, the spread and each
potential's value. The summary says whether they put the best registry at the same shift
(`agree_on_best`), the smallest rank correlation of the registry map between two of them,
how many points have a spread above `--std-threshold` (meV/A^2, default 1.0), and the
`dft_candidates`: each potential's two best registries without duplicates. When the
potentials disagree, relax and check all of those with DFT rather than one.

Names other than `mace-mp`, `uma` and `lj` go to the reticore ML registry when reticore is
installed (`orb-v3`, `mattersim`, `sevennet`, or `mace:<model file>` for a fine-tuned model).
