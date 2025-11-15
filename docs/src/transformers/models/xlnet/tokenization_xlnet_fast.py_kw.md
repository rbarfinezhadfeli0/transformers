# Keywords: tokenization_xlnet_fast.py

**File**: `src/transformers/models/xlnet/tokenization_xlnet_fast.py`
**Keywords extracted**: 50

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ...mport Optional  from ...tokenization_utils import AddedToken from ...tokenization_utils_fast import PreTrained...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...in and Carnegie Mellon University Authors and the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...os from shutil import copyfile from typing import Optional  from ...tokenization_utils import AddedToken fro...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...AddedToken from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import is_sentencepiece_available, ...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `SentencePiece`

Occurrences: 2

Context: ...   Args:         vocab_file (`str`):             [SentencePiece](https://github.com/google/sentencepiece) file (g...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 1

Context: ...he tokenizer.      Attributes:         sp_model (`SentencePieceProcessor`):             The *SentencePiece* processor that...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...t self.can_save_slow_tokenizer:             raise ValueError(                 "Your fast tokenizer does not ha...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `XLNetTokenizer`

Occurrences: 3

Context: ..._available():     from .tokenization_xlnet import XLNetTokenizer else:     XLNetTokenizer = None   logger = loggin...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `XLNetTokenizerFast`

Occurrences: 2

Context: ..._ID_CLS = 2 SEG_ID_SEP = 3 SEG_ID_PAD = 4   class XLNetTokenizerFast(PreTrainedTokenizerFast):     """     Construct a...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   slow_tokenizer_class = XLNetTokenizer      def __init__(         self,         vocab_file=None,         t...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `additional_special_tokens`

Occurrences: 4

Context: ...oken which the model will try to predict.         additional_special_tokens (`list[str]`, *optional*, defaults to `["<eop>", ...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ... Whether to keep accents when tokenizing.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...nts         self.vocab_file = vocab_file      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `can_save_slow_tokenizer`

Occurrences: 1

Context: ...l[str] = None) -> tuple[str]:         if not self.can_save_slow_tokenizer:             raise ValueError(                 "Y...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `cls_segment_id`

Occurrences: 3

Context: ...    """         sep = [self.sep_token_id]         cls_segment_id = [2]          if token_ids_1 is None:           ...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ...g of             sequence. The token used is the `cls_token`.              </Tip>          eos_token (`str`, ...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...    sep = [self.sep_token_id]         cls = [self.cls_token_id]         if token_ids_1 is None:             retu...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...for XLNet model."""  import os from shutil import copyfile from typing import Optional  from ...tokenization...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...en_ids_0 + sep + token_ids_1 + sep + cls      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `do_lower_case`

Occurrences: 6

Context: ...ary necessary to instantiate a tokenizer.         do_lower_case (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ... is the `cls_token`.              </Tip>          eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...lse:     XLNetTokenizer = None   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "sp...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `is_sentencepiece_available`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import is_sentencepiece_available, logging   if is_sentencepiece_available():     f...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `keep_accents`

Occurrences: 6

Context: ...cess spaces before and after the string).         keep_accents (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `mask_token`

Occurrences: 8

Context: ... sequence when built with special tokens.         mask_token (`str`, *optional*, defaults to `"<mask>"`):     ...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `out_vocab_file`

Occurrences: 4

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ... of a sequence built with special tokens.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     padding_side = "left"     slow_tokenizer_class = XLNetTokenize...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `remove_space`

Occurrences: 6

Context: ...r to lowercase the input when tokenizing.         remove_space (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...] + cls_segment_id      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...oken_ids_1 + sep) * [1] + cls_segment_id      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `sep_token`

Occurrences: 5

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          unk_token (`str`, ...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `sep_token_id`

Occurrences: 2

Context: ...e special tokens.         """         sep = [self.sep_token_id]         cls = [self.cls_token_id]         if tok...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...ation classes for XLNet model."""  import os from shutil import copyfile from typing import Optional  from...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...= VOCAB_FILES_NAMES     padding_side = "left"     slow_tokenizer_class = XLNetTokenizer      def __init__(         self,...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `sp_model`

Occurrences: 1

Context: ...s used by the tokenizer.      Attributes:         sp_model (`SentencePieceProcessor`):             The *Sent...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...ort copyfile from typing import Optional  from ...tokenization_utils import AddedToken from ...tokenization_utils_fast...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...m ...tokenization_utils import AddedToken from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `tokenization_xlnet`

Occurrences: 1

Context: ...ging   if is_sentencepiece_available():     from .tokenization_xlnet import XLNetTokenizer else:     XLNetTokenizer = ...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 4

Context: ...CAB_FILES_NAMES = {"vocab_file": "spiece.model", "tokenizer_file": "tokenizer.json"}   SPIECE_UNDERLINE = "▁"  # S...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...l."""  import os from shutil import copyfile from typing import Optional  from ...tokenization_utils impor...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ... is the `sep_token`.              </Tip>          unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `vocab_file`

Occurrences: 10

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "spiece.model", "tokenizer_file": "tokenizer.js...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...conversion (string, tokens and IDs).     """      vocab_files_names = VOCAB_FILES_NAMES     padding_side = "left"    ...

[View in documentation](tokenization_xlnet_fast.py_docs.md)

