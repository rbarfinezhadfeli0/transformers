# Documentation for `tests/models/layoutlmv3/test_tokenization_layoutlmv3.py`

## File Metadata

- **Full Path**: `tests/models/layoutlmv3/test_tokenization_layoutlmv3.py`
- **File Size**: 123,021 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# Copyright 2022 The HuggingFace Inc. team.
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

import inspect
import json
import os
import re
import shutil
import tempfile
import unittest

from parameterized import parameterized

from transformers import (
    AddedToken,
    LayoutLMv3TokenizerFast,
    SpecialTokensMixin,
    is_mlx_available,
    is_torch_available,
    logging,
)
from transformers.models.layoutlmv3.tokenization_layoutlmv3 import VOCAB_FILES_NAMES, LayoutLMv3Tokenizer
from transformers.testing_utils import (
    require_pandas,
    require_tokenizers,
    require_torch,
    slow,
)

from ...test_tokenization_common import (
    SMALL_TRAINING_CORPUS,
    TokenizerTesterMixin,
    merge_model_tokenizer_mappings,
)


logger = logging.get_logger(__name__)


@require_tokenizers
@require_pandas
class LayoutLMv3TokenizationTest(TokenizerTesterMixin, unittest.TestCase):
    from_pretrained_id = "microsoft/layoutlmv3-base"
    tokenizer_class = LayoutLMv3Tokenizer
    rust_tokenizer_class = LayoutLMv3TokenizerFast
    test_rust_tokenizer = True
    # determined by the tokenization algorithm and the way it's decoded by the fast tokenizers
    space_between_special_tokens = False
    test_seq2seq = False
    from_pretrained_kwargs = {"cls_token": "<s>"}

    def get_words_and_boxes(self):
        words = ["lower", "newer"]
        boxes = [[423, 237, 440, 251], [427, 272, 441, 287]]

        return words, boxes

    def get_words_and_boxes_batch(self):
        words = [["lower", "newer"], ["new", "low"]]
        boxes = [
            [[423, 237, 440, 251], [427, 272, 441, 287]],
            [[961, 885, 992, 912], [256, 38, 330, 58]],
        ]

        return words, boxes

    def get_question_words_and_boxes(self):
        question = "what's his name?"
        words = ["lower", "newer"]
        boxes = [[423, 237, 440, 251], [427, 272, 441, 287]]

        return question, words, boxes

    def get_question_words_and_boxes_batch(self):
        questions = ["what's his name?", "how is he called?"]
        words = [["lower", "newer"], ["newer", "lower"]]
        boxes = [
            [[423, 237, 440, 251], [427, 272, 441, 287]],
            [[256, 38, 330, 58], [256, 38, 330, 58]],
        ]

        return questions, words, boxes

    def get_empty_words_and_boxes(self):
        words = ["test", "empty", ""]
        boxes = [[423, 237, 440, 251], [427, 272, 441, 287], [419, 115, 437, 129]]

        return words, boxes

    def get_empty_words_and_boxes_batch(self):
        words = [["test", "empty", ""], ["one", "more", "empty", ""]]
        boxes = [
            [[423, 237, 440, 251], [427, 272, 441, 287], [419, 115, 437, 129]],
            [[961, 885, 992, 912], [256, 38, 330, 58], [256, 38, 330, 58], [336, 42, 353, 57]],
        ]

        return words, boxes

    def get_empty_question_words_and_boxes(self):
        question = ""
        words = ["test", "empty", ""]
        boxes = [[423, 237, 440, 251], [427, 272, 441, 287], [419, 115, 437, 129]]

        return question, words, boxes

    def get_empty_question_words_and_boxes_batch(self):
        questions = ["what's his name?", ""]
        words = [["test", "empty", ""], ["one", "more", "empty", ""]]
        boxes = [
            [[423, 237, 440, 251], [427, 272, 441, 287], [419, 115, 437, 129]],
            [[961, 885, 992, 912], [256, 38, 330, 58], [256, 38, 330, 58], [336, 42, 353, 57]],
        ]

        return questions, words, boxes

    @classmethod
    def setUpClass(cls):
        super().setUpClass()

        # Adapted from Sennrich et al. 2015 and https://github.com/rsennrich/subword-nmt
        vocab = [
            "l",
            "o",
            "w",
            "e",
            "r",
            "s",
            "t",
            "i",
            "d",
            "n",
            "\u0120",
            "\u0120l",
            "\u0120n",
            "\u0120lo",
            "\u0120low",
            "er",
            "\u0120lowest",
            "\u0120newer",
            "\u0120wider",
            "<unk>",
        ]
        vocab_tokens = dict(zip(vocab, range(len(vocab))))
        merges = ["#version: 0.2", "\u0120 l", "\u0120l o", "\u0120lo w", "e r", ""]
        cls.special_tokens_map = {"unk_token": "<unk>"}

        cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES["vocab_file"])
        cls.merges_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES["merges_file"])
        with open(cls.vocab_file, "w", encoding="utf-8") as fp:
            fp.write(json.dumps(vocab_tokens) + "\n")
        with open(cls.merges_file, "w", encoding="utf-8") as fp:
            fp.write("\n".join(merges))

    @classmethod
    def get_tokenizer(cls, pretrained_name=None, **kwargs):
        kwargs.update(cls.special_tokens_map)
        pretrained_name = pretrained_name or cls.tmpdirname
        return cls.tokenizer_class.from_pretrained(pretrained_name, **kwargs)

    @classmethod
    def get_rust_tokenizer(cls, pretrained_name=None, **kwargs):
        kwargs.update(cls.special_tokens_map)
        pretrained_name = pretrained_name or cls.tmpdirname
        return LayoutLMv3TokenizerFast.from_pretrained(pretrained_name, **kwargs)

    def get_input_output_texts(self, tokenizer):
        input_text = "lower newer"
        output_text = "lower newer"
        return input_text, output_text

    @unittest.skip(reason="Chat template tests don't play well with table/layout models.")
    def test_chat_template_batched(self):
        pass

    def test_full_tokenizer(self):
        tokenizer = self.tokenizer_class(self.vocab_file, self.merges_file, **self.special_tokens_map)
        text = "lower newer"
        bpe_tokens = ["Ġlow", "er", "Ġ", "n", "e", "w", "er"]
        tokens = tokenizer.tokenize(text)  # , add_prefix_space=True)
        self.assertListEqual(tokens, bpe_tokens)

        input_tokens = tokens + [tokenizer.unk_token]
        input_bpe_tokens = [14, 15, 10, 9, 3, 2, 15, 19]
        self.assertListEqual(tokenizer.convert_tokens_to_ids(input_tokens), input_bpe_tokens)

    @slow
    def test_sequence_builders(self):
        tokenizer = self.tokenizer_class.from_pretrained("microsoft/layoutlmv3-base")

