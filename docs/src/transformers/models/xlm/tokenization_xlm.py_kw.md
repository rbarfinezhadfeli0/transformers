# Keywords: tokenization_xlm.py

**File**: `src/transformers/models/xlm/tokenization_xlm.py`
**Keywords extracted**: 89

---

## Keyword Index

### `AttributeError`

Occurrences: 3

Context: .../model.bin"                 )             except (AttributeError, ImportError):                 logger.error(     ...

[View in documentation](tokenization_xlm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2019 The Open AI Team Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_xlm.py_docs.md)

### `ImportError`

Occurrences: 7

Context: ...try:             import sacremoses         except ImportError:             raise ImportError(                 "...

[View in documentation](tokenization_xlm.py_docs.md)

### `KyTea`

Occurrences: 3

Context: ...cific tokenization for Chinese (Jieba), Japanese (KyTea) and Thai (PyThaiNLP).     - Optionally lowercase...

[View in documentation](tokenization_xlm.py_docs.md)

### `MosesPunctNormalizer`

Occurrences: 2

Context: ...      self.sm = sacremoses          # cache of sm.MosesPunctNormalizer instance         self.cache_moses_punct_normalize...

[View in documentation](tokenization_xlm.py_docs.md)

### `MosesTokenizer`

Occurrences: 2

Context: ...moses_punct_normalizer = {}         # cache of sm.MosesTokenizer instance         self.cache_moses_tokenizer = {} ...

[View in documentation](tokenization_xlm.py_docs.md)

### `Mykytea`

Occurrences: 5

Context: ... is None:             try:                 import Mykytea                  self.ja_word_tokenizer = Mykytea...

[View in documentation](tokenization_xlm.py_docs.md)

### `Optional`

Occurrences: 6

Context: ... import sys import unicodedata from typing import Optional  from ...tokenization_utils import PreTrainedToke...

[View in documentation](tokenization_xlm.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...mport Optional  from ...tokenization_utils import PreTrainedTokenizer from ...utils import logging   logger = logging.g...

[View in documentation](tokenization_xlm.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...  j = word.index(first, i)                 except ValueError:                     new_word.extend(word[i:])   ...

[View in documentation](tokenization_xlm.py_docs.md)

### `XLMTokenizer`

Occurrences: 4

Context: ...").replace("\u00ee", "i")     return text   class XLMTokenizer(PreTrainedTokenizer):     """     Construct an XL...

[View in documentation](tokenization_xlm.py_docs.md)

### `__getstate__`

Occurrences: 1

Context: ...1          return vocab_file, merge_file      def __getstate__(self):         state = self.__dict__.copy()      ...

[View in documentation](tokenization_xlm.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   vocab_files_names = VOCAB_FILES_NAMES      def __init__(         self,         vocab_file,         merges...

[View in documentation](tokenization_xlm.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ... state["sm"] = None         return state      def __setstate__(self, d):         self.__dict__ = d          try:...

[View in documentation](tokenization_xlm.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...token, self.encoder.get(self.unk_token))      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_xlm.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...plit(" ")))          return split_tokens      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_xlm.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ....cache[token] = word         return word      def _tokenize(self, text, lang="en", bypass_tokenizer=False):  ...

[View in documentation](tokenization_xlm.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...b(self):         return dict(self.encoder, **self.added_tokens_encoder)      def bpe(self, token):         word = tuple(...

[View in documentation](tokenization_xlm.py_docs.md)

### `additional_special_tokens`

Occurrences: 4

Context: ...oken which the model will try to predict.         additional_special_tokens (`List[str]`, *optional*, defaults to `['<special...

[View in documentation](tokenization_xlm.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_xlm.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...set to be this             token instead.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_xlm.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ... special tokens.          """         bos = [self.bos_token_id]         sep = [self.sep_token_id]          if to...

[View in documentation](tokenization_xlm.py_docs.md)

### `bpe_ranks`

Occurrences: 4

Context: ...ge.split()[:2]) for merge in merges]         self.bpe_ranks = dict(zip(merges, range(len(merges))))         s...

[View in documentation](tokenization_xlm.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ..."w", encoding="utf-8") as writer:             for bpe_tokens, token_index in sorted(self.bpe_ranks.items(), ke...

[View in documentation](tokenization_xlm.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ..., " ").strip()         return out_string      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_xlm.py_docs.md)

### `bypass_tokenizer`

Occurrences: 5

Context: ...rn word      def _tokenize(self, text, lang="en", bypass_tokenizer=False):         """         Tokenize a string giv...

[View in documentation](tokenization_xlm.py_docs.md)

### `cache_moses_punct_normalizer`

Occurrences: 4

Context: ... of sm.MosesPunctNormalizer instance         self.cache_moses_punct_normalizer = {}         # cache of sm.MosesTokenizer instanc...

[View in documentation](tokenization_xlm.py_docs.md)

### `cache_moses_tokenizer`

Occurrences: 4

Context: ... cache of sm.MosesTokenizer instance         self.cache_moses_tokenizer = {}         self.lang_with_custom_tokenizer = {"...

[View in documentation](tokenization_xlm.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ...g of             sequence. The token used is the `cls_token`.              </Tip>          sep_token (`str`, ...

[View in documentation](tokenization_xlm.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ... self.decoder.get(index, self.unk_token)      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_xlm.py_docs.md)

### `do_lower_case`

Occurrences: 1

Context: ...       **kwargs,         )      @property     def do_lower_case(self):         return self.do_lowercase_and_remov...

[View in documentation](tokenization_xlm.py_docs.md)

### `do_lowercase_and_remove_accent`

Occurrences: 8

Context: ...language IDs to their string identifiers.         do_lowercase_and_remove_accent (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_xlm.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...son.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index = 0         with op...

[View in documentation](tokenization_xlm.py_docs.md)

### `filename_prefix`

Occurrences: 5

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_xlm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...r from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {     "vocab_file"...

[View in documentation](tokenization_xlm.py_docs.md)

### `get_pairs`

Occurrences: 3

Context: ...b.json",     "merges_file": "merges.txt", }   def get_pairs(word):     """     Return set of symbol pairs in ...

[View in documentation](tokenization_xlm.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 2

Context: ... + token_ids_0 + sep + token_ids_1 + sep      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_xlm.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...(self):         return len(self.encoder)      def get_vocab(self):         return dict(self.encoder, **self.a...

[View in documentation](tokenization_xlm.py_docs.md)

### `ja_tokenize`

Occurrences: 2

Context: ..._printing_char(text)         return text      def ja_tokenize(self, text):         if self.ja_word_tokenizer is...

[View in documentation](tokenization_xlm.py_docs.md)

### `ja_word_tokenizer`

Occurrences: 4

Context: ...assert len(lang2id) == len(id2lang)          self.ja_word_tokenizer = None         self.zh_word_tokenizer = None     ...

[View in documentation](tokenization_xlm.py_docs.md)

### `json`

Occurrences: 4

Context: ...ense. """Tokenization classes for XLM."""  import json import os import re import sys import unicodedata...

[View in documentation](tokenization_xlm.py_docs.md)

### `lang_with_custom_tokenizer`

Occurrences: 2

Context: ...     self.cache_moses_tokenizer = {}         self.lang_with_custom_tokenizer = {"zh", "th", "ja"}         # True for current s...

[View in documentation](tokenization_xlm.py_docs.md)

### `logging`

Occurrences: 2

Context: ...s import PreTrainedTokenizer from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_xlm.py_docs.md)

### `lowercase_and_remove_accent`

Occurrences: 3

Context: ...)         prev_char = char     return pairs   def lowercase_and_remove_accent(text):     """     Lowercase and strips accents f...

[View in documentation](tokenization_xlm.py_docs.md)

### `mask_token`

Occurrences: 4

Context: ... sequence when built with special tokens.         mask_token (`str`, *optional*, defaults to `"<special1>"`): ...

[View in documentation](tokenization_xlm.py_docs.md)

### `merge_file`

Occurrences: 4

Context: ...VOCAB_FILES_NAMES["vocab_file"]         )         merge_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_xlm.py_docs.md)

### `merges_file`

Occurrences: 5

Context: ...ES_NAMES = {     "vocab_file": "vocab.json",     "merges_file": "merges.txt", }   def get_pairs(word):     """ ...

[View in documentation](tokenization_xlm.py_docs.md)

### `merges_handle`

Occurrences: 2

Context: ...      with open(merges_file, encoding="utf-8") as merges_handle:             merges = merges_handle.read().split(...

[View in documentation](tokenization_xlm.py_docs.md)

### `moses_pipeline`

Occurrences: 5

Context: ...ze(text, return_str=False, escape=False)      def moses_pipeline(self, text, lang):         text = replace_unicode...

[View in documentation](tokenization_xlm.py_docs.md)

### `moses_punct_norm`

Occurrences: 2

Context: ...turn self.do_lowercase_and_remove_accent      def moses_punct_norm(self, text, lang):         if lang not in self.ca...

[View in documentation](tokenization_xlm.py_docs.md)

### `moses_tokenize`

Occurrences: 2

Context: ... return punct_normalizer.normalize(text)      def moses_tokenize(self, text, lang):         if lang not in self.ca...

[View in documentation](tokenization_xlm.py_docs.md)

### `moses_tokenizer`

Occurrences: 4

Context: ...ng not in self.cache_moses_tokenizer:             moses_tokenizer = self.sm.MosesTokenizer(lang=lang)             s...

[View in documentation](tokenization_xlm.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_xlm.py_docs.md)

### `new_word`

Occurrences: 8

Context: ...ak             first, second = bigram             new_word = []             i = 0             while i < len(...

[View in documentation](tokenization_xlm.py_docs.md)

### `out_string`

Occurrences: 2

Context: ...of tokens (string) in a single string."""         out_string = "".join(tokens).replace("</w>", " ").strip()   ...

[View in documentation](tokenization_xlm.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ... of a sequence built with special tokens.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_xlm.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_xlm.py_docs.md)

### `prev_char`

Occurrences: 3

Context: ...length     strings)     """     pairs = set()     prev_char = word[0]     for char in word[1:]:         pairs...

[View in documentation](tokenization_xlm.py_docs.md)

### `punct_normalizer`

Occurrences: 4

Context: ...in self.cache_moses_punct_normalizer:             punct_normalizer = self.sm.MosesPunctNormalizer(lang=lang)        ...

[View in documentation](tokenization_xlm.py_docs.md)

### `pythainlp.tokenize`

Occurrences: 1

Context: ...nlp" not in sys.modules:                     from pythainlp.tokenize import word_tokenize as th_word_tokenize         ...

[View in documentation](tokenization_xlm.py_docs.md)

### `remove_non_printing_char`

Occurrences: 2

Context: ...xt = text.replace("％", "%")     return text   def remove_non_printing_char(text):     """     Port of https://github.com/mos...

[View in documentation](tokenization_xlm.py_docs.md)

### `replace_unicode_punct`

Occurrences: 2

Context: ...  return "".join(output).lower().split(" ")   def replace_unicode_punct(text):     """     Port of https://github.com/mos...

[View in documentation](tokenization_xlm.py_docs.md)

### `return_str`

Occurrences: 1

Context: ...ng]         return moses_tokenizer.tokenize(text, return_str=False, escape=False)      def moses_pipeline(self...

[View in documentation](tokenization_xlm.py_docs.md)

### `rjieba`

Occurrences: 11

Context: ...&& make install pip install kytea              - [rjieba](https://github.com/messense/rjieba-py): Chinese ...

[View in documentation](tokenization_xlm.py_docs.md)

### `romanian_preprocessing`

Occurrences: 2

Context: ...put.append(char)     return "".join(output)   def romanian_preprocessing(text):     """Sennrich's WMT16 scripts for Romani...

[View in documentation](tokenization_xlm.py_docs.md)

### `sacremoses`

Occurrences: 11

Context: ... **kwargs,     ):         try:             import sacremoses         except ImportError:             raise Imp...

[View in documentation](tokenization_xlm.py_docs.md)

### `save_directory`

Occurrences: 5

Context: ...oken_ids_0)) + [1]      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_xlm.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...urn [1] + ([0] * len(token_ids_0)) + [1]      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_xlm.py_docs.md)

### `sep_token`

Occurrences: 4

Context: ... is the `cls_token`.              </Tip>          sep_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_xlm.py_docs.md)

### `sep_token_id`

Occurrences: 1

Context: ...    bos = [self.bos_token_id]         sep = [self.sep_token_id]          if token_ids_1 is None:             ret...

[View in documentation](tokenization_xlm.py_docs.md)

### `set_special_tokens`

Occurrences: 1

Context: ... The arguments `special_tokens` and the function `set_special_tokens`, can be used to add additional symbols (like    ...

[View in documentation](tokenization_xlm.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...       f.write(json.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index ...

[View in documentation](tokenization_xlm.py_docs.md)

### `special_tokens`

Occurrences: 1

Context: ... normalizes all inputs text.     - The arguments `special_tokens` and the function `set_special_tokens`, can be us...

[View in documentation](tokenization_xlm.py_docs.md)

### `split_tokens`

Occurrences: 3

Context: ...text = lowercase_and_remove_accent(text)          split_tokens = []         for token in text:             if to...

[View in documentation](tokenization_xlm.py_docs.md)

### `stanford_segmenter`

Occurrences: 1

Context: ...ip). However, the wrapper         (`nltk.tokenize.stanford_segmenter`) is slow due to JVM overhead, and it will be dep...

[View in documentation](tokenization_xlm.py_docs.md)

### `th_word_tokenize`

Occurrences: 3

Context: ...  from pythainlp.tokenize import word_tokenize as th_word_tokenize                 else:                     th_word...

[View in documentation](tokenization_xlm.py_docs.md)

### `token_index`

Occurrences: 3

Context: ...g="utf-8") as writer:             for bpe_tokens, token_index in sorted(self.bpe_ranks.items(), key=lambda kv: ...

[View in documentation](tokenization_xlm.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ... unicodedata from typing import Optional  from ...tokenization_utils import PreTrainedTokenizer from ...utils import l...

[View in documentation](tokenization_xlm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t os import re import sys import unicodedata from typing import Optional  from ...tokenization_utils impor...

[View in documentation](tokenization_xlm.py_docs.md)

### `unicodedata`

Occurrences: 4

Context: ...import json import os import re import sys import unicodedata from typing import Optional  from ...tokenization...

[View in documentation](tokenization_xlm.py_docs.md)

### `unk_token`

Occurrences: 6

Context: ...es_file (`str`):             Merges file.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_xlm.py_docs.md)

### `vocab_file`

Occurrences: 8

Context: ....get_logger(__name__)  VOCAB_FILES_NAMES = {     "vocab_file": "vocab.json",     "merges_file": "merges.txt", ...

[View in documentation](tokenization_xlm.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ... and remove accents when tokenizing.     """      vocab_files_names = VOCAB_FILES_NAMES      def __init__(         se...

[View in documentation](tokenization_xlm.py_docs.md)

### `vocab_handle`

Occurrences: 2

Context: ...       with open(vocab_file, encoding="utf-8") as vocab_handle:             self.encoder = json.load(vocab_handl...

[View in documentation](tokenization_xlm.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...ord_tokenizer.getWS(text))      @property     def vocab_size(self):         return len(self.encoder)      def ...

[View in documentation](tokenization_xlm.py_docs.md)

### `word_tokenize`

Occurrences: 2

Context: ...                   from pythainlp.tokenize import word_tokenize as th_word_tokenize                 else:        ...

[View in documentation](tokenization_xlm.py_docs.md)

### `zh_word_tokenizer`

Occurrences: 1

Context: ...       self.ja_word_tokenizer = None         self.zh_word_tokenizer = None          with open(vocab_file, encoding="u...

[View in documentation](tokenization_xlm.py_docs.md)

