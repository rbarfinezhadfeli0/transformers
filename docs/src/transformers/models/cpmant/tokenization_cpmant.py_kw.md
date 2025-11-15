# Keywords: tokenization_cpmant.py

**File**: `src/transformers/models/cpmant/tokenization_cpmant.py`
**Keywords extracted**: 64

---

## Keyword Index

### `CpmAntTokenizer`

Occurrences: 2

Context: ...   start = end          return sub_tokens   class CpmAntTokenizer(PreTrainedTokenizer):     """     Construct a CPM...

[View in documentation](tokenization_cpmant.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...g=utf-8 # Copyright 2022 The OpenBMB Team and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_cpmant.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...  import collections import os from typing import Optional  from transformers.utils import is_rjieba_availab...

[View in documentation](tokenization_cpmant.py_docs.md)

### `OrderedDict`

Occurrences: 3

Context: ...ile into a dictionary."""     vocab = collections.OrderedDict()     with open(vocab_file, "r", encoding="utf-8"...

[View in documentation](tokenization_cpmant.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ... import rjieba  from ...tokenization_utils import PreTrainedTokenizer from ...utils import logging   logger = logging.g...

[View in documentation](tokenization_cpmant.py_docs.md)

### `WordpieceTokenizer`

Occurrences: 2

Context: ...    vocab[token] = index     return vocab   class WordpieceTokenizer:     def __init__(self, vocab, unk_token="<unk>",...

[View in documentation](tokenization_cpmant.py_docs.md)

### `__init__`

Occurrences: 3

Context: ... return vocab   class WordpieceTokenizer:     def __init__(self, vocab, unk_token="<unk>", max_input_chars_p...

[View in documentation](tokenization_cpmant.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...token, self.encoder.get(self.unk_token))      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_cpmant.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...) -> str:         return "".join(tokens)      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_cpmant.py_docs.md)

### `_decode`

Occurrences: 2

Context: ...okenize(x))         return output_tokens      def _decode(self, token_ids, **kwargs):         """Decode ids...

[View in documentation](tokenization_cpmant.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...lf.encoder, **self.added_tokens_encoder)      def _tokenize(self, text):         """Tokenize a string."""    ...

[View in documentation](tokenization_cpmant.py_docs.md)

### `add_prefix_space`

Occurrences: 1

Context: ...input_names = ["input_ids", "attention_mask"]     add_prefix_space = False      def __init__(         self,         ...

[View in documentation](tokenization_cpmant.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...b(self):         return dict(self.encoder, **self.added_tokens_encoder)      def _tokenize(self, text):         """Token...

[View in documentation](tokenization_cpmant.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_cpmant.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     add_prefix_space = False      def __init__(...

[View in documentation](tokenization_cpmant.py_docs.md)

### `bod_token`

Occurrences: 7

Context: ...             Path to the vocabulary file.         bod_token (`str`, *optional*, defaults to `"<d>"`):        ...

[View in documentation](tokenization_cpmant.py_docs.md)

### `bod_token_id`

Occurrences: 1

Context: ...       **kwargs,         )      @property     def bod_token_id(self):         return self.encoder[self.bod_token...

[View in documentation](tokenization_cpmant.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...):             The end of document token.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_cpmant.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...token_id and x != self.eos_token_id and x != self.bos_token_id         ]         return super()._decode(token_id...

[View in documentation](tokenization_cpmant.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ... index += 1         return (vocab_file,)      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_cpmant.py_docs.md)

### `check`

Occurrences: 2

Context: ...urn super()._decode(token_ids, **kwargs)      def check(self, token):         return token in self.encode...

[View in documentation](tokenization_cpmant.py_docs.md)

### `collections`

Occurrences: 4

Context: ...e. """Tokenization classes for CPMAnt."""  import collections import os from typing import Optional  from trans...

[View in documentation](tokenization_cpmant.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...n):         return token in self.encoder      def convert_tokens_to_string(self, tokens: list[str]) -> str:         return "...

[View in documentation](tokenization_cpmant.py_docs.md)

### `cur_substr`

Occurrences: 4

Context: ...(chars):             end = len(chars)             cur_substr = None             while start < end:            ...

[View in documentation](tokenization_cpmant.py_docs.md)

### `eod_token`

Occurrences: 7

Context: ...         The beginning of document token.         eod_token (`str`, *optional*, defaults to `"</d>"`):       ...

[View in documentation](tokenization_cpmant.py_docs.md)

### `eod_token_id`

Occurrences: 1

Context: ...lf.encoder[self.bod_token]      @property     def eod_token_id(self):         return self.encoder[self.eod_token...

[View in documentation](tokenization_cpmant.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...         The beginning of sequence token.         eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_cpmant.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...token_ids if x != self.pad_token_id and x != self.eos_token_id and x != self.bos_token_id         ]         retu...

[View in documentation](tokenization_cpmant.py_docs.md)

### `filename_prefix`

Occurrences: 5

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_cpmant.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...r from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_cpmant.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 2

Context: ...ds_0 + [self.bos_token_id] + token_ids_1      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_cpmant.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...-> int:         return len(self.encoder)      def get_vocab(self):         return dict(self.encoder, **self.a...

[View in documentation](tokenization_cpmant.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     add_prefix_space = False ...

[View in documentation](tokenization_cpmant.py_docs.md)

### `is_rjieba_available`

Occurrences: 2

Context: ...g import Optional  from transformers.utils import is_rjieba_available, requires_backends   if is_rjieba_available():   ...

[View in documentation](tokenization_cpmant.py_docs.md)

### `line_token`

Occurrences: 6

Context: ..."<unk>"`):             The unknown token.         line_token (`str`, *optional*, defaults to `"</n>"`):       ...

[View in documentation](tokenization_cpmant.py_docs.md)

### `load_vocab`

Occurrences: 2

Context: ...B_FILES_NAMES = {"vocab_file": "vocab.txt"}   def load_vocab(vocab_file):     """Loads a vocabulary file into ...

[View in documentation](tokenization_cpmant.py_docs.md)

### `logging`

Occurrences: 2

Context: ...s import PreTrainedTokenizer from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_cpmant.py_docs.md)

### `max_input_chars_per_word`

Occurrences: 4

Context: ...     def __init__(self, vocab, unk_token="<unk>", max_input_chars_per_word=200):         self.vocab = vocab         self.unk...

[View in documentation](tokenization_cpmant.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     add_prefix_...

[View in documentation](tokenization_cpmant.py_docs.md)

### `newline_id`

Occurrences: 1

Context: ...lf.encoder[self.eod_token]      @property     def newline_id(self):         return self.encoder["\n"]      @pr...

[View in documentation](tokenization_cpmant.py_docs.md)

### `output_tokens`

Occurrences: 3

Context: ..., text):         """Tokenize a string."""         output_tokens = []         for x in rjieba.cut(text, False):   ...

[View in documentation](tokenization_cpmant.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...):             The end of sequence token.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_cpmant.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...= [             x for x in token_ids if x != self.pad_token_id and x != self.eos_token_id and x != self.bos_toke...

[View in documentation](tokenization_cpmant.py_docs.md)

### `padding_side`

Occurrences: 3

Context: ...token="</n>",         space_token="</_>",         padding_side="left",         **kwargs,     ):         requires...

[View in documentation](tokenization_cpmant.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_cpmant.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...om transformers.utils import is_rjieba_available, requires_backends   if is_rjieba_available():     import rjieba  fr...

[View in documentation](tokenization_cpmant.py_docs.md)

### `rjieba`

Occurrences: 3

Context: ...s_backends   if is_rjieba_available():     import rjieba  from ...tokenization_utils import PreTrainedToke...

[View in documentation](tokenization_cpmant.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...x, self.unk_token)      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_cpmant.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ... self.decoder.get(index, self.unk_token)      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_cpmant.py_docs.md)

### `space_token`

Occurrences: 6

Context: ...to `"</n>"`):             The line token.         space_token (`str`, *optional*, defaults to `"</_>"`):       ...

[View in documentation](tokenization_cpmant.py_docs.md)

### `sub_tokens`

Occurrences: 4

Context: ...eturn [self.unk_token]          start = 0         sub_tokens = []         while start < len(chars):           ...

[View in documentation](tokenization_cpmant.py_docs.md)

### `token_ids`

Occurrences: 6

Context: ...      return output_tokens      def _decode(self, token_ids, **kwargs):         """Decode ids into a string."...

[View in documentation](tokenization_cpmant.py_docs.md)

### `token_index`

Occurrences: 3

Context: ...coding="utf-8") as writer:             for token, token_index in self.encoder.items():                 if index...

[View in documentation](tokenization_cpmant.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...is_rjieba_available():     import rjieba  from ...tokenization_utils import PreTrainedTokenizer from ...utils import l...

[View in documentation](tokenization_cpmant.py_docs.md)

### `tokenize`

Occurrences: 2

Context: ...hars_per_word = max_input_chars_per_word      def tokenize(self, token):         chars = list(token)        ...

[View in documentation](tokenization_cpmant.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...tions import os from typing import Optional  from transformers.utils import is_rjieba_available, requires_backends   i...

[View in documentation](tokenization_cpmant.py_docs.md)

### `typing`

Occurrences: 1

Context: ...for CPMAnt."""  import collections import os from typing import Optional  from transformers.utils import i...

[View in documentation](tokenization_cpmant.py_docs.md)

### `unk_token`

Occurrences: 13

Context: ...WordpieceTokenizer:     def __init__(self, vocab, unk_token="<unk>", max_input_chars_per_word=200):         s...

[View in documentation](tokenization_cpmant.py_docs.md)

### `vocab_file`

Occurrences: 12

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt"}   def load_vocab(vocab_file):     ...

[View in documentation](tokenization_cpmant.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: .../_>"`):             The space token.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_cpmant.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ... return self.encoder["\n"]      @property     def vocab_size(self) -> int:         return len(self.encoder)   ...

[View in documentation](tokenization_cpmant.py_docs.md)

### `wordpiece_tokenizer`

Occurrences: 2

Context: ...k for k, v in self.encoder.items()}          self.wordpiece_tokenizer = WordpieceTokenizer(vocab=self.encoder, unk_toke...

[View in documentation](tokenization_cpmant.py_docs.md)

