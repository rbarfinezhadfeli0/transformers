# Documentation for `tests/models/dpt/test_image_processing_dpt.py`

## File Metadata

- **Full Path**: `tests/models/dpt/test_image_processing_dpt.py`
- **File Size**: 16,254 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# Copyright 2022 HuggingFace Inc.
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

import numpy as np
from datasets import load_dataset

from transformers.file_utils import is_torch_available, is_vision_available
from transformers.testing_utils import require_torch, require_vision
from transformers.utils import is_torchvision_available

from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs


if is_torch_available():
    import torch

if is_vision_available():
    from transformers import DPTImageProcessor

    if is_torchvision_available():
        from transformers import DPTImageProcessorFast


class DPTImageProcessingTester:
    def __init__(
        self,
        parent,
        batch_size=7,
        num_channels=3,
        image_size=18,
        min_resolution=30,
        max_resolution=400,
        do_resize=True,
        size=None,
        do_normalize=True,
        image_mean=[0.5, 0.5, 0.5],
        image_std=[0.5, 0.5, 0.5],
        do_reduce_labels=False,
    ):
        size = size if size is not None else {"height": 18, "width": 18}
        self.parent = parent
        self.batch_size = batch_size
        self.num_channels = num_channels
        self.image_size = image_size
        self.min_resolution = min_resolution
        self.max_resolution = max_resolution
        self.do_resize = do_resize
        self.size = size
        self.do_normalize = do_normalize
        self.image_mean = image_mean
        self.image_std = image_std
        self.do_reduce_labels = do_reduce_labels

    def prepare_image_processor_dict(self):
        return {
            "image_mean": self.image_mean,
            "image_std": self.image_std,
            "do_normalize": self.do_normalize,
            "do_resize": self.do_resize,
            "size": self.size,
            "do_reduce_labels": self.do_reduce_labels,
        }

    def expected_output_image_shape(self, images):
        return self.num_channels, self.size["height"], self.size["width"]

    def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):
        return prepare_image_inputs(
            batch_size=self.batch_size,
            num_channels=self.num_channels,
            min_resolution=self.min_resolution,
            max_resolution=self.max_resolution,
            equal_resolution=equal_resolution,
            numpify=numpify,
            torchify=torchify,
        )


# Copied from transformers.tests.models.beit.test_image_processing_beit.prepare_semantic_single_inputs
def prepare_semantic_single_inputs():
    ds = load_dataset("hf-internal-testing/fixtures_ade20k", split="test")
    example = ds[0]
    return example["image"], example["map"]


# Copied from transformers.tests.models.beit.test_image_processing_beit.prepare_semantic_batch_inputs
def prepare_semantic_batch_inputs():
    ds = load_dataset("hf-internal-testing/fixtures_ade20k", split="test")
    return list(ds["image"][:2]), list(ds["map"][:2])


