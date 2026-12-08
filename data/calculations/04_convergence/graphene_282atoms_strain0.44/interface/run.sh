#!/bin/bash
#SBATCH --job-name=graphene_282atoms_strain0.44_interface
#SBATCH --partition=normal
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=32
#SBATCH --time=48:00:00
#SBATCH --output=job.%j.out
set -e

module load vasp/6.4
rm -f DONE FAILED
# assemble POTCAR from $VASP_PP_PATH/potpaw_PBE (element order from POSCAR line 6)
if [ ! -s POTCAR ]; then
  : "${VASP_PP_PATH:?set VASP_PP_PATH to the folder that holds potpaw_PBE}"
  declare -A PPV=([Ti]=Ti_sv [V]=V_sv [Nb]=Nb_sv [Mo]=Mo_sv [Co]=Co [Fe]=Fe [Ni]=Ni [Cu]=Cu)
  for el in $(sed -n 6p POSCAR); do
    v=${PPV[$el]:-$el}
    cat "$VASP_PP_PATH/potpaw_PBE/$v/POTCAR" >> POTCAR
  done
fi
# variants: Ti=Ti_sv V=V_sv Nb=Nb_sv Mo=Mo_sv Co=Co Fe=Fe Ni=Ni Cu=Cu
mpirun vasp_std > vasp.log 2>&1 || { touch FAILED; exit 1; }
# Bader charges (needs the Henkelman bader code and chgsum.pl)
if command -v bader >/dev/null; then chgsum.pl AECCAR0 AECCAR2 >/dev/null 2>&1 && bader CHGCAR -ref CHGCAR_sum > bader.log 2>&1 || true; fi
touch DONE
