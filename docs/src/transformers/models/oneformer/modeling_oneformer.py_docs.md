# Documentation for `src/transformers/models/oneformer/modeling_oneformer.py`

## File Metadata

- **Full Path**: `src/transformers/models/oneformer/modeling_oneformer.py`
- **File Size**: 139,758 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# coding=utf-8
# Copyright 2022 SHI Labs and The HuggingFace Inc. team. All rights reserved.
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
"""PyTorch OneFormer model."""

import copy
import math
import warnings
from dataclasses import dataclass
from typing import Optional, Union

import numpy as np
import torch
from torch import Tensor, nn

from ... import initialization as init
from ...activations import ACT2FN
from ...modeling_layers import GradientCheckpointingLayer
from ...modeling_outputs import BaseModelOutput
from ...modeling_utils import PreTrainedModel
from ...pytorch_utils import compile_compatible_method_lru_cache
from ...utils import (
    ModelOutput,
    auto_docstring,
    is_accelerate_available,
    is_scipy_available,
    logging,
    requires_backends,
)
from ...utils.backbone_utils import load_backbone
from .configuration_oneformer import OneFormerConfig


if is_accelerate_available():
    from accelerate import PartialState
    from accelerate.utils import reduce

logger = logging.get_logger(__name__)


if is_scipy_available():
    from scipy.optimize import linear_sum_assignment


def _get_clones(module, N):
    return nn.ModuleList([copy.deepcopy(module) for i in range(N)])


def multi_scale_deformable_attention(
    value: Tensor,
    value_spatial_shapes: Union[Tensor, list[tuple]],
    sampling_locations: Tensor,
    attention_weights: Tensor,
) -> Tensor:
    batch_size, _, num_heads, hidden_dim = value.shape
    _, num_queries, num_heads, num_levels, num_points, _ = sampling_locations.shape
    value_list = value.split([height * width for height, width in value_spatial_shapes], dim=1)
    sampling_grids = 2 * sampling_locations - 1
    sampling_value_list = []
    for level_id, (height, width) in enumerate(value_spatial_shapes):
        # batch_size, height*width, num_heads, hidden_dim
        # -> batch_size, height*width, num_heads*hidden_dim
        # -> batch_size, num_heads*hidden_dim, height*width
        # -> batch_size*num_heads, hidden_dim, height, width
        value_l_ = (
            value_list[level_id].flatten(2).transpose(1, 2).reshape(batch_size * num_heads, hidden_dim, height, width)
        )
        # batch_size, num_queries, num_heads, num_points, 2
        # -> batch_size, num_heads, num_queries, num_points, 2
        # -> batch_size*num_heads, num_queries, num_points, 2
        sampling_grid_l_ = sampling_grids[:, :, :, level_id].transpose(1, 2).flatten(0, 1)
        # batch_size*num_heads, hidden_dim, num_queries, num_points
        sampling_value_l_ = nn.functional.grid_sample(
            value_l_, sampling_grid_l_, mode="bilinear", padding_mode="zeros", align_corners=False
        )
        sampling_value_list.append(sampling_value_l_)
    # (batch_size, num_queries, num_heads, num_levels, num_points)
    # -> (batch_size, num_heads, num_queries, num_levels, num_points)
    # -> (batch_size, num_heads, 1, num_queries, num_levels*num_points)
    attention_weights = attention_weights.transpose(1, 2).reshape(
        batch_size * num_heads, 1, num_queries, num_levels * num_points
    )
    output = (
        (torch.stack(sampling_value_list, dim=-2).flatten(-2) * attention_weights)
        .sum(-1)
        .view(batch_size, num_heads * hidden_dim, num_queries)
    )
    return output.transpose(1, 2).contiguous()


