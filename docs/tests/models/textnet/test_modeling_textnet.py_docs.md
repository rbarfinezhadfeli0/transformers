# Documentation for `tests/models/textnet/test_modeling_textnet.py`

## File Metadata

- **Full Path**: `tests/models/textnet/test_modeling_textnet.py`
- **File Size**: 12,132 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# Copyright 2024 the Fast authors and The HuggingFace Inc. team. All rights reserved.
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
"""Testing suite for the PyTorch TextNet model."""

import unittest

import requests
from PIL import Image

from transformers import TextNetConfig
from transformers.models.textnet.image_processing_textnet import TextNetImageProcessor
from transformers.testing_utils import (
    require_torch,
    require_vision,
    slow,
    torch_device,
)
from transformers.utils import is_torch_available

from ...test_backbone_common import BackboneTesterMixin
from ...test_configuration_common import ConfigTester
from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor
from ...test_pipeline_mixin import PipelineTesterMixin


if is_torch_available():
    import torch

    from transformers import TextNetBackbone, TextNetForImageClassification, TextNetModel


class TextNetConfigTester(ConfigTester):
    def create_and_test_config_common_properties(self):
        config = self.config_class(**self.inputs_dict)
        self.parent.assertTrue(hasattr(config, "hidden_sizes"))
        self.parent.assertTrue(hasattr(config, "num_attention_heads"))
        self.parent.assertTrue(hasattr(config, "num_encoder_blocks"))


class TextNetModelTester:
    def __init__(
        self,
        parent,
        stem_kernel_size=3,
        stem_stride=2,
        stem_in_channels=3,
        stem_out_channels=32,
        stem_act_func="relu",
        dropout_rate=0,
        ops_order="weight_bn_act",
        conv_layer_kernel_sizes=[
            [[3, 3]],
            [[3, 3]],
            [[3, 3]],
            [[3, 3]],
        ],
        conv_layer_strides=[
            [2],
            [2],
            [2],
            [2],
        ],
        out_features=["stage1", "stage2", "stage3", "stage4"],
        out_indices=[1, 2, 3, 4],
        batch_size=3,
        num_channels=3,
        image_size=[32, 32],
        is_training=True,
        use_labels=True,
        num_labels=3,
        hidden_sizes=[32, 32, 32, 32, 32],
    ):
        self.parent = parent
        self.stem_kernel_size = stem_kernel_size
        self.stem_stride = stem_stride
        self.stem_in_channels = stem_in_channels
        self.stem_out_channels = stem_out_channels
        self.act_func = stem_act_func
        self.dropout_rate = dropout_rate
        self.ops_order = ops_order
        self.conv_layer_kernel_sizes = conv_layer_kernel_sizes
        self.conv_layer_strides = conv_layer_strides

        self.out_features = out_features
        self.out_indices = out_indices

        self.batch_size = batch_size
        self.num_channels = num_channels
        self.image_size = image_size
        self.is_training = is_training
        self.use_labels = use_labels
        self.num_labels = num_labels
        self.hidden_sizes = hidden_sizes

        self.num_stages = 5

    def get_config(self):
        return TextNetConfig(
            stem_kernel_size=self.stem_kernel_size,
            stem_stride=self.stem_stride,
            stem_num_channels=self.stem_in_channels,
            stem_out_channels=self.stem_out_channels,
            act_func=self.act_func,
            dropout_rate=self.dropout_rate,
            ops_order=self.ops_order,
            conv_layer_kernel_sizes=self.conv_layer_kernel_sizes,
            conv_layer_strides=self.conv_layer_strides,
            out_features=self.out_features,
            out_indices=self.out_indices,
            hidden_sizes=self.hidden_sizes,
            image_size=self.image_size,
        )

    def create_and_check_model(self, config, pixel_values, labels):
        model = TextNetModel(config=config)
        model.to(torch_device)
        model.eval()
        result = model(pixel_values)
        scale_h = self.image_size[0] // 32
        scale_w = self.image_size[1] // 32
        self.parent.assertEqual(
            result.last_hidden_state.shape,
            (self.batch_size, self.hidden_sizes[-1], scale_h, scale_w),
        )

    def create_and_check_for_image_classification(self, config, pixel_values, labels):
        config.num_labels = self.num_labels
        model = TextNetForImageClassification(config)
        model.to(torch_device)
        model.eval()
        result = model(pixel_values, labels=labels)
        self.parent.assertEqual(result.logits.shape, (self.batch_size, self.num_labels))

    def prepare_config_and_inputs(self):
        pixel_values = floats_tensor([self.batch_size, self.num_channels, self.image_size[0], self.image_size[1]])

        labels = None
        if self.use_labels:
            labels = ids_tensor([self.batch_size], self.num_labels)

        config = self.get_config()

        return config, pixel_values, labels

    def create_and_check_backbone(self, config, pixel_values, labels):
        model = TextNetBackbone(config=config)
        model.to(torch_device)
        model.eval()
        result = model(pixel_values)

        # verify feature maps
        self.parent.assertEqual(len(result.feature_maps), len(config.out_features))
        scale_h = self.image_size[0] // 32
        scale_w = self.image_size[1] // 32
        self.parent.assertListEqual(
            list(result.feature_maps[0].shape), [self.batch_size, self.hidden_sizes[1], 8 * scale_h, 8 * scale_w]
        )

        # verify channels
        self.parent.assertEqual(len(model.channels), len(config.out_features))
        self.parent.assertListEqual(model.channels, config.hidden_sizes[1:])

        # verify backbone works with out_features=None
        config.out_features = None
        model = TextNetBackbone(config=config)
        model.to(torch_device)
        model.eval()
        result = model(pixel_values)

        # verify feature maps
        self.parent.assertEqual(len(result.feature_maps), 1)
        scale_h = self.image_size[0] // 32
        scale_w = self.image_size[1] // 32
        self.parent.assertListEqual(
            list(result.feature_maps[0].shape), [self.batch_size, self.hidden_sizes[0], scale_h, scale_w]
        )

        # verify channels
        self.parent.assertEqual(len(model.channels), 1)
        self.parent.assertListEqual(model.channels, [config.hidden_sizes[-1]])

    def prepare_config_and_inputs_for_common(self):
        config_and_inputs = self.prepare_config_and_inputs()
        config, pixel_values, labels = config_and_inputs
        inputs_dict = {"pixel_values": pixel_values}
        return config, inputs_dict


