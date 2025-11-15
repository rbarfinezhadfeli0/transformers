# Documentation for `tests/models/depth_pro/test_modeling_depth_pro.py`

## File Metadata

- **Full Path**: `tests/models/depth_pro/test_modeling_depth_pro.py`
- **File Size**: 14,785 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# Copyright 2024 The HuggingFace Team. All rights reserved.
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
"""Testing suite for the PyTorch DepthPro model."""

import unittest

import pytest

from transformers import DepthProConfig
from transformers.file_utils import is_torch_available, is_vision_available
from transformers.testing_utils import require_torch, require_vision, slow, torch_device

from ...test_configuration_common import ConfigTester
from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor
from ...test_pipeline_mixin import PipelineTesterMixin


if is_torch_available():
    import torch
    from torch import nn

    from transformers import DepthProForDepthEstimation, DepthProModel
    from transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES


if is_vision_available():
    from PIL import Image

    from transformers import DepthProImageProcessor


class DepthProModelTester:
    def __init__(
        self,
        parent,
        batch_size=8,
        image_size=64,
        patch_size=16,
        num_channels=3,
        is_training=True,
        use_labels=True,
        fusion_hidden_size=16,
        intermediate_hook_ids=[1, 0],
        intermediate_feature_dims=[10, 8],
        scaled_images_ratios=[0.5, 1.0],
        scaled_images_overlap_ratios=[0.0, 0.2],
        scaled_images_feature_dims=[12, 12],
        initializer_range=0.02,
        use_fov_model=False,
        image_model_config={
            "model_type": "dinov2",
            "num_hidden_layers": 2,
            "hidden_size": 16,
            "num_attention_heads": 1,
            "patch_size": 4,
        },
        patch_model_config={
            "model_type": "vit",
            "num_hidden_layers": 2,
            "hidden_size": 24,
            "num_attention_heads": 2,
            "patch_size": 6,
        },
        fov_model_config={
            "model_type": "vit",
            "num_hidden_layers": 2,
            "hidden_size": 32,
            "num_attention_heads": 4,
            "patch_size": 8,
        },
        num_labels=3,
    ):
        self.parent = parent
        self.batch_size = batch_size
        self.image_size = image_size
        self.patch_size = patch_size
        self.num_channels = num_channels
        self.is_training = is_training
        self.use_labels = use_labels
        self.fusion_hidden_size = fusion_hidden_size
        self.intermediate_hook_ids = intermediate_hook_ids
        self.intermediate_feature_dims = intermediate_feature_dims
        self.scaled_images_ratios = scaled_images_ratios
        self.scaled_images_overlap_ratios = scaled_images_overlap_ratios
        self.scaled_images_feature_dims = scaled_images_feature_dims
        self.initializer_range = initializer_range
        self.use_fov_model = use_fov_model
        self.image_model_config = image_model_config
        self.patch_model_config = patch_model_config
        self.fov_model_config = fov_model_config
        self.num_labels = num_labels

        self.hidden_size = image_model_config["hidden_size"]
        self.num_hidden_layers = image_model_config["num_hidden_layers"]
        self.num_attention_heads = image_model_config["num_attention_heads"]

        # may be different for a backbone other than dinov2
        self.out_size = patch_size // image_model_config["patch_size"]
        self.seq_length = self.out_size**2 + 1  # we add 1 for the [CLS] token

        n_fusion_blocks = len(intermediate_hook_ids) + len(scaled_images_ratios)
        self.expected_depth_size = 2 ** (n_fusion_blocks + 1) * self.out_size

    def prepare_config_and_inputs(self):
        pixel_values = floats_tensor([self.batch_size, self.num_channels, self.image_size, self.image_size])

        labels = None
        if self.use_labels:
            labels = ids_tensor([self.batch_size, self.image_size, self.image_size], self.num_labels)

        config = self.get_config()

        return config, pixel_values, labels

    def get_config(self):
        return DepthProConfig(
            patch_size=self.patch_size,
            fusion_hidden_size=self.fusion_hidden_size,
            intermediate_hook_ids=self.intermediate_hook_ids,
            intermediate_feature_dims=self.intermediate_feature_dims,
            scaled_images_ratios=self.scaled_images_ratios,
            scaled_images_overlap_ratios=self.scaled_images_overlap_ratios,
            scaled_images_feature_dims=self.scaled_images_feature_dims,
            initializer_range=self.initializer_range,
            image_model_config=self.image_model_config,
            patch_model_config=self.patch_model_config,
            fov_model_config=self.fov_model_config,
            use_fov_model=self.use_fov_model,
        )

    def create_and_check_model(self, config, pixel_values, labels):
        model = DepthProModel(config=config)
        model.to(torch_device)
        model.eval()
        result = model(pixel_values)
        self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hidden_size))

    def create_and_check_for_depth_estimation(self, config, pixel_values, labels):
        config.num_labels = self.num_labels
        model = DepthProForDepthEstimation(config)
        model.to(torch_device)
        model.eval()
        result = model(pixel_values)
        self.parent.assertEqual(
            result.predicted_depth.shape, (self.batch_size, self.expected_depth_size, self.expected_depth_size)
        )

    def create_and_check_for_fov(self, config, pixel_values, labels):
        model = DepthProForDepthEstimation(config, use_fov_model=True)
        model.to(torch_device)
        model.eval()

        # check if the fov_model (DinoV2-based encoder) is created
        self.parent.assertIsNotNone(model.fov_model)

        batched_pixel_values = pixel_values
        row_pixel_values = pixel_values[:1]

        with torch.no_grad():
            model_batched_output_fov = model(batched_pixel_values).field_of_view
            model_row_output_fov = model(row_pixel_values).field_of_view

        # check if fov is returned
        self.parent.assertIsNotNone(model_batched_output_fov)
        self.parent.assertIsNotNone(model_row_output_fov)

        # check output shape consistency for fov
        self.parent.assertEqual(model_batched_output_fov.shape, (self.batch_size,))

        # check equivalence between batched and single row outputs for fov
        diff = torch.max(torch.abs(model_row_output_fov - model_batched_output_fov[:1]))
        model_name = model.__class__.__name__
        self.parent.assertTrue(
            diff <= 1e-03,
            msg=(f"Batched and Single row outputs are not equal in {model_name} for fov. Difference={diff}."),
        )

    def prepare_config_and_inputs_for_common(self):
        config_and_inputs = self.prepare_config_and_inputs()
        config, pixel_values, labels = config_and_inputs
        inputs_dict = {"pixel_values": pixel_values}
        return config, inputs_dict


