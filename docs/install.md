# Installation

MXHetero needs Python 3.11 or newer. Its only required dependencies are ASE
and NumPy, so the core (building, matching, writing inputs, analysis) runs on
any laptop.

## pip

```bash
pip install mxhetero                 # core
pip install "mxhetero[reticore]"     # + metal sites and adsorbates from reticore
pip install "mxhetero[mace]"         # + MACE-MP for registry scans
pip install "mxhetero[plot]"         # + matplotlib for figures
```

Until the first public release, install from the repository:

```bash
git clone https://github.com/zakir2022/mxhetero
cd mxhetero
pip install -e ".[dev]"
```

## conda

```bash
conda create -n mxhetero -c conda-forge python=3.12 ase numpy matplotlib
conda activate mxhetero
pip install mxhetero        # or: pip install -e . from a clone
```

For ML scans on a GPU, install PyTorch for your CUDA version first (see
pytorch.org), then `pip install mace-torch`.

## Optional pieces

| Feature | Needs |
| --- | --- |
| Metal sites and intermediates on the supported framework | `reticore` |
| Registry scans with a universal potential | `mace-torch` (MACE-MP) or `fairchem-core` (UMA) |
| Bader charges | the Henkelman group `bader` program and VASP's `chgsum.pl`, on the server |
| Building this manual | `pip install -e ".[docs]"`, then `sphinx-build docs docs/_build/html` |

## Check the install

```bash
mxhetero --version
mxhetero match Ti3C2 graphene --max-strain 0.01 --max-top-det 30 -n 3
python -m pytest -q          # from a clone, about one minute
```
