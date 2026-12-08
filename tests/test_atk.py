import json

import pytest

from mxhetero import build_mxene
from mxhetero.dft import write_slab
from mxhetero.jobs import Job, ServerConfig, collect, run_script

pytest.importorskip("reticore.calc", reason="QuantumATK inputs need reticore")


def _needs_slab_support():
    import inspect

    from reticore.calc import write_atk

    if "slab" not in inspect.signature(write_atk).parameters:
        pytest.skip("reticore<0.3.1")


def test_write_slab_atk(tmp_path):
    _needs_slab_support()
    slab = build_mxene("Ti3C2", "O")
    d = write_slab(slab, tmp_path / "j", code="atk", task="cellrelax", kpts=(9, 9, 1))
    text = (d / "atk.py").read_text()
    assert "'slab': True" in text
    assert "'task': 'cellrelax'" in text
    assert "'kpts': [9, 9, 1]" in text
    assert json.loads((d / "mxhetero.json").read_text())["code"] == "atk"
    with pytest.raises(ValueError, match="D3"):
        write_slab(slab, tmp_path / "k", code="atk", dispersion="D4")


def test_run_script_atk():
    s = run_script(Job("x", "atk", "relax"), ServerConfig(modules=["quantumatk"]))
    assert "module load quantumatk" in s
    assert "atkpython atk.py > atk.log" in s


def test_atk_library_and_collect(tmp_path):
    _needs_slab_support()
    from mxhetero.validation import library_bundle

    root = library_bundle(tmp_path / "lib", mxenes=["Ti3C2"], terminations=["O", "OH"], code="atk")
    man = json.loads((root / "manifest.json").read_text())
    assert len(man["jobs"]) == 2
    a = 3.04
    for t in ("O", "OH"):
        (root / f"Ti3C2_{t}/cellrelax/atk_result.json").write_text(
            json.dumps({"energy_ev": -100.0, "converged": True,
                        "cell": [[a, 0, 0], [-a / 2, a * 3**0.5 / 2, 0], [0, 0, 30.0]]})
        )  # fmt: skip
    res = collect(root)
    assert res["lattice_table"]["Ti3C2"]["O"] == pytest.approx(a)
    assert res["jobs"]["Ti3C2_O/cellrelax"]["energy_eV"] == -100.0


def test_committed_atk_library_matches(tmp_path):
    """data/calculations_atk/01_library is what the installed package writes."""
    _needs_slab_support()
    from pathlib import Path

    from mxhetero.validation import library_bundle

    ref = Path(__file__).parent.parent / "data" / "calculations_atk" / "01_library"
    if not ref.is_dir():
        pytest.skip("no committed ATK bundle")
    out = library_bundle(tmp_path / "lib", code="atk", config=ServerConfig(modules=[]))
    for f in sorted(p for p in ref.rglob("*") if p.is_file()):
        rel = f.relative_to(ref)
        if f.name == "atk.py":
            _same_atk_script(out / rel, f)
        elif f.suffix == ".json":
            _close(json.loads((out / rel).read_text()), json.loads(f.read_text()), str(rel))
        else:
            assert (out / rel).read_bytes() == f.read_bytes(), rel


def _settings(text: str):
    import ast

    head, _, body = text.partition("\nSETTINGS['positions']")
    return ast.literal_eval(head.split("SETTINGS = ", 1)[1]), body


def _same_atk_script(new, ref):
    """Same runner and settings; coordinates to 1e-6 A (last-digit rounding varies with numpy)."""
    import numpy as np

    a, body_a = _settings(new.read_text())
    b, body_b = _settings(ref.read_text())
    assert body_a == body_b, new
    for key in ("positions", "cell"):
        np.testing.assert_allclose(a.pop(key), b.pop(key), atol=1e-6, err_msg=str(new))
    assert a == b, new


def _close(a, b, where):
    """Equal JSON, numbers to 1e-6 (last-digit rounding varies across Python/numpy versions)."""
    if isinstance(a, dict) and isinstance(b, dict):
        assert a.keys() == b.keys(), where
        for k in a:
            _close(a[k], b[k], f"{where}/{k}")
    elif isinstance(a, list) and isinstance(b, list):
        assert len(a) == len(b), where
        for i, (x, y) in enumerate(zip(a, b)):
            _close(x, y, f"{where}[{i}]")
    elif isinstance(a, float) or isinstance(b, float):
        assert a == pytest.approx(b, abs=1e-6), where
    else:
        assert a == b, where
