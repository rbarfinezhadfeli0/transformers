# Documentation for `src/transformers/models/esm/modeling_esmfold.py`

## File Metadata

- **Full Path**: `src/transformers/models/esm/modeling_esmfold.py`
- **File Size**: 85,440 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# coding=utf-8
# Copyright 2022 Meta and The HuggingFace Inc. team. All rights reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
import math
import sys
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from functools import partial
from typing import Optional, Union

import numpy as np
import torch
import torch.nn as nn
from torch.nn import LayerNorm

from ... import initialization as init
from ...integrations.deepspeed import is_deepspeed_available
from ...modeling_outputs import ModelOutput
from ...utils import (
    ContextManagers,
    auto_docstring,
    logging,
)
from .modeling_esm import EsmModel, EsmPreTrainedModel
from .openfold_utils import (
    OFProtein,
    Rigid,
    Rotation,
    atom14_to_atom37,
    chunk_layer,
    compute_predicted_aligned_error,
    compute_tm,
    frames_and_literature_positions_to_atom14_pos,
    make_atom14_masks,
    residue_constants,
    to_pdb,
    torsion_angles_to_frames,
)


logger = logging.get_logger(__name__)


@dataclass
@auto_docstring(
    custom_intro="""
    Output type of [`EsmForProteinFoldingOutput`].
    """
)
class EsmForProteinFoldingOutput(ModelOutput):
    r"""
    frames (`torch.FloatTensor`):
        Output frames.
    sidechain_frames (`torch.FloatTensor`):
        Output sidechain frames.
    unnormalized_angles (`torch.FloatTensor`):
        Predicted unnormalized backbone and side chain torsion angles.
    angles (`torch.FloatTensor`):
        Predicted backbone and side chain torsion angles.
    positions (`torch.FloatTensor`):
        Predicted positions of the backbone and side chain atoms.
    states (`torch.FloatTensor`):
        Hidden states from the protein folding trunk.
    s_s (`torch.FloatTensor`):
        Per-residue embeddings derived by concatenating the hidden states of each layer of the ESM-2 LM stem.
    s_z (`torch.FloatTensor`):
        Pairwise residue embeddings.
    distogram_logits (`torch.FloatTensor`):
        Input logits to the distogram used to compute residue distances.
    lm_logits (`torch.FloatTensor`):
        Logits output by the ESM-2 protein language model stem.
    aatype (`torch.FloatTensor`):
        Input amino acids (AlphaFold2 indices).
    atom14_atom_exists (`torch.FloatTensor`):
        Whether each atom exists in the atom14 representation.
    residx_atom14_to_atom37 (`torch.FloatTensor`):
        Mapping between atoms in the atom14 and atom37 representations.
    residx_atom37_to_atom14 (`torch.FloatTensor`):
        Mapping between atoms in the atom37 and atom14 representations.
    atom37_atom_exists (`torch.FloatTensor`):
        Whether each atom exists in the atom37 representation.
    residue_index (`torch.FloatTensor`):
        The index of each residue in the protein chain. Unless internal padding tokens are used, this will just be
        a sequence of integers from 0 to `sequence_length`.
    lddt_head (`torch.FloatTensor`):
        Raw outputs from the lddt head used to compute plddt.
    plddt (`torch.FloatTensor`):
        Per-residue confidence scores. Regions of low confidence may indicate areas where the model's prediction is
        uncertain, or where the protein structure is disordered.
    ptm_logits (`torch.FloatTensor`):
        Raw logits used for computing ptm.
    ptm (`torch.FloatTensor`):
        TM-score output representing the model's high-level confidence in the overall structure.
    aligned_confidence_probs (`torch.FloatTensor`):
        Per-residue confidence scores for the aligned structure.
    predicted_aligned_error (`torch.FloatTensor`):
        Predicted error between the model's prediction and the ground truth.
    max_predicted_aligned_error (`torch.FloatTensor`):
        Per-sample maximum predicted error.
    """

    frames: Optional[torch.FloatTensor] = None
    sidechain_frames: Optional[torch.FloatTensor] = None
    unnormalized_angles: Optional[torch.FloatTensor] = None
    angles: Optional[torch.FloatTensor] = None
    positions: Optional[torch.FloatTensor] = None
    states: Optional[torch.FloatTensor] = None
    s_s: Optional[torch.FloatTensor] = None
    s_z: Optional[torch.FloatTensor] = None
    distogram_logits: Optional[torch.FloatTensor] = None
    lm_logits: Optional[torch.FloatTensor] = None
    aatype: Optional[torch.FloatTensor] = None
    atom14_atom_exists: Optional[torch.FloatTensor] = None
    residx_atom14_to_atom37: Optional[torch.FloatTensor] = None
    residx_atom37_to_atom14: Optional[torch.FloatTensor] = None
    atom37_atom_exists: Optional[torch.FloatTensor] = None
    residue_index: Optional[torch.FloatTensor] = None
    lddt_head: Optional[torch.FloatTensor] = None
    plddt: Optional[torch.FloatTensor] = None
    ptm_logits: Optional[torch.FloatTensor] = None
    ptm: Optional[torch.FloatTensor] = None
    aligned_confidence_probs: Optional[torch.FloatTensor] = None
    predicted_aligned_error: Optional[torch.FloatTensor] = None
    max_predicted_aligned_error: Optional[torch.FloatTensor] = None


