# Documentation for `tests/models/sam2_video/test_processor_sam2_video.py`

## File Metadata

- **Full Path**: `tests/models/sam2_video/test_processor_sam2_video.py`
- **File Size**: 6,402 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# Copyright 2025 The HuggingFace Team. All rights reserved.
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
import shutil
import tempfile
import unittest

import numpy as np

from transformers.testing_utils import (
    require_torch,
    require_torchvision,
    require_vision,
)
from transformers.utils import is_torch_available, is_vision_available


if is_vision_available():
    from transformers import AutoProcessor, Sam2ImageProcessorFast, Sam2VideoProcessor, Sam2VideoVideoProcessor

if is_torch_available():
    import torch


@require_vision
@require_torchvision
class Sam2ProcessorTest(unittest.TestCase):
    def setUp(self):
        self.tmpdirname = tempfile.mkdtemp()
        image_processor = Sam2ImageProcessorFast()
        video_processor = Sam2VideoVideoProcessor()
        processor = Sam2VideoProcessor(image_processor, video_processor)
        processor.save_pretrained(self.tmpdirname)

    def get_image_processor(self, **kwargs):
        return AutoProcessor.from_pretrained(self.tmpdirname, **kwargs).image_processor

    def get_video_processor(self, **kwargs):
        return AutoProcessor.from_pretrained(self.tmpdirname, **kwargs).video_processor

    def tearDown(self):
        shutil.rmtree(self.tmpdirname)

    def prepare_image_inputs(self):
        """This function prepares a list of PIL images, or a list of numpy arrays if one specifies numpify=True,
        or a list of PyTorch tensors if one specifies torchify=True.
        """
        image_inputs = torch.randint(0, 256, size=(1, 3, 30, 400), dtype=torch.uint8)
        # image_inputs = [Image.fromarray(np.moveaxis(x, 0, -1)) for x in image_inputs]
        return image_inputs

    def prepare_mask_inputs(self):
        """This function prepares a list of PIL images, or a list of numpy arrays if one specifies numpify=True,
        or a list of PyTorch tensors if one specifies torchify=True.
        """
        mask_inputs = torch.randint(0, 256, size=(1, 30, 400), dtype=torch.uint8)
        # mask_inputs = [Image.fromarray(x) for x in mask_inputs]
        return mask_inputs

    def test_save_load_pretrained_additional_features(self):
        image_processor = self.get_image_processor()
        video_processor = self.get_video_processor()

        processor = Sam2VideoProcessor(image_processor=image_processor, video_processor=video_processor)
        processor.save_pretrained(self.tmpdirname)

        image_processor_add_kwargs = self.get_image_processor(do_normalize=False, padding_value=1.0)

        processor = Sam2VideoProcessor.from_pretrained(self.tmpdirname, do_normalize=False, padding_value=1.0)

        self.assertEqual(processor.image_processor.to_json_string(), image_processor_add_kwargs.to_json_string())
        self.assertIsInstance(processor.image_processor, Sam2ImageProcessorFast)
        self.assertIsInstance(processor.video_processor, Sam2VideoVideoProcessor)

    def test_image_processor_no_masks(self):
        image_processor = self.get_image_processor()
        video_processor = self.get_video_processor()

        processor = Sam2VideoProcessor(image_processor=image_processor, video_processor=video_processor)

        image_input = self.prepare_image_inputs()

        input_feat_extract = image_processor(image_input)
        input_processor = processor(images=image_input)

        for key in input_feat_extract.keys():
            if key == "pixel_values":
                for input_feat_extract_item, input_processor_item in zip(
                    input_feat_extract[key], input_processor[key]
                ):
                    np.testing.assert_array_equal(input_feat_extract_item, input_processor_item)
            else:
                self.assertEqual(input_feat_extract[key], input_processor[key])

        for image in input_feat_extract.pixel_values:
            self.assertEqual(image.shape, (3, 1024, 1024))

        for original_size in input_feat_extract.original_sizes:
            np.testing.assert_array_equal(original_size, np.array([30, 400]))

    def test_image_processor_with_masks(self):
        image_processor = self.get_image_processor()
        video_processor = self.get_video_processor()

        processor = Sam2VideoProcessor(image_processor=image_processor, video_processor=video_processor)

        image_input = self.prepare_image_inputs()
        mask_input = self.prepare_mask_inputs()

        input_feat_extract = image_processor(images=image_input, segmentation_maps=mask_input, return_tensors="pt")
        input_processor = processor(images=image_input, segmentation_maps=mask_input, return_tensors="pt")

        for key in input_feat_extract.keys():
            self.assertAlmostEqual(input_feat_extract[key].sum(), input_processor[key].sum(), delta=1e-2)

        for label in input_feat_extract.labels:
            self.assertEqual(label.shape, (256, 256))

    @require_torch
    def test_post_process_masks(self):
        image_processor = self.get_image_processor()
        video_processor = self.get_video_processor()

        processor = Sam2VideoProcessor(image_processor=image_processor, video_processor=video_processor)
        dummy_masks = [torch.ones((1, 3, 5, 5))]

        original_sizes = [[1764, 2646]]

        masks = processor.post_process_masks(dummy_masks, original_sizes)
        self.assertEqual(masks[0].shape, (1, 3, 1764, 2646))

        masks = processor.post_process_masks(dummy_masks, torch.tensor(original_sizes))
        self.assertEqual(masks[0].shape, (1, 3, 1764, 2646))

        # should also work with np
        dummy_masks = [np.ones((1, 3, 5, 5))]
        masks = processor.post_process_masks(dummy_masks, np.array(original_sizes))

        self.assertEqual(masks[0].shape, (1, 3, 1764, 2646))

        dummy_masks = [[1, 0], [0, 1]]
        with self.assertRaises(TypeError):
            masks = processor.post_process_masks(dummy_masks, np.array(original_sizes))

```

## High-Level Overview

This file `test_processor_sam2_video.py` is located at `tests/models/sam2_video` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import shutil`
- `import tempfile`
- `import unittest`
- `import numpy`
- `from transformers.testing_utils import (`
- `from transformers.utils import is_torch_available, is_vision_available`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`Sam2ProcessorTest`**: A class implementing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from tests.models.sam2_video.test_processor_sam2_video import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `tests/models/sam2_video/`

This location suggests it contains test code for validation and quality assurance.

## Performance & Complexity

- **Lines of Code**: 154
- **File Size**: 6,402 bytes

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
pytest tests/models/sam2_video/test_processor_sam2_video.py
```

## Related Files

- See `tests/models/sam2_video/index.md` for an index of related files in this folder
- See `tests/models/sam2_video/doc.md` for folder-level documentation
- See `tests/models/sam2_video/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`test_processor_sam2_video.py_kw.md`](./test_processor_sam2_video.py_kw.md)
- **Original source**: `../../tests/models/sam2_video/test_processor_sam2_video.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
