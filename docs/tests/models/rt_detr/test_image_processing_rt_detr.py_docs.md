# Documentation for `tests/models/rt_detr/test_image_processing_rt_detr.py`

## File Metadata

- **Full Path**: `tests/models/rt_detr/test_image_processing_rt_detr.py`
- **File Size**: 20,189 bytes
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
import json
import unittest

from transformers.image_utils import load_image
from transformers.testing_utils import (
    require_torch,
    require_torch_accelerator,
    require_torchvision,
    require_vision,
    slow,
    torch_device,
)
from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available

from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs
from ...test_processing_common import url_to_local_path


if is_vision_available():
    from PIL import Image

    from transformers import RTDetrImageProcessor, RTDetrImageProcessorFast

if is_torch_available():
    import torch


class RTDetrImageProcessingTester:
    def __init__(
        self,
        parent,
        batch_size=4,
        num_channels=3,
        do_resize=True,
        size=None,
        do_rescale=True,
        rescale_factor=1 / 255,
        do_normalize=False,
        do_pad=False,
        return_tensors="pt",
    ):
        self.parent = parent
        self.batch_size = batch_size
        self.num_channels = num_channels
        self.do_resize = do_resize
        self.size = size if size is not None else {"height": 640, "width": 640}
        self.do_rescale = do_rescale
        self.rescale_factor = rescale_factor
        self.do_normalize = do_normalize
        self.do_pad = do_pad
        self.return_tensors = return_tensors

    def prepare_image_processor_dict(self):
        return {
            "do_resize": self.do_resize,
            "size": self.size,
            "do_rescale": self.do_rescale,
            "rescale_factor": self.rescale_factor,
            "do_normalize": self.do_normalize,
            "do_pad": self.do_pad,
            "return_tensors": self.return_tensors,
        }

    def get_expected_values(self):
        return self.size["height"], self.size["width"]

    def expected_output_image_shape(self, images):
        height, width = self.get_expected_values()
        return self.num_channels, height, width

    def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):
        return prepare_image_inputs(
            batch_size=self.batch_size,
            num_channels=self.num_channels,
            min_resolution=30,
            max_resolution=400,
            equal_resolution=equal_resolution,
            numpify=numpify,
            torchify=torchify,
        )