def is_fp16_enabled(device_type):
    # Autocast world
    autocast_dtype = (
        torch.get_autocast_dtype(device_type)
        if hasattr(torch, "get_autocast_dtype")
        else torch.get_autocast_gpu_dtype()
    )
    fp16_enabled = autocast_dtype == torch.float16
    fp16_enabled = fp16_enabled and torch.is_autocast_enabled()

    return fp16_enabled


def is_deepspeed_initialized():
    if is_deepspeed_available():
        return False
    else:
        try:
            import deepspeed

            # This is not available in all DeepSpeed versions.
            return deepspeed.utils.is_initialized()
        except Exception:
            return False


def collate_dense_tensors(samples: list[torch.Tensor], pad_v: float = 0) -> torch.Tensor:
    """
    Takes a list of tensors with the following dimensions:
        [(d_11, ..., d_1K),
         (d_21, ..., d_2K), ..., (d_N1, ..., d_NK)]
    and stack + pads them into a single tensor of:
    (N, max_i=1,N { d_i1 }, ..., max_i=1,N {diK})
    """
    if len(samples) == 0:
        return torch.Tensor()
    if len({x.dim() for x in samples}) != 1:
        raise RuntimeError(f"Samples has varying dimensions: {[x.dim() for x in samples]}")
    (device,) = tuple({x.device for x in samples})  # assumes all on same device
    max_shape = [max(lst) for lst in zip(*[x.shape for x in samples])]
    result = torch.empty(len(samples), *max_shape, dtype=samples[0].dtype, device=device)
    result.fill_(pad_v)
    for i in range(len(samples)):
        result_i = result[i]
        t = samples[i]
        result_i[tuple(slice(0, k) for k in t.shape)] = t
    return result


def flatten_final_dims(t: torch.Tensor, no_dims: int):
    return t.reshape(t.shape[:-no_dims] + (-1,))


def permute_final_dims(tensor: torch.Tensor, inds: list[int]):
    zero_index = -1 * len(inds)
    first_inds = list(range(len(tensor.shape[:zero_index])))
    return tensor.permute(first_inds + [zero_index + i for i in inds])


def dict_multimap(fn, dicts):
    first = dicts[0]
    new_dict = {}
    for k, v in first.items():
