# Documentation for `src/transformers/models/kyutai_speech_to_text/convert_kyutai_speech_to_text_to_hf.py`

## File Metadata

- **Full Path**: `src/transformers/models/kyutai_speech_to_text/convert_kyutai_speech_to_text_to_hf.py`
- **File Size**: 13,363 bytes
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

import safetensors.torch
import sentencepiece
import torch

from transformers import (
    KyutaiSpeechToTextConfig,
    KyutaiSpeechToTextFeatureExtractor,
    KyutaiSpeechToTextForConditionalGeneration,
    KyutaiSpeechToTextProcessor,
    PreTrainedTokenizerFast,
)
from transformers.convert_slow_tokenizer import MoshiConverter
from transformers.utils.hub import cached_file


# fmt: off
MOSHI_ORIGINAL_TO_CONVERTED_KEY_MAPPING = {
    r"out_norm":                                                r"norm",
    r"gating\.linear_in":                              r"mlp.fc1",
    r"gating\.linear_out":                             r"mlp.fc2",
    r"self_attn\.out_proj":                r"self_attn.o_proj.linear",
    r"norm1":                                      r"input_layernorm",
    r"norm2":                              r"post_attention_layernorm",
    r"layer_scale_1":                          r"self_attn_layer_scale",
    r"layer_scale_2":                             r"mlp_layer_scale",
    r"alpha":                                              r"weight",
}
# fmt: on


# fmt: off
MIMI_ORIGINAL_TO_CONVERTED_KEY_MAPPING = {
    r"conv\.conv\.conv": "conv",
    r"convtr\.convtr\.convtr": "conv",
    r"conv\.conv": "conv",
    r"convtr\.convtr": "conv",
    r"quantizer\.rvq_first\.vq": "quantizer.semantic_residual_vector_quantizer",
    r"quantizer\.rvq_first": "quantizer.semantic_residual_vector_quantizer",
    r"quantizer\.rvq_rest\.vq": "quantizer.acoustic_residual_vector_quantizer",
    r"quantizer\.rvq_rest": "quantizer.acoustic_residual_vector_quantizer",
    r"_codebook": "codebook",
    r"_initialized": "initialized",
    r"embedding_sum": "embed_sum",
    r"encoder\.model": "encoder.layers",
    r"decoder\.model": "decoder.layers",
    r"encoder_transformer\.transformer": "encoder_transformer",
    r"decoder_transformer\.transformer": "decoder_transformer",
    r"linear1": "mlp.fc1",
    r"linear2": "mlp.fc2",
    r"self_attn\.out_proj": "self_attn.o_proj",
    r"norm1": "input_layernorm",
    r"norm2": "post_attention_layernorm",
    r"layer_scale_1": "self_attn_layer_scale",
    r"layer_scale_2": "mlp_layer_scale",
}
# fmt: on


