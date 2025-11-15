# Keywords: tokenization_cpm_fast.py

**File**: `src/transformers/models/cpm/tokenization_cpm_fast.py`
**Keywords extracted**: 53

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ... Optional  from ...tokenization_utils_fast import AddedToken, PreTrainedTokenizerFast from ...utils import log...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `CpmTokenizer`

Occurrences: 1

Context: ...               "You need to install rjieba to use CpmTokenizer or CpmTokenizerFast. "                 "See https...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `CpmTokenizerFast`

Occurrences: 3

Context: ...del", "tokenizer_file": "tokenizer.json"}   class CpmTokenizerFast(PreTrainedTokenizerFast):     """Runs pre-tokeniz...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... 2018 The Google AI Language Team Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `ModuleNotFoundError`

Occurrences: 1

Context: ...    try:             import rjieba         except ModuleNotFoundError as error:             raise error.__class__(     ...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...os from shutil import copyfile from typing import Optional  from ...tokenization_utils_fast import AddedToke...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 1

Context: ...cepiece).          This tokenizer inherits from [`PreTrainedTokenizer`] which contains most of the main methods. Users ...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...rom ...tokenization_utils_fast import AddedToken, PreTrainedTokenizerFast from ...utils import logging   logger = logging.g...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `SentencePiece`

Occurrences: 3

Context: ...S](https://pypi.org/project/rjieba/) and         [SentencePiece](https://github.com/google/sentencepiece).       ...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 1

Context: ...izer.          Attributes:             sp_model (`SentencePieceProcessor`):                 The *SentencePiece* processor ...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...t self.can_save_slow_tokenizer:             raise ValueError(                 "Your fast tokenizer does not ha...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ation tool. It is used in CPM models."""      def __init__(         self,         vocab_file=None,         t...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `_batch_encode_plus`

Occurrences: 2

Context: ..._file)          return (out_vocab_file,)      def _batch_encode_plus(self, batch_text_or_text_pairs, *args, **kwargs):...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `_decode`

Occurrences: 2

Context: ...tch_text_or_text_pairs, *args, **kwargs)      def _decode(self, *args, **kwargs):         text = super()._d...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `additional_special_tokens`

Occurrences: 4

Context: ...ken="<cls>",         mask_token="<mask>",         additional_special_tokens=["<eop>", "<eod>"],         **kwargs,     ):     ...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `batch_text_or_text_pairs`

Occurrences: 4

Context: ...ut_vocab_file,)      def _batch_encode_plus(self, batch_text_or_text_pairs, *args, **kwargs):         batch_text_or_text_pai...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...e_space=True,         keep_accents=False,         bos_token="<s>",         eos_token="</s>",         unk_toke...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ....xlnet.tokenization_xlnet_fast.XLNetTokenizerFast.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(        ...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `can_save_slow_tokenizer`

Occurrences: 1

Context: ...l[str] = None) -> tuple[str]:         if not self.can_save_slow_tokenizer:             raise ValueError(                 "Y...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `cls_segment_id`

Occurrences: 3

Context: ...    """         sep = [self.sep_token_id]         cls_segment_id = [2]          if token_ids_1 is None:           ...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ...token="<sep>",         pad_token="<pad>",         cls_token="<cls>",         mask_token="<mask>",         add...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...    sep = [self.sep_token_id]         cls = [self.cls_token_id]         if token_ids_1 is None:             retu...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...ization classes."""  import os from shutil import copyfile from typing import Optional  from ...tokenization...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 2

Context: ....xlnet.tokenization_xlnet_fast.XLNetTokenizerFast.create_token_type_ids_from_sequences     def create_token_type_ids_from_sequences(    ...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `do_lower_case`

Occurrences: 6

Context: ...b_file=None,         tokenizer_file=None,         do_lower_case=False,         remove_space=True,         keep_ac...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...p_accents=False,         bos_token="<s>",         eos_token="</s>",         unk_token="<unk>",         sep_to...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...t from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "sp...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `keep_accents`

Occurrences: 6

Context: ...er_case=False,         remove_space=True,         keep_accents=False,         bos_token="<s>",         eos_token...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ken, PreTrainedTokenizerFast from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `mask_token`

Occurrences: 8

Context: ...token="<pad>",         cls_token="<cls>",         mask_token="<mask>",         additional_special_tokens=["<eo...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences                 for...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `out_vocab_file`

Occurrences: 4

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...token="<unk>",         sep_token="<sep>",         pad_token="<pad>",         cls_token="<cls>",         mask_...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `remove_space`

Occurrences: 6

Context: ...r_file=None,         do_lower_case=False,         remove_space=True,         keep_accents=False,         bos_tok...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `rjieba`

Occurrences: 5

Context: ...zer. Based on [Jieba-RS](https://pypi.org/project/rjieba/) and         [SentencePiece](https://github.com/...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...ast.save_vocabulary     def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 2

Context: ....xlnet.tokenization_xlnet_fast.XLNetTokenizerFast.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `sep_token`

Occurrences: 5

Context: ..._token="</s>",         unk_token="<unk>",         sep_token="<sep>",         pad_token="<pad>",         cls_t...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `sep_token_id`

Occurrences: 2

Context: ...e special tokens.         """         sep = [self.sep_token_id]         cls = [self.cls_token_id]         if tok...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...ense. """Tokenization classes."""  import os from shutil import copyfile from typing import Optional  from...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `sp_model`

Occurrences: 1

Context: ...y the tokenizer.          Attributes:             sp_model (`SentencePieceProcessor`):                 The *...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...ort copyfile from typing import Optional  from ...tokenization_utils_fast import AddedToken, PreTrainedTokenizerFast from ....

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `tokenization_xlnet_fast`

Occurrences: 3

Context: ...83")      # Copied from transformers.models.xlnet.tokenization_xlnet_fast.XLNetTokenizerFast.build_inputs_with_special_toke...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 4

Context: ...CAB_FILES_NAMES = {"vocab_file": "spiece.model", "tokenizer_file": "tokenizer.json"}   class CpmTokenizerFast(PreT...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `transformers.models.xlnet.tokenization_xlnet_fast.XLNetTokenizerFast.build_inputs_with_special_tokens`

Occurrences: 1

Context: ...ketrans(" \n", "\u2582\u2583")      # Copied from transformers.models.xlnet.tokenization_xlnet_fast.XLNetTokenizerFast.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(        ...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `transformers.models.xlnet.tokenization_xlnet_fast.XLNetTokenizerFast.create_token_type_ids_from_sequences`

Occurrences: 1

Context: ... sep + token_ids_1 + sep + cls      # Copied from transformers.models.xlnet.tokenization_xlnet_fast.XLNetTokenizerFast.create_token_type_ids_from_sequences     def create_token_type_ids_from_sequences(    ...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `transformers.models.xlnet.tokenization_xlnet_fast.XLNetTokenizerFast.save_vocabulary`

Occurrences: 1

Context: ... + sep) * [1] + cls_segment_id      # Copied from transformers.models.xlnet.tokenization_xlnet_fast.XLNetTokenizerFast.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...s."""  import os from shutil import copyfile from typing import Optional  from ...tokenization_utils_fast ...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ...os_token="<s>",         eos_token="</s>",         unk_token="<unk>",         sep_token="<sep>",         pad_t...

[View in documentation](tokenization_cpm_fast.py_docs.md)

### `vocab_file`

Occurrences: 10

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "spiece.model", "tokenizer_file": "tokenizer.js...

[View in documentation](tokenization_cpm_fast.py_docs.md)

