# Worked example: the support-shift figure

This example reproduces the paper's support-shift figure end to end.

1. **Build the bundle** (laptop, seconds):

   ```bash
   mxhetero bundle showcase -o showcase --lattice-table lattice_table.json
   ```

   It contains COF-366-Co on Ti3C2O2 and Ti3C2(OH)2, the clean Co site and
   the *H, *COOH and *CO intermediates on the supported COF, on the free COF
   strained to the same cell and on the free COF in its own cell, the MXenes
   alone, SCF runs for charge transfer and work function, and the gas
   references (H2, H2O, CO, CO2).

2. **Pick the registry** (GPU node, about an hour with MACE-MP):

   ```bash
   cd showcase/prescan && sbatch run.sh
   ```

   This rebuilds the bundle at the ML-preferred registry and distance.

3. **Run the DFT** (cluster): `./submit_all.sh`, then `./status.sh`.

4. **Collect**: `mxhetero collect showcase` writes `results.json`.

5. **Plot**:

   ```bash
   python examples/support_shift_figure.py showcase/results.json -o support_shift.png
   ```

   The left panel shows the reaction energies of each intermediate in the
   four settings; the right panel shows the support shift (supported minus
   free, same cell) for each MXene.

The reaction energies are CHE energies against CO2, H2 and H2O before ZPE
and entropy corrections; add those (for example with reticore's
`harmonic_correction` and `ideal_gas_correction`) before quoting free
energies.

The figure itself is added to this page once the DFT runs are complete.