```

*Note: Showing first 200 lines of 2385 total lines. See original file for complete content.*

## High-Level Overview

This file `test_tokenization_layoutlmv3.py` is located at `tests/models/layoutlmv3` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import inspect`
- `import json`
- `import os`
- `import re`
- `import shutil`
- `import tempfile`
- `import unittest`
- `from parameterized import parameterized`
- `from transformers import (`
- `from transformers.models.layoutlmv3.tokenization_layoutlmv3 import VOCAB_FILES_NAMES, LayoutLMv3Tokenizer`
- `from transformers.testing_utils import (`
- `from ...test_tokenization_common import (`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`LayoutLMv3TokenizationTest`**: A class implementing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from tests.models.layoutlmv3.test_tokenization_layoutlmv3 import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `tests/models/layoutlmv3/`

This location suggests it contains test code for validation and quality assurance.

## Performance & Complexity

- **Lines of Code**: 2,385
- **File Size**: 123,021 bytes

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
pytest tests/models/layoutlmv3/test_tokenization_layoutlmv3.py
```

## Related Files

- See `tests/models/layoutlmv3/index.md` for an index of related files in this folder
- See `tests/models/layoutlmv3/doc.md` for folder-level documentation
- See `tests/models/layoutlmv3/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`test_tokenization_layoutlmv3.py_kw.md`](./test_tokenization_layoutlmv3.py_kw.md)
- **Original source**: `../../tests/models/layoutlmv3/test_tokenization_layoutlmv3.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
