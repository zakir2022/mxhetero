# Server job bundles

A bundle is a folder you copy to a cluster and submit. Each calculation has
its own folder with the DFT inputs and a `run.sh`; the bundle root holds:

| File | Purpose |
| --- | --- |
| `server.toml` | scheduler, partition, cores, wall time, modules and run commands |
| `configure.sh` | rewrites every `run.sh` from `server.toml` (needs mxhetero on the server) |
| `submit_all.sh` | submits every job that has not finished; safe to re-run |
| `status.sh` | counts finished, failed and pending jobs |
| `jobs.txt` | the job folders, in order |
| `manifest.json` | what each job is and how results combine |
| `README.md` | what the bundle computes and what to do afterwards |

A job writes `DONE` when the code exits normally and `FAILED` otherwise.
`submit_all.sh` skips finished and already-submitted jobs, so after a failure
you fix the inputs, delete `SUBMITTED` in that folder and run it again.

## The validation bundles

```bash
mxhetero bundle all -o bundles            # all five
mxhetero bundle showcase -o showcase      # one of them
mxhetero bundle all -o bundles --server my_cluster.toml --lattice-table lattice_table.json
```

| Bundle | Jobs | What it gives |
| --- | --- | --- |
| `01_library` | 140 small slabs | E(a) for 5 MXenes x 4 terminations -> `lattice_table.json` |
| `02_benchmark_graphene` | 18 | graphene on Ti3C2O2, Ti3C2(OH)2 and Ti3C2F2: binding, charge transfer, work function |
| `03_benchmark_c2n` | 18 | the same for C2N |
| `04_convergence` | 12 | one interface from the smallest to the lowest-strain cell |
| `05_showcase` | 32 (+ ML prescan) | COF-366-Co on Ti3C2O2 and Ti3C2(OH)2 with *H, *COOH and *CO, supported and free |

Run the library bundle first, then rebuild the others with
`--lattice-table lattice_table.json`, so that every interface uses your own
relaxed lattice constants.

## Running a bundle

1. Copy it to the cluster (`rsync -a bundles/05_showcase cluster:work/`).
2. Edit `server.toml` and run `./configure.sh`, or edit the `run.sh` files.
3. `export VASP_PP_PATH=/path/to/potentials` (the folder holding `potpaw_PBE`).
4. Optional for the showcase: `cd prescan && sbatch run.sh` on a GPU node.
   It runs the MACE registry and distance scan and rebuilds the bundle at the
   preferred registry.
5. `./submit_all.sh`, then `./status.sh` from time to time.
6. `mxhetero collect .` reads every finished job and writes `results.json`
   and `results.csv`.

## What `collect` computes

- **interface** groups: $E_b = E_{int} - E_{MXene} - E_{framework}$ in eV,
  meV/A{sup}`2` and J/m{sup}`2`.
- **lattice** groups: a parabola fit of E(a), the equilibrium lattice
  constant, and `lattice_table.json`.
- **dG** groups: reaction energies against gas references, for example
  $\Delta E(\mathrm{*H}) = E(\mathrm{*H}) - E(\mathrm{*}) - \tfrac12 E(\mathrm{H_2})$, before ZPE and entropy
  corrections.
- **shift** groups: supported minus free for each reaction energy.

## Writing your own bundle

```python
from mxhetero.dft import kpoint_grid, write_slab
from mxhetero.jobs import Job, ServerConfig, write_bundle

jobs = []
for name, atoms in my_structures.items():
    write_slab(atoms, f"mybundle/{name}", code="vasp", task="relax")
    jobs.append(Job(name, "vasp", "relax", gamma_only=kpoint_grid(atoms) == (1, 1, 1)))
write_bundle("mybundle", jobs, ServerConfig(partition="normal", ntasks_per_node=64))
```
