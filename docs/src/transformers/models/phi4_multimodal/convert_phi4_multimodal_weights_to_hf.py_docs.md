# Documentation for `src/transformers/models/phi4_multimodal/convert_phi4_multimodal_weights_to_hf.py`

## File Metadata

- **Full Path**: `src/transformers/models/phi4_multimodal/convert_phi4_multimodal_weights_to_hf.py`
- **File Size**: 12,450 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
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
import json
import os
import re

import torch
from peft import LoraConfig
from safetensors.torch import load_file, save_file

from transformers import (
    AutoProcessor,
    Phi4MultimodalAudioConfig,
    Phi4MultimodalConfig,
    Phi4MultimodalFeatureExtractor,
    Phi4MultimodalForCausalLM,
    Phi4MultimodalImageProcessorFast,
    Phi4MultimodalProcessor,
    Phi4MultimodalVisionConfig,
)


CHAT_TEMPLATE = "{% for message in messages %}{{ '<|' + message['role'] + '|>' }}{% if message['content'] is string %}{{ message['content'] }}{% else %}{% for content in message['content'] %}{% if content['type'] == 'image' %}{{ '<|image|>' }}{% elif content['type'] == 'audio' %}{{ '<|audio|>' }}{% elif content['type'] == 'text' %}{{ content['text'] }}{% endif %}{% endfor %}{% endif %}{% if message['role'] == 'system' and 'tools' in message and message['tools'] is not none %}{{ '<|tool|>' + message['tools'] + '<|/tool|>' + '<|end|>' }}{% endif %}{{ '<|end|>' }}{% endfor %}{% if add_generation_prompt %}{{ '<|assistant|>' }}{% else %}{{ eos_token }}{% endif %}"

# fmt: off
STATE_DICT_MAPPING = {
    r"^model.embed_tokens_extend.audio_embed.encoder.encoders.(\d+).feed_forward_(in|out).net.0.linear": r"model.embed_tokens_extend.audio_embed.encoder.encoders.\1.feed_forward_\2.gate_up_proj",
    r"^model.embed_tokens_extend.audio_embed.encoder.encoders.(\d+).feed_forward_(in|out).net.2": r"model.embed_tokens_extend.audio_embed.encoder.encoders.\1.feed_forward_\2.down_proj",

    r"^model.embed_tokens_extend.audio_embed.encoder.encoders.(\d+).self_attn.linear_(q|k|v)": r"model.embed_tokens_extend.audio_embed.encoder.encoders.\1.self_attn.\2_proj",
    r"^model.embed_tokens_extend.audio_embed.encoder.encoders.(\d+).self_attn.linear_out": r"model.embed_tokens_extend.audio_embed.encoder.encoders.\1.self_attn.o_proj",

    r"^model.embed_tokens_extend.image_embed.img_projection.0": r"model.embed_tokens_extend.image_embed.img_projection_up",
    r"^model.embed_tokens_extend.image_embed.img_projection.2": r"model.embed_tokens_extend.image_embed.img_projection_down",

    r"^model.embed_tokens_extend.image_embed.glb_GN": r"model.embed_tokens_extend.image_embed.global_img_feature_extensor",
    r"^model.embed_tokens_extend.image_embed.sub_GN": r"model.embed_tokens_extend.image_embed.sub_img_feature_extensor",

    r"^model.embed_tokens_extend.audio_embed.audio_projection.speech.0": r"model.embed_tokens_extend.audio_embed.up_proj_for_speech",
    r"^model.embed_tokens_extend.audio_embed.audio_projection.speech.2": r"model.embed_tokens_extend.audio_embed.down_proj_for_speech",
    r"^model.embed_tokens_extend.audio_embed.audio_projection.vision.0": r"model.embed_tokens_extend.audio_embed.up_proj_for_vision_speech",
    r"^model.embed_tokens_extend.audio_embed.audio_projection.vision.2": r"model.embed_tokens_extend.audio_embed.down_proj_for_vision_speech",
}
# fmt: on


