# Keywords: tokenization_byt5.py

**File**: `src/transformers/models/byt5/tokenization_byt5.py`
**Keywords extracted**: 48

---

## Keyword Index

### `AddedToken`

Occurrences: 4

Context: ...mport Optional  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging...

[View in documentation](tokenization_byt5.py_docs.md)

### `ByT5Tokenizer`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class ByT5Tokenizer(PreTrainedTokenizer):     """     Construct a ByT...

[View in documentation](tokenization_byt5.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 T5 Authors and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_byt5.py_docs.md)

### `Optional`

Occurrences: 8

Context: ...odel ByT5."""  import warnings from typing import Optional  from ...tokenization_utils import AddedToken, Pr...

[View in documentation](tokenization_byt5.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...al  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging   logger = logging.g...

[View in documentation](tokenization_byt5.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... extra_tokens != extra_ids:                 raise ValueError(                     f"Both extra_ids ({extra_ids...

[View in documentation](tokenization_byt5.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._names = ["input_ids", "attention_mask"]      def __init__(         self,         eos_token="</s>",         ...

[View in documentation](tokenization_byt5.py_docs.md)

### `_add_eos_if_not_present`

Occurrences: 3

Context: ...) + [1] + ([0] * len(token_ids_1)) + [1]      def _add_eos_if_not_present(self, token_ids: list[int]) -> list[int]:        ...

[View in documentation](tokenization_byt5.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...) + self.offset          return token_id      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_byt5.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...t.encode("utf-8")]         return tokens      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_byt5.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...        return token_ids_0 + token_ids_1      def _tokenize(self, text: str) -> list[str]:         """Take as...

[View in documentation](tokenization_byt5.py_docs.md)

### `added_tokens_decoder`

Occurrences: 2

Context: ...for token in tokens:             if token in self.added_tokens_decoder:                 tok_string = self.added_tokens_d...

[View in documentation](tokenization_byt5.py_docs.md)

### `added_tokens_encoder`

Occurrences: 2

Context: ...ab_size + self.offset)}         vocab.update(self.added_tokens_encoder)         return vocab      def get_special_tokens...

[View in documentation](tokenization_byt5.py_docs.md)

### `additional_special_tokens`

Occurrences: 12

Context: ...913c833/t5/data/preprocessors.py#L2117)).         additional_special_tokens (`list[str]`, *optional*):             Additional...

[View in documentation](tokenization_byt5.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_byt5.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ....     """      model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         eos_to...

[View in documentation](tokenization_byt5.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...n_ids_0 + eos + token_ids_1 + eos) * [0]      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_byt5.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...e      def get_vocab(self):         vocab = {self.convert_ids_to_tokens(i): i for i in range(self.vocab_size + self.offse...

[View in documentation](tokenization_byt5.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...ndex - self.offset)         return token      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_byt5.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...  return token_ids + [self.eos_token_id]      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_byt5.py_docs.md)

### `eos_token`

Occurrences: 10

Context: ...ation regarding those methods.      Args:         eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_byt5.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  if len(token_ids) > 0 and token_ids[-1] == self.eos_token_id:             warnings.warn(                 f"Thi...

[View in documentation](tokenization_byt5.py_docs.md)

### `extra_id`

Occurrences: 2

Context: ...         # Check that we have the right number of extra_id special tokens             extra_tokens = len(set...

[View in documentation](tokenization_byt5.py_docs.md)

### `extra_id_`

Occurrences: 2

Context: ...els. These tokens are             accessible as "<extra_id_{%d}>" where "{%d}" is a number between 0 and extr...

[View in documentation](tokenization_byt5.py_docs.md)

### `extra_ids`

Occurrences: 12

Context: ... batching sequences of different lengths.         extra_ids (`int`, *optional*, defaults to 125):            ...

[View in documentation](tokenization_byt5.py_docs.md)

### `extra_tokens`

Occurrences: 2

Context: ...ght number of extra_id special tokens             extra_tokens = len(set(filter(lambda x: bool("extra_id" in str...

[View in documentation](tokenization_byt5.py_docs.md)

### `filename_prefix`

Occurrences: 1

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         ret...

[View in documentation](tokenization_byt5.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...r from ...utils import logging   logger = logging.get_logger(__name__)   class ByT5Tokenizer(PreTrainedTokeniz...

[View in documentation](tokenization_byt5.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 2

Context: ...ded_tokens_encoder)         return vocab      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_byt5.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...lf):         return self._utf_vocab_size      def get_vocab(self):         vocab = {self.convert_ids_to_token...

[View in documentation](tokenization_byt5.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...the tokenizer.     """      model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_byt5.py_docs.md)

### `logging`

Occurrences: 2

Context: ...edToken, PreTrainedTokenizer from ...utils import logging   logger = logging.get_logger(__name__)   class B...

[View in documentation](tokenization_byt5.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...pecial tokens used by the tokenizer.     """      model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_byt5.py_docs.md)

### `pad_token`

Occurrences: 9

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_byt5.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_byt5.py_docs.md)

### `save_directory`

Occurrences: 1

Context: ...r has no vocab file     def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_byt5.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...ng      # ByT5Tokenizer has no vocab file     def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_byt5.py_docs.md)

### `sep_token`

Occurrences: 1

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          unk_token (`str`, ...

[View in documentation](tokenization_byt5.py_docs.md)

### `tok_string`

Occurrences: 4

Context: ...ken in self.added_tokens_decoder:                 tok_string = self.added_tokens_decoder[token].encode("utf-8"...

[View in documentation](tokenization_byt5.py_docs.md)

### `token_id`

Occurrences: 3

Context: ...ocab."""          if len(token) != 1:             token_id = None         else:             token_id = ord(t...

[View in documentation](tokenization_byt5.py_docs.md)

### `token_ids`

Occurrences: 5

Context: ..._1)) + [1]      def _add_eos_if_not_present(self, token_ids: list[int]) -> list[int]:         """Do not add e...

[View in documentation](tokenization_byt5.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...ort warnings from typing import Optional  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...ut...

[View in documentation](tokenization_byt5.py_docs.md)

### `typing`

Occurrences: 1

Context: ...on class for model ByT5."""  import warnings from typing import Optional  from ...tokenization_utils impor...

[View in documentation](tokenization_byt5.py_docs.md)

### `unk_token`

Occurrences: 9

Context: ... is the `sep_token`.              </Tip>          unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_byt5.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...       **kwargs,         )      @property     def vocab_size(self):         return self._utf_vocab_size      d...

[View in documentation](tokenization_byt5.py_docs.md)

### `warnings`

Occurrences: 2

Context: ... """Tokenization class for model ByT5."""  import warnings from typing import Optional  from ...tokenization...

[View in documentation](tokenization_byt5.py_docs.md)

