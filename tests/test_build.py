import numpy as np
import pytest
from ase.neighborlist import neighbor_list

from mxhetero import (
    best_match,
    build_mxene,
    cof366,
    graphene,
    match_layers,
    registry_shifts,
    split_layers,
    stack,
    terminate_interface,
    termination_counts,
)


@pytest.fixture
def gr_match(ti3c2o, gr):
    return best_match(ti3c2o, gr, max_strain=0.01, max_top_det=30, stiffness_top=340)


def test_stack_counts_gap_and_cell(ti3c2o, gr, gr_match):
    h = stack(ti3c2o, gr, gr_match, distance=3.1, vacuum=18.0)
    lay = h.get_array("layer")
    assert (lay == 0).sum() == gr_match.n_bottom * len(ti3c2o)
    assert (lay == 1).sum() == gr_match.n_top * len(gr)
    z = h.positions[:, 2]
    assert z[lay == 1].min() - z[lay == 0].max() == pytest.approx(3.1, abs=1e-6)
    assert np.allclose(h.cell[:2, :2], gr_match.cell)
    assert h.cell[2, 2] == pytest.approx(np.ptp(z) + 18.0)
    assert h.info["match"]["n_atoms"] == len(h)


def test_layer_geometry_follows_strain(ti3c2o, gr, gr_match):
    h = stack(ti3c2o, gr, gr_match)
    _, top = split_layers(h)
    i, j, d = neighbor_list("ijd", top, 1.6)
    # graphene C-C (1.424 A) strained by at most max_strain_top
    eps = gr_match.max_strain_top + 1e-6
    assert np.all(np.abs(d / (2.467 / np.sqrt(3)) - 1) <= eps * 1.01 + 1e-4)
    assert np.all(np.bincount(i) == 3)


def test_registry_shifts(ti3c2o, gr_match):
    s = registry_shifts(ti3c2o, gr_match, n=3)
    assert s.shape == (9, 2)
    assert np.allclose(s[0], 0)
    s2 = registry_shifts(ti3c2o, gr_match, n=2, over="supercell")
    assert np.allclose(s2[-1], 0.5 * (gr_match.cell[0] + gr_match.cell[1]))


def test_shift_moves_only_top(ti3c2o, gr, gr_match):
    h0 = stack(ti3c2o, gr, gr_match)
    h1 = stack(ti3c2o, gr, gr_match, shift=(0.7, 0.3))
    b0, _ = split_layers(h0)
    b1, _ = split_layers(h1)
    assert np.allclose(b0.positions, b1.positions)


def test_terminate_interface_in_strained_cell(ti3c2o, gr, gr_match):
    h = stack(ti3c2o, gr, gr_match)
    n = gr_match.n_bottom
    h2 = terminate_interface(h, {"O": 0.5, "F": 0.5}, surface="interface", seed=0)
    c = termination_counts(h2, 1)
    assert c["O"] + c["F"] == n and abs(c["O"] - c["F"]) <= 1
    assert termination_counts(h2, -1) == {"O": n}
    # framework untouched
    assert (h2.get_array("layer") == 1).sum() == (h.get_array("layer") == 1).sum()
    i, j, d = neighbor_list("ijd", h2, 1.2)
    assert len(d) == 0


def test_hydroxylate_then_back(ti3c2o, gr, gr_match):
    h = stack(ti3c2o, gr, gr_match)
    oh = terminate_interface(h, "OH")
    assert oh.get_chemical_symbols().count("H") == 2 * gr_match.n_bottom
    back = terminate_interface(oh, "O")
    assert back.get_chemical_symbols().count("H") == 0
    assert len(back) == len(h)


def test_multilayer_and_sandwich(ti3c2o, gr, gr_match):
    h = stack(ti3c2o, gr, gr_match, top_layers=2, top_stacking="AB")
    lay = h.get_array("layer")
    assert set(lay) == {0, 1, 2}
    s = stack(ti3c2o, gr, gr_match, both_sides=True)
    assert set(s.get_array("layer")) == {-1, 0, 1}
    with pytest.raises(ValueError):
        stack(ti3c2o, gr, gr_match, top_stacking="ABC")


def test_cof_on_mxene_no_clashes():
    mx = build_mxene("Ti3C2", "O")
    cof = cof366("Co")
    m = match_layers(mx, cof, max_strain=0.03, max_top_det=1)[0]
    h = stack(mx, cof, m, distance=3.0)
    assert 600 < len(h) < 800
    i, j, d = neighbor_list("ijd", h, 0.95)
    assert len(d) == 0


def test_rejects_non_standard_cell(ti3c2o):
    g = graphene()
    g.rotate(20, "x", rotate_cell=True)
    with pytest.raises(ValueError):
        match_layers(ti3c2o, g)
