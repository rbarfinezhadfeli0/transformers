# Documentation for `src/transformers/models/timesfm/convert_timesfm_orignal_to_hf.py`

## File Metadata

- **Full Path**: `src/transformers/models/timesfm/convert_timesfm_orignal_to_hf.py`
- **File Size**: 12,057 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
import argparse
import os
import re
import shutil

import numpy as np
import timesfm
import torch

from transformers import TimesFmConfig, TimesFmModelForPrediction


"""
Sample usage:

```
python src/transformers/models/timesfm/convert_timesfm_orignal_to_hf.py \
    --output_dir /output/path
```
"""


def get_nested_attr(obj, key):
    """Recursively retrieves an attribute from an object, handling list/tuple indexing if present."""
    parts = key.split(".")
    for part in parts:
        match = re.match(r"(.*)\[(\d+)\]", part)  # Handle list indexing like `layers[0]`
        if match:
            attr_name, index = match.groups()
            obj = getattr(obj, attr_name)[int(index)]  # Access list/tuple element
        else:
            obj = getattr(obj, part)  # Regular attribute access
    return obj


def write_model(model_path, safe_serialization=True, huggingface_repo_id="google/timesfm-2.0-500m-pytorch"):
    os.makedirs(model_path, exist_ok=True)
    tmp_model_path = os.path.join(model_path, "tmp")
    os.makedirs(tmp_model_path, exist_ok=True)

    tfm = timesfm.TimesFm(
        hparams=timesfm.TimesFmHparams(
            backend="cuda" if torch.cuda.is_available() else "cpu",
            per_core_batch_size=32,
            horizon_len=128,
            input_patch_len=32,
            output_patch_len=128,
            num_layers=50,
            model_dims=1280,
            use_positional_embedding=False,
            context_len=2048,
        ),
        checkpoint=timesfm.TimesFmCheckpoint(huggingface_repo_id=huggingface_repo_id),
    )

    timesfm_config = TimesFmConfig(
        patch_length=tfm.hparams.input_patch_len,
        context_length=tfm.hparams.context_len,
        horizon_length=tfm.hparams.horizon_len,
        num_hidden_layers=tfm.hparams.num_layers,
        hidden_size=tfm.hparams.model_dims,
        intermediate_size=tfm.hparams.model_dims,
        head_dim=tfm.hparams.model_dims // tfm.hparams.num_heads,
        num_attention_heads=tfm.hparams.num_heads,
        use_positional_embedding=tfm.hparams.use_positional_embedding,
    )
    timesfm_config.save_pretrained(tmp_model_path)
    timesfm_model = TimesFmModelForPrediction(timesfm_config)

    # copy the weights from the original model to the new model making
    original_model = tfm._model

    # mapping of the layers from the original model to the transformer model
    MODEL_LAYER_MAPPING = {
        "input_ff_layer.hidden_layer[0].weight": "decoder.input_ff_layer.input_layer.weight",
        "input_ff_layer.hidden_layer[0].bias": "decoder.input_ff_layer.input_layer.bias",
        "input_ff_layer.output_layer.weight": "decoder.input_ff_layer.output_layer.weight",
        "input_ff_layer.output_layer.bias": "decoder.input_ff_layer.output_layer.bias",
        "input_ff_layer.residual_layer.weight": "decoder.input_ff_layer.residual_layer.weight",
        "input_ff_layer.residual_layer.bias": "decoder.input_ff_layer.residual_layer.bias",
        "freq_emb.weight": "decoder.freq_emb.weight",
        "horizon_ff_layer.hidden_layer[0].weight": "horizon_ff_layer.input_layer.weight",
        "horizon_ff_layer.hidden_layer[0].bias": "horizon_ff_layer.input_layer.bias",
        "horizon_ff_layer.output_layer.weight": "horizon_ff_layer.output_layer.weight",
        "horizon_ff_layer.output_layer.bias": "horizon_ff_layer.output_layer.bias",
        "horizon_ff_layer.residual_layer.weight": "horizon_ff_layer.residual_layer.weight",
        "horizon_ff_layer.residual_layer.bias": "horizon_ff_layer.residual_layer.bias",
    }

    TRANSFORMER_LAYER_MAPPING = {
        "stacked_transformer.layers[{i}].self_attn.qkv_proj.weight": "decoder.layers[{i}].self_attn.qkv_proj.weight",
        "stacked_transformer.layers[{i}].self_attn.qkv_proj.bias": "decoder.layers[{i}].self_attn.qkv_proj.bias",
        "stacked_transformer.layers[{i}].self_attn.o_proj.weight": "decoder.layers[{i}].self_attn.o_proj.weight",
        "stacked_transformer.layers[{i}].self_attn.o_proj.bias": "decoder.layers[{i}].self_attn.o_proj.bias",
        "stacked_transformer.layers[{i}].self_attn.scaling": "decoder.layers[{i}].self_attn.scaling",
        "stacked_transformer.layers[{i}].mlp.gate_proj.weight": "decoder.layers[{i}].mlp.gate_proj.weight",
        "stacked_transformer.layers[{i}].mlp.gate_proj.bias": "decoder.layers[{i}].mlp.gate_proj.bias",
        "stacked_transformer.layers[{i}].mlp.down_proj.weight": "decoder.layers[{i}].mlp.down_proj.weight",
        "stacked_transformer.layers[{i}].mlp.down_proj.bias": "decoder.layers[{i}].mlp.down_proj.bias",
        "stacked_transformer.layers[{i}].mlp.layer_norm.weight": "decoder.layers[{i}].mlp.layer_norm.weight",
        "stacked_transformer.layers[{i}].mlp.layer_norm.bias": "decoder.layers[{i}].mlp.layer_norm.bias",
        "stacked_transformer.layers[{i}].input_layernorm.weight": "decoder.layers[{i}].input_layernorm.weight",
    }

    for old_key, new_key in MODEL_LAYER_MAPPING.items():
        try:
            old_attr = get_nested_attr(original_model, old_key)  # Get tensor from original model
            new_attr = get_nested_attr(timesfm_model, new_key)  # Get corresponding attribute in new model
            new_attr.data.copy_(old_attr.data)  # Copy data
        except AttributeError:
            print(f"Skipping {old_key} (not found in original model).")

    num_layers = len(timesfm_model.decoder.layers)
    for i in range(num_layers):
        for old_template, new_template in TRANSFORMER_LAYER_MAPPING.items():
            old_key = old_template.format(i=i)
            new_key = new_template.format(i=i)

            try:
                # Get tensor from original model
                old_attr = get_nested_attr(original_model, old_key)
                if "qkv_proj" in old_key:
                    # Split the tensor into q, k, v projections
                    q_proj, k_proj, v_proj = (
                        old_attr[: tfm.hparams.model_dims, ...],
                        old_attr[tfm.hparams.model_dims : tfm.hparams.model_dims * 2, ...],
                        old_attr[tfm.hparams.model_dims * 2 :, ...],
                    )
                    # Get corresponding attribute in new model
                    q_key = new_key.replace("qkv_proj", "q_proj")
                    q_attr = get_nested_attr(timesfm_model, q_key)
                    q_attr.data.copy_(q_proj.data)  # Copy data
                    k_key = new_key.replace("qkv_proj", "k_proj")
                    k_attr = get_nested_attr(timesfm_model, k_key)
                    k_attr.data.copy_(k_proj.data)  # Copy data
                    v_key = new_key.replace("qkv_proj", "v_proj")
                    v_attr = get_nested_attr(timesfm_model, v_key)
                    v_attr.data.copy_(v_proj.data)  # Copy data
                else:
                    # Get corresponding attribute in new model
                    new_attr = get_nested_attr(timesfm_model, new_key)
                    new_attr.data.copy_(old_attr.data)  # Copy data
            except AttributeError:
                print(f"Skipping {old_key} (not found in original model).")

    timesfm_model.save_pretrained(model_path, safe_serialization=safe_serialization)
    shutil.rmtree(tmp_model_path)