def permute_for_rope(input_tensor, n_heads, dim1, dim2):
    """
    When you go from the complex ROPE formulation to sin and cos one, you need
    to permute the query and key weights (to avoid doing it on the fly)
    """
    return input_tensor.view(n_heads, dim1 // n_heads // 2, 2, dim2).transpose(1, 2).reshape(dim1, dim2)


def convert_key(key, mapping):
    for pattern, replacement in mapping.items():
        key = re.sub(pattern, replacement, key)
    return key


def convert_kyutai_speech_to_text_state_dict(state_dict, config, unwanted_prefix="transformer."):
    hidden_size = config.hidden_size
    head_dim = config.head_dim
    num_heads = int(config.hidden_size // config.head_dim)
    num_key_value_heads = config.num_key_value_heads
    key_value_head_dim = config.num_key_value_heads * head_dim

    # concat embeddings
    embed_tokens_weight = []
    for i in range(32):
        embed_tokens_weight.append(state_dict.pop(f"emb.{i}.weight"))

    embed_tokens_weight = torch.cat(embed_tokens_weight, dim=0)
    embed_tokens_weight = torch.cat([state_dict.pop("text_emb.weight"), embed_tokens_weight])
    embed_tokens_weight = torch.cat([embed_tokens_weight, torch.zeros(1, config.hidden_size)], dim=0)
    state_dict["embed_tokens.embed_tokens.weight"] = embed_tokens_weight

    for key, value in list(state_dict.items()):
        if unwanted_prefix is not None and unwanted_prefix in key:
            new_key = key[len(unwanted_prefix) :]
        else:
            new_key = key

        new_key = convert_key(new_key, MOSHI_ORIGINAL_TO_CONVERTED_KEY_MAPPING)

        # Post-process the current_parameter.
        if "alpha" in key:
            state_dict[key] = state_dict[key].squeeze()

        if "in_proj_weight" in new_key:
            # split qkv into query key and value
            mixed_qkv = state_dict.pop(key)
            qkv_dim = mixed_qkv.size(0) // 3

            query_layer = mixed_qkv[:qkv_dim]
            key_layer = mixed_qkv[qkv_dim : qkv_dim * 2]
            value_layer = mixed_qkv[qkv_dim * 2 :]
            state_dict[new_key.replace("in_proj_weight", "q_proj.linear.weight")] = permute_for_rope(
                query_layer, num_heads, hidden_size, hidden_size
            )
            state_dict[new_key.replace("in_proj_weight", "k_proj.linear.weight")] = permute_for_rope(
                key_layer, num_key_value_heads, key_value_head_dim, hidden_size
            )

            state_dict[new_key.replace("in_proj_weight", "v_proj.linear.weight")] = value_layer
        else:
            state_dict[new_key] = state_dict.pop(key)

    return state_dict


def convert_mimi_state_dict(state_dict, config, unwanted_prefix=None):
    hidden_size = config.hidden_size
    head_dim = config.head_dim
    num_heads = int(config.hidden_size // config.head_dim)
    num_key_value_heads = config.num_key_value_heads
    key_value_head_dim = config.num_key_value_heads * head_dim

    for key, value in list(state_dict.items()):
        if unwanted_prefix is not None and unwanted_prefix in key:
            new_key = key[len(unwanted_prefix) :]
        else:
            new_key = key

        new_key = convert_key(new_key, MIMI_ORIGINAL_TO_CONVERTED_KEY_MAPPING)

        if "in_proj_weight" in new_key:
            # split qkv into query key and value
            mixed_qkv = state_dict.pop(key)
            qkv_dim = mixed_qkv.size(0) // 3

            query_layer = mixed_qkv[:qkv_dim]
            key_layer = mixed_qkv[qkv_dim : qkv_dim * 2]
            value_layer = mixed_qkv[qkv_dim * 2 :]

            state_dict[new_key.replace("in_proj_weight", "q_proj.weight")] = permute_for_rope(
                query_layer, num_heads, hidden_size, hidden_size
            )
            state_dict[new_key.replace("in_proj_weight", "k_proj.weight")] = permute_for_rope(
                key_layer, num_key_value_heads, key_value_head_dim, hidden_size
            )
            state_dict[new_key.replace("in_proj_weight", "v_proj.weight")] = value_layer
        else:
            state_dict[new_key] = state_dict.pop(key)

    return state_dict


def write_model(
    input_path_or_repo,
    model_name,
    codec_model_path_or_repo,
    codec_model_name,
    output_dir,
    safe_serialization=True,
    unwanted_prefix="transformer.",
):
    print("Converting the model.")
    os.makedirs(output_dir, exist_ok=True)

    config = KyutaiSpeechToTextConfig(
        vocab_size=8001,
        max_position_embeddings=375,
        num_hidden_layers=16,
        num_attention_heads=16,
        num_key_value_heads=16,
        head_dim=128,
    )
```

*Note: Showing first 200 lines of 383 total lines. See original file for complete content.*

## High-Level Overview

This file `convert_kyutai_speech_to_text_to_hf.py` is located at `src/transformers/models/kyutai_speech_to_text` in the Hugging Face Transformers repository.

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
- `import safetensors.torch`
- `import sentencepiece`
- `import torch`
- `from transformers import (`
- `from transformers.convert_slow_tokenizer import MoshiConverter`
- `from transformers.utils.hub import cached_file`

These imports indicate dependencies on other modules and libraries.

### Functions Defined

This file defines the following functions:

- **`permute_for_rope()`**: Function providing specific functionality
- **`convert_key()`**: Function providing specific functionality
- **`convert_kyutai_speech_to_text_state_dict()`**: Function providing specific functionality
- **`convert_mimi_state_dict()`**: Function providing specific functionality
- **`write_model()`**: Function providing specific functionality
- **`write_processor()`**: Function providing specific functionality
- **`main()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.kyutai_speech_to_text.convert_kyutai_speech_to_text_to_hf import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/kyutai_speech_to_text/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 383
- **File Size**: 13,363 bytes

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
4. Verify code coverage with: `pytest --cov=convert_kyutai_speech_to_text_to_hf`

## Related Files

- See `src/transformers/models/kyutai_speech_to_text/index.md` for an index of related files in this folder
- See `src/transformers/models/kyutai_speech_to_text/doc.md` for folder-level documentation
- See `src/transformers/models/kyutai_speech_to_text/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`convert_kyutai_speech_to_text_to_hf.py_kw.md`](./convert_kyutai_speech_to_text_to_hf.py_kw.md)
- **Original source**: `../../src/transformers/models/kyutai_speech_to_text/convert_kyutai_speech_to_text_to_hf.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
