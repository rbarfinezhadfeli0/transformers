# Keywords: protein.py

**File**: `src/transformers/models/esm/openfold_utils/protein.py`
**Keywords extracted**: 66

---

## Keyword Index

### `AlQuraishi`

Occurrences: 1

Context: ...# Copyright 2021 AlQuraishi Laboratory # Copyright 2021 DeepMind Technologies...

[View in documentation](protein.py_docs.md)

### `DeepMind`

Occurrences: 1

Context: ...right 2021 AlQuraishi Laboratory # Copyright 2021 DeepMind Technologies Limited # # Licensed under the Apach...

[View in documentation](protein.py_docs.md)

### `FeatureDict`

Occurrences: 2

Context: ...rt numpy as np  from . import residue_constants   FeatureDict = Mapping[str, np.ndarray] ModelOutput = Mapping[...

[View in documentation](protein.py_docs.md)

### `Iterator`

Occurrences: 2

Context: ...port re import string from collections.abc import Iterator, Mapping, Sequence from typing import Any, Option...

[View in documentation](protein.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...onstants   FeatureDict = Mapping[str, np.ndarray] ModelOutput = Mapping[str, Any]  # Is a nested dict. PICO_TO_...

[View in documentation](protein.py_docs.md)

### `Protein`

Occurrences: 15

Context: ...missions and # limitations under the License.  """Protein data type."""  import dataclasses import re impor...

[View in documentation](protein.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...e > residue_constants.restype_num):         raise ValueError("Invalid aatypes.")      headers = get_pdb_header...

[View in documentation](protein.py_docs.md)

### `add_pdb_headers`

Occurrences: 1

Context: ... '.join(parents)}")      return pdb_headers   def add_pdb_headers(prot: Protein, pdb_str: str) -> str:     """Add p...

[View in documentation](protein.py_docs.md)

### `alt_loc`

Occurrences: 2

Context: ...(atom_name) == 4 else f" {atom_name}"             alt_loc = ""             insertion_code = ""             ...

[View in documentation](protein.py_docs.md)

### `ascii_uppercase`

Occurrences: 1

Context: ...     prev_chain_index = 0     chain_tags = string.ascii_uppercase     chain_tag = None     # Add all atom sites.   ...

[View in documentation](protein.py_docs.md)

### `atom_index`

Occurrences: 5

Context: ...ines.extend(headers)      n = aatype.shape[0]     atom_index = 1     prev_chain_index = 0     chain_tags = str...

[View in documentation](protein.py_docs.md)

### `atom_line`

Occurrences: 2

Context: ...nar format, every space matters here!             atom_line = (                 f"{record_type:<6}{atom_index...

[View in documentation](protein.py_docs.md)

### `atom_mask`

Occurrences: 12

Context: ...if not. This should be used for loss masking.     atom_mask: np.ndarray  # [num_res, num_atom_type]      # Re...

[View in documentation](protein.py_docs.md)

### `atom_name`

Occurrences: 5

Context: ...     res_name_3 = res_1to3(aatype[i])         for atom_name, pos, mask, b_factor in zip(atom_types, atom_posi...

[View in documentation](protein.py_docs.md)

### `atom_order`

Occurrences: 2

Context: ...              atom_positions[:, residue_constants.atom_order[atom], :] = np.transpose(tertiary_np[:, i::3])   ...

[View in documentation](protein.py_docs.md)

### `atom_positions`

Occurrences: 11

Context: ...om_types, i.e. the first three are N, CA, CB.     atom_positions: np.ndarray  # [num_res, num_atom_type, 3]      #...

[View in documentation](protein.py_docs.md)

### `atom_type_num`

Occurrences: 2

Context: ...p.zeros((len(tertiary[0]) // 3, residue_constants.atom_type_num, 3)).astype(np.float32)             for i, atom i...

[View in documentation](protein.py_docs.md)

### `atom_types`

Occurrences: 4

Context: ... atom types correspond to     # residue_constants.atom_types, i.e. the first three are N, CA, CB.     atom_pos...

[View in documentation](protein.py_docs.md)

### `b_factor`

Occurrences: 2

Context: ...1to3(aatype[i])         for atom_name, pos, mask, b_factor in zip(atom_types, atom_positions[i], atom_mask[i...

[View in documentation](protein.py_docs.md)

### `b_factors`

Occurrences: 10

Context: ...sidue from its ground truth mean     # value.     b_factors: np.ndarray  # [num_res, num_atom_type]      # Ch...

[View in documentation](protein.py_docs.md)

### `chain_counter`

Occurrences: 4

Context: ...pend(make_parent_line(parents_per_chain[0]))      chain_counter = 0     for i, l in enumerate(lines):         if ...

[View in documentation](protein.py_docs.md)

### `chain_end`

Occurrences: 2

Context: ...inate:             # Close the chain.             chain_end = "TER"             chain_termination_line = (   ...

[View in documentation](protein.py_docs.md)

### `chain_id`

Occurrences: 2

Context: ...=None,     )   def get_pdb_headers(prot: Protein, chain_id: int = 0) -> list[str]:     pdb_headers: list[str...

[View in documentation](protein.py_docs.md)

### `chain_idx`

Occurrences: 2

Context: ...[str(i)].append(p)              max_idx = max(int(chain_idx) for chain_idx in parent_dict)             for i ...

[View in documentation](protein.py_docs.md)

### `chain_index`

Occurrences: 12

Context: ...  # Chain indices for multi-chain predictions     chain_index: Optional[np.ndarray] = None      # Optional rema...

[View in documentation](protein.py_docs.md)

### `chain_parents`

Occurrences: 5

Context: ...     for i in range(max_idx + 1):                 chain_parents = parent_dict.get(str(i), ["N/A"])               ...

[View in documentation](protein.py_docs.md)

### `chain_tag`

Occurrences: 5

Context: ...x = 0     chain_tags = string.ascii_uppercase     chain_tag = None     # Add all atom sites.     for i in ran...

[View in documentation](protein.py_docs.md)

### `chain_tags`

Occurrences: 2

Context: ...]     atom_index = 1     prev_chain_index = 0     chain_tags = string.ascii_uppercase     chain_tag = None    ...

[View in documentation](protein.py_docs.md)

### `chain_termination_line`

Occurrences: 2

Context: ... chain.             chain_end = "TER"             chain_termination_line = (                 f"{chain_end:<6}{atom_index:>...

[View in documentation](protein.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...  import dataclasses import re import string from collections.abc import Iterator, Mapping, Sequence from typing im...

[View in documentation](protein.py_docs.md)

### `dataclasses`

Occurrences: 2

Context: ...er the License.  """Protein data type."""  import dataclasses import re import string from collections.abc impo...

[View in documentation](protein.py_docs.md)

### `final_atom_mask`

Occurrences: 2

Context: ...final_atom_positions"],         atom_mask=result["final_atom_mask"],         residue_index=features["residue_index"...

[View in documentation](protein.py_docs.md)

### `final_atom_positions`

Occurrences: 1

Context: ...eatures["aatype"],         atom_positions=result["final_atom_positions"],         atom_mask=result["final_atom_mask"],  ...

[View in documentation](protein.py_docs.md)

### `from_prediction`

Occurrences: 1

Context: ...e_constants.STANDARD_ATOM_MASK[prot.aatype]   def from_prediction(     features: FeatureDict,     result: ModelOutp...

[View in documentation](protein.py_docs.md)

### `from_proteinnet_string`

Occurrences: 1

Context: ...chain_index: Optional[Sequence[int]] = None   def from_proteinnet_string(proteinnet_str: str) -> Protein:     tag_re = r"(...

[View in documentation](protein.py_docs.md)

### `get_pdb_headers`

Occurrences: 3

Context: ...len(aatype)),         b_factors=None,     )   def get_pdb_headers(prot: Protein, chain_id: int = 0) -> list[str]:  ...

[View in documentation](protein.py_docs.md)

### `ideal_atom_mask`

Occurrences: 1

Context: ....append("")     return "\n".join(pdb_lines)   def ideal_atom_mask(prot: Protein) -> np.ndarray:     """Computes an ...

[View in documentation](protein.py_docs.md)

### `insertion_code`

Occurrences: 2

Context: ...{atom_name}"             alt_loc = ""             insertion_code = ""             occupancy = 1.00             ele...

[View in documentation](protein.py_docs.md)

### `make_parent_line`

Occurrences: 3

Context: ...e:         parents_per_chain = [["N/A"]]      def make_parent_line(p: Sequence[str]) -> str:         return f"PARENT...

[View in documentation](protein.py_docs.md)

### `max_idx`

Occurrences: 2

Context: ...       parent_dict[str(i)].append(p)              max_idx = max(int(chain_idx) for chain_idx in parent_dict...

[View in documentation](protein.py_docs.md)

### `num_atom_type`

Occurrences: 3

Context: ..., CB.     atom_positions: np.ndarray  # [num_res, num_atom_type, 3]      # Amino-acid type for each residue repre...

[View in documentation](protein.py_docs.md)

### `num_res`

Occurrences: 5

Context: ...are N, CA, CB.     atom_positions: np.ndarray  # [num_res, num_atom_type, 3]      # Amino-acid type for eac...

[View in documentation](protein.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...Sequence from typing import Any, Optional  import numpy as np  from . import residue_constants   FeatureD...

[View in documentation](protein.py_docs.md)

### `out_pdb_lines`

Occurrences: 6

Context: ...eful during multi-chain     recycling     """     out_pdb_lines: list[str] = []     lines = pdb_str.split("\n")  ...

[View in documentation](protein.py_docs.md)

### `parent_dict`

Occurrences: 5

Context: ...prot.parents_chain_index is not None:             parent_dict: dict[str, list[str]] = {}             for p, i i...

[View in documentation](protein.py_docs.md)

### `parents_chain_index`

Occurrences: 10

Context: ...one      # Chain corresponding to each parent     parents_chain_index: Optional[Sequence[int]] = None   def from_protei...

[View in documentation](protein.py_docs.md)

### `parents_per_chain`

Occurrences: 8

Context: ...    out_pdb_lines.append(f"REMARK {remark}")      parents_per_chain: list[list[str]]     if prot.parents is not None ...

[View in documentation](protein.py_docs.md)

### `pdb_headers`

Occurrences: 4

Context: ...ot: Protein, chain_id: int = 0) -> list[str]:     pdb_headers: list[str] = []      remark = prot.remark     if ...

[View in documentation](protein.py_docs.md)

### `pdb_lines`

Occurrences: 8

Context: ...   atom_types = residue_constants.atom_types      pdb_lines: list[str] = []      atom_mask = prot.atom_mask  ...

[View in documentation](protein.py_docs.md)

### `pdb_str`

Occurrences: 2

Context: ... pdb_headers   def add_pdb_headers(prot: Protein, pdb_str: str) -> str:     """Add pdb headers to an existi...

[View in documentation](protein.py_docs.md)

### `prev_chain_index`

Occurrences: 4

Context: ...)      n = aatype.shape[0]     atom_index = 1     prev_chain_index = 0     chain_tags = string.ascii_uppercase     c...

[View in documentation](protein.py_docs.md)

### `proteinnet_str`

Occurrences: 2

Context: ...equence[int]] = None   def from_proteinnet_string(proteinnet_str: str) -> Protein:     tag_re = r"(\[[A-Z]+\]\n)" ...

[View in documentation](protein.py_docs.md)

### `record_type`

Occurrences: 2

Context: ...mask < 0.5:                 continue              record_type = "ATOM"             name = atom_name if len(atom...

[View in documentation](protein.py_docs.md)

### `res_1to3`

Occurrences: 3

Context: ...pes = residue_constants.restypes + ["X"]      def res_1to3(r: int) -> str:         return residue_constants....

[View in documentation](protein.py_docs.md)

### `res_symbol`

Occurrences: 2

Context: ...             [residue_constants.restype_order.get(res_symbol, residue_constants.restype_num) for res_symbol in...

[View in documentation](protein.py_docs.md)

### `residue_constants`

Occurrences: 14

Context: ... Any, Optional  import numpy as np  from . import residue_constants   FeatureDict = Mapping[str, np.ndarray] ModelOut...

[View in documentation](protein.py_docs.md)

### `residue_index`

Occurrences: 8

Context: ...t is not necessarily continuous or 0-indexed.     residue_index: np.ndarray  # [num_res]      # B-factors, or tem...

[View in documentation](protein.py_docs.md)

### `restype_num`

Occurrences: 2

Context: ...s.restype_order.get(res_symbol, residue_constants.restype_num) for res_symbol in seq]             )         eli...

[View in documentation](protein.py_docs.md)

### `restype_order`

Occurrences: 1

Context: ...pe = np.array(                 [residue_constants.restype_order.get(res_symbol, residue_constants.restype_num) fo...

[View in documentation](protein.py_docs.md)

### `should_terminate`

Occurrences: 3

Context: ...d(atom_line)             atom_index += 1          should_terminate = i == n - 1         if chain_index is not None: ...

[View in documentation](protein.py_docs.md)

### `string`

Occurrences: 5

Context: ...ata type."""  import dataclasses import re import string from collections.abc import Iterator, Mapping, Se...

[View in documentation](protein.py_docs.md)

### `tag_re`

Occurrences: 2

Context: ...innet_string(proteinnet_str: str) -> Protein:     tag_re = r"(\[[A-Z]+\]\n)"     tags: list[str] = [tag.st...

[View in documentation](protein.py_docs.md)

### `tertiary_np`

Occurrences: 2

Context: ...list(map(float, g[1][axis].split())))             tertiary_np = np.array(tertiary)             atom_positions =...

[View in documentation](protein.py_docs.md)

### `to_pdb`

Occurrences: 1

Context: ...ents))      return "\n".join(out_pdb_lines)   def to_pdb(prot: Protein) -> str:     """Converts a `Protein...

[View in documentation](protein.py_docs.md)

### `typing`

Occurrences: 1

Context: ...tions.abc import Iterator, Mapping, Sequence from typing import Any, Optional  import numpy as np  from . ...

[View in documentation](protein.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...actors=b_factors if b_factors is not None else np.zeros_like(result["final_atom_mask"]),         chain_index=c...

[View in documentation](protein.py_docs.md)

