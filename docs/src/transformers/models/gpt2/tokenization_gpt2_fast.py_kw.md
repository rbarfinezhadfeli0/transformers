# Keywords: tokenization_gpt2_fast.py

**File**: `src/transformers/models/gpt2/tokenization_gpt2_fast.py`
**Keywords extracted**: 37

---

## Keyword Index

### `BatchEncoding`

Occurrences: 3

Context: ... Optional  from ...tokenization_utils_base import BatchEncoding from ...tokenization_utils_fast import PreTrained...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `GPT2Tokenizer`

Occurrences: 2

Context: ...ils import logging from .tokenization_gpt2 import GPT2Tokenizer   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `GPT2TokenizerFast`

Occurrences: 4

Context: ...txt", "tokenizer_file": "tokenizer.json"}   class GPT2TokenizerFast(PreTrainedTokenizerFast):     """     Construct a...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# Copyright 2018 The Open AI Team Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...on classes for OpenAI GPT."""  from typing import Optional  from ...tokenization_utils_base import BatchEnco...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...chEncoding from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import logging from .tokenization_g...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...    slow_tokenizer_class = GPT2Tokenizer      def __init__(         self,         vocab_file=None,         m...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `_batch_encode_plus`

Occurrences: 2

Context: ...ken = kwargs.pop("add_bos_token", False)      def _batch_encode_plus(self, *args, **kwargs) -> BatchEncoding:         ...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `_encode_plus`

Occurrences: 2

Context: ...er()._batch_encode_plus(*args, **kwargs)      def _encode_plus(self, *args, **kwargs) -> BatchEncoding:         ...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `add_bos_token`

Occurrences: 2

Context: ...ce,             **kwargs,         )          self.add_bos_token = kwargs.pop("add_bos_token", False)      def _ba...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `add_prefix_space`

Occurrences: 10

Context: ...     You can get around that behavior by passing `add_prefix_space=True` when instantiating this tokenizer, but sinc...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = GPT2Tokenizer      d...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...set to be this             token instead.         bos_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...         The beginning of sequence token.         eos_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `filename_prefix`

Occurrences: 2

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         fil...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...enizerFast      >>> tokenizer = GPT2TokenizerFast.from_pretrained("openai-community/gpt2")     >>> tokenizer("Hello...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...tion_gpt2 import GPT2Tokenizer   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...ommunity/gpt2")     >>> tokenizer("Hello world")["input_ids"]     [15496, 995]      >>> tokenizer(" Hello wor...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `is_split_into_words`

Occurrences: 7

Context: ...e in performance.      <Tip>      When used with `is_split_into_words=True`, this tokenizer needs to be instantiated wi...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `logging`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import logging from .tokenization_gpt2 import GPT2Tokenizer   lo...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `merges_file`

Occurrences: 5

Context: ...VOCAB_FILES_NAMES = {"vocab_file": "vocab.json", "merges_file": "merges.txt", "tokenizer_file": "tokenizer.json...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokeni...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `save_directory`

Occurrences: 2

Context: ...s(*args, **kwargs)      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...rn super()._encode_plus(*args, **kwargs)      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = GPT2Tokenizer      def __init__(         self, ...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...nAI GPT."""  from typing import Optional  from ...tokenization_utils_base import BatchEncoding from ...tokenization_utils_f...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...enization_utils_base import BatchEncoding from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 5

Context: ...ile": "vocab.json", "merges_file": "merges.txt", "tokenizer_file": "tokenizer.json"}   class GPT2TokenizerFast(Pre...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ithout space) or not:      ```python     >>> from transformers import GPT2TokenizerFast      >>> tokenizer = GPT...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ... """Tokenization classes for OpenAI GPT."""  from typing import Optional  from ...tokenization_utils_base ...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ... everything needed to load the tokenizer.         unk_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `vocab_file`

Occurrences: 5

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.json", "merges_file": "merges.txt", "tok...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...ng of words by the preceding space).     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_gpt2_fast.py_docs.md)

