# Documentation for `tests/models/glpn/test_modeling_glpn.py`

## File Metadata

- **Full Path**: `tests/models/glpn/test_modeling_glpn.py`
- **File Size**: 14,061 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# Copyright 2022 The HuggingFace Inc. team. All rights reserved.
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
"""Testing suite for the PyTorch GLPN model."""

import unittest

from transformers import is_torch_available, is_vision_available
from transformers.testing_utils import require_torch, require_vision, slow, torch_device

from ...test_configuration_common import ConfigTester
from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor
from ...test_pipeline_mixin import PipelineTesterMixin


if is_torch_available():
    import torch

    from transformers import GLPNConfig, GLPNForDepthEstimation, GLPNModel
    from transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES


if is_vision_available():
    from PIL import Image

    from transformers import GLPNImageProcessor


class GLPNConfigTester(ConfigTester):
    def create_and_test_config_common_properties(self):
        config = self.config_class(**self.inputs_dict)
        self.parent.assertTrue(hasattr(config, "hidden_sizes"))
        self.parent.assertTrue(hasattr(config, "num_attention_heads"))
        self.parent.assertTrue(hasattr(config, "num_encoder_blocks"))


class GLPNModelTester:
    def __init__(
        self,
        parent,
        batch_size=13,
        image_size=64,
        num_channels=3,
        num_encoder_blocks=4,
        depths=[2, 2, 2, 2],
        sr_ratios=[8, 4, 2, 1],
        hidden_sizes=[16, 32, 64, 128],
        downsampling_rates=[1, 4, 8, 16],
        num_attention_heads=[1, 2, 4, 8],
        is_training=True,
        use_labels=True,
        hidden_act="gelu",
        hidden_dropout_prob=0.1,
        attention_probs_dropout_prob=0.1,
        initializer_range=0.02,
        decoder_hidden_size=16,
        num_labels=3,
        scope=None,
    ):
        self.parent = parent
        self.batch_size = batch_size
        self.image_size = image_size
        self.num_channels = num_channels
        self.num_encoder_blocks = num_encoder_blocks
        self.sr_ratios = sr_ratios
        self.depths = depths
        self.hidden_sizes = hidden_sizes
        self.downsampling_rates = downsampling_rates
        self.num_attention_heads = num_attention_heads
        self.is_training = is_training
        self.use_labels = use_labels
        self.hidden_act = hidden_act
        self.hidden_dropout_prob = hidden_dropout_prob
        self.attention_probs_dropout_prob = attention_probs_dropout_prob
        self.initializer_range = initializer_range
        self.decoder_hidden_size = decoder_hidden_size
        self.num_labels = num_labels
        self.scope = scope

    def prepare_config_and_inputs(self):
        pixel_values = floats_tensor([self.batch_size, self.num_channels, self.image_size, self.image_size])

        labels = None
        if self.use_labels:
            labels = ids_tensor([self.batch_size, self.image_size, self.image_size], self.num_labels)

        config = self.get_config()
        return config, pixel_values, labels

    def get_config(self):
        return GLPNConfig(
            image_size=self.image_size,
            num_channels=self.num_channels,
            num_encoder_blocks=self.num_encoder_blocks,
            depths=self.depths,
            hidden_sizes=self.hidden_sizes,
            num_attention_heads=self.num_attention_heads,
            hidden_act=self.hidden_act,
            hidden_dropout_prob=self.hidden_dropout_prob,
            attention_probs_dropout_prob=self.attention_probs_dropout_prob,
            initializer_range=self.initializer_range,
            decoder_hidden_size=self.decoder_hidden_size,
        )

    def create_and_check_model(self, config, pixel_values, labels):
        model = GLPNModel(config=config)
        model.to(torch_device)
        model.eval()
        result = model(pixel_values)
        expected_height = expected_width = self.image_size // (self.downsampling_rates[-1] * 2)
        self.parent.assertEqual(
            result.last_hidden_state.shape, (self.batch_size, self.hidden_sizes[-1], expected_height, expected_width)
        )

    def create_and_check_for_depth_estimation(self, config, pixel_values, labels):
        config.num_labels = self.num_labels
        model = GLPNForDepthEstimation(config)
        model.to(torch_device)
        model.eval()
        result = model(pixel_values)
        self.parent.assertEqual(result.predicted_depth.shape, (self.batch_size, self.image_size, self.image_size))
        result = model(pixel_values, labels=labels)
        self.parent.assertEqual(result.predicted_depth.shape, (self.batch_size, self.image_size, self.image_size))

    def prepare_config_and_inputs_for_common(self):
        config_and_inputs = self.prepare_config_and_inputs()
        config, pixel_values, labels = config_and_inputs
        inputs_dict = {"pixel_values": pixel_values}
        return config, inputs_dict


