# Documentation for `tests/models/superglue/test_image_processing_superglue.py`

## File Metadata

- **Full Path**: `tests/models/superglue/test_image_processing_superglue.py`
- **File Size**: 25,114 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# Copyright 2024 The HuggingFace Team. All rights reserved.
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
import time
import unittest

import numpy as np
import pytest
from packaging import version
from parameterized import parameterized

from transformers.testing_utils import (
    require_torch,
    require_torch_accelerator,
    require_vision,
    slow,
    torch_device,
)
from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available

from ...test_image_processing_common import (
    ImageProcessingTestMixin,
    prepare_image_inputs,
)


if is_torch_available():
    import numpy as np
    import torch

    from transformers.models.superglue.modeling_superglue import KeypointMatchingOutput

if is_vision_available():
    from transformers import SuperGlueImageProcessor

    if is_torchvision_available():
        from transformers import SuperGlueImageProcessorFast


def random_array(size):
    return np.random.randint(255, size=size)


def random_tensor(size):
    return torch.rand(size)


class SuperGlueImageProcessingTester:
    def __init__(
        self,
        parent,
        batch_size=6,
        num_channels=3,
        image_size=18,
        min_resolution=30,
        max_resolution=400,
        do_resize=True,
        size=None,
        do_grayscale=True,
    ):
        size = size if size is not None else {"height": 480, "width": 640}
        self.parent = parent
        self.batch_size = batch_size
        self.num_channels = num_channels
        self.image_size = image_size
        self.min_resolution = min_resolution
        self.max_resolution = max_resolution
        self.do_resize = do_resize
        self.size = size
        self.do_grayscale = do_grayscale

    def prepare_image_processor_dict(self):
        return {
            "do_resize": self.do_resize,
            "size": self.size,
            "do_grayscale": self.do_grayscale,
        }

    def expected_output_image_shape(self, images):
        return 2, self.num_channels, self.size["height"], self.size["width"]

    def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False, pairs=True, batch_size=None):
        batch_size = batch_size if batch_size is not None else self.batch_size
        image_inputs = prepare_image_inputs(
            batch_size=batch_size,
            num_channels=self.num_channels,
            min_resolution=self.min_resolution,
            max_resolution=self.max_resolution,
            equal_resolution=equal_resolution,
            numpify=numpify,
            torchify=torchify,
        )
        if pairs:
            image_inputs = [image_inputs[i : i + 2] for i in range(0, len(image_inputs), 2)]
        return image_inputs

    def prepare_keypoint_matching_output(self, pixel_values):
        max_number_keypoints = 50
        batch_size = len(pixel_values)
        mask = torch.zeros((batch_size, 2, max_number_keypoints), dtype=torch.int)
        keypoints = torch.zeros((batch_size, 2, max_number_keypoints, 2))
        matches = torch.full((batch_size, 2, max_number_keypoints), -1, dtype=torch.int)
        scores = torch.zeros((batch_size, 2, max_number_keypoints))
        for i in range(batch_size):
            random_number_keypoints0 = np.random.randint(10, max_number_keypoints)
            random_number_keypoints1 = np.random.randint(10, max_number_keypoints)
            random_number_matches = np.random.randint(5, min(random_number_keypoints0, random_number_keypoints1))
            mask[i, 0, :random_number_keypoints0] = 1
            mask[i, 1, :random_number_keypoints1] = 1
            keypoints[i, 0, :random_number_keypoints0] = torch.rand((random_number_keypoints0, 2))
            keypoints[i, 1, :random_number_keypoints1] = torch.rand((random_number_keypoints1, 2))
            random_matches_indices0 = torch.randperm(random_number_keypoints1, dtype=torch.int)[:random_number_matches]
            random_matches_indices1 = torch.randperm(random_number_keypoints0, dtype=torch.int)[:random_number_matches]
            matches[i, 0, random_matches_indices1] = random_matches_indices0
            matches[i, 1, random_matches_indices0] = random_matches_indices1
            scores[i, 0, random_matches_indices1] = torch.rand((random_number_matches,))
            scores[i, 1, random_matches_indices0] = torch.rand((random_number_matches,))
        return KeypointMatchingOutput(mask=mask, keypoints=keypoints, matches=matches, matching_scores=scores)


