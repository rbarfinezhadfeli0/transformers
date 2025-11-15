# Keywords: tokenization_speech_to_text_2.py

**File**: `src/transformers/models/deprecated/speech_to_text_2/tokenization_speech_to_text_2.py`
**Keywords extracted**: 47

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...=utf-8 # Copyright 2021 The Facebook Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...xt2."""  import json import os from typing import Optional  from ....tokenization_utils import PreTrainedTok...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 4

Context: ...port Optional  from ....tokenization_utils import PreTrainedTokenizer from ....utils import logging   logger = logging....

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `Speech2Text2Tokenizer`

Occurrences: 3

Context: ...   # Speech2Text2 has no max input length   class Speech2Text2Tokenizer(PreTrainedTokenizer):     """     Constructs a Sp...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...  j = word.index(first, i)                 except ValueError:                     new_word.extend(word[i:])   ...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_file,         bos_to...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...token, self.encoder.get(self.unk_token))      def _convert_id_to_token(self, index: int) -> str:         """Converts an ...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...plit(" ")))          return split_tokens      def _convert_token_to_id(self, token: str) -> int:         """Converts a t...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ....cache[token] = word         return word      def _tokenize(self, text):         """Tokenize a string."""    ...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...-> dict:         return dict(self.encoder, **self.added_tokens_encoder)      def bpe(self, token):         word = tuple(...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...          File containing the vocabulary.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `bpe_ranks`

Occurrences: 7

Context: ...an only be used for decoding.")              self.bpe_ranks = None             self.cache = None         else...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ..."w", encoding="utf-8") as writer:             for bpe_tokens, token_index in sorted(self.bpe_ranks.items(), ke...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...x, self.unk_token)         return result      def convert_tokens_to_string(self, tokens: list[str]) -> str:         """     ...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `do_lower_case`

Occurrences: 6

Context: ..._token="</s>",         unk_token="<unk>",         do_lower_case=False,         merges_file=None,         **kwargs...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...son.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index = 0         if self...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...         The beginning of sentence token.         eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `filename_prefix`

Occurrences: 5

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... from ....utils import logging   logger = logging.get_logger(__name__)   VOCAB_FILES_NAMES = {     "vocab_file...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `get_pairs`

Occurrences: 3

Context: ...KEN_MERGES = "</w>" BPE_TOKEN_VOCAB = "@@ "   def get_pairs(word):     """     Return set of symbol pairs in ...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...-> int:         return len(self.decoder)      def get_vocab(self) -> dict:         return dict(self.encoder, ...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `json`

Occurrences: 5

Context: ...""Tokenization class for Speech2Text2."""  import json import os from typing import Optional  from ....t...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `logging`

Occurrences: 2

Context: ... import PreTrainedTokenizer from ....utils import logging   logger = logging.get_logger(__name__)   VOCAB_F...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `merges_file`

Occurrences: 9

Context: ...nizer_config_file": "tokenizer_config.json",     "merges_file": "merges.txt", }   BPE_TOKEN_MERGES = "</w>" BPE...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `merges_handle`

Occurrences: 2

Context: ...      with open(merges_file, encoding="utf-8") as merges_handle:                 merges = merges_handle.read().sp...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `new_word`

Occurrences: 8

Context: ...ak             first, second = bigram             new_word = []             i = 0             while i < len(...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `prev_char`

Occurrences: 3

Context: ...length     strings)     """     pairs = set()     prev_char = word[0]     for char in word[1:]:         pairs...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `save_directory`

Occurrences: 5

Context: ...     return string      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...BPE_TOKEN_VOCAB))          return string      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...       f.write(json.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index ...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `split_tokens`

Occurrences: 3

Context: ...ext.lower()          text = text.split()          split_tokens = []         for token in text:             if to...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `token_index`

Occurrences: 3

Context: ...g="utf-8") as writer:             for bpe_tokens, token_index in sorted(self.bpe_ranks.items(), key=lambda kv: ...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...n import os from typing import Optional  from ....tokenization_utils import PreTrainedTokenizer from ....utils import ...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `tokenizer_config`

Occurrences: 1

Context: ...ile": "vocab.json",     "tokenizer_config_file": "tokenizer_config.json",     "merges_file": "merges.txt", }   BPE_T...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `tokenizer_config_file`

Occurrences: 1

Context: ...ES_NAMES = {     "vocab_file": "vocab.json",     "tokenizer_config_file": "tokenizer_config.json",     "merges_file": "me...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `typing`

Occurrences: 1

Context: ... for Speech2Text2."""  import json import os from typing import Optional  from ....tokenization_utils impo...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `unk_token`

Occurrences: 6

Context: ...):             The end of sentence token.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `vocab_file`

Occurrences: 9

Context: ...get_logger(__name__)   VOCAB_FILES_NAMES = {     "vocab_file": "vocab.json",     "tokenizer_config_file": "tok...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...sed along to [`PreTrainedTokenizer`]     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `vocab_handle`

Occurrences: 2

Context: ...       with open(vocab_file, encoding="utf-8") as vocab_handle:             self.encoder = json.load(vocab_handl...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       **kwargs,         )      @property     def vocab_size(self) -> int:         return len(self.decoder)   ...

[View in documentation](tokenization_speech_to_text_2.py_docs.md)

