# Keywords: tokenization_fastspeech2_conformer.py

**File**: `src/transformers/models/fastspeech2_conformer/tokenization_fastspeech2_conformer.py`
**Keywords extracted**: 45

---

## Keyword Index

### `FastSpeech2ConformerTokenizer`

Occurrences: 3

Context: ...ILES_NAMES = {"vocab_file": "vocab.json"}   class FastSpeech2ConformerTokenizer(PreTrainedTokenizer):     """     Construct a Fas...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Team and The HuggingFace Inc. team. All rights re...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `ImportError`

Occurrences: 2

Context: ...           self.g2p = g2p_en.G2p()         except ImportError:             raise ImportError(                 "...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...mer."""  import json import os from typing import Optional  import regex  from ...tokenization_utils import ...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...  import regex  from ...tokenization_utils import PreTrainedTokenizer from ...utils import logging, requires_backends  ...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `__getstate__`

Occurrences: 1

Context: ...ii=False))          return (vocab_file,)      def __getstate__(self):         state = self.__dict__.copy()      ...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_file,         bos_to...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ...state["g2p"] = None         return state      def __setstate__(self, d):         self.__dict__ = d          try:...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...token, self.encoder.get(self.unk_token))      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...d(self.eos_token)          return tokens      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...ext.upper()          return text, kwargs      def _tokenize(self, text):         """Returns a tokenized strin...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ... a dict"         return dict(self.encoder, **self.added_tokens_encoder)      def prepare_for_tokenization(self, text, is...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `bos_token`

Occurrences: 5

Context: ...             Path to the vocabulary file.         bos_token (`str`, *optional*, defaults to `"<sos/eos>"`):  ...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...to tokens instead."         )         return self.convert_ids_to_tokens(token_ids)      # Override since phonemes cannot ...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...nemes cannot be converted back to strings     def convert_tokens_to_string(self, tokens, **kwargs):         logger.warning( ...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `decode`

Occurrences: 1

Context: ...nemes cannot be converted back to strings     def decode(self, token_ids, **kwargs):         logger.warnin...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...             f.write(json.dumps(self.get_vocab(), ensure_ascii=False))          return (vocab_file,)      def __...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `eos_token`

Occurrences: 6

Context: ...Note that for FastSpeech2, it is the same as the `eos_token`.         eos_token (`str`, *optional*, defaults ...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         """...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `g2p_en`

Occurrences: 5

Context: ...**kwargs,     ):         requires_backends(self, "g2p_en")          with open(vocab_file, encoding="utf-8"...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort logging, requires_backends   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...(self):         return len(self.decoder)      def get_vocab(self):         "Returns vocab as a dict"         ...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...er)      def prepare_for_tokenization(self, text, is_split_into_words=False, **kwargs):         # expand symbols       ...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `json`

Occurrences: 4

Context: ...tion classes for FastSpeech2Conformer."""  import json import os from typing import Optional  import reg...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `logging`

Occurrences: 2

Context: ...s import PreTrainedTokenizer from ...utils import logging, requires_backends   logger = logging.get_logger(...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...eech2, it is the same as the `bos_token`.         pad_token (`str`, *optional*, defaults to `"<blank>"`):    ...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `prepare_for_tokenization`

Occurrences: 1

Context: ...lf.encoder, **self.added_tokens_encoder)      def prepare_for_tokenization(self, text, is_split_into_words=False, **kwargs):...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `regex`

Occurrences: 7

Context: ...son import os from typing import Optional  import regex  from ...tokenization_utils import PreTrainedToke...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...PreTrainedTokenizer from ...utils import logging, requires_backends   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `save_directory`

Occurrences: 5

Context: ...     return tokens      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...tokens."         )         return tokens      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `should_strip_spaces`

Occurrences: 7

Context: ...set to be this             token instead.         should_strip_spaces (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `token_ids`

Occurrences: 2

Context: ...be converted back to strings     def decode(self, token_ids, **kwargs):         logger.warning(             "...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...rom typing import Optional  import regex  from ...tokenization_utils import PreTrainedTokenizer from ...utils import l...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...tSpeech2Conformer."""  import json import os from typing import Optional  import regex  from ...tokenizati...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `unk_token`

Occurrences: 6

Context: ... batching sequences of different lengths.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `vocab_file`

Occurrences: 8

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.json"}   class FastSpeech2ConformerToken...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ... the spaces from the list of tokens.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `vocab_handle`

Occurrences: 2

Context: ...       with open(vocab_file, encoding="utf-8") as vocab_handle:             self.encoder = json.load(vocab_handl...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...aces = should_strip_spaces      @property     def vocab_size(self):         return len(self.decoder)      def ...

[View in documentation](tokenization_fastspeech2_conformer.py_docs.md)

