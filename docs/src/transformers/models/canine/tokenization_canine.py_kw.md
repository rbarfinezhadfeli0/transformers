# Keywords: tokenization_canine.py

**File**: `src/transformers/models/canine/tokenization_canine.py`
**Keywords extracted**: 40

---

## Keyword Index

### `AddedToken`

Occurrences: 7

Context: ...mport Optional  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging...

[View in documentation](tokenization_canine.py_docs.md)

### `CanineTokenizer`

Occurrences: 4

Context: ...oint, name in SPECIAL_CODEPOINTS.items()}   class CanineTokenizer(PreTrainedTokenizer):     r"""     Construct a CA...

[View in documentation](tokenization_canine.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright Google AI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_canine.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...zation classes for CANINE."""  from typing import Optional  from ...tokenization_utils import AddedToken, Pr...

[View in documentation](tokenization_canine.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 4

Context: ...al  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging   logger = logging.g...

[View in documentation](tokenization_canine.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ...try:             return ord(token)         except TypeError:             raise ValueError(f"invalid token: '{...

[View in documentation](tokenization_canine.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...oken)         except TypeError:             raise ValueError(f"invalid token: '{token}'")      def _convert_id...

[View in documentation](tokenization_canine.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ntence length the model accepts.     """      def __init__(         self,         bos_token=chr(CLS),       ...

[View in documentation](tokenization_canine.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ... ValueError(f"invalid token: '{token}'")      def _convert_id_to_token(self, index: int) -> str:         """         Con...

[View in documentation](tokenization_canine.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...splitting)."""         return list(text)      def _convert_token_to_id(self, token: str) -> int:         """Converts a t...

[View in documentation](tokenization_canine.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...ded_tokens_encoder)         return vocab      def _tokenize(self, text: str) -> list[str]:         """Tokeniz...

[View in documentation](tokenization_canine.py_docs.md)

### `add_prefix_space`

Occurrences: 3

Context: ...n=chr(PAD),         mask_token=chr(MASK),         add_prefix_space=False,         model_max_length=2048,         **k...

[View in documentation](tokenization_canine.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...range(self.vocab_size)}         vocab.update(self.added_tokens_encoder)         return vocab      def _tokenize(self, te...

[View in documentation](tokenization_canine.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_canine.py_docs.md)

### `bos_token`

Occurrences: 7

Context: ...     """      def __init__(         self,         bos_token=chr(CLS),         eos_token=chr(SEP),         sep...

[View in documentation](tokenization_canine.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ... tokens):         return "".join(tokens)      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_canine.py_docs.md)

### `cls_token`

Occurrences: 7

Context: ...ken=chr(SEP),         sep_token=chr(SEP),         cls_token=chr(CLS),         pad_token=chr(PAD),         mas...

[View in documentation](tokenization_canine.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...    sep = [self.sep_token_id]         cls = [self.cls_token_id]          result = cls + token_ids_0 + sep       ...

[View in documentation](tokenization_canine.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...raise ValueError(f"invalid id: {index}")      def convert_tokens_to_string(self, tokens):         return "".join(tokens)    ...

[View in documentation](tokenization_canine.py_docs.md)

### `eos_token`

Occurrences: 7

Context: ...        self,         bos_token=chr(CLS),         eos_token=chr(SEP),         sep_token=chr(SEP),         cls...

[View in documentation](tokenization_canine.py_docs.md)

### `filename_prefix`

Occurrences: 1

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None):         return ()   __all...

[View in documentation](tokenization_canine.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...r from ...utils import logging   logger = logging.get_logger(__name__)   # Unicode defines 1,114,112 total “co...

[View in documentation](tokenization_canine.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 2

Context: ... token_ids_1 + sep         return result      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_canine.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...         return self._unicode_vocab_size      def get_vocab(self):         vocab = {chr(i): i for i in range(...

[View in documentation](tokenization_canine.py_docs.md)

### `https`

Occurrences: 1

Context: ...nts for special, pseudo-characters. # Copied from https://github.com/google-research/language/blob/master...

[View in documentation](tokenization_canine.py_docs.md)

### `logging`

Occurrences: 2

Context: ...edToken, PreTrainedTokenizer from ...utils import logging   logger = logging.get_logger(__name__)   # Unico...

[View in documentation](tokenization_canine.py_docs.md)

### `mask_token`

Occurrences: 7

Context: ...ken=chr(CLS),         pad_token=chr(PAD),         mask_token=chr(MASK),         add_prefix_space=False,       ...

[View in documentation](tokenization_canine.py_docs.md)

### `model_max_length`

Occurrences: 4

Context: ...ntation concerning parameters.      Args:         model_max_length (`int`, *optional*, defaults to 2048):           ...

[View in documentation](tokenization_canine.py_docs.md)

### `pad_token`

Occurrences: 7

Context: ...ken=chr(SEP),         cls_token=chr(CLS),         pad_token=chr(PAD),         mask_token=chr(MASK),         a...

[View in documentation](tokenization_canine.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_canine.py_docs.md)

### `save_directory`

Occurrences: 1

Context: ...r has no vocab file     def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None):    ...

[View in documentation](tokenization_canine.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...      # CanineTokenizer has no vocab file     def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_canine.py_docs.md)

### `sep_token`

Occurrences: 7

Context: ...ken=chr(CLS),         eos_token=chr(SEP),         sep_token=chr(SEP),         cls_token=chr(CLS),         pad...

[View in documentation](tokenization_canine.py_docs.md)

### `sep_token_id`

Occurrences: 1

Context: ...e special tokens.         """         sep = [self.sep_token_id]         cls = [self.cls_token_id]          resul...

[View in documentation](tokenization_canine.py_docs.md)

### `special_codepoints`

Occurrences: 1

Context: ...gle-research/language/blob/master/language/canine/special_codepoints.py PAD = 0 CLS = 0xE000 SEP = 0xE001 BOS = 0xE002...

[View in documentation](tokenization_canine.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ... CANINE."""  from typing import Optional  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...ut...

[View in documentation](tokenization_canine.py_docs.md)

### `typing`

Occurrences: 1

Context: ...nse. """Tokenization classes for CANINE."""  from typing import Optional  from ...tokenization_utils impor...

[View in documentation](tokenization_canine.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...       **kwargs,         )      @property     def vocab_size(self) -> int:         return self._unicode_vocab_...

[View in documentation](tokenization_canine.py_docs.md)

