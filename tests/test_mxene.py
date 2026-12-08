import numpy as np
import pytest
from ase.neighborlist import neighbor_list

from mxhetero import mxene as mx
from mxhetero.mxene import (
    MXENES,
    build_mxene,
    lattice_constant,
    load_lattice_table,
    parse_formula,
    termination_counts,
)


def test_parse_formula():
    assert parse_formula("Ti3C2") == ("Ti", 2, "C")
    assert parse_formula("Mo2C") == ("Mo", 1, "C")
    assert parse_formula("V2N") == ("V", 1, "N")
    with pytest.raises(ValueError):
        parse_formula("Ti2C2")


@pytest.mark.parametrize("name", MXENES)
@pytest.mark.parametrize("term", ["O", "OH", "F", "Cl", "bare"])
def test_library_builds_sane_slabs(name, term):
    a = build_mxene(name, term)
    M, n, X = parse_formula(name)
    syms = a.get_chemical_symbols()
    assert syms.count(M) == n + 1 and syms.count(X) == n
    nT = {"O": 2, "OH": 2, "F": 2, "Cl": 2, "bare": 0}[term]
    t = "O" if term == "OH" else term
    if term != "bare":
        assert syms.count(t) == nT
    if term == "OH":
        assert syms.count("H") == 2
    i, j, d = neighbor_list("ijd", a, 3.5)
    assert d.min() > 0.9
    # M-X distances match the bond table
    mxd = [dd for ii, jj, dd in zip(i, j, d) if a[ii].symbol == M and a[jj].symbol == X]
    assert min(mxd) == pytest.approx(mx.BOND_MX[(M, X)], abs=0.02)
    assert a.info["mxene_a"] == pytest.approx(lattice_constant(name, term))
    assert np.allclose(a.cell[2, :2], 0)


def test_mixed_termination_counts_exact():
    a = build_mxene("Ti3C2", {"O": 0.5, "OH": 0.25, "F": 0.25}, size=(4, 4), seed=3)
    for s in (1, -1):
        assert termination_counts(a, s) == {"O": 8, "OH": 4, "F": 4}
    assert a.get_chemical_symbols().count("H") == 8


def test_random_seed_reproducible_and_varies():
    t = {"O": 0.5, "F": 0.5}
    a1 = build_mxene("Ti2C", t, size=(4, 4), seed=1)
    a2 = build_mxene("Ti2C", t, size=(4, 4), seed=1)
    a3 = build_mxene("Ti2C", t, size=(4, 4), seed=2)
    assert a1.get_chemical_symbols() == a2.get_chemical_symbols()
    assert a1.get_chemical_symbols() != a3.get_chemical_symbols()


def test_reported_preset_and_formula_unit_scaling():
    a = build_mxene("Ti3C2", "hf", size=(5, 5))
    c = termination_counts(a)
    total = sum(c.values())
    # Hope et al. HF composition sums to 1.46 T per formula unit -> 73 % coverage
    assert total == pytest.approx(0.73 * 50, abs=2)
    assert c["F"] > c["O"] > c["OH"]


def test_dispersed_pattern_spreads_minority():
    a = build_mxene("Ti3C2", {"O": 0.75, "F": 0.25}, size=(4, 4), pattern="dispersed")
    from ase.geometry import get_distances

    F = [i for i in range(len(a)) if a[i].symbol == "F" and a.get_array("mx_surface")[i] == 1]
    _, D = get_distances(a.positions[F], cell=a.cell, pbc=a.pbc)
    D[np.eye(len(F), dtype=bool)] = np.inf
    # 4 F on a 4x4 hexagonal grid (a ~ 3.06): spread to the 2x2 superlattice
    assert D.min() > 5.5


def test_janus():
    a = build_mxene("Mo2C", "O", top="F")
    assert termination_counts(a, -1) == {"O": 1}
    assert termination_counts(a, 1) == {"F": 1}
    assert a.info["mxene_a"] == pytest.approx(
        0.5 * (lattice_constant("Mo2C", "O") + lattice_constant("Mo2C", "F"))
    )


def test_vegard_and_table_override():
    a = lattice_constant("Ti3C2", {"O": 0.5, "F": 0.5})
    assert a == pytest.approx(0.5 * (mx.LATTICE[("Ti3C2", "O")] + mx.LATTICE[("Ti3C2", "F")]))
    old = mx.LATTICE[("Ti3C2", "O")]
    try:
        load_lattice_table({"Ti3C2": {"O": 3.111}})
        assert lattice_constant("Ti3C2", "O") == 3.111
    finally:
        mx.LATTICE[("Ti3C2", "O")] = old


@pytest.mark.parametrize("site", ["fcc", "hcp", "top"])
def test_termination_sites(site):
    a = build_mxene("Ti2C", "O", site=site)
    role = a.get_array("mx_role")
    surf = a.get_array("mx_surface")
    o_top = a.positions[(role == 2) & (surf == 1)][0]
    m_top = a.positions[(role == 0) & (surf == 1)][0]
    x = a.positions[role == 1][0]
    m_bot = a.positions[(role == 0) & (surf == -1)][0]

    def same_xy(p, q):
        from ase.geometry import find_mic

        v, _ = find_mic(np.array([[*(p[:2] - q[:2]), 0.0]]), a.cell, a.pbc)
        return np.linalg.norm(v[0][:2]) < 1e-6

    target = {"fcc": m_bot, "hcp": x, "top": m_top}[site]
    assert same_xy(o_top, target)


def test_unknown_termination():
    with pytest.raises(ValueError):
        build_mxene("Ti3C2", "S")