@require_torch
@require_vision
class SuperGlueImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):
    image_processing_class = SuperGlueImageProcessor if is_vision_available() else None
    fast_image_processing_class = SuperGlueImageProcessorFast if is_torchvision_available() else None

    def setUp(self) -> None:
        super().setUp()
        self.image_processor_tester = SuperGlueImageProcessingTester(self)

    @property
    def image_processor_dict(self):
        return self.image_processor_tester.prepare_image_processor_dict()

    def test_image_processing(self):
        for image_processing_class in self.image_processor_list:
            image_processing = image_processing_class(**self.image_processor_dict)
            self.assertTrue(hasattr(image_processing, "do_resize"))
            self.assertTrue(hasattr(image_processing, "size"))
            self.assertTrue(hasattr(image_processing, "do_rescale"))
            self.assertTrue(hasattr(image_processing, "rescale_factor"))
            self.assertTrue(hasattr(image_processing, "do_grayscale"))

    def test_image_processor_from_dict_with_kwargs(self):
        for image_processing_class in self.image_processor_list:
            image_processor = image_processing_class.from_dict(self.image_processor_dict)
            self.assertEqual(image_processor.size, {"height": 480, "width": 640})

            image_processor = image_processing_class.from_dict(
                self.image_processor_dict, size={"height": 42, "width": 42}
            )
            self.assertEqual(image_processor.size, {"height": 42, "width": 42})

    @unittest.skip(reason="SuperPointImageProcessor is always supposed to return a grayscaled image")
    def test_call_numpy_4_channels(self):
        pass

    def test_number_and_format_of_images_in_input(self):
        for image_processing_class in self.image_processor_list:
            image_processor = image_processing_class.from_dict(self.image_processor_dict)

            # Cases where the number of images and the format of lists in the input is correct
            image_input = self.image_processor_tester.prepare_image_inputs(pairs=False, batch_size=2)
            image_processed = image_processor.preprocess(image_input, return_tensors="pt")
            self.assertEqual((1, 2, 3, 480, 640), tuple(image_processed["pixel_values"].shape))

            image_input = self.image_processor_tester.prepare_image_inputs(pairs=True, batch_size=2)
            image_processed = image_processor.preprocess(image_input, return_tensors="pt")
            self.assertEqual((1, 2, 3, 480, 640), tuple(image_processed["pixel_values"].shape))

            image_input = self.image_processor_tester.prepare_image_inputs(pairs=True, batch_size=4)
            image_processed = image_processor.preprocess(image_input, return_tensors="pt")
            self.assertEqual((2, 2, 3, 480, 640), tuple(image_processed["pixel_values"].shape))

            image_input = self.image_processor_tester.prepare_image_inputs(pairs=True, batch_size=6)
            image_processed = image_processor.preprocess(image_input, return_tensors="pt")
            self.assertEqual((3, 2, 3, 480, 640), tuple(image_processed["pixel_values"].shape))

            # Cases where the number of images or the format of lists in the input is incorrect
            ## List of 4 images
            image_input = self.image_processor_tester.prepare_image_inputs(pairs=False, batch_size=4)
            with self.assertRaises(ValueError) as cm:
                image_processor.preprocess(image_input, return_tensors="pt")
            self.assertEqual(ValueError, cm.exception.__class__)

            ## List of 3 images
            image_input = self.image_processor_tester.prepare_image_inputs(pairs=False, batch_size=3)
            with self.assertRaises(ValueError) as cm:
                image_processor.preprocess(image_input, return_tensors="pt")
            self.assertEqual(ValueError, cm.exception.__class__)
```

*Note: Showing first 200 lines of 487 total lines. See original file for complete content.*

## High-Level Overview

This file `test_image_processing_superglue.py` is located at `tests/models/superglue` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import time`
- `import unittest`
- `import numpy`
- `import pytest`
- `from packaging import version`
- `from parameterized import parameterized`
- `from transformers.testing_utils import (`
- `from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available`
- `from ...test_image_processing_common import (`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`SuperGlueImageProcessingTester`**: A class implementing specific functionality
- **`SuperGlueImageProcessingTest`**: A class implementing specific functionality

### Functions Defined

This file defines the following functions:

- **`random_array()`**: Function providing specific functionality
- **`random_tensor()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from tests.models.superglue.test_image_processing_superglue import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `tests/models/superglue/`

This location suggests it contains test code for validation and quality assurance.

## Performance & Complexity

- **Lines of Code**: 487
- **File Size**: 25,114 bytes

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

This file appears to be a test file. To run tests:

```bash
pytest tests/models/superglue/test_image_processing_superglue.py
```

## Related Files

- See `tests/models/superglue/index.md` for an index of related files in this folder
- See `tests/models/superglue/doc.md` for folder-level documentation
- See `tests/models/superglue/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`test_image_processing_superglue.py_kw.md`](./test_image_processing_superglue.py_kw.md)
- **Original source**: `../../tests/models/superglue/test_image_processing_superglue.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
