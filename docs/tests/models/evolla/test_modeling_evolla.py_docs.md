# Documentation for `tests/models/evolla/test_modeling_evolla.py`

## File Metadata

- **Full Path**: `tests/models/evolla/test_modeling_evolla.py`
- **File Size**: 15,015 bytes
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
"""Testing suite for the PyTorch Evolla model."""

import unittest
from functools import cached_property

from parameterized import parameterized

from transformers import BitsAndBytesConfig, EvollaConfig, is_torch_available
from transformers.testing_utils import (
    TestCasePlus,
    require_bitsandbytes,
    require_torch,
    slow,
    torch_device,
)

from ...test_configuration_common import ConfigTester
from ...test_modeling_common import (
    TEST_EAGER_MATCHES_SDPA_INFERENCE_PARAMETERIZATION,
    ModelTesterMixin,
    ids_tensor,
    random_attention_mask,
)
from ...test_pipeline_mixin import PipelineTesterMixin


if is_torch_available():
    import torch

    from transformers import EvollaForProteinText2Text, EvollaModel, EvollaProcessor


class EvollaModelTester:
    def __init__(
        self,
        parent,
        batch_size=1,
        is_training=False,
        text_seq_length=20,
        text_vocab_size=100,
        protein_seq_length=10,
        protein_vocab_size=20,
        hidden_size=4,  # llama hidden size
        intermediate_size=7,  # llama intermediate size
        num_hidden_layers=1,  # llama hidden layers
        num_attention_heads=2,  # llama attention heads
        num_key_value_heads=2,  # llama key value heads
        protein_hidden_size=8,  # protein encoder hidden size
        protein_num_hidden_layers=1,  # protein encoder hidden layers
        protein_num_attention_heads=4,  # protein encoder attention heads
        protein_intermediate_size=11,  # protein encoder intermediate size
        resampler_num_latents=7,  # sequence compressor num latents
        resampler_ff_mult=1,  # sequence compressor ff mult
        resampler_depth=2,  # sequence compressor depth
        resampler_dim_head=4,  # sequence compressor dim head
        resampler_heads=2,  # sequence compressor heads
        aligner_num_add_layers=1,  # sequence aligner num add layers
        aligner_ffn_mult=1,  # sequence aligner ffn mult
        use_input_mask=True,
    ):
        self.parent = parent
        self.batch_size = batch_size
        self.protein_seq_length = protein_seq_length
        self.protein_vocab_size = protein_vocab_size
        self.text_seq_length = text_seq_length
        self.text_vocab_size = text_vocab_size
        self.seq_length = text_seq_length

        self.hidden_size = hidden_size
        self.intermediate_size = intermediate_size
        self.num_hidden_layers = num_hidden_layers
        self.num_attention_heads = num_attention_heads
        self.num_key_value_heads = num_key_value_heads
        self.protein_hidden_size = protein_hidden_size
        self.protein_num_hidden_layers = protein_num_hidden_layers
        self.protein_num_attention_heads = protein_num_attention_heads
        self.protein_intermediate_size = protein_intermediate_size

        self.resampler_num_latents = resampler_num_latents
        self.resampler_ff_mult = resampler_ff_mult
        self.resampler_depth = resampler_depth
        self.resampler_dim_head = resampler_dim_head
        self.resampler_heads = resampler_heads

        self.aligner_num_add_layers = aligner_num_add_layers
        self.aligner_ffn_mult = aligner_ffn_mult

        self.use_input_mask = use_input_mask
        self.is_training = is_training

    @property
    def is_encoder_decoder(self):
        return False

    def prepare_config_and_inputs(self, num_proteins=None):
        batch_size = num_proteins if num_proteins is not None else self.batch_size
        text_input_ids = ids_tensor([batch_size, self.text_seq_length], self.text_vocab_size)

        protein_input_ids = ids_tensor([batch_size, self.protein_seq_length], self.protein_vocab_size)

        if self.use_input_mask:
            text_input_mask = random_attention_mask([batch_size, self.text_seq_length])
            protein_input_mask = random_attention_mask([batch_size, self.protein_seq_length])

        config = self.get_config()
        return (config, text_input_ids, text_input_mask, protein_input_ids, protein_input_mask)

    def get_config(self):
        return EvollaConfig(
            protein_encoder_config={
                "vocab_size": self.protein_vocab_size,
                "hidden_size": self.protein_hidden_size,
                "num_hidden_layers": self.protein_num_hidden_layers,
                "num_attention_heads": self.protein_num_attention_heads,
                "intermediate_size": self.protein_intermediate_size,
            },
            vocab_size=self.text_vocab_size,
            hidden_size=self.hidden_size,
            intermediate_size=self.intermediate_size,
            num_hidden_layers=self.num_hidden_layers,
            num_attention_heads=self.num_attention_heads,
            num_key_value_heads=self.num_key_value_heads,
            aligner_ffn_mult=self.aligner_ffn_mult,
            aligner_num_add_layers=self.aligner_num_add_layers,
            resampler_depth=self.resampler_depth,
            resampler_dim_head=self.resampler_dim_head,
            resampler_heads=self.resampler_heads,
            resampler_num_latents=self.resampler_num_latents,
            resampler_ff_mult=self.resampler_ff_mult,
        )

    def create_and_check_model(
        self,
        config,
        input_ids,
        input_mask,
        protein_input_ids,
        protein_input_mask,
        batch_size=None,
    ):
        batch_size = batch_size if batch_size is not None else self.batch_size
        model = EvollaModel(config=config)
        model.to(torch_device)
        model.eval()
        result = model(
            input_ids,
            attention_mask=input_mask,
            protein_input_ids=protein_input_ids,
            protein_attention_mask=protein_input_mask,
        )
        self.parent.assertEqual(result.last_hidden_state.shape, (batch_size, input_ids.shape[1], self.hidden_size))

    def create_and_check_model_gen(
        self,
        config,
        input_ids,
        input_mask,
        protein_input_ids,
        protein_input_mask,
    ):
        model = EvollaForProteinText2Text(config)
        model.to(torch_device)
        model.eval()
        model.generate(
            input_ids,
            attention_mask=input_mask,
            protein_input_ids=protein_input_ids,
            protein_attention_mask=protein_input_mask,
            max_length=self.seq_length + 2,
        )

    def prepare_config_and_inputs_for_common(self):
        config_and_inputs = self.prepare_config_and_inputs()
        (config, text_input_ids, text_input_mask, protein_input_ids, protein_input_mask) = config_and_inputs
        inputs_dict = {
            "input_ids": text_input_ids,
            "attention_mask": text_input_mask,
            "protein_input_ids": protein_input_ids,
            "protein_attention_mask": protein_input_mask,
        }
        return config, inputs_dict


