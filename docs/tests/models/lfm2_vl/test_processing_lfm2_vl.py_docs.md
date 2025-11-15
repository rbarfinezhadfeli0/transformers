# Documentation for `tests/models/lfm2_vl/test_processing_lfm2_vl.py`

## File Metadata

- **Full Path**: `tests/models/lfm2_vl/test_processing_lfm2_vl.py`
- **File Size**: 21,934 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# Copyright 2025 HuggingFace Inc.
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

import math
import shutil
import tempfile
import unittest

import numpy as np

from transformers import AutoTokenizer, Lfm2VlProcessor
from transformers.testing_utils import require_torch, require_vision
from transformers.utils import is_torchvision_available, is_vision_available

from ...test_processing_common import ProcessorTesterMixin


if is_vision_available():
    from PIL import Image

    if is_torchvision_available():
        from transformers import Lfm2VlImageProcessorFast


@require_torch
@require_vision
class Lfm2VlProcessorTest(ProcessorTesterMixin, unittest.TestCase):
    processor_class = Lfm2VlProcessor

    @classmethod
    def setUpClass(cls):
        cls.tmpdirname = tempfile.mkdtemp()
        processor_kwargs = cls.prepare_processor_dict()
        image_processor = Lfm2VlImageProcessorFast(
            tile_size=14,
            min_image_tokens=2,
            max_image_tokens=10,
            encoder_patch_size=2,
            do_image_splitting=False,
        )
        tokenizer = AutoTokenizer.from_pretrained("LiquidAI/LFM2-VL-1.6B", **processor_kwargs)

        processor = Lfm2VlProcessor(tokenizer=tokenizer, image_processor=image_processor, **processor_kwargs)
        processor.save_pretrained(cls.tmpdirname)

        # Create images with different sizes
        cls.small_image = Image.new("RGB", (256, 256))
        cls.large_image = Image.new("RGB", (512, 1024))
        cls.high_res_image = Image.new("RGB", (1024, 1024))

        cls.bos_token = processor.tokenizer.bos_token
        cls.image_token = processor.image_token

        cls.bos_token_id = processor.tokenizer.convert_tokens_to_ids(cls.bos_token)
        cls.image_token_id = processor.image_token_id
        cls.image_start_token_id = processor.tokenizer.convert_tokens_to_ids(processor.image_start_token)
        cls.image_end_token_id = processor.tokenizer.convert_tokens_to_ids(processor.image_end_token)
        cls.padding_token_id = processor.tokenizer.pad_token_id
        cls.image_thumbnail_token_id = processor.tokenizer.convert_tokens_to_ids(processor.image_thumbnail_token)

    def get_tokenizer(self, **kwargs):
        return Lfm2VlProcessor.from_pretrained(self.tmpdirname, **kwargs).tokenizer

    def get_image_processor(self, **kwargs):
        return Lfm2VlProcessor.from_pretrained(self.tmpdirname, **kwargs).image_processor

    def get_processor(self, **kwargs):
        return Lfm2VlProcessor.from_pretrained(self.tmpdirname, **kwargs)

    @staticmethod
    def prepare_processor_dict():
        chat_template = (
            "{{bos_token}}{% for message in messages %}"
            "{{'<|im_start|>' + message['role'] + '\n'}}"
            "{% if message['content'] is string %}"
            "{{ message['content'] }}"
            "{% else %}"
            "{% for content in message['content'] %}"
            "{% if content['type'] == 'image' %}"
            "{{ '<image>' }}"
            "{% elif content['type'] == 'text' %}"
            "{{ content['text'] }}"
            "{% endif %}"
            "{% endfor %}"
            "{% endif %}"
            "{{'<|im_end|>\n'}}"
            "{% endfor %}"
            "{% if add_generation_prompt %}"
            "{{'<|im_start|>assistant\n' }}"
            "{% endif %}"
        )
        return {"chat_template": chat_template}

    # Override as Lfm2VL needs images/video to be an explicitly nested batch
    def prepare_image_inputs(self, batch_size=None):
        """This function prepares a list of PIL images for testing"""
        images = super().prepare_image_inputs(batch_size)
        if isinstance(images, (list, tuple)):
            images = [[image] for image in images]
        return images

    def get_split_image_expected_tokens(self, processor, image_rows, image_cols, add_thumbnail, image_seq_len):
        text_split_images = [self.image_start_token_id]
        num_patches_tile = processor.image_processor.tile_size // processor.image_processor.encoder_patch_size
        tile_seq_len = math.ceil(num_patches_tile / processor.image_processor.downsample_factor) ** 2
        for n_h in range(image_rows):
            for n_w in range(image_cols):
                text_split_images += (
                    processor.tokenizer(f"<|img_row_{n_h + 1}_col_{n_w + 1}|>", add_special_tokens=False)["input_ids"]
                    + [self.image_token_id] * tile_seq_len
                )
        if add_thumbnail:
            text_split_images += [self.image_thumbnail_token_id] + [self.image_token_id] * image_seq_len
        text_split_images += [self.image_end_token_id]
        return text_split_images

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmpdirname, ignore_errors=True)

    def test_process_interleaved_images_prompts_no_image_splitting_single_image(self):
        processor_components = self.prepare_components()
        processor_components["tokenizer"] = self.get_component("tokenizer", padding_side="left")
        processor_components["image_processor"] = self.get_component("image_processor", do_image_splitting=False)
        processor_kwargs = self.prepare_processor_dict()

        processor = self.processor_class(**processor_components, **processor_kwargs)
        image_str = "<image>"

        # Test that a single image is processed correctly
        inputs = processor(images=self.small_image, text=image_str)
        encoder_feature_dims = (
            3 * processor.image_processor.encoder_patch_size * processor.image_processor.encoder_patch_size
        )
        self.assertEqual(
            np.array(inputs["pixel_values"]).shape,
            (1, processor.image_processor.max_num_patches, encoder_feature_dims),
        )
        self.assertEqual(
            np.array(inputs["pixel_attention_mask"]).shape, (1, processor.image_processor.max_num_patches)
        )
        self.assertListEqual(inputs["spatial_shapes"].tolist(), [[6, 6]])
        # fmt: on

    def test_process_interleaved_images_prompts_no_image_splitting_single_image_with_text(self):
        processor_components = self.prepare_components()
        processor_components["tokenizer"] = self.get_component("tokenizer", padding_side="left")
        processor_components["image_processor"] = self.get_component("image_processor", do_image_splitting=False)
        processor_kwargs = self.prepare_processor_dict()

        processor = self.processor_class(**processor_components, **processor_kwargs)

        image_str = "<image>"
        text_str = "In this image, we see"
        text = image_str + text_str
        inputs = processor(text=text, images=self.small_image)

        # fmt: off
        tokenized_sentence = processor.tokenizer(text_str, add_special_tokens=False)
        expected_input_ids = [[self.image_start_token_id] + [self.image_token_id] * 9 + [self.image_end_token_id] + tokenized_sentence["input_ids"]]
        self.assertEqual(inputs["input_ids"], expected_input_ids)
        self.assertEqual(inputs["attention_mask"], [[1] * len(expected_input_ids[0])])
        encoder_feature_dims = 3 * processor.image_processor.encoder_patch_size * processor.image_processor.encoder_patch_size
        self.assertEqual(np.array(inputs["pixel_values"]).shape, (1, processor.image_processor.max_num_patches, encoder_feature_dims))
        self.assertEqual(np.array(inputs["pixel_attention_mask"]).shape, (1, processor.image_processor.max_num_patches))
        self.assertListEqual(inputs["spatial_shapes"].tolist(), [[6, 6]])
        # fmt: on

    def test_process_interleaved_images_prompts_no_image_splitting_multiple_images(self):
        processor_components = self.prepare_components()
        processor_components["tokenizer"] = self.get_component("tokenizer", padding_side="left")
        processor_components["image_processor"] = self.get_component("image_processor", do_image_splitting=False)
        processor_kwargs = self.prepare_processor_dict()

        processor = self.processor_class(**processor_components, **processor_kwargs)

        image_str = "<image>"
        text_str_1 = "In this image, we see"
        text_str_2 = "In this image, we see"

        text = [
            image_str + text_str_1,
            image_str + image_str + text_str_2,
        ]
        images = [[self.small_image], [self.small_image, self.small_image]]

        inputs = processor(text=text, images=images, padding=True)

        tokenized_sentence_1 = processor.tokenizer(text_str_1, add_special_tokens=False)
