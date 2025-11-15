# Documentation for `tests/models/owlvit/test_processing_owlvit.py`

## File Metadata

- **Full Path**: `tests/models/owlvit/test_processing_owlvit.py`
- **File Size**: 10,530 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# Copyright 2022 The HuggingFace Team. All rights reserved.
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
import os
import shutil
import tempfile
import unittest

import pytest

from transformers import CLIPTokenizer, CLIPTokenizerFast
from transformers.models.clip.tokenization_clip import VOCAB_FILES_NAMES
from transformers.testing_utils import require_vision
from transformers.utils import is_vision_available

from ...test_processing_common import ProcessorTesterMixin


if is_vision_available():
    from transformers import OwlViTImageProcessor, OwlViTProcessor


@require_vision
class OwlViTProcessorTest(ProcessorTesterMixin, unittest.TestCase):
    processor_class = OwlViTProcessor

    def setUp(self):
        self.tmpdirname = tempfile.mkdtemp()

        vocab = ["", "l", "o", "w", "e", "r", "s", "t", "i", "d", "n", "lo", "l</w>", "w</w>", "r</w>", "t</w>", "low</w>", "er</w>", "lowest</w>", "newer</w>", "wider", "<unk>", "<|startoftext|>", "<|endoftext|>"]  # fmt: skip
        vocab_tokens = dict(zip(vocab, range(len(vocab))))
        merges = ["#version: 0.2", "l o", "lo w</w>", "e r</w>", ""]
        self.special_tokens_map = {"unk_token": "<unk>"}

        self.vocab_file = os.path.join(self.tmpdirname, VOCAB_FILES_NAMES["vocab_file"])
        self.merges_file = os.path.join(self.tmpdirname, VOCAB_FILES_NAMES["merges_file"])
        with open(self.vocab_file, "w", encoding="utf-8") as fp:
            fp.write(json.dumps(vocab_tokens) + "\n")
        with open(self.merges_file, "w", encoding="utf-8") as fp:
            fp.write("\n".join(merges))

        image_processor_map = {
            "do_resize": True,
            "size": 20,
            "do_center_crop": True,
            "crop_size": 18,
            "do_normalize": True,
            "image_mean": [0.48145466, 0.4578275, 0.40821073],
            "image_std": [0.26862954, 0.26130258, 0.27577711],
        }
        image_processor = OwlViTImageProcessor(**image_processor_map)
        processor = OwlViTProcessor(tokenizer=self.get_tokenizer(), image_processor=image_processor)
        processor.save_pretrained(self.tmpdirname)

        image_processor = OwlViTImageProcessor.from_pretrained(self.tmpdirname)
        image_processor.save_pretrained(self.tmpdirname)
        tokenizer = CLIPTokenizer.from_pretrained(self.tmpdirname)
        tokenizer.save_pretrained(self.tmpdirname)

    def get_tokenizer(self, **kwargs):
        return CLIPTokenizer.from_pretrained(self.tmpdirname, pad_token="!", **kwargs)

    def get_rust_tokenizer(self, **kwargs):
        return CLIPTokenizerFast.from_pretrained(self.tmpdirname, pad_token="!", **kwargs)

    def get_image_processor(self, **kwargs):
        return OwlViTImageProcessor.from_pretrained(self.tmpdirname, **kwargs)

    def tearDown(self):
        shutil.rmtree(self.tmpdirname)

    def test_save_load_pretrained_default(self):
        tokenizer_slow = self.get_tokenizer()
        tokenizer_fast = self.get_rust_tokenizer()
        image_processor = self.get_image_processor()

        processor_slow = OwlViTProcessor(tokenizer=tokenizer_slow, image_processor=image_processor)
        processor_slow.save_pretrained(self.tmpdirname)
        processor_slow = OwlViTProcessor.from_pretrained(self.tmpdirname, use_fast=False)

        processor_fast = OwlViTProcessor(tokenizer=tokenizer_fast, image_processor=image_processor)
        processor_fast.save_pretrained(self.tmpdirname)
        processor_fast = OwlViTProcessor.from_pretrained(self.tmpdirname)

        self.assertEqual(processor_slow.tokenizer.get_vocab(), tokenizer_slow.get_vocab())
        self.assertEqual(processor_fast.tokenizer.get_vocab(), tokenizer_fast.get_vocab())
        self.assertEqual(tokenizer_slow.get_vocab(), tokenizer_fast.get_vocab())
        self.assertIsInstance(processor_slow.tokenizer, CLIPTokenizer)
        self.assertIsInstance(processor_fast.tokenizer, CLIPTokenizerFast)

        self.assertEqual(processor_slow.image_processor.to_json_string(), image_processor.to_json_string())
        self.assertEqual(processor_fast.image_processor.to_json_string(), image_processor.to_json_string())
        self.assertIsInstance(processor_slow.image_processor, OwlViTImageProcessor)
        self.assertIsInstance(processor_fast.image_processor, OwlViTImageProcessor)

    def test_save_load_pretrained_additional_features(self):
        processor = OwlViTProcessor(tokenizer=self.get_tokenizer(), image_processor=self.get_image_processor())
        processor.save_pretrained(self.tmpdirname)

        tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")
        image_processor_add_kwargs = self.get_image_processor(do_normalize=False)

        processor = OwlViTProcessor.from_pretrained(
            self.tmpdirname, bos_token="(BOS)", eos_token="(EOS)", pad_token="!", do_normalize=False
        )

        self.assertEqual(processor.tokenizer.get_vocab(), tokenizer_add_kwargs.get_vocab())
        self.assertIsInstance(processor.tokenizer, CLIPTokenizerFast)

        self.assertEqual(processor.image_processor.to_json_string(), image_processor_add_kwargs.to_json_string())
        self.assertIsInstance(processor.image_processor, OwlViTImageProcessor)

    def test_image_processor(self):
        image_processor = self.get_image_processor()
        tokenizer = self.get_tokenizer()

        processor = OwlViTProcessor(tokenizer=tokenizer, image_processor=image_processor)

        image_input = self.prepare_image_inputs()

        input_image_proc = image_processor(image_input, return_tensors="np")
        input_processor = processor(images=image_input, return_tensors="np")

        for key in input_image_proc:
            self.assertAlmostEqual(input_image_proc[key].sum(), input_processor[key].sum(), delta=1e-2)

    def test_tokenizer(self):
        image_processor = self.get_image_processor()
        tokenizer = self.get_tokenizer()

        processor = OwlViTProcessor(tokenizer=tokenizer, image_processor=image_processor)

        input_str = "lower newer"

        encoded_processor = processor(text=input_str, return_tensors="np")

        encoded_tok = tokenizer(input_str, return_tensors="np")

        for key in encoded_tok:
            self.assertListEqual(encoded_tok[key][0].tolist(), encoded_processor[key][0].tolist())

    def test_processor(self):
        image_processor = self.get_image_processor()
        tokenizer = self.get_tokenizer()

        processor = OwlViTProcessor(tokenizer=tokenizer, image_processor=image_processor)

        input_str = "lower newer"
        image_input = self.prepare_image_inputs()

        inputs = processor(text=input_str, images=image_input)

        self.assertListEqual(list(inputs.keys()), ["input_ids", "attention_mask", "pixel_values"])

        # test if it raises when no input is passed
        with pytest.raises(ValueError):
            processor()

    def test_processor_with_text_list(self):
        model_name = "google/owlvit-base-patch32"
        processor = OwlViTProcessor.from_pretrained(model_name)

        input_text = ["cat", "nasa badge"]
        inputs = processor(text=input_text)

        seq_length = 16
        self.assertListEqual(list(inputs.keys()), ["input_ids", "attention_mask"])
        self.assertEqual(inputs["input_ids"].shape, (2, seq_length))

        # test if it raises when no input is passed
        with pytest.raises(ValueError):
            processor()

    def test_processor_with_nested_text_list(self):
        model_name = "google/owlvit-base-patch32"
        processor = OwlViTProcessor.from_pretrained(model_name)

        input_texts = [["cat", "nasa badge"], ["person"]]
        inputs = processor(text=input_texts)

        seq_length = 16
        batch_size = len(input_texts)
        num_max_text_queries = max(len(texts) for texts in input_texts)

        self.assertListEqual(list(inputs.keys()), ["input_ids", "attention_mask"])
        self.assertEqual(inputs["input_ids"].shape, (batch_size * num_max_text_queries, seq_length))

        # test if it raises when no input is passed
