"""Write the tutorial notebooks from the cell lists below.

Run from this folder: ``python make_notebooks.py``. The notebooks are the
source of truth after that; this script just keeps them easy to review.
"""

from pathlib import Path

import nbformat as nbf

HERE = Path(__file__).parent


def nb(cells):
    book = nbf.v4.new_notebook()
    book.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
    for kind, src in cells:
        src = src.strip("\n")
        book.cells.append(nbf.v4.new_markdown_cell(src) if kind == "md" else nbf.v4.new_code_cell(src))
    return book


T1 = [
    ("md", """
# Tutorial 1: Ti3C2Tx with mixed terminations

This tutorial builds MXene slabs from the library: uniform terminations,
mixed random or dispersed terminations, a reported experimental
composition, and a Janus slab. Everything runs in seconds on a laptop.
"""),
    ("code", """
import numpy as np
from ase.visualize.plot import plot_atoms
import matplotlib.pyplot as plt

from mxhetero import MXENES, build_mxene, lattice_constant, termination_counts
from mxhetero.mxene import REPORTED_TERMINATIONS, LATTICE
print(MXENES)
"""),
    ("md", """
## Uniform terminations

`build_mxene` returns a hexagonal slab with a along x and c along z. The
lattice constant comes from the library table (approximate PBE values; the
library bundle replaces them with your own relaxed values).
"""),
    ("code", """
for t in ["bare", "O", "OH", "F"]:
    s = build_mxene("Ti3C2", t)
    print(f"{t:5s} {s.get_chemical_formula():12s} a = {s.info['mxene_a']:.3f} A  thickness = {np.ptp(s.positions[:, 2]):.2f} A")
"""),
    ("md", """
## Mixed terminations

Give fractions per site. Counts are exact (largest-remainder rounding), and
`seed` fixes the random arrangement. The lattice constant follows Vegard's
law over the pure terminations.
"""),
    ("code", """
mix = {"O": 0.5, "OH": 0.25, "F": 0.25}
s = build_mxene("Ti3C2", mix, size=(4, 4), seed=7)
print(s.get_chemical_formula(), "a =", round(s.info["mxene_a"], 4), "A")
print("top   :", termination_counts(s, 1))
print("bottom:", termination_counts(s, -1))
"""),
    ("code", """
fig, axes = plt.subplots(1, 2, figsize=(8, 4))
plot_atoms(s, axes[0], radii=0.5)
axes[0].set_title("top view, random")
d = build_mxene("Ti3C2", {"O": 0.75, "F": 0.25}, size=(4, 4), pattern="dispersed")
plot_atoms(d, axes[1], radii=0.5)
axes[1].set_title("O/F 3:1, dispersed")
for ax in axes:
    ax.set_axis_off()
"""),
    ("md", """
## A reported composition

`REPORTED_TERMINATIONS` holds compositions per formula unit from solid-state
NMR. They sum to less than 2, so the remaining sites are left bare. Check
the source before you rely on them, and replace them with values for your
own samples.
"""),
    ("code", """
print(REPORTED_TERMINATIONS)
hf = build_mxene("Ti3C2", "hf", size=(5, 5), seed=1)
print(hf.get_chemical_formula(), termination_counts(hf))
"""),
    ("md", """
## Janus and other MXenes
"""),
    ("code", """
j = build_mxene("Mo2C", "O", top="F")
print(j.get_chemical_formula(), termination_counts(j, -1), termination_counts(j, 1))
for name in MXENES:
    print(name, {t: lattice_constant(name, t) for t in ("O", "OH", "F")})
"""),
    ("code", """
from ase.io import write
write("Ti3C2_mixed.vasp", s)  # any ASE format
"""),
]

