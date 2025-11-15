# Keywords: tokenization_xglm_fast.py

**File**: `src/transformers/models/xglm/tokenization_xglm_fast.py`
**Keywords extracted**: 43

---

## Keyword Index

### `HuggingFace`

Occurrences: 3

Context: ...# coding=utf-8 # Copyright The HuggingFace Team and The HuggingFace Inc. team. All rights re...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...os from shutil import copyfile from typing import Optional  from ...tokenization_utils_fast import PreTraine...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ... Optional  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import is_sentencepiece_available, ...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `RobertaTokenizer`

Occurrences: 1

Context: ...ggingFace's *tokenizers* library). Adapted from [`RobertaTokenizer`]     and [`XLNetTokenizer`]. Based on     [BPE](...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...t self.can_save_slow_tokenizer:             raise ValueError(                 "Your fast tokenizer does not ha...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `XGLMTokenizer`

Occurrences: 3

Context: ...e_available():     from .tokenization_xglm import XGLMTokenizer else:     XGLMTokenizer = None   logger = logging...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `XGLMTokenizerFast`

Occurrences: 2

Context: ...del", "tokenizer_file": "tokenizer.json"}   class XGLMTokenizerFast(PreTrainedTokenizerFast):     """     Construct a...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...    slow_tokenizer_class = XGLMTokenizer      def __init__(         self,         vocab_file=None,         t...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `additional_special_tokens`

Occurrences: 5

Context: ... batching sequences of different lengths.         additional_special_tokens (`list[str]`, *optional*, defaults to `["<s>NOTUS...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = XGLMTokenizer      d...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...             Path to the vocabulary file.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ... )          self.vocab_file = vocab_file      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `can_save_slow_tokenizer`

Occurrences: 1

Context: ...l[str] = None) -> tuple[str]:         if not self.can_save_slow_tokenizer:             raise ValueError(                 "Y...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ...g of             sequence. The token used is the `cls_token`.              </Tip>          eos_token (`str`, ...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...lasses for XGLM."""  import os from shutil import copyfile from typing import Optional  from ...tokenization...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 1

Context: ... + token_ids_0 + sep + sep + token_ids_1      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ... is the `cls_token`.              </Tip>          eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...else:     XGLMTokenizer = None   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "se...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = XG...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `is_sentencepiece_available`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import is_sentencepiece_available, logging   if is_sentencepiece_available():     f...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `madeup_words`

Occurrences: 2

Context: ...kenizer         self.num_madeup_words = 7         madeup_words = [f"<madeupword{i}>" for i in range(self.num_mad...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokeni...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `num_madeup_words`

Occurrences: 2

Context: ...tibility with the original tokenizer         self.num_madeup_words = 7         madeup_words = [f"<madeupword{i}>" fo...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `out_vocab_file`

Occurrences: 4

Context: ...ould be a directory.")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...token_ids_1) * [0]      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...n_ids_0 + sep + sep + token_ids_1) * [0]      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `sep_token`

Occurrences: 5

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          sep_token (`str`, ...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `sep_token_id`

Occurrences: 3

Context: ... if token_ids_1 is None:             return [self.sep_token_id] + token_ids_0         sep = [self.sep_token_id] ...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...Tokenization classes for XGLM."""  import os from shutil import copyfile from typing import Optional  from...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = XGLMTokenizer      def __init__(         self, ...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...ort copyfile from typing import Optional  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `tokenization_xglm`

Occurrences: 1

Context: ...ging   if is_sentencepiece_available():     from .tokenization_xglm import XGLMTokenizer else:     XGLMTokenizer = No...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 4

Context: ...AMES = {"vocab_file": "sentencepiece.bpe.model", "tokenizer_file": "tokenizer.json"}   class XGLMTokenizerFast(Pre...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...M."""  import os from shutil import copyfile from typing import Optional  from ...tokenization_utils_fast ...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ... sequence when built with special tokens.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `vocab_file`

Occurrences: 9

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "sentencepiece.bpe.model", "tokenizer_file": "t...

[View in documentation](tokenization_xglm_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...pecial tokens used by the tokenizer.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_xglm_fast.py_docs.md)

