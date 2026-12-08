#!/bin/bash
#SBATCH --job-name=prescan
#SBATCH --partition=normal
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=32
#SBATCH --time=48:00:00
#SBATCH --output=job.%j.out
set -e

module load vasp/6.4
rm -f DONE FAILED
python run.py > run.log 2>&1 || { touch FAILED; exit 1; }
touch DONE
