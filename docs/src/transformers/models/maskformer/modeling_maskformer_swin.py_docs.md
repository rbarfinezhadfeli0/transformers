# Documentation for `src/transformers/models/maskformer/modeling_maskformer_swin.py`

## File Metadata

- **Full Path**: `src/transformers/models/maskformer/modeling_maskformer_swin.py`
- **File Size**: 37,426 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# coding=utf-8
# Copyright 2022 Meta Platforms, Inc. and The HuggingFace Inc. team. All rights reserved.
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

"""MaskFormer Swin Transformer. The reason Swin Transformer is implemented here is because MaskFormer uses the hidden
states before downsampling, which is different from the default Swin Transformer."""

import collections.abc
import math
from dataclasses import dataclass
from typing import Optional

import torch
from torch import Tensor, nn

from ... import initialization as init
from ...activations import ACT2FN
from ...file_utils import ModelOutput
from ...modeling_layers import GradientCheckpointingLayer
from ...modeling_outputs import BackboneOutput
from ...modeling_utils import PreTrainedModel
from ...pytorch_utils import meshgrid
from ...utils import auto_docstring, torch_int
from ...utils.backbone_utils import BackboneMixin
from .configuration_maskformer_swin import MaskFormerSwinConfig


@dataclass
@auto_docstring(
    custom_intro="""
    Class for MaskFormerSwinModel's outputs that also contains the spatial dimensions of the hidden states.
    """
)
class MaskFormerSwinModelOutputWithPooling(ModelOutput):
    r"""
    pooler_output (`torch.FloatTensor` of shape `(batch_size, hidden_size)`):
        Last layer hidden-state after a mean pooling operation.
    hidden_states_spatial_dimensions (`tuple(tuple(int, int))`, *optional*):
        A tuple containing the spatial dimension of each `hidden_state` needed to reshape the `hidden_states` to
        `batch, channels, height, width`. Due to padding, their spatial size cannot be inferred before the
        `forward` method.
    """

    last_hidden_state: Optional[torch.FloatTensor] = None
    pooler_output: Optional[torch.FloatTensor] = None
    hidden_states: Optional[tuple[torch.FloatTensor]] = None
    hidden_states_spatial_dimensions: tuple[tuple[int, int]] = None
    attentions: Optional[tuple[torch.FloatTensor]] = None


@dataclass
@auto_docstring(
    custom_intro="""
    Class for SwinEncoder's outputs.
    """
)
class MaskFormerSwinBaseModelOutput(ModelOutput):
    r"""
    hidden_states_spatial_dimensions (`tuple(tuple(int, int))`, *optional*):
        A tuple containing the spatial dimension of each `hidden_state` needed to reshape the `hidden_states` to
        `batch, channels, height, width`. Due to padding, their spatial size cannot inferred before the `forward`
        method.
    """

    last_hidden_state: Optional[torch.FloatTensor] = None
    hidden_states: Optional[tuple[torch.FloatTensor]] = None
    hidden_states_spatial_dimensions: tuple[tuple[int, int]] = None
    attentions: Optional[tuple[torch.FloatTensor]] = None


# Copied from transformers.models.swin.modeling_swin.window_partition
def window_partition(input_feature, window_size):
    """
    Partitions the given input into windows.
    """
    batch_size, height, width, num_channels = input_feature.shape
    input_feature = input_feature.view(
        batch_size, height // window_size, window_size, width // window_size, window_size, num_channels
    )
    windows = input_feature.permute(0, 1, 3, 2, 4, 5).contiguous().view(-1, window_size, window_size, num_channels)
    return windows


# Copied from transformers.models.swin.modeling_swin.window_reverse
def window_reverse(windows, window_size, height, width):
    """
    Merges windows to produce higher resolution features.
    """
    num_channels = windows.shape[-1]
    windows = windows.view(-1, height // window_size, width // window_size, window_size, window_size, num_channels)
    windows = windows.permute(0, 1, 3, 2, 4, 5).contiguous().view(-1, height, width, num_channels)
    return windows


# Copied from transformers.models.swin.modeling_swin.drop_path
def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Tensor:
    """
    Drop paths (Stochastic Depth) per sample (when applied in main path of residual blocks).

    """
    if drop_prob == 0.0 or not training:
        return input
    keep_prob = 1 - drop_prob
    shape = (input.shape[0],) + (1,) * (input.ndim - 1)  # work with diff dim tensors, not just 2D ConvNets
    random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype, device=input.device)
    random_tensor.floor_()  # binarize
    output = input.div(keep_prob) * random_tensor
    return output


