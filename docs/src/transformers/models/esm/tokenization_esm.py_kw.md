# Keywords: tokenization_esm.py

**File**: `src/transformers/models/esm/tokenization_esm.py`
**Keywords extracted**: 45

---

## Keyword Index

### `EsmTokenizer`

Occurrences: 2

Context: ...        return [l.strip() for l in lines]   class EsmTokenizer(PreTrainedTokenizer):     """     Constructs an E...

[View in documentation](tokenization_esm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 Meta and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_esm.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...classes for ESM."""  import os from typing import Optional  from ...tokenization_utils import PreTrainedToke...

[View in documentation](tokenization_esm.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...mport Optional  from ...tokenization_utils import PreTrainedTokenizer from ...utils import logging   logger = logging.g...

[View in documentation](tokenization_esm.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...elif self.eos_token_id is None:             raise ValueError("Cannot tokenize multiple sequences when EOS toke...

[View in documentation](tokenization_esm.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_file,         unk_to...

[View in documentation](tokenization_esm.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...update_trie(self.unique_no_split_tokens)      def _convert_id_to_token(self, index: int) -> str:         return self._id...

[View in documentation](tokenization_esm.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...._id_to_token.get(index, self.unk_token)      def _convert_token_to_id(self, token: str) -> int:         return self._to...

[View in documentation](tokenization_esm.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ..., self._token_to_id.get(self.unk_token))      def _tokenize(self, text, **kwargs):         return text.split(...

[View in documentation](tokenization_esm.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...token_to_id.copy()         base_vocab.update(self.added_tokens_encoder)         return base_vocab      def token_to_id(s...

[View in documentation](tokenization_esm.py_docs.md)

### `all_special_ids`

Occurrences: 1

Context: ...        )              return [1 if token in self.all_special_ids else 0 for token in token_ids_0]         mask = [...

[View in documentation](tokenization_esm.py_docs.md)

### `all_tokens`

Occurrences: 6

Context: ...en="<eos>",         **kwargs,     ):         self.all_tokens = load_vocab_file(vocab_file)         self._id_to...

[View in documentation](tokenization_esm.py_docs.md)

### `already_has_special_tokens`

Occurrences: 3

Context: ..._ids_0: list, token_ids_1: Optional[list] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_esm.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_esm.py_docs.md)

### `base_vocab`

Occurrences: 3

Context: ...rn text.split()      def get_vocab(self):         base_vocab = self._token_to_id.copy()         base_vocab.upd...

[View in documentation](tokenization_esm.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...._id_to_token.get(index, self.unk_token)      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_esm.py_docs.md)

### `cls_token`

Occurrences: 3

Context: ...   vocab_file,         unk_token="<unk>",         cls_token="<cls>",         pad_token="<pad>",         mask_...

[View in documentation](tokenization_esm.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...]] = None     ) -> list[int]:         cls = [self.cls_token_id]         sep = [self.eos_token_id]  # No sep toke...

[View in documentation](tokenization_esm.py_docs.md)

### `encode_plus`

Occurrences: 1

Context: ...okens using the tokenizer `prepare_for_model` or `encode_plus` methods.          Args:             token_ids_0 ...

[View in documentation](tokenization_esm.py_docs.md)

### `eos_token`

Occurrences: 3

Context: ...ken="<pad>",         mask_token="<mask>",         eos_token="<eos>",         **kwargs,     ):         self.al...

[View in documentation](tokenization_esm.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...    cls = [self.cls_token_id]         sep = [self.eos_token_id]  # No sep token in ESM vocabulary         if tok...

[View in documentation](tokenization_esm.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...sk      def save_vocabulary(self, save_directory, filename_prefix):         vocab_file = os.path.join(save_director...

[View in documentation](tokenization_esm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...r from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_esm.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 1

Context: ...Multiple inputs always have an EOS token      def get_special_tokens_mask(         self, token_ids_0: list, token_ids_1: Op...

[View in documentation](tokenization_esm.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ..., **kwargs):         return text.split()      def get_vocab(self):         base_vocab = self._token_to_id.cop...

[View in documentation](tokenization_esm.py_docs.md)

### `id_to_token`

Occurrences: 1

Context: ..., self._token_to_id.get(self.unk_token))      def id_to_token(self, index: int) -> str:         return self._id...

[View in documentation](tokenization_esm.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_esm.py_docs.md)

### `load_vocab_file`

Occurrences: 2

Context: ...B_FILES_NAMES = {"vocab_file": "vocab.txt"}   def load_vocab_file(vocab_file):     with open(vocab_file, "r") as f:...

[View in documentation](tokenization_esm.py_docs.md)

### `logging`

Occurrences: 2

Context: ...s import PreTrainedTokenizer from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_esm.py_docs.md)

### `mask_token`

Occurrences: 3

Context: ...token="<cls>",         pad_token="<pad>",         mask_token="<mask>",         eos_token="<eos>",         **kw...

[View in documentation](tokenization_esm.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_esm.py_docs.md)

### `pad_token`

Occurrences: 3

Context: ...token="<unk>",         cls_token="<cls>",         pad_token="<pad>",         mask_token="<mask>",         eos...

[View in documentation](tokenization_esm.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` or `encode_plus` methods.          Args:        ...

[View in documentation](tokenization_esm.py_docs.md)

### `save_directory`

Occurrences: 2

Context: ...       return mask      def save_vocabulary(self, save_directory, filename_prefix):         vocab_file = os.path.j...

[View in documentation](tokenization_esm.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...n(token_ids_1) + [1]         return mask      def save_vocabulary(self, save_directory, filename_prefix):         v...

[View in documentation](tokenization_esm.py_docs.md)

### `token_to_id`

Occurrences: 1

Context: ...okens_encoder)         return base_vocab      def token_to_id(self, token: str) -> int:         return self._to...

[View in documentation](tokenization_esm.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ..."  import os from typing import Optional  from ...tokenization_utils import PreTrainedTokenizer from ...utils import l...

[View in documentation](tokenization_esm.py_docs.md)

### `typing`

Occurrences: 1

Context: ..."Tokenization classes for ESM."""  import os from typing import Optional  from ...tokenization_utils impor...

[View in documentation](tokenization_esm.py_docs.md)

### `unique_no_split_tokens`

Occurrences: 2

Context: ...ut they all need special splitting.          self.unique_no_split_tokens = self.all_tokens         self._update_trie(self....

[View in documentation](tokenization_esm.py_docs.md)

### `unk_token`

Occurrences: 7

Context: ...init__(         self,         vocab_file,         unk_token="<unk>",         cls_token="<cls>",         pad_t...

[View in documentation](tokenization_esm.py_docs.md)

### `vocab_file`

Occurrences: 8

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt"}   def load_vocab_file(vocab_file):...

[View in documentation](tokenization_esm.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ..."""     Constructs an ESM tokenizer.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_esm.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...      return (vocab_file,)      @property     def vocab_size(self) -> int:         return len(self.all_tokens)...

[View in documentation](tokenization_esm.py_docs.md)

