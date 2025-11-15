# Keywords: tokenization_rembert_fast.py

**File**: `src/transformers/models/rembert/tokenization_rembert_fast.py`
**Keywords extracted**: 47

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ...mport Optional  from ...tokenization_utils import AddedToken from ...tokenization_utils_fast import PreTrained...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ... # Copyright 2018 Google AI, Google Brain and the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...os from shutil import copyfile from typing import Optional  from ...tokenization_utils import AddedToken fro...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...AddedToken from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import is_sentencepiece_available, ...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `RemBert`

Occurrences: 1

Context: ...nedTokenizerFast):     """     Construct a "fast" RemBert tokenizer (backed by HuggingFace's *tokenizers* l...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `RemBertTokenizer`

Occurrences: 3

Context: ...vailable():     from .tokenization_rembert import RemBertTokenizer else:     RemBertTokenizer = None  logger = loggi...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `RemBertTokenizerFast`

Occurrences: 2

Context: ...tokenizer.json"}   SPIECE_UNDERLINE = "▁"   class RemBertTokenizerFast(PreTrainedTokenizerFast):     """     Construct a...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...   Args:         vocab_file (`str`):             [SentencePiece](https://github.com/google/sentencepiece) file (g...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...if token_ids_1 is not None:                 raise ValueError(                     "You should not supply a sec...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... slow_tokenizer_class = RemBertTokenizer      def __init__(         self,         vocab_file=None,         t...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `already_has_special_tokens`

Occurrences: 3

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...r or not to keep accents when tokenizing.         bos_token (`str`, *optional*, defaults to `"[CLS]"`):      ...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...nts         self.vocab_file = vocab_file      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ...g of             sequence. The token used is the `cls_token`.              </Tip>          eos_token (`str`, ...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `cls_token_id`

Occurrences: 2

Context: ...    sep = [self.sep_token_id]         cls = [self.cls_token_id]         if token_ids_1 is None:             retu...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...r RemBERT model."""  import os from shutil import copyfile from typing import Optional  from ...tokenization...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `do_lower_case`

Occurrences: 6

Context: ...ary necessary to instantiate a tokenizer.         do_lower_case (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ... is the `cls_token`.              </Tip>          eos_token (`str`, *optional*, defaults to `"[SEP]"`):      ...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...se:     RemBertTokenizer = None  logger = logging.get_logger(__name__) VOCAB_FILES_NAMES = {"vocab_file": "sen...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 1

Context: ... + token_ids_0 + sep + token_ids_1 + sep      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `is_sentencepiece_available`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import is_sentencepiece_available, logging   if is_sentencepiece_available():     f...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `keep_accents`

Occurrences: 6

Context: ...cess spaces before and after the string).         keep_accents (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `mask_token`

Occurrences: 8

Context: ... sequence when built with special tokens.         mask_token (`str`, *optional*, defaults to `"[MASK]"`):     ...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `out_vocab_file`

Occurrences: 4

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ... of a sequence built with special tokens.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `remove_space`

Occurrences: 6

Context: ...t to lowercase the input when tokenizing.         remove_space (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...oken_ids_0)) + [1]      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...urn [1] + ([0] * len(token_ids_0)) + [1]      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `sep_token`

Occurrences: 5

Context: ...d for the end of sequence. The token used is the `sep_token`.         unk_token (`str`, *optional*, defaults ...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `sep_token_id`

Occurrences: 2

Context: ...e special tokens.         """         sep = [self.sep_token_id]         cls = [self.cls_token_id]         if tok...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...ion classes for RemBERT model."""  import os from shutil import copyfile from typing import Optional  from...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = RemBertTokenizer      def __init__(         sel...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `tokenization_rembert`

Occurrences: 1

Context: ...ging   if is_sentencepiece_available():     from .tokenization_rembert import RemBertTokenizer else:     RemBertTokenize...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...ort copyfile from typing import Optional  from ...tokenization_utils import AddedToken from ...tokenization_utils_fast...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...m ...tokenization_utils import AddedToken from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 4

Context: ...ES_NAMES = {"vocab_file": "sentencepiece.model", "tokenizer_file": "tokenizer.json"}   SPIECE_UNDERLINE = "▁"   cl...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...l."""  import os from shutil import copyfile from typing import Optional  from ...tokenization_utils impor...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ...uence. The token used is the `sep_token`.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `vocab_file`

Occurrences: 9

Context: ...ogging.get_logger(__name__) VOCAB_FILES_NAMES = {"vocab_file": "sentencepiece.model", "tokenizer_file": "token...

[View in documentation](tokenization_rembert_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...which the model will try to predict.     """      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = Re...

[View in documentation](tokenization_rembert_fast.py_docs.md)

