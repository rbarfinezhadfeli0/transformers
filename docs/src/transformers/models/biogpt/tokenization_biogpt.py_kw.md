# Keywords: tokenization_biogpt.py

**File**: `src/transformers/models/biogpt/tokenization_biogpt.py`
**Keywords extracted**: 68

---

## Keyword Index

### `BioGptTokenizer`

Occurrences: 3

Context: ...        prev_char = char     return pairs   class BioGptTokenizer(PreTrainedTokenizer):     """     Construct an FA...

[View in documentation](tokenization_biogpt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Team and Microsoft Research AI4Science. All right...

[View in documentation](tokenization_biogpt.py_docs.md)

### `ImportError`

Occurrences: 4

Context: ...try:             import sacremoses         except ImportError:             raise ImportError(                 "...

[View in documentation](tokenization_biogpt.py_docs.md)

### `MosesDetokenizer`

Occurrences: 1

Context: ...okenizer:             moses_detokenizer = self.sm.MosesDetokenizer(lang=lang)             self.cache_moses_detokeniz...

[View in documentation](tokenization_biogpt.py_docs.md)

### `MosesTokenizer`

Occurrences: 2

Context: ...       self.sm = sacremoses         # cache of sm.MosesTokenizer instance         self.cache_moses_tokenizer = {} ...

[View in documentation](tokenization_biogpt.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...GPT."""  import json import os from typing import Optional  from ...tokenization_utils import PreTrainedToke...

