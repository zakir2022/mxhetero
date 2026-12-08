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
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O',
             'Ti',
             'C',
             'Ti',
             'C',
             'Ti',
             'O',
             'O'],
 'element_names': ['Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Carbon',
                   'Titanium',
                   'Oxygen',
                   'Oxygen'],
 'positions': [[0.0, 0.0, 10.90586975],
               [0.01257337, 1.75725327, 12.06763565],
               [-1.40237893, 16.70479496, 13.22940154],
               [0.0, 0.0, 14.39116744],
               [0.01257337, 1.75725327, 15.55293334],
               [-1.40237893, 16.70479496, 10.0],
               [-1.40237893, 16.70479496, 16.45880308],
               [1.54068604, 2.62499105, 10.90586975],
               [1.55325941, 4.38224432, 12.06763565],
               [3.0687987, 3.49272883, 13.22940154],
               [1.54068604, 2.62499105, 14.39116744],
               [1.55325941, 4.38224432, 15.55293334],
               [3.0687987, 3.49272883, 10.0],
               [3.0687987, 3.49272883, 16.45880308],
               [0.03772012, 5.27175982, 10.90586975],
               [0.05029349, 7.02901309, 12.06763565],
               [1.56583278, 6.1394976, 13.22940154],
               [0.03772012, 5.27175982, 14.39116744],
               [0.05029349, 7.02901309, 15.55293334],
               [1.56583278, 6.1394976, 10.0],
               [1.56583278, 6.1394976, 16.45880308],
               [-1.46524579, 7.91852859, 10.90586975],
               [-1.45267242, 9.67578187, 12.06763565],
               [0.06286687, 8.78626637, 13.22940154],
               [-1.46524579, 7.91852859, 14.39116744],
               [-1.45267242, 9.67578187, 15.55293334],
               [0.06286687, 8.78626637, 10.0],
               [0.06286687, 8.78626637, 16.45880308],
               [3.08137207, 5.2499821, 10.90586975],
               [3.09394545, 7.00723537, 12.06763565],
               [4.60948473, 6.11771987, 13.22940154],
               [3.08137207, 5.2499821, 14.39116744],
               [3.09394545, 7.00723537, 15.55293334],
               [4.60948473, 6.11771987, 10.0],
               [4.60948473, 6.11771987, 16.45880308],
               [1.57840616, 7.89675087, 10.90586975],
               [1.59097953, 9.65400414, 12.06763565],
               [3.10651882, 8.76448865, 13.22940154],
               [1.57840616, 7.89675087, 14.39116744],
               [1.59097953, 9.65400414, 15.55293334],
               [3.10651882, 8.76448865, 10.0],
               [3.10651882, 8.76448865, 16.45880308],
               [0.07544024, 10.54351964, 10.90586975],
               [0.08801361, 12.30077291, 12.06763565],
               [1.6035529, 11.41125742, 13.22940154],
               [0.07544024, 10.54351964, 14.39116744],
               [0.08801361, 12.30077291, 15.55293334],
               [1.6035529, 11.41125742, 10.0],
               [1.6035529, 11.41125742, 16.45880308],
               [-1.42752567, 13.19028841, 10.90586975],
               [-1.4149523, 14.94754169, 12.06763565],
               [0.10058699, 14.05802619, 13.22940154],
               [-1.42752567, 13.19028841, 14.39116744],
               [-1.4149523, 14.94754169, 15.55293334],
               [0.10058699, 14.05802619, 10.0],
               [0.10058699, 14.05802619, 16.45880308],
               [6.12502402, 5.22820438, 10.90586975],
               [6.1375974, 6.98545765, 12.06763565],
               [4.7226451, 21.93299934, 13.22940154],
               [6.12502402, 5.22820438, 14.39116744],
               [6.1375974, 6.98545765, 15.55293334],
               [4.7226451, 21.93299934, 10.0],
               [4.7226451, 21.93299934, 16.45880308],
               [4.62205811, 7.87497315, 10.90586975],
               [4.63463148, 9.63222642, 12.06763565],
               [6.15017077, 8.74271092, 13.22940154],
               [4.62205811, 7.87497315, 14.39116744],
               [4.63463148, 9.63222642, 15.55293334],
               [6.15017077, 8.74271092, 10.0],
               [6.15017077, 8.74271092, 16.45880308],
               [3.11909219, 10.52174192, 10.90586975],
               [3.13166557, 12.27899519, 12.06763565],
               [4.64720486, 11.3894797, 13.22940154],
               [3.11909219, 10.52174192, 14.39116744],
               [3.13166557, 12.27899519, 15.55293334],
               [4.64720486, 11.3894797, 10.0],
               [4.64720486, 11.3894797, 16.45880308],
               [1.61612628, 13.16851069, 10.90586975],
               [1.62869965, 14.92576396, 12.06763565],
               [3.14423894, 14.03624847, 13.22940154],
               [1.61612628, 13.16851069, 14.39116744],
               [1.62869965, 14.92576396, 15.55293334],
               [3.14423894, 14.03624847, 10.0],
               [3.14423894, 14.03624847, 16.45880308],
               [0.11316036, 15.81527946, 10.90586975],
               [0.12573374, 17.57253274, 12.06763565],
               [1.64127302, 16.68301724, 13.22940154],
               [0.11316036, 15.81527946, 14.39116744],
               [0.12573374, 17.57253274, 15.55293334],
               [1.64127302, 16.68301724, 10.0],
               [1.64127302, 16.68301724, 16.45880308],
               [7.66571006, 7.85319543, 10.90586975],
               [7.67828343, 9.6104487, 12.06763565],
               [9.19382272, 8.7209332, 13.22940154],
               [7.66571006, 7.85319543, 14.39116744],
               [7.67828343, 9.6104487, 15.55293334],
               [9.19382272, 8.7209332, 10.0],
               [9.19382272, 8.7209332, 16.45880308],
               [6.16274414, 10.4999642, 10.90586975],
               [6.17531752, 12.25721747, 12.06763565],
               [7.69085681, 11.36770197, 13.22940154],
               [6.16274414, 10.4999642, 14.39116744],
               [6.17531752, 12.25721747, 15.55293334],
               [7.69085681, 11.36770197, 10.0],
               [7.69085681, 11.36770197, 16.45880308],
               [4.65977823, 13.14673297, 10.90586975],
               [4.6723516, 14.90398624, 12.06763565],
               [6.18789089, 14.01447074, 13.22940154],
               [4.65977823, 13.14673297, 14.39116744],
               [4.6723516, 14.90398624, 15.55293334],
               [6.18789089, 14.01447074, 10.0],
               [6.18789089, 14.01447074, 16.45880308],
               [3.15681231, 15.79350174, 10.90586975],
               [3.16938569, 17.55075501, 12.06763565],
               [4.68492498, 16.66123952, 13.22940154],
               [3.15681231, 15.79350174, 14.39116744],
               [3.16938569, 17.55075501, 15.55293334],
               [4.68492498, 16.66123952, 10.0],
               [4.68492498, 16.66123952, 16.45880308],
               [1.6538464, 18.44027051, 10.90586975],
               [4.59691136, 4.3604666, 12.06763565],
               [3.18195906, 19.30800829, 13.22940154],
               [1.6538464, 18.44027051, 14.39116744],
               [4.59691136, 4.3604666, 15.55293334],
               [3.18195906, 19.30800829, 10.0],
               [3.18195906, 19.30800829, 16.45880308],
               [9.2063961, 10.47818648, 10.90586975],
               [9.21896947, 12.23543975, 12.06763565],
               [10.73450876, 11.34592425, 13.22940154],
               [9.2063961, 10.47818648, 14.39116744],
               [9.21896947, 12.23543975, 15.55293334],
               [10.73450876, 11.34592425, 10.0],
               [10.73450876, 11.34592425, 16.45880308],
               [7.70343018, 13.12495525, 10.90586975],
               [7.71600355, 14.88220852, 12.06763565],
               [9.23154284, 13.99269302, 13.22940154],
               [7.70343018, 13.12495525, 14.39116744],
               [7.71600355, 14.88220852, 15.55293334],
               [9.23154284, 13.99269302, 10.0],
               [9.23154284, 13.99269302, 16.45880308],
               [6.20046426, 15.77172402, 10.90586975],
               [6.21303764, 17.52897729, 12.06763565],
               [7.72857693, 16.63946179, 13.22940154],
               [6.20046426, 15.77172402, 14.39116744],
               [6.21303764, 17.52897729, 15.55293334],
               [7.72857693, 16.63946179, 10.0],
               [7.72857693, 16.63946179, 16.45880308],
               [4.69749835, 18.41849279, 10.90586975],
               [4.71007172, 20.17574606, 12.06763565],
               [6.22561101, 19.28623057, 13.22940154],
               [4.69749835, 18.41849279, 14.39116744],
               [4.71007172, 20.17574606, 15.55293334],
               [6.22561101, 19.28623057, 10.0],
               [6.22561101, 19.28623057, 16.45880308],
               [10.74708213, 13.10317753, 10.90586975],
               [10.75965551, 14.8604308, 12.06763565],
               [0.02514675, 3.51450655, 13.22940154],
               [10.74708213, 13.10317753, 14.39116744],
               [10.75965551, 14.8604308, 15.55293334],
               [0.02514675, 3.51450655, 10.0],
               [0.02514675, 3.51450655, 16.45880308],
               [9.24411622, 15.7499463, 10.90586975],
               [9.25668959, 17.50719957, 12.06763565],
               [10.77222888, 16.61768407, 13.22940154],
               [9.24411622, 15.7499463, 14.39116744],
               [9.25668959, 17.50719957, 15.55293334],
               [10.77222888, 16.61768407, 10.0],
               [10.77222888, 16.61768407, 16.45880308],
               [7.7411503, 18.39671507, 10.90586975],
               [7.75372367, 20.15396834, 12.06763565],
               [9.26926296, 19.26445284, 13.22940154],
               [7.7411503, 18.39671507, 14.39116744],
               [7.75372367, 20.15396834, 15.55293334],
               [9.26926296, 19.26445284, 10.0],
               [9.26926296, 19.26445284, 16.45880308],
               [6.23818439, 21.04348384, 10.90586975],
               [6.25075776, 22.80073711, 12.06763565],
               [7.76629705, 21.91122161, 13.22940154],
               [6.23818439, 21.04348384, 14.39116744],
               [6.25075776, 22.80073711, 15.55293334],
               [7.76629705, 21.91122161, 10.0],
               [7.76629705, 21.91122161, 16.45880308],
               [9.28183634, 21.02170612, 10.90586975],
               [9.29440971, 22.77895939, 12.06763565],
               [-1.44009905, 11.43303514, 13.22940154],
               [9.28183634, 21.02170612, 14.39116744],
               [9.29440971, 22.77895939, 15.55293334],
               [-1.44009905, 11.43303514, 10.0],
               [-1.44009905, 11.43303514, 16.45880308],
               [7.77887042, 23.66847489, 10.90586975],
               [10.72193538, 9.58867098, 12.06763565],
               [9.30698308, 24.53621266, 13.22940154],
               [7.77887042, 23.66847489, 14.39116744],
               [10.72193538, 9.58867098, 15.55293334],
               [9.30698308, 24.53621266, 10.0],
               [9.30698308, 24.53621266, 16.45880308]],
 'cell': [[12.25004805, 10.45640875, 0.0],
          [-2.93049159, 15.83705718, 0.0],
          [0.0, 0.0, 29.65880308]],
 'periodic': True,
 'kpts': [2, 2, 1],
 'mode': 'lcao',
 'functional': 'PBE',
 'task': 'scf',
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