@require_torch
@require_vision
class RtDetrImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):
    image_processing_class = RTDetrImageProcessor if is_vision_available() else None
    fast_image_processing_class = RTDetrImageProcessorFast if is_torchvision_available() else None

    def setUp(self):
        super().setUp()
        self.image_processor_tester = RTDetrImageProcessingTester(self)

    @property
    def image_processor_dict(self):
        return self.image_processor_tester.prepare_image_processor_dict()

    def test_image_processor_properties(self):
        for image_processing_class in self.image_processor_list:
            image_processing = image_processing_class(**self.image_processor_dict)
            self.assertTrue(hasattr(image_processing, "do_resize"))
            self.assertTrue(hasattr(image_processing, "size"))
            self.assertTrue(hasattr(image_processing, "resample"))
            self.assertTrue(hasattr(image_processing, "do_rescale"))
            self.assertTrue(hasattr(image_processing, "rescale_factor"))
            self.assertTrue(hasattr(image_processing, "return_tensors"))

    def test_image_processor_from_dict_with_kwargs(self):
        for image_processing_class in self.image_processor_list:
            image_processor = image_processing_class.from_dict(self.image_processor_dict)
            self.assertEqual(image_processor.size, {"height": 640, "width": 640})

    def test_valid_coco_detection_annotations(self):
        # prepare image and target
        image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")
        with open("./tests/fixtures/tests_samples/COCO/coco_annotations.txt") as f:
            target = json.loads(f.read())

        params = {"image_id": 39769, "annotations": target}

        for image_processing_class in self.image_processor_list:
            # encode them
            image_processing = image_processing_class.from_pretrained("PekingU/rtdetr_r50vd")

            # legal encodings (single image)
            _ = image_processing(images=image, annotations=params, return_tensors="pt")
            _ = image_processing(images=image, annotations=[params], return_tensors="pt")

            # legal encodings (batch of one image)
            _ = image_processing(images=[image], annotations=params, return_tensors="pt")
            _ = image_processing(images=[image], annotations=[params], return_tensors="pt")

            # legal encoding (batch of more than one image)
            n = 5
            _ = image_processing(images=[image] * n, annotations=[params] * n, return_tensors="pt")

            # example of an illegal encoding (missing the 'image_id' key)
            with self.assertRaises(ValueError) as e:
                image_processing(images=image, annotations={"annotations": target}, return_tensors="pt")

            self.assertTrue(str(e.exception).startswith("Invalid COCO detection annotations"))

            # example of an illegal encoding (unequal lengths of images and annotations)
            with self.assertRaises(ValueError) as e:
                image_processing(images=[image] * n, annotations=[params] * (n - 1), return_tensors="pt")

            self.assertTrue(str(e.exception) == "The number of images (5) and annotations (4) do not match.")

    @slow
    def test_call_pytorch_with_coco_detection_annotations(self):
        # prepare image and target
        image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")
        with open("./tests/fixtures/tests_samples/COCO/coco_annotations.txt") as f:
            target = json.loads(f.read())

        target = {"image_id": 39769, "annotations": target}

        for image_processing_class in self.image_processor_list:
            # encode them
            image_processing = image_processing_class.from_pretrained("PekingU/rtdetr_r50vd")
            encoding = image_processing(images=image, annotations=target, return_tensors="pt")

            # verify pixel values
            expected_shape = torch.Size([1, 3, 640, 640])
            self.assertEqual(encoding["pixel_values"].shape, expected_shape)

            expected_slice = torch.tensor([0.5490, 0.5647, 0.5725])
            torch.testing.assert_close(encoding["pixel_values"][0, 0, 0, :3], expected_slice, rtol=1e-4, atol=1e-4)

            # verify area
            expected_area = torch.tensor([2827.9883, 5403.4761, 235036.7344, 402070.2188, 71068.8281, 79601.2812])
            torch.testing.assert_close(encoding["labels"][0]["area"], expected_area)
            # verify boxes
            expected_boxes_shape = torch.Size([6, 4])
            self.assertEqual(encoding["labels"][0]["boxes"].shape, expected_boxes_shape)
            expected_boxes_slice = torch.tensor([0.5503, 0.2765, 0.0604, 0.2215])
            torch.testing.assert_close(encoding["labels"][0]["boxes"][0], expected_boxes_slice, rtol=1e-3, atol=1e-3)
            # verify image_id
            expected_image_id = torch.tensor([39769])
            torch.testing.assert_close(encoding["labels"][0]["image_id"], expected_image_id)
            # verify is_crowd
            expected_is_crowd = torch.tensor([0, 0, 0, 0, 0, 0])
            torch.testing.assert_close(encoding["labels"][0]["iscrowd"], expected_is_crowd)
            # verify class_labels
            expected_class_labels = torch.tensor([75, 75, 63, 65, 17, 17])
            torch.testing.assert_close(encoding["labels"][0]["class_labels"], expected_class_labels)
            # verify orig_size
            expected_orig_size = torch.tensor([480, 640])
```

*Note: Showing first 200 lines of 437 total lines. See original file for complete content.*

## High-Level Overview

This file `test_image_processing_rt_detr.py` is located at `tests/models/rt_detr` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import json`
- `import unittest`
- `from transformers.image_utils import load_image`
- `from transformers.testing_utils import (`
- `from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available`
- `from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs`
- `from ...test_processing_common import url_to_local_path`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`RTDetrImageProcessingTester`**: A class implementing specific functionality
- **`RtDetrImageProcessingTest`**: A class implementing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from tests.models.rt_detr.test_image_processing_rt_detr import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `tests/models/rt_detr/`

This location suggests it contains test code for validation and quality assurance.

## Performance & Complexity

- **Lines of Code**: 437
- **File Size**: 20,189 bytes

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
pytest tests/models/rt_detr/test_image_processing_rt_detr.py
```

## Related Files

- See `tests/models/rt_detr/index.md` for an index of related files in this folder
- See `tests/models/rt_detr/doc.md` for folder-level documentation
- See `tests/models/rt_detr/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`test_image_processing_rt_detr.py_kw.md`](./test_image_processing_rt_detr.py_kw.md)
- **Original source**: `../../tests/models/rt_detr/test_image_processing_rt_detr.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
