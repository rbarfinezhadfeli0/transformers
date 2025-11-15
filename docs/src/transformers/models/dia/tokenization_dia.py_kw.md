# Keywords: tokenization_dia.py

**File**: `src/transformers/models/dia/tokenization_dia.py`
**Keywords extracted**: 34

---

## Keyword Index

### `AddedToken`

Occurrences: 5

Context: ...mport Optional  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging...

[View in documentation](tokenization_dia.py_docs.md)

### `DiaTokenizer`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class DiaTokenizer(PreTrainedTokenizer):     """     Construct a Dia...

[View in documentation](tokenization_dia.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_dia.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...okenization class for Dia."""  from typing import Optional  from ...tokenization_utils import AddedToken, Pr...

[View in documentation](tokenization_dia.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...al  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging   logger = logging.g...

[View in documentation](tokenization_dia.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 1

Context: ...` and `[S2]`.      This tokenizer inherits from [`PreTrainedTokenizerFast`] which contains most of the main methods. Users ...

[View in documentation](tokenization_dia.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._names = ["input_ids", "attention_mask"]      def __init__(         self,         pad_token: Optional[str] =...

[View in documentation](tokenization_dia.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...) + self.offset          return token_id      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_dia.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...t.encode("utf-8")]         return tokens      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_dia.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...ded_tokens_encoder)         return vocab      def _tokenize(self, text: str) -> list[str]:         """Take as...

[View in documentation](tokenization_dia.py_docs.md)

### `added_token_obj`

Occurrences: 2

Context: ...ken in self.added_tokens_decoder:                 added_token_obj = self.added_tokens_decoder[token]               ...

[View in documentation](tokenization_dia.py_docs.md)

### `added_tokens_decoder`

Occurrences: 2

Context: ...for token in tokens:             if token in self.added_tokens_decoder:                 added_token_obj = self.added_tok...

[View in documentation](tokenization_dia.py_docs.md)

### `added_tokens_encoder`

Occurrences: 2

Context: ...ab_size + self.offset)}         vocab.update(self.added_tokens_encoder)         return vocab      def _tokenize(self, te...

[View in documentation](tokenization_dia.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ....     """      model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         pad_to...

[View in documentation](tokenization_dia.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...e      def get_vocab(self):         vocab = {self.convert_ids_to_tokens(i): i for i in range(self.vocab_size + self.offse...

[View in documentation](tokenization_dia.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...ndex - self.offset)         return token      def convert_tokens_to_string(self, tokens: list[str]) -> str:         """Conve...

[View in documentation](tokenization_dia.py_docs.md)

### `filename_prefix`

Occurrences: 1

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         ret...

[View in documentation](tokenization_dia.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...r from ...utils import logging   logger = logging.get_logger(__name__)   class DiaTokenizer(PreTrainedTokenize...

[View in documentation](tokenization_dia.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...lf):         return self._utf_vocab_size      def get_vocab(self):         vocab = {self.convert_ids_to_token...

[View in documentation](tokenization_dia.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...the tokenizer.     """      model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_dia.py_docs.md)

### `logging`

Occurrences: 2

Context: ...edToken, PreTrainedTokenizer from ...utils import logging   logger = logging.get_logger(__name__)   class D...

[View in documentation](tokenization_dia.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...set to be this             token instead.         max_length (`int`, *optional*, defaults to 1024):           ...

[View in documentation](tokenization_dia.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...        The offset of the tokenizer.     """      model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_dia.py_docs.md)

### `pad_token`

Occurrences: 9

Context: ...ation regarding those methods.      Args:         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_dia.py_docs.md)

### `save_directory`

Occurrences: 1

Context: ...    # No vocab file     def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_dia.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...       return string      # No vocab file     def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_dia.py_docs.md)

### `tok_string`

Occurrences: 4

Context: ... self.added_tokens_decoder[token]                 tok_string = str(added_token_obj).encode("utf-8")           ...

[View in documentation](tokenization_dia.py_docs.md)

### `token_id`

Occurrences: 3

Context: ...ocab."""          if len(token) != 1:             token_id = None         else:             token_id = ord(t...

[View in documentation](tokenization_dia.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...for Dia."""  from typing import Optional  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...ut...

[View in documentation](tokenization_dia.py_docs.md)

### `typing`

Occurrences: 1

Context: ... License. """Tokenization class for Dia."""  from typing import Optional  from ...tokenization_utils impor...

[View in documentation](tokenization_dia.py_docs.md)

### `unk_token`

Occurrences: 8

Context: ... batching sequences of different lengths.         unk_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_dia.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...       **kwargs,         )      @property     def vocab_size(self):         return self._utf_vocab_size      d...

[View in documentation](tokenization_dia.py_docs.md)

