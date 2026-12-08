# Concepts

## MXene geometry

An M{sub}`n+1`X{sub}`n` sheet is modelled as 2n+1 close-packed layers
(M, X, M, ...) in rock-salt (111) order: layer k sits on site A, B or C
(k mod 3), so every X is octahedrally coordinated by M. The spacing between
layers follows from the M-X bond length *d* and the in-plane lattice
constant *a*:

$$ h = \sqrt{d^2 - a^2/3}. $$

Terminations sit on one of three sites on each outer metal layer:

| Site | Position | Notes |
| --- | --- | --- |
| `fcc` (default) | above the second metal layer from the surface | lowest in energy for O, OH and F on Ti3C2 in most DFT studies |
| `hcp` | above the outermost X | |
| `top` | on top of the outer metal | usually unstable; for tests |

The lattice constants and bond lengths in `mxhetero.mxene.LATTICE`,
`BOND_MX` and `BOND_MT` are rounded literature PBE values. They are
starting points: the library bundle relaxes every MXene and termination with
your own settings, and `load_lattice_table("lattice_table.json")` replaces
the defaults with your values.

### Mixed terminations

A mixed termination is given as fractions per site, for example
`{"O": 0.5, "OH": 0.25, "F": 0.25}`. A mapping that sums to more than one is
read as a composition per formula unit (T{sub}`x` with x up to 2), and any
shortfall is left as bare sites. The counts on each surface are exact
(largest-remainder rounding).

- `pattern="random"` shuffles the labels with a fixed `seed`. Use several
  seeds to sample configurations.
- `pattern="dispersed"` spreads each minority termination by farthest-point
  sampling, which gives an ordered, low-clustering arrangement.

The lattice constant of a mixed MXene follows Vegard's law over the pure
terminations. Inside a heterostructure, `terminate_interface` re-labels the
termination sites of the strained MXene and recomputes their heights from the
local lattice, so you can match on a uniform primitive cell and set the real
termination afterwards.

## Lattice matching

Both layers are 2D lattices with the vectors as rows of 2x2 matrices. The
search:

1. rotates the top layer (the framework) by each trial angle in
   $[0, 360°/n)$, where n is the rotational order of its lattice;
2. enumerates every supercell of the rotated top lattice with index up to
   `max_top_det` through its Hermite normal form;
3. finds the nearest bottom supercell by rounding the top supercell vectors
   to bottom-lattice coordinates;
4. computes a common cell by splitting the mismatch, and the
   Green-Lagrange strain of each layer, $E = (F^T F - I)/2$, which does not
   depend on rigid rotation;
5. Gauss-reduces the common cell and removes duplicates.

This direction of the search suits a soft, large framework cell on a stiff,
small MXene cell. Rounding to the fine MXene lattice gives small residual
strain even for a single framework cell.

### Strain split

Two sheets bonded to one cell are in force balance when
$Y_b \varepsilon_b = -Y_t \varepsilon_t$, where $Y$ is the 2D stiffness
(N/m). For small strain this gives the common cell

$$ C = \frac{Y_b S_b + Y_t S_t}{Y_b + Y_t}, $$

with $S_b$ and $S_t$ the unstrained supercells. The defaults in
`STIFFNESS_2D` are 330 N/m for MXenes, 340 N/m for graphene, 150 N/m for
C2N and 40 N/m for COFs and 2D MOFs. The COF value is an order-of-magnitude
estimate; measure it with an ML-potential strain scan if the split matters
for your conclusion. `stiffness_top=0` keeps the MXene at its own lattice.

### Choosing a match

`find_matches` returns every match within the limits, sorted by atom count
(`sort="atoms"`), total strain (`"strain"`) or a balance of both
(`"balanced"`, the default for `best_match`). `pareto_front` keeps only the
matches that no other match beats on both atoms and strain.

A square COF on a hexagonal MXene cannot be strain-free in a small cell:
single-COF-cell matches carry 2-4 % strain on the COF. The showcase
therefore compares the supported COF with the free COF in the same strained
cell (the electronic effect of the support) and with the free COF in its own
cell (adding the strain effect).

## Building the cell

`stack` makes both supercells, deforms each homogeneously onto the common
cell (in-plane only; z is untouched), rotates the framework, and places it
`distance` above the highest MXene atom with an in-plane `shift`. It can
also stack several framework sheets (AA or AB) or put one on each side of
the MXene (`both_sides=True`), which gives a symmetric slab that needs no
dipole correction.

## Registry scans

A rigid scan over in-plane shifts and interlayer distances maps the
interfacial energy at very low cost. Shifts over one MXene primitive cell
are enough for a uniformly terminated MXene; a mixed-termination MXene breaks
that symmetry, so scan over the whole supercell (`over="supercell"`) with a
fixed termination seed. Relax the best few registries afterwards
(`relax_interface`) and treat ML energies as a filter for DFT.
