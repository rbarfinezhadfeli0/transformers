# Keywords: tokenization_perceiver.py

**File**: `src/transformers/models/perceiver/tokenization_perceiver.py`
**Keywords extracted**: 41

---

## Keyword Index

### `AddedToken`

Occurrences: 7

Context: ...mport Optional  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging...

[View in documentation](tokenization_perceiver.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_perceiver.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...ation class for Perceiver."""  from typing import Optional  from ...tokenization_utils import AddedToken, Pr...

[View in documentation](tokenization_perceiver.py_docs.md)

### `PerceiverTokenizer`

Occurrences: 3

Context: ...g   logger = logging.get_logger(__name__)   class PerceiverTokenizer(PreTrainedTokenizer):     """     Construct a Per...

[View in documentation](tokenization_perceiver.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...al  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging   logger = logging.g...

[View in documentation](tokenization_perceiver.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._names = ["input_ids", "attention_mask"]      def __init__(         self,         pad_token="[PAD]",        ...

[View in documentation](tokenization_perceiver.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...m_special_tokens         return token_id      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_perceiver.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...t.encode("utf-8")]         return tokens      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_perceiver.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ..._id] + token_ids_1 + [self.sep_token_id]      def _tokenize(self, text: str) -> list[str]:         """Take as...

[View in documentation](tokenization_perceiver.py_docs.md)

### `added_tokens_encoder`

Occurrences: 2

Context: ...elf._num_special_tokens         vocab.update(self.added_tokens_encoder)         return vocab      @property     def voca...

[View in documentation](tokenization_perceiver.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_perceiver.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...      """      model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         pad_to...

[View in documentation](tokenization_perceiver.py_docs.md)

### `bos_token`

Occurrences: 9

Context: ... batching sequences of different lengths.         bos_token (`str`, *optional*, defaults to `"[BOS]"`):      ...

[View in documentation](tokenization_perceiver.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...) + [1] + ([0] * len(token_ids_1)) + [1]      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_perceiver.py_docs.md)

### `cls_token`

Occurrences: 9

Context: ...ken, useful for masked language modeling.         cls_token (`str`, *optional*, defaults to `"[CLS]"`):      ...

[View in documentation](tokenization_perceiver.py_docs.md)

### `cls_token_id`

Occurrences: 2

Context: ... if token_ids_1 is None:             return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         else...

[View in documentation](tokenization_perceiver.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...# TODO @ArthurZ refactor this as well....     def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_perceiver.py_docs.md)

### `eos_token`

Occurrences: 9

Context: ...ved in the vocab, but not actually used).         eos_token (`str`, *optional*, defaults to `"[EOS]"`):      ...

[View in documentation](tokenization_perceiver.py_docs.md)

### `filename_prefix`

Occurrences: 1

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         ret...

[View in documentation](tokenization_perceiver.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...r from ...utils import logging   logger = logging.get_logger(__name__)   class PerceiverTokenizer(PreTrainedTo...

[View in documentation](tokenization_perceiver.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 2

Context: ...lf):         return self._utf_vocab_size      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_perceiver.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ..._length,             **kwargs,         )      def get_vocab(self) -> dict[str, int]:         vocab = {}      ...

[View in documentation](tokenization_perceiver.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...wo sequences.      """      model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_perceiver.py_docs.md)

### `logging`

Occurrences: 2

Context: ...edToken, PreTrainedTokenizer from ...utils import logging   logger = logging.get_logger(__name__)   class P...

[View in documentation](tokenization_perceiver.py_docs.md)

### `mask_token`

Occurrences: 9

Context: ... is the `sep_token`.              </Tip>          mask_token (`str`, *optional*, defaults to `"[MASK]"`):     ...

[View in documentation](tokenization_perceiver.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...ding a sequence from two sequences.      """      model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_perceiver.py_docs.md)

### `model_max_length`

Occurrences: 3

Context: ...token="[CLS]",         sep_token="[SEP]",         model_max_length=2048,         **kwargs,     ) -> None:         pa...

[View in documentation](tokenization_perceiver.py_docs.md)

### `pad_token`

Occurrences: 9

Context: ...ation regarding those methods.      Args:         pad_token (`str`, *optional*, defaults to `"[PAD]"`):      ...

[View in documentation](tokenization_perceiver.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_perceiver.py_docs.md)

### `save_directory`

Occurrences: 1

Context: ...r has no vocab file     def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_perceiver.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...   # PerceiverTokenizer has no vocab file     def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_perceiver.py_docs.md)

### `sep_token`

Occurrences: 10

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          mask_token (`str`,...

[View in documentation](tokenization_perceiver.py_docs.md)

### `sep_token_id`

Occurrences: 3

Context: ... return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         else:             return [self.cls_token...

[View in documentation](tokenization_perceiver.py_docs.md)

### `tok_string`

Occurrences: 3

Context: ...ken in self.added_tokens_encoder:                 tok_string = str(token).encode("utf-8")             else:   ...

[View in documentation](tokenization_perceiver.py_docs.md)

### `token_id`

Occurrences: 3

Context: ...vocab."""         if len(token) != 1:             token_id = self.unk_token_id         else:             tok...

[View in documentation](tokenization_perceiver.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...rceiver."""  from typing import Optional  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...ut...

[View in documentation](tokenization_perceiver.py_docs.md)

### `typing`

Occurrences: 1

Context: ...se. """Tokenization class for Perceiver."""  from typing import Optional  from ...tokenization_utils impor...

[View in documentation](tokenization_perceiver.py_docs.md)

### `unk_token_id`

Occurrences: 1

Context: ...  if len(token) != 1:             token_id = self.unk_token_id         else:             token_id = ord(token) +...

[View in documentation](tokenization_perceiver.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...oder)         return vocab      @property     def vocab_size(self):         return self._utf_vocab_size      d...

[View in documentation](tokenization_perceiver.py_docs.md)