```

*Note: Showing first 200 lines of 2293 total lines. See original file for complete content.*

## High-Level Overview

This file `modeling_esmfold.py` is located at `src/transformers/models/esm` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import math`
- `import sys`
- `from collections.abc import Callable, Sequence`
- `from dataclasses import dataclass`
- `from functools import partial`
- `from typing import Optional, Union`
- `import numpy`
- `import torch`
- `import torch.nn`
- `from torch.nn import LayerNorm`
- `from ... import initialization as init`
- `from ...integrations.deepspeed import is_deepspeed_available`
- `from ...modeling_outputs import ModelOutput`
- `from ...utils import (`
- `from .modeling_esm import EsmModel, EsmPreTrainedModel`
- `from .openfold_utils import (`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`EsmForProteinFoldingOutput`**: A class implementing specific functionality
- **`EsmFoldLinear`**: A class implementing specific functionality
- **`EsmFoldLayerNorm`**: A class implementing specific functionality
- **`EsmFoldAttention`**: A class implementing specific functionality
- **`EsmFoldTriangleAttention`**: A class implementing specific functionality
- **`EsmFoldTriangleMultiplicativeUpdate`**: A class implementing specific functionality
- **`EsmFoldPreTrainedModel`**: A class implementing specific functionality
- **`EsmFoldSelfAttention`**: A class implementing specific functionality
- **`EsmFoldDropout`**: A class implementing specific functionality
- **`EsmFoldSequenceToPair`**: A class implementing specific functionality
- **`EsmFoldPairToSequence`**: A class implementing specific functionality
- **`EsmFoldResidueMLP`**: A class implementing specific functionality
- **`EsmFoldTriangularSelfAttentionBlock`**: A class implementing specific functionality
- **`EsmCategoricalMixture`**: A class implementing specific functionality
- **`EsmFoldRelativePosition`**: A class implementing specific functionality
- **`EsmFoldAngleResnetBlock`**: A class implementing specific functionality
- **`EsmFoldAngleResnet`**: A class implementing specific functionality
- **`EsmFoldInvariantPointAttention`**: A class implementing specific functionality
- **`EsmFoldBackboneUpdate`**: A class implementing specific functionality
- **`EsmFoldStructureModuleTransitionLayer`**: A class implementing specific functionality
- **`EsmFoldStructureModuleTransition`**: A class implementing specific functionality
- **`EsmFoldStructureModule`**: A class implementing specific functionality
- **`EsmFoldingTrunk`**: A class implementing specific functionality
- **`EsmForProteinFolding`**: A class implementing specific functionality

### Functions Defined

This file defines the following functions:

- **`is_fp16_enabled()`**: Function providing specific functionality
- **`is_deepspeed_initialized()`**: Function providing specific functionality
- **`collate_dense_tensors()`**: Function providing specific functionality
- **`flatten_final_dims()`**: Function providing specific functionality
- **`permute_final_dims()`**: Function providing specific functionality
- **`dict_multimap()`**: Function providing specific functionality
- **`softmax_no_cast()`**: Function providing specific functionality
- **`categorical_lddt()`**: Function providing specific functionality
- **`get_axial_mask()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.esm.modeling_esmfold import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/esm/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 2,293
- **File Size**: 85,440 bytes

For Python files, performance characteristics depend on:
- Algorithm complexity in functions
- Data structure choices
- External library dependencies
- I/O operations

Review specific functions for detailed complexity analysis.

## Security & Safety Considerations

**Potential security considerations found:**

- Potential sensitive data handling

*Note: These are potential concerns that should be reviewed in context.*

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
4. Verify code coverage with: `pytest --cov=modeling_esmfold`

## Related Files

- See `src/transformers/models/esm/index.md` for an index of related files in this folder
- See `src/transformers/models/esm/doc.md` for folder-level documentation
- See `src/transformers/models/esm/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`modeling_esmfold.py_kw.md`](./modeling_esmfold.py_kw.md)
- **Original source**: `../../src/transformers/models/esm/modeling_esmfold.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