def map_old_key_to_new(old_key):
    """Map of a key of the original state dict to the equivalent key in HF format"""
    for pattern, replacement in STATE_DICT_MAPPING.items():
        new_key, n_replace = re.subn(pattern, replacement, old_key)
        # Early exit of the loop
        if n_replace > 0:
            return new_key

    # The state dict contains lora keys....
    if "lora" in old_key:
        return None
    # This extracts the original weight before adding the lora adapter
    if "base_layer." in old_key:
        return old_key.replace("base_layer.", "")

    # not part of the key mapping, we keep the original name
    return old_key


def convert_state_dict(original_state_dict: dict):
    """Convert a state dict file."""
    new_dict = {}
    for old_key, tensor in original_state_dict.items():
        new_key = map_old_key_to_new(old_key)
        if new_key is not None:
            new_dict[new_key] = tensor
    return new_dict


def convert_config(original_config: dict):
    # Remove unused args
    original_config.pop("_name_or_path", None)
    original_config.pop("architectures", None)
    original_config.pop("auto_map", None)
    original_config.pop("vision_lora", None)
    original_config.pop("speech_lora", None)
    original_config.pop("transformers_version", None)
    original_config.pop("_attn_implementation", None)

    embd_layer = original_config.pop("embd_layer")
    audio_embd_layer = embd_layer["audio_embd_layer"]
    vision_embd_layer = embd_layer["image_embd_layer"]

    # Keep only some of the subdict
    keep_audio_embd_layer = ["downsample_rate"]
    keep_vision_embd_layer = ["crop_size"]
    audio_embd_layer = {k: v for k, v in audio_embd_layer.items() if k in keep_audio_embd_layer}
    vision_embd_layer = {k: v for k, v in vision_embd_layer.items() if k in keep_vision_embd_layer}

    audio_config = original_config.pop("audio_processor")["config"]
    # remove
    audio_config.pop("activation_checkpointing", None)
    audio_config.pop("cnn_layer_norm", None)
    audio_config.pop("input_layer", None)
    audio_config.pop("batch_norm", None)
    audio_config.pop("encoder_embedding_config", None)
    audio_config.pop("ext_pw_kernel_size", None)
    audio_config.pop("bias_in_glu", None)
    audio_config.pop("causal", None)
    # rename
    audio_config["hidden_size"] = audio_config.pop("attention_dim")
    audio_config["num_attention_heads"] = audio_config.pop("attention_heads")
    audio_config["intermediate_size"] = audio_config.pop("linear_units")
    audio_config["nemo_conv_channels"] = audio_config.pop("nemo_conv_settings")["conv_channels"]
    audio_config["bias_max_distance"] = audio_config.pop("relative_attention_bias_args")["t5_bias_max_distance"]
    # add
    audio_config = {**audio_config, **audio_embd_layer}

    # Create transformers config objects
    audio_config = Phi4MultimodalAudioConfig(**audio_config)
    vision_config = Phi4MultimodalVisionConfig(**vision_embd_layer)

    # Add 2nd eos to config
    original_config["eos_token_id"] = [199999, 200020]

    new_config = Phi4MultimodalConfig(**original_config, vision_config=vision_config, audio_config=audio_config)
    return new_config


def read_json(path):
    with open(path, "r") as f:
        return json.load(f)