```

*Note: Showing first 200 lines of 468 total lines. See original file for complete content.*

## High-Level Overview

This file `test_processing_lfm2_vl.py` is located at `tests/models/lfm2_vl` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import math`
- `import shutil`
- `import tempfile`
- `import unittest`
- `import numpy`
- `from transformers import AutoTokenizer, Lfm2VlProcessor`
- `from transformers.testing_utils import require_torch, require_vision`
- `from transformers.utils import is_torchvision_available, is_vision_available`
- `from ...test_processing_common import ProcessorTesterMixin`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`Lfm2VlProcessorTest`**: A class implementing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from tests.models.lfm2_vl.test_processing_lfm2_vl import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `tests/models/lfm2_vl/`

This location suggests it contains test code for validation and quality assurance.

## Performance & Complexity

- **Lines of Code**: 468
- **File Size**: 21,934 bytes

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
pytest tests/models/lfm2_vl/test_processing_lfm2_vl.py
```

## Related Files

- See `tests/models/lfm2_vl/index.md` for an index of related files in this folder
- See `tests/models/lfm2_vl/doc.md` for folder-level documentation
- See `tests/models/lfm2_vl/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`test_processing_lfm2_vl.py_kw.md`](./test_processing_lfm2_vl.py_kw.md)
- **Original source**: `../../tests/models/lfm2_vl/test_processing_lfm2_vl.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
