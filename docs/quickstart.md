# Quickstart (10 minutes)

This walk-through builds a COF-366-Co sheet on Ti3C2Tx with mixed
terminations and writes VASP inputs for the interface and its references.

## 1. An MXene and a framework

```python
from mxhetero import build_mxene, cof366

mx = build_mxene("Ti3C2", "O")   # primitive Ti3C2O2, a = 3.03 A (library value)
cof = cof366("Co")               # one COF-366-Co sheet, 105 atoms, a ~ 25.8 A
```

Any framework works: `read_layer("my_cof.cif")` takes one sheet from a
stacked CIF and puts it in the standard orientation (a along x, the layer in
the xy plane).

## 2. Find a commensurate cell

```python
from mxhetero import match_layers

ms = match_layers(mx, cof, max_strain=0.04, max_top_det=1, sort="balanced")
for m in ms[:3]:
    print(m.summary())
```

```text
theta=   3.00  top x1   bottom x86   a= 25.880 b= 26.348 g= 90.69  strain top  2.172%  bottom  0.271%  atoms 707
...
```

The COF (soft) takes 2.2 % strain and the MXene (stiff) 0.3 %. `max_top_det`
allows larger framework supercells; `max_atoms` caps the cell size.

## 3. Build the heterostructure and set the terminations

```python
from mxhetero import stack, terminate_interface

h = stack(mx, cof, ms[0], distance=3.2)
h = terminate_interface(h, {"O": 0.6, "OH": 0.2, "F": 0.2}, seed=1)
h.write("COF366Co_on_Ti3C2Tx.vasp")
```

Every atom carries a `layer` label (0 for the MXene, 1 for the framework),
which the scans, DFT writers and analysis use.

## 4. Pick the registry (optional, needs an ML potential)

```python
from mxhetero import get_calculator, registry_scan

res = registry_scan(mx, cof, ms[0], get_calculator("mace-mp"), n=4)
print(res.best.shift, res.optimal_distance(), 1000 * res.best.binding, "meV/A^2")
```

## 5. Write DFT inputs

```python
from mxhetero import write_interface_set

write_interface_set(h, "dft/COF366Co_Ti3C2Tx", code="vasp", task="relax")
```

This writes `interface/`, `mxene/` and `framework/`, all in the same cell,
with D3(BJ) dispersion and a dipole correction. Supply POTCARs yourself.

## The same from the command line

```bash
mxhetero match Ti3C2 cof366 --max-strain 0.04 --max-top-det 1
mxhetero build Ti3C2 cof366 --max-strain 0.04 --max-top-det 1 \
    --mixed O:0.6,OH:0.2,F:0.2 --dft dft/COF366Co_Ti3C2Tx -o h.vasp
```

Next: the tutorials, then {doc}`bundles` for running whole calculation sets
on a cluster.
