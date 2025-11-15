# Documentation for `src/transformers/models/csm/convert_csm.py`

## File Metadata

- **Full Path**: `src/transformers/models/csm/convert_csm.py`
- **File Size**: 13,765 bytes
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

import argparse
import gc
import os
import re

import torch
from tokenizers.processors import TemplateProcessing

from transformers import (
    AutoFeatureExtractor,
    AutoTokenizer,
    CsmConfig,
    CsmDepthDecoderConfig,
    CsmForConditionalGeneration,
    CsmProcessor,
    MimiModel,
)
from transformers.utils.hub import cached_file


# fmt: off
ORIGINAL_TO_CONVERTED_KEY_MAPPING = {
    r"backbone\.layers\.(\d+)":                r"backbone_model.layers.\1",
    r"decoder\.layers\.(\d+)":            r"depth_decoder.model.layers.\1",

    r"attn":                                                  r"self_attn",
    r"output_proj":                                              r"o_proj",
    r"w1":                                                    r"gate_proj",
    r"w2":                                                    r"down_proj",
    r"w3":                                                      r"up_proj",

    r"text_embeddings":   r"embed_text_tokens",
    r"audio_embeddings": r"backbone_model.embed_tokens.embed_audio_tokens",

    r"codebook0_head":                                          r"lm_head",
    r"audio_head":                  r"depth_decoder.codebooks_head.weight",
    r"projection":          r"depth_decoder.model.inputs_embeds_projector",

    r"sa_norm.scale":                            r"input_layernorm.weight",
    r"mlp_norm.scale":                  r"post_attention_layernorm.weight",
    r"decoder.norm.scale":              r"depth_decoder.model.norm.weight",
    r"backbone.norm.scale":                  r"backbone_model.norm.weight",
}
# fmt: on


