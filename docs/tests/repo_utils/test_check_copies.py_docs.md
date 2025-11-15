# Documentation for `tests/repo_utils/test_check_copies.py`

## File Metadata

- **Full Path**: `tests/repo_utils/test_check_copies.py`
- **File Size**: 17,671 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# Copyright 2020 The HuggingFace Team. All rights reserved.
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

import os
import shutil
import sys
import tempfile
import unittest
from contextlib import contextmanager
from pathlib import Path


git_repo_path = os.path.abspath(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
sys.path.append(os.path.join(git_repo_path, "utils"))

import check_copies  # noqa: E402
from check_copies import convert_to_localized_md, find_code_in_transformers, is_copy_consistent  # noqa: E402


# This is the reference code that will be used in the tests.
# If BertLMPredictionHead is changed in modeling_bert.py, this code needs to be manually updated.
REFERENCE_CODE = """    def __init__(self, config):
        super().__init__()
        self.transform = BertPredictionHeadTransform(config)

        # The output weights are the same as the input embeddings, but there is
        # an output-only bias for each token.
        self.decoder = nn.Linear(config.hidden_size, config.vocab_size, bias=True)
        self.bias = nn.Parameter(torch.zeros(config.vocab_size))

    def forward(self, hidden_states):
        hidden_states = self.transform(hidden_states)
        hidden_states = self.decoder(hidden_states)
        return hidden_states
"""

MOCK_BERT_CODE = """from ...modeling_utils import PreTrainedModel

def bert_function(x):
    return x


class BertAttention(nn.Module):
    def __init__(self, config):
        super().__init__()


class BertModel(BertPreTrainedModel):
    def __init__(self, config):
        super().__init__()
        self.bert = BertEncoder(config)

    @add_docstring(BERT_DOCSTRING)
    def forward(self, x):
        return self.bert(x)
"""

MOCK_BERT_COPY_CODE = """from ...modeling_utils import PreTrainedModel

# Copied from transformers.models.bert.modeling_bert.bert_function
def bert_copy_function(x):
    return x


# Copied from transformers.models.bert.modeling_bert.BertAttention
class BertCopyAttention(nn.Module):
    def __init__(self, config):
        super().__init__()


# Copied from transformers.models.bert.modeling_bert.BertModel with Bert->BertCopy all-casing
class BertCopyModel(BertCopyPreTrainedModel):
    def __init__(self, config):
        super().__init__()
        self.bertcopy = BertCopyEncoder(config)

    @add_docstring(BERTCOPY_DOCSTRING)
    def forward(self, x):
        return self.bertcopy(x)
"""


MOCK_DUMMY_BERT_CODE_MATCH = """
class BertDummyModel:
    attr_1 = 1
    attr_2 = 2

    def __init__(self, a=1, b=2):
        self.a = a
        self.b = b

    # Copied from transformers.models.dummy_gpt2.modeling_dummy_gpt2.GPT2DummyModel.forward
    def forward(self, c):
        return 1

    def existing_common(self, c):
        return 4

    def existing_diff_to_be_ignored(self, c):
        return 9
"""


MOCK_DUMMY_ROBERTA_CODE_MATCH = """
# Copied from transformers.models.dummy_bert_match.modeling_dummy_bert_match.BertDummyModel with BertDummy->RobertaBertDummy
class RobertaBertDummyModel:

    attr_1 = 1
    attr_2 = 2

    def __init__(self, a=1, b=2):
        self.a = a
        self.b = b

    # Ignore copy
    def only_in_roberta_to_be_ignored(self, c):
        return 3

    # Copied from transformers.models.dummy_gpt2.modeling_dummy_gpt2.GPT2DummyModel.forward
    def forward(self, c):
        return 1

    def existing_common(self, c):
        return 4

    # Ignore copy
    def existing_diff_to_be_ignored(self, c):
        return 6
"""


MOCK_DUMMY_BERT_CODE_NO_MATCH = """
class BertDummyModel:
    attr_1 = 1
    attr_2 = 2

    def __init__(self, a=1, b=2):
        self.a = a
        self.b = b

    # Copied from transformers.models.dummy_gpt2.modeling_dummy_gpt2.GPT2DummyModel.forward
    def forward(self, c):
        return 1

    def only_in_bert(self, c):
        return 7

    def existing_common(self, c):
        return 4

    def existing_diff_not_ignored(self, c):
        return 8

    def existing_diff_to_be_ignored(self, c):
        return 9
"""


MOCK_DUMMY_ROBERTA_CODE_NO_MATCH = """
# Copied from transformers.models.dummy_bert_no_match.modeling_dummy_bert_no_match.BertDummyModel with BertDummy->RobertaBertDummy
class RobertaBertDummyModel:

    attr_1 = 1
    attr_2 = 3

    def __init__(self, a=1, b=2):
        self.a = a
        self.b = b

    # Ignore copy
    def only_in_roberta_to_be_ignored(self, c):
        return 3

    # Copied from transformers.models.dummy_gpt2.modeling_dummy_gpt2.GPT2DummyModel.forward
    def forward(self, c):
        return 1

    def only_in_roberta_not_ignored(self, c):
        return 2

    def existing_common(self, c):
        return 4

    def existing_diff_not_ignored(self, c):
        return 5

    # Ignore copy
    def existing_diff_to_be_ignored(self, c):
        return 6
```

*Note: Showing first 200 lines of 451 total lines. See original file for complete content.*

## High-Level Overview

This file `test_check_copies.py` is located at `tests/repo_utils` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import os`
- `import shutil`
- `import sys`
- `import tempfile`
- `import unittest`
- `from contextlib import contextmanager`
- `from pathlib import Path`
- `import check_copies`
- `from check_copies import convert_to_localized_md, find_code_in_transformers, is_copy_consistent  # noqa: E402`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`BertAttention`**: A class implementing specific functionality
- **`BertModel`**: A class implementing specific functionality
- **`BertCopyAttention`**: A class implementing specific functionality
- **`BertCopyModel`**: A class implementing specific functionality
- **`BertDummyModel`**: A class implementing specific functionality
- **`RobertaBertDummyModel`**: A class implementing specific functionality
- **`BertDummyModel`**: A class implementing specific functionality
- **`RobertaBertDummyModel`**: A class implementing specific functionality
- **`RobertaBertDummyModel`**: A class implementing specific functionality
- **`CopyCheckTester`**: A class implementing specific functionality

### Functions Defined

This file defines the following functions:

- **`bert_function()`**: Function providing specific functionality
- **`bert_copy_function()`**: Function providing specific functionality
- **`replace_in_file()`**: Function providing specific functionality
- **`create_tmp_repo()`**: Function providing specific functionality
- **`patch_transformer_repo_path()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from tests.repo_utils.test_check_copies import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `tests/repo_utils/`

This location suggests it contains test code for validation and quality assurance.

## Performance & Complexity

- **Lines of Code**: 451
- **File Size**: 17,671 bytes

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
pytest tests/repo_utils/test_check_copies.py
```

## Related Files

- See `tests/repo_utils/index.md` for an index of related files in this folder
- See `tests/repo_utils/doc.md` for folder-level documentation
- See `tests/repo_utils/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`test_check_copies.py_kw.md`](./test_check_copies.py_kw.md)
- **Original source**: `../../tests/repo_utils/test_check_copies.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
