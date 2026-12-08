"""ML registry/distance prescan for the showcase interfaces (mxhetero 0.1.0).

Runs a rigid registry x distance scan with MACE-MP(+D3) for each support,
relaxes the best registry, writes best_registry.json and rebuilds the DFT
inputs of this bundle at that registry.
"""
import json
from pathlib import Path

from mxhetero import build_mxene, cof366, registry_scan, get_calculator
from mxhetero.interface import Match
from mxhetero.build import best_match
from mxhetero.validation import showcase_bundle
from mxhetero.jobs import ServerConfig

SPEC = json.loads(Path("spec.json").read_text())
calc = get_calculator("mace-mp", device=SPEC.get("device", "cuda"))
cof = cof366(SPEC["metal"])
best = {}
for tag, s in SPEC["supports"].items():
    sub = build_mxene(s["mxene"], s["termination"])
    m = best_match(sub, cof, max_strain=SPEC["max_strain"], max_top_det=1, max_atoms=1000)
    res = registry_scan(sub, cof, m, calc, distances=(2.8, 3.0, 3.2, 3.4, 3.6, 3.9), n=4)
    b = res.best
    best[tag] = {"shift": list(b.shift), "distance": round(res.optimal_distance(), 3),
                 "binding_meV_A2": 1000 * b.binding, "corrugation_meV_A2": res.corrugation()}
    Path(f"scan_{tag}.json").write_text(json.dumps(res.table(), indent=1))
    print(tag, best[tag], flush=True)
Path("best_registry.json").write_text(json.dumps(best, indent=2))
cfg = ServerConfig.load("../server.toml")
showcase_bundle("..", metal=SPEC["metal"], supports=[tuple(x) for x in SPEC["support_list"]],
                reactions=SPEC["reactions"], registry=best, max_strain=SPEC["max_strain"],
                code=SPEC["code"], config=cfg, prescan=True)
print("bundle rebuilt at the ML registry")
