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
 'positions': [[3.48871406, -15.54477179, 10.90586975],
               [3.43545106, -13.80732446, 12.06763565],
               [4.96675609, -14.62992101, 13.22940154],
               [3.48871406, -15.54477179, 14.39116744],
               [3.43545106, -13.80732446, 15.55293334],
               [4.96675609, -14.62992101, 10.0],
               [4.96675609, -14.62992101, 16.45880308],
               [1.90414603, -12.9847279, 10.90586975],
               [1.85088303, -11.24728057, 12.06763565],
               [3.38218806, -12.06987712, 13.22940154],
               [1.90414603, -12.9847279, 14.39116744],
               [1.85088303, -11.24728057, 15.55293334],
               [3.38218806, -12.06987712, 10.0],
               [3.38218806, -12.06987712, 16.45880308],
               [0.319578, -10.42468401, 10.90586975],
               [0.266315, -8.68723668, 12.06763565],
               [1.79762003, -9.50983323, 13.22940154],
               [0.319578, -10.42468401, 14.39116744],
               [0.266315, -8.68723668, 15.55293334],
               [1.79762003, -9.50983323, 10.0],
               [1.79762003, -9.50983323, 16.45880308],
               [8.08262915, -18.01256146, 10.90586975],
               [8.02936615, -16.27511413, 12.06763565],
               [9.56067118, -17.09771068, 13.22940154],
               [8.08262915, -18.01256146, 14.39116744],
               [8.02936615, -16.27511413, 15.55293334],
               [9.56067118, -17.09771068, 10.0],
               [9.56067118, -17.09771068, 16.45880308],
               [6.49806112, -15.45251757, 10.90586975],
               [6.44479812, -13.71507024, 12.06763565],
               [7.97610315, -14.53766679, 13.22940154],
               [6.49806112, -15.45251757, 14.39116744],
               [6.44479812, -13.71507024, 15.55293334],
               [7.97610315, -14.53766679, 10.0],
               [7.97610315, -14.53766679, 16.45880308],
               [4.91349309, -12.89247368, 10.90586975],
               [4.86023009, -11.15502634, 12.06763565],
               [6.39153512, -11.9776229, 13.22940154],
               [4.91349309, -12.89247368, 14.39116744],
               [4.86023009, -11.15502634, 15.55293334],
               [6.39153512, -11.9776229, 10.0],
               [6.39153512, -11.9776229, 16.45880308],
               [3.32892506, -10.33242979, 10.90586975],
               [3.27566206, -8.59498245, 12.06763565],
               [4.80696709, -9.41757901, 13.22940154],
               [3.32892506, -10.33242979, 14.39116744],
               [3.27566206, -8.59498245, 15.55293334],
               [4.80696709, -9.41757901, 10.0],
               [4.80696709, -9.41757901, 16.45880308],
               [1.74435703, -7.7723859, 10.90586975],
               [1.69109403, -6.03493856, 12.06763565],
               [3.22239906, -6.85753512, 13.22940154],
               [1.74435703, -7.7723859, 14.39116744],
               [1.69109403, -6.03493856, 15.55293334],
               [3.22239906, -6.85753512, 10.0],
               [3.22239906, -6.85753512, 16.45880308],
               [0.159789, -5.21234201, 10.90586975],
               [0.106526, -3.47489467, 12.06763565],
               [1.63783103, -4.29749123, 13.22940154],
               [0.159789, -5.21234201, 14.39116744],
               [0.106526, -3.47489467, 15.55293334],
               [1.63783103, -4.29749123, 10.0],
               [1.63783103, -4.29749123, 16.45880308],
               [9.50740818, -15.36026335, 10.90586975],
               [9.45414518, -13.62281601, 12.06763565],
               [0.213052, -6.94978934, 13.22940154],
               [9.50740818, -15.36026335, 14.39116744],
               [9.45414518, -13.62281601, 15.55293334],
               [0.213052, -6.94978934, 10.0],
               [0.213052, -6.94978934, 16.45880308],
               [7.92284015, -12.80021946, 10.90586975],
               [7.86957715, -11.06277212, 12.06763565],
               [9.40088218, -11.88536868, 13.22940154],
               [7.92284015, -12.80021946, 14.39116744],
               [7.86957715, -11.06277212, 15.55293334],
               [9.40088218, -11.88536868, 10.0],
               [9.40088218, -11.88536868, 16.45880308],
               [6.33827212, -10.24017557, 10.90586975],
               [6.28500912, -8.50272823, 12.06763565],
               [7.81631415, -9.32532479, 13.22940154],
               [6.33827212, -10.24017557, 14.39116744],
               [6.28500912, -8.50272823, 15.55293334],
               [7.81631415, -9.32532479, 10.0],
               [7.81631415, -9.32532479, 16.45880308],
               [4.75370409, -7.68013167, 10.90586975],
               [4.70044109, -5.94268434, 12.06763565],
               [6.23174612, -6.7652809, 13.22940154],
               [4.75370409, -7.68013167, 14.39116744],
               [4.70044109, -5.94268434, 15.55293334],
               [6.23174612, -6.7652809, 10.0],
               [6.23174612, -6.7652809, 16.45880308],
               [3.16913606, -5.12008778, 10.90586975],
               [3.11587306, -3.38264045, 12.06763565],
               [4.64717809, -4.205237, 13.22940154],
               [3.16913606, -5.12008778, 14.39116744],
               [3.11587306, -3.38264045, 15.55293334],
               [4.64717809, -4.205237, 10.0],
               [4.64717809, -4.205237, 16.45880308],
               [1.58456803, -2.56004389, 10.90586975],
               [0.426104, -13.89957868, 12.06763565],
               [1.95740903, -14.72217524, 13.22940154],
               [1.58456803, -2.56004389, 14.39116744],
               [0.426104, -13.89957868, 15.55293334],
               [1.95740903, -14.72217524, 10.0],
               [1.95740903, -14.72217524, 16.45880308],
               [0.0, 0.0, 10.90586975],
               [9.61393418, -18.83515802, 12.06763565],
               [0.372841, -12.16213135, 13.22940154],
               [0.0, 0.0, 14.39116744],
               [9.61393418, -18.83515802, 15.55293334],
               [0.372841, -12.16213135, 10.0],
               [0.372841, -12.16213135, 16.45880308],
               [9.34761918, -10.14792134, 10.90586975],
               [9.29435618, -8.41047401, 12.06763565],
               [0.053263, -1.73744734, 13.22940154],
               [9.34761918, -10.14792134, 14.39116744],
               [9.29435618, -8.41047401, 15.55293334],
               [0.053263, -1.73744734, 10.0],
               [0.053263, -1.73744734, 16.45880308],
               [7.76305115, -7.58787745, 10.90586975],
               [7.70978815, -5.85043012, 12.06763565],
               [9.24109318, -6.67302667, 13.22940154],
               [7.76305115, -7.58787745, 14.39116744],
               [7.70978815, -5.85043012, 15.55293334],
               [9.24109318, -6.67302667, 10.0],
               [9.24109318, -6.67302667, 16.45880308],
               [6.17848312, -5.02783356, 10.90586975],
               [5.02001909, -16.36736835, 12.06763565],
               [6.55132412, -17.18996491, 13.22940154],
               [6.17848312, -5.02783356, 14.39116744],
               [5.02001909, -16.36736835, 15.55293334],
               [6.55132412, -17.18996491, 10.0],
               [6.55132412, -17.18996491, 16.45880308],
               [8.05599765, -17.1438378, 19.65880308],
               [9.44368325, -16.79074703, 19.65880308],
               [5.66868367, -16.47170297, 19.65880308],
               [7.05636927, -16.1186122, 19.65880308],
               [7.44442649, -14.74029583, 19.65880308],
               [8.83211209, -14.38720506, 19.65880308],
               [5.05711252, -14.06816101, 19.65880308],
               [6.44479812, -13.71507024, 19.65880308],
               [2.66979854, -13.39602618, 19.65880308],
               [4.05748414, -13.04293541, 19.65880308],
               [0.28248457, -12.72389135, 19.65880308],
               [1.67017017, -12.37080058, 19.65880308],
               [6.83285534, -12.33675387, 19.65880308],
               [8.22054094, -11.9836631, 19.65880308],
               [4.44554137, -11.66461904, 19.65880308],
               [5.83322697, -11.31152827, 19.65880308],
               [2.05822739, -10.99248422, 19.65880308],
               [3.44591299, -10.63939345, 19.65880308],
               [-0.32908659, -10.32034939, 19.65880308],
               [1.05859901, -9.96725862, 19.65880308],
               [8.60859816, -10.60534673, 19.65880308],
               [9.99628376, -10.25225596, 19.65880308],
               [6.22128419, -9.93321191, 19.65880308],
               [7.60896979, -9.58012114, 19.65880308],
               [3.83397021, -9.26107708, 19.65880308],
               [5.22165581, -8.90798631, 19.65880308],
               [1.44665624, -8.58894225, 19.65880308],
               [2.83434184, -8.23585148, 19.65880308],
               [9.83174047, -15.41243066, 19.65880308],
               [0.44702786, -7.56371666, 19.65880308],
               [7.99702701, -8.20180477, 19.65880308],
               [9.38471261, -7.848714, 19.65880308],
               [5.60971303, -7.52966994, 19.65880308],
               [6.99739863, -7.17657917, 19.65880308],
               [3.22239906, -6.85753512, 19.65880308],
               [4.61008466, -6.50444435, 19.65880308],
               [0.83508508, -6.18540029, 19.65880308],
               [2.22277068, -5.83230952, 19.65880308],
               [9.22016932, -13.0088887, 19.65880308],
               [-0.16454329, -5.1601747, 19.65880308],
               [7.38545586, -5.79826281, 19.65880308],
               [7.66794043, -18.52215416, 19.65880308],
               [4.99814188, -5.12612798, 19.65880308],
               [6.38582748, -4.77303721, 19.65880308],
               [2.61082791, -4.45399316, 19.65880308],
               [3.99851351, -4.10090239, 19.65880308],
               [0.22351393, -3.78185833, 19.65880308],
               [1.61119953, -3.42876756, 19.65880308],
               [3.2813697, -15.79956814, 19.65880308],
               [4.6690553, -15.44647737, 19.65880308],
               [1.99925675, -2.05045119, 19.65880308],
               [2.28174132, -14.77434255, 19.65880308],
               [10.38434099, -8.8739396, 19.65880308],
               [0.99962838, -1.0252256, 19.65880308],
               [8.6675688, -19.54737976, 19.65880308],
               [-0.71714381, -11.69866576, 19.65880308]],
 'cell': [[-1.10520103, -13.07698212, 0.0],
          [10.77239821, -7.49562323, 0.0],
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
