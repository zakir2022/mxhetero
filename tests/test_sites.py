import pytest

from mxhetero import build_mxene, cof366, match_layers, stack

pytest.importorskip("reticore", reason="site placement uses reticore")

from mxhetero.sites import find_framework_sites, metalate_framework, supported_intermediates  # noqa: E402


@pytest.fixture(scope="module")
def hetero_fb():
    mx = build_mxene("Ti3C2", "O")
    cof = cof366(None)
    m = match_layers(mx, cof, max_strain=0.03, max_top_det=1)[0]
    return stack(mx, cof, m)


def test_find_and_metalate(hetero_fb):
    s = find_framework_sites(hetero_fb)
    assert [x.kind for x in s] == ["N4"]
    assert all(hetero_fb.get_array("layer")[i] == 1 for i in s[0].donors)
    h, mi = metalate_framework(hetero_fb, s[0], "Co")
    assert h[mi].symbol == "Co" and h.get_array("layer")[mi] == 1
    assert len(h) == len(hetero_fb) - 1  # two N-H removed, one Co added


def test_supported_intermediates(hetero_fb):
    s = find_framework_sites(hetero_fb)
    h, mi = metalate_framework(hetero_fb, s[0], "Co")
    models = supported_intermediates(h, "CO2RR_CO", metal="Co")
    states = [m.state for m in models]
    assert states[0] == "*" and "*COOH" in states and "*CO" in states
    for m in models:
        assert len(m.supported) - len(h) == len(m.free) - (h.get_array("layer") >= 1).sum()
        lay = m.supported.get_array("layer")
        assert (lay[len(h) :] == 1).all()
        # adsorbate above the metal, away from the MXene
        if m.state != "*":
            assert m.supported.positions[len(h) :, 2].min() > m.supported.positions[mi, 2]
