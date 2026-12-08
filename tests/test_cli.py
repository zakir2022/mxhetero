import json

from mxhetero.cli import main


def test_cli_mxene_match_build(tmp_path, capsys):
    out = tmp_path / "mx.vasp"
    assert main(["mxene", "Ti3C2", "-t", "O:0.5,F:0.5", "--size", "2", "2", "-o", str(out)]) == 0
    assert out.exists()
    assert (
        main(
            ["match", "Ti3C2", "graphene", "--max-strain", "0.01", "--max-top-det", "30", "-n", "3", "--json"]
        )
        == 0
    )
    data = json.loads(capsys.readouterr().out.split("\n", 1)[1])
    assert len(data) == 3
    h = tmp_path / "h.vasp"
    assert (
        main(
            [
                "build",
                "Ti3C2",
                "graphene",
                "--max-strain",
                "0.01",
                "--max-top-det",
                "30",
                "--mixed",
                "O:0.5,OH:0.5",
                "--dft",
                str(tmp_path / "dft"),
                "-o",
                str(h),
            ]
        )
        == 0
    )
    assert (tmp_path / "dft" / "interface" / "INCAR").exists()


def test_cli_bundle_library(tmp_path):
    from mxhetero import validation

    validation.library_bundle(tmp_path / "lib", mxenes=["Ti2C"], terminations=["O"], strains=[-0.01, 0, 0.01])
    assert (tmp_path / "lib" / "jobs.txt").read_text().count("\n") == 3
    assert main(["bundle-config", str(tmp_path / "lib")]) == 0


def test_cli_scan_committee(tmp_path, capsys, monkeypatch):
    from mxhetero import scan

    eps = {"lj-a": 0.003, "lj-b": 0.006}
    monkeypatch.setattr(scan, "get_calculator", lambda n: scan.InterlayerLJ(epsilon=eps[n]))
    out = tmp_path / "c.json"
    assert (
        main(
            [
                "scan",
                "Ti3C2",
                "graphene",
                "--max-strain",
                "0.01",
                "--max-top-det",
                "30",
                "--grid",
                "2",
                "--distances",
                "3.2",
                "3.6",
                "--committee",
                "lj-a,lj-b",
                "-o",
                str(out),
            ]
        )
        == 0
    )
    data = json.loads(out.read_text())
    assert data["potentials"] == ["lj-a", "lj-b"] and data["agree_on_best"]
    assert len(data["points"]) == 8 and data["dft_candidates"]
    assert "agree on the best registry" in capsys.readouterr().out
