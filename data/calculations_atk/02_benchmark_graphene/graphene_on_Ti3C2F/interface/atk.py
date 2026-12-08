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
             'F',
             'F',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'F',
             'F',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'F',
             'F',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'F',
             'F',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'F',
             'F',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'F',
             'F',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'F',
             'F',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'F',
             'F',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'F',
             'F',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'F',
             'F',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'F',
             'F',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'F',
             'F',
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
                   'Fluorine',
                   'Fluorine',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Fluorine',
                   'Fluorine',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Fluorine',
                   'Fluorine',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Fluorine',
                   'Fluorine',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Fluorine',
                   'Fluorine',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Fluorine',
                   'Fluorine',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Fluorine',
                   'Fluorine',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Fluorine',
                   'Fluorine',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Fluorine',
                   'Fluorine',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Fluorine',
                   'Fluorine',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Fluorine',
                   'Fluorine',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Fluorine',
                   'Fluorine',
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
 'positions': [[0.0, 0.0, 11.25190521],
               [0.0382953, 1.78169057, 12.37812307],
               [1.56213695, 0.85768058, 13.50434093],
               [0.0, 0.0, 14.63055879],
               [0.0382953, 1.78169057, 15.75677665],
               [1.56213695, 0.85768058, 10.0],
               [1.56213695, 0.85768058, 17.00868187],
               [1.60043225, 2.63937115, 11.25190521],
               [1.63872755, 4.42106172, 12.37812307],
               [3.16256919, 3.49705174, 13.50434093],
               [1.60043225, 2.63937115, 14.63055879],
               [1.63872755, 4.42106172, 15.75677665],
               [3.16256919, 3.49705174, 10.0],
               [3.16256919, 3.49705174, 17.00868187],
               [0.1148859, 5.34507171, 11.25190521],
               [0.1531812, 7.12676228, 12.37812307],
               [1.67702285, 6.2027523, 13.50434093],
               [0.1148859, 5.34507171, 14.63055879],
               [0.1531812, 7.12676228, 15.75677665],
               [1.67702285, 6.2027523, 10.0],
               [1.67702285, 6.2027523, 17.00868187],
               [4.68641084, 2.57304175, 11.25190521],
               [4.72470614, 4.35473232, 12.37812307],
               [6.24854779, 3.43072233, 13.50434093],
               [4.68641084, 2.57304175, 14.63055879],
               [4.72470614, 4.35473232, 15.75677665],
               [6.24854779, 3.43072233, 10.0],
               [6.24854779, 3.43072233, 17.00868187],
               [3.20086449, 5.27874231, 11.25190521],
               [3.2391598, 7.06043288, 12.37812307],
               [4.76300144, 6.13642289, 13.50434093],
               [3.20086449, 5.27874231, 14.63055879],
               [3.2391598, 7.06043288, 15.75677665],
               [4.76300144, 6.13642289, 10.0],
               [4.76300144, 6.13642289, 17.00868187],
               [1.71531815, 7.98444287, 11.25190521],
               [1.75361345, 9.76613344, 12.37812307],
               [3.2774551, 8.84212345, 13.50434093],
               [1.71531815, 7.98444287, 14.63055879],
               [1.75361345, 9.76613344, 15.75677665],
               [3.2774551, 8.84212345, 10.0],
               [3.2774551, 8.84212345, 17.00868187],
               [6.28684309, 5.2124129, 11.25190521],
               [6.32513839, 6.99410347, 12.37812307],
               [7.84898003, 6.07009348, 13.50434093],
               [6.28684309, 5.2124129, 14.63055879],
               [6.32513839, 6.99410347, 15.75677665],
               [7.84898003, 6.07009348, 10.0],
               [7.84898003, 6.07009348, 17.00868187],
               [4.80129674, 7.91811346, 11.25190521],
               [4.83959204, 9.69980403, 12.37812307],
               [6.36343369, 8.77579404, 13.50434093],
               [4.80129674, 7.91811346, 14.63055879],
               [4.83959204, 9.69980403, 15.75677665],
               [6.36343369, 8.77579404, 10.0],
               [6.36343369, 8.77579404, 17.00868187],
               [3.3157504, 10.62381402, 11.25190521],
               [3.12427389, 1.71536116, 12.37812307],
               [4.87788734, 11.4814946, 13.50434093],
               [3.3157504, 10.62381402, 14.63055879],
               [3.12427389, 1.71536116, 15.75677665],
               [4.87788734, 11.4814946, 10.0],
               [4.87788734, 11.4814946, 17.00868187],
               [7.88727533, 7.85178405, 11.25190521],
               [7.92557064, 9.63347462, 12.37812307],
               [0.0765906, 3.56338114, 13.50434093],
               [7.88727533, 7.85178405, 14.63055879],
               [7.92557064, 9.63347462, 15.75677665],
               [0.0765906, 3.56338114, 10.0],
               [0.0765906, 3.56338114, 17.00868187],
               [6.40172899, 10.55748461, 11.25190521],
               [6.44002429, 12.33917518, 12.37812307],
               [7.96386594, 11.4151652, 13.50434093],
               [6.40172899, 10.55748461, 14.63055879],
               [6.44002429, 12.33917518, 15.75677665],
               [7.96386594, 11.4151652, 10.0],
               [7.96386594, 11.4151652, 17.00868187],
               [8.00216124, 13.19685577, 11.25190521],
               [7.81068473, 4.28840291, 12.37812307],
               [0.1914765, 8.90845286, 13.50434093],
               [8.00216124, 13.19685577, 14.63055879],
               [7.81068473, 4.28840291, 15.75677665],
               [0.1914765, 8.90845286, 10.0],
               [0.1914765, 8.90845286, 17.00868187],
               [8.25402208, 6.01447933, 20.20868187],
               [0.19265306, 1.4031068, 20.20868187],
               [0.38530612, 2.8062136, 20.20868187],
               [1.69675878, 3.34092455, 20.20868187],
               [4.3196641, 4.41034647, 20.20868187],
               [5.63111676, 4.94505742, 20.20868187],
               [1.88941183, 4.74403135, 20.20868187],
               [3.20086449, 5.27874231, 20.20868187],
               [8.83198125, 10.22379973, 20.20868187],
               [0.77061223, 5.61242719, 20.20868187],
               [5.82376982, 6.34816422, 20.20868187],
               [7.13522248, 6.88287518, 20.20868187],
               [3.39351755, 6.6818491, 20.20868187],
               [4.70497021, 7.21656006, 20.20868187],
               [0.96326529, 7.01553399, 20.20868187],
               [2.27471795, 7.55024495, 20.20868187],
               [7.32787553, 8.28598197, 20.20868187],
               [8.63932819, 8.82069293, 20.20868187],
               [4.89762327, 8.61966686, 20.20868187],
               [6.20907593, 9.15437782, 20.20868187],
               [2.46737101, 8.95335174, 20.20868187],
               [3.77882367, 9.4880627, 20.20868187],
               [9.40994043, 14.43312012, 20.20868187],
               [1.34857141, 9.82174759, 20.20868187],
               [6.40172899, 10.55748461, 20.20868187],
               [7.71318165, 11.09219557, 20.20868187],
               [3.97147673, 10.8911695, 20.20868187],
               [5.28292939, 11.42588045, 20.20868187],
               [1.54122446, 11.22485438, 20.20868187],
               [2.85267713, 11.75956534, 20.20868187],
               [7.90583471, 12.49530237, 20.20868187],
               [9.21728737, 13.03001332, 20.20868187],
               [5.47558245, 12.82898725, 20.20868187],
               [6.78703511, 13.36369821, 20.20868187],
               [2.81555838, 2.47252871, 20.20868187],
               [4.12701104, 3.00723967, 20.20868187],
               [6.74991636, 4.07666158, 20.20868187],
               [8.06136902, 4.61137254, 20.20868187]],
 'cell': [[9.37282168, 5.14608349, 0.0], [0.2297718, 10.69014343, 0.0], [0.0, 0.0, 30.20868187]],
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
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
                  0.0,
                  0.1,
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