# Copied from transformers.models.maskformer.modeling_maskformer.dice_loss
def dice_loss(inputs: Tensor, labels: Tensor, num_masks: int) -> Tensor:
    r"""
    Compute the DICE loss, similar to generalized IOU for masks as follows:

    $$ \mathcal{L}_{\text{dice}(x, y) = 1 - \frac{2 * x \cap y }{x \cup y + 1}} $$

    In practice, since `labels` is a binary mask, (only 0s and 1s), dice can be computed as follow

    $$ \mathcal{L}_{\text{dice}(x, y) = 1 - \frac{2 * x * y }{x + y + 1}} $$

    Args:
        inputs (`torch.Tensor`):
            A tensor representing a mask.
        labels (`torch.Tensor`):
            A tensor with the same shape as inputs. Stores the binary classification labels for each element in inputs
            (0 for the negative class and 1 for the positive class).
        num_masks (`int`):
            The number of masks present in the current batch, used for normalization.

    Returns:
        `torch.Tensor`: The computed loss.
    """
    probs = inputs.sigmoid().flatten(1)
    numerator = 2 * (probs * labels).sum(-1)
    denominator = probs.sum(-1) + labels.sum(-1)
    loss = 1 - (numerator + 1) / (denominator + 1)
    loss = loss.sum() / num_masks
    return loss


# Copied from transformers.models.mask2former.modeling_mask2former.sigmoid_cross_entropy_loss
def sigmoid_cross_entropy_loss(inputs: torch.Tensor, labels: torch.Tensor, num_masks: int) -> torch.Tensor:
    r"""
    Args:
        inputs (`torch.Tensor`):
            A float tensor of arbitrary shape.
        labels (`torch.Tensor`):
            A tensor with the same shape as inputs. Stores the binary classification labels for each element in inputs
            (0 for the negative class and 1 for the positive class).

    Returns:
        loss (`torch.Tensor`): The computed loss.
    """
    criterion = nn.BCEWithLogitsLoss(reduction="none")
    cross_entropy_loss = criterion(inputs, labels)

    loss = cross_entropy_loss.mean(1).sum() / num_masks
    return loss


# Copied from transformers.models.maskformer.modeling_maskformer.pair_wise_dice_loss
def pair_wise_dice_loss(inputs: Tensor, labels: Tensor) -> Tensor:
    """
    A pair wise version of the dice loss, see `dice_loss` for usage.

    Args:
        inputs (`torch.Tensor`):
            A tensor representing a mask
        labels (`torch.Tensor`):
            A tensor with the same shape as inputs. Stores the binary classification labels for each element in inputs
            (0 for the negative class and 1 for the positive class).

    Returns:
        `torch.Tensor`: The computed loss between each pairs.
    """
    inputs = inputs.sigmoid().flatten(1)
    numerator = 2 * torch.matmul(inputs, labels.T)
    # using broadcasting to get a [num_queries, NUM_CLASSES] matrix
    denominator = inputs.sum(-1)[:, None] + labels.sum(-1)[None, :]
    loss = 1 - (numerator + 1) / (denominator + 1)
    return loss


# Copied from transformers.models.mask2former.modeling_mask2former.pair_wise_sigmoid_cross_entropy_loss
def pair_wise_sigmoid_cross_entropy_loss(inputs: torch.Tensor, labels: torch.Tensor) -> torch.Tensor:
    r"""
    A pair wise version of the cross entropy loss, see `sigmoid_cross_entropy_loss` for usage.

    Args:
        inputs (`torch.Tensor`):
            A tensor representing a mask.
        labels (`torch.Tensor`):
            A tensor with the same shape as inputs. Stores the binary classification labels for each element in inputs
            (0 for the negative class and 1 for the positive class).

    Returns:
        loss (`torch.Tensor`): The computed loss between each pairs.
    """

    height_and_width = inputs.shape[1]

    criterion = nn.BCEWithLogitsLoss(reduction="none")
    cross_entropy_loss_pos = criterion(inputs, torch.ones_like(inputs))
    cross_entropy_loss_neg = criterion(inputs, torch.zeros_like(inputs))

    loss_pos = torch.matmul(cross_entropy_loss_pos / height_and_width, labels.T)
    loss_neg = torch.matmul(cross_entropy_loss_neg / height_and_width, (1 - labels).T)
    loss = loss_pos + loss_neg
