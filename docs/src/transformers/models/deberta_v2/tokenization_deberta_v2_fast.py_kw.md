# Keywords: tokenization_deberta_v2_fast.py

**File**: `src/transformers/models/deberta_v2/tokenization_deberta_v2_fast.py`
**Keywords extracted**: 50

---

## Keyword Index

### `DebertaV2Tokenizer`

Occurrences: 3

Context: ...lable():     from .tokenization_deberta_v2 import DebertaV2Tokenizer else:     DebertaV2Tokenizer = None  logger = log...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `DebertaV2TokenizerFast`

Occurrences: 2

Context: ...del", "tokenizer_file": "tokenizer.json"}   class DebertaV2TokenizerFast(PreTrainedTokenizerFast):     r"""     Constructs...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2020 Microsoft and the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...os from shutil import copyfile from typing import Optional  from ...file_utils import is_sentencepiece_avail...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ..._available from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import logging   if is_sentencepiec...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `SentencePiece`

Occurrences: 3

Context: ...Constructs a DeBERTa-v2 fast tokenizer. Based on [SentencePiece](https://github.com/google/sentencepiece).      A...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 1

Context: ..., *optional*):             Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for      ...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...t self.can_save_slow_tokenizer:             raise ValueError(                 "Your fast tokenizer does not ha...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...    Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for             Se...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ..._tokens_mask(self, token_ids_0, token_ids_1=None, already_has_special_tokens=False):         """         Retrieves sequence id...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...t to lowercase the input when tokenizing.         bos_token (`string`, *optional*, defaults to `"[CLS]"`):   ...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...nct         self.vocab_file = vocab_file      def build_inputs_with_special_tokens(self, token_ids_0, token_ids_1=None):         """...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `can_save_slow_tokenizer`

Occurrences: 1

Context: ...l[str] = None) -> tuple[str]:         if not self.can_save_slow_tokenizer:             raise ValueError(                 "Y...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ...g of             sequence. The token used is the `cls_token`.         eos_token (`string`, *optional*, defaul...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `cls_token_id`

Occurrences: 2

Context: ... if token_ids_1 is None:             return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls ...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...r model DeBERTa."""  import os from shutil import copyfile from typing import Optional  from ...file_utils i...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `do_lower_case`

Occurrences: 6

Context: ...ary necessary to instantiate a tokenizer.         do_lower_case (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `enable_sampling`

Occurrences: 1

Context: ...other things,             to set:              - `enable_sampling`: Enable subword regularization.             - `n...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `encode_plus`

Occurrences: 1

Context: ...okens using the tokenizer `prepare_for_model` or `encode_plus` methods.          Args:             token_ids_0 ...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...uence. The token used is the `cls_token`.         eos_token (`string`, *optional*, defaults to `"[SEP]"`):   ...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `file_utils`

Occurrences: 1

Context: ...ort copyfile from typing import Optional  from ...file_utils import is_sentencepiece_available from ...tokeniz...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...:     DebertaV2Tokenizer = None  logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "sp...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 2

Context: ... + token_ids_0 + sep + token_ids_1 + sep      def get_special_tokens_mask(self, token_ids_0, token_ids_1=None, already_has_...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `is_sentencepiece_available`

Occurrences: 2

Context: ...typing import Optional  from ...file_utils import is_sentencepiece_available from ...tokenization_utils_fast import PreTrained...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `logging`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import logging   if is_sentencepiece_available():     from .toke...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `mask_token`

Occurrences: 4

Context: ... sequence when built with special tokens.         mask_token (`str`, *optional*, defaults to `"[MASK]"`):     ...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `nbest_size`

Occurrences: 6

Context: ...g`: Enable subword regularization.             - `nbest_size`: Sampling parameters for unigram. Invalid for BP...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `out_vocab_file`

Occurrences: 4

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ... of a sequence built with special tokens.         pad_token (`str`, *optional*, defaults to `"[PAD]"`):      ...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` or `encode_plus` methods.          Args:        ...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...oken_ids_0)) + [1]      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...urn [1] + ([0] * len(token_ids_0)) + [1]      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `sep_token`

Occurrences: 5

Context: ...d for the end of sequence. The token used is the `sep_token`.         unk_token (`str`, *optional*, defaults ...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `sep_token_id`

Occurrences: 2

Context: ... return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls = [self.cls_token_id]         sep = ...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...ation class for model DeBERTa."""  import os from shutil import copyfile from typing import Optional  from...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = DebertaV2Tokenizer      def __init__(         s...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `sp_model_kwargs`

Occurrences: 1

Context: ...oken which the model will try to predict.         sp_model_kwargs (`dict`, *optional*):             Will be passed ...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `split_by_punct`

Occurrences: 5

Context: ...r_file=None,         do_lower_case=False,         split_by_punct=False,         bos_token="[CLS]",         eos_tok...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...e_utils import is_sentencepiece_available from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 4

Context: ... VOCAB_FILES_NAMES = {"vocab_file": "spm.model", "tokenizer_file": "tokenizer.json"}   class DebertaV2TokenizerFas...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...a."""  import os from shutil import copyfile from typing import Optional  from ...file_utils import is_sen...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ...uence. The token used is the `sep_token`.         unk_token (`str`, *optional*, defaults to `"[UNK]"`):      ...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `vocab_file`

Occurrences: 9

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "spm.model", "tokenizer_file": "tokenizer.json"...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...tions for               BPE-dropout.     """      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = De...

[View in documentation](tokenization_deberta_v2_fast.py_docs.md)

