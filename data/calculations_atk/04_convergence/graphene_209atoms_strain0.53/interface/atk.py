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
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon'],
 'positions': [[-10.57642876, 2.48470467, 10.90586975],
               [-10.59699085, 4.22427516, 12.06763565],
               [-9.08019757, 3.37229721, 13.22940154],
               [-10.57642876, 2.48470467, 14.39116744],
               [-10.59699085, 4.22427516, 15.55293334],
               [-9.08019757, 3.37229721, 10.0],
               [-9.08019757, 3.37229721, 16.45880308],
               [-7.56340429, 2.52031926, 10.90586975],
               [-7.58396639, 4.25988974, 12.06763565],
               [-6.06717311, 3.40791179, 13.22940154],
               [-7.56340429, 2.52031926, 14.39116744],
               [-7.58396639, 4.25988974, 15.55293334],
               [-6.06717311, 3.40791179, 10.0],
               [-6.06717311, 3.40791179, 16.45880308],
               [-9.10075966, 5.11186769, 10.90586975],
               [-9.12132175, 6.85143818, 12.06763565],
               [-7.60452848, 5.99946023, 13.22940154],
               [-9.10075966, 5.11186769, 14.39116744],
               [-9.12132175, 6.85143818, 15.55293334],
               [-7.60452848, 5.99946023, 10.0],
               [-7.60452848, 5.99946023, 16.45880308],
               [-4.55037983, 2.55593385, 10.90586975],
               [-4.57094192, 4.29550433, 12.06763565],
               [-3.05414865, 3.44352638, 13.22940154],
               [-4.55037983, 2.55593385, 14.39116744],
               [-4.57094192, 4.29550433, 15.55293334],
               [-3.05414865, 3.44352638, 10.0],
               [-3.05414865, 3.44352638, 16.45880308],
               [-6.0877352, 5.14748228, 10.90586975],
               [-6.10829729, 6.88705276, 12.06763565],
               [-4.59150401, 6.03507481, 13.22940154],
               [-6.0877352, 5.14748228, 14.39116744],
               [-6.10829729, 6.88705276, 15.55293334],
               [-4.59150401, 6.03507481, 10.0],
               [-4.59150401, 6.03507481, 16.45880308],
               [-7.62509057, 7.73903071, 10.90586975],
               [5.94380056, 7.02951111, 12.06763565],
               [-6.12885938, 8.62662325, 13.22940154],
               [-7.62509057, 7.73903071, 14.39116744],
               [5.94380056, 7.02951111, 15.55293334],
               [-6.12885938, 8.62662325, 10.0],
               [-6.12885938, 8.62662325, 16.45880308],
               [0.0, 0.0, 10.90586975],
               [-0.02056209, 1.73957048, 12.06763565],
               [-12.09322203, 3.33668262, 13.22940154],
               [0.0, 0.0, 14.39116744],
               [-0.02056209, 1.73957048, 15.55293334],
               [-12.09322203, 3.33668262, 10.0],
               [-12.09322203, 3.33668262, 16.45880308],
               [-1.53735537, 2.59154843, 10.90586975],
               [-1.55791746, 4.33111892, 12.06763565],
               [-0.04112418, 3.47914097, 13.22940154],
               [-1.53735537, 2.59154843, 14.39116744],
               [-1.55791746, 4.33111892, 15.55293334],
               [-0.04112418, 3.47914097, 10.0],
               [-0.04112418, 3.47914097, 16.45880308],
               [-3.07471074, 5.18309687, 10.90586975],
               [-3.09527283, 6.92266735, 12.06763565],
               [-1.57847955, 6.0706894, 13.22940154],
               [-3.07471074, 5.18309687, 14.39116744],
               [-3.09527283, 6.92266735, 15.55293334],
               [-1.57847955, 6.0706894, 10.0],
               [-1.57847955, 6.0706894, 16.45880308],
               [-4.61206611, 7.7746453, 10.90586975],
               [-4.6326282, 9.51421578, 12.06763565],
               [-3.11583492, 8.66223784, 13.22940154],
               [-4.61206611, 7.7746453, 14.39116744],
               [-4.6326282, 9.51421578, 15.55293334],
               [-3.11583492, 8.66223784, 10.0],
               [-3.11583492, 8.66223784, 16.45880308],
               [-6.14942148, 10.36619373, 10.90586975],
               [7.41946965, 9.65667413, 12.06763565],
               [-4.65319029, 11.25378627, 13.22940154],
               [-6.14942148, 10.36619373, 14.39116744],
               [7.41946965, 9.65667413, 15.55293334],
               [-4.65319029, 11.25378627, 10.0],
               [-4.65319029, 11.25378627, 16.45880308],
               [1.47566909, 2.62716302, 10.90586975],
               [1.455107, 4.36673351, 12.06763565],
               [2.97190028, 3.51475556, 13.22940154],
               [1.47566909, 2.62716302, 14.39116744],
               [1.455107, 4.36673351, 15.55293334],
               [2.97190028, 3.51475556, 10.0],
               [2.97190028, 3.51475556, 16.45880308],
               [-0.06168628, 5.21871145, 10.90586975],
               [-0.08224837, 6.95828194, 12.06763565],
               [1.43454491, 6.10630399, 13.22940154],
               [-0.06168628, 5.21871145, 14.39116744],
               [-0.08224837, 6.95828194, 15.55293334],
               [1.43454491, 6.10630399, 10.0],
               [1.43454491, 6.10630399, 16.45880308],
               [-1.59904164, 7.81025989, 10.90586975],
               [-1.61960374, 9.54983037, 12.06763565],
               [-0.10281046, 8.69785242, 13.22940154],
               [-1.59904164, 7.81025989, 14.39116744],
               [-1.61960374, 9.54983037, 15.55293334],
               [-0.10281046, 8.69785242, 10.0],
               [-0.10281046, 8.69785242, 16.45880308],
               [-3.13639701, 10.40180832, 10.90586975],
               [-3.1569591, 12.1413788, 12.06763565],
               [-1.64016583, 11.28940086, 13.22940154],
               [-3.13639701, 10.40180832, 14.39116744],
               [-3.1569591, 12.1413788, 15.55293334],
               [-1.64016583, 11.28940086, 10.0],
               [-1.64016583, 11.28940086, 16.45880308],
               [2.95133819, 5.25432604, 10.90586975],
               [2.9307761, 6.99389653, 12.06763565],
               [4.44756937, 6.14191858, 13.22940154],
               [2.95133819, 5.25432604, 14.39116744],
               [2.9307761, 6.99389653, 15.55293334],
               [4.44756937, 6.14191858, 10.0],
               [4.44756937, 6.14191858, 16.45880308],
               [1.41398282, 7.84587447, 10.90586975],
               [1.39342073, 9.58544496, 12.06763565],
               [2.910214, 8.73346701, 13.22940154],
               [1.41398282, 7.84587447, 14.39116744],
               [1.39342073, 9.58544496, 15.55293334],
               [2.910214, 8.73346701, 10.0],
               [2.910214, 8.73346701, 16.45880308],
               [-0.12337255, 10.43742291, 10.90586975],
               [-9.05963548, 1.63272672, 12.06763565],
               [1.37285864, 11.32501544, 13.22940154],
               [-0.12337255, 10.43742291, 14.39116744],
               [-9.05963548, 1.63272672, 15.55293334],
               [1.37285864, 11.32501544, 10.0],
               [1.37285864, 11.32501544, 16.45880308],
               [4.42700728, 7.88148906, 10.90586975],
               [4.40644519, 9.62105955, 12.06763565],
               [5.92323847, 8.7690816, 13.22940154],
               [4.42700728, 7.88148906, 14.39116744],
               [4.40644519, 9.62105955, 15.55293334],
               [5.92323847, 8.7690816, 10.0],
               [5.92323847, 8.7690816, 16.45880308],
               [2.88965191, 10.4730375, 10.90586975],
               [-6.04661102, 1.66834131, 12.06763565],
               [-4.52981774, 0.81636336, 13.22940154],
               [2.88965191, 10.4730375, 14.39116744],
               [-6.04661102, 1.66834131, 15.55293334],
               [-4.52981774, 0.81636336, 10.0],
               [-4.52981774, 0.81636336, 16.45880308],
               [5.90267638, 10.50865208, 10.90586975],
               [-3.03358655, 1.7039559, 12.06763565],
               [-1.51679328, 0.85197795, 13.22940154],
               [5.90267638, 10.50865208, 14.39116744],
               [-3.03358655, 1.7039559, 15.55293334],
               [-1.51679328, 0.85197795, 10.0],
               [-1.51679328, 0.85197795, 16.45880308],
               [-0.93628043, 1.0833318, 19.65880308],
               [0.47005265, 1.35250853, 19.65880308],
               [-3.27889392, 1.89748687, 19.65880308],
               [-1.87256085, 2.1666636, 19.65880308],
               [-5.62150742, 2.71164194, 19.65880308],
               [-4.21517435, 2.98081867, 19.65880308],
               [-7.96412092, 3.52579701, 19.65880308],
               [-6.55778785, 3.79497374, 19.65880308],
               [-10.30673442, 4.33995208, 19.65880308],
               [-8.90040135, 4.60912881, 19.65880308],
               [0.9401053, 2.70501707, 19.65880308],
               [2.34643837, 2.9741938, 19.65880308],
               [-1.4025082, 3.51917214, 19.65880308],
               [0.00382487, 3.78834887, 19.65880308],
               [-3.7451217, 4.33332721, 19.65880308],
               [-2.33878863, 4.60250394, 19.65880308],
               [-6.0877352, 5.14748228, 19.65880308],
               [-4.68140213, 5.41665901, 19.65880308],
               [-8.4303487, 5.96163735, 19.65880308],
               [-7.02401563, 6.23081408, 19.65880308],
               [2.81649102, 4.32670234, 19.65880308],
               [-9.36662912, 7.04496915, 19.65880308],
               [0.47387752, 5.14085741, 19.65880308],
               [1.8802106, 5.41003414, 19.65880308],
               [-1.86873598, 5.95501248, 19.65880308],
               [-0.4624029, 6.22418921, 19.65880308],
               [-4.21134948, 6.76916755, 19.65880308],
               [-2.8050164, 7.03834428, 19.65880308],
               [-6.55396298, 7.58332262, 19.65880308],
               [-5.1476299, 7.85249935, 19.65880308],
               [4.69287674, 5.9483876, 19.65880308],
               [-7.4902434, 8.66665442, 19.65880308],
               [2.35026324, 6.76254267, 19.65880308],
               [3.75659632, 7.0317194, 19.65880308],
               [0.00764974, 7.57669774, 19.65880308],
               [1.41398282, 7.84587447, 19.65880308],
               [-2.33496375, 8.39085281, 19.65880308],
               [-0.92863068, 8.66002954, 19.65880308],
               [-4.67757725, 9.20500788, 19.65880308],
               [-3.27124418, 9.47418461, 19.65880308],
               [-7.02019075, 10.01916295, 19.65880308],
               [-5.61385768, 10.28833968, 19.65880308],
               [4.22664897, 8.38422794, 19.65880308],
               [5.63298204, 8.65340467, 19.65880308],
               [1.88403547, 9.19838301, 19.65880308],
               [3.29036854, 9.46755974, 19.65880308],
               [-0.45857803, 10.01253808, 19.65880308],
               [0.94775504, 10.28171481, 19.65880308],
               [-2.80119153, 10.82669315, 19.65880308],
               [-1.39485846, 11.09586988, 19.65880308],
               [-5.14380503, 11.64084822, 19.65880308],
               [-3.73747196, 11.91002495, 19.65880308],
               [6.10303469, 10.00591321, 19.65880308],
               [7.50936776, 10.27508994, 19.65880308],
               [3.76042119, 10.82006828, 19.65880308],
               [5.16675426, 11.08924501, 19.65880308],
               [1.41780769, 11.63422335, 19.65880308],
               [-6.09156007, 1.35913341, 19.65880308],
               [-9.84050665, 1.90411175, 19.65880308],
               [-8.43417357, 2.17328848, 19.65880308],
               [-12.18312015, 2.71826682, 19.65880308],
               [-10.77678707, 2.98744355, 19.65880308]],
 'cell': [[8.91570084, 10.54426667, 0.0],
          [-13.58945322, 2.44909008, 0.0],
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