T2 = [
    ("md", """
# Tutorial 2: match a COF-366 layer to Ti3C2O2 and read the strain report

A square COF cannot sit on a hexagonal MXene without strain, and a soft
framework should take most of it. `match_layers` searches commensurate
supercells and splits the mismatch in proportion to each layer's 2D
stiffness.
"""),
    ("code", """
from mxhetero import build_mxene, cof366, match_layers, pareto_front, stack
from mxhetero.interface import STIFFNESS_2D

mx = build_mxene("Ti3C2", "O")
cof = cof366("Co")
print(cof.get_chemical_formula(), cof.cell.lengths()[:2])
print("stiffness (N/m):", STIFFNESS_2D)
"""),
    ("code", """
ms = match_layers(mx, cof, max_strain=0.04, max_top_det=1, max_atoms=1000, sort="balanced")
print(len(ms), "matches; the first one trades atom count against strain")
for m in pareto_front(ms):
    print(m.summary())
"""),
    ("md", """
Each match records the rotation of the COF, the integer supercell
matrices of both layers, the common cell, and the Green-Lagrange strain of
each layer. The MXene takes only a small fraction of the mismatch because it
is roughly eight times stiffer.
"""),
    ("code", """
m = ms[0]
for k, v in m.as_dict().items():
    print(f"{k:28s} {v}")
"""),
    ("md", """
## How the split changes with stiffness

Making the top layer stiffer moves strain onto the MXene. With
`stiffness_top=0` the MXene keeps its own lattice and the COF takes all of
the mismatch.
"""),
    ("code", """
from mxhetero.interface import green_lagrange, split_strain
import numpy as np
m = ms[0]
for y in (0.0, 40.0, 150.0, 330.0):
    C = split_strain(m.bottom_cell, m.top_cell, stiffness_bottom=330.0, stiffness_top=y)
    et = np.abs(np.linalg.eigvalsh(green_lagrange(m.top_cell, C))).max()
    eb = np.abs(np.linalg.eigvalsh(green_lagrange(m.bottom_cell, C))).max()
    print(f"Y_top = {y:5.0f} N/m: COF {100*et:.2f} %, MXene {100*eb:.2f} %")
"""),
    ("md", """
## Build the cell
"""),
    ("code", """
h = stack(mx, cof, ms[0], distance=3.2)
print(h.get_chemical_formula(), len(h), "atoms; cell", h.cell.lengths().round(2))
import numpy as np
print("atoms per layer:", np.bincount(h.get_array("layer")))
"""),
    ("code", """
from mxhetero import terminate_interface, termination_counts
hm = terminate_interface(h, {"O": 0.6, "OH": 0.2, "F": 0.2}, surface="interface", seed=3)
print("interface side:", termination_counts(hm, 1), " outer side:", termination_counts(hm, -1))
"""),
    ("md", """
The same works for any framework CIF: `read_layer("my_cof.cif")` takes one
sheet out of a stacked bulk cell and puts it in the standard orientation.
"""),
]

T3 = [
    ("md", """
# Tutorial 3: registry and interlayer-distance scan

The scan slides the framework over the MXene on a grid and changes the gap,
with both layers rigid. Use a universal ML potential (`"mace-mp"`, with D3
dispersion) on a GPU for real work. This tutorial falls back to a toy
interlayer-only Lennard-Jones potential when MACE is not installed, so it
runs anywhere; its numbers are only illustrative.
"""),
    ("code", """
import numpy as np
import matplotlib.pyplot as plt
from mxhetero import best_match, build_mxene, graphene, get_calculator, registry_scan

try:
    calc = get_calculator("mace-mp", device="cpu")
    toy = False
except ImportError:
    calc = get_calculator("lj")  # interlayer-only toy potential
    toy = True
print("toy interlayer LJ: numbers are illustrative only" if toy else "MACE-MP + D3")
"""),
    ("code", """
mx = build_mxene("Ti3C2", "O")
g = graphene()
m = best_match(mx, g, max_strain=0.01, max_top_det=30, stiffness_top=340)
print(m.summary())
res = registry_scan(mx, g, m, calc, distances=(2.8, 3.0, 3.2, 3.4, 3.6, 3.9), n=4)
b = res.best
print(f"best shift {np.round(b.shift, 3)} A, optimal distance {res.optimal_distance():.2f} A")
print(f"binding {1000*b.binding:.2f} meV/A^2 = {b.binding_J_m2:.3f} J/m^2, corrugation {res.corrugation():.3f} meV/A^2")
"""),
    ("md", """
This graphene cell is 19 graphene cells on 13 MXene cells: the two lattices
are rotated and nearly incommensurate, so every registry samples all local
stackings and the corrugation is close to zero. Registry matters for small
commensurate cells and for frameworks whose metal sites or linkers sit over
specific MXene sites.
"""),
    ("code", """
fig, ax = plt.subplots(1, 2, figsize=(9, 3.5))
pts = [p for p in res.points if np.allclose(p.shift, b.shift)]
ax[0].plot([p.distance for p in pts], [1000 * p.binding for p in pts], "o-")
ax[0].set_xlabel("interlayer distance (A)"); ax[0].set_ylabel("E_b (meV/A^2)")
rm = res.registry_map()
sc = ax[1].scatter(rm[:, 0], rm[:, 1], c=rm[:, 2], s=120)
fig.colorbar(sc, ax=ax[1], label="E_b (meV/A^2)")
ax[1].set_xlabel("shift x (A)"); ax[1].set_ylabel("shift y (A)"); ax[1].set_aspect("equal")
fig.tight_layout()
"""),
    ("md", """
For a mixed-termination MXene, re-terminate each scanned cell with a fixed
seed and scan over the whole supercell, because the primitive-cell symmetry
is broken:

```python
from mxhetero import terminate_interface
res = registry_scan(mx, g, m, calc, n=6, over="supercell",
                    prepare=lambda a: terminate_interface(a, "hf", seed=1))
```

Then relax the best registry with `relax_interface` and send it to DFT.
"""),
    ("code", """
from mxhetero import relax_interface, stack
h = stack(mx, g, m, distance=res.optimal_distance(), shift=b.shift)
if toy:
    print("skipped: the toy potential has no intralayer forces, so relaxing with it is meaningless")
else:
    r = relax_interface(h, calc, fmax=0.05, steps=300, fix_bottom_layers=2)
    print(f"relaxed E_b = {1000 * r.binding:.2f} meV/A^2, converged: {r.converged}")
"""),
]

