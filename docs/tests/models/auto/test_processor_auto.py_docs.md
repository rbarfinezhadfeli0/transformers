# Documentation for `tests/models/auto/test_processor_auto.py`

## File Metadata

- **Full Path**: `tests/models/auto/test_processor_auto.py`
- **File Size**: 27,655 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# Copyright 2021 the HuggingFace Inc. team.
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
import sys
import tempfile
import unittest
from pathlib import Path
from shutil import copyfile

from huggingface_hub import snapshot_download, upload_folder

import transformers
from transformers import (
    CONFIG_MAPPING,
    FEATURE_EXTRACTOR_MAPPING,
    MODEL_FOR_AUDIO_TOKENIZATION_MAPPING,
    PROCESSOR_MAPPING,
    TOKENIZER_MAPPING,
    AutoConfig,
    AutoFeatureExtractor,
    AutoProcessor,
    AutoTokenizer,
    BaseVideoProcessor,
    BertTokenizer,
    FeatureExtractionMixin,
    ImageProcessingMixin,
    LlamaTokenizer,
    LlavaOnevisionVideoProcessor,
    LlavaProcessor,
    ProcessorMixin,
    SiglipImageProcessor,
    Wav2Vec2Config,
    Wav2Vec2FeatureExtractor,
    Wav2Vec2Processor,
)
from transformers.models.auto.feature_extraction_auto import get_feature_extractor_config
from transformers.models.auto.image_processing_auto import get_image_processor_config
from transformers.models.auto.video_processing_auto import get_video_processor_config
from transformers.testing_utils import TOKEN, TemporaryHubRepo, get_tests_dir, is_staging_test
from transformers.tokenization_utils import TOKENIZER_CONFIG_FILE
from transformers.utils import (
    FEATURE_EXTRACTOR_NAME,
    PROCESSOR_NAME,
    is_tokenizers_available,
)


sys.path.append(str(Path(__file__).parent.parent.parent.parent / "utils"))

from test_module.custom_configuration import CustomConfig  # noqa E402
from test_module.custom_feature_extraction import CustomFeatureExtractor  # noqa E402
from test_module.custom_processing import CustomProcessor  # noqa E402
from test_module.custom_tokenization import CustomTokenizer  # noqa E402


SAMPLE_PROCESSOR_CONFIG = get_tests_dir("fixtures/dummy_feature_extractor_config.json")
SAMPLE_VOCAB_LLAMA = get_tests_dir("fixtures/test_sentencepiece.model")
SAMPLE_VOCAB = get_tests_dir("fixtures/vocab.json")
SAMPLE_CONFIG = get_tests_dir("fixtures/config.json")
SAMPLE_PROCESSOR_CONFIG_DIR = get_tests_dir("fixtures")