def check_outputs(model_path, huggingface_repo_id):
    """Compares outputs between original and converted models."""
    print("\nChecking model outputs...")

    # Load original model
    tfm = timesfm.TimesFm(
        hparams=timesfm.TimesFmHparams(
            backend="cuda" if torch.cuda.is_available() else "cpu",
            per_core_batch_size=32,
            horizon_len=128,
            input_patch_len=32,
            output_patch_len=128,
            num_layers=50,
            context_len=2048,
            model_dims=1280,
            use_positional_embedding=False,
            point_forecast_mode="mean",
        ),
        checkpoint=timesfm.TimesFmCheckpoint(huggingface_repo_id=huggingface_repo_id),
    )

    # Load converted model
    converted_model = TimesFmModelForPrediction.from_pretrained(
        model_path,
        dtype=torch.bfloat16,
        attn_implementation="sdpa",
    ).to("cuda" if torch.cuda.is_available() else "cpu")
    converted_model.eval()  # Set to evaluation mode

    # Create test inputs
    forecast_input = [
        np.sin(np.linspace(0, 20, 100)),
        np.sin(np.linspace(0, 20, 200)),
        np.sin(np.linspace(0, 20, 400)),
    ]
    frequency_input = [0, 1, 2]

    # Get predictions from original model
    point_forecast_orig, quantile_forecast_orig = tfm.forecast(
        forecast_input,
        freq=frequency_input,
    )

    # Convert inputs to sequence of tensors
    forecast_input_tensor = [
        torch.tensor(ts, dtype=torch.bfloat16).to("cuda" if torch.cuda.is_available() else "cpu")
        for ts in forecast_input
    ]
    frequency_input_tensor = torch.tensor(frequency_input, dtype=torch.long).to(
        "cuda" if torch.cuda.is_available() else "cpu"
    )
```

*Note: Showing first 200 lines of 278 total lines. See original file for complete content.*

## High-Level Overview

This file `convert_timesfm_orignal_to_hf.py` is located at `src/transformers/models/timesfm` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import argparse`
- `import os`
- `import re`
- `import shutil`
- `import numpy`
- `import timesfm`
- `import torch`
- `from transformers import TimesFmConfig, TimesFmModelForPrediction`

These imports indicate dependencies on other modules and libraries.

### Functions Defined

This file defines the following functions:

- **`get_nested_attr()`**: Function providing specific functionality
- **`write_model()`**: Function providing specific functionality
- **`check_outputs()`**: Function providing specific functionality
- **`main()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.timesfm.convert_timesfm_orignal_to_hf import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/timesfm/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 278
- **File Size**: 12,057 bytes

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
4. Verify code coverage with: `pytest --cov=convert_timesfm_orignal_to_hf`

## Related Files

- See `src/transformers/models/timesfm/index.md` for an index of related files in this folder
- See `src/transformers/models/timesfm/doc.md` for folder-level documentation
- See `src/transformers/models/timesfm/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`convert_timesfm_orignal_to_hf.py_kw.md`](./convert_timesfm_orignal_to_hf.py_kw.md)
- **Original source**: `../../src/transformers/models/timesfm/convert_timesfm_orignal_to_hf.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