T4 = [
    ("md", """
# Tutorial 4: place a Co site on the supported COF and write DFT inputs

Site finding, metalation and adsorbate templates come from the reticore
core library. Here a free-base COF-366 sheet
is matched to Ti3C2(OH)2, the porphyrin N4 pocket is found in the supported
layer, Co is inserted, and the HER and CO2RR intermediates are built both on
the supported and on the free-standing COF.
"""),
    ("code", """
from mxhetero import build_mxene, cof366, match_layers, stack
from mxhetero.sites import find_framework_sites, metalate_framework, supported_intermediates

mx = build_mxene("Ti3C2", "OH")
cof = cof366(None)  # free base
m = match_layers(mx, cof, max_strain=0.04, max_top_det=1)[0]
h = stack(mx, cof, m, distance=3.0)
sites = find_framework_sites(h)
print([(s.kind, s.donors) for s in sites])
"""),
    ("code", """
hc, co = metalate_framework(h, sites[0], "Co")
print(hc[co].symbol, "at", hc[co].position.round(2), "layer", hc.get_array("layer")[co])
models = supported_intermediates(hc, "CO2RR_CO", metal="Co")
for mdl in models:
    print(f"{mdl.state:7s} supported {len(mdl.supported)} atoms, free {len(mdl.free)} atoms")
"""),
    ("md", """
## DFT inputs

`write_interface_set` writes the interface and both isolated layers in the
same cell, with D3(BJ) dispersion and a dipole correction centred on the
slab. Use `task="scf"` for the charge-density and local-potential files that
the charge-transfer and work-function analysis need.
"""),
    ("code", """
from mxhetero import write_interface_set, write_slab
dirs = write_interface_set(hc, "tutorial4_dft", code="vasp", task="relax")
print(dirs)
print(open(dirs["interface"] / "INCAR").read())
for mdl in models[1:]:
    write_slab(mdl.supported, f"tutorial4_dft/{mdl.state.strip('*')}_supported", "vasp", "relax")
"""),
    ("md", """
Quantum ESPRESSO (`code="qe"`) and CP2K (`code="cp2k"`) inputs carry the
same settings. For a whole set of calculations with scheduler scripts, see
the chapter on server bundles.
"""),
]

for name, cells in [("01_mxene_terminations", T1), ("02_match_cof366", T2), ("03_registry_scan", T3), ("04_cobalt_site_dft", T4)]:
    nbf.write(nb(cells), HERE / f"{name}.ipynb")
    print("wrote", name)
