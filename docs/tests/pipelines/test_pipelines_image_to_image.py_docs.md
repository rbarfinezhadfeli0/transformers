# Documentation for `tests/pipelines/test_pipelines_image_to_image.py`

## File Metadata

- **Full Path**: `tests/pipelines/test_pipelines_image_to_image.py`
- **File Size**: 2,785 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# Copyright 2023 The HuggingFace Team. All rights reserved.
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

from transformers import (
    MODEL_FOR_IMAGE_TO_IMAGE_MAPPING,
    AutoImageProcessor,
    AutoModelForImageToImage,
    ImageToImagePipeline,
    is_vision_available,
    pipeline,
)
from transformers.testing_utils import (
    is_pipeline_test,
    require_torch,
    require_vision,
    slow,
)


if is_vision_available():
    from PIL import Image

else:

    class Image:
        @staticmethod
        def open(*args, **kwargs):
            pass


@is_pipeline_test
@require_torch
@require_vision
class ImageToImagePipelineTests(unittest.TestCase):
    model_mapping = MODEL_FOR_IMAGE_TO_IMAGE_MAPPING
    examples = [
        Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png"),
        "http://images.cocodataset.org/val2017/000000039769.jpg",
    ]

    @require_torch
    @require_vision
    @slow
    def test_pipeline(self, dtype="float32"):
        model_id = "caidas/swin2SR-classical-sr-x2-64"
        upscaler = pipeline("image-to-image", model=model_id, dtype=dtype)
        upscaled_list = upscaler(self.examples)

        self.assertEqual(len(upscaled_list), len(self.examples))
        for output in upscaled_list:
            self.assertIsInstance(output, Image.Image)

        self.assertEqual(upscaled_list[0].size, (1296, 976))
        self.assertEqual(upscaled_list[1].size, (1296, 976))

    @require_torch
    @require_vision
    @slow
    def test_pipeline_fp16(self):
        self.test_pipeline(dtype="float16")

    @require_torch
    @require_vision
    @slow
    def test_pipeline_model_processor(self):
        model_id = "caidas/swin2SR-classical-sr-x2-64"
        model = AutoModelForImageToImage.from_pretrained(model_id)
        image_processor = AutoImageProcessor.from_pretrained(model_id)

        upscaler = ImageToImagePipeline(model=model, image_processor=image_processor)
        upscaled_list = upscaler(self.examples)

        self.assertEqual(len(upscaled_list), len(self.examples))
        for output in upscaled_list:
            self.assertIsInstance(output, Image.Image)

        self.assertEqual(upscaled_list[0].size, (1296, 976))
        self.assertEqual(upscaled_list[1].size, (1296, 976))

```

## High-Level Overview

This file `test_pipelines_image_to_image.py` is located at `tests/pipelines` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import unittest`
- `from transformers import (`
- `from transformers.testing_utils import (`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`ImageToImagePipelineTests`**: A class implementing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from tests.pipelines.test_pipelines_image_to_image import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `tests/pipelines/`

This location suggests it contains test code for validation and quality assurance.

## Performance & Complexity

- **Lines of Code**: 92
- **File Size**: 2,785 bytes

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
pytest tests/pipelines/test_pipelines_image_to_image.py
```

## Related Files

- See `tests/pipelines/index.md` for an index of related files in this folder
- See `tests/pipelines/doc.md` for folder-level documentation
- See `tests/pipelines/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`test_pipelines_image_to_image.py_kw.md`](./test_pipelines_image_to_image.py_kw.md)
- **Original source**: `../../tests/pipelines/test_pipelines_image_to_image.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