[View in documentation](tokenization_biogpt.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...mport Optional  from ...tokenization_utils import PreTrainedTokenizer from ...utils import logging   logger = logging.g...

[View in documentation](tokenization_biogpt.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...  j = word.index(first, i)                 except ValueError:                     new_word.extend(word[i:])   ...

[View in documentation](tokenization_biogpt.py_docs.md)

### `__getstate__`

Occurrences: 1

Context: ...1          return vocab_file, merge_file      def __getstate__(self):         state = self.__dict__.copy()      ...

[View in documentation](tokenization_biogpt.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_file,         merges...

[View in documentation](tokenization_biogpt.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ... state["sm"] = None         return state      def __setstate__(self, d):         self.__dict__ = d          try:...

[View in documentation](tokenization_biogpt.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...token, self.encoder.get(self.unk_token))      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_biogpt.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...plit(" ")))          return split_tokens      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_biogpt.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ....cache[token] = word         return word      def _tokenize(self, text, bypass_tokenizer=False):         """R...

[View in documentation](tokenization_biogpt.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...b(self):         return dict(self.encoder, **self.added_tokens_encoder)      def moses_tokenize(self, text, lang):      ...

[View in documentation](tokenization_biogpt.py_docs.md)

### `aggressive_dash_splits`

Occurrences: 1

Context: ...moses_tokenizer[lang].tokenize(             text, aggressive_dash_splits=True, return_str=False, escape=True         )    ...

[View in documentation](tokenization_biogpt.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_biogpt.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_biogpt.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...set to be this             token instead.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_biogpt.py_docs.md)

### `bpe_ranks`

Occurrences: 4

Context: ...ge.split()[:2]) for merge in merges]         self.bpe_ranks = dict(zip(merges, range(len(merges))))         s...

[View in documentation](tokenization_biogpt.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ..."w", encoding="utf-8") as writer:             for bpe_tokens, token_index in sorted(self.bpe_ranks.items(), ke...

[View in documentation](tokenization_biogpt.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...e(tokens, self.lang)         return text      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_biogpt.py_docs.md)

### `bypass_tokenizer`

Occurrences: 2

Context: ...       return word      def _tokenize(self, text, bypass_tokenizer=False):         """Returns a tokenized string."""...

[View in documentation](tokenization_biogpt.py_docs.md)

### `cache_moses_detokenizer`

Occurrences: 4

Context: ...     self.cache_moses_tokenizer = {}         self.cache_moses_detokenizer = {}          """ Initialisation"""         with ...

[View in documentation](tokenization_biogpt.py_docs.md)

### `cache_moses_tokenizer`

Occurrences: 4

Context: ... cache of sm.MosesTokenizer instance         self.cache_moses_tokenizer = {}         self.cache_moses_detokenizer = {}   ...

[View in documentation](tokenization_biogpt.py_docs.md)

### `cls_token`

Occurrences: 1

Context: ...g of             sequence. The token used is the `cls_token`.              </Tip>          eos_token (`str`, ...

[View in documentation](tokenization_biogpt.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ... self.decoder.get(index, self.unk_token)      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_biogpt.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...son.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index = 0         with op...

[View in documentation](tokenization_biogpt.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ... is the `cls_token`.              </Tip>          eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_biogpt.py_docs.md)

### `filename_prefix`

Occurrences: 5

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_biogpt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...r from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {     "vocab_file"...

[View in documentation](tokenization_biogpt.py_docs.md)

### `get_pairs`

Occurrences: 3

Context: ...b.json",     "merges_file": "merges.txt", }   def get_pairs(word):     """     Return set of symbol pairs in ...

[View in documentation](tokenization_biogpt.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 2

Context: ...rn sep + token_ids_0 + sep + token_ids_1      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_biogpt.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...size"""         return len(self.encoder)      def get_vocab(self):         return dict(self.encoder, **self.a...

[View in documentation](tokenization_biogpt.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_biogpt.py_docs.md)

### `json`

Occurrences: 4

Context: ...e. """Tokenization classes for BioGPT."""  import json import os from typing import Optional  from ...to...

[View in documentation](tokenization_biogpt.py_docs.md)

### `logging`

Occurrences: 2

Context: ...s import PreTrainedTokenizer from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_biogpt.py_docs.md)

### `merge_file`

Occurrences: 4

Context: ...VOCAB_FILES_NAMES["vocab_file"]         )         merge_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_biogpt.py_docs.md)

### `merges_file`

Occurrences: 5

Context: ...ES_NAMES = {     "vocab_file": "vocab.json",     "merges_file": "merges.txt", }   def get_pairs(word):     """ ...

[View in documentation](tokenization_biogpt.py_docs.md)

### `merges_handle`

Occurrences: 2

Context: ...      with open(merges_file, encoding="utf-8") as merges_handle:             merges = merges_handle.read().split(...

[View in documentation](tokenization_biogpt.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_biogpt.py_docs.md)

### `moses_detokenize`

Occurrences: 2

Context: ... return_str=False, escape=True         )      def moses_detokenize(self, tokens, lang):         if lang not in self....

[View in documentation](tokenization_biogpt.py_docs.md)

### `moses_detokenizer`

Occurrences: 2

Context: ... not in self.cache_moses_detokenizer:             moses_detokenizer = self.sm.MosesDetokenizer(lang=lang)            ...

[View in documentation](tokenization_biogpt.py_docs.md)

### `moses_tokenize`

Occurrences: 2

Context: ...lf.encoder, **self.added_tokens_encoder)      def moses_tokenize(self, text, lang):         if lang not in self.ca...

[View in documentation](tokenization_biogpt.py_docs.md)

### `moses_tokenizer`

Occurrences: 2

Context: ...ng not in self.cache_moses_tokenizer:             moses_tokenizer = self.sm.MosesTokenizer(lang=lang)             s...

[View in documentation](tokenization_biogpt.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_biogpt.py_docs.md)

### `new_word`

Occurrences: 8

Context: ...ak             first, second = bigram             new_word = []             i = 0             while i < len(...

[View in documentation](tokenization_biogpt.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ... of a sequence built with special tokens.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_biogpt.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_biogpt.py_docs.md)

### `prev_char`

Occurrences: 3

Context: ...length     strings)     """     pairs = set()     prev_char = word[0]     for char in word[1:]:         pairs...

[View in documentation](tokenization_biogpt.py_docs.md)

### `return_str`

Occurrences: 1

Context: ...e(             text, aggressive_dash_splits=True, return_str=False, escape=True         )      def moses_detok...

[View in documentation](tokenization_biogpt.py_docs.md)

### `sacremoses`

Occurrences: 8

Context: ... **kwargs,     ):         try:             import sacremoses         except ImportError:             raise Imp...

[View in documentation](tokenization_biogpt.py_docs.md)

### `save_directory`

Occurrences: 5

Context: ... len(token_ids_0))      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_biogpt.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...   return [1] + ([0] * len(token_ids_0))      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_biogpt.py_docs.md)

### `sep_token`

Occurrences: 5

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          sep_token (`str`, ...

[View in documentation](tokenization_biogpt.py_docs.md)

### `sep_token_id`

Occurrences: 2

Context: ... if token_ids_1 is None:             return [self.sep_token_id] + token_ids_0         sep = [self.sep_token_id] ...

[View in documentation](tokenization_biogpt.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...       f.write(json.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index ...

[View in documentation](tokenization_biogpt.py_docs.md)

### `split_tokens`

Occurrences: 3

Context: ...t = self.moses_tokenize(text, self.lang)          split_tokens = []         for token in text:             if to...

[View in documentation](tokenization_biogpt.py_docs.md)

### `token_index`

Occurrences: 3

Context: ...g="utf-8") as writer:             for bpe_tokens, token_index in sorted(self.bpe_ranks.items(), key=lambda kv: ...

[View in documentation](tokenization_biogpt.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...on import os from typing import Optional  from ...tokenization_utils import PreTrainedTokenizer from ...utils import l...

[View in documentation](tokenization_biogpt.py_docs.md)

### `typing`

Occurrences: 1

Context: ...lasses for BioGPT."""  import json import os from typing import Optional  from ...tokenization_utils impor...

[View in documentation](tokenization_biogpt.py_docs.md)

### `unk_token`

Occurrences: 6

Context: ...es_file (`str`):             Merges file.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_biogpt.py_docs.md)

### `vocab_file`

Occurrences: 8

Context: ....get_logger(__name__)  VOCAB_FILES_NAMES = {     "vocab_file": "vocab.json",     "merges_file": "merges.txt", ...

[View in documentation](tokenization_biogpt.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...hing sequences of different lengths.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_biogpt.py_docs.md)

### `vocab_handle`

Occurrences: 2

Context: ...       with open(vocab_file, encoding="utf-8") as vocab_handle:             self.encoder = json.load(vocab_handl...

[View in documentation](tokenization_biogpt.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       **kwargs,         )      @property     def vocab_size(self):         """Returns vocab size"""         r...

[View in documentation](tokenization_biogpt.py_docs.md)

