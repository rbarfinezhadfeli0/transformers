# Keywords: tokenization_big_bird_fast.py

**File**: `src/transformers/models/big_bird/tokenization_big_bird_fast.py`
**Keywords extracted**: 49

---

## Keyword Index

### `AddedToken`

Occurrences: 8

Context: ...mport Optional  from ...tokenization_utils import AddedToken from ...tokenization_utils_fast import PreTrained...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `BigBird`

Occurrences: 2

Context: ...nedTokenizerFast):     """     Construct a "fast" BigBird tokenizer (backed by HuggingFace's *tokenizers* l...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `BigBirdTokenizer`

Occurrences: 3

Context: ...ailable():     from .tokenization_big_bird import BigBirdTokenizer else:     BigBirdTokenizer = None  logger = loggi...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `BigBirdTokenizerFast`

Occurrences: 2

Context: ...tokenizer.json"}   SPIECE_UNDERLINE = "▁"   class BigBirdTokenizerFast(PreTrainedTokenizerFast):     """     Construct a...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ... # Copyright 2018 Google AI, Google Brain and the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...os from shutil import copyfile from typing import Optional  from ...tokenization_utils import AddedToken fro...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...AddedToken from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import is_sentencepiece_available, ...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...   Args:         vocab_file (`str`):             [SentencePiece](https://github.com/google/sentencepiece) file (g...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...if token_ids_1 is not None:                 raise ValueError(                     "You should not supply a sec...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...mask"]     prefix_tokens: list[int] = []      def __init__(         self,         vocab_file=None,         t...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `already_has_special_tokens`

Occurrences: 3

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...dTokenizer     model_input_names = ["input_ids", "attention_mask"]     prefix_tokens: list[int] = []      def __in...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `bos_token`

Occurrences: 8

Context: ...ary necessary to instantiate a tokenizer.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ... )          self.vocab_file = vocab_file      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `can_save_slow_tokenizer`

Occurrences: 1

Context: ...l[str] = None) -> tuple[str]:         if not self.can_save_slow_tokenizer:             raise ValueError(                 "Y...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `cls_token`

Occurrences: 9

Context: ...g of             sequence. The token used is the `cls_token`.              </Tip>          eos_token (`str`, ...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `cls_token_id`

Occurrences: 2

Context: ...    sep = [self.sep_token_id]         cls = [self.cls_token_id]         if token_ids_1 is None:             retu...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ... Big Bird model."""  import os from shutil import copyfile from typing import Optional  from ...tokenization...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `eos_token`

Occurrences: 8

Context: ... is the `cls_token`.              </Tip>          eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...se:     BigBirdTokenizer = None  logger = logging.get_logger(__name__) VOCAB_FILES_NAMES = {"vocab_file": "spi...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 1

Context: ... + token_ids_0 + sep + token_ids_1 + sep      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...lass = BigBirdTokenizer     model_input_names = ["input_ids", "attention_mask"]     prefix_tokens: list[int] ...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `is_sentencepiece_available`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import is_sentencepiece_available, logging   if is_sentencepiece_available():     f...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `mask_token`

Occurrences: 8

Context: ... sequence when built with special tokens.         mask_token (`str`, *optional*, defaults to `"[MASK]"`):     ...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...S     slow_tokenizer_class = BigBirdTokenizer     model_input_names = ["input_ids", "attention_mask"]     prefix_toke...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `out_vocab_file`

Occurrences: 4

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `pad_token`

Occurrences: 8

Context: ... of a sequence built with special tokens.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `prefix_tokens`

Occurrences: 1

Context: ...input_names = ["input_ids", "attention_mask"]     prefix_tokens: list[int] = []      def __init__(         self, ...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...oken_ids_1)) + [1]      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...) + [1] + ([0] * len(token_ids_1)) + [1]      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `sep_token`

Occurrences: 9

Context: ...d for the end of sequence. The token used is the `sep_token`.         unk_token (`str`, *optional*, defaults ...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `sep_token_id`

Occurrences: 2

Context: ...e special tokens.         """         sep = [self.sep_token_id]         cls = [self.cls_token_id]         if tok...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...on classes for Big Bird model."""  import os from shutil import copyfile from typing import Optional  from...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = BigBirdTokenizer     model_input_names = ["inpu...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `tokenization_big_bird`

Occurrences: 1

Context: ...ging   if is_sentencepiece_available():     from .tokenization_big_bird import BigBirdTokenizer else:     BigBirdTokenize...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...ort copyfile from typing import Optional  from ...tokenization_utils import AddedToken from ...tokenization_utils_fast...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...m ...tokenization_utils import AddedToken from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 4

Context: ...CAB_FILES_NAMES = {"vocab_file": "spiece.model", "tokenizer_file": "tokenizer.json"}   SPIECE_UNDERLINE = "▁"   cl...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...l."""  import os from shutil import copyfile from typing import Optional  from ...tokenization_utils impor...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `unk_token`

Occurrences: 8

Context: ...uence. The token used is the `sep_token`.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `vocab_file`

Occurrences: 9

Context: ...ogging.get_logger(__name__) VOCAB_FILES_NAMES = {"vocab_file": "spiece.model", "tokenizer_file": "tokenizer.js...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...which the model will try to predict.     """      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = Bi...

[View in documentation](tokenization_big_bird_fast.py_docs.md)

