# FAQ and common failures

**`best_match` says there is no commensurate cell.**
Raise `max_strain`, `max_top_det` or `max_atoms`. A square framework on a
hexagonal MXene needs either 2-4 % framework strain in a single framework
cell or a larger framework supercell (`max_top_det=2`, about twice the atoms).

**The matching is slow.**
Time grows with `max_top_det` and the number of angles. For a 25 A framework,
`max_top_det=1` or `2` with `angle_step=0.5` takes seconds. For small cells
like graphene, `max_top_det=30` takes a few seconds.

**`as_layer` returns the wrong number of atoms.**
It splits the structure into sheets at gaps larger than `tol` (1 A) along the
stacking direction. Corrugated or tilted frameworks can need a larger `tol`;
use `layer=None` to keep all atoms.

**My mixed termination counts are off by one.**
Counts per surface are rounded to whole sites by the largest-remainder rule.
Use a supercell whose number of sites makes your fractions exact (for 1/3,
a multiple of 3 sites).

**VASP complains about the POTCAR order.**
The bundles build POTCARs from the element line of each POSCAR. If you write
inputs by hand, concatenate POTCARs in the order of POSCAR line 6.

**The two vacuum levels differ a lot.**
That is the interface dipole, which is why the dipole correction is on. Check
that the vacuum is at least 15 A and that `work_function` finds plateaus
(plot `planar_average(v)`).

**The SCF does not converge for the large cells.**
Use `ALGO = All` or `Normal` with smaller `AMIX`, start from the relaxed
geometry, and for open-shell metal sites fix the spin with `NUPDOWN` first,
then release it.

**Can I relax the in-plane cell of a slab in VASP?**
Not with a standard VASP build. The library bundle fits E(a) instead. QE
(`cell_dofree = '2Dxy'`) and CP2K can relax the cell directly.

**Which numbers in the library are measured, and which are estimates?**
Lattice constants, bond lengths and 2D stiffnesses are rounded literature
values meant as starting points. Replace them with your own (the library
bundle, `load_lattice_table`, the `stiffness_*` arguments) before drawing
conclusions.
