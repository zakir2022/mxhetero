from collections import Counter

import numpy as np
import pytest
from ase.neighborlist import neighbor_list

from mxhetero import as_layer, c2n, cof366, graphene


def bonds(a, cut=1.75):
    i, j, d = neighbor_list("ijd", a, cut)
    return i, j, d


def test_graphene():
    g = graphene()
    _, _, d = bonds(g)
    assert np.allclose(d, 2.467 / np.sqrt(3), atol=1e-3)


def test_c2n_connectivity():
    a = c2n()
    assert a.get_chemical_formula() == "C12N6"
    i, _, d = bonds(a)
    cn = Counter(zip(a.get_chemical_symbols(), np.bincount(i, minlength=len(a))))
    assert cn == {("C", 3): 12, ("N", 2): 6}
    assert d.max() < 1.45 and d.min() > 1.30


@pytest.mark.parametrize("metal,formula", [("Co", "C60H36CoN8"), (None, "C60H38N8"), ("Fe", "C60H36FeN8")])
def test_cof366(metal, formula):
    a = cof366(metal)
    assert a.get_chemical_formula() == formula
    i, j, d = bonds(a, 2.1)
    assert d.min() > 0.99
    # no H closer than 1.8 A to another H (tilted phenyls avoid clashes)
    h = [k for k in range(len(a)) if a[k].symbol == "H"]
    from ase.geometry import get_distances

    _, D = get_distances(a.positions[h], cell=a.cell, pbc=True)
    D[np.eye(len(h), dtype=bool)] = 9
    assert D.min() > 1.8
    if metal:
        m = [k for k in range(len(a)) if a[k].symbol == metal][0]
        nn = sorted(d[i == m])
        assert len(nn) == 4 and nn[0] == pytest.approx(2.05, abs=0.02)
    assert np.allclose(a.cell.lengths()[:2], a.cell.lengths()[0])


def test_as_layer_picks_one_sheet_from_stacked_bulk():
    g = graphene()
    bulk = g.repeat((1, 1, 1))
    bulk.cell[2, 2] = 3.35
    bulk.positions[:, 2] = 0.0
    bulk = bulk.repeat((1, 1, 2))  # AA bilayer period 6.7
    # tilt the cell to test re-orientation
    bulk.rotate(30, "x", rotate_cell=True)
    one = as_layer(bulk, vacuum=15.0)
    assert len(one) == 2
    assert np.allclose(one.cell[0, 1:], 0) and np.allclose(one.cell[1, 2], 0)
    assert np.allclose(one.cell[2, :2], 0) and one.cell[2, 2] == pytest.approx(15.0)
    both = as_layer(bulk, layer=None)
    assert len(both) == 4
