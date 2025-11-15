# Documentation for `src/transformers/models/superglue/convert_superglue_to_hf.py`

## File Metadata

- **Full Path**: `src/transformers/models/superglue/convert_superglue_to_hf.py`
- **File Size**: 13,094 bytes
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
import argparse
import gc
import os
import re

import torch
from datasets import load_dataset

from transformers import (
    AutoModelForKeypointDetection,
    SuperGlueConfig,
    SuperGlueForKeypointMatching,
    SuperGlueImageProcessor,
)


def prepare_imgs():
    dataset = load_dataset("hf-internal-testing/image-matching-test-dataset", split="train")
    image1 = dataset[0]["image"]
    image2 = dataset[1]["image"]
    image3 = dataset[2]["image"]
    return [[image1, image2], [image3, image2]]


def verify_model_outputs(model, model_name, device):
    images = prepare_imgs()
    preprocessor = SuperGlueImageProcessor()
    inputs = preprocessor(images=images, return_tensors="pt").to(device)
    model.to(device)
    with torch.no_grad():
        outputs = model(**inputs, output_hidden_states=True, output_attentions=True)

    predicted_matches_values = outputs.matches[0, 0, :10]
    predicted_matching_scores_values = outputs.matching_scores[0, 0, :10]

    predicted_number_of_matches = torch.sum(outputs.matches[0][0] != -1).item()

    if "outdoor" in model_name:
        expected_max_number_keypoints = 865
        expected_matches_shape = torch.Size((len(images), 2, expected_max_number_keypoints))
        expected_matching_scores_shape = torch.Size((len(images), 2, expected_max_number_keypoints))

        expected_matches_values = torch.tensor(
            [125, 630, 137, 138, 136, 143, 135, -1, -1, 153], dtype=torch.int64, device=device
        )
        expected_matching_scores_values = torch.tensor(
            [0.9899, 0.0033, 0.9897, 0.9889, 0.9879, 0.7464, 0.7109, 0, 0, 0.9841], device=device
        )

        expected_number_of_matches = 281
    elif "indoor" in model_name:
        expected_max_number_keypoints = 865
        expected_matches_shape = torch.Size((len(images), 2, expected_max_number_keypoints))
        expected_matching_scores_shape = torch.Size((len(images), 2, expected_max_number_keypoints))

        expected_matches_values = torch.tensor(
            [125, 144, 137, 138, 136, 155, 135, -1, -1, 153], dtype=torch.int64, device=device
        )
        expected_matching_scores_values = torch.tensor(
            [0.9694, 0.0010, 0.9006, 0.8753, 0.8521, 0.5688, 0.6321, 0.0, 0.0, 0.7235], device=device
        )

        expected_number_of_matches = 282

    assert outputs.matches.shape == expected_matches_shape
    assert outputs.matching_scores.shape == expected_matching_scores_shape

    assert torch.allclose(predicted_matches_values, expected_matches_values, atol=1e-4)
    assert torch.allclose(predicted_matching_scores_values, expected_matching_scores_values, atol=1e-4)

    assert predicted_number_of_matches == expected_number_of_matches


ORIGINAL_TO_CONVERTED_KEY_MAPPING = {
    r"kenc.encoder.(\d+)": r"keypoint_encoder.encoder.\1.old",
    r"gnn.layers.(\d+).attn.proj.0": r"gnn.layers.\1.attention.self.query",
    r"gnn.layers.(\d+).attn.proj.1": r"gnn.layers.\1.attention.self.key",
    r"gnn.layers.(\d+).attn.proj.2": r"gnn.layers.\1.attention.self.value",
    r"gnn.layers.(\d+).attn.merge": r"gnn.layers.\1.attention.output.dense",
    r"gnn.layers.(\d+).mlp.0": r"gnn.layers.\1.mlp.0.linear",
    r"gnn.layers.(\d+).mlp.1": r"gnn.layers.\1.mlp.0.batch_norm",
    r"gnn.layers.(\d+).mlp.3": r"gnn.layers.\1.mlp.1",
    r"final_proj": r"final_projection.final_proj",
}


def convert_old_keys_to_new_keys(state_dict_keys: list[str], conversion_mapping=ORIGINAL_TO_CONVERTED_KEY_MAPPING):
    """
    This function should be applied only once, on the concatenated keys to efficiently rename using
    the key mappings.
    """
    output_dict = {}
    if state_dict_keys is not None:
        old_text = "\n".join(state_dict_keys)
        new_text = old_text
        for pattern, replacement in conversion_mapping.items():
            if replacement is None:
                new_text = re.sub(pattern, "", new_text)  # an empty line
                continue
            new_text = re.sub(pattern, replacement, new_text)
        output_dict = dict(zip(old_text.split("\n"), new_text.split("\n")))
    return output_dict


def replace_state_dict_keys(all_keys, new_keys, original_state_dict):
    state_dict = {}
    for key in all_keys:
        new_key = new_keys[key]
        state_dict[new_key] = original_state_dict.pop(key).contiguous().clone()
    return state_dict


