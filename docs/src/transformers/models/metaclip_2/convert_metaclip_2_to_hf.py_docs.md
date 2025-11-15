# Documentation for `src/transformers/models/metaclip_2/convert_metaclip_2_to_hf.py`

## File Metadata

- **Full Path**: `src/transformers/models/metaclip_2/convert_metaclip_2_to_hf.py`
- **File Size**: 16,997 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
"""
This script allows you to convert MetaCLIP 2 (worldwide) checkpoints from the
original repository to the Hugging Face format.

URL: https://github.com/facebookresearch/MetaCLIP

To convert:
1. git clone the MetaCLIP repository
2. place it in the same directory as this script
3. move the conversion script to the MetaCLIP repository.

Then run the script with:

```bash
cd MetaCLIP
python convert_metaclip_2_to_hf.py --checkpoint_path /path/to/checkpoint --model_name ViT-H-14-quickgelu-worldwide
```
"""

import argparse
import os
from typing import Optional

import torch
from PIL import Image

# Import MetaCLIP modules
from src.mini_clip.factory import create_model_and_transforms

from transformers import (
    AutoTokenizer,
    CLIPImageProcessor,
    CLIPProcessor,
    MetaClip2Config,
    MetaClip2Model,
)


def load_metaclip2_checkpoint(checkpoint_path: str, model_name: str) -> torch.nn.Module:
    """Load MetaCLIP 2 model from checkpoint."""
    print(f"Loading MetaCLIP 2 model: {model_name}")

    # For worldwide models, use WorldWideCLIP class
    model_name_with_class = model_name
    if "worldwide" in model_name.lower():
        model_name_with_class = f"{model_name}@WorldWideCLIP"
        print("Using WorldWideCLIP class for worldwide model")

    # Create model using the factory
    model, _, preprocess = create_model_and_transforms(model_name_with_class, pretrained=checkpoint_path, device="cpu")
    model.eval()
    return model, preprocess


def create_hf_config(tokenizer: AutoTokenizer, model_name: str) -> tuple[MetaClip2Config, int]:
    """Create Hugging Face MetaClip2Config from MetaCLIP model.

    This is based on the configs found at https://github.com/facebookresearch/MetaCLIP/tree/main/src/mini_clip/model_configs.
    """
    print("Creating Hugging Face config...")

    # Vision config
    vision_configs = {
        "ViT-H-14-quickgelu-worldwide": {
            "image_size": 224,
            "patch_size": 14,
            "hidden_size": 1280,
            "intermediate_size": 1280 * 4,
            "num_attention_heads": 16,
            "num_hidden_layers": 32,
            "hidden_act": "quick_gelu",
            "projection_dim": 1024,
        },
        "ViT-H-14-378-worldwide": {
            "image_size": 378,
            "patch_size": 14,
            "hidden_size": 1280,
            "intermediate_size": 1280 * 4,
            "num_attention_heads": 16,
            "num_hidden_layers": 32,
            "hidden_act": "gelu",
            "projection_dim": 1024,
        },
        "ViT-bigG-14-worldwide": {
            "image_size": 224,
            "patch_size": 14,
            "hidden_size": 1664,
            "intermediate_size": 8192,
            "num_attention_heads": 16,
            "num_hidden_layers": 48,
            "hidden_act": "gelu",
            "projection_dim": 1280,
        },
        "ViT-bigG-14-378-worldwide": {
            "image_size": 378,
            "patch_size": 14,
            "hidden_size": 1664,
            "intermediate_size": 8192,
            "num_attention_heads": 16,
            "num_hidden_layers": 48,
            "hidden_act": "gelu",
            "projection_dim": 1280,
        },
    }

    vision_config = vision_configs[model_name]
    image_size = vision_config["image_size"]

    # Text config
    text_configs = {
        "ViT-H-14-quickgelu-worldwide": {
            "hidden_size": 1024,
            "intermediate_size": 1024 * 4,
            "num_attention_heads": 16,
            "num_hidden_layers": 24,
            "max_position_embeddings": 77,
            "vocab_size": 901629,
            "eos_token_id": tokenizer.eos_token_id,
            "hidden_act": "quick_gelu",
            "projection_dim": 1024,
        },
        "ViT-H-14-378-worldwide": {
            "hidden_size": 1024,
            "intermediate_size": 1024 * 4,
            "num_attention_heads": 16,
            "num_hidden_layers": 24,
            "max_position_embeddings": 77,
            "vocab_size": 901629,
            "eos_token_id": tokenizer.eos_token_id,
            "hidden_act": "gelu",
            "projection_dim": 1024,
        },
        "ViT-bigG-14-worldwide": {
            "hidden_size": 1280,
            "intermediate_size": 1280 * 4,
            "num_attention_heads": 20,
            "num_hidden_layers": 32,
            "max_position_embeddings": 77,
            "vocab_size": 901629,
            "eos_token_id": tokenizer.eos_token_id,
            "hidden_act": "gelu",
            "projection_dim": 1280,
        },
        "ViT-bigG-14-378-worldwide": {
            "hidden_size": 1280,
            "intermediate_size": 1280 * 4,
            "num_attention_heads": 20,
            "num_hidden_layers": 32,
            "max_position_embeddings": 77,
            "vocab_size": 901629,
            "eos_token_id": tokenizer.eos_token_id,
            "hidden_act": "gelu",
            "projection_dim": 1280,
        },
    }

    text_config = text_configs[model_name]
    projection_dim = text_config["projection_dim"]

    # Create config
    config = MetaClip2Config(
        vision_config=vision_config,
        text_config=text_config,
        projection_dim=projection_dim,
    )

    return config, image_size


