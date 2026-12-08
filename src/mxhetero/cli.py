"""Command-line interface: ``mxhetero <command> --help``."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def _termination(s: str):
    """``O`` or ``O:0.5,OH:0.25,F:0.25`` or a reported preset name."""
    if ":" not in s:
        return s
    out = {}
    for part in s.split(","):
        k, v = part.split(":")
        out[k.strip()] = float(v)
    return out


def _load_table(args) -> None:
    if getattr(args, "lattice_table", None):
        from .mxene import load_lattice_table

        load_lattice_table(args.lattice_table)


def _top_layer(spec: str, metal: str | None):
    from .layers import c2n, cof366, graphene, read_layer

    if spec == "graphene":
        return graphene()
    if spec == "c2n":
        return c2n()
    if spec in ("cof366", "cof-366"):
        return cof366(metal)
    return read_layer(spec)


def cmd_mxene(args) -> int:
    from ase.io import write

    from .mxene import build_mxene, termination_counts

    _load_table(args)
    at = build_mxene(args.mxene, _termination(args.termination), size=tuple(args.size),
                     site=args.site, seed=args.seed, pattern=args.pattern,
                     top=_termination(args.top) if args.top else None)  # fmt: skip
    write(args.output, at)
    print(f"{at.get_chemical_formula()}  a = {at.info['mxene_a']:.4f} A  "
          f"top {termination_counts(at, 1)}  bottom {termination_counts(at, -1)}  -> {args.output}")  # fmt: skip
    return 0


def _matches(args):
    from .build import match_layers
    from .interface import STIFFNESS_2D, pareto_front
    from .mxene import build_mxene

    _load_table(args)
    mx = build_mxene(args.mxene, _termination(args.termination))
    top = _top_layer(args.top, args.metal)
    ytop = args.stiffness_top
    if ytop is None:
        ytop = STIFFNESS_2D.get(args.top if args.top in STIFFNESS_2D else "cof")
    ms = match_layers(mx, top, max_strain=args.max_strain, max_top_det=args.max_top_det,
                      max_atoms=args.max_atoms, angle_step=args.angle_step,
                      stiffness_top=ytop)  # fmt: skip
    if args.pareto:
        ms = pareto_front(ms)
    return mx, top, ms


def _add_match_args(p):
    p.add_argument("mxene", help="e.g. Ti3C2, Mo2C")
    p.add_argument("top", help="graphene, c2n, cof366, or a CIF/structure file of the framework")
    p.add_argument(
        "-t", "--termination", default="O", help="O, OH, F, Cl, bare (uniform, used for the lattice)"
    )
    p.add_argument("--metal", default="Co", help="metal for cof366 (use 'none' for free base)")
    p.add_argument("--max-strain", type=float, default=0.03)
    p.add_argument("--max-top-det", type=int, default=4)
    p.add_argument("--max-atoms", type=int, default=1000)
    p.add_argument("--angle-step", type=float, default=0.5)
    p.add_argument("--stiffness-top", type=float, default=None, help="2D stiffness of the top layer, N/m")
    p.add_argument("--pareto", action="store_true", help="only matches not beaten on both atoms and strain")
    p.add_argument("--lattice-table", help="JSON of relaxed lattice constants")


def cmd_match(args) -> int:
    if args.metal == "none":
        args.metal = None
    _, _, ms = _matches(args)
    if args.json:
        print(json.dumps([m.as_dict() for m in ms[: args.n]], indent=1))
    else:
        for k, m in enumerate(ms[: args.n]):
            print(f"[{k}] {m.summary()}")
        if not ms:
            print("no match; raise --max-strain, --max-top-det or --max-atoms", file=sys.stderr)
            return 1
    return 0


def cmd_build(args) -> int:
    from ase.io import write

    from .build import stack
    from .mxene import terminate_interface

    if args.metal == "none":
        args.metal = None
    mx, top, ms = _matches(args)
    if not ms:
        print("no match", file=sys.stderr)
        return 1
    m = ms[args.index]
    h = stack(mx, top, m, distance=args.distance, shift=tuple(args.shift), top_layers=args.top_layers,
              top_stacking=args.top_stacking, both_sides=args.sandwich)  # fmt: skip
    if args.mixed:
        h = terminate_interface(h, _termination(args.mixed), surface=args.mixed_surface, seed=args.seed,
                                pattern=args.pattern)  # fmt: skip
    write(args.output, h)
    print(m.summary())
    print(f"{h.get_chemical_formula()} ({len(h)} atoms) -> {args.output}")
    if args.dft:
        from .dft import write_interface_set

        d = write_interface_set(h, args.dft, code=args.code, task=args.task, dispersion=args.dispersion)
        print("DFT inputs:", ", ".join(str(p) for p in d.values()))
    return 0


def cmd_scan(args) -> int:
    from .scan import get_calculator, registry_scan

    if args.metal == "none":
        args.metal = None
    mx, top, ms = _matches(args)
    m = ms[args.index]
    if args.committee:
        return _scan_committee(args, mx, top, m)
    calc = get_calculator(args.calculator)
    res = registry_scan(mx, top, m, calc, distances=args.distances, n=args.grid,
                        progress=lambda i, n: print(f"\r{i}/{n}", end="", file=sys.stderr))  # fmt: skip
    print(file=sys.stderr)
    b = res.best
    out = {"best_shift": list(b.shift), "best_distance": b.distance,
           "optimal_distance": res.optimal_distance(), "binding_meV_A2": 1000 * b.binding,
           "corrugation_meV_A2": res.corrugation(), "points": res.table()}  # fmt: skip
    Path(args.output).write_text(json.dumps(out, indent=1))
    print(f"best shift {b.shift}  d = {res.optimal_distance():.2f} A  "
          f"E_b = {1000 * b.binding:.2f} meV/A^2  corrugation {res.corrugation():.3f} meV/A^2 -> {args.output}")  # fmt: skip
    return 0


def _scan_committee(args, mx, top, m) -> int:
    from .scan import committee_scan, get_calculator

    names = list(dict.fromkeys(n.strip() for n in args.committee.split(",") if n.strip()))
    if len(names) < 2:
        raise SystemExit("--committee needs two or more different potentials")
    calcs = {n: get_calculator(n) for n in names}
    cs = committee_scan(
        mx, top, m, calcs, threshold=args.std_threshold, distances=args.distances, n=args.grid
    )
    out = cs.summary() | {"points": cs.table()}
    Path(args.output).write_text(json.dumps(out, indent=1))
    verdict = "agree on the best registry" if out["agree_on_best"] else "DISAGREE on the best registry"
    print(
        f"{len(names)} potentials {verdict}; max spread {out['max_std_meV_A2']:.2f} meV/A^2, "
        f"{out['n_flagged']} points flagged; DFT candidates {out['dft_candidates']} -> {args.output}"
    )
    return 0


def cmd_bundle(args) -> int:
    from . import validation as v
    from .jobs import ServerConfig

    _load_table(args)
    cfg = ServerConfig.load(args.server) if args.server else None
    if cfg is None and args.code == "atk":
        cfg = ServerConfig(modules=[])  # add your site's QuantumATK module in server.toml
    if args.which == "all":
        out = v.write_all(args.output, code=args.code, config=cfg)
        for k, p in out.items():
            print(k, "->", p)
        return 0
    fn = {"library": v.library_bundle, "benchmark-graphene": lambda r, **k: v.benchmark_bundle(r, "graphene", **k),
          "benchmark-c2n": lambda r, **k: v.benchmark_bundle(r, "c2n", **k),
          "convergence": v.convergence_bundle, "showcase": v.showcase_bundle}[args.which]  # fmt: skip
    print(fn(args.output, code=args.code, config=cfg))
    return 0


def cmd_bundle_config(args) -> int:
    from .jobs import reconfigure

    print(f"rewrote {reconfigure(args.bundle)} run.sh file(s)")
    return 0


def cmd_collect(args) -> int:
    from .jobs import collect

    res = collect(args.bundle)
    n = len(res["jobs"])
    ok = sum(1 for v in res["jobs"].values() if v["energy_eV"] is not None)
    print(f"{ok}/{n} jobs have energies")
    for g, r in res["groups"].items():
        vals = {k: round(v, 4) for k, v in r.items() if isinstance(v, float)}
        if vals:
            print(f"  {g}: {vals}")
    print(f"-> {Path(args.bundle) / 'results.json'}")
    return 0


def main(argv: list[str] | None = None) -> int:
    from . import __version__

    ap = argparse.ArgumentParser(prog="mxhetero", description="Framework-on-MXene heterostructures for DFT")
    ap.add_argument("--version", action="version", version=f"mxhetero {__version__}")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("mxene", help="build an MXene slab")
    p.add_argument("mxene")
    p.add_argument(
        "-t",
        "--termination",
        default="O",
        help="O | OH | F | Cl | bare | O:0.5,OH:0.25,F:0.25 | hf | hcl-lif",
    )
    p.add_argument("--top", help="different termination on the upper surface (Janus)")
    p.add_argument("--size", type=int, nargs=2, default=(1, 1))
    p.add_argument("--site", default="fcc", choices=["fcc", "hcp", "top"])
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--pattern", default="random", choices=["random", "dispersed"])
    p.add_argument("--lattice-table")
    p.add_argument("-o", "--output", default="mxene.vasp")
    p.set_defaults(func=cmd_mxene)

    p = sub.add_parser("match", help="list commensurate supercells and their strain")
    _add_match_args(p)
    p.add_argument("-n", type=int, default=10)
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_match)

    p = sub.add_parser("build", help="build a heterostructure (and optionally DFT inputs)")
    _add_match_args(p)
    p.add_argument("--index", type=int, default=0, help="which match from `match`")
    p.add_argument("--distance", type=float, default=3.2)
    p.add_argument("--shift", type=float, nargs=2, default=(0.0, 0.0))
    p.add_argument("--top-layers", type=int, default=1)
    p.add_argument("--top-stacking", default="AA", choices=["AA", "AB"])
    p.add_argument("--sandwich", action="store_true", help="framework on both sides")
    p.add_argument("--mixed", help="re-terminate the MXene, e.g. O:0.6,OH:0.2,F:0.2 or hf")
    p.add_argument("--mixed-surface", default="both", choices=["both", "interface", "outer"])
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--pattern", default="random", choices=["random", "dispersed"])
    p.add_argument("--dft", help="also write interface + reference inputs to this folder")
    p.add_argument("--code", default="vasp", choices=["vasp", "qe", "cp2k", "atk"])
    p.add_argument("--task", default="relax", choices=["relax", "scf"])
    p.add_argument("--dispersion", default="D3BJ", choices=["D3BJ", "D3", "D4", "none"])
    p.add_argument("-o", "--output", default="interface.vasp")
    p.set_defaults(func=cmd_build)

    p = sub.add_parser("scan", help="ML registry and distance scan")
    _add_match_args(p)
    p.add_argument("--index", type=int, default=0)
    p.add_argument("--calculator", default="mace-mp")
    p.add_argument("--distances", type=float, nargs="+", default=[2.8, 3.0, 3.2, 3.4, 3.6, 3.9])
    p.add_argument("--grid", type=int, default=4)
    p.add_argument(
        "--committee",
        metavar="NAMES",
        help="comma list of two or more potentials (e.g. mace-mp,orb-v3,mattersim); "
        "reports the spread per point and whether they agree on the best registry",
    )
    p.add_argument(
        "--std-threshold",
        type=float,
        default=1.0,
        help="spread of the binding energy (meV/A^2) that flags a point (default 1.0)",
    )
    p.add_argument("-o", "--output", default="scan.json")
    p.set_defaults(func=cmd_scan)

    p = sub.add_parser("bundle", help="write server job bundles for the validation plan")
    p.add_argument(
        "which", choices=["all", "library", "benchmark-graphene", "benchmark-c2n", "convergence", "showcase"]
    )
    p.add_argument("-o", "--output", default="bundles")
    p.add_argument("--code", default="vasp", choices=["vasp", "qe", "cp2k", "atk"])
    p.add_argument("--server", help="server.toml to use for run.sh")
    p.add_argument("--lattice-table")
    p.set_defaults(func=cmd_bundle)

    p = sub.add_parser("bundle-config", help="rewrite run.sh files from a bundle's server.toml")
    p.add_argument("bundle")
    p.set_defaults(func=cmd_bundle_config)

    p = sub.add_parser("collect", help="read finished jobs of a bundle and combine results")
    p.add_argument("bundle")
    p.set_defaults(func=cmd_collect)

    args = ap.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
