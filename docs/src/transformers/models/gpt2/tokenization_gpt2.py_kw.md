# Keywords: tokenization_gpt2.py

**File**: `src/transformers/models/gpt2/tokenization_gpt2.py`
**Keywords extracted**: 66

---

## Keyword Index

### `AddedToken`

Occurrences: 5

Context: ...rt regex as re  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging...

[View in documentation](tokenization_gpt2.py_docs.md)

### `GPT2Tokenizer`

Occurrences: 4

Context: ...        prev_char = char     return pairs   class GPT2Tokenizer(PreTrainedTokenizer):     """     Construct a GPT...

[View in documentation](tokenization_gpt2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2018 The Open AI Team Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_gpt2.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...rom functools import lru_cache from typing import Optional  import regex as re  from ...tokenization_utils i...

[View in documentation](tokenization_gpt2.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...re  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging   logger = logging.g...

[View in documentation](tokenization_gpt2.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...  j = word.index(first, i)                 except ValueError:                     new_word.extend(word[i:])   ...

[View in documentation](tokenization_gpt2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_file,         merges...

[View in documentation](tokenization_gpt2.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...token, self.encoder.get(self.unk_token))      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_gpt2.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...n).split(" "))         return bpe_tokens      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_gpt2.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...ids_0)) + [1] + ([0] * len(token_ids_1))      def _tokenize(self, text):         """Tokenize a string."""    ...

[View in documentation](tokenization_gpt2.py_docs.md)

### `add_bos_token`

Occurrences: 8

Context: ...ginning of words by the preceding space).         add_bos_token (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_gpt2.py_docs.md)

### `add_prefix_space`

Occurrences: 11

Context: ...     You can get around that behavior by passing `add_prefix_space=True` when instantiating this tokenizer or when y...

[View in documentation](tokenization_gpt2.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...b(self):         return dict(self.encoder, **self.added_tokens_encoder)      def bpe(self, token):         if token in s...

[View in documentation](tokenization_gpt2.py_docs.md)

### `already_has_special_tokens`

Occurrences: 5

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_gpt2.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_gpt2.py_docs.md)

### `bos_token`

Occurrences: 8

Context: ...set to be this             token instead.         bos_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_gpt2.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ....add_bos_token:             bos_token_ids = [self.bos_token_id]         else:             bos_token_ids = []    ...

[View in documentation](tokenization_gpt2.py_docs.md)

### `bos_token_ids`

Occurrences: 4

Context: ...None):         if self.add_bos_token:             bos_token_ids = [self.bos_token_id]         else:             b...

[View in documentation](tokenization_gpt2.py_docs.md)

### `bpe_merges`

Occurrences: 5

Context: ..., encoding="utf-8") as merges_handle:             bpe_merges = merges_handle.read().split("\n")[1:-1]         ...

[View in documentation](tokenization_gpt2.py_docs.md)

### `bpe_ranks`

Occurrences: 4

Context: ...ge.split()) for merge in bpe_merges]         self.bpe_ranks = dict(zip(bpe_merges, range(len(bpe_merges))))  ...

[View in documentation](tokenization_gpt2.py_docs.md)

### `bpe_token`

Occurrences: 2

Context: ...spaces in our case)             bpe_tokens.extend(bpe_token for bpe_token in self.bpe(token).split(" "))     ...

[View in documentation](tokenization_gpt2.py_docs.md)

### `bpe_tokens`

Occurrences: 5

Context: ..., text):         """Tokenize a string."""         bpe_tokens = []         for token in re.findall(self.pat, te...

[View in documentation](tokenization_gpt2.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ....cache[token] = word         return word      def build_inputs_with_special_tokens(self, token_ids_0, token_ids_1=None):         if ...

[View in documentation](tokenization_gpt2.py_docs.md)

### `byte_decoder`

Occurrences: 2

Context: ...lf.byte_encoder = bytes_to_unicode()         self.byte_decoder = {v: k for k, v in self.byte_encoder.items()}   ...

[View in documentation](tokenization_gpt2.py_docs.md)

### `byte_encoder`

Occurrences: 3

Context: ...  # how to handle errors in decoding         self.byte_encoder = bytes_to_unicode()         self.byte_decoder = ...

[View in documentation](tokenization_gpt2.py_docs.md)

### `bytes_to_unicode`

Occurrences: 2

Context: ...  "merges_file": "merges.txt", }   @lru_cache def bytes_to_unicode():     """     Returns list of utf-8 byte and a m...

