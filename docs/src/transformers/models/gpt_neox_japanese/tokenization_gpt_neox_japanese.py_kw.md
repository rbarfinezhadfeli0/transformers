# Keywords: tokenization_gpt_neox_japanese.py

**File**: `src/transformers/models/gpt_neox_japanese/tokenization_gpt_neox_japanese.py`
**Keywords extracted**: 56

---

## Keyword Index

### `GPTNeoXJapaneseTokenizer`

Occurrences: 4

Context: ...rn vocab, raw_vocab, ids_to_tokens, emoji   class GPTNeoXJapaneseTokenizer(PreTrainedTokenizer):     """     This tokenizer ...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...coding=utf-8 # Copyright 2022 ABEJA, Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...import os import re import sys from typing import Optional  import numpy as np  from ...tokenization_utils_f...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `OrderedDict`

Occurrences: 3

Context: ...i = json.loads(f.read())      vocab = collections.OrderedDict()     raw_vocab = collections.OrderedDict()     i...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...mpy as np  from ...tokenization_utils_fast import PreTrainedTokenizer from ...utils import logging   logger = logging.g...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `SubWordJapaneseTokenizer`

Occurrences: 2

Context: ...ile, emoji_file)         self.subword_tokenizer = SubWordJapaneseTokenizer(             vocab=self.vocab, ids_to_tokens=self...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...not os.path.isfile(vocab_file):             raise ValueError(                 f"Can't find a vocabulary file a...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `__init__`

Occurrences: 3

Context: ..._names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_file,         emoji_...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `__len__`

Occurrences: 1

Context: ...ct.fromkeys(keisen + blocks, "<BLOCK>"))      def __len__(self):         return len(self.ids_to_tokens)    ...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...t(token, self.vocab.get(self.unk_token))      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...tokenize(text, clean=self.do_clean_text)      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ....raw_vocab, **self.added_tokens_encoder)      def _tokenize(self, text):         return self.subword_tokenize...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...self):         return dict(self.raw_vocab, **self.added_tokens_encoder)      def _tokenize(self, text):         return s...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...):             The token used for padding         bos_token (`str`, *optional*, defaults to `"<|startoftext|>...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `byte_tokens`

Occurrences: 7

Context: ...ndex, breakline="\n"):         words = []         byte_tokens = []         word = self.ids_to_tokens[index][0] ...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `check_simbol`

Occurrences: 2

Context: ...        text = self.clean_text(text)          def check_simbol(x):             e = x.encode()             if len...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `checku2e`

Occurrences: 2

Context: ...return True             return False          def checku2e(x):             e = x.encode()             if len...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `clean_text`

Occurrences: 2

Context: ...:         return len(self.ids_to_tokens)      def clean_text(self, content):         content = self.content_re...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `collections`

Occurrences: 4

Context: ...enization classes for GPTNeoXJapanese."""  import collections import json import os import re import sys from t...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `convert_id_to_token`

Occurrences: 2

Context: ...e vocab."""         return self.subword_tokenizer.convert_id_to_token(index)      def convert_tokens_to_string(self, to...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...ord_tokenizer.convert_id_to_token(index)      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `do_clean_text`

Occurrences: 7

Context: ...):             The end of sequence token.         do_clean_text (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `emoji_file`

Occurrences: 14

Context: ... VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt", "emoji_file": "emoji.json"}   def load_vocab_and_emoji(vocab_...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `emoji_inv`

Occurrences: 1

Context: ...== "|>":                 words.append(self.emoji["emoji_inv"][word])             elif word == "<SP>":        ...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...         The beginning of sequence token.         eos_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `filename_prefix`

Occurrences: 9

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         ind...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...zer      >>> tokenizer = GPTNeoXJapaneseTokenizer.from_pretrained("abeja/gpt-neox-japanese-2.7b")     >>> # You can...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...r from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...vocab         return len(self.raw_vocab)      def get_vocab(self):         return dict(self.raw_vocab, **self...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `ids_to_tokens`

Occurrences: 12

Context: ...t()     raw_vocab = collections.OrderedDict()     ids_to_tokens = collections.OrderedDict()     with open(vocab_f...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...17749     >>> tokenizer("吾輩は猫である🐯。実は慶応(慶應)大学出身")["input_ids"]     [30014, 26883, 26638, 27228, 25, 26650, 317...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `json`

Occurrences: 4

Context: ...or GPTNeoXJapanese."""  import collections import json import os import re import sys from typing import...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `load_vocab_and_emoji`

Occurrences: 2

Context: ...": "vocab.txt", "emoji_file": "emoji.json"}   def load_vocab_and_emoji(vocab_file, emoji_file):     """Loads a vocabular...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `logging`

Occurrences: 2

Context: ...t import PreTrainedTokenizer from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...re import sys from typing import Optional  import numpy as np  from ...tokenization_utils_fast import Pre...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `out_string`

Occurrences: 2

Context: ...of tokens (string) in a single string."""         out_string = "".join(tokens).strip()         return out_stri...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `raw_vocab`

Occurrences: 6

Context: ...ead())      vocab = collections.OrderedDict()     raw_vocab = collections.OrderedDict()     ids_to_tokens = c...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `save_directory`

Occurrences: 6

Context: ... return out_string      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...okens).strip()         return out_string      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `subword_tokenizer`

Occurrences: 3

Context: ...ab_and_emoji(vocab_file, emoji_file)         self.subword_tokenizer = SubWordJapaneseTokenizer(             vocab=sel...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `token_id`

Occurrences: 3

Context: ...ters     - Conversion of heterographs to the same token_id     - Emoji and Emoticon are grouped into 12 type...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `token_index`

Occurrences: 3

Context: ..."w", encoding="utf-8") as writer:             for token_index, token in self.ids_to_tokens.items():            ...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...ping import Optional  import numpy as np  from ...tokenization_utils_fast import PreTrainedTokenizer from ...utils import l...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `tokenize`

Occurrences: 2

Context: ...elf, text):         return self.subword_tokenizer.tokenize(text, clean=self.do_clean_text)      def _convert...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...l tags.      Example:      ```python     >>> from transformers import GPTNeoXJapaneseTokenizer      >>> tokenize...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `typing`

Occurrences: 1

Context: ...s import json import os import re import sys from typing import Optional  import numpy as np  from ...toke...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `unk_token`

Occurrences: 5

Context: ...):             File containing the emoji.         unk_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `version_info`

Occurrences: 1

Context: ...ur in most non-pathological cases.         if sys.version_info >= (3, 11):             self.content_repatter6 = ...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `vocab_file`

Occurrences: 15

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt", "emoji_file": "emoji.json"}   def ...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...L, Japanese DATE and Japanese PRICE.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       **kwargs,         )      @property     def vocab_size(self):         # self.vocab contains support for ...

[View in documentation](tokenization_gpt_neox_japanese.py_docs.md)

