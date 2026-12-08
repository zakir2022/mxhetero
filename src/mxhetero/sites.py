"""Catalytic sites on the supported framework, through reticore.

reticore finds metal sites in the framework layer, places the metal and
adds reaction intermediates. This module runs it on the framework part of a
heterostructure (``layer >= 1``), puts adsorbates on the side away from the
MXene, and builds the matching free-standing models, so that every
intermediate exists both with and without the support. Comparing the two
gives the support shift of descriptors such as ``dG(*H)`` or ``U_L``.

Site finding, metalation, adsorbate templates and pathways come from
reticore, the shared core library (``pip install reticore``).
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from ase import Atoms

__all__ = ["SupportedModel", "find_framework_sites", "metalate_framework", "supported_intermediates"]


def _core():
    """Site, metalation, adsorbate and pathway modules from reticore."""
    try:
        from reticore import adsorbates, metalate, reactions, sites
    except ImportError as e:  # pragma: no cover - exercised only without reticore
        raise ImportError("site placement needs reticore (pip install reticore)") from e
    return sites, metalate, adsorbates, reactions


def _add_adsorbate(mod, host, metal_index, name, normal):
    import inspect

    kw = {}
    if "both_sides" in inspect.signature(mod.add_adsorbate).parameters:
        kw["both_sides"] = False
    return mod.add_adsorbate(host, metal_index, name, normal, **kw)


def _top_mask(atoms: Atoms) -> np.ndarray:
    if "layer" not in atoms.arrays:
        raise ValueError("atoms has no 'layer' array; build it with mxhetero.stack")
    return atoms.get_array("layer") >= 1


def find_framework_sites(atoms: Atoms, **kw):
    """reticore sites in the framework layer(s); donor indices refer to ``atoms``."""
    sites_mod, *_ = _core()
    mask = _top_mask(atoms)
    idx = np.nonzero(mask)[0]
    sub = atoms[mask]
    found = sites_mod.find_sites(sub, **kw)
    for s in found:
        s.donors = tuple(int(idx[i]) for i in s.donors)
    return found


def metalate_framework(atoms: Atoms, site, element: str, oxidation_state: int = 2) -> tuple[Atoms, int]:
    """Place ``element`` in a framework site of the heterostructure.

    Returns the new structure and the metal index. The metal and any
    removed pocket hydrogens stay consistent with the ``layer`` array.
    """
    _, metalate, *_ = _core()
    layer_of_site = int(atoms.get_array("layer")[site.donors[0]])
    model = metalate.place_metal(atoms, site, element, oxidation_state=oxidation_state)
    out = model.atoms
    lay = out.get_array("layer").copy()
    lay[model.metal_index] = layer_of_site
    out.set_array("layer", lay)
    return out, model.metal_index


def _metal_index(atoms: Atoms, metal: str | None) -> int:
    mask = _top_mask(atoms)
    tm = {
        "Sc", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn", "Ru", "Rh", "Pd",
        "Ag", "Ir", "Pt", "Au", "Mo", "W",
    }  # fmt: skip
    cand = [i for i in np.nonzero(mask)[0] if (atoms[i].symbol == metal if metal else atoms[i].symbol in tm)]
    if not cand:
        raise ValueError("no metal found in the framework layer")
    return int(cand[0])


@dataclass
class SupportedModel:
    state: str
    """``"*"`` for the clean site or ``"*<adsorbate>"``."""
    supported: Atoms
    free: Atoms
    metal_index_supported: int
    metal_index_free: int


def supported_intermediates(
    atoms: Atoms,
    reaction: str = "HER",
    metal: str | None = None,
    metal_index: int | None = None,
) -> list[SupportedModel]:
    """Clean site and every intermediate of ``reaction``, with and without support.

    ``reaction`` is a reticore pathway name (``"HER"``, ``"CO2RR_CO"``,
    ``"NO3RR_NH3"``, ``"CO2_cycloaddition"``). Adsorbates point along +z,
    away from the MXene; the free-standing model is the framework part of
    the same cell (same strain), so the difference isolates the electronic
    effect of the support. Use a separately relaxed free framework as well
    if you want to include the strain effect.
    """
    _, _, ads_mod, reactions = _core()
    pw = reactions.get_pathway(reaction)
    if metal_index is None:
        metal_index = _metal_index(atoms, metal)
    mask = _top_mask(atoms)
    idx_free = np.nonzero(mask)[0]
    m_free = int(np.nonzero(idx_free == metal_index)[0][0])
    free = atoms[mask]
    top_layer = int(atoms.get_array("layer")[metal_index])
    up = np.array([0.0, 0.0, 1.0])
    out = [SupportedModel("*", atoms.copy(), free.copy(), metal_index, m_free)]
    for name in pw.adsorbates:
        sup = _add_adsorbate(ads_mod, atoms, metal_index, name, up)
        lay = sup.get_array("layer").copy()
        lay[len(atoms) :] = top_layer
        sup.set_array("layer", lay)
        fr = _add_adsorbate(ads_mod, free, m_free, name, up)
        out.append(SupportedModel(f"*{name}", sup, fr, metal_index, m_free))
    return out