@require_torch
class GLPNModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):
    all_model_classes = (GLPNModel, GLPNForDepthEstimation) if is_torch_available() else ()
    pipeline_model_mapping = (
        {"depth-estimation": GLPNForDepthEstimation, "image-feature-extraction": GLPNModel}
        if is_torch_available()
        else {}
    )

    test_resize_embeddings = False
    test_torch_exportable = True

    def setUp(self):
        self.model_tester = GLPNModelTester(self)
        self.config_tester = GLPNConfigTester(self, config_class=GLPNConfig)

    def test_config(self):
        self.config_tester.run_common_tests()

    def test_model(self):
        config_and_inputs = self.model_tester.prepare_config_and_inputs()
        self.model_tester.create_and_check_model(*config_and_inputs)

    def test_batching_equivalence(self, atol=3e-4, rtol=3e-4):
        super().test_batching_equivalence(atol=atol, rtol=rtol)

    def test_for_depth_estimation(self):
        config_and_inputs = self.model_tester.prepare_config_and_inputs()
        self.model_tester.create_and_check_for_depth_estimation(*config_and_inputs)

    @unittest.skip(reason="GLPN does not use inputs_embeds")
    def test_inputs_embeds(self):
        pass

    @unittest.skip(reason="GLPN does not have get_input_embeddings method and get_output_embeddings methods")
    def test_model_get_set_embeddings(self):
        pass

    def test_attention_outputs(self):
        config, inputs_dict = self.model_tester.prepare_config_and_inputs_for_common()
        config.return_dict = True

        for model_class in self.all_model_classes:
            inputs_dict["output_attentions"] = True
            inputs_dict["output_hidden_states"] = False
            config.return_dict = True
            model = model_class._from_config(config, attn_implementation="eager")
            config = model.config
            model.to(torch_device)
            model.eval()
            with torch.no_grad():
                outputs = model(**self._prepare_for_class(inputs_dict, model_class))
            attentions = outputs.attentions

            expected_num_attentions = sum(self.model_tester.depths)
            self.assertEqual(len(attentions), expected_num_attentions)

            # check that output_attentions also work using config
            del inputs_dict["output_attentions"]
```

*Note: Showing first 200 lines of 348 total lines. See original file for complete content.*

## High-Level Overview

This file `test_modeling_glpn.py` is located at `tests/models/glpn` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import unittest`
- `from transformers import is_torch_available, is_vision_available`
- `from transformers.testing_utils import require_torch, require_vision, slow, torch_device`
- `from ...test_configuration_common import ConfigTester`
- `from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor`
- `from ...test_pipeline_mixin import PipelineTesterMixin`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`GLPNConfigTester`**: A class implementing specific functionality
- **`GLPNModelTester`**: A class implementing specific functionality
- **`GLPNModelTest`**: A class implementing specific functionality
- **`GLPNModelIntegrationTest`**: A class implementing specific functionality

### Functions Defined

This file defines the following functions:

- **`prepare_img()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from tests.models.glpn.test_modeling_glpn import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `tests/models/glpn/`

This location suggests it contains test code for validation and quality assurance.

## Performance & Complexity

- **Lines of Code**: 348
- **File Size**: 14,061 bytes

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
pytest tests/models/glpn/test_modeling_glpn.py
```

## Related Files

- See `tests/models/glpn/index.md` for an index of related files in this folder
- See `tests/models/glpn/doc.md` for folder-level documentation
- See `tests/models/glpn/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`test_modeling_glpn.py_kw.md`](./test_modeling_glpn.py_kw.md)
- **Original source**: `../../tests/models/glpn/test_modeling_glpn.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