@require_torch
```

*Note: Showing first 200 lines of 335 total lines. See original file for complete content.*

## High-Level Overview

This file `test_modeling_textnet.py` is located at `tests/models/textnet` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import unittest`
- `import requests`
- `from PIL import Image`
- `from transformers import TextNetConfig`
- `from transformers.models.textnet.image_processing_textnet import TextNetImageProcessor`
- `from transformers.testing_utils import (`
- `from transformers.utils import is_torch_available`
- `from ...test_backbone_common import BackboneTesterMixin`
- `from ...test_configuration_common import ConfigTester`
- `from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor`
- `from ...test_pipeline_mixin import PipelineTesterMixin`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`TextNetConfigTester`**: A class implementing specific functionality
- **`TextNetModelTester`**: A class implementing specific functionality
- **`TextNetModelTest`**: A class implementing specific functionality
- **`TextNetModelIntegrationTest`**: A class implementing specific functionality
- **`TextNetBackboneTest`**: A class implementing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from tests.models.textnet.test_modeling_textnet import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `tests/models/textnet/`

This location suggests it contains test code for validation and quality assurance.

## Performance & Complexity

- **Lines of Code**: 335
- **File Size**: 12,132 bytes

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
pytest tests/models/textnet/test_modeling_textnet.py
```

## Related Files

- See `tests/models/textnet/index.md` for an index of related files in this folder
- See `tests/models/textnet/doc.md` for folder-level documentation
- See `tests/models/textnet/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`test_modeling_textnet.py_kw.md`](./test_modeling_textnet.py_kw.md)
- **Original source**: `../../tests/models/textnet/test_modeling_textnet.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
