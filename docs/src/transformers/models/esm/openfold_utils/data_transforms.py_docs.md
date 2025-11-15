# Documentation for `src/transformers/models/esm/openfold_utils/data_transforms.py`

## File Metadata

- **Full Path**: `src/transformers/models/esm/openfold_utils/data_transforms.py`
- **File Size**: 3,688 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# Copyright 2021 AlQuraishi Laboratory
# Copyright 2021 DeepMind Technologies Limited
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.


import numpy as np
import torch

from . import residue_constants as rc
from .tensor_utils import tensor_tree_map, tree_map


def make_atom14_masks(protein: dict[str, torch.Tensor]) -> dict[str, torch.Tensor]:
    """Construct denser atom positions (14 dimensions instead of 37)."""
    restype_atom14_to_atom37_list = []
    restype_atom37_to_atom14_list = []
    restype_atom14_mask_list = []

    for rt in rc.restypes:
        atom_names = rc.restype_name_to_atom14_names[rc.restype_1to3[rt]]
        restype_atom14_to_atom37_list.append([(rc.atom_order[name] if name else 0) for name in atom_names])
        atom_name_to_idx14 = {name: i for i, name in enumerate(atom_names)}
        restype_atom37_to_atom14_list.append([(atom_name_to_idx14.get(name, 0)) for name in rc.atom_types])

        restype_atom14_mask_list.append([(1.0 if name else 0.0) for name in atom_names])

    # Add dummy mapping for restype 'UNK'
    restype_atom14_to_atom37_list.append([0] * 14)
    restype_atom37_to_atom14_list.append([0] * 37)
    restype_atom14_mask_list.append([0.0] * 14)

    restype_atom14_to_atom37 = torch.tensor(
        restype_atom14_to_atom37_list,
        dtype=torch.int32,
        device=protein["aatype"].device,
    )
    restype_atom37_to_atom14 = torch.tensor(
        restype_atom37_to_atom14_list,
        dtype=torch.int32,
        device=protein["aatype"].device,
    )
    restype_atom14_mask = torch.tensor(
        restype_atom14_mask_list,
        dtype=torch.float32,
        device=protein["aatype"].device,
    )
    protein_aatype = protein["aatype"].to(torch.long)

    # create the mapping for (residx, atom14) --> atom37, i.e. an array
    # with shape (num_res, 14) containing the atom37 indices for this protein
    residx_atom14_to_atom37 = restype_atom14_to_atom37[protein_aatype]
    residx_atom14_mask = restype_atom14_mask[protein_aatype]

    protein["atom14_atom_exists"] = residx_atom14_mask
    protein["residx_atom14_to_atom37"] = residx_atom14_to_atom37.long()

    # create the gather indices for mapping back
    residx_atom37_to_atom14 = restype_atom37_to_atom14[protein_aatype]
    protein["residx_atom37_to_atom14"] = residx_atom37_to_atom14.long()

    # create the corresponding mask
    restype_atom37_mask = torch.zeros([21, 37], dtype=torch.float32, device=protein["aatype"].device)
    for restype, restype_letter in enumerate(rc.restypes):
        restype_name = rc.restype_1to3[restype_letter]
        atom_names = rc.residue_atoms[restype_name]
        for atom_name in atom_names:
            atom_type = rc.atom_order[atom_name]
            restype_atom37_mask[restype, atom_type] = 1

    residx_atom37_mask = restype_atom37_mask[protein_aatype]
    protein["atom37_atom_exists"] = residx_atom37_mask

    return protein


def make_atom14_masks_np(batch: dict[str, torch.Tensor]) -> dict[str, np.ndarray]:
    batch = tree_map(lambda n: torch.tensor(n, device=batch["aatype"].device), batch, np.ndarray)
    out = tensor_tree_map(lambda t: np.array(t), make_atom14_masks(batch))
    return out

```

## High-Level Overview

This file `data_transforms.py` is located at `src/transformers/models/esm/openfold_utils` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import numpy`
- `import torch`
- `from . import residue_constants as rc`
- `from .tensor_utils import tensor_tree_map, tree_map`

These imports indicate dependencies on other modules and libraries.

### Functions Defined

This file defines the following functions:

- **`make_atom14_masks()`**: Function providing specific functionality
- **`make_atom14_masks_np()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.esm.openfold_utils.data_transforms import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/esm/openfold_utils/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 91
- **File Size**: 3,688 bytes

For Python files, performance characteristics depend on:
- Algorithm complexity in functions
- Data structure choices
- External library dependencies
- I/O operations

Review specific functions for detailed complexity analysis.

## Security & Safety Considerations

No obvious security concerns detected in automated analysis.

## Alternatives & Variants

This Python implementation could potentially be rewritten using:
- Different algorithmic approaches for better performance
- Alternative libraries or frameworks
- Different design patterns (OOP, functional, etc.)
- Type hints and modern Python features for better maintainability

## Testing & Usage Notes

To test this module:

1. Write unit tests covering all functions and classes
2. Use pytest or unittest framework
3. Run tests with: `pytest tests/` (if test files exist)
4. Verify code coverage with: `pytest --cov=data_transforms`

## Related Files

- See `src/transformers/models/esm/openfold_utils/index.md` for an index of related files in this folder
- See `src/transformers/models/esm/openfold_utils/doc.md` for folder-level documentation
- See `src/transformers/models/esm/openfold_utils/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`data_transforms.py_kw.md`](./data_transforms.py_kw.md)
- **Original source**: `../../src/transformers/models/esm/openfold_utils/data_transforms.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
