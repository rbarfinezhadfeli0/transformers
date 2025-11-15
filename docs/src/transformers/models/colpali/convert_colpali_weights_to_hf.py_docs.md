# Documentation for `src/transformers/models/colpali/convert_colpali_weights_to_hf.py`

## File Metadata

- **Full Path**: `src/transformers/models/colpali/convert_colpali_weights_to_hf.py`
- **File Size**: 8,013 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# coding=utf-8
# Copyright 2024 The HuggingFace Inc. team.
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
"""
Convert ColPali weights from the original repository to the HF model format.

Original repository: https://github.com/illuin-tech/colpali.

NOTE: This script was originally run using `torch==2.5.1` and with:

```bash
python src/transformers/models/colpali/convert_colpali_weights_to_hf.py \
    --model_id vidore/colpali-v1.2-merged \
    --revision 89fd9736194236a1ecb7a9ec9b04f537f6f896af \
    --original_vlm_name_or_path google/paligemma-3b-mix-448 \
    --output_dir vidore/colpali-v1.2-hf-internal \
    --push_to_hub

python src/transformers/models/colpali/convert_colpali_weights_to_hf.py \
    --model_id vidore/colpali-v1.3-merged \
    --revision 5b955e3415a7c5468ab33119d98d6d45c3a5b2c3 \
    --original_vlm_name_or_path google/paligemma-3b-mix-448 \
    --output_dir vidore/colpali-v1.3-hf \
    --push_to_hub
```
"""

import argparse
import glob
from pathlib import Path
from typing import Any, Optional

import torch
from huggingface_hub import snapshot_download
from safetensors import safe_open

from transformers import AutoConfig
from transformers.models.colpali import ColPaliForRetrieval
from transformers.models.colpali.configuration_colpali import ColPaliConfig
from transformers.utils import logging


logging.set_verbosity_info()
logger = logging.get_logger(__name__)


ORIGINAL_DTYPE = torch.bfloat16


def rename_state_dict_keys(state_dict: dict[str, Any]) -> dict[str, Any]:
    new_state_dict = {}
    for key, value in state_dict.items():
        new_key = key
        if key.startswith("custom_text_proj"):
            new_key = key.replace("custom_text_proj", "embedding_proj_layer")
        if key.startswith("model."):
            new_key = key.replace("model.", "vlm.", 1)
        new_state_dict[new_key] = value
    return new_state_dict


def load_original_state_dict(model_id: str, revision: Optional[str] = None) -> dict[str, torch.Tensor]:
    directory_path = snapshot_download(
        repo_id=model_id,
        revision=revision,
        allow_patterns=["*.safetensors"],
    )

    original_state_dict = {}
    for path in glob.glob(f"{directory_path}/*"):
        if path.endswith(".safetensors"):
            with safe_open(path, framework="pt", device="cpu") as f:
                for key in f.keys():
                    original_state_dict[key] = f.get_tensor(key)

    # Some weights are tied, so `lm.head`` is not saved. Let's clone to load state dict.
    if "lm_head.weight" not in original_state_dict:
        original_state_dict["vlm.language_model.lm_head.weight"] = original_state_dict[
            "model.language_model.model.embed_tokens.weight"
        ].clone()

    return original_state_dict


