# QuantumATK job written by reticore. Run: atkpython atk.py > atk.log
# (or mpiexec -n N atkpython atk.py). Results: atk_result.json
SETTINGS = {'basis': 'Medium',
 'density_mesh_cutoff_ha': 105.0,
 'pw_cutoff_ha': 40.0,
 'smearing_ev': 0.05,
 'scf_tolerance': 1e-05,
 'scf_max_steps': 200,
 'scf_damping': 0.1,
 'fmax': 0.03,
 'max_steps': 300,
 'symbols': ['Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'H',
             'H',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'H',
             'H',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'H',
             'H',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'H',
             'H',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'H',
             'H',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'H',
             'H',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'H',
             'H',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'H',
             'H',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'H',
             'H',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'H',
             'H',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'H',
             'H',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'H',
             'H',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C'],
 'element_names': ['Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Hydrogen',
                   'Hydrogen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Hydrogen',
                   'Hydrogen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Hydrogen',
                   'Hydrogen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Hydrogen',
                   'Hydrogen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Hydrogen',
                   'Hydrogen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Hydrogen',
                   'Hydrogen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Hydrogen',
                   'Hydrogen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Hydrogen',
                   'Hydrogen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Hydrogen',
                   'Hydrogen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Hydrogen',
                   'Hydrogen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Hydrogen',
                   'Hydrogen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Hydrogen',
                   'Hydrogen',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon'],
 'positions': [[-4.56606254, 2.7963404, 12.23105776],
               [-4.51983902, 4.58050585, 13.34813728],
               [-2.99781818, 3.64839238, 14.46521681],
               [-4.56606254, 2.7963404, 15.58229633],
               [-4.51983902, 4.58050585, 16.69937586],
               [-2.99781818, 3.64839238, 10.97],
               [-2.99781818, 3.64839238, 17.96043362],
               [-2.99781818, 3.64839238, 10.0],
               [-2.99781818, 3.64839238, 18.93043362],
               [-6.04185987, 5.51261931, 12.23105776],
               [3.13648873, 1.70410397, 13.34813728],
               [-4.47361551, 6.3646713, 14.46521681],
               [-6.04185987, 5.51261931, 15.58229633],
               [3.13648873, 1.70410397, 16.69937586],
               [-4.47361551, 6.3646713, 10.97],
               [-4.47361551, 6.3646713, 17.96043362],
               [-4.47361551, 6.3646713, 10.0],
               [-4.47361551, 6.3646713, 18.93043362],
               [0.0, 0.0, 12.23105776],
               [0.04622352, 1.78416545, 13.34813728],
               [1.56824436, 0.85205199, 14.46521681],
               [0.0, 0.0, 15.58229633],
               [0.04622352, 1.78416545, 16.69937586],
               [1.56824436, 0.85205199, 10.97],
               [1.56824436, 0.85205199, 17.96043362],
               [1.56824436, 0.85205199, 10.0],
               [1.56824436, 0.85205199, 18.93043362],
               [-1.47579733, 2.71627892, 12.23105776],
               [-1.42957381, 4.50044437, 13.34813728],
               [0.09244703, 3.5683309, 14.46521681],
               [-1.47579733, 2.71627892, 15.58229633],
               [-1.42957381, 4.50044437, 16.69937586],
               [0.09244703, 3.5683309, 10.97],
               [0.09244703, 3.5683309, 17.96043362],
               [0.09244703, 3.5683309, 10.0],
               [0.09244703, 3.5683309, 18.93043362],
               [-2.95159466, 5.43255783, 12.23105776],
               [-2.90537114, 7.21672328, 13.34813728],
               [-1.3833503, 6.28460982, 14.46521681],
               [-2.95159466, 5.43255783, 15.58229633],
               [-2.90537114, 7.21672328, 16.69937586],
               [-1.3833503, 6.28460982, 10.97],
               [-1.3833503, 6.28460982, 17.96043362],
               [-1.3833503, 6.28460982, 10.0],
               [-1.3833503, 6.28460982, 18.93043362],
               [1.61446788, 2.63621744, 12.23105776],
               [1.6606914, 4.42038289, 13.34813728],
               [3.18271224, 3.48826942, 14.46521681],
               [1.61446788, 2.63621744, 15.58229633],
               [1.6606914, 4.42038289, 16.69937586],
               [3.18271224, 3.48826942, 10.97],
               [3.18271224, 3.48826942, 17.96043362],
               [3.18271224, 3.48826942, 10.0],
               [3.18271224, 3.48826942, 18.93043362],
               [0.13867055, 5.35249635, 12.23105776],
               [0.18489407, 7.13666181, 13.34813728],
               [1.70691491, 6.20454834, 14.46521681],
               [0.13867055, 5.35249635, 15.58229633],
               [0.18489407, 7.13666181, 16.69937586],
               [1.70691491, 6.20454834, 10.97],
               [1.70691491, 6.20454834, 17.96043362],
               [1.70691491, 6.20454834, 10.0],
               [1.70691491, 6.20454834, 18.93043362],
               [-1.33712678, 8.06877527, 12.23105776],
               [7.84122182, 4.26025993, 13.34813728],
               [0.23111758, 8.92082726, 14.46521681],
               [-1.33712678, 8.06877527, 15.58229633],
               [7.84122182, 4.26025993, 16.69937586],
               [0.23111758, 8.92082726, 10.97],
               [0.23111758, 8.92082726, 17.96043362],
               [0.23111758, 8.92082726, 10.0],
               [0.23111758, 8.92082726, 18.93043362],
               [4.70473309, 2.55615596, 12.23105776],
               [4.75095661, 4.34032141, 13.34813728],
               [6.27297746, 3.40820794, 14.46521681],
               [4.70473309, 2.55615596, 15.58229633],
               [4.75095661, 4.34032141, 16.69937586],
               [6.27297746, 3.40820794, 10.97],
               [6.27297746, 3.40820794, 17.96043362],
               [6.27297746, 3.40820794, 10.0],
               [6.27297746, 3.40820794, 18.93043362],
               [3.22893576, 5.27243487, 12.23105776],
               [3.27515928, 7.05660033, 13.34813728],
               [4.79718012, 6.12448686, 14.46521681],
               [3.22893576, 5.27243487, 15.58229633],
               [3.27515928, 7.05660033, 16.69937586],
               [4.79718012, 6.12448686, 10.97],
               [4.79718012, 6.12448686, 17.96043362],
               [4.79718012, 6.12448686, 10.0],
               [4.79718012, 6.12448686, 18.93043362],
               [1.75313843, 7.98871379, 12.23105776],
               [-7.61010424, 4.66056733, 13.34813728],
               [-6.08808339, 3.72845386, 14.46521681],
               [1.75313843, 7.98871379, 15.58229633],
               [-7.61010424, 4.66056733, 16.69937586],
               [-6.08808339, 3.72845386, 10.97],
               [-6.08808339, 3.72845386, 17.96043362],
               [-6.08808339, 3.72845386, 10.0],
               [-6.08808339, 3.72845386, 18.93043362],
               [6.31920097, 5.19237339, 12.23105776],
               [-3.04404169, 1.86422693, 13.34813728],
               [-1.52202085, 0.93211347, 14.46521681],
               [6.31920097, 5.19237339, 15.58229633],
               [-3.04404169, 1.86422693, 16.69937586],
               [-1.52202085, 0.93211347, 10.97],
               [-1.52202085, 0.93211347, 17.96043362],
               [-1.52202085, 0.93211347, 10.0],
               [-1.52202085, 0.93211347, 18.93043362],
               [-1.11662341, 0.87462734, 22.13043362],
               [0.19913779, 1.40433791, 22.13043362],
               [0.39827558, 2.80867582, 22.13043362],
               [1.71403677, 3.33838639, 22.13043362],
               [-2.03410904, 3.15359259, 22.13043362],
               [-0.71834784, 3.68330316, 22.13043362],
               [-4.46649365, 3.49850935, 22.13043362],
               [-3.15073245, 4.02821992, 22.13043362],
               [4.34555917, 4.39780754, 22.13043362],
               [5.66132037, 4.92751811, 22.13043362],
               [1.91317456, 4.7427243, 22.13043362],
               [3.22893576, 5.27243487, 22.13043362],
               [-0.51921005, 5.08764107, 22.13043362],
               [0.79655115, 5.61735164, 22.13043362],
               [-2.95159466, 5.43255783, 22.13043362],
               [-1.63583346, 5.96226841, 22.13043362],
               [-5.38397927, 5.7774746, 22.13043362],
               [-4.06821807, 6.30718517, 22.13043362],
               [-7.81636388, 6.12239136, 22.13043362],
               [-6.50060268, 6.65210194, 22.13043362],
               [5.86045816, 6.33185602, 22.13043362],
               [-2.23324682, 1.74925468, 22.13043362],
               [3.42807355, 6.67677278, 22.13043362],
               [4.74383475, 7.20648336, 22.13043362],
               [0.99568894, 7.02168955, 22.13043362],
               [2.31145014, 7.55140012, 22.13043362],
               [-1.43669567, 7.36660632, 22.13043362],
               [-0.12093447, 7.89631689, 22.13043362],
               [-3.86908028, 7.71152308, 22.13043362],
               [-2.55331909, 8.24123365, 22.13043362],
               [2.83066019, 2.46375905, 22.13043362],
               [4.14642139, 2.99346963, 22.13043362],
               [2.51058792, 8.95573803, 22.13043362],
               [-5.58311706, 4.37313669, 22.13043362],
               [0.07820331, 9.3006548, 22.13043362],
               [1.39396451, 9.83036537, 22.13043362],
               [6.77794378, 4.05289077, 22.13043362],
               [8.09370498, 4.58260134, 22.13043362]],
 'cell': [[9.40946618, 5.11231192, 0.0], [-9.13212508, 5.59268079, 0.0], [0.0, 0.0, 32.13043362]],
 'periodic': True,
 'kpts': [3, 3, 1],
 'mode': 'lcao',
 'functional': 'PBE',
 'task': 'relax',
 'spin': True,
 'scaled_spins': [0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0],
 'unpaired': None,
 'hubbard': {},
 'hubbard_shell_index': {},
 'dispersion': True,
 'charge': 0,
 'fixed': [],
 'band_gap': False,
 'structure_from': None,
 'slab': True,
 'band_gap_kpoints': None}
SETTINGS['positions'] = __import__('numpy').array(SETTINGS['positions'])
SETTINGS['cell'] = SETTINGS['cell'] and __import__('numpy').array(SETTINGS['cell'])
SETTINGS['fixed'] = SETTINGS['fixed'] or []

"""Runner part of a reticore QuantumATK job script (run with ``atkpython``).

reticore writes ``atk.py`` as ``SETTINGS = {...}`` followed by this file. It is
plain atkpython: it builds the configuration, the LCAO or plane-wave
calculator (PBE or HSE06, spin, DFT+U, D3), relaxes or runs an SCF, and
writes ``atk_result.json`` (energy in eV, forces, moments, convergence) for
reticore to parse. Calls whose spelling changed between QuantumATK versions
go through small helpers that try the known spellings and log which one
worked (``atk_api.log``); run ``smoke_test.py`` once on a new installation.
"""

import json
import math
import time
import traceback

S = SETTINGS
_API_LOG = []


def _log(msg):
    _API_LOG.append(msg)
    print("[reticore] " + msg)


def _first(label, *options):
    """Return the first option (a zero-argument callable) that does not raise."""
    errors = []
    for k, opt in enumerate(options):
        try:
            out = opt()
            _log("%s: variant %d ok" % (label, k))
            return out
        except Exception as e:  # noqa: BLE001 - version differences
            errors.append("variant %d: %s" % (k, e))
    raise RuntimeError("%s failed in every known spelling:\n  " % label + "\n  ".join(errors))


def _element(symbol, name):
    el = getattr(PeriodicTable, name, None)
    if el is not None:
        return el
    for attr in dir(PeriodicTable):
        cand = getattr(PeriodicTable, attr)
        try:
            if cand.symbol() == symbol:
                return cand
        except Exception:
            pass
    raise KeyError("QuantumATK has no element %s (%s)" % (name, symbol))


# --------------------------------------------------------------------- structure
if S.get("structure_from"):
    # continue from an earlier step's relaxed structure (e.g. ../atk_relax/atk_result.json)
    import os

    if os.path.exists(S["structure_from"]):
        with open(S["structure_from"]) as fh:
            prev = json.load(fh)
        if prev.get("positions") and prev.get("converged"):
            S["positions"] = __import__("numpy").array(prev["positions"])
            if prev.get("cell") is not None:
                S["cell"] = __import__("numpy").array(prev["cell"])
            print("[reticore] structure taken from " + S["structure_from"])
        else:
            raise RuntimeError(S["structure_from"] + " is not a converged run")
elements = [_element(s, n) for s, n in zip(S["symbols"], S["element_names"])]
coords = S["positions"] * Angstrom
if S["periodic"]:
    cell = S["cell"]
    lattice = UnitCell(cell[0] * Angstrom, cell[1] * Angstrom, cell[2] * Angstrom)
    configuration = BulkConfiguration(
        bravais_lattice=lattice, elements=elements, cartesian_coordinates=coords
    )
else:
    configuration = MoleculeConfiguration(elements=elements, cartesian_coordinates=coords)

# --------------------------------------------------------------------- exchange-correlation
spin = S["spin"]
functional = S["functional"].upper()
hubbard = S["hubbard"]  # {symbol: U in eV}, Dudarev U_eff on the d (or f) shell


def _xc():
    if functional == "HSE06":
        return _first(
            "HSE06 exchange-correlation",
            lambda: SHybridGGA.HSE06 if spin else HybridGGA.HSE06,
            lambda: ExchangeCorrelation(
                exchange=HSE06Exchange, correlation=PerdewBurkeErnzerhofCorrelation,
                number_of_spins=2 if spin else 1),
            lambda: HybridGGA.HSE06,
        )
    if hubbard:
        return _first(
            "PBE+U exchange-correlation",
            lambda: ExchangeCorrelation(
                exchange=PerdewBurkeErnzerhofExchange,
                correlation=PerdewBurkeErnzerhofCorrelation,
                hubbard_term=Dual, number_of_spins=2 if spin else 1),
            lambda: (SGGA.PBE if spin else GGA.PBE)(hubbard_term=Dual),
        )
    return SGGA.PBE if spin else GGA.PBE


exchange_correlation = _xc()

# --------------------------------------------------------------------- numerical settings
na, nb, nc = S["kpts"]
k_point_sampling = MonkhorstPackGrid(na=na, nb=nb, nc=nc)
occupation = _first(
    "occupation method",
    lambda: GaussianSmearing(S["smearing_ev"] * eV),
    lambda: FermiDirac(S["smearing_ev"] * eV),
)
if S["mode"] == "lcao":
    numerical_accuracy_parameters = NumericalAccuracyParameters(
        density_mesh_cutoff=S["density_mesh_cutoff_ha"] * Hartree,
        k_point_sampling=k_point_sampling,
        occupation_method=occupation,
    )
else:
    numerical_accuracy_parameters = _first(
        "plane-wave numerical accuracy",
        lambda: NumericalAccuracyParameters(
            k_point_sampling=k_point_sampling, occupation_method=occupation,
            wave_function_cutoff=S["pw_cutoff_ha"] * Hartree),
        lambda: NumericalAccuracyParameters(
            k_point_sampling=k_point_sampling, occupation_method=occupation),
    )
iteration_control_parameters = IterationControlParameters(
    tolerance=S["scf_tolerance"], max_steps=S["scf_max_steps"],
    damping_factor=S["scf_damping"],
)


def _basis_with_u(basis_set):
    """LCAO basis set with U_eff on the d shell of each element in ``hubbard``."""
    if not hubbard:
        return basis_set
    sym_of = {}
    for el in set(elements):
        sym_of[el] = el.symbol()
    shell_indices, atom_u = {}, {}
    for el, sym in sym_of.items():
        if sym in hubbard:
            shell_indices[el] = [S["hubbard_shell_index"].get(sym, 3)]
    for i, sym in enumerate(S["symbols"]):
        if sym in hubbard:
            atom_u[i] = hubbard[sym] * eV
    u_list = [atom_u.get(i, 0.0 * eV) for i in range(len(S["symbols"]))]

    def local(values):
        global configuration
        cfg, new_basis = createLocalDFTUBasisSet(
            configuration=configuration, basis_set=basis_set,
            shell_indices=shell_indices, atom_u_values=values)
        configuration = cfg
        return new_basis

    return _first("DFT+U basis set", lambda: local(atom_u), lambda: local(u_list))


def _dispersion():
    if not S["dispersion"]:
        return None
    return _first(
        "D3(BJ) dispersion",
        lambda: GrimmeDFTD3(exchange_correlation=exchange_correlation, damping="BJ"),
        lambda: GrimmeDFTD3(exchange_correlation=exchange_correlation),
        lambda: GrimmeDFTD3(),
    )


def _slab_poisson_solver():
    """Slab along z: Neumann (zero field) at both vacuum ends, the QuantumATK
    counterpart of a dipole correction. None for bulk or when unavailable."""
    if not S.get("slab"):
        return None
    try:
        return _first(
            "slab Poisson solver (Neumann along z)",
            lambda: MultigridSolver(boundary_conditions=[
                [PeriodicBoundaryCondition(), PeriodicBoundaryCondition()],
                [PeriodicBoundaryCondition(), PeriodicBoundaryCondition()],
                [NeumannBoundaryCondition(), NeumannBoundaryCondition()]]),
            lambda: MultigridSolver(boundary_conditions=[
                [PeriodicBoundaryCondition, PeriodicBoundaryCondition],
                [PeriodicBoundaryCondition, PeriodicBoundaryCondition],
                [NeumannBoundaryCondition, NeumannBoundaryCondition]]),
        )
    except RuntimeError as e:
        _log("no slab boundary conditions, running fully periodic: %s" % e)
        return None


def _calculator():
    disp = _dispersion()
    extra = {}
    if S["charge"]:
        extra["charge"] = S["charge"]
    if S["mode"] == "lcao":
        basis_set = _basis_with_u(getattr(BasisGGAPseudoDojo, S["basis"]))
        kw = dict(exchange_correlation=exchange_correlation, basis_set=basis_set,
                  numerical_accuracy_parameters=numerical_accuracy_parameters,
                  iteration_control_parameters=iteration_control_parameters, **extra)
        solver = _slab_poisson_solver()
        if solver is not None:
            kw["poisson_solver"] = solver
        if disp is None:
            return LCAOCalculator(**kw)
        return _first("LCAO calculator with dispersion",
                      lambda: LCAOCalculator(correction_extension=disp, **kw),
                      lambda: LCAOCalculator(dispersion_correction=disp, **kw))
    kw = dict(exchange_correlation=exchange_correlation,
              numerical_accuracy_parameters=numerical_accuracy_parameters,
              iteration_control_parameters=iteration_control_parameters, **extra)
    if hubbard:
        _log("DFT+U is set up for LCAO only; the plane-wave run ignores it")
    calc = _first(
        "plane-wave calculator",
        lambda: PlaneWaveCalculator(wave_function_cutoff=S["pw_cutoff_ha"] * Hartree,
                                    **dict(kw, **({"correction_extension": disp} if disp else {}))),
        lambda: PlaneWaveCalculator(**dict(kw, **({"correction_extension": disp} if disp else {}))),
        lambda: PlaneWaveCalculator(**kw),
    )
    return calc


calculator = _calculator()
initial_spin = None
if spin:
    initial_spin = InitialSpin(scaled_spins=S["scaled_spins"])
if initial_spin is not None:
    configuration.setCalculator(calculator, initial_spin=initial_spin)
else:
    configuration.setCalculator(calculator)


def _gap_from_bands(bs):
    """Gap (eV), VBM and CBM relative to the Fermi level from a Bandstructure."""
    spins = [Spin.Up, Spin.Down] if spin else [Spin.All]
    vbm, cbm = -1e9, 1e9
    for sp in spins:
        try:
            e = bs.evaluate(spin=sp).inUnitsOf(eV)
        except Exception:
            e = bs.evaluate().inUnitsOf(eV)
        try:
            ef = float(bs.fermiLevel(spin=sp).inUnitsOf(eV))
        except Exception:
            ef = float(bs.fermiLevel().inUnitsOf(eV))
        for row in e:
            for x in row:
                x = float(x) - ef
                if x <= 0.0:
                    vbm = max(vbm, x)
                else:
                    cbm = min(cbm, x)
    return cbm - vbm, vbm, cbm


def _band_gap(cfg, result):
    """Band gap on the SCF k-mesh plus any extra k-points (FrameGap band path)."""
    kpts = S["band_gap_kpoints"]
    try:
        bs = _first(
            "band structure on explicit k-points",
            lambda: Bandstructure(configuration=cfg, kpoints=kpts, bands_above_fermi_level=8),
            lambda: Bandstructure(cfg, kpoints=kpts),
        )
        gap, vbm, cbm = _gap_from_bands(bs)
        result.update(band_gap_ev=gap, vbm_ev=vbm, cbm_ev=cbm, band_gap_method="eigenvalues")
        nlsave("atk.hdf5", bs)
        return
    except Exception as e:
        result["messages"].append("band structure: %s" % e)
    try:
        dos = DensityOfStates(cfg, kpoints=k_point_sampling)
        result["band_gap_ev"] = _first("DOS band gap",
                                       lambda: float(dos.bandGap().inUnitsOf(eV)),
                                       lambda: float(dos.bandGap(spin=Spin.All).inUnitsOf(eV)))
        result["band_gap_method"] = "dos"
    except Exception as e:
        result["messages"].append("band gap: %s" % e)


# --------------------------------------------------------------------- run
result = {"code": "atk", "settings": {k: v for k, v in S.items() if k not in ("positions", "cell")},
          "converged": False, "energy_ev": None, "messages": []}
t0 = time.time()
try:
    result["version"] = _first("version", lambda: str(QuantumATK.__version__),
                               lambda: str(version))
except Exception:
    result["version"] = None
try:
    configuration.update()
    task = S["task"]
    if task in ("relax", "cellrelax"):
        constraints = []
        if S["fixed"]:
            constraints = _first("fixed-atom constraint",
                                 lambda: [FixAtomConstraints(S["fixed"])],
                                 lambda: list(S["fixed"]))
        kwargs = dict(max_forces=S["fmax"] * eV / Ang, max_steps=S["max_steps"],
                      max_step_length=0.2 * Ang, constraints=constraints,
                      trajectory_filename="atk_trajectory.hdf5",
                      optimizer_method=LBFGS(), disable_stress=(task != "cellrelax"))
        if task == "cellrelax":
            kwargs["max_stress"] = 0.1 * GPa
            kwargs.pop("disable_stress")
            if S.get("slab"):
                # in-plane cell only: keep the vacuum (c axis) fixed
                try:
                    constraints = constraints + [_first(
                        "fixed c axis (FixStrain)",
                        lambda: FixStrain(x=False, y=False, z=True),
                        lambda: FixStrain(False, False, True))]
                    kwargs["constraints"] = constraints
                except RuntimeError as e:
                    _log("cannot fix the c axis, the vacuum may change: %s" % e)
        configuration = _first("OptimizeGeometry",
                               lambda: OptimizeGeometry(configuration, **kwargs),
                               lambda: OptimizeGeometry(configuration, **{
                                   k: v for k, v in kwargs.items() if k != "disable_stress"}))
    nlsave("atk.hdf5", configuration)
    total_energy = TotalEnergy(configuration)
    nlsave("atk.hdf5", total_energy)
    result["energy_ev"] = float(total_energy.evaluate().inUnitsOf(eV))
    try:
        forces = Forces(configuration)
        f = forces.evaluate().inUnitsOf(eV / Ang)
        fmax = max(math.sqrt(sum(float(x) ** 2 for x in row)) for row in f)
        movable = [i for i in range(len(f)) if i not in set(S["fixed"] or [])]
        fmax = max(math.sqrt(sum(float(x) ** 2 for x in f[i])) for i in movable) if movable else fmax
        result["max_force"] = fmax
    except Exception as e:
        result["messages"].append("forces: %s" % e)
    if spin:
        try:
            mp = MullikenPopulation(configuration)
            up = mp.atoms(spin=Spin.Up)
            dn = mp.atoms(spin=Spin.Down)
            mom = [float(u) - float(d) for u, d in zip(up, dn)]
            result["magmoms"] = mom
            result["magnetization"] = sum(mom)
        except Exception as e:
            result["messages"].append("moments: %s" % e)
    if S.get("band_gap"):
        _band_gap(configuration, result)
    pos = configuration.cartesianCoordinates().inUnitsOf(Angstrom)
    result["positions"] = [[float(x) for x in p] for p in pos]
    if S["periodic"]:
        vec = configuration.bravaisLattice().primitiveVectors().inUnitsOf(Angstrom)
        result["cell"] = [[float(x) for x in v] for v in vec]
    result["symbols"] = S["symbols"]
    ok = result.get("max_force") is None or task == "scf" or result["max_force"] <= S["fmax"] * 1.05
    result["converged"] = bool(ok)
    if not ok:
        result["messages"].append("forces above fmax: geometry not converged")
except Exception as e:
    result["messages"].append("run failed: %s" % e)
    result["traceback"] = traceback.format_exc()
result["wall_seconds"] = time.time() - t0
result["api"] = _API_LOG
try:
    _master = processIsMaster()
except NameError:
    _master = True
if _master:
    with open("atk_result.json", "w") as fh:
        json.dump(result, fh, indent=1)
    with open("atk_api.log", "w") as fh:
        fh.write("\n".join(_API_LOG) + "\n")
