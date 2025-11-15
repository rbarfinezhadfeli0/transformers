# Keywords: tokenization_fsmt.py

**File**: `src/transformers/models/fsmt/tokenization_fsmt.py`
**Keywords extracted**: 87

---

## Keyword Index

### `FSMTTokenizer`

Occurrences: 2

Context: ...ocab_file, # - tgt_vocab_file, # - langs,   class FSMTTokenizer(PreTrainedTokenizer):     """     Construct an FA...

[View in documentation](tokenization_fsmt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2019 The Open AI Team Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_fsmt.py_docs.md)

### `ImportError`

Occurrences: 4

Context: ...try:             import sacremoses         except ImportError:             raise ImportError(                 "...

[View in documentation](tokenization_fsmt.py_docs.md)

### `MosesDetokenizer`

Occurrences: 1

Context: ...okenizer:             moses_detokenizer = self.sm.MosesDetokenizer(lang=lang)             self.cache_moses_detokeniz...

[View in documentation](tokenization_fsmt.py_docs.md)

### `MosesPunctNormalizer`

Occurrences: 2

Context: ...lower_case = do_lower_case          # cache of sm.MosesPunctNormalizer instance         self.cache_moses_punct_normalize...

[View in documentation](tokenization_fsmt.py_docs.md)

### `MosesTokenizer`

Occurrences: 2

Context: ...moses_punct_normalizer = {}         # cache of sm.MosesTokenizer instance         self.cache_moses_tokenizer = {} ...

[View in documentation](tokenization_fsmt.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...s import re import unicodedata from typing import Optional  from ...tokenization_utils import PreTrainedToke...

[View in documentation](tokenization_fsmt.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...mport Optional  from ...tokenization_utils import PreTrainedTokenizer from ...utils import logging   logger = logging.g...

[View in documentation](tokenization_fsmt.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ....tgt_lang = langs         else:             raise ValueError(                 f"arg `langs` needs to be a list...

[View in documentation](tokenization_fsmt.py_docs.md)

### `__getstate__`

Occurrences: 1

Context: ..._vocab_file, tgt_vocab_file, merges_file      def __getstate__(self):         state = self.__dict__.copy()      ...

[View in documentation](tokenization_fsmt.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._names = ["input_ids", "attention_mask"]      def __init__(         self,         langs=None,         src_vo...

[View in documentation](tokenization_fsmt.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ... state["sm"] = None         return state      def __setstate__(self, d):         self.__dict__ = d          try:...

[View in documentation](tokenization_fsmt.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...token, self.encoder.get(self.unk_token))      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_fsmt.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...plit(" ")))          return split_tokens      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_fsmt.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ....cache[token] = word         return word      def _tokenize(self, text, lang="en", bypass_tokenizer=False):  ...

[View in documentation](tokenization_fsmt.py_docs.md)

### `added_tokens_decoder`

Occurrences: 1

Context: ...b(self):         return dict(self.decoder, **self.added_tokens_decoder)      def bpe(self, token):         word = tuple(...

[View in documentation](tokenization_fsmt.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...b(self):         return dict(self.encoder, **self.added_tokens_encoder)      def get_tgt_vocab(self):         return dic...

[View in documentation](tokenization_fsmt.py_docs.md)

### `aggressive_dash_splits`

Occurrences: 1

Context: ...moses_tokenizer[lang].tokenize(             text, aggressive_dash_splits=True, return_str=False, escape=True         )    ...

[View in documentation](tokenization_fsmt.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_fsmt.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         langs=...

[View in documentation](tokenization_fsmt.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...set to be this             token instead.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_fsmt.py_docs.md)

### `bpe_ranks`

Occurrences: 4

Context: ...ge.split()[:2]) for merge in merges]         self.bpe_ranks = dict(zip(merges, range(len(merges))))         s...

[View in documentation](tokenization_fsmt.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ..."w", encoding="utf-8") as writer:             for bpe_tokens, token_index in sorted(self.bpe_ranks.items(), ke...

[View in documentation](tokenization_fsmt.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...kens, self.tgt_lang)         return text      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_fsmt.py_docs.md)

### `bypass_tokenizer`

Occurrences: 3

Context: ...rn word      def _tokenize(self, text, lang="en", bypass_tokenizer=False):         """         Tokenize a string giv...

[View in documentation](tokenization_fsmt.py_docs.md)

### `cache_moses_detokenizer`

Occurrences: 4

Context: ...     self.cache_moses_tokenizer = {}         self.cache_moses_detokenizer = {}          if langs and len(langs) == 2:      ...

[View in documentation](tokenization_fsmt.py_docs.md)

### `cache_moses_punct_normalizer`

Occurrences: 4

Context: ... of sm.MosesPunctNormalizer instance         self.cache_moses_punct_normalizer = {}         # cache of sm.MosesTokenizer instanc...

[View in documentation](tokenization_fsmt.py_docs.md)

### `cache_moses_tokenizer`

Occurrences: 4

Context: ... cache of sm.MosesTokenizer instance         self.cache_moses_tokenizer = {}         self.cache_moses_detokenizer = {}   ...

[View in documentation](tokenization_fsmt.py_docs.md)

### `cls_token`

Occurrences: 1

Context: ...g of             sequence. The token used is the `cls_token`.              </Tip>          sep_token (`str`, ...

[View in documentation](tokenization_fsmt.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ... self.decoder.get(index, self.unk_token)      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_fsmt.py_docs.md)

### `do_lower_case`

Occurrences: 7

Context: ...:             File containing the merges.         do_lower_case (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_fsmt.py_docs.md)

### `ensure_ascii`

Occurrences: 2

Context: ...son.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          with open(tgt_vocab_file,...

[View in documentation](tokenization_fsmt.py_docs.md)

### `filename_prefix`

Occurrences: 7

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_fsmt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...r from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {     "src_vocab_f...

[View in documentation](tokenization_fsmt.py_docs.md)

### `get_pairs`

Occurrences: 3

Context: ...t.json",     "merges_file": "merges.txt", }   def get_pairs(word):     """     Return set of symbol pairs in ...

[View in documentation](tokenization_fsmt.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 2

Context: ...rn token_ids_0 + sep + token_ids_1 + sep      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_fsmt.py_docs.md)

### `get_src_vocab`

Occurrences: 2

Context: ...ocab(self) -> dict[str, int]:         return self.get_src_vocab()      # hack override     @property     def voca...

[View in documentation](tokenization_fsmt.py_docs.md)

### `get_tgt_vocab`

Occurrences: 1

Context: ...lf.encoder, **self.added_tokens_encoder)      def get_tgt_vocab(self):         return dict(self.decoder, **self.a...

[View in documentation](tokenization_fsmt.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ... **kwargs,         )      # hack override     def get_vocab(self) -> dict[str, int]:         return self.get_...

[View in documentation](tokenization_fsmt.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_fsmt.py_docs.md)

### `json`

Occurrences: 7

Context: ...nse. """Tokenization classes for FSMT."""  import json import os import re import unicodedata from typin...

[View in documentation](tokenization_fsmt.py_docs.md)

### `logging`

Occurrences: 2

Context: ...s import PreTrainedTokenizer from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_fsmt.py_docs.md)

### `merges_file`

Occurrences: 13

Context: ...on",     "tgt_vocab_file": "vocab-tgt.json",     "merges_file": "merges.txt", }   def get_pairs(word):     """ ...

[View in documentation](tokenization_fsmt.py_docs.md)

### `merges_handle`

Occurrences: 2

Context: ...      with open(merges_file, encoding="utf-8") as merges_handle:             merges = merges_handle.read().split(...

[View in documentation](tokenization_fsmt.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_fsmt.py_docs.md)

### `moses_detokenize`

Occurrences: 2

Context: ... return_str=False, escape=True         )      def moses_detokenize(self, tokens, lang):         if lang not in self....

[View in documentation](tokenization_fsmt.py_docs.md)

### `moses_detokenizer`

Occurrences: 2

Context: ... not in self.cache_moses_detokenizer:             moses_detokenizer = self.sm.MosesDetokenizer(lang=lang)            ...

[View in documentation](tokenization_fsmt.py_docs.md)

### `moses_pipeline`

Occurrences: 2

Context: ...ses_detokenizer[lang].detokenize(tokens)      def moses_pipeline(self, text, lang):         text = replace_unicode...

[View in documentation](tokenization_fsmt.py_docs.md)

### `moses_punct_norm`

Occurrences: 2

Context: ... int:         return self.src_vocab_size      def moses_punct_norm(self, text, lang):         if lang not in self.ca...

[View in documentation](tokenization_fsmt.py_docs.md)

### `moses_tokenize`

Occurrences: 2

Context: ...s_punct_normalizer[lang].normalize(text)      def moses_tokenize(self, text, lang):         if lang not in self.ca...

[View in documentation](tokenization_fsmt.py_docs.md)

### `moses_tokenizer`

Occurrences: 2

Context: ...ng not in self.cache_moses_tokenizer:             moses_tokenizer = self.sm.MosesTokenizer(lang=lang)             s...

[View in documentation](tokenization_fsmt.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_fsmt.py_docs.md)

### `new_word`

Occurrences: 8

Context: ...ak             first, second = bigram             new_word = []             i = 0             while i < len(...

[View in documentation](tokenization_fsmt.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ... of a sequence built with special tokens.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_fsmt.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_fsmt.py_docs.md)

### `prev_char`

Occurrences: 3

Context: ...length     strings)     """     pairs = set()     prev_char = word[0]     for char in word[1:]:         pairs...

[View in documentation](tokenization_fsmt.py_docs.md)

### `punct_normalizer`

Occurrences: 2

Context: ...in self.cache_moses_punct_normalizer:             punct_normalizer = self.sm.MosesPunctNormalizer(lang=lang)        ...

[View in documentation](tokenization_fsmt.py_docs.md)

### `remove_non_printing_char`

Occurrences: 2

Context: ...xt = text.replace("％", "%")     return text   def remove_non_printing_char(text):     """     Port of https://github.com/mos...

[View in documentation](tokenization_fsmt.py_docs.md)

### `replace_unicode_punct`

Occurrences: 2

Context: ...)         prev_char = char     return pairs   def replace_unicode_punct(text):     """     Port of https://github.com/mos...

[View in documentation](tokenization_fsmt.py_docs.md)

### `return_str`

Occurrences: 1

Context: ...e(             text, aggressive_dash_splits=True, return_str=False, escape=True         )      def moses_detok...

[View in documentation](tokenization_fsmt.py_docs.md)

### `sacremoses`

Occurrences: 11

Context: ... **kwargs,     ):         try:             import sacremoses         except ImportError:             raise Imp...

[View in documentation](tokenization_fsmt.py_docs.md)

### `save_directory`

Occurrences: 6

Context: ...oken_ids_0)) + [1]      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_fsmt.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...   return ([0] * len(token_ids_0)) + [1]      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_fsmt.py_docs.md)

### `sep_token`

Occurrences: 4

Context: ... is the `cls_token`.              </Tip>          sep_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_fsmt.py_docs.md)

### `sep_token_id`

Occurrences: 1

Context: ...e special tokens.         """         sep = [self.sep_token_id]          # no bos used in fairseq         if tok...

[View in documentation](tokenization_fsmt.py_docs.md)

### `set_special_tokens`

Occurrences: 1

Context: ... The arguments `special_tokens` and the function `set_special_tokens`, can be used to add additional symbols (like    ...

[View in documentation](tokenization_fsmt.py_docs.md)

### `sort_keys`

Occurrences: 2

Context: ...       f.write(json.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          with o...

[View in documentation](tokenization_fsmt.py_docs.md)

### `special_tokens`

Occurrences: 1

Context: ...Normalizing all inputs text.     - The arguments `special_tokens` and the function `set_special_tokens`, can be us...

[View in documentation](tokenization_fsmt.py_docs.md)

### `split_tokens`

Occurrences: 3

Context: ...t = self.moses_tokenize(text, lang=lang)          split_tokens = []         for token in text:             if to...

[View in documentation](tokenization_fsmt.py_docs.md)

### `src_lang`

Occurrences: 4

Context: ...   if langs and len(langs) == 2:             self.src_lang, self.tgt_lang = langs         else:             ...

[View in documentation](tokenization_fsmt.py_docs.md)

### `src_vocab_file`

Occurrences: 13

Context: ....get_logger(__name__)  VOCAB_FILES_NAMES = {     "src_vocab_file": "vocab-src.json",     "tgt_vocab_file": "vocab-...

[View in documentation](tokenization_fsmt.py_docs.md)

### `src_vocab_handle`

Occurrences: 2

Context: ...   with open(src_vocab_file, encoding="utf-8") as src_vocab_handle:             self.encoder = json.load(src_vocab_h...

[View in documentation](tokenization_fsmt.py_docs.md)

### `src_vocab_size`

Occurrences: 2

Context: ... def vocab_size(self) -> int:         return self.src_vocab_size      def moses_punct_norm(self, text, lang):     ...

[View in documentation](tokenization_fsmt.py_docs.md)

### `tgt_lang`

Occurrences: 2

Context: ... len(langs) == 2:             self.src_lang, self.tgt_lang = langs         else:             raise ValueErro...

[View in documentation](tokenization_fsmt.py_docs.md)

### `tgt_vocab`

Occurrences: 4

Context: ...ncoding="utf-8") as tgt_vocab_handle:             tgt_vocab = json.load(tgt_vocab_handle)             self.de...

[View in documentation](tokenization_fsmt.py_docs.md)

### `tgt_vocab_file`

Occurrences: 13

Context: ... = {     "src_vocab_file": "vocab-src.json",     "tgt_vocab_file": "vocab-tgt.json",     "merges_file": "merges.tx...

[View in documentation](tokenization_fsmt.py_docs.md)

### `tgt_vocab_handle`

Occurrences: 2

Context: ...   with open(tgt_vocab_file, encoding="utf-8") as tgt_vocab_handle:             tgt_vocab = json.load(tgt_vocab_hand...

[View in documentation](tokenization_fsmt.py_docs.md)

### `tgt_vocab_size`

Occurrences: 1

Context: ...  return len(self.encoder)      @property     def tgt_vocab_size(self):         return len(self.decoder)      def ...

[View in documentation](tokenization_fsmt.py_docs.md)

### `token_index`

Occurrences: 3

Context: ...g="utf-8") as writer:             for bpe_tokens, token_index in sorted(self.bpe_ranks.items(), key=lambda kv: ...

[View in documentation](tokenization_fsmt.py_docs.md)

### `tokenization_utils`

Occurrences: 2

Context: ... unicodedata from typing import Optional  from ...tokenization_utils import PreTrainedTokenizer from ...utils import l...

[View in documentation](tokenization_fsmt.py_docs.md)

### `typing`

Occurrences: 1

Context: ... json import os import re import unicodedata from typing import Optional  from ...tokenization_utils impor...

[View in documentation](tokenization_fsmt.py_docs.md)

### `unicodedata`

Occurrences: 2

Context: ... FSMT."""  import json import os import re import unicodedata from typing import Optional  from ...tokenization...

[View in documentation](tokenization_fsmt.py_docs.md)

### `unk_token`

Occurrences: 6

Context: ...t to lowercase the input when tokenizing.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_fsmt.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...ing sequences of different lengths.      """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_fsmt.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...ocab()      # hack override     @property     def vocab_size(self) -> int:         return self.src_vocab_size ...

[View in documentation](tokenization_fsmt.py_docs.md)

