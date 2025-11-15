# Keywords: tokenization_t5_fast.py

**File**: `src/transformers/models/t5/tokenization_t5_fast.py`
**Keywords extracted**: 57

---

## Keyword Index

### `FutureWarning`

Occurrences: 1

Context: ...et to your preferred value.",                     FutureWarning,                 )          return max_model_leng...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2018 T5 Authors and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...gs from shutil import copyfile from typing import Optional  from ...tokenization_utils_fast import PreTraine...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ... Optional  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import is_sentencepiece_available, ...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...   Args:         vocab_file (`str`):             [SentencePiece](https://github.com/google/sentencepiece) file (g...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `T5Tokenizer`

Occurrences: 4

Context: ...ece_available():     from .tokenization_t5 import T5Tokenizer else:     T5Tokenizer = None   logger = logging.g...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `T5TokenizerFast`

Occurrences: 4

Context: ...this should be removed in Transformers v5   class T5TokenizerFast(PreTrainedTokenizerFast):     """     Construct a...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...a_ids != len(extra_tokens):                 raise ValueError(                     f"Both extra_ids ({extra_ids...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...nizer      prefix_tokens: list[int] = []      def __init__(         self,         vocab_file=None,         t...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `_eventually_correct_t5_max_length`

Occurrences: 1

Context: ..._extra_ids = extra_ids      @staticmethod     def _eventually_correct_t5_max_length(pretrained_model_name_or_path, max_model_length, ...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `add_prefix_space`

Occurrences: 7

Context: ...nal special tokens used by the tokenizer.         add_prefix_space (`bool`, *optional*):             Whether or not ...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `additional_special_tokens`

Occurrences: 12

Context: ... by calling get_sentinel_token_ids method         additional_special_tokens (`list[str]`, *optional*):             Additional...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = T5Tokenizer      pre...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...ile}")          return (out_vocab_file,)      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `can_save_slow_tokenizer`

Occurrences: 1

Context: ...l[str] = None) -> tuple[str]:         if not self.can_save_slow_tokenizer:             raise ValueError(                 "Y...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...et_sentinel_token_ids(self):         return [self.convert_tokens_to_ids(token) for token in self.get_sentinel_tokens()]  ...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...t os import re import warnings from shutil import copyfile from typing import Optional  from ...tokenization...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...refix_tokens + token_ids_0 + token_ids_1      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `deprecated_max_model_length`

Occurrences: 4

Context: ...5TokenizerFast.max_model_input_sizes:             deprecated_max_model_length = T5TokenizerFast.max_model_input_sizes[pretraine...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...ary necessary to instantiate a tokenizer.         eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...    """         token_ids_0 = token_ids_0 + [self.eos_token_id]         if token_ids_1 is None:             retu...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `extra_id_`

Occurrences: 5

Context: ...els. These tokens are accessible as             "<extra_id_{%d}>" where "{%d}" is a number between 0 and extr...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `extra_ids`

Occurrences: 14

Context: ... batching sequences of different lengths.         extra_ids (`int`, *optional*, defaults to 100):            ...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `extra_tokens`

Occurrences: 5

Context: ...dditional_special_tokens is not None:             extra_tokens = [x for x in additional_special_tokens if "<extr...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `from_slow`

Occurrences: 2

Context: ...r should automatically add a prefix space         from_slow (`book`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...r else:     T5Tokenizer = None   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "sp...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `get_sentinel_token_ids`

Occurrences: 2

Context: ...nel_tokens method and token ids can be by calling get_sentinel_token_ids method         additional_special_tokens (`list[s...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `get_sentinel_tokens`

Occurrences: 3

Context: ...se tokens can be retrieved by             calling get_sentinel_tokens method and token ids can be by calling get_sentin...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `init_max_model_length`

Occurrences: 5

Context: ...(pretrained_model_name_or_path, max_model_length, init_max_model_length):         if pretrained_model_name_or_path in T5T...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = T5...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `is_sentencepiece_available`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import is_sentencepiece_available, logging   if is_sentencepiece_available():     f...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...                    " `model_max_length` or pass `max_length` when encoding/padding.\n- To avoid this warning,...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `max_model_input_sizes`

Occurrences: 2

Context: ... pretrained_model_name_or_path in T5TokenizerFast.max_model_input_sizes:             deprecated_max_model_length = T5Toke...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `max_model_length`

Occurrences: 3

Context: ...rect_t5_max_length(pretrained_model_name_or_path, max_model_length, init_max_model_length):         if pretrained_mo...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokeni...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `model_max_length`

Occurrences: 2

Context: ...tiate this tokenizer with"                     " `model_max_length` or pass `max_length` when encoding/padding.\n- T...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `out_vocab_file`

Occurrences: 5

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `prefix_tokens`

Occurrences: 3

Context: ...ask"]     slow_tokenizer_class = T5Tokenizer      prefix_tokens: list[int] = []      def __init__(         self, ...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 4

Context: ...cmethod     def _eventually_correct_t5_max_length(pretrained_model_name_or_path, max_model_length, init_max_model_length):       ...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...n max_model_length      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...      )          return max_model_length      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `sep_token`

Occurrences: 1

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          unk_token (`str`, ...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `shutil`

Occurrences: 1

Context: ... T5."""  import os import re import warnings from shutil import copyfile from typing import Optional  from...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = T5Tokenizer      prefix_tokens: list[int] = [] ...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...ort copyfile from typing import Optional  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 4

Context: ...CAB_FILES_NAMES = {"vocab_file": "spiece.model", "tokenizer_file": "tokenizer.json"}   # TODO(PVP) - this should b...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ... import warnings from shutil import copyfile from typing import Optional  from ...tokenization_utils_fast ...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ... is the `sep_token`.              </Tip>          unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `vocab_file`

Occurrences: 10

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "spiece.model", "tokenizer_file": "tokenizer.js...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ... is set, this will be set to `True`.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ... add_prefix_space is not None:             logger.warning_once(                 "You set `add_prefix_space`. The...

[View in documentation](tokenization_t5_fast.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...lass for model T5."""  import os import re import warnings from shutil import copyfile from typing import Op...

[View in documentation](tokenization_t5_fast.py_docs.md)

