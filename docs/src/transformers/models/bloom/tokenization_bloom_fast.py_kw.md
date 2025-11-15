# Keywords: tokenization_bloom_fast.py

**File**: `src/transformers/models/bloom/tokenization_bloom_fast.py`
**Keywords extracted**: 41

---

## Keyword Index

### `BatchEncoding`

Occurrences: 3

Context: ... Optional  from ...tokenization_utils_base import BatchEncoding from ...tokenization_utils_fast import PreTrained...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `BloomTokenizerFast`

Occurrences: 4

Context: ...ES = {"tokenizer_file": "tokenizer.json"}   class BloomTokenizerFast(PreTrainedTokenizerFast):     """     Construct a...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...ization classes for Bloom."""  from typing import Optional  from ...tokenization_utils_base import BatchEnco...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...chEncoding from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import logging   logger = logging.g...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...s BLOOM uses ALiBi positional embeddings      def __init__(         self,         vocab_file=None,         m...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `_batch_encode_plus`

Occurrences: 2

Context: ...self.add_prefix_space = add_prefix_space      def _batch_encode_plus(self, *args, **kwargs) -> BatchEncoding:         ...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `_encode_plus`

Occurrences: 2

Context: ...er()._batch_encode_plus(*args, **kwargs)      def _encode_plus(self, *args, **kwargs) -> BatchEncoding:         ...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `add_prefix_space`

Occurrences: 17

Context: ...     You can get around that behavior by passing `add_prefix_space=True` when instantiating this tokenizer, but sinc...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = None     # No `max_m...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `backend_tokenizer`

Occurrences: 2

Context: ...izers.Sequence`         for pre_tokenizer in self.backend_tokenizer.pre_tokenizer:             if hasattr(pre_tokeniz...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...set to be this             token instead.         bos_token (`str`, *optional*, defaults to `<|endoftext|>`):...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 3

Context: ...="<pad>",         add_prefix_space=False,         clean_up_tokenization_spaces=False,         **kwargs,     ):         super()._...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...         The beginning of sequence token.         eos_token (`str`, *optional*, defaults to `<|endoftext|>`):...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `filename_prefix`

Occurrences: 2

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         fil...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...nizerFast      >>> tokenizer = BloomTokenizerFast.from_pretrained("bigscience/bloom")     >>> tokenizer("Hello worl...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...t from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"tokenizer_file":...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...science/bloom")     >>> tokenizer("Hello world")["input_ids"]     [59414, 8876]      >>> tokenizer(" Hello wo...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `is_split_into_words`

Occurrences: 7

Context: ...e in performance.      <Tip>      When used with `is_split_into_words=True`, this tokenizer needs to be instantiated wi...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `logging`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `max_model_input_sizes`

Occurrences: 1

Context: ..._mask"]     slow_tokenizer_class = None     # No `max_model_input_sizes` as BLOOM uses ALiBi positional embeddings      d...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `merges_file`

Occurrences: 4

Context: ...             Path to the vocabulary file.         merges_file (`str`):             Path to the merges file.    ...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokeni...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `pad_token`

Occurrences: 3

Context: ...os_token="<s>",         eos_token="</s>",         pad_token="<pad>",         add_prefix_space=False,         ...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `pre_tokenizer`

Occurrences: 4

Context: ... `tokenizers.pre_tokenizers.Sequence`         for pre_tokenizer in self.backend_tokenizer.pre_tokenizer:         ...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `pre_tokenizers`

Occurrences: 1

Context: ...kwargs,         )         # This is a `tokenizers.pre_tokenizers.Sequence`         for pre_tokenizer in self.backe...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `save_directory`

Occurrences: 2

Context: ...s(*args, **kwargs)      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...rn super()._encode_plus(*args, **kwargs)      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = None     # No `max_model_input_sizes` as BLOOM ...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...r Bloom."""  from typing import Optional  from ...tokenization_utils_base import BatchEncoding from ...tokenization_utils_f...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...enization_utils_base import BatchEncoding from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 4

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"tokenizer_file": "tokenizer.json"}   class BloomTokenizerFast(Pr...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ithout space) or not:      ```python     >>> from transformers import BloomTokenizerFast      >>> tokenizer = Bl...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `trim_offsets`

Occurrences: 1

Context: ...ginning of words by the preceding space).         trim_offsets (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ense. """Tokenization classes for Bloom."""  from typing import Optional  from ...tokenization_utils_base ...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ....html#bytes.decode) for more information.         unk_token (`str`, *optional*, defaults to `<|endoftext|>`):...

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ...ation regarding those methods.      Args:         vocab_file (`str`):             Path to the vocabulary file....

[View in documentation](tokenization_bloom_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...sets to avoid including whitespaces.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_bloom_fast.py_docs.md)

