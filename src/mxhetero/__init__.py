"""MXHetero: framework-on-MXene heterostructures for DFT.

Typical use::

    from mxhetero import build_mxene, cof366, match_layers, stack, terminate_interface

    mx = build_mxene("Ti3C2", "O")                  # primitive Ti3C2O2
    cof = cof366("Co")                              # one COF-366-Co sheet
    m = match_layers(mx, cof, max_strain=0.03)[0]   # fewest-atom commensurate cell
    print(m.summary())                              # strain on each layer, atom count
    h = stack(mx, cof, m, distance=3.2)             # heterostructure, layer array set
    h = terminate_interface(h, {"O": 0.6, "OH": 0.2, "F": 0.2}, seed=1)
"""

__version__ = "0.1.0"

from .build import best_match, match_layers, registry_shifts, split_layers, stack
from .dft import write_interface_set, write_slab
from .interface import Match, find_matches, pareto_front, split_strain
from .layers import as_layer, c2n, cof366, graphene, read_layer
from .mxene import (
    MXENES,
    REPORTED_TERMINATIONS,
    build_mxene,
    lattice_constant,
    load_lattice_table,
    terminate_interface,
    termination_counts,
)
from .scan import CommitteeScan, committee_scan, get_calculator, registry_scan, relax_interface

__all__ = [
    "MXENES",
    "REPORTED_TERMINATIONS",
    "Match",
    "as_layer",
    "best_match",
    "build_mxene",
    "c2n",
    "cof366",
    "find_matches",
    "get_calculator",
    "graphene",
    "lattice_constant",
    "load_lattice_table",
    "match_layers",
    "pareto_front",
    "read_layer",
    "registry_scan",
    "committee_scan",
    "CommitteeScan",
    "registry_shifts",
    "relax_interface",
    "split_layers",
    "split_strain",
    "stack",
    "terminate_interface",
    "termination_counts",
    "write_interface_set",
    "write_slab",
]