class AutoFeatureExtractorTest(unittest.TestCase):
    vocab_tokens = ["[UNK]", "[CLS]", "[SEP]", "[PAD]", "[MASK]", "bla", "blou"]

    def setUp(self):
        transformers.dynamic_module_utils.TIME_OUT_REMOTE_CODE = 0

    def test_processor_from_model_shortcut(self):
        processor = AutoProcessor.from_pretrained("facebook/wav2vec2-base-960h")
        self.assertIsInstance(processor, Wav2Vec2Processor)

    def test_processor_from_local_directory_from_repo(self):
        with tempfile.TemporaryDirectory() as tmpdirname:
            model_config = Wav2Vec2Config()
            processor = AutoProcessor.from_pretrained("facebook/wav2vec2-base-960h")

            # save in new folder
            model_config.save_pretrained(tmpdirname)
            processor.save_pretrained(tmpdirname)

            processor = AutoProcessor.from_pretrained(tmpdirname)

        self.assertIsInstance(processor, Wav2Vec2Processor)

    def test_processor_from_local_subfolder_from_repo(self):
        with tempfile.TemporaryDirectory() as tmpdirname:
            processor = AutoProcessor.from_pretrained("facebook/wav2vec2-base-960h")
            processor.save_pretrained(f"{tmpdirname}/processor_subfolder")

            processor = Wav2Vec2Processor.from_pretrained(tmpdirname, subfolder="processor_subfolder")

        self.assertIsInstance(processor, Wav2Vec2Processor)

    def test_processor_from_local_directory_from_extractor_config(self):
        with tempfile.TemporaryDirectory() as tmpdirname:
            # copy relevant files
            copyfile(SAMPLE_PROCESSOR_CONFIG, os.path.join(tmpdirname, FEATURE_EXTRACTOR_NAME))
            copyfile(SAMPLE_VOCAB, os.path.join(tmpdirname, "vocab.json"))
            copyfile(SAMPLE_CONFIG, os.path.join(tmpdirname, "config.json"))

            processor = AutoProcessor.from_pretrained(tmpdirname)

        self.assertIsInstance(processor, Wav2Vec2Processor)

    def test_subcomponent_get_config_dict_saved_as_nested_config(self):
        """
        Tests that we can get config dict of a subcomponents of a processor,
        even if they were saved as nested dict in `processor_config.json`
        """
        # Test feature extractor first
        with tempfile.TemporaryDirectory() as tmpdirname:
            processor = AutoProcessor.from_pretrained("facebook/wav2vec2-base-960h")
            processor.save_pretrained(tmpdirname)

            config_dict_1 = get_feature_extractor_config(tmpdirname)
            feature_extractor_1 = Wav2Vec2FeatureExtractor(**config_dict_1)
            self.assertIsInstance(feature_extractor_1, Wav2Vec2FeatureExtractor)

            config_dict_2, _ = FeatureExtractionMixin.get_feature_extractor_dict(tmpdirname)
            feature_extractor_2 = Wav2Vec2FeatureExtractor(**config_dict_2)
            self.assertIsInstance(feature_extractor_2, Wav2Vec2FeatureExtractor)
            self.assertEqual(config_dict_1, config_dict_2)

        # Test image and video processors next
        with tempfile.TemporaryDirectory() as tmpdirname:
            processor = AutoProcessor.from_pretrained("llava-hf/llava-onevision-qwen2-0.5b-ov-hf")
            processor.save_pretrained(tmpdirname)

            config_dict_1 = get_image_processor_config(tmpdirname)
            image_processor_1 = SiglipImageProcessor(**config_dict_1)
            self.assertIsInstance(image_processor_1, SiglipImageProcessor)

            config_dict_2, _ = ImageProcessingMixin.get_image_processor_dict(tmpdirname)
            image_processor_2 = SiglipImageProcessor(**config_dict_2)
            self.assertIsInstance(image_processor_2, SiglipImageProcessor)
            self.assertEqual(config_dict_1, config_dict_2)

            config_dict_1 = get_video_processor_config(tmpdirname)
            video_processor_1 = LlavaOnevisionVideoProcessor(**config_dict_1)
            self.assertIsInstance(video_processor_1, LlavaOnevisionVideoProcessor)

            config_dict_2, _ = BaseVideoProcessor.get_video_processor_dict(tmpdirname)
            video_processor_2 = LlavaOnevisionVideoProcessor(**config_dict_2)
            self.assertIsInstance(video_processor_2, LlavaOnevisionVideoProcessor)
            self.assertEqual(config_dict_1, config_dict_2)

    def test_processor_from_processor_class(self):
        with tempfile.TemporaryDirectory() as tmpdirname:
            feature_extractor = Wav2Vec2FeatureExtractor()
            tokenizer = AutoTokenizer.from_pretrained("facebook/wav2vec2-base-960h")

            processor = Wav2Vec2Processor(feature_extractor, tokenizer)

            # save in new folder
            processor.save_pretrained(tmpdirname)

            if not os.path.isfile(os.path.join(tmpdirname, PROCESSOR_NAME)):
                # create one manually in order to perform this test's objective
                config_dict = {"processor_class": "Wav2Vec2Processor"}
                with open(os.path.join(tmpdirname, PROCESSOR_NAME), "w") as fp:
                    json.dump(config_dict, fp)

            # drop `processor_class` in tokenizer config
            with open(os.path.join(tmpdirname, TOKENIZER_CONFIG_FILE)) as f:
                config_dict = json.load(f)
                config_dict.pop("processor_class")

            with open(os.path.join(tmpdirname, TOKENIZER_CONFIG_FILE), "w") as f:
                f.write(json.dumps(config_dict))

            processor = AutoProcessor.from_pretrained(tmpdirname)

        self.assertIsInstance(processor, Wav2Vec2Processor)

    def test_processor_from_tokenizer_processor_class(self):
        with tempfile.TemporaryDirectory() as tmpdirname:
            feature_extractor = Wav2Vec2FeatureExtractor()
            tokenizer = AutoTokenizer.from_pretrained("facebook/wav2vec2-base-960h")

            processor = Wav2Vec2Processor(feature_extractor, tokenizer)

            # save in new folder
            processor.save_pretrained(tmpdirname)

            # drop `processor_class` in processor
            with open(os.path.join(tmpdirname, PROCESSOR_NAME)) as f:
```

*Note: Showing first 200 lines of 552 total lines. See original file for complete content.*

## High-Level Overview

This file `test_processor_auto.py` is located at `tests/models/auto` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import json`
- `import os`
- `import sys`
- `import tempfile`
- `import unittest`
- `from pathlib import Path`
- `from shutil import copyfile`
- `from huggingface_hub import snapshot_download, upload_folder`
- `import transformers`
- `from transformers import (`
- `from transformers.models.auto.feature_extraction_auto import get_feature_extractor_config`
- `from transformers.models.auto.image_processing_auto import get_image_processor_config`
- `from transformers.models.auto.video_processing_auto import get_video_processor_config`
- `from transformers.testing_utils import TOKEN, TemporaryHubRepo, get_tests_dir, is_staging_test`
- `from transformers.tokenization_utils import TOKENIZER_CONFIG_FILE`
- `from transformers.utils import (`
- `from test_module.custom_configuration import CustomConfig  # noqa E402`
- `from test_module.custom_feature_extraction import CustomFeatureExtractor  # noqa E402`
- `from test_module.custom_processing import CustomProcessor  # noqa E402`
- `from test_module.custom_tokenization import CustomTokenizer  # noqa E402`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`AutoFeatureExtractorTest`**: A class implementing specific functionality
- **`ProcessorPushToHubTester`**: A class implementing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from tests.models.auto.test_processor_auto import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `tests/models/auto/`

This location suggests it contains test code for validation and quality assurance.

## Performance & Complexity

- **Lines of Code**: 552
- **File Size**: 27,655 bytes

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
pytest tests/models/auto/test_processor_auto.py
```

## Related Files

- See `tests/models/auto/index.md` for an index of related files in this folder
- See `tests/models/auto/doc.md` for folder-level documentation
- See `tests/models/auto/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`test_processor_auto.py_kw.md`](./test_processor_auto.py_kw.md)
- **Original source**: `../../tests/models/auto/test_processor_auto.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
