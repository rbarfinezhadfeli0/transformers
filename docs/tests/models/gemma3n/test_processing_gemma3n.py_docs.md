# Documentation for `tests/models/gemma3n/test_processing_gemma3n.py`

## File Metadata

- **Full Path**: `tests/models/gemma3n/test_processing_gemma3n.py`
- **File Size**: 7,307 bytes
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
from parameterized import parameterized

from transformers import GemmaTokenizerFast, SiglipImageProcessorFast, is_speech_available
from transformers.testing_utils import require_sentencepiece, require_torch, require_torchaudio, require_vision

from .test_feature_extraction_gemma3n import floats_list


if is_speech_available():
    from transformers.models.gemma3n import Gemma3nAudioFeatureExtractor, Gemma3nProcessor


# TODO: omni-modal processor can't run tests from `ProcessorTesterMixin`
@require_torch
@require_torchaudio
@require_vision
@require_sentencepiece
class Gemma3nProcessorTest(unittest.TestCase):
    def setUp(self):
        # TODO: update to google?
        self.model_id = "hf-internal-testing/namespace-google-repo_name-gemma-3n-E4B-it"
        self.tmpdirname = tempfile.mkdtemp(suffix="gemma3n")
        self.maxDiff = None

    def get_tokenizer(self, **kwargs):
        return GemmaTokenizerFast.from_pretrained(self.model_id, **kwargs)

    def get_feature_extractor(self, **kwargs):
        return Gemma3nAudioFeatureExtractor.from_pretrained(self.model_id, **kwargs)

    def get_image_processor(self, **kwargs):
        return SiglipImageProcessorFast.from_pretrained(self.model_id, **kwargs)

    def tearDown(self):
        shutil.rmtree(self.tmpdirname)

    def test_save_load_pretrained_default(self):
        # NOTE: feature_extractor and image_processor both use the same filename, preprocessor_config.json, when saved to
        # disk, but the files are overwritten by processor.save_pretrained(). This test does not attempt to address
        # this potential issue, and as such, does not guarantee content accuracy.

        tokenizer = self.get_tokenizer()
        feature_extractor = self.get_feature_extractor()
        image_processor = self.get_image_processor()

        processor = Gemma3nProcessor(
            tokenizer=tokenizer, feature_extractor=feature_extractor, image_processor=image_processor
        )

        processor.save_pretrained(self.tmpdirname, legacy_serialization=False)
        processor = Gemma3nProcessor.from_pretrained(self.tmpdirname)

        self.assertIsInstance(processor.tokenizer, GemmaTokenizerFast)
        self.assertEqual(processor.tokenizer.get_vocab(), tokenizer.get_vocab())

        self.assertIsInstance(processor.feature_extractor, Gemma3nAudioFeatureExtractor)
        self.assertEqual(processor.feature_extractor.to_json_string(), feature_extractor.to_json_string())

    def test_save_load_pretrained_additional_features(self):
        tokenizer = self.get_tokenizer()
        feature_extractor = self.get_feature_extractor()
        image_processor = self.get_image_processor()

        processor = Gemma3nProcessor(
            tokenizer=tokenizer, feature_extractor=feature_extractor, image_processor=image_processor
        )
        processor.save_pretrained(self.tmpdirname, legacy_serialization=False)

        tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS-BOS)", eos_token="(EOS-EOS)")
        feature_extractor_add_kwargs = self.get_feature_extractor(dither=5.0, padding_value=1.0)

        processor = Gemma3nProcessor.from_pretrained(
            self.tmpdirname, bos_token="(BOS-BOS)", eos_token="(EOS-EOS)", dither=5.0, padding_value=1.0
        )

        self.assertEqual(processor.tokenizer.get_vocab(), tokenizer_add_kwargs.get_vocab())
        self.assertIsInstance(processor.tokenizer, GemmaTokenizerFast)

        self.assertEqual(processor.feature_extractor.to_json_string(), feature_extractor_add_kwargs.to_json_string())
        self.assertIsInstance(processor.feature_extractor, Gemma3nAudioFeatureExtractor)

    @parameterized.expand([256, 512, 768, 1024])
    def test_image_processor(self, image_size: int):
        feature_extractor = self.get_feature_extractor()
        tokenizer = self.get_tokenizer()
        image_processor = self.get_image_processor()
        processor = Gemma3nProcessor(
            tokenizer=tokenizer, feature_extractor=feature_extractor, image_processor=image_processor
        )

        raw_image = np.random.randint(0, 256, size=(image_size, image_size, 3), dtype=np.uint8)
        input_image_processor = image_processor(raw_image, return_tensors="pt")
        input_processor = processor(text="Describe:", images=raw_image, return_tensors="pt")

        for key in input_image_processor:
            self.assertAlmostEqual(input_image_processor[key].sum(), input_processor[key].sum(), delta=1e-2)
            if "pixel_values" in key:
                # NOTE: all images should be re-scaled to 768x768
                self.assertEqual(input_image_processor[key].shape, (1, 3, 768, 768))
                self.assertEqual(input_processor[key].shape, (1, 3, 768, 768))

    def test_audio_feature_extractor(self):
        feature_extractor = self.get_feature_extractor()
        tokenizer = self.get_tokenizer()
        image_processor = self.get_image_processor()
        processor = Gemma3nProcessor(
            tokenizer=tokenizer, feature_extractor=feature_extractor, image_processor=image_processor
        )

        raw_speech = floats_list((3, 1000))
        input_feat_extract = feature_extractor(raw_speech, return_tensors="pt")
        input_processor = processor(text="Transcribe:", audio=raw_speech, return_tensors="pt")

        for key in input_feat_extract:
            self.assertAlmostEqual(input_feat_extract[key].sum(), input_processor[key].sum(), delta=1e-2)

    def test_tokenizer(self):
        feature_extractor = self.get_feature_extractor()
        tokenizer = self.get_tokenizer()
        image_processor = self.get_image_processor()
        processor = Gemma3nProcessor(
            tokenizer=tokenizer, feature_extractor=feature_extractor, image_processor=image_processor
        )

        input_str = "This is a test string"

        encoded_processor = processor(text=input_str)

        encoded_tok = tokenizer(input_str)

        for key in encoded_tok:
            self.assertListEqual(encoded_tok[key], encoded_processor[key][0])

    def test_tokenizer_decode(self):
        feature_extractor = self.get_feature_extractor()
        tokenizer = self.get_tokenizer()
        image_processor = self.get_image_processor()
        processor = Gemma3nProcessor(
            tokenizer=tokenizer, feature_extractor=feature_extractor, image_processor=image_processor
        )

        predicted_ids = [[1, 4, 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]]

        decoded_processor = processor.batch_decode(predicted_ids)
        decoded_tok = tokenizer.batch_decode(predicted_ids)

        self.assertListEqual(decoded_tok, decoded_processor)

```

## High-Level Overview

This file `test_processing_gemma3n.py` is located at `tests/models/gemma3n` in the Hugging Face Transformers repository.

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
- `from parameterized import parameterized`
- `from transformers import GemmaTokenizerFast, SiglipImageProcessorFast, is_speech_available`
- `from transformers.testing_utils import require_sentencepiece, require_torch, require_torchaudio, require_vision`
- `from .test_feature_extraction_gemma3n import floats_list`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`Gemma3nProcessorTest`**: A class implementing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from tests.models.gemma3n.test_processing_gemma3n import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `tests/models/gemma3n/`

This location suggests it contains test code for validation and quality assurance.

## Performance & Complexity

- **Lines of Code**: 167
- **File Size**: 7,307 bytes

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
pytest tests/models/gemma3n/test_processing_gemma3n.py
```

## Related Files

- See `tests/models/gemma3n/index.md` for an index of related files in this folder
- See `tests/models/gemma3n/doc.md` for folder-level documentation
- See `tests/models/gemma3n/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`test_processing_gemma3n.py_kw.md`](./test_processing_gemma3n.py_kw.md)
- **Original source**: `../../tests/models/gemma3n/test_processing_gemma3n.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