class MaskFormerSwinEmbeddings(nn.Module):
    """
    Construct the patch and position embeddings.
    """

    def __init__(self, config):
        super().__init__()

        self.patch_embeddings = MaskFormerSwinPatchEmbeddings(config)
        num_patches = self.patch_embeddings.num_patches
        self.patch_grid = self.patch_embeddings.grid_size

        if config.use_absolute_embeddings:
            self.position_embeddings = nn.Parameter(torch.zeros(1, num_patches + 1, config.embed_dim))
        else:
            self.position_embeddings = None

        self.norm = nn.LayerNorm(config.embed_dim)
        self.dropout = nn.Dropout(config.hidden_dropout_prob)
        self.patch_size = config.patch_size

    # Copied from transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding
    def interpolate_pos_encoding(self, embeddings: torch.Tensor, height: int, width: int) -> torch.Tensor:
        """
        This method allows to interpolate the pre-trained position encodings, to be able to use the model on higher resolution
        images. This method is also adapted to support torch.jit tracing.

        Adapted from:
        - https://github.com/facebookresearch/dino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and
        - https://github.com/facebookresearch/dinov2/blob/e1277af2ba9496fbadf7aec6eba56e8d882d1e35/dinov2/models/vision_transformer.py#L179-L211
        """

        num_patches = embeddings.shape[1] - 1
        num_positions = self.position_embeddings.shape[1] - 1

        # always interpolate when tracing to ensure the exported model works for dynamic input shapes
        if not torch.jit.is_tracing() and num_patches == num_positions and height == width:
            return self.position_embeddings

        class_pos_embed = self.position_embeddings[:, :1]
        patch_pos_embed = self.position_embeddings[:, 1:]

        dim = embeddings.shape[-1]

        new_height = height // self.patch_size
        new_width = width // self.patch_size

        sqrt_num_positions = torch_int(num_positions**0.5)
        patch_pos_embed = patch_pos_embed.reshape(1, sqrt_num_positions, sqrt_num_positions, dim)
        patch_pos_embed = patch_pos_embed.permute(0, 3, 1, 2)

        patch_pos_embed = nn.functional.interpolate(
            patch_pos_embed,
            size=(new_height, new_width),
            mode="bicubic",
            align_corners=False,
        )

        patch_pos_embed = patch_pos_embed.permute(0, 2, 3, 1).view(1, -1, dim)

        return torch.cat((class_pos_embed, patch_pos_embed), dim=1)

    def forward(self, pixel_values, interpolate_pos_encoding):
        _, num_channels, height, width = pixel_values.shape
        embeddings, output_dimensions = self.patch_embeddings(pixel_values)
        embeddings = self.norm(embeddings)

        if self.position_embeddings is not None:
            if interpolate_pos_encoding:
                embeddings = embeddings + self.interpolate_pos_encoding(embeddings, height, width)
            else:
                embeddings = embeddings + self.position_embeddings

        embeddings = self.dropout(embeddings)

        return embeddings, output_dimensions


# Copied from transformers.models.swin.modeling_swin.SwinPatchEmbeddings with Swin->MaskFormerSwin
```

*Note: Showing first 200 lines of 868 total lines. See original file for complete content.*

## High-Level Overview

This file `modeling_maskformer_swin.py` is located at `src/transformers/models/maskformer` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import collections.abc`
- `import math`
- `from dataclasses import dataclass`
- `from typing import Optional`
- `import torch`
- `from torch import Tensor, nn`
- `from ... import initialization as init`
- `from ...activations import ACT2FN`
- `from ...file_utils import ModelOutput`
- `from ...modeling_layers import GradientCheckpointingLayer`
- `from ...modeling_outputs import BackboneOutput`
- `from ...modeling_utils import PreTrainedModel`
- `from ...pytorch_utils import meshgrid`
- `from ...utils import auto_docstring, torch_int`
- `from ...utils.backbone_utils import BackboneMixin`
- `from .configuration_maskformer_swin import MaskFormerSwinConfig`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`MaskFormerSwinModelOutputWithPooling`**: A class implementing specific functionality
- **`MaskFormerSwinBaseModelOutput`**: A class implementing specific functionality
- **`MaskFormerSwinEmbeddings`**: A class implementing specific functionality
- **`MaskFormerSwinPatchEmbeddings`**: A class implementing specific functionality
- **`MaskFormerSwinPatchMerging`**: A class implementing specific functionality
- **`MaskFormerSwinDropPath`**: A class implementing specific functionality
- **`MaskFormerSwinSelfAttention`**: A class implementing specific functionality
- **`MaskFormerSwinSelfOutput`**: A class implementing specific functionality
- **`MaskFormerSwinAttention`**: A class implementing specific functionality
- **`MaskFormerSwinIntermediate`**: A class implementing specific functionality
- **`MaskFormerSwinOutput`**: A class implementing specific functionality
- **`MaskFormerSwinLayer`**: A class implementing specific functionality
- **`MaskFormerSwinStage`**: A class implementing specific functionality
- **`MaskFormerSwinEncoder`**: A class implementing specific functionality
- **`MaskFormerSwinPreTrainedModel`**: A class implementing specific functionality
- **`MaskFormerSwinModel`**: A class implementing specific functionality
- **`MaskFormerSwinBackbone`**: A class implementing specific functionality

### Functions Defined

This file defines the following functions:

- **`window_partition()`**: Function providing specific functionality
- **`window_reverse()`**: Function providing specific functionality
- **`drop_path()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.maskformer.modeling_maskformer_swin import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/maskformer/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 868
- **File Size**: 37,426 bytes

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
4. Verify code coverage with: `pytest --cov=modeling_maskformer_swin`

## Related Files

- See `src/transformers/models/maskformer/index.md` for an index of related files in this folder
- See `src/transformers/models/maskformer/doc.md` for folder-level documentation
- See `src/transformers/models/maskformer/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`modeling_maskformer_swin.py_kw.md`](./modeling_maskformer_swin.py_kw.md)
- **Original source**: `../../src/transformers/models/maskformer/modeling_maskformer_swin.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