@require_torch
class DepthProModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):
    """
    Here we also overwrite some of the tests of test_modeling_common.py, as DepthPro does not use input_ids, inputs_embeds,
    attention_mask and seq_length.
```

*Note: Showing first 200 lines of 376 total lines. See original file for complete content.*

## High-Level Overview

This file `test_modeling_depth_pro.py` is located at `tests/models/depth_pro` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import unittest`
- `import pytest`
- `from transformers import DepthProConfig`
- `from transformers.file_utils import is_torch_available, is_vision_available`
- `from transformers.testing_utils import require_torch, require_vision, slow, torch_device`
- `from ...test_configuration_common import ConfigTester`
- `from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor`
- `from ...test_pipeline_mixin import PipelineTesterMixin`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`DepthProModelTester`**: A class implementing specific functionality
- **`DepthProModelTest`**: A class implementing specific functionality
- **`DepthProModelIntegrationTest`**: A class implementing specific functionality

### Functions Defined

This file defines the following functions:

- **`prepare_img()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from tests.models.depth_pro.test_modeling_depth_pro import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `tests/models/depth_pro/`

This location suggests it contains test code for validation and quality assurance.

## Performance & Complexity

- **Lines of Code**: 376
- **File Size**: 14,785 bytes

For Python files, performance characteristics depend on:
- Algorithm complexity in functions
- Data structure choices
- External library dependencies
- I/O operations

Review specific functions for detailed complexity analysis.

## Security & Safety Considerations

**Potential security considerations found:**

- Use of eval() - potential code injection risk

*Note: These are potential concerns that should be reviewed in context.*

## Alternatives & Variants

This Python implementation could potentially be rewritten using:
- Different algorithmic approaches for better performance
- Alternative libraries or frameworks
- Different design patterns (OOP, functional, etc.)
- Type hints and modern Python features for better maintainability

## Testing & Usage Notes

This file appears to be a test file. To run tests:

```bash
pytest tests/models/depth_pro/test_modeling_depth_pro.py
```

## Related Files

- See `tests/models/depth_pro/index.md` for an index of related files in this folder
- See `tests/models/depth_pro/doc.md` for folder-level documentation
- See `tests/models/depth_pro/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`test_modeling_depth_pro.py_kw.md`](./test_modeling_depth_pro.py_kw.md)
- **Original source**: `../../tests/models/depth_pro/test_modeling_depth_pro.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
