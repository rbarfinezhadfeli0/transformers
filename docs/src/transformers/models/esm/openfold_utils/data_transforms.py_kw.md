# Keywords: data_transforms.py

**File**: `src/transformers/models/esm/openfold_utils/data_transforms.py`
**Keywords extracted**: 21

---

## Keyword Index

### `AlQuraishi`

Occurrences: 1

Context: ...# Copyright 2021 AlQuraishi Laboratory # Copyright 2021 DeepMind Technologies...

[View in documentation](data_transforms.py_docs.md)

### `DeepMind`

Occurrences: 1

Context: ...right 2021 AlQuraishi Laboratory # Copyright 2021 DeepMind Technologies Limited # # Licensed under the Apach...

[View in documentation](data_transforms.py_docs.md)

### `atom_name`

Occurrences: 2

Context: ...ames = rc.residue_atoms[restype_name]         for atom_name in atom_names:             atom_type = rc.atom_or...

[View in documentation](data_transforms.py_docs.md)

### `atom_names`

Occurrences: 6

Context: ...ask_list = []      for rt in rc.restypes:         atom_names = rc.restype_name_to_atom14_names[rc.restype_1to3...

[View in documentation](data_transforms.py_docs.md)

### `atom_order`

Occurrences: 2

Context: ...        restype_atom14_to_atom37_list.append([(rc.atom_order[name] if name else 0) for name in atom_names])   ...

[View in documentation](data_transforms.py_docs.md)

### `atom_type`

Occurrences: 2

Context: ...         for atom_name in atom_names:             atom_type = rc.atom_order[atom_name]             restype_at...

[View in documentation](data_transforms.py_docs.md)

### `atom_types`

Occurrences: 1

Context: ...[(atom_name_to_idx14.get(name, 0)) for name in rc.atom_types])          restype_atom14_mask_list.append([(1.0 ...

[View in documentation](data_transforms.py_docs.md)

### `make_atom14_masks`

Occurrences: 2

Context: ...nsor_utils import tensor_tree_map, tree_map   def make_atom14_masks(protein: dict[str, torch.Tensor]) -> dict[str, to...

[View in documentation](data_transforms.py_docs.md)

### `make_atom14_masks_np`

Occurrences: 1

Context: ..."] = residx_atom37_mask      return protein   def make_atom14_masks_np(batch: dict[str, torch.Tensor]) -> dict[str, np.n...

[View in documentation](data_transforms.py_docs.md)

### `num_res`

Occurrences: 1

Context: ...om14) --> atom37, i.e. an array     # with shape (num_res, 14) containing the atom37 indices for this prote...

[View in documentation](data_transforms.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ons and # limitations under the License.   import numpy as np import torch  from . import residue_constan...

[View in documentation](data_transforms.py_docs.md)

### `protein_aatype`

Occurrences: 5

Context: ...       device=protein["aatype"].device,     )     protein_aatype = protein["aatype"].to(torch.long)      # create ...

[View in documentation](data_transforms.py_docs.md)

### `residue_atoms`

Occurrences: 1

Context: ...type_1to3[restype_letter]         atom_names = rc.residue_atoms[restype_name]         for atom_name in atom_names...

[View in documentation](data_transforms.py_docs.md)

### `residue_constants`

Occurrences: 1

Context: ...   import numpy as np import torch  from . import residue_constants as rc from .tensor_utils import tensor_tree_map, ...

[View in documentation](data_transforms.py_docs.md)

### `restype_letter`

Occurrences: 2

Context: ...device=protein["aatype"].device)     for restype, restype_letter in enumerate(rc.restypes):         restype_name =...

[View in documentation](data_transforms.py_docs.md)

### `restype_name`

Occurrences: 2

Context: ...restype_letter in enumerate(rc.restypes):         restype_name = rc.restype_1to3[restype_letter]         atom_na...

[View in documentation](data_transforms.py_docs.md)

### `tensor_tree_map`

Occurrences: 2

Context: ...residue_constants as rc from .tensor_utils import tensor_tree_map, tree_map   def make_atom14_masks(protein: dict[s...

[View in documentation](data_transforms.py_docs.md)

### `tensor_utils`

Occurrences: 1

Context: ...orch  from . import residue_constants as rc from .tensor_utils import tensor_tree_map, tree_map   def make_atom1...

[View in documentation](data_transforms.py_docs.md)

### `torch`

Occurrences: 14

Context: ...ns under the License.   import numpy as np import torch  from . import residue_constants as rc from .tens...

[View in documentation](data_transforms.py_docs.md)

### `tree_map`

Occurrences: 2

Context: ... as rc from .tensor_utils import tensor_tree_map, tree_map   def make_atom14_masks(protein: dict[str, torch....

[View in documentation](data_transforms.py_docs.md)