@require_torch
@require_vision
class DPTImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):
    image_processing_class = DPTImageProcessor if is_vision_available() else None
    fast_image_processing_class = DPTImageProcessorFast if is_torchvision_available() else None

    def setUp(self):
        super().setUp()
        self.image_processor_tester = DPTImageProcessingTester(self)

    @property
    def image_processor_dict(self):
        return self.image_processor_tester.prepare_image_processor_dict()

    def test_image_processor_properties(self):
        for image_processing_class in self.image_processor_list:
            image_processing = image_processing_class(**self.image_processor_dict)
            self.assertTrue(hasattr(image_processing, "image_mean"))
            self.assertTrue(hasattr(image_processing, "image_std"))
            self.assertTrue(hasattr(image_processing, "do_normalize"))
            self.assertTrue(hasattr(image_processing, "do_resize"))
            self.assertTrue(hasattr(image_processing, "size"))
            self.assertTrue(hasattr(image_processing, "do_rescale"))
            self.assertTrue(hasattr(image_processing, "rescale_factor"))
            self.assertTrue(hasattr(image_processing, "do_pad"))
            self.assertTrue(hasattr(image_processing, "size_divisor"))
            self.assertTrue(hasattr(image_processing, "do_reduce_labels"))

    def test_image_processor_from_dict_with_kwargs(self):
        for image_processing_class in self.image_processor_list:
            image_processing_class = image_processing_class(**self.image_processor_dict)
            image_processor = image_processing_class.from_dict(self.image_processor_dict)
            self.assertEqual(image_processor.size, {"height": 18, "width": 18})

            image_processor = image_processing_class.from_dict(self.image_processor_dict, size=42)
            self.assertEqual(image_processor.size, {"height": 42, "width": 42})

    def test_padding(self):
        for image_processing_class in self.image_processor_list:
            if image_processing_class == DPTImageProcessorFast:
                image = torch.arange(0, 366777, 1, dtype=torch.uint8).reshape(3, 249, 491)
                image_processor = image_processing_class(**self.image_processor_dict)
                padded_image = image_processor.pad_image(image, size_divisor=4)
                self.assertTrue(padded_image.shape[1] % 4 == 0)
                self.assertTrue(padded_image.shape[2] % 4 == 0)
                pixel_values = image_processor.preprocess(
                    image, do_rescale=False, do_resize=False, do_pad=True, size_divisor=4, return_tensors="pt"
                ).pixel_values
                self.assertTrue(pixel_values.shape[2] % 4 == 0)
                self.assertTrue(pixel_values.shape[3] % 4 == 0)
            else:
                image_processor = image_processing_class(**self.image_processor_dict)
                image = np.random.randn(3, 249, 491)
                image = image_processor.pad_image(image, size_divisor=4)
                self.assertTrue(image.shape[1] % 4 == 0)
                self.assertTrue(image.shape[2] % 4 == 0)
                pixel_values = image_processor.preprocess(
                    image, do_rescale=False, do_resize=False, do_pad=True, size_divisor=4, return_tensors="pt"
                ).pixel_values
                self.assertTrue(pixel_values.shape[2] % 4 == 0)
                self.assertTrue(pixel_values.shape[3] % 4 == 0)

    def test_keep_aspect_ratio(self):
        size = {"height": 512, "width": 512}
        for image_processing_class in self.image_processor_list:
            image_processor = image_processing_class(size=size, keep_aspect_ratio=True, ensure_multiple_of=32)

            image = np.zeros((489, 640, 3))

            pixel_values = image_processor(image, return_tensors="pt").pixel_values

            self.assertEqual(list(pixel_values.shape), [1, 3, 512, 672])

    # Copied from transformers.tests.models.beit.test_image_processing_beit.BeitImageProcessingTest.test_call_segmentation_maps
    def test_call_segmentation_maps(self):
        for image_processing_class in self.image_processor_list:
            # Initialize image_processor
            image_processor = image_processing_class(**self.image_processor_dict)
            # create random PyTorch tensors
            image_inputs = self.image_processor_tester.prepare_image_inputs(equal_resolution=False, torchify=True)
            maps = []
            for image in image_inputs:
                self.assertIsInstance(image, torch.Tensor)
                maps.append(torch.zeros(image.shape[-2:]).long())

            # Test not batched input
            encoding = image_processor(image_inputs[0], maps[0], return_tensors="pt")
            self.assertEqual(
                encoding["pixel_values"].shape,
                (
                    1,
                    self.image_processor_tester.num_channels,
                    self.image_processor_tester.size["height"],
                    self.image_processor_tester.size["width"],
                ),
```

*Note: Showing first 200 lines of 354 total lines. See original file for complete content.*

## High-Level Overview

This file `test_image_processing_dpt.py` is located at `tests/models/dpt` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import unittest`
- `import numpy`
- `from datasets import load_dataset`
- `from transformers.file_utils import is_torch_available, is_vision_available`
- `from transformers.testing_utils import require_torch, require_vision`
- `from transformers.utils import is_torchvision_available`
- `from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`DPTImageProcessingTester`**: A class implementing specific functionality
- **`DPTImageProcessingTest`**: A class implementing specific functionality

### Functions Defined

This file defines the following functions:

- **`prepare_semantic_single_inputs()`**: Function providing specific functionality
- **`prepare_semantic_batch_inputs()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from tests.models.dpt.test_image_processing_dpt import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `tests/models/dpt/`

This location suggests it contains test code for validation and quality assurance.

## Performance & Complexity

- **Lines of Code**: 354
- **File Size**: 16,254 bytes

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
pytest tests/models/dpt/test_image_processing_dpt.py
```

## Related Files

- See `tests/models/dpt/index.md` for an index of related files in this folder
- See `tests/models/dpt/doc.md` for folder-level documentation
- See `tests/models/dpt/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`test_image_processing_dpt.py_kw.md`](./test_image_processing_dpt.py_kw.md)
- **Original source**: `../../tests/models/dpt/test_image_processing_dpt.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
