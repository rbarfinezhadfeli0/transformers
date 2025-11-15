# Documentation for `tests/models/auto/test_video_processing_auto.py`

## File Metadata

- **Full Path**: `tests/models/auto/test_video_processing_auto.py`
- **File Size**: 11,158 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# coding=utf-8
# Copyright 2025 the HuggingFace Inc. team.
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
import sys
import tempfile
import unittest
from pathlib import Path

import transformers
from transformers import (
    CONFIG_MAPPING,
    VIDEO_PROCESSOR_MAPPING,
    AutoConfig,
    AutoVideoProcessor,
    LlavaOnevisionConfig,
    LlavaOnevisionVideoProcessor,
)
from transformers.testing_utils import DUMMY_UNKNOWN_IDENTIFIER, require_torch


sys.path.append(str(Path(__file__).parent.parent.parent.parent / "utils"))

from test_module.custom_configuration import CustomConfig  # noqa E402
from test_module.custom_video_processing import CustomVideoProcessor  # noqa E402


@require_torch
class AutoVideoProcessorTest(unittest.TestCase):
    def setUp(self):
        transformers.dynamic_module_utils.TIME_OUT_REMOTE_CODE = 0

    def test_video_processor_from_model_shortcut(self):
        config = AutoVideoProcessor.from_pretrained("llava-hf/llava-onevision-qwen2-0.5b-ov-hf")
        self.assertIsInstance(config, LlavaOnevisionVideoProcessor)

    def test_video_processor_from_local_directory_from_key(self):
        with tempfile.TemporaryDirectory() as tmpdirname:
            processor_tmpfile = Path(tmpdirname) / "video_preprocessor_config.json"
            config_tmpfile = Path(tmpdirname) / "config.json"
            json.dump(
                {
                    "video_processor_type": "LlavaOnevisionVideoProcessor",
                    "processor_class": "LlavaOnevisionProcessor",
                },
                open(processor_tmpfile, "w"),
            )
            json.dump({"model_type": "llava_onevision"}, open(config_tmpfile, "w"))

            config = AutoVideoProcessor.from_pretrained(tmpdirname)
            self.assertIsInstance(config, LlavaOnevisionVideoProcessor)

    def test_video_processor_from_local_directory_from_preprocessor_key(self):
        # Ensure we can load the image processor from the feature extractor config
        with tempfile.TemporaryDirectory() as tmpdirname:
            processor_tmpfile = Path(tmpdirname) / "preprocessor_config.json"
            config_tmpfile = Path(tmpdirname) / "config.json"
            json.dump(
                {
                    "video_processor_type": "LlavaOnevisionVideoProcessor",
                    "processor_class": "LlavaOnevisionProcessor",
                },
                open(processor_tmpfile, "w"),
            )
            json.dump({"model_type": "llava_onevision"}, open(config_tmpfile, "w"))

            config = AutoVideoProcessor.from_pretrained(tmpdirname)
            self.assertIsInstance(config, LlavaOnevisionVideoProcessor)

    def test_video_processor_from_local_directory_from_config(self):
        with tempfile.TemporaryDirectory() as tmpdirname:
            model_config = LlavaOnevisionConfig()

            # Create a dummy config file with image_processor_type
            processor_tmpfile = Path(tmpdirname) / "video_preprocessor_config.json"
            config_tmpfile = Path(tmpdirname) / "config.json"
            json.dump(
                {
                    "video_processor_type": "LlavaOnevisionVideoProcessor",
                    "processor_class": "LlavaOnevisionProcessor",
                },
                open(processor_tmpfile, "w"),
            )
            json.dump({"model_type": "llava_onevision"}, open(config_tmpfile, "w"))

            # remove video_processor_type to make sure config.json alone is enough to load image processor locally
            config_dict = AutoVideoProcessor.from_pretrained(tmpdirname).to_dict()

            config_dict.pop("video_processor_type")
            config = LlavaOnevisionVideoProcessor(**config_dict)

            # save in new folder
            model_config.save_pretrained(tmpdirname)
            config.save_pretrained(tmpdirname)

            config = AutoVideoProcessor.from_pretrained(tmpdirname)

            # make sure private variable is not incorrectly saved
            dict_as_saved = json.loads(config.to_json_string())
            self.assertTrue("_processor_class" not in dict_as_saved)

        self.assertIsInstance(config, LlavaOnevisionVideoProcessor)

    def test_video_processor_from_local_file(self):
        with tempfile.TemporaryDirectory() as tmpdirname:
            processor_tmpfile = Path(tmpdirname) / "video_preprocessor_config.json"
            json.dump(
                {
                    "video_processor_type": "LlavaOnevisionVideoProcessor",
                    "processor_class": "LlavaOnevisionProcessor",
                },
                open(processor_tmpfile, "w"),
            )

            config = AutoVideoProcessor.from_pretrained(processor_tmpfile)
            self.assertIsInstance(config, LlavaOnevisionVideoProcessor)

    def test_repo_not_found(self):
        with self.assertRaisesRegex(
            EnvironmentError,
            "llava-hf/llava-doesnt-exist is not a local folder and is not a valid model identifier",
        ):
            _ = AutoVideoProcessor.from_pretrained("llava-hf/llava-doesnt-exist")

    def test_revision_not_found(self):
        with self.assertRaisesRegex(
            EnvironmentError, r"aaaaaa is not a valid git identifier \(branch name, tag name or commit id\)"
        ):
            _ = AutoVideoProcessor.from_pretrained(DUMMY_UNKNOWN_IDENTIFIER, revision="aaaaaa")

    def test_video_processor_not_found(self):
        with self.assertRaisesRegex(
            EnvironmentError,
            "Can't load video processor for 'hf-internal-testing/config-no-model'.",
        ):
            _ = AutoVideoProcessor.from_pretrained("hf-internal-testing/config-no-model")

    def test_from_pretrained_dynamic_video_processor(self):
        # If remote code is not set, we will time out when asking whether to load the model.
        with self.assertRaises(ValueError):
            video_processor = AutoVideoProcessor.from_pretrained("hf-internal-testing/test_dynamic_video_processor")
        # If remote code is disabled, we can't load this config.
        with self.assertRaises(ValueError):
            video_processor = AutoVideoProcessor.from_pretrained(
                "hf-internal-testing/test_dynamic_video_processor", trust_remote_code=False
            )

        video_processor = AutoVideoProcessor.from_pretrained(
            "hf-internal-testing/test_dynamic_video_processor", trust_remote_code=True
        )
        self.assertEqual(video_processor.__class__.__name__, "NewVideoProcessor")

        # Test the dynamic module is loaded only once.
        reloaded_video_processor = AutoVideoProcessor.from_pretrained(
            "hf-internal-testing/test_dynamic_video_processor", trust_remote_code=True
        )
        self.assertIs(video_processor.__class__, reloaded_video_processor.__class__)

        # Test image processor can be reloaded.
        with tempfile.TemporaryDirectory() as tmp_dir:
            video_processor.save_pretrained(tmp_dir)
            reloaded_video_processor = AutoVideoProcessor.from_pretrained(tmp_dir, trust_remote_code=True)
        self.assertEqual(reloaded_video_processor.__class__.__name__, "NewVideoProcessor")

    def test_new_video_processor_registration(self):
        try:
            AutoConfig.register("custom", CustomConfig)
            AutoVideoProcessor.register(CustomConfig, CustomVideoProcessor)
            # Trying to register something existing in the Transformers library will raise an error
            with self.assertRaises(ValueError):
                AutoVideoProcessor.register(LlavaOnevisionConfig, LlavaOnevisionVideoProcessor)

            with tempfile.TemporaryDirectory() as tmpdirname:
                processor_tmpfile = Path(tmpdirname) / "video_preprocessor_config.json"
                config_tmpfile = Path(tmpdirname) / "config.json"
                json.dump(
                    {
                        "video_processor_type": "LlavaOnevisionVideoProcessor",
                        "processor_class": "LlavaOnevisionProcessor",
                    },
                    open(processor_tmpfile, "w"),
                )
                json.dump({"model_type": "llava_onevision"}, open(config_tmpfile, "w"))

                video_processor = CustomVideoProcessor.from_pretrained(tmpdirname)

            # Now that the config is registered, it can be used as any other config with the auto-API
            with tempfile.TemporaryDirectory() as tmp_dir:
```

*Note: Showing first 200 lines of 242 total lines. See original file for complete content.*

## High-Level Overview

This file `test_video_processing_auto.py` is located at `tests/models/auto` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import json`
- `import sys`
- `import tempfile`
- `import unittest`
- `from pathlib import Path`
- `import transformers`
- `from transformers import (`
- `from transformers.testing_utils import DUMMY_UNKNOWN_IDENTIFIER, require_torch`
- `from test_module.custom_configuration import CustomConfig  # noqa E402`
- `from test_module.custom_video_processing import CustomVideoProcessor  # noqa E402`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`AutoVideoProcessorTest`**: A class implementing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from tests.models.auto.test_video_processing_auto import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `tests/models/auto/`

This location suggests it contains test code for validation and quality assurance.

## Performance & Complexity

- **Lines of Code**: 242
- **File Size**: 11,158 bytes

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
pytest tests/models/auto/test_video_processing_auto.py
```

## Related Files

- See `tests/models/auto/index.md` for an index of related files in this folder
- See `tests/models/auto/doc.md` for folder-level documentation
- See `tests/models/auto/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`test_video_processing_auto.py_kw.md`](./test_video_processing_auto.py_kw.md)
- **Original source**: `../../tests/models/auto/test_video_processing_auto.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
