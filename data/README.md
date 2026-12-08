# Calculation inputs and outputs

Every DFT calculation behind the validation and showcase results, written by
`mxhetero bundle all -o data/calculations` (mxhetero 0.1.0). The inputs can be
regenerated from the package alone; they are kept here so that every file can be
inspected and rerun as is.

| Folder | Jobs | Purpose |
| --- | --- | --- |
| `01_library` | 140 | E(a) scans of 5 MXenes x 4 terminations -> lattice constants |
| `02_benchmark_graphene` | 18 | graphene on Ti3C2O2 / Ti3C2(OH)2 / Ti3C2F2 |
| `03_benchmark_c2n` | 18 | C2N on the same supports |
| `04_convergence` | 12 | one interface at increasing cell size / decreasing strain |
| `05_showcase` | 32 | COF-366-Co on Ti3C2O2 and Ti3C2(OH)2: *H, *COOH, *CO, supported and free |

Each bundle has its own `README.md`, `manifest.json` (what each job is and how
results combine), `server.toml` and scheduler scripts. Each job folder holds
`INCAR`, `KPOINTS`, `POSCAR`, `mxhetero.json` (settings and provenance),
`order.txt` and `layers.txt`.

## Not included

- **POTCARs.** They are licensed by VASP Software GmbH and cannot be
  redistributed. `run.sh` assembles them from your own `$VASP_PP_PATH`
  (PBE, variants listed in `server.toml`).

## Outputs

After the runs, each job folder gets its small outputs (`OUTCAR`, `CONTCAR`,
`OSZICAR`, `vasprun.xml` compressed with gzip, `ACF.dat` where Bader was run),
and each bundle gets `results.json` / `results.csv` from `mxhetero collect`.
Large volumetric files (CHGCAR, LOCPOT, WAVECAR) go to the Zenodo record of the
release instead of git; the `.gitignore` keeps them out.

To rerun: copy a bundle to your cluster, edit `server.toml`, run `./configure.sh`,
`export VASP_PP_PATH=...`, then `./submit_all.sh`.

## QuantumATK inputs (`calculations_atk/`)

The same five bundles for QuantumATK, written by
`mxhetero bundle all --code atk -o data/calculations_atk` with reticore 0.3.1:
LCAO PBE, PseudoDojo Medium basis, D3(BJ), spin-polarised, with Neumann
boundary conditions at both vacuum ends in place of the dipole correction.

| Folder | Jobs | Run order |
| --- | --- | --- |
| `01_library` | 20 | tier 1: one in-plane cell relaxation (c fixed) per MXene/termination, replacing the 140-job E(a) scan |
| `05_showcase` | 32 | tier 1: the paper's COF-366-Co on Ti3C2O2 / Ti3C2(OH)2 result (up to 883 atoms) |
| `02_benchmark_graphene` | 18 | tier 2: method check against literature binding energies |
| `03_benchmark_c2n` | 18 | tier 3 |
| `04_convergence` | 12 | tier 3 |

To run: put the site's QuantumATK module under `modules` in `server.toml` and
run `./configure.sh` (or edit the `module load` line in the `run.sh` files),
then `./submit_all.sh`. Each job writes `atk_result.json` and `atk.log`;
`atk_api.log` lists which API spelling was used, so check it after the first
job. `mxhetero collect <bundle>` reads the results. Run the reticore smoke
tests first on a new installation (see the reticore documentation).