def convert_state_dict(metaclip_state_dict: dict[str, torch.Tensor]) -> dict[str, torch.Tensor]:
    """Convert MetaCLIP state dict to Hugging Face format."""
    print("Converting state dict...")

    hf_state_dict = {}

    for key, value in metaclip_state_dict.items():
        new_key = key

        # Handle specific mappings first before general prefix replacements
        if key == "visual.proj":
            new_key = "visual_projection.weight"
            # Don't transpose! MetaCLIP: x @ proj, HF: Linear(x) = x @ weight.T
            # So we want weight.T = proj, which means weight = proj.T
            # But since we're storing proj as weight, we need proj.T
            value = value.T  # This gives us the correct orientation for Linear layer
        elif key == "text_projection":
            new_key = "text_projection.weight"
            # Same logic as visual projection
            value = value.T
        elif key == "token_embedding.weight":
            new_key = "text_model.embeddings.token_embedding.weight"
        elif key == "positional_embedding":
            new_key = "text_model.embeddings.position_embedding.weight"
        elif key == "ln_final.weight":
            new_key = "text_model.final_layer_norm.weight"
        elif key == "ln_final.bias":
            new_key = "text_model.final_layer_norm.bias"
        # Vision encoder mappings
        elif key.startswith("visual."):
            new_key = key.replace("visual.", "vision_model.")
```

*Note: Showing first 200 lines of 428 total lines. See original file for complete content.*

## High-Level Overview

This file `convert_metaclip_2_to_hf.py` is located at `src/transformers/models/metaclip_2` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import argparse`
- `import os`
- `from typing import Optional`
- `import torch`
- `from PIL import Image`
- `from src.mini_clip.factory import create_model_and_transforms`
- `from transformers import (`

These imports indicate dependencies on other modules and libraries.

### Functions Defined

This file defines the following functions:

- **`load_metaclip2_checkpoint()`**: Function providing specific functionality
- **`create_hf_config()`**: Function providing specific functionality
- **`convert_state_dict()`**: Function providing specific functionality
- **`verify_conversion()`**: Function providing specific functionality
- **`push_to_hub()`**: Function providing specific functionality
- **`main()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.metaclip_2.convert_metaclip_2_to_hf import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/metaclip_2/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 428
- **File Size**: 16,997 bytes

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

To test this module:

1. Write unit tests covering all functions and classes
2. Use pytest or unittest framework
3. Run tests with: `pytest tests/` (if test files exist)
4. Verify code coverage with: `pytest --cov=convert_metaclip_2_to_hf`

## Related Files

- See `src/transformers/models/metaclip_2/index.md` for an index of related files in this folder
- See `src/transformers/models/metaclip_2/doc.md` for folder-level documentation
- See `src/transformers/models/metaclip_2/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`convert_metaclip_2_to_hf.py_kw.md`](./convert_metaclip_2_to_hf.py_kw.md)
- **Original source**: `../../src/transformers/models/metaclip_2/convert_metaclip_2_to_hf.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
