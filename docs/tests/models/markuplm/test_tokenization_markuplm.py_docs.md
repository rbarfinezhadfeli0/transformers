# Documentation for `tests/models/markuplm/test_tokenization_markuplm.py`

## File Metadata

- **Full Path**: `tests/models/markuplm/test_tokenization_markuplm.py`
- **File Size**: 220,560 bytes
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
    MarkupLMTokenizerFast,
    SpecialTokensMixin,
    is_mlx_available,
    is_torch_available,
    logging,
)
from transformers.models.markuplm.tokenization_markuplm import VOCAB_FILES_NAMES, MarkupLMTokenizer
from transformers.testing_utils import require_tokenizers, require_torch, slow

from ...test_tokenization_common import SMALL_TRAINING_CORPUS, TokenizerTesterMixin, merge_model_tokenizer_mappings


logger = logging.get_logger(__name__)


@require_tokenizers
class MarkupLMTokenizationTest(TokenizerTesterMixin, unittest.TestCase):
    from_pretrained_id = "microsoft/markuplm-base"
    tokenizer_class = MarkupLMTokenizer
    rust_tokenizer_class = MarkupLMTokenizerFast
    test_rust_tokenizer = True
    from_pretrained_kwargs = {"cls_token": "<s>"}
    test_seq2seq = False

    @classmethod
    def setUpClass(cls):
        super().setUpClass()

        # Adapted from Sennrich et al. 2015 and https://github.com/rsennrich/subword-nmt
        vocab = ["l", "o", "w", "e", "r", "s", "t", "i", "d", "n", "\u0120", "\u0120l", "\u0120n", "\u0120lo", "\u0120low", "er", "\u0120lowest", "\u0120newer", "\u0120wider", "\u0120hello", "\u0120world", "<unk>",]  # fmt: skip
        vocab_tokens = dict(zip(vocab, range(len(vocab))))
        merges = ["#version: 0.2", "\u0120 l", "\u0120l o", "\u0120lo w", "e r", ""]
        cls.tags_dict = {"a": 0, "abbr": 1, "acronym": 2, "address": 3}
        cls.special_tokens_map = {"unk_token": "<unk>"}

        cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES["vocab_file"])
        cls.merges_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES["merges_file"])
        cls.tokenizer_config_file = os.path.join(cls.tmpdirname, "tokenizer_config.json")

        with open(cls.vocab_file, "w", encoding="utf-8") as fp:
            fp.write(json.dumps(vocab_tokens) + "\n")
        with open(cls.merges_file, "w", encoding="utf-8") as fp:
            fp.write("\n".join(merges))
        with open(cls.tokenizer_config_file, "w", encoding="utf-8") as fp:
            fp.write(json.dumps({"tags_dict": cls.tags_dict}))

    def get_nodes_and_xpaths(self):
        nodes = ["hello", "world"]
        xpaths = ["/html/body/div/li[1]/div/span", "/html/body/div/li[1]/div/span"]

        return nodes, xpaths

    def get_nodes_and_xpaths_batch(self):
        nodes = [["hello world", "running"], ["hello my name is bob"]]
        xpaths = [
            ["/html/body/div/li[1]/div/span", "/html/body/div/li[1]/div/span"],
            ["/html/body/div/li[2]/div/span"],
        ]

        return nodes, xpaths

    def get_question_nodes_and_xpaths(self):
        question = "what's his name?"
        nodes = ["hello world"]
        xpaths = ["/html/body/div/li[1]/div/span"]  # , "/html/body/div/li[1]/div/span"]

        return question, nodes, xpaths

    def get_question_nodes_and_xpaths_batch(self):
        questions = ["what's his name?", "how is he called?"]
        nodes = [["hello world", "running"], ["hello my name is bob"]]
        xpaths = [
            ["/html/body/div/li[1]/div/span", "/html/body/div/li[1]/div/span"],
            ["/html/body/div/li[2]/div/span"],
        ]

        return questions, nodes, xpaths

    def get_empty_nodes_and_xpaths(self):
        nodes = ["test", "empty", ""]
        xpaths = ["/html/body/div/li[1]/div/span", "/html/body/div/li[1]/div/span", "/html/body/div/li[1]/div/span"]

        return nodes, xpaths

    def get_empty_nodes_and_xpaths_batch(self):
        nodes = [["test", "empty", ""], ["one", "more", "empty", ""]]
        xpaths = [
            ["/html/body/div/li[1]/div/span", "/html/body/div/li[1]/div/span", "/html/body/div/li[1]/div/span"],
            [
                "/html/body/div/li[2]/div/span",
                "/html/body/div/li[2]/div/span",
                "/html/body/div/li[2]/div/span",
                "/html/body/div/li[2]/div/span",
            ],
        ]

        return nodes, xpaths

    def get_empty_question_nodes_and_xpaths(self):
        question = ""
        nodes = ["test", "empty", ""]
        xpaths = ["/html/body/div/li[1]/div/span", "/html/body/div/li[1]/div/span", "/html/body/div/li[1]/div/span"]

        return question, nodes, xpaths

    def get_empty_question_nodes_and_xpaths_batch(self):
        questions = ["what's his name?", ""]
        nodes = [["test", "empty", ""], ["one", "more", "empty", ""]]
        xpaths = [
            ["/html/body/div/li[1]/div/span", "/html/body/div/li[1]/div/span", "/html/body/div/li[1]/div/span"],
            [
                "/html/body/div/li[2]/div/span",
                "/html/body/div/li[2]/div/span",
                "/html/body/div/li[2]/div/span",
                "/html/body/div/li[2]/div/span",
            ],
        ]

        return questions, nodes, xpaths

    @unittest.skip(reason="Chat template tests don't play well with table/layout models.")
    def test_chat_template_batched(self):
        pass

    def get_input_output_texts(self, tokenizer):
        input_text = "UNwant\u00e9d,running"
        output_text = "unwanted, running"
        return input_text, output_text

    def test_add_special_tokens(self):
        tokenizers: list[MarkupLMTokenizer] = self.get_tokenizers(do_lower_case=False)
        for tokenizer in tokenizers:
            with self.subTest(f"{tokenizer.__class__.__name__}"):
                special_token = "[SPECIAL_TOKEN]"
                special_token_xpath = "/html/body/div/li[1]/div/span"

                tokenizer.add_special_tokens({"cls_token": special_token})
                encoded_special_token = tokenizer.encode(
                    [special_token], xpaths=[special_token_xpath], add_special_tokens=False
                )
                self.assertEqual(len(encoded_special_token), 1)

                decoded = tokenizer.decode(encoded_special_token, skip_special_tokens=True)
                self.assertTrue(special_token not in decoded)

    def test_add_tokens_tokenizer(self):
        tokenizers: list[MarkupLMTokenizer] = self.get_tokenizers(do_lower_case=False)
        for tokenizer in tokenizers:
            with self.subTest(f"{tokenizer.__class__.__name__}"):
                vocab_size = tokenizer.vocab_size
                all_size = len(tokenizer)

                self.assertNotEqual(vocab_size, 0)

                # We usually have added tokens from the start in tests because our vocab fixtures are
                # smaller than the original vocabs - let's not assert this
                # self.assertEqual(vocab_size, all_size)

                new_toks = [
                    AddedToken("aaaaa", rstrip=True, lstrip=True),
                    AddedToken("bbbbbb", rstrip=True, lstrip=True),
                    AddedToken("cccccccccdddddddd", rstrip=True, lstrip=True),
                ]
                added_toks = tokenizer.add_tokens(new_toks)
                vocab_size_2 = tokenizer.vocab_size
                all_size_2 = len(tokenizer)

                self.assertNotEqual(vocab_size_2, 0)
                self.assertEqual(vocab_size + 3, vocab_size_2 + 3)
                self.assertEqual(added_toks, len(new_toks))
                self.assertEqual(all_size_2, all_size + len(new_toks))

                nodes = "aaaaa bbbbbb low cccccccccdddddddd l".split()
                xpaths = ["/html/body/div/li[1]/div/span" for _ in range(len(nodes))]
