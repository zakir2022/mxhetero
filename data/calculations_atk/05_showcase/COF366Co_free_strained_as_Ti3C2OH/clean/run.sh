#!/bin/bash
#SBATCH --job-name=COF366Co_free_strained_as_Ti3C2OH_clean
#SBATCH --partition=normal
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=32
#SBATCH --time=48:00:00
#SBATCH --output=job.%j.out
set -e

rm -f DONE FAILED
mpiexec -n "${SLURM_NTASKS:-${NCPUS:-1}}" atkpython atk.py > atk.log 2>&1 || { touch FAILED; exit 1; }
touch DONE
