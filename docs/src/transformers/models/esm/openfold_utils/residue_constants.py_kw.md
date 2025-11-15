# Keywords: residue_constants.py

**File**: `src/transformers/models/esm/openfold_utils/residue_constants.py`
**Keywords extracted**: 116

---

## Keyword Index

### `AlQuraishi`

Occurrences: 1

Context: ...# Copyright 2021 AlQuraishi Laboratory # Copyright 2021 DeepMind Technologies...

[View in documentation](residue_constants.py_docs.md)

### `AlphaFold`

Occurrences: 1

Context: ...itations under the License.  """Constants used in AlphaFold."""  import collections import copy import functo...

[View in documentation](residue_constants.py_docs.md)

### `Bio.PDB.protein_letters_3to1`

Occurrences: 1

Context: ...  "V": "VAL", }   # NB: restype_3to1 differs from Bio.PDB.protein_letters_3to1 by being a simple # 1-to-1 mapping of 3 letter na...

[View in documentation](residue_constants.py_docs.md)

### `BondAngle`

Occurrences: 6

Context: ...["atom1_name", "atom2_name", "length", "stddev"]) BondAngle = collections.namedtuple(     "BondAngle",     ["...

[View in documentation](residue_constants.py_docs.md)

### `DeepMind`

Occurrences: 1

Context: ...right 2021 AlQuraishi Laboratory # Copyright 2021 DeepMind Technologies Limited # # Licensed under the Apach...

[View in documentation](residue_constants.py_docs.md)

### `Mapping`

Occurrences: 6

Context: ...copy import functools from collections.abc import Mapping, Sequence from importlib import resources  import...

[View in documentation](residue_constants.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...order[in_list[i]]         else:             raise TypeError("Unexpected type when mapping nested lists!")    ...

[View in documentation](residue_constants.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...-hot encoding of the sequence.      Raises:       ValueError: If the mapping doesn't contain values from 0 to ...

[View in documentation](residue_constants.py_docs.md)

### `Wikipedia`

Occurrences: 1

Context: ...an der Waals radii [Angstroem] of the atoms (from Wikipedia) van_der_waals_radius: dict[str, float] = {     "...

[View in documentation](residue_constants.py_docs.md)

### `_make_atom14_ambiguity_feats`

Occurrences: 2

Context: ... np.tile(np.arange(14, dtype=int), (21, 1))   def _make_atom14_ambiguity_feats() -> None:     for res, pairs in residue_atom_ren...

[View in documentation](residue_constants.py_docs.md)

### `_make_rigid_group_constants`

Occurrences: 2

Context: ...= np.zeros([21, 8, 4, 4], dtype=np.float32)   def _make_rigid_group_constants() -> None:     """Fill the arrays above."""     f...

[View in documentation](residue_constants.py_docs.md)

### `_make_rigid_transformation_4x4`

Occurrences: 5

Context: ...groups_for_atom = dict(chi_groups_for_atom)   def _make_rigid_transformation_4x4(ex: np.ndarray, ey: np.ndarray, translation: np.n...

[View in documentation](residue_constants.py_docs.md)

### `_make_standard_atom_mask`

Occurrences: 2

Context: ... i in range(len(restypes_with_x_and_gap)) )   def _make_standard_atom_mask() -> np.ndarray:     """Returns [num_res_types, n...

[View in documentation](residue_constants.py_docs.md)

### `aa_id`

Occurrences: 3

Context: ....isalpha() and aa_type.isupper():                 aa_id = mapping.get(aa_type, mapping["X"])             ...

[View in documentation](residue_constants.py_docs.md)

### `aa_index`

Occurrences: 2

Context: ...sequence), num_entries), dtype=np.int32)      for aa_index, aa_type in enumerate(sequence):         if map_u...

[View in documentation](residue_constants.py_docs.md)

### `aa_type`

Occurrences: 6

Context: ... num_entries), dtype=np.int32)      for aa_index, aa_type in enumerate(sequence):         if map_unknown_to...

[View in documentation](residue_constants.py_docs.md)

### `aatype_to_str_sequence`

Occurrences: 1

Context: ... atom1_idx   _make_atom14_ambiguity_feats()   def aatype_to_str_sequence(aatype: Sequence[int]) -> str:     return "".join...

[View in documentation](residue_constants.py_docs.md)

### `angle_degree`

Occurrences: 2

Context: ... == "-":             break         bond, resname, angle_degree, stddev_degree = line.split()         atom1, atom...

[View in documentation](residue_constants.py_docs.md)

### `angle_rad`

Occurrences: 2

Context: ...",     ["atom1_name", "atom2_name", "atom3name", "angle_rad", "stddev"], )   def map_structure_with_atom_orde...

[View in documentation](residue_constants.py_docs.md)

### `atom_i`

Occurrences: 2

Context: ...n enumerate(chi_angle_atoms_for_res):         for atom_i, atom in enumerate(chi_group):             chi_gr...

[View in documentation](residue_constants.py_docs.md)

### `atom_index`

Occurrences: 2

Context: ...ach chi-angle in each residue. def chi_angle_atom(atom_index: int) -> np.ndarray:     """Define chi-angle rigi...

[View in documentation](residue_constants.py_docs.md)

### `atom_list`

Occurrences: 5

Context: ...   resname = restype_1to3[restype_letter]         atom_list = restype_name_to_atom14_names[resname]          ...

[View in documentation](residue_constants.py_docs.md)

### `atom_name`

Occurrences: 3

Context: ...m_names = residue_atoms[restype_name]         for atom_name in atom_names:             atom_type = atom_order...

[View in documentation](residue_constants.py_docs.md)

### `atom_names`

Occurrences: 2

Context: ...stype_name = restype_1to3[restype_letter]         atom_names = residue_atoms[restype_name]         for atom_na...

[View in documentation](residue_constants.py_docs.md)

### `atom_order`

Occurrences: 5

Context: ...ed list structure to their corresponding index in atom_order     if first_call:         in_list = copy.deepcop...

[View in documentation](residue_constants.py_docs.md)

### `atom_position`

Occurrences: 3

Context: ...[restype_letter]         for atomname, group_idx, atom_position in rigid_group_atom_positions[resname]:          ...

[View in documentation](residue_constants.py_docs.md)

### `atom_positions`

Occurrences: 11

Context: ...   resname = restype_1to3[restype_letter]         atom_positions: dict[str, np.ndarray] = {             name: np.a...

[View in documentation](residue_constants.py_docs.md)

### `atom_type`

Occurrences: 4

Context: ... "NZ",     "OXT", ] atom_order: dict[str, int] = {atom_type: i for i, atom_type in enumerate(atom_types)} ato...

[View in documentation](residue_constants.py_docs.md)

### `atom_type_num`

Occurrences: 4

Context: ...ype: i for i, atom_type in enumerate(atom_types)} atom_type_num = len(atom_types)  # := 37.  # A compact atom enc...

[View in documentation](residue_constants.py_docs.md)

### `atom_types`

Occurrences: 4

Context: ...data size for every residue (e.g. a numpy array). atom_types: list[str] = [     "N",     "CA",     "C",     "C...

[View in documentation](residue_constants.py_docs.md)

### `axis_end_atom_name`

Occurrences: 2

Context: ...hi_angles_mask[restype][chi_idx]:                 axis_end_atom_name = chi_angles_atoms[resname][chi_idx][2]          ...

[View in documentation](residue_constants.py_docs.md)

### `axis_end_atom_position`

Occurrences: 3

Context: ...angles_atoms[resname][chi_idx][2]                 axis_end_atom_position = atom_positions[axis_end_atom_name]             ...

[View in documentation](residue_constants.py_docs.md)

### `base_atom_names`

Occurrences: 2

Context: ...      if chi_angles_mask[restype][0]:             base_atom_names = chi_angles_atoms[resname][0]             base_a...

[View in documentation](residue_constants.py_docs.md)

### `base_atom_positions`

Occurrences: 6

Context: ..._names = chi_angles_atoms[resname][0]             base_atom_positions = [atom_positions[name] for name in base_atom_nam...

[View in documentation](residue_constants.py_docs.md)

### `between_res_bond_length_c_n`

Occurrences: 1

Context: ...irst element) and for Proline # (second element). between_res_bond_length_c_n: tuple[float, float] = (1.329, 1.341) between_res...

[View in documentation](residue_constants.py_docs.md)

### `between_res_bond_length_stddev_c_n`

Occurrences: 1

Context: ..._length_c_n: tuple[float, float] = (1.329, 1.341) between_res_bond_length_stddev_c_n: tuple[float, float] = (0.014, 0.016)  # Between-...

[View in documentation](residue_constants.py_docs.md)

### `between_res_cos_angles_c_n_ca`

Occurrences: 1

Context: ...] = (0.014, 0.016)  # Between-residue cos_angles. between_res_cos_angles_c_n_ca: tuple[float, float] = (-0.5203, 0.0353)  # degre...

[View in documentation](residue_constants.py_docs.md)

### `between_res_cos_angles_ca_c_n`

Occurrences: 1

Context: ... = (-0.5203, 0.0353)  # degrees: 121.352 +- 2.315 between_res_cos_angles_ca_c_n: tuple[float, float] = (-0.4473, 0.0311)  # degre...

[View in documentation](residue_constants.py_docs.md)

### `bond_angles`

Occurrences: 2

Context: ...onds: dict[str, list[Bond]] = {}     for resname, bond_angles in residue_bond_angles.items():         # Create ...

[View in documentation](residue_constants.py_docs.md)

### `bond_cache`

Occurrences: 4

Context: ...eate a fast lookup dict for bond lengths.         bond_cache: dict[str, Bond] = {}         for b in residue_bo...

[View in documentation](residue_constants.py_docs.md)

### `bond_length`

Occurrences: 2

Context: ... == "-":             break         bond, resname, bond_length, stddev = line.split()         atom1, atom2 = bon...

[View in documentation](residue_constants.py_docs.md)

### `bond_length_tolerance_factor`

Occurrences: 3

Context: ...s_bounds(     overlap_tolerance: float = 1.5,     bond_length_tolerance_factor: int = 15, ) -> dict[str, np.ndarray]:     """com...

[View in documentation](residue_constants.py_docs.md)

### `ca_ca`

Occurrences: 1

Context: ...CA to next CA [trans configuration: omega = 180]. ca_ca = 3.80209737096  # Format: The list for each AA t...

[View in documentation](residue_constants.py_docs.md)

### `chi1`

Occurrences: 5

Context: ...096  # Format: The list for each AA type contains chi1, chi2, chi3, chi4 in # this order (or a relevant ...

[View in documentation](residue_constants.py_docs.md)

### `chi_angle_atom`

Occurrences: 3

Context: ... rotation for each chi-angle in each residue. def chi_angle_atom(atom_index: int) -> np.ndarray:     """Define chi...

[View in documentation](residue_constants.py_docs.md)

### `chi_angle_atoms_for_res`

Occurrences: 2

Context: ...]]] = collections.defaultdict(list) for res_name, chi_angle_atoms_for_res in chi_angles_atoms.items():     for chi_group_i,...

[View in documentation](residue_constants.py_docs.md)

### `chi_angles_atom_indices`

Occurrences: 1

Context: ...ure_with_atom_order(chi_angles_atom_indices_list) chi_angles_atom_indices = np.array(     [chi_atoms + ([[0, 0, 0, 0]] * (4...

[View in documentation](residue_constants.py_docs.md)

### `chi_angles_atom_indices_list`

Occurrences: 3

Context: ...angles_atoms but using indices rather than names. chi_angles_atom_indices_list: list[list[list[str]]] = [chi_angles_atoms[restyp...

[View in documentation](residue_constants.py_docs.md)

### `chi_angles_atom_indices_ours`

Occurrences: 1

Context: ..._angles_atoms[restype_1to3[r]] for r in restypes] chi_angles_atom_indices_ours: list = map_structure_with_atom_order(chi_angles_...

[View in documentation](residue_constants.py_docs.md)

### `chi_angles_atoms`

Occurrences: 8

Context: ... # chi angles so their chi angle lists are empty. chi_angles_atoms: dict[str, list[list[str]]] = {     "ALA": [],   ...

[View in documentation](residue_constants.py_docs.md)

### `chi_angles_index`

Occurrences: 3

Context: ... rigid groups via one-hot representations."""     chi_angles_index = {}     one_hots = []      for k, v in chi_angle...

[View in documentation](residue_constants.py_docs.md)

### `chi_angles_mask`

Occurrences: 3

Context: ...e. The order is as per restype_order (see below). chi_angles_mask: list[list[float]] = [     [0.0, 0.0, 0.0, 0.0], ...

[View in documentation](residue_constants.py_docs.md)

### `chi_atoms`

Occurrences: 3

Context: ...es_list) chi_angles_atom_indices = np.array(     [chi_atoms + ([[0, 0, 0, 0]] * (4 - len(chi_atoms))) for chi...

[View in documentation](residue_constants.py_docs.md)

### `chi_group`

Occurrences: 2

Context: ...in chi_angles_atoms.items():     for chi_group_i, chi_group in enumerate(chi_angle_atoms_for_res):         fo...

[View in documentation](residue_constants.py_docs.md)

### `chi_group_i`

Occurrences: 2

Context: ...toms_for_res in chi_angles_atoms.items():     for chi_group_i, chi_group in enumerate(chi_angle_atoms_for_res):...

[View in documentation](residue_constants.py_docs.md)

### `chi_groups_for_atom`

Occurrences: 4

Context: ...i group index # and atom index within that group. chi_groups_for_atom: dict[tuple[str, str], list[tuple[int, int]]] = c...

[View in documentation](residue_constants.py_docs.md)

### `chi_idx`

Occurrences: 4

Context: ...,0,0) of the         # previous frame         for chi_idx in range(1, 4):             if chi_angles_mask[re...

[View in documentation](residue_constants.py_docs.md)

### `chi_pi_periodic`

Occurrences: 1

Context: ...multiple # of pi without affecting the structure. chi_pi_periodic: list[list[float]] = [     [0.0, 0.0, 0.0, 0.0], ...

[View in documentation](residue_constants.py_docs.md)

### `collections`

Occurrences: 5

Context: ...ense.  """Constants used in AlphaFold."""  import collections import copy import functools from collections.abc...

[View in documentation](residue_constants.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ort collections import copy import functools from collections.abc import Mapping, Sequence from importlib import re...

[View in documentation](residue_constants.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #      http://www.apache.org/...

[View in documentation](residue_constants.py_docs.md)

### `cos_angles`

Occurrences: 1

Context: ...float, float] = (0.014, 0.016)  # Between-residue cos_angles. between_res_cos_angles_c_n_ca: tuple[float, floa...

[View in documentation](residue_constants.py_docs.md)

### `dl_dgamma`

Occurrences: 2

Context: ....             dl_outer = 0.5 / length             dl_dgamma = (2 * bond1.length * bond2.length * np.sin(gamma...

[View in documentation](residue_constants.py_docs.md)

### `dl_outer`

Occurrences: 4

Context: ...rtainty assuming uncorrelated errors.             dl_outer = 0.5 / length             dl_dgamma = (2 * bond1...

[View in documentation](residue_constants.py_docs.md)

### `ex_normalized`

Occurrences: 5

Context: ...m two axes and transl."""     # Normalize ex.     ex_normalized = ex / np.linalg.norm(ex)      # make ey perpendi...

[View in documentation](residue_constants.py_docs.md)

### `ey_normalized`

Occurrences: 5

Context: ...g.norm(ex)      # make ey perpendicular to ex     ey_normalized = ey - np.dot(ey, ex_normalized) * ex_normalized ...

[View in documentation](residue_constants.py_docs.md)

### `first_call`

Occurrences: 3

Context: ... def map_structure_with_atom_order(in_list: list, first_call: bool = True) -> list:     # Maps strings in a ne...

[View in documentation](residue_constants.py_docs.md)

### `functools`

Occurrences: 2

Context: ...haFold."""  import collections import copy import functools from collections.abc import Mapping, Sequence fro...

[View in documentation](residue_constants.py_docs.md)

### `group_idx`

Occurrences: 4

Context: ...th a positive y-coordinate). # format: [atomname, group_idx, rel_position] rigid_group_atom_positions: dict[s...

[View in documentation](residue_constants.py_docs.md)

### `importlib`

Occurrences: 1

Context: ...rom collections.abc import Mapping, Sequence from importlib import resources  import numpy as np   # Internal...

[View in documentation](residue_constants.py_docs.md)

### `in_list`

Occurrences: 11

Context: ... "stddev"], )   def map_structure_with_atom_order(in_list: list, first_call: bool = True) -> list:     # Ma...

[View in documentation](residue_constants.py_docs.md)

### `lines_iter`

Occurrences: 6

Context: ...old.resources", "stereo_chemical_props.txt")      lines_iter = iter(stereo_chemical_props.splitlines())     # ...

[View in documentation](residue_constants.py_docs.md)

### `load_stereo_chemical_props`

Occurrences: 2

Context: ...ists!")     return in_list   @functools.cache def load_stereo_chemical_props() -> tuple[     Mapping[str, list[Bond]],     Map...

[View in documentation](residue_constants.py_docs.md)

### `lower_bound`

Occurrences: 1

Context: ..._idx, atom1_idx] = b.stddev     return {         "lower_bound": restype_atom14_bond_lower_bound,  # shape (21,1...

[View in documentation](residue_constants.py_docs.md)

### `make_atom14_dists_bounds`

Occurrences: 1

Context: ...:, :] = mat   _make_rigid_group_constants()   def make_atom14_dists_bounds(     overlap_tolerance: float = 1.5,     bond_len...

[View in documentation](residue_constants.py_docs.md)

### `make_bond_key`

Occurrences: 4

Context: ...   )     residue_bond_angles["UNK"] = []      def make_bond_key(atom1_name: str, atom2_name: str) -> str:        ...

[View in documentation](residue_constants.py_docs.md)

### `map_structure_with_atom_order`

Occurrences: 3

Context: ...me", "atom3name", "angle_rad", "stddev"], )   def map_structure_with_atom_order(in_list: list, first_call: bool = True) -> list: ...

[View in documentation](residue_constants.py_docs.md)

### `map_unknown_to_x`

Occurrences: 3

Context: ...onehot(sequence: str, mapping: Mapping[str, int], map_unknown_to_x: bool = False) -> np.ndarray:     """Maps the giv...

[View in documentation](residue_constants.py_docs.md)

### `num_atom_types`

Occurrences: 1

Context: ...k() -> np.ndarray:     """Returns [num_res_types, num_atom_types] mask array."""     # +1 to account for unknown (...

[View in documentation](residue_constants.py_docs.md)

### `num_entries`

Occurrences: 3

Context: ... num_unique_aas - 1 without any gaps.     """     num_entries = max(mapping.values()) + 1      if sorted(set(ma...

[View in documentation](residue_constants.py_docs.md)

### `num_res_types`

Occurrences: 1

Context: ...andard_atom_mask() -> np.ndarray:     """Returns [num_res_types, num_atom_types] mask array."""     # +1 to accou...

[View in documentation](residue_constants.py_docs.md)

### `num_unique_aas`

Occurrences: 3

Context: ...  Returns:       A numpy array of shape (seq_len, num_unique_aas) with one-hot encoding of the sequence.      Rais...

[View in documentation](residue_constants.py_docs.md)

### `numpy`

Occurrences: 3

Context: ... Sequence from importlib import resources  import numpy as np   # Internal import (35fd).   # Distance fr...

[View in documentation](residue_constants.py_docs.md)

### `one_hot`

Occurrences: 6

Context: ... restypes:         res3 = restype_1to3[r]         one_hot = np.eye(atom_type_num)[chi_angles_index[res3]]  ...

[View in documentation](residue_constants.py_docs.md)

### `one_hot_arr`

Occurrences: 3

Context: ...        % sorted(mapping.values())         )      one_hot_arr = np.zeros((len(sequence), num_entries), dtype=np...

[View in documentation](residue_constants.py_docs.md)

### `one_hots`

Occurrences: 4

Context: ...representations."""     chi_angles_index = {}     one_hots = []      for k, v in chi_angles_atoms.items():  ...

[View in documentation](residue_constants.py_docs.md)

### `overlap_tolerance`

Occurrences: 2

Context: ...p_constants()   def make_atom14_dists_bounds(     overlap_tolerance: float = 1.5,     bond_length_tolerance_factor: i...

[View in documentation](residue_constants.py_docs.md)

### `read_text`

Occurrences: 1

Context: ...etup script     stereo_chemical_props = resources.read_text("openfold.resources", "stereo_chemical_props.txt"...

[View in documentation](residue_constants.py_docs.md)

### `rel_position`

Occurrences: 1

Context: ...ve y-coordinate). # format: [atomname, group_idx, rel_position] rigid_group_atom_positions: dict[str, list[tuple...

[View in documentation](residue_constants.py_docs.md)

### `res_idx`

Occurrences: 5

Context: ...s in residue_atom_renaming_swaps.items():         res_idx = restype_order[restype_3to1[res]]         for at...

[View in documentation](residue_constants.py_docs.md)

### `res_name`

Occurrences: 3

Context: ... chi_angles_atom_indices_list] )  # Mapping from (res_name, atom_name) pairs to the atom's chi group index #...

[View in documentation](residue_constants.py_docs.md)

### `residue_atom_renaming_swaps`

Occurrences: 2

Context: ...ms and their neighbours) # TODO: ^ interpret this residue_atom_renaming_swaps: dict[str, dict[str, str]] = {     "ASP": {"OD1":...

[View in documentation](residue_constants.py_docs.md)

### `residue_atoms`

Occurrences: 2

Context: ...ydrogen) for each AA type. PDB naming convention. residue_atoms: dict[str, list[str]] = {     "ALA": ["C", "CA", ...

[View in documentation](residue_constants.py_docs.md)

### `residue_bond_angles`

Occurrences: 8

Context: ...t that maps resname -->       list of Bond tuples residue_bond_angles: dict that maps resname --> list of BondAngle tup...

[View in documentation](residue_constants.py_docs.md)

### `residue_bonds`

Occurrences: 10

Context: ...le ("residue_virtual_bonds").      Returns:       residue_bonds: dict that maps resname --> list of Bond tuples r...

[View in documentation](residue_constants.py_docs.md)

### `residue_virtual_bonds`

Occurrences: 8

Context: ...length of the opposite     edge of the triangle ("residue_virtual_bonds").      Returns:       residue_bonds: dict that m...

[View in documentation](residue_constants.py_docs.md)

### `resname_to_idx`

Occurrences: 1

Context: ...estype_1to3[r] for r in restypes] + [unk_restype] resname_to_idx: dict[str, int] = {resname: i for i, resname in e...

[View in documentation](residue_constants.py_docs.md)

### `resources`

Occurrences: 3

Context: ...bc import Mapping, Sequence from importlib import resources  import numpy as np   # Internal import (35fd).  ...

[View in documentation](residue_constants.py_docs.md)

### `restype_letter`

Occurrences: 8

Context: ... atom_type_num], dtype=np.int32)     for restype, restype_letter in enumerate(restypes):         restype_name = re...

[View in documentation](residue_constants.py_docs.md)

### `restype_name`

Occurrences: 2

Context: ...e, restype_letter in enumerate(restypes):         restype_name = restype_1to3[restype_letter]         atom_names...

[View in documentation](residue_constants.py_docs.md)

### `restype_num`

Occurrences: 3

Context: ...restype: i for i, restype in enumerate(restypes)} restype_num = len(restypes)  # := 20. unk_restype_index = res...

[View in documentation](residue_constants.py_docs.md)

### `restype_order`

Occurrences: 3

Context: ...mask # them for each AA type. The order is as per restype_order (see below). chi_angles_mask: list[list[float]] =...

[View in documentation](residue_constants.py_docs.md)

### `restype_order_with_x`

Occurrences: 1

Context: ...s.  restypes_with_x: list[str] = restypes + ["X"] restype_order_with_x: dict[str, int] = {restype: i for i, restype in e...

[View in documentation](residue_constants.py_docs.md)

### `restype_rigid_group_default_frame`

Occurrences: 7

Context: ...sitions = np.zeros([21, 14, 3], dtype=np.float32) restype_rigid_group_default_frame = np.zeros([21, 8, 4, 4], dtype=np.float32)   def...

[View in documentation](residue_constants.py_docs.md)

### `restypes_with_x`

Occurrences: 3

Context: ...ype_num  # Catch-all index for unknown restypes.  restypes_with_x: list[str] = restypes + ["X"] restype_order_with_...

[View in documentation](residue_constants.py_docs.md)

### `restypes_with_x_and_gap`

Occurrences: 3

Context: ...    20: "X",  # Includes J and O.     21: "-", }  restypes_with_x_and_gap: list[str] = restypes + ["X", "-"] MAP_HHBLITS_AA...

[View in documentation](residue_constants.py_docs.md)

### `rigid_group_atom_positions`

Occurrences: 3

Context: ...e). # format: [atomname, group_idx, rel_position] rigid_group_atom_positions: dict[str, list[tuple[str, int, tuple[float, floa...

[View in documentation](residue_constants.py_docs.md)

### `rigid_group_idx`

Occurrences: 1

Context: ...   # create an array with (restype, atomtype) --> rigid_group_idx # and an array with (restype, atomtype, coord) fo...

[View in documentation](residue_constants.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...rror.      Returns:       A numpy array of shape (seq_len, num_unique_aas) with one-hot encoding of the seq...

[View in documentation](residue_constants.py_docs.md)

### `sequence_to_onehot`

Occurrences: 1

Context: ...r i, restype in enumerate(restypes_with_x)}   def sequence_to_onehot(sequence: str, mapping: Mapping[str, int], map_un...

[View in documentation](residue_constants.py_docs.md)

### `stddev_degree`

Occurrences: 2

Context: ...       break         bond, resname, angle_degree, stddev_degree = line.split()         atom1, atom2, atom3 = bond...

[View in documentation](residue_constants.py_docs.md)

### `stereo_chemical_props`

Occurrences: 4

Context: ...    Mapping[str, list[BondAngle]], ]:     """Load stereo_chemical_props.txt into a nice structure.      Load literature v...

[View in documentation](residue_constants.py_docs.md)

### `unk_restype`

Occurrences: 2

Context: ...# Define a restype name for all unknown residues. unk_restype = "UNK"  resnames: list[str] = [restype_1to3[r] f...

[View in documentation](residue_constants.py_docs.md)

### `unk_restype_index`

Occurrences: 1

Context: ...(restypes)} restype_num = len(restypes)  # := 20. unk_restype_index = restype_num  # Catch-all index for unknown rest...

[View in documentation](residue_constants.py_docs.md)

### `upper_bound`

Occurrences: 1

Context: ...14_bond_lower_bound,  # shape (21,14,14)         "upper_bound": restype_atom14_bond_upper_bound,  # shape (21,1...

[View in documentation](residue_constants.py_docs.md)

### `van_der_waals_radius`

Occurrences: 3

Context: ...s radii [Angstroem] of the atoms (from Wikipedia) van_der_waals_radius: dict[str, float] = {     "C": 1.7,     "N": 1.55...

[View in documentation](residue_constants.py_docs.md)