def convert_state_dict(state_dict, config):
    converted_to_final_key_mapping = {}

    def convert_conv_to_linear(keys):
        for key in keys:
            state_dict[key] = state_dict[key].squeeze(-1)

    def qkv_permute_weights_and_biases(keys, num_heads=4):
        for key in keys:
            tensor = state_dict[key]
            shape = tensor.shape
            dim_out = shape[0]
            if len(shape) == 2:
                dim_in = shape[1]
                tensor = (
                    tensor.reshape(dim_out // num_heads, num_heads, dim_in).permute(1, 0, 2).reshape(dim_out, dim_in)
                )
            if len(shape) == 1:
                tensor = tensor.reshape(dim_out // num_heads, num_heads).permute(1, 0).reshape(dim_out)
            state_dict[key] = tensor

    def output_permute_weights(keys, num_heads=4):
        for key in keys:
            tensor = state_dict[key]
            dim_in = tensor.shape[1]
            dim_out = tensor.shape[0]
            tensor = tensor.reshape(dim_out, dim_in // num_heads, num_heads).permute(0, 2, 1).reshape(dim_out, dim_in)
            state_dict[key] = tensor

    conv_keys = []
    qkv_permute_keys = []
    output_permute_keys = []
    # Keypoint Encoder
    keypoint_encoder_key = "keypoint_encoder.encoder"
    for i in range(1, len(config.keypoint_encoder_sizes) + 2):
        old_conv_key = f"{keypoint_encoder_key}.{(i - 1) * 3}.old"
        new_index = i - 1
        new_conv_key = f"{keypoint_encoder_key}.{new_index}."
        if i < len(config.keypoint_encoder_sizes) + 1:
            new_conv_key = f"{new_conv_key}linear."
        converted_to_final_key_mapping[rf"{old_conv_key}\."] = new_conv_key
        if i < len(config.keypoint_encoder_sizes) + 1:
            old_batch_norm_key = f"{keypoint_encoder_key}.{(i - 1) * 3 + 1}.old"
            new_batch_norm_key = f"{keypoint_encoder_key}.{new_index}.batch_norm."
            converted_to_final_key_mapping[rf"{old_batch_norm_key}\."] = new_batch_norm_key

        conv_keys.append(f"{old_conv_key}.weight")

    # Attentional GNN
    for i in range(len(config.gnn_layers_types)):
        gnn_layer_key = f"gnn.layers.{i}"
        ## Attention
        attention_key = f"{gnn_layer_key}.attention"
        conv_keys.extend(
            [
                f"{attention_key}.self.query.weight",
                f"{attention_key}.self.key.weight",
                f"{attention_key}.self.value.weight",
                f"{attention_key}.output.dense.weight",
            ]
        )
        qkv_permute_keys.extend(
            [
                f"{attention_key}.self.query.weight",
                f"{attention_key}.self.key.weight",
                f"{attention_key}.self.value.weight",
                f"{attention_key}.self.query.bias",
                f"{attention_key}.self.key.bias",
                f"{attention_key}.self.value.bias",
            ]
        )
        output_permute_keys.append(f"{attention_key}.output.dense.weight")

        ## MLP
        conv_keys.extend([f"{gnn_layer_key}.mlp.0.linear.weight", f"{gnn_layer_key}.mlp.1.weight"])
```

*Note: Showing first 200 lines of 342 total lines. See original file for complete content.*

## High-Level Overview

This file `convert_superglue_to_hf.py` is located at `src/transformers/models/superglue` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import argparse`
- `import gc`
- `import os`
- `import re`
- `import torch`
- `from datasets import load_dataset`
- `from transformers import (`

These imports indicate dependencies on other modules and libraries.

### Functions Defined

This file defines the following functions:

- **`prepare_imgs()`**: Function providing specific functionality
- **`verify_model_outputs()`**: Function providing specific functionality
- **`convert_old_keys_to_new_keys()`**: Function providing specific functionality
- **`replace_state_dict_keys()`**: Function providing specific functionality
- **`convert_state_dict()`**: Function providing specific functionality
- **`add_keypoint_detector_state_dict()`**: Function providing specific functionality
- **`write_model()`**: Function providing specific functionality
- **`write_image_processor()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.superglue.convert_superglue_to_hf import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/superglue/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 342
- **File Size**: 13,094 bytes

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
4. Verify code coverage with: `pytest --cov=convert_superglue_to_hf`

## Related Files

- See `src/transformers/models/superglue/index.md` for an index of related files in this folder
- See `src/transformers/models/superglue/doc.md` for folder-level documentation
- See `src/transformers/models/superglue/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`convert_superglue_to_hf.py_kw.md`](./convert_superglue_to_hf.py_kw.md)
- **Original source**: `../../src/transformers/models/superglue/convert_superglue_to_hf.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
