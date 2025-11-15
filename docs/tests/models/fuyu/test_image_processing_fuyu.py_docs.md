# Documentation for `tests/models/fuyu/test_image_processing_fuyu.py`

## File Metadata

- **Full Path**: `tests/models/fuyu/test_image_processing_fuyu.py`
- **File Size**: 21,243 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
import io
import unittest

import httpx
import numpy as np
import pytest
from packaging import version

from transformers.image_utils import SizeDict
from transformers.testing_utils import (
    require_torch,
    require_torch_accelerator,
    require_torchvision,
    require_vision,
    slow,
    torch_device,
)
from transformers.utils import is_torch_available, is_vision_available

from ...test_image_processing_common import ImageProcessingTestMixin


if is_torch_available() and is_vision_available():
    import torch

    from transformers import FuyuImageProcessor, FuyuImageProcessorFast

if is_vision_available():
    from PIL import Image


class FuyuImageProcessingTester:
    def __init__(
        self,
        parent,
        batch_size=3,
        num_channels=3,
        image_size=18,
        min_resolution=30,
        max_resolution=400,
        do_resize=True,
        size=None,
        do_pad=True,
        do_normalize=True,
        image_mean=[0.5, 0.5, 0.5],
        image_std=[0.5, 0.5, 0.5],
        do_rescale=True,
        rescale_factor=1 / 255,
        patch_size=None,
    ):
        size = size if size is not None else {"height": 180, "width": 360}
        patch_size = patch_size if patch_size is not None else {"height": 30, "width": 30}
        self.parent = parent
        self.batch_size = batch_size
        self.num_channels = num_channels
        self.image_size = image_size
        self.min_resolution = 30
        self.max_resolution = 360
        self.do_resize = do_resize
        self.size = size
        self.do_pad = do_pad
        self.do_normalize = do_normalize
        self.image_mean = image_mean
        self.image_std = image_std
        self.do_rescale = do_rescale
        self.rescale_factor = rescale_factor
        self.patch_size = patch_size

    def prepare_image_processor_dict(self):
        return {
            "do_resize": self.do_resize,
            "size": self.size,
            "do_pad": self.do_pad,
            "do_normalize": self.do_normalize,
            "image_mean": self.image_mean,
            "image_std": self.image_std,
            "do_rescale": self.do_rescale,
            "rescale_factor": self.rescale_factor,
            "patch_size": self.patch_size,
        }

    def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):
        """Prepares a batch of images for testing"""
        if equal_resolution:
            image_inputs = [
                np.random.randint(
                    0, 256, (self.num_channels, self.max_resolution, self.max_resolution), dtype=np.uint8
                )
                for _ in range(self.batch_size)
            ]
        else:
            heights = [
                h - (h % 30) for h in np.random.randint(self.min_resolution, self.max_resolution, self.batch_size)
            ]
            widths = [
                w - (w % 30) for w in np.random.randint(self.min_resolution, self.max_resolution, self.batch_size)
            ]

            image_inputs = [
                np.random.randint(0, 256, (self.num_channels, height, width), dtype=np.uint8)
                for height, width in zip(heights, widths)
            ]

        if not numpify and not torchify:
            image_inputs = [Image.fromarray(np.moveaxis(img, 0, -1)) for img in image_inputs]

        if torchify:
            image_inputs = [torch.from_numpy(img) for img in image_inputs]

        return image_inputs

    def expected_output_image_shape(self, images):
        return self.num_channels, self.size["height"], self.size["width"]