@require_torch
class EvollaModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):
    all_model_classes = (EvollaModel, EvollaForProteinText2Text) if is_torch_available() else ()
```

*Note: Showing first 200 lines of 366 total lines. See original file for complete content.*

## High-Level Overview

This file `test_modeling_evolla.py` is located at `tests/models/evolla` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import unittest`
- `from functools import cached_property`
- `from parameterized import parameterized`
- `from transformers import BitsAndBytesConfig, EvollaConfig, is_torch_available`
- `from transformers.testing_utils import (`
- `from ...test_configuration_common import ConfigTester`
- `from ...test_modeling_common import (`
- `from ...test_pipeline_mixin import PipelineTesterMixin`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`EvollaModelTester`**: A class implementing specific functionality
- **`EvollaModelTest`**: A class implementing specific functionality
- **`EvollaModelIntegrationTest`**: A class implementing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from tests.models.evolla.test_modeling_evolla import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `tests/models/evolla/`

This location suggests it contains test code for validation and quality assurance.

## Performance & Complexity

- **Lines of Code**: 366
- **File Size**: 15,015 bytes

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
pytest tests/models/evolla/test_modeling_evolla.py
```

## Related Files

- See `tests/models/evolla/index.md` for an index of related files in this folder
- See `tests/models/evolla/doc.md` for folder-level documentation
- See `tests/models/evolla/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`test_modeling_evolla.py_kw.md`](./test_modeling_evolla.py_kw.md)
- **Original source**: `../../tests/models/evolla/test_modeling_evolla.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