def permute_for_rope(input_tensor, n_heads, dim1, dim2):
    """
    When you go from the complex ROPE formulation to sin and cos one, you need
    to permute the query and key weights (to avoid doing it on the fly)
    """
    input_tensor = input_tensor.reshape(dim1, dim2)
    input_tensor = input_tensor.view(n_heads, dim1 // n_heads // 2, 2, dim2)
    input_tensor = input_tensor.transpose(1, 2).reshape(dim1, dim2)
    return input_tensor


def convert_key(key, mapping):
    for pattern, replacement in mapping.items():
        key = re.sub(pattern, replacement, key)
    return key


def write_model(
    input_path_or_repo,
    model_name,
    codec_model_path_or_repo,
    output_dir,
    safe_serialization=True,
):
    print("Converting the model.")
    os.makedirs(output_dir, exist_ok=True)

    codec_model = MimiModel.from_pretrained(codec_model_path_or_repo)
    codec_model.config._attn_implementation_autoset = False

    # prepare rope scaling args: the model uses originally
    # 1 - for the depth decoder
    # rope_theta=500000,
    # rope_parameters={
    # 	"factor": 32.0,
    # 	"high_freq_factor": 4.0,
    # 	"low_freq_factor": 1.0,
    # 	"original_max_position_embeddings": 8192,
    # 	"rope_type": "llama3",
    # },
    # 2 - for the backbone
    # rope_theta=500000,
    # rope_parameters={
    # 	"factor": 32.0,
    # 	"high_freq_factor": 4.0,
    # 	"low_freq_factor": 1.0,
    # 	"original_max_position_embeddings": 8192,
    # 	"rope_type": "llama3",
    # },
    #
    # Yet we want to use max_position_embeddings=32, resp. 2048
    # This will throw warning as we would have original_max_position_embeddings >= max_position_embeddings
    # Therefore, we convert values to equivalent ones

    depth_decoder_config = CsmDepthDecoderConfig(
        rope_parameters={
            "factor": 32.0,
            "high_freq_factor": 0.0078125,
            "low_freq_factor": 0.001953125,
            "original_max_position_embeddings": 16,
            "rope_type": "llama3",
        },
    )

    config = CsmConfig(
        codec_config=codec_model.config,
        depth_decoder_config=depth_decoder_config,
        rope_parameters={
            "factor": 32.0,
            "high_freq_factor": 0.5,
            "low_freq_factor": 0.125,
            "original_max_position_embeddings": 1024,
            "rope_type": "llama3",
        },
    )

    params = {
        "backbone": {
            "num_attention_heads": config.num_attention_heads,
            "num_key_value_heads": config.num_key_value_heads,
            "dim_per_head": config.head_dim,
            "key_value_dim": config.head_dim * config.num_key_value_heads,
            "dim": config.hidden_size,
        },
        "depth_decoder": {
            "num_attention_heads": config.depth_decoder_config.num_attention_heads,
            "num_key_value_heads": config.depth_decoder_config.num_key_value_heads,
            "dim_per_head": config.depth_decoder_config.head_dim,
            "key_value_dim": config.depth_decoder_config.head_dim * config.depth_decoder_config.num_key_value_heads,
            "dim": config.depth_decoder_config.hidden_size,
        },
    }

    model_path = cached_file(
        input_path_or_repo,
        model_name,
    )
    print(f"Fetching all parameters from the checkpoint at {model_path}...")
    loaded = torch.load(model_path, map_location="cpu")

    print("Converting model...")
    state_dict = {}

    # -----------------------
    # convert parameter names
    # -----------------------

    # Add codec_model. prefix to every key in the codec model state dict
    codec_state_dict = {f"codec_model.{k}": v for k, v in codec_model.state_dict().items()}
    state_dict.update(codec_state_dict)

    for key, value in loaded.items():
        new_key = convert_key(key, ORIGINAL_TO_CONVERTED_KEY_MAPPING)
        current_parameter = value

        # Post-process the current_parameter.
        if re.search("(k|q)_proj.weight", new_key):
            params_keys = "backbone" if "backbone" in new_key else "depth_decoder"
            if "q_proj" in new_key:
                num_heads = params[params_keys]["num_attention_heads"]
                dim_per_head = params[params_keys]["dim_per_head"]
                param_dim = params[params_keys]["dim"]
                dim = params[params_keys]["dim"]
            else:
                num_heads = params[params_keys]["num_key_value_heads"]
                dim_per_head = params[params_keys]["dim_per_head"]
                param_dim = params[params_keys]["key_value_dim"]
                dim = params[params_keys]["dim"]

            current_parameter = permute_for_rope(value, num_heads, param_dim, dim)
            state_dict[new_key] = current_parameter.reshape(num_heads * dim_per_head, dim)

        state_dict[new_key] = current_parameter

    # add the depth decoder embed audio tokens weights, latter tied to the backbone embed audio tokens weights
    state_dict["depth_decoder.model.embed_tokens.weight"] = state_dict[
        "backbone_model.embed_tokens.embed_audio_tokens.weight"
    ].clone()
    del loaded
```

*Note: Showing first 200 lines of 340 total lines. See original file for complete content.*

## High-Level Overview

This file `convert_csm.py` is located at `src/transformers/models/csm` in the Hugging Face Transformers repository.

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
- `from tokenizers.processors import TemplateProcessing`
- `from transformers import (`
- `from transformers.utils.hub import cached_file`

These imports indicate dependencies on other modules and libraries.

### Functions Defined

This file defines the following functions:

- **`permute_for_rope()`**: Function providing specific functionality
- **`convert_key()`**: Function providing specific functionality
- **`write_model()`**: Function providing specific functionality
- **`write_tokenizer()`**: Function providing specific functionality
- **`write_processor()`**: Function providing specific functionality
- **`main()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.csm.convert_csm import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/csm/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 340
- **File Size**: 13,765 bytes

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
4. Verify code coverage with: `pytest --cov=convert_csm`

## Related Files

- See `src/transformers/models/csm/index.md` for an index of related files in this folder
- See `src/transformers/models/csm/doc.md` for folder-level documentation
- See `src/transformers/models/csm/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`convert_csm.py_kw.md`](./convert_csm.py_kw.md)
- **Original source**: `../../src/transformers/models/csm/convert_csm.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