@require_torch
@require_vision
@require_torchvision
class FuyuImageProcessorTest(ImageProcessingTestMixin, unittest.TestCase):
    image_processing_class = FuyuImageProcessor
    fast_image_processing_class = FuyuImageProcessorFast

    # Skip tests that expect pixel_values output
    test_cast_dtype = None

    def setUp(self):
        self.image_processor_tester = FuyuImageProcessingTester(self)
        self.image_processor_dict = self.image_processor_tester.prepare_image_processor_dict()

        # Initialize image_processor_list (from ImageProcessingTestMixin)
        image_processor_list = []
        if self.test_slow_image_processor and self.image_processing_class:
            image_processor_list.append(self.image_processing_class)
        if self.test_fast_image_processor and self.fast_image_processing_class:
            image_processor_list.append(self.fast_image_processing_class)
        self.image_processor_list = image_processor_list

    def test_call_pil(self):
        """Override to handle Fuyu's custom output structure"""
        for image_processing_class in self.image_processor_list:
            image_processing = image_processing_class(**self.image_processor_dict)
            image_inputs = self.image_processor_tester.prepare_image_inputs(equal_resolution=False)
            for image in image_inputs:
                self.assertIsInstance(image, Image.Image)

            encoded_images = image_processing(image_inputs[0], return_tensors="pt")
            self.assertIn("images", encoded_images)
            self.assertEqual(len(encoded_images.images), 1)

            encoded_images = image_processing(image_inputs, return_tensors="pt")
            self.assertIn("images", encoded_images)
            self.assertEqual(len(encoded_images.images), self.image_processor_tester.batch_size)

    def test_call_numpy(self):
        """Override to handle Fuyu's custom output structure"""
        for image_processing_class in self.image_processor_list:
            image_processing = image_processing_class(**self.image_processor_dict)
            image_inputs = self.image_processor_tester.prepare_image_inputs(equal_resolution=False, numpify=True)
            for image in image_inputs:
                self.assertIsInstance(image, np.ndarray)

            encoded_images = image_processing(image_inputs[0], return_tensors="pt")
            self.assertIn("images", encoded_images)
            self.assertEqual(len(encoded_images.images), 1)

            encoded_images = image_processing(image_inputs, return_tensors="pt")
            self.assertIn("images", encoded_images)
            self.assertEqual(len(encoded_images.images), self.image_processor_tester.batch_size)

    def test_call_pytorch(self):
        """Override to handle Fuyu's custom output structure"""
        for image_processing_class in self.image_processor_list:
            image_processing = image_processing_class(**self.image_processor_dict)
            image_inputs = self.image_processor_tester.prepare_image_inputs(equal_resolution=False, torchify=True)

            for image in image_inputs:
                self.assertIsInstance(image, torch.Tensor)

            encoded_images = image_processing(image_inputs[0], return_tensors="pt")
            self.assertIn("images", encoded_images)
            self.assertEqual(len(encoded_images.images), 1)

            encoded_images = image_processing(image_inputs, return_tensors="pt")
            self.assertIn("images", encoded_images)
            self.assertEqual(len(encoded_images.images), self.image_processor_tester.batch_size)

    def test_call_numpy_4_channels(self):
        """Skip this test as Fuyu doesn't support arbitrary channels"""
        self.skipTest("Fuyu processor is designed for 3-channel RGB images")

    def test_slow_fast_equivalence(self):
        """Override to handle Fuyu's custom output structure"""
        if not self.test_slow_image_processor or not self.test_fast_image_processor:
            self.skipTest(reason="Skipping slow/fast equivalence test")

        if self.image_processing_class is None or self.fast_image_processing_class is None:
            self.skipTest(reason="Skipping slow/fast equivalence test as one of the image processors is not defined")
        dummy_image = Image.open(
            io.BytesIO(
                httpx.get("http://images.cocodataset.org/val2017/000000039769.jpg", follow_redirects=True).content
```

*Note: Showing first 200 lines of 467 total lines. See original file for complete content.*

## High-Level Overview

This file `test_image_processing_fuyu.py` is located at `tests/models/fuyu` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import io`
- `import unittest`
- `import httpx`
- `import numpy`
- `import pytest`
- `from packaging import version`
- `from transformers.image_utils import SizeDict`
- `from transformers.testing_utils import (`
- `from transformers.utils import is_torch_available, is_vision_available`
- `from ...test_image_processing_common import ImageProcessingTestMixin`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`FuyuImageProcessingTester`**: A class implementing specific functionality
- **`FuyuImageProcessorTest`**: A class implementing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from tests.models.fuyu.test_image_processing_fuyu import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `tests/models/fuyu/`

This location suggests it contains test code for validation and quality assurance.

## Performance & Complexity

- **Lines of Code**: 467
- **File Size**: 21,243 bytes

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
pytest tests/models/fuyu/test_image_processing_fuyu.py
```

## Related Files

- See `tests/models/fuyu/index.md` for an index of related files in this folder
- See `tests/models/fuyu/doc.md` for folder-level documentation
- See `tests/models/fuyu/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`test_image_processing_fuyu.py_kw.md`](./test_image_processing_fuyu.py_kw.md)
- **Original source**: `../../tests/models/fuyu/test_image_processing_fuyu.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
