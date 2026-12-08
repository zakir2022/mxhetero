import numpy as np
import pytest

from mxhetero import best_match, get_calculator, registry_scan, relax_interface, stack


@pytest.fixture
def setup(ti3c2o, gr):
    m = best_match(ti3c2o, gr, max_strain=0.01, max_top_det=30, stiffness_top=340)
    return ti3c2o, gr, m


def test_registry_scan_lj(setup):
    mx, g, m = setup
    calc = get_calculator("lj")
    res = registry_scan(mx, g, m, calc, distances=(2.6, 3.0, 3.4, 3.8, 4.4), n=2)
    assert len(res.points) == 4 * 5
    assert res.best.binding < 0
    d = res.optimal_distance()
    assert 2.6 <= d <= 4.4
    rm = res.registry_map()
    assert rm.shape == (4, 3)
    assert res.corrugation() >= 0
    t = res.table()[0]
    assert set(t) >= {"shift_x", "distance", "binding_meV_A2", "binding_J_m2"}
    assert t["binding_J_m2"] == pytest.approx(t["binding_meV_A2"] / 1000 * 16.02176634)


def test_relax_interface_lj(setup):
    mx, g, m = setup
    h = stack(mx, g, m, distance=3.4)
    r = relax_interface(
        h, get_calculator("lj"), fmax=0.5, steps=5, fix_bottom_layers=2, relax_references=False
    )
    assert np.isfinite(r.energy) and np.isfinite(r.binding)
    assert r.atoms.constraints


def test_unknown_calculator():
    with pytest.raises(ValueError):
        get_calculator("no-such-potential")


def test_committee_scan(setup):
    from mxhetero import committee_scan
    from mxhetero.scan import InterlayerLJ

    mx, g, m = setup
    calcs = {"a": InterlayerLJ(), "b": InterlayerLJ(epsilon=0.006)}
    cs = committee_scan(mx, g, m, calcs, threshold=0.0, distances=(3.0, 3.4, 3.8), n=2)
    assert set(cs.results) == {"a", "b"} and len(cs.points) == 4 * 3
    assert cs.std.shape == (12,) and (cs.std > 0).all()
    assert len(cs.flagged()) == 12
    # Same functional form, scaled well depth: the same registry ranking.
    assert cs.agree() and cs.rank_correlation() == pytest.approx(1.0)
    assert len(cs.dft_candidates(k=2)) == 2
    s = cs.summary()
    assert s["agree_on_best"] and s["n_flagged"] == 12
    row = cs.table()[0]
    assert {"binding_mean_meV_A2", "binding_std_meV_A2", "binding_a_meV_A2", "flag"} <= set(row)
    same = committee_scan(mx, g, m, {"a": InterlayerLJ(), "b": "lj"}, distances=(3.4,), n=2)
    assert same.std.max() == pytest.approx(0, abs=1e-12) and not same.flagged()
    with pytest.raises(ValueError):
        committee_scan(mx, g, m, {"a": InterlayerLJ()})