```

*Note: Showing first 200 lines of 3207 total lines. See original file for complete content.*

## High-Level Overview

This file `modeling_oneformer.py` is located at `src/transformers/models/oneformer` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import copy`
- `import math`
- `import warnings`
- `from dataclasses import dataclass`
- `from typing import Optional, Union`
- `import numpy`
- `import torch`
- `from torch import Tensor, nn`
- `from ... import initialization as init`
- `from ...activations import ACT2FN`
- `from ...modeling_layers import GradientCheckpointingLayer`
- `from ...modeling_outputs import BaseModelOutput`
- `from ...modeling_utils import PreTrainedModel`
- `from ...pytorch_utils import compile_compatible_method_lru_cache`
- `from ...utils import (`
- `from ...utils.backbone_utils import load_backbone`
- `from .configuration_oneformer import OneFormerConfig`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`OneFormerHungarianMatcher`**: A class implementing specific functionality
- **`OneFormerLoss`**: A class implementing specific functionality
- **`OneFormerTransformerDecoderOutput`**: A class implementing specific functionality
- **`OneFormerPixelDecoderOutput`**: A class implementing specific functionality
- **`OneFormerPixelLevelModuleOutput`**: A class implementing specific functionality
- **`OneFormerModelOutput`**: A class implementing specific functionality
- **`OneFormerForUniversalSegmentationOutput`**: A class implementing specific functionality
- **`OneFormerPixelDecoderFrozenBatchNorm2d`**: A class implementing specific functionality
- **`OneFormerPixelDecoderEncoderMultiscaleDeformableAttention`**: A class implementing specific functionality
- **`OneFormerPixelDecoderEncoderLayer`**: A class implementing specific functionality
- **`OneFormerPixelDecoderEncoderOnly`**: A class implementing specific functionality
- **`OneFormerPixelDecoder`**: A class implementing specific functionality
- **`OneFormerPixelLevelModule`**: A class implementing specific functionality
- **`OneFormerAttention`**: A class implementing specific functionality
- **`OneFormerTransformerDecoderSelfAttentionLayer`**: A class implementing specific functionality
- **`OneFormerTransformerDecoderCrossAttentionLayer`**: A class implementing specific functionality
- **`OneFormerTransformerDecoderFFNLayer`**: A class implementing specific functionality
- **`OneFormerMLPPredictionHead`**: A class implementing specific functionality
- **`OneFormerTransformerDecoderLayer`**: A class implementing specific functionality
- **`OneFormerTransformerDecoderQueryTransformerDecoder`**: A class implementing specific functionality
- **`OneFormerTransformerDecoderQueryTransformerDecoderLayer`**: A class implementing specific functionality
- **`OneFormerTransformerDecoderQueryTransformer`**: A class implementing specific functionality
- **`OneFormerTransformerDecoder`**: A class implementing specific functionality
- **`OneFormerTransformerModule`**: A class implementing specific functionality
- **`OneFormerSinePositionEmbedding`**: A class implementing specific functionality
- **`PredictionBlock`**: A class implementing specific functionality
- **`OneFormerTextMapperAttention`**: A class implementing specific functionality
- **`OneFormerTextTransformerDecoderLayer`**: A class implementing specific functionality
- **`OneFormerTextContextDecoder`**: A class implementing specific functionality
- **`OneFormerTextMLP`**: A class implementing specific functionality
- **`OneFormerTextTransformerLayer`**: A class implementing specific functionality
- **`OneFormerTextTransformer`**: A class implementing specific functionality
- **`OneFormerTextEncoder`**: A class implementing specific functionality
- **`OneFormerTextMapper`**: A class implementing specific functionality
- **`OneFormerTaskModel`**: A class implementing specific functionality
- **`OneFormerPreTrainedModel`**: A class implementing specific functionality
- **`OneFormerModel`**: A class implementing specific functionality
- **`OneFormerForUniversalSegmentation`**: A class implementing specific functionality

### Functions Defined

This file defines the following functions:

- **`_get_clones()`**: Function providing specific functionality
- **`multi_scale_deformable_attention()`**: Function providing specific functionality
- **`dice_loss()`**: Function providing specific functionality
- **`sigmoid_cross_entropy_loss()`**: Function providing specific functionality
- **`pair_wise_dice_loss()`**: Function providing specific functionality
- **`pair_wise_sigmoid_cross_entropy_loss()`**: Function providing specific functionality
- **`sample_point()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.oneformer.modeling_oneformer import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/oneformer/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 3,207
- **File Size**: 139,758 bytes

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
4. Verify code coverage with: `pytest --cov=modeling_oneformer`

## Related Files

- See `src/transformers/models/oneformer/index.md` for an index of related files in this folder
- See `src/transformers/models/oneformer/doc.md` for folder-level documentation
- See `src/transformers/models/oneformer/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`modeling_oneformer.py_kw.md`](./modeling_oneformer.py_kw.md)
- **Original source**: `../../src/transformers/models/oneformer/modeling_oneformer.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