@torch.no_grad()
def convert_colpali_weights_to_hf(
    model_id: str,
    output_dir: str,
    push_to_hub: bool,
    revision: Optional[str] = None,
    original_vlm_name_or_path: Optional[str] = None,
):
    # Load the original model data
    original_config = AutoConfig.from_pretrained(
        model_id,
        revision=revision,
    )
    if original_vlm_name_or_path is not None:
        original_config._name_or_path = original_vlm_name_or_path
    if hasattr(original_config, "architectures"):
        delattr(original_config, "architectures")

    original_state_dict = load_original_state_dict(model_id, revision=revision)

    # Format the state_dict keys
    original_state_dict = rename_state_dict_keys(original_state_dict)

    # Create the new config
    config = ColPaliConfig(
        vlm_config=original_config,
        embedding_dim=128,  # hardcoded in the original model
    )
    config.model_type = "colpali"
    config.is_composition = False

    # Load the untrained model
    model = ColPaliForRetrieval(config=config).to("cpu").eval()
    print("Created model with new config and randomly initialized weights")

    # NOTE: The model was initialized with float32 weights. We need to convert it to the desired precision.
    # There are two ways to set the model's dtype:
    # - Using `model.from_pretrained(..., dtype=dtype_precision)` doesn't convert the hyperparameters to the desired precision.
    # - Using `model.to(dtype_precision)` converts all values - including the hyperparameters - to the desired precision.
    # The following snippet allows a fine-grained control over the model's dtype, making sure that all
    # the new weights' dtypes match the original model.
    for param in model.parameters():
        param.data = param.data.to(ORIGINAL_DTYPE)
    print(f"Converted the new model weights to `{ORIGINAL_DTYPE}`")

    # Load the original weights
    model.load_state_dict(original_state_dict)
    print("Loaded original model weights")

    # Tie the weights (following ColPali's `__init__`` step)
    if model.vlm.language_model._tied_weights_keys is not None:
        prefix = "vlm.language_model."
        prefixed_mapping = {
            f"{prefix}{target}": f"{prefix}{source}"
            for target, source in model.vlm.language_model._tied_weights_keys.items()
        }
        if isinstance(model._tied_weights_keys, dict):
            model._tied_weights_keys.update(prefixed_mapping)
        else:
            model._tied_weights_keys = prefixed_mapping

    # Sanity check: ensure all keys are the same
    state_dict_keys_old = set(original_state_dict.keys())
    state_dict_keys_new = set(model.state_dict().keys())
    disjoint_keys = state_dict_keys_old.symmetric_difference(state_dict_keys_new)
    if disjoint_keys:
        raise ValueError(f"Incompatible keys: {disjoint_keys}")

    # Save the model
    if push_to_hub:
        model.push_to_hub(output_dir, private=True)
        print(f"Model pushed to the hub at `{output_dir}`")
    else:
        Path(output_dir).mkdir(exist_ok=True, parents=True)
        model.save_pretrained(output_dir)
        print(f"Model saved to `{output_dir}`")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="""
        This script converts the original ColPali model to the HF model format.

        Example usage:
        ```bash
        python src/transformers/models/colpali/convert_colpali_weights_to_hf.py \
            --model_id vidore/colpali-v1.2-merged \
            --revision 89fd9736194236a1ecb7a9ec9b04f537f6f896af \
            --original_vlm_name_or_path google/paligemma-3b-mix-448 \
            --output_dir vidore/colpali-v1.2-hf \
            --push_to_hub
        ```
        """
    )
    parser.add_argument(
        "--model_id",
        help="Model ID of the original model to convert",
    )
    parser.add_argument(
        "--output_dir",
        help="Location to write HF model and tokenizer",
    )
    parser.add_argument(
        "--push_to_hub",
        help="Whether or not to push the model to the hub at `output_dir` instead of saving it locally",
```

*Note: Showing first 200 lines of 223 total lines. See original file for complete content.*

## High-Level Overview

This file `convert_colpali_weights_to_hf.py` is located at `src/transformers/models/colpali` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import argparse`
- `import glob`
- `from pathlib import Path`
- `from typing import Any, Optional`
- `import torch`
- `from huggingface_hub import snapshot_download`
- `from safetensors import safe_open`
- `from transformers import AutoConfig`
- `from transformers.models.colpali import ColPaliForRetrieval`
- `from transformers.models.colpali.configuration_colpali import ColPaliConfig`
- `from transformers.utils import logging`

These imports indicate dependencies on other modules and libraries.

### Functions Defined

This file defines the following functions:

- **`rename_state_dict_keys()`**: Function providing specific functionality
- **`load_original_state_dict()`**: Function providing specific functionality
- **`convert_colpali_weights_to_hf()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.colpali.convert_colpali_weights_to_hf import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/colpali/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 223
- **File Size**: 8,013 bytes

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
4. Verify code coverage with: `pytest --cov=convert_colpali_weights_to_hf`

## Related Files

- See `src/transformers/models/colpali/index.md` for an index of related files in this folder
- See `src/transformers/models/colpali/doc.md` for folder-level documentation
- See `src/transformers/models/colpali/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`convert_colpali_weights_to_hf.py_kw.md`](./convert_colpali_weights_to_hf.py_kw.md)
- **Original source**: `../../src/transformers/models/colpali/convert_colpali_weights_to_hf.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
