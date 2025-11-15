# Documentation for `tests/models/ovis2/test_modeling_ovis2.py`

## File Metadata

- **Full Path**: `tests/models/ovis2/test_modeling_ovis2.py`
- **File Size**: 13,884 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# coding=utf-8
# Copyright 2025 The HuggingFace Inc. team. All rights reserved.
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

import unittest

import requests

from transformers import (
    AutoProcessor,
    Ovis2Config,
    Ovis2ForConditionalGeneration,
    Ovis2Model,
    is_torch_available,
    is_vision_available,
)
from transformers.testing_utils import (
    cleanup,
    require_torch,
    slow,
    torch_device,
)

from ...generation.test_utils import GenerationTesterMixin
from ...test_configuration_common import ConfigTester
from ...test_modeling_common import (
    ModelTesterMixin,
    floats_tensor,
    ids_tensor,
)


if is_torch_available():
    import torch


if is_vision_available():
    from PIL import Image


class Ovis2VisionText2TextModelTester:
    def __init__(
        self,
        parent,
        seq_length=7,
        text_config={
            "model_type": "qwen2",
            "seq_length": 7,
            "is_training": True,
            "use_labels": True,
            "vocab_size": 99,
            "hidden_size": 64,
            "num_hidden_layers": 2,
            "num_attention_heads": 4,
            "num_key_value_heads": 4,
            "intermediate_size": 54,
            "hidden_act": "gelu",
            "max_position_embeddings": 580,
            "initializer_range": 0.02,
            "num_labels": 3,
            "pad_token_id": 0,
        },
        is_training=True,
        vision_config={
            "image_size": 32,
            "patch_size": 8,
            "num_channels": 3,
            "hidden_size": 64,
            "vocab_size": 99,
            "num_hidden_layers": 2,
            "num_attention_heads": 4,
            "intermediate_size": 54,
            "attention_dropout": 0.0,
            "hidden_act": "silu",
            "qkv_bias": False,
            "hidden_stride": 2,
            "tokenize_function": "softmax",
        },
        image_token_id=1,
        visual_indicator_token_ids=[],
        vocab_size=99,
        hidden_size=64,
        ignore_id=-100,
    ):
        self.parent = parent
        self.text_config = text_config
        self.vision_config = vision_config
        self.image_token_id = image_token_id
        self.visual_indicator_token_ids = visual_indicator_token_ids
        self.vocab_size = vocab_size
        self.hidden_size = hidden_size
        self.image_seq_length = (
            vision_config["image_size"] // (vision_config["patch_size"] * vision_config["hidden_stride"])
        ) ** 2
        self.seq_length = seq_length + self.image_seq_length
        self.is_training = is_training
        self.num_attention_heads = text_config["num_attention_heads"]

        self.num_hidden_layers = text_config["num_hidden_layers"]
        self.pad_token_id = text_config["pad_token_id"]
        self.ignore_id = ignore_id

        self.batch_size = 3
        self.num_channels = 3

    def get_config(self):
        return Ovis2Config(
            text_config=self.text_config,
            vision_config=self.vision_config,
            image_token_id=self.image_token_id,
            visual_indicator_token_ids=self.visual_indicator_token_ids,
            vocab_size=self.vocab_size,
            hidden_size=self.hidden_size,
        )

    def prepare_config_and_inputs(self):
        pixel_values = floats_tensor(
            [
                self.batch_size,
                self.vision_config["num_channels"],
                self.vision_config["image_size"],
                self.vision_config["image_size"],
            ]
        )
        config = self.get_config()

        return config, pixel_values

    def prepare_config_and_inputs_for_common(self):
        config_and_inputs = self.prepare_config_and_inputs()
        config, pixel_values = config_and_inputs

        vocab_range = self.vocab_size - 2
        input_ids = ids_tensor([self.batch_size, self.seq_length], vocab_range) + 2
        input_ids[:, : self.image_seq_length] = config.image_token_id

        attention_mask = torch.ones(input_ids.shape, dtype=torch.long).to(torch_device)

        labels = torch.zeros((self.batch_size, self.seq_length), dtype=torch.long, device=torch_device)
        labels[:, : self.image_seq_length] = self.ignore_id

        inputs_dict = {
            "pixel_values": pixel_values,
            "input_ids": input_ids,
            "attention_mask": attention_mask,
            "labels": labels,
        }
        return config, inputs_dict


@require_torch
class Ovis2ModelTest(ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):
    """
    Model tester for `Ovis2ForConditionalGeneration`.
    """

    all_model_classes = (
        (
            Ovis2Model,
            Ovis2ForConditionalGeneration,
        )
        if is_torch_available()
        else ()
    )
    pipeline_model_mapping = {"image-text-to-text": Ovis2ForConditionalGeneration} if is_torch_available() else {}
    _is_composite = True

    def setUp(self):
        self.model_tester = Ovis2VisionText2TextModelTester(self)
        self.config_tester = ConfigTester(self, config_class=Ovis2Config, has_text_modality=False)

    def test_config(self):
        self.config_tester.run_common_tests()

    def test_inputs_embeds(self):
        config, inputs_dict = self.model_tester.prepare_config_and_inputs_for_common()

        for model_class in self.all_model_classes:
            model = model_class(config)
            model.to(torch_device)
            model.eval()

            inputs = self._prepare_for_class(inputs_dict, model_class)

            input_ids = inputs["input_ids"]
            del inputs["input_ids"]
            del inputs["pixel_values"]

            wte = model.get_input_embeddings()
```

*Note: Showing first 200 lines of 382 total lines. See original file for complete content.*

## High-Level Overview

This file `test_modeling_ovis2.py` is located at `tests/models/ovis2` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import unittest`
- `import requests`
- `from transformers import (`
- `from transformers.testing_utils import (`
- `from ...generation.test_utils import GenerationTesterMixin`
- `from ...test_configuration_common import ConfigTester`
- `from ...test_modeling_common import (`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`Ovis2VisionText2TextModelTester`**: A class implementing specific functionality
- **`Ovis2ModelTest`**: A class implementing specific functionality
- **`Ovis2IntegrationTest`**: A class implementing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from tests.models.ovis2.test_modeling_ovis2 import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `tests/models/ovis2/`

This location suggests it contains test code for validation and quality assurance.

## Performance & Complexity

- **Lines of Code**: 382
- **File Size**: 13,884 bytes

For Python files, performance characteristics depend on:
- Algorithm complexity in functions
- Data structure choices
- External library dependencies
- I/O operations

Review specific functions for detailed complexity analysis.

## Security & Safety Considerations

**Potential security considerations found:**

- Use of eval() - potential code injection risk
- Potential sensitive data handling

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
pytest tests/models/ovis2/test_modeling_ovis2.py
```

## Related Files

- See `tests/models/ovis2/index.md` for an index of related files in this folder
- See `tests/models/ovis2/doc.md` for folder-level documentation
- See `tests/models/ovis2/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`test_modeling_ovis2.py_kw.md`](./test_modeling_ovis2.py_kw.md)
- **Original source**: `../../tests/models/ovis2/test_modeling_ovis2.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