```

*Note: Showing first 200 lines of 2303 total lines. See original file for complete content.*

## High-Level Overview

This file `test_tokenization_markuplm.py` is located at `tests/models/markuplm` in the Hugging Face Transformers repository.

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
- `from transformers.models.markuplm.tokenization_markuplm import VOCAB_FILES_NAMES, MarkupLMTokenizer`
- `from transformers.testing_utils import require_tokenizers, require_torch, slow`
- `from ...test_tokenization_common import SMALL_TRAINING_CORPUS, TokenizerTesterMixin, merge_model_tokenizer_mappings`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`MarkupLMTokenizationTest`**: A class implementing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from tests.models.markuplm.test_tokenization_markuplm import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `tests/models/markuplm/`

This location suggests it contains test code for validation and quality assurance.

## Performance & Complexity

- **Lines of Code**: 2,303
- **File Size**: 220,560 bytes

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
pytest tests/models/markuplm/test_tokenization_markuplm.py
```

## Related Files

- See `tests/models/markuplm/index.md` for an index of related files in this folder
- See `tests/models/markuplm/doc.md` for folder-level documentation
- See `tests/models/markuplm/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`test_tokenization_markuplm.py_kw.md`](./test_tokenization_markuplm.py_kw.md)
- **Original source**: `../../tests/models/markuplm/test_tokenization_markuplm.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
