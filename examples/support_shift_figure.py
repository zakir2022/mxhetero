"""Worked example: the support-shift figure from the showcase bundle.

After the showcase bundle has run on the server and ``mxhetero collect`` has
written ``results.json``, this script draws the reaction energies of the
HER and CO2RR-to-CO intermediates on COF-366-Co in four settings:

* free-standing COF in its own cell,
* free-standing COF strained to each support's cell,
* COF on Ti3C2O2 and on Ti3C2(OH)2,

and the support shift (supported - free, same cell).

Usage::

    python support_shift_figure.py path/to/05_showcase/results.json -o support_shift.png

Energies are CHE reaction energies dE (CO2 + H+/e- references, no ZPE/TS
corrections). Add your own corrections before quoting dG values.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

STATES = ["*H", "*COOH", "*CO"]


def load(path: Path) -> dict:
    res = json.loads(path.read_text())
    return res["groups"]


def table(groups: dict, supports: list[str]) -> dict[str, dict[str, float]]:
    rows: dict[str, dict[str, float]] = {}
    own = {s: groups.get(f"dE_{s}_own_cell", {}).get("dG_eV") for s in STATES}
    rows["free, own cell"] = own
    for tag in supports:
        rows[f"free, strained as {tag}"] = {s: groups.get(f"dE_{s}_{tag}_free", {}).get("dG_eV") for s in STATES}
        rows[f"on {tag}"] = {s: groups.get(f"dE_{s}_{tag}_sup", {}).get("dG_eV") for s in STATES}
    return rows


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("results", type=Path)
    ap.add_argument("-o", "--output", default="support_shift.png")
    ap.add_argument("--supports", nargs="+", default=["Ti3C2O", "Ti3C2OH"])
    args = ap.parse_args(argv)
    if not args.results.exists():
        print(f"{args.results} not found: run the showcase bundle and `mxhetero collect` first", file=sys.stderr)
        return 1
    groups = load(args.results)
    rows = table(groups, args.supports)
    missing = [k for k, r in rows.items() if any(v is None for v in r.values())]
    if missing:
        print("incomplete results for:", ", ".join(missing), file=sys.stderr)

    import matplotlib.pyplot as plt
    import numpy as np

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    names = list(rows)
    w = 0.8 / len(names)
    x = np.arange(len(STATES))
    for k, name in enumerate(names):
        vals = [rows[name][s] if rows[name][s] is not None else np.nan for s in STATES]
        ax1.bar(x + k * w - 0.4 + w / 2, vals, w, label=name)
    ax1.set_xticks(x, STATES)
    ax1.set_ylabel("reaction energy dE (eV)")
    ax1.axhline(0, color="0.5", lw=0.8)
    ax1.legend(fontsize=7)
    for k, tag in enumerate(args.supports):
        sh = [groups.get(f"shift_{s}_{tag}", {}).get("dG_shift_eV", np.nan) for s in STATES]
        ax2.bar(x + (k - 0.5) * 0.35, sh, 0.35, label=tag)
    ax2.set_xticks(x, STATES)
    ax2.set_ylabel("support shift (eV)")
    ax2.axhline(0, color="0.5", lw=0.8)
    ax2.legend()
    fig.tight_layout()
    fig.savefig(args.output, dpi=200)
    print("wrote", args.output)
    for name, r in rows.items():
        print(f"{name:32s} " + "  ".join(f"{s}={v:+.3f}" if v is not None else f"{s}=  n/a " for s, v in r.items()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
