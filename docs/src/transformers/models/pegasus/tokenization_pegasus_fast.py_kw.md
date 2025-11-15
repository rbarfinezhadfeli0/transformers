# Keywords: tokenization_pegasus_fast.py

**File**: `src/transformers/models/pegasus/tokenization_pegasus_fast.py`
**Keywords extracted**: 51

---

## Keyword Index

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2020 Google and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...os from shutil import copyfile from typing import Optional  from ...tokenization_utils_fast import PreTraine...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `PegasusTokenizer`

Occurrences: 3

Context: ...vailable():     from .tokenization_pegasus import PegasusTokenizer else:     PegasusTokenizer = None   logger = logg...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `PegasusTokenizerFast`

Occurrences: 2

Context: ...del", "tokenizer_file": "tokenizer.json"}   class PegasusTokenizerFast(PreTrainedTokenizerFast):     r"""     Construct ...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ... Optional  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import is_sentencepiece_available, ...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...   Args:         vocab_file (`str`):             [SentencePiece](https://github.com/google/sentencepiece) file (g...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...onal_special_tokens, list):                 raise TypeError(                     f"additional_special_tokens ...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...l_special_tokens_extended):                 raise ValueError(                     "Please make sure that the p...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_file=None,         t...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `_special_token_mask`

Occurrences: 4

Context: ...  )         self.vocab_file = vocab_file      def _special_token_mask(self, seq):         all_special_ids = set(self.al...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `added_tokens_decoder`

Occurrences: 1

Context: ...or str(unk_token) != "<unk>"          kwargs.pop("added_tokens_decoder", {})          super().__init__(             voca...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `additional_special_tokens`

Occurrences: 19

Context: ...ttps://huggingface.co/papers/1912.08777).         additional_special_tokens (`List[str]`, *optional*):             Additional...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `additional_special_tokens_extended`

Occurrences: 7

Context: ..._special_tokens)}"                 )              additional_special_tokens_extended = (                 ([mask_token_sent] + addition...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `all_special_ids`

Occurrences: 6

Context: ...      def _special_token_mask(self, seq):         all_special_ids = set(self.all_special_ids)  # call it once inste...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `already_has_special_tokens`

Occurrences: 2

Context: ..._ids_0: list, token_ids_1: Optional[list] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """Get ...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...sTokenizer     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...en_mask(token_ids_0 + token_ids_1) + [1]      def build_inputs_with_special_tokens(self, token_ids_0, token_ids_1=None) -> list[int]...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `can_save_slow_tokenizer`

Occurrences: 1

Context: ...l[str] = None) -> tuple[str]:         if not self.can_save_slow_tokenizer:             raise ValueError(                 "Y...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...r model PEGASUS."""  import os from shutil import copyfile from typing import Optional  from ...tokenization...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `default`

Occurrences: 1

Context: ...ng/eos/unk/mask token         # is different from default, we must rebuild the vocab         from_slow = kw...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `eos_token`

Occurrences: 6

Context: ... batching sequences of different lengths.         eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...1 is None:             return token_ids_0 + [self.eos_token_id]         # We don't expect to process pairs, but ...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `from_slow`

Occurrences: 6

Context: ...t from default, we must rebuild the vocab         from_slow = kwargs.pop("from_slow", None)         from_slow...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...e:     PegasusTokenizer = None   logger = logging.get_logger(__name__)   SPIECE_UNDERLINE = "▁"  VOCAB_FILES_N...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 1

Context: ... in all_special_ids else 0 for x in seq]      def get_special_tokens_mask(         self, token_ids_0: list, token_ids_1: Op...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...lass = PegasusTokenizer     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `is_sentencepiece_available`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import is_sentencepiece_available, logging   if is_sentencepiece_available():     f...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `mask_token`

Occurrences: 5

Context: ...set to be this             token instead.         mask_token (`str`, *optional*, defaults to `"<mask_2>"`):   ...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `mask_token_sent`

Occurrences: 9

Context: ...ttps://huggingface.co/papers/1912.08777).         mask_token_sent (`str`, *optional*, defaults to `"<mask_1>"`):   ...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...S     slow_tokenizer_class = PegasusTokenizer     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `out_vocab_file`

Occurrences: 4

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `pad_token`

Occurrences: 6

Context: ...ary necessary to instantiate a tokenizer.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `pretrain_parsing_ops`

Occurrences: 1

Context: ...830367bcf411193d2b5eca2f2f90f3f9260ca/pegasus/ops/pretrain_parsing_ops.cc#L66)             that uses the tokens 2 - 104 ...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...self.eos_token_id]      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...ds_0 + token_ids_1 + [self.eos_token_id]      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `sep_token`

Occurrences: 1

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          unk_token (`str`, ...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...ation class for model PEGASUS."""  import os from shutil import copyfile from typing import Optional  from...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = PegasusTokenizer     model_input_names = ["inpu...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `tokenization_pegasus`

Occurrences: 1

Context: ...ging   if is_sentencepiece_available():     from .tokenization_pegasus import PegasusTokenizer else:     PegasusTokenize...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...ort copyfile from typing import Optional  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 4

Context: ...CAB_FILES_NAMES = {"vocab_file": "spiece.model", "tokenizer_file": "tokenizer.json"}   class PegasusTokenizerFast(...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...S."""  import os from shutil import copyfile from typing import Optional  from ...tokenization_utils_fast ...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `unk_token`

Occurrences: 5

Context: ... is the `sep_token`.              </Tip>          unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `unk_token_id`

Occurrences: 1

Context: ...ide list comp         all_special_ids.remove(self.unk_token_id)  # <unk> is only sometimes special          if a...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `unk_x`

Occurrences: 1

Context: ...orrectly"                     f" shifted list of <unk_x> tokens. Found {additional_special_tokens_extende...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `vocab_file`

Occurrences: 9

Context: ...)   SPIECE_UNDERLINE = "▁"  VOCAB_FILES_NAMES = {"vocab_file": "spiece.model", "tokenizer_file": "tokenizer.js...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ... tokens 2 - 104 only for pretraining     """      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = Pe...

[View in documentation](tokenization_pegasus_fast.py_docs.md)