[View in documentation](tokenization_gpt2.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ..."         return self.decoder.get(index)      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_gpt2.py_docs.md)

### `encode_plus`

Occurrences: 1

Context: ...okens using the tokenizer `prepare_for_model` or `encode_plus` methods.          Args:             token_ids_0 ...

[View in documentation](tokenization_gpt2.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...son.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index = 0         with op...

[View in documentation](tokenization_gpt2.py_docs.md)

### `eos_token`

Occurrences: 8

Context: ...         The beginning of sequence token.         eos_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_gpt2.py_docs.md)

### `filename_prefix`

Occurrences: 5

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_gpt2.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ... GPT2Tokenizer      >>> tokenizer = GPT2Tokenizer.from_pretrained("openai-community/gpt2")     >>> tokenizer("Hello...

[View in documentation](tokenization_gpt2.py_docs.md)

### `functools`

Occurrences: 1

Context: ...es for OpenAI GPT."""  import json import os from functools import lru_cache from typing import Optional  imp...

[View in documentation](tokenization_gpt2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...r from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {     "vocab_file"...

[View in documentation](tokenization_gpt2.py_docs.md)

### `get_pairs`

Occurrences: 3

Context: ...) for n in cs]     return dict(zip(bs, cs))   def get_pairs(word):     """     Return set of symbol pairs in ...

[View in documentation](tokenization_gpt2.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 3

Context: ...urn output + bos_token_ids + token_ids_1      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_gpt2.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...(self):         return len(self.encoder)      def get_vocab(self):         return dict(self.encoder, **self.a...

[View in documentation](tokenization_gpt2.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...ommunity/gpt2")     >>> tokenizer("Hello world")["input_ids"]     [15496, 995]      >>> tokenizer(" Hello wor...

[View in documentation](tokenization_gpt2.py_docs.md)

### `is_split_into_words`

Occurrences: 3

Context: ...e in performance.      <Tip>      When used with `is_split_into_words=True`, this tokenizer will add a space before eac...

[View in documentation](tokenization_gpt2.py_docs.md)

### `json`

Occurrences: 4

Context: ...""Tokenization classes for OpenAI GPT."""  import json import os from functools import lru_cache from ty...

[View in documentation](tokenization_gpt2.py_docs.md)

### `logging`

Occurrences: 2

Context: ...edToken, PreTrainedTokenizer from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_gpt2.py_docs.md)

### `lru_cache`

Occurrences: 2

Context: ...."""  import json import os from functools import lru_cache from typing import Optional  import regex as re  ...

[View in documentation](tokenization_gpt2.py_docs.md)

### `merge_file`

Occurrences: 4

Context: ...VOCAB_FILES_NAMES["vocab_file"]         )         merge_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_gpt2.py_docs.md)

### `merges_file`

Occurrences: 5

Context: ...ES_NAMES = {     "vocab_file": "vocab.json",     "merges_file": "merges.txt", }   @lru_cache def bytes_to_unico...

[View in documentation](tokenization_gpt2.py_docs.md)

### `merges_handle`

Occurrences: 2

Context: ...      with open(merges_file, encoding="utf-8") as merges_handle:             bpe_merges = merges_handle.read().sp...

[View in documentation](tokenization_gpt2.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_gpt2.py_docs.md)

### `new_word`

Occurrences: 8

Context: ...ak             first, second = bigram             new_word = []             i = 0             while i < len(...

[View in documentation](tokenization_gpt2.py_docs.md)

### `pad_token`

Occurrences: 8

Context: ...):             The end of sequence token.         pad_token (`str`, *optional*):             The token used f...

[View in documentation](tokenization_gpt2.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` or `encode_plus` methods.          Args:        ...

[View in documentation](tokenization_gpt2.py_docs.md)

### `prepare_for_tokenization`

Occurrences: 1

Context: ...1          return vocab_file, merge_file      def prepare_for_tokenization(self, text, is_split_into_words=False, **kwargs):...

[View in documentation](tokenization_gpt2.py_docs.md)

### `prev_char`

Occurrences: 3

Context: ...le-length strings).     """     pairs = set()     prev_char = word[0]     for char in word[1:]:         pairs...

[View in documentation](tokenization_gpt2.py_docs.md)

### `regex`

Occurrences: 1

Context: ...ort lru_cache from typing import Optional  import regex as re  from ...tokenization_utils import AddedTok...

[View in documentation](tokenization_gpt2.py_docs.md)

### `save_directory`

Occurrences: 5

Context: ...       return text      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_gpt2.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ... errors=self.errors)         return text      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_gpt2.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...       f.write(json.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index ...

[View in documentation](tokenization_gpt2.py_docs.md)

### `token_index`

Occurrences: 3

Context: ...te("#version: 0.2\n")             for bpe_tokens, token_index in sorted(self.bpe_ranks.items(), key=lambda kv: ...

[View in documentation](tokenization_gpt2.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...ping import Optional  import regex as re  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...ut...

[View in documentation](tokenization_gpt2.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ithout space) or not:      ```python     >>> from transformers import GPT2Tokenizer      >>> tokenizer = GPT2Tok...

[View in documentation](tokenization_gpt2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...on import os from functools import lru_cache from typing import Optional  import regex as re  from ...toke...

[View in documentation](tokenization_gpt2.py_docs.md)

### `unk_token`

Occurrences: 9

Context: ....html#bytes.decode) for more information.         unk_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_gpt2.py_docs.md)

### `vocab_file`

Occurrences: 8

Context: ....get_logger(__name__)  VOCAB_FILES_NAMES = {     "vocab_file": "vocab.json",     "merges_file": "merges.txt", ...

[View in documentation](tokenization_gpt2.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...        word just as any other word.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_gpt2.py_docs.md)

### `vocab_handle`

Occurrences: 2

Context: ...       with open(vocab_file, encoding="utf-8") as vocab_handle:             self.encoder = json.load(vocab_handl...

[View in documentation](tokenization_gpt2.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       **kwargs,         )      @property     def vocab_size(self):         return len(self.encoder)      def ...

[View in documentation](tokenization_gpt2.py_docs.md)