def convert_and_write_model(input_dir: str, output_dir: str):
    """Convert the model and save it (this implicitly save the config as well)."""
    original_config = read_json(os.path.join(input_dir, "config.json"))
    config = convert_config(original_config)

    full_state_dict = {}
    shards = [file for file in os.listdir(input_dir) if file.endswith(".safetensors")]
    for shard_file in shards:
        original_state_dict = load_file(os.path.join(input_dir, shard_file))
        new_dict = convert_state_dict(original_state_dict)
        full_state_dict.update(new_dict)

    # Load weights into model and resave them
    with torch.device("meta"):
        model = Phi4MultimodalForCausalLM(config)
    missing, unexpected = model.load_state_dict(full_state_dict, strict=False, assign=True)
    # The lm_head is missing because it's tied
    if missing != ["lm_head.weight"]:
        raise ValueError("Missing keys:\n{missing}")
    if len(unexpected) > 0:
        raise ValueError(f"Unexpected keys:\n{unexpected}")

    model.tie_weights()
    model.save_pretrained(output_dir)


def convert_and_save_processor(input_dir: str, output_dir: str):
    """Convert the processor."""
    original_processor = AutoProcessor.from_pretrained(input_dir, trust_remote_code=True)
    original_processor.tokenizer.extra_special_tokens = {"image_token": "<|image|>", "audio_token": "<|audio|>"}
    # We need to add those temporarily to instantiate the processor
    original_processor.tokenizer.image_token = "<|image|>"
    original_processor.tokenizer.audio_token = "<|audio|>"
    original_processor.tokenizer.image_token_id = 200010
    original_processor.tokenizer.audio_token_id = 200011

    converted_processor = Phi4MultimodalProcessor(
        tokenizer=original_processor.tokenizer,
        image_processor=Phi4MultimodalImageProcessorFast(),
        audio_processor=Phi4MultimodalFeatureExtractor(),
        chat_template=CHAT_TEMPLATE,
    )
    # We remove them before saving to avoid polluting somehow
    del converted_processor.tokenizer.image_token
    del converted_processor.tokenizer.image_token_id
    del converted_processor.tokenizer.audio_token
    del converted_processor.tokenizer.audio_token_id

    # Save the processor
    converted_processor.save_pretrained(output_dir)

    # we need to rename a few tokens but tokenizers doesn't allow doing that programmatically
    # To avoid consufion and manual renaming, the below part load and re-saved each json file
    vocab = json.load(open(f"{output_dir}/vocab.json", "r"))
    vocab["<|endoftext11|>"] = "<|audio|>"
    vocab["<|endoftext10|>"] = "<|image|>"
    json.dump(vocab, open(f"{output_dir}/vocab.json", "w"))

```

*Note: Showing first 200 lines of 272 total lines. See original file for complete content.*

## High-Level Overview

This file `convert_phi4_multimodal_weights_to_hf.py` is located at `src/transformers/models/phi4_multimodal` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import argparse`
- `import json`
- `import os`
- `import re`
- `import torch`
- `from peft import LoraConfig`
- `from safetensors.torch import load_file, save_file`
- `from transformers import (`

These imports indicate dependencies on other modules and libraries.

### Functions Defined

This file defines the following functions:

- **`map_old_key_to_new()`**: Function providing specific functionality
- **`convert_state_dict()`**: Function providing specific functionality
- **`convert_config()`**: Function providing specific functionality
- **`read_json()`**: Function providing specific functionality
- **`convert_and_write_model()`**: Function providing specific functionality
- **`convert_and_save_processor()`**: Function providing specific functionality
- **`extract_adapters_data()`**: Function providing specific functionality
- **`main()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.phi4_multimodal.convert_phi4_multimodal_weights_to_hf import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/phi4_multimodal/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 272
- **File Size**: 12,450 bytes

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
4. Verify code coverage with: `pytest --cov=convert_phi4_multimodal_weights_to_hf`

## Related Files

- See `src/transformers/models/phi4_multimodal/index.md` for an index of related files in this folder
- See `src/transformers/models/phi4_multimodal/doc.md` for folder-level documentation
- See `src/transformers/models/phi4_multimodal/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`convert_phi4_multimodal_weights_to_hf.py_kw.md`](./convert_phi4_multimodal_weights_to_hf.py_kw.md)
- **Original source**: `../../src/transformers/models/phi4_multimodal/convert_phi4_multimodal_weights_to_hf.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
