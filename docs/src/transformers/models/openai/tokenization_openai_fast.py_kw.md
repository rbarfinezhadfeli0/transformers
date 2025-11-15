# Keywords: tokenization_openai_fast.py

**File**: `src/transformers/models/openai/tokenization_openai_fast.py`
**Keywords extracted**: 28

---

## Keyword Index

### `BasicTokenizer`

Occurrences: 1

Context: ...s:      - lower case all inputs     - uses BERT's BasicTokenizer for pre-BPE tokenization      This tokenizer inhe...

[View in documentation](tokenization_openai_fast.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# Copyright 2018 The Open AI Team Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_openai_fast.py_docs.md)

### `OpenAIGPTTokenizer`

Occurrences: 2

Context: ...s import logging from .tokenization_openai import OpenAIGPTTokenizer   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_openai_fast.py_docs.md)

### `OpenAIGPTTokenizerFast`

Occurrences: 2

Context: ...txt", "tokenizer_file": "tokenizer.json"}   class OpenAIGPTTokenizerFast(PreTrainedTokenizerFast):     """     Construct a...

[View in documentation](tokenization_openai_fast.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...on classes for OpenAI GPT."""  from typing import Optional  from ...tokenization_utils_fast import PreTraine...

[View in documentation](tokenization_openai_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ... Optional  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import logging from .tokenization_o...

[View in documentation](tokenization_openai_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...low_tokenizer_class = OpenAIGPTTokenizer      def __init__(self, vocab_file=None, merges_file=None, tokenize...

[View in documentation](tokenization_openai_fast.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = OpenAIGPTTokenizer  ...

[View in documentation](tokenization_openai_fast.py_docs.md)

### `do_lower_case`

Occurrences: 1

Context: ...token=unk_token, **kwargs)      @property     def do_lower_case(self):         return True      def save_vocabula...

[View in documentation](tokenization_openai_fast.py_docs.md)

### `filename_prefix`

Occurrences: 2

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         fil...

[View in documentation](tokenization_openai_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...enai import OpenAIGPTTokenizer   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_openai_fast.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = Op...

[View in documentation](tokenization_openai_fast.py_docs.md)

### `logging`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import logging from .tokenization_openai import OpenAIGPTTokeniz...

[View in documentation](tokenization_openai_fast.py_docs.md)

### `merges_file`

Occurrences: 4

Context: ...VOCAB_FILES_NAMES = {"vocab_file": "vocab.json", "merges_file": "merges.txt", "tokenizer_file": "tokenizer.json...

[View in documentation](tokenization_openai_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokeni...

[View in documentation](tokenization_openai_fast.py_docs.md)

### `save_directory`

Occurrences: 2

Context: ...       return True      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_openai_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...do_lower_case(self):         return True      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_openai_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = OpenAIGPTTokenizer      def __init__(self, voca...

[View in documentation](tokenization_openai_fast.py_docs.md)

### `tokenization_openai`

Occurrences: 1

Context: ...dTokenizerFast from ...utils import logging from .tokenization_openai import OpenAIGPTTokenizer   logger = logging.get_...

[View in documentation](tokenization_openai_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...nAI GPT."""  from typing import Optional  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_openai_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 4

Context: ...ile": "vocab.json", "merges_file": "merges.txt", "tokenizer_file": "tokenizer.json"}   class OpenAIGPTTokenizerFas...

[View in documentation](tokenization_openai_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ast Tokenization classes for OpenAI GPT."""  from typing import Optional  from ...tokenization_utils_fast ...

[View in documentation](tokenization_openai_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ...r`):             Path to the merges file.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_openai_fast.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.json", "merges_file": "merges.txt", "tok...

[View in documentation](tokenization_openai_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...o be this             token instead.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_openai_fast.py_docs.md)

