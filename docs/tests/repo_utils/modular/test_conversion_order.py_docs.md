# Documentation for `tests/repo_utils/modular/test_conversion_order.py`

## File Metadata

- **Full Path**: `tests/repo_utils/modular/test_conversion_order.py`
- **File Size**: 3,879 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
import os
import sys
import unittest


ROOT_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
sys.path.append(os.path.join(ROOT_DIR, "utils"))

import create_dependency_mapping  # noqa: E402


# This is equivalent to `all` in the current library state (as of 09/01/2025)
MODEL_ROOT = os.path.join("src", "transformers", "models")
FILES_TO_PARSE = [
    os.path.join(MODEL_ROOT, "starcoder2", "modular_starcoder2.py"),
    os.path.join(MODEL_ROOT, "gemma", "modular_gemma.py"),
    os.path.join(MODEL_ROOT, "olmo2", "modular_olmo2.py"),
    os.path.join(MODEL_ROOT, "diffllama", "modular_diffllama.py"),
    os.path.join(MODEL_ROOT, "granite", "modular_granite.py"),
    os.path.join(MODEL_ROOT, "gemma2", "modular_gemma2.py"),
    os.path.join(MODEL_ROOT, "mixtral", "modular_mixtral.py"),
    os.path.join(MODEL_ROOT, "olmo", "modular_olmo.py"),
    os.path.join(MODEL_ROOT, "rt_detr", "modular_rt_detr.py"),
    os.path.join(MODEL_ROOT, "qwen2", "modular_qwen2.py"),
    os.path.join(MODEL_ROOT, "qwen3", "modular_qwen3.py"),
    os.path.join(MODEL_ROOT, "llava_next_video", "modular_llava_next_video.py"),
    os.path.join(MODEL_ROOT, "cohere2", "modular_cohere2.py"),
    os.path.join(MODEL_ROOT, "modernbert", "modular_modernbert.py"),
    os.path.join(MODEL_ROOT, "colpali", "modular_colpali.py"),
    os.path.join(MODEL_ROOT, "deformable_detr", "modular_deformable_detr.py"),
    os.path.join(MODEL_ROOT, "aria", "modular_aria.py"),
    os.path.join(MODEL_ROOT, "ijepa", "modular_ijepa.py"),
    os.path.join(MODEL_ROOT, "bamba", "modular_bamba.py"),
    os.path.join(MODEL_ROOT, "dinov2_with_registers", "modular_dinov2_with_registers.py"),
    os.path.join(MODEL_ROOT, "instructblipvideo", "modular_instructblipvideo.py"),
    os.path.join(MODEL_ROOT, "glm", "modular_glm.py"),
    os.path.join(MODEL_ROOT, "phi", "modular_phi.py"),
    os.path.join(MODEL_ROOT, "mistral", "modular_mistral.py"),
    os.path.join(MODEL_ROOT, "phi3", "modular_phi3.py"),
    os.path.join(MODEL_ROOT, "cohere", "modular_cohere.py"),
    os.path.join(MODEL_ROOT, "glm4", "modular_glm4.py"),
    os.path.join(MODEL_ROOT, "seed_oss", "modular_seed_oss.py"),
]


def appear_after(model1: str, model2: str, priority_list: list[list[str]]) -> bool:
    """Return True if `model1` appear after `model2` in `priority_list`."""
    model1_index, model2_index = None, None
    for i, level in enumerate(priority_list):
        if model1 in level:
            model1_index = i
        if model2 in level:
            model2_index = i
    if model1_index is None or model2_index is None:
        raise ValueError(f"Model {model1} or {model2} not found in {priority_list}")
    return model1_index > model2_index


class ConversionOrderTest(unittest.TestCase):
    def test_conversion_order(self):
        # Find the order
        priority_list, _ = create_dependency_mapping.find_priority_list(FILES_TO_PARSE)
        # Extract just the model names (list of lists)
        model_priority_list = [[file.split("/")[-2] for file in level] for level in priority_list]

        # These are based on what the current library order should be (as of 09/01/2025)
        self.assertTrue(appear_after("mixtral", "mistral", model_priority_list))
        self.assertTrue(appear_after("gemma2", "gemma", model_priority_list))
        self.assertTrue(appear_after("starcoder2", "mistral", model_priority_list))
        self.assertTrue(appear_after("olmo2", "olmo", model_priority_list))
        self.assertTrue(appear_after("diffllama", "mistral", model_priority_list))
        self.assertTrue(appear_after("cohere2", "gemma2", model_priority_list))
        self.assertTrue(appear_after("cohere2", "cohere", model_priority_list))
        self.assertTrue(appear_after("phi3", "mistral", model_priority_list))
        self.assertTrue(appear_after("glm4", "glm", model_priority_list))

```

## High-Level Overview

This file `test_conversion_order.py` is located at `tests/repo_utils/modular` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import os`
- `import sys`
- `import unittest`
- `import create_dependency_mapping`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`ConversionOrderTest`**: A class implementing specific functionality

### Functions Defined

This file defines the following functions:

- **`appear_after()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from tests.repo_utils.modular.test_conversion_order import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `tests/repo_utils/modular/`

This location suggests it contains test code for validation and quality assurance.

## Performance & Complexity

- **Lines of Code**: 76
- **File Size**: 3,879 bytes

For Python files, performance characteristics depend on:
- Algorithm complexity in functions
- Data structure choices
- External library dependencies
- I/O operations

Review specific functions for detailed complexity analysis.

## Security & Safety Considerations

No obvious security concerns detected in automated analysis.

## Alternatives & Variants

This Python implementation could potentially be rewritten using:
- Different algorithmic approaches for better performance
- Alternative libraries or frameworks
- Different design patterns (OOP, functional, etc.)
- Type hints and modern Python features for better maintainability

## Testing & Usage Notes

This file appears to be a test file. To run tests:

```bash
pytest tests/repo_utils/modular/test_conversion_order.py
```

## Related Files

- See `tests/repo_utils/modular/index.md` for an index of related files in this folder
- See `tests/repo_utils/modular/doc.md` for folder-level documentation
- See `tests/repo_utils/modular/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`test_conversion_order.py_kw.md`](./test_conversion_order.py_kw.md)
- **Original source**: `../../tests/repo_utils/modular/test_conversion_order.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