```

*Note: Showing first 200 lines of 252 total lines. See original file for complete content.*

## High-Level Overview

This file `test_processing_owlvit.py` is located at `tests/models/owlvit` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import json`
- `import os`
- `import shutil`
- `import tempfile`
- `import unittest`
- `import pytest`
- `from transformers import CLIPTokenizer, CLIPTokenizerFast`
- `from transformers.models.clip.tokenization_clip import VOCAB_FILES_NAMES`
- `from transformers.testing_utils import require_vision`
- `from transformers.utils import is_vision_available`
- `from ...test_processing_common import ProcessorTesterMixin`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`OwlViTProcessorTest`**: A class implementing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from tests.models.owlvit.test_processing_owlvit import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `tests/models/owlvit/`

This location suggests it contains test code for validation and quality assurance.

## Performance & Complexity

- **Lines of Code**: 252
- **File Size**: 10,530 bytes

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
pytest tests/models/owlvit/test_processing_owlvit.py
```

## Related Files

- See `tests/models/owlvit/index.md` for an index of related files in this folder
- See `tests/models/owlvit/doc.md` for folder-level documentation
- See `tests/models/owlvit/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`test_processing_owlvit.py_kw.md`](./test_processing_owlvit.py_kw.md)
- **Original source**: `../../tests/models/owlvit/test_processing_owlvit.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
