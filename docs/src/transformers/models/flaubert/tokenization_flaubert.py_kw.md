# Keywords: tokenization_flaubert.py

**File**: `src/transformers/models/flaubert/tokenization_flaubert.py`
**Keywords extracted**: 107

---

## Keyword Index

### `AttributeError`

Occurrences: 1

Context: .../model.bin"                 )             except (AttributeError, ImportError):                 logger.error(     ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `FlaubertTokenizer`

Occurrences: 4

Context: ...t.append(char)     return "".join(output)   class FlaubertTokenizer(PreTrainedTokenizer):     """     Construct a Fla...

[View in documentation](tokenization_flaubert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...opyright 2019-present CNRS, Facebook Inc. and the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_flaubert.py_docs.md)

### `ImportError`

Occurrences: 5

Context: ...try:             import sacremoses         except ImportError:             raise ImportError(                 "...

[View in documentation](tokenization_flaubert.py_docs.md)

### `KyTea`

Occurrences: 1

Context: ...error(                     "Make sure you install KyTea (https://github.com/neubig/kytea) and it's python...

[View in documentation](tokenization_flaubert.py_docs.md)

### `MosesPunctNormalizer`

Occurrences: 2

Context: ...      self.sm = sacremoses          # cache of sm.MosesPunctNormalizer instance         self.cache_moses_punct_normalize...

[View in documentation](tokenization_flaubert.py_docs.md)

### `MosesTokenizer`

Occurrences: 2

Context: ...moses_punct_normalizer = {}         # cache of sm.MosesTokenizer instance         self.cache_moses_tokenizer = {} ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `Mykytea`

Occurrences: 4

Context: ... is None:             try:                 import Mykytea                  self.ja_word_tokenizer = Mykytea...

[View in documentation](tokenization_flaubert.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...s import re import unicodedata from typing import Optional  from ...tokenization_utils import PreTrainedToke...

[View in documentation](tokenization_flaubert.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...mport Optional  from ...tokenization_utils import PreTrainedTokenizer from ...utils import logging   logger = logging.g...

[View in documentation](tokenization_flaubert.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...         return s         else:             raise TypeError(f"not expecting type '{type(s)}'")      return en...

[View in documentation](tokenization_flaubert.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...  j = word.index(first, i)                 except ValueError:                     new_word.extend(word[i:])   ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `__getstate__`

Occurrences: 2

Context: ...sformers.models.xlm.tokenization_xlm.XLMTokenizer.__getstate__     def __getstate__(self):         state = self....

[View in documentation](tokenization_flaubert.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   vocab_files_names = VOCAB_FILES_NAMES      def __init__(         self,         vocab_file,         merges...

[View in documentation](tokenization_flaubert.py_docs.md)

### `__setstate__`

Occurrences: 2

Context: ...sformers.models.xlm.tokenization_xlm.XLMTokenizer.__setstate__     def __setstate__(self, d):         self.__dic...

[View in documentation](tokenization_flaubert.py_docs.md)

### `_convert_id_to_token`

Occurrences: 2

Context: ...sformers.models.xlm.tokenization_xlm.XLMTokenizer._convert_id_to_token     def _convert_id_to_token(self, index):       ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `_convert_token_to_id`

Occurrences: 2

Context: ...sformers.models.xlm.tokenization_xlm.XLMTokenizer._convert_token_to_id     def _convert_token_to_id(self, token):       ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...text = text.lower()          return text      def _tokenize(self, text, bypass_tokenizer=False):         """ ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...b(self):         return dict(self.encoder, **self.added_tokens_encoder)      # Copied from transformers.models.xlm.token...

[View in documentation](tokenization_flaubert.py_docs.md)

### `additional_special_tokens`

Occurrences: 4

Context: ...oken which the model will try to predict.         additional_special_tokens (`List[str]`, *optional*, defaults to `['<special...

[View in documentation](tokenization_flaubert.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...set to be this             token instead.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ... special tokens.          """         bos = [self.bos_token_id]         sep = [self.sep_token_id]          if to...

[View in documentation](tokenization_flaubert.py_docs.md)

### `bpe_ranks`

Occurrences: 4

Context: ...ge.split()[:2]) for merge in merges]         self.bpe_ranks = dict(zip(merges, range(len(merges))))         s...

[View in documentation](tokenization_flaubert.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ..."w", encoding="utf-8") as writer:             for bpe_tokens, token_index in sorted(self.bpe_ranks.items(), ke...

[View in documentation](tokenization_flaubert.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...sformers.models.xlm.tokenization_xlm.XLMTokenizer.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(        ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `bypass_tokenizer`

Occurrences: 3

Context: ...       return text      def _tokenize(self, text, bypass_tokenizer=False):         """         Tokenize a string giv...

[View in documentation](tokenization_flaubert.py_docs.md)

### `cache_moses_punct_normalizer`

Occurrences: 4

Context: ... of sm.MosesPunctNormalizer instance         self.cache_moses_punct_normalizer = {}         # cache of sm.MosesTokenizer instanc...

[View in documentation](tokenization_flaubert.py_docs.md)

### `cache_moses_tokenizer`

Occurrences: 4

Context: ... cache of sm.MosesTokenizer instance         self.cache_moses_tokenizer = {}         self.lang_with_custom_tokenizer = {"...

[View in documentation](tokenization_flaubert.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ...g of             sequence. The token used is the `cls_token`.              </Tip>          sep_token (`str`, ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `convert_to_unicode`

Occurrences: 2

Context: ...b.json",     "merges_file": "merges.txt", }   def convert_to_unicode(text):     """     Converts `text` to Unicode (if...

[View in documentation](tokenization_flaubert.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 2

Context: ...sformers.models.xlm.tokenization_xlm.XLMTokenizer.convert_tokens_to_string     def convert_tokens_to_string(self, tokens):  ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `do_lower_case`

Occurrences: 2

Context: ...sformers.models.xlm.tokenization_xlm.XLMTokenizer.do_lower_case     def do_lower_case(self):         return self....

[View in documentation](tokenization_flaubert.py_docs.md)

### `do_lowercase`

Occurrences: 8

Context: ...classify__") to a vocabulary.     - The argument `do_lowercase` controls lower casing (automatically set for pre...

[View in documentation](tokenization_flaubert.py_docs.md)

### `do_lowercase_and_remove_accent`

Occurrences: 6

Context: ...   id2lang=None,         **kwargs,     ):         do_lowercase_and_remove_accent = kwargs.pop("do_lowercase_and_remove_accent", No...

[View in documentation](tokenization_flaubert.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...son.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index = 0         with op...

[View in documentation](tokenization_flaubert.py_docs.md)

### `ensure_text`

Occurrences: 2

Context: ... already), assuming UTF-8 input.     """      def ensure_text(s, encoding="utf-8", errors="strict"):         if...

[View in documentation](tokenization_flaubert.py_docs.md)

### `filename_prefix`

Occurrences: 5

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...r from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {     "vocab_file"...

[View in documentation](tokenization_flaubert.py_docs.md)

### `get_pairs`

Occurrences: 4

Context: ...ied from transformers.models.xlm.tokenization_xlm.get_pairs def get_pairs(word):     """     Return set of sy...

[View in documentation](tokenization_flaubert.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 3

Context: ...sformers.models.xlm.tokenization_xlm.XLMTokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_flaubert.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...sformers.models.xlm.tokenization_xlm.XLMTokenizer.get_vocab     def get_vocab(self):         return dict(self...

[View in documentation](tokenization_flaubert.py_docs.md)

### `ja_tokenize`

Occurrences: 2

Context: ...sformers.models.xlm.tokenization_xlm.XLMTokenizer.ja_tokenize     def ja_tokenize(self, text):         if self....

[View in documentation](tokenization_flaubert.py_docs.md)

### `ja_word_tokenizer`

Occurrences: 4

Context: ...assert len(lang2id) == len(id2lang)          self.ja_word_tokenizer = None         self.zh_word_tokenizer = None     ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `json`

Occurrences: 4

Context: ... """Tokenization classes for Flaubert."""  import json import os import re import unicodedata from typin...

[View in documentation](tokenization_flaubert.py_docs.md)

### `lang_with_custom_tokenizer`

Occurrences: 1

Context: ...     self.cache_moses_tokenizer = {}         self.lang_with_custom_tokenizer = {"zh", "th", "ja"}         self.lang2id = lang2...

[View in documentation](tokenization_flaubert.py_docs.md)

### `logging`

Occurrences: 2

Context: ...s import PreTrainedTokenizer from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_flaubert.py_docs.md)

### `mask_token`

Occurrences: 4

Context: ... sequence when built with special tokens.         mask_token (`str`, *optional*, defaults to `"<special1>"`): ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `merge_file`

Occurrences: 4

Context: ...VOCAB_FILES_NAMES["vocab_file"]         )         merge_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_flaubert.py_docs.md)

### `merges_file`

Occurrences: 5

Context: ...ES_NAMES = {     "vocab_file": "vocab.json",     "merges_file": "merges.txt", }   def convert_to_unicode(text):...

[View in documentation](tokenization_flaubert.py_docs.md)

### `merges_handle`

Occurrences: 2

Context: ...      with open(merges_file, encoding="utf-8") as merges_handle:             merges = merges_handle.read().split(...

[View in documentation](tokenization_flaubert.py_docs.md)

### `moses_pipeline`

Occurrences: 3

Context: ...sformers.models.xlm.tokenization_xlm.XLMTokenizer.moses_pipeline     def moses_pipeline(self, text, lang):        ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `moses_punct_norm`

Occurrences: 3

Context: ...sformers.models.xlm.tokenization_xlm.XLMTokenizer.moses_punct_norm     def moses_punct_norm(self, text, lang):      ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `moses_tokenize`

Occurrences: 3

Context: ...sformers.models.xlm.tokenization_xlm.XLMTokenizer.moses_tokenize     def moses_tokenize(self, text, lang):        ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `moses_tokenizer`

Occurrences: 4

Context: ...ng not in self.cache_moses_tokenizer:             moses_tokenizer = self.sm.MosesTokenizer(lang=lang)             s...

[View in documentation](tokenization_flaubert.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_flaubert.py_docs.md)

### `new_word`

Occurrences: 8

Context: ...ak             first, second = bigram             new_word = []             i = 0             while i < len(...

[View in documentation](tokenization_flaubert.py_docs.md)

### `out_string`

Occurrences: 2

Context: ...of tokens (string) in a single string."""         out_string = "".join(tokens).replace("</w>", " ").strip()   ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ... of a sequence built with special tokens.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_flaubert.py_docs.md)

### `preprocess_text`

Occurrences: 2

Context: ....cache[token] = word         return word      def preprocess_text(self, text):         text = text.replace("``", '"...

[View in documentation](tokenization_flaubert.py_docs.md)

### `prev_char`

Occurrences: 3

Context: ...length     strings)     """     pairs = set()     prev_char = word[0]     for char in word[1:]:         pairs...

[View in documentation](tokenization_flaubert.py_docs.md)

### `punct_normalizer`

Occurrences: 4

Context: ...in self.cache_moses_punct_normalizer:             punct_normalizer = self.sm.MosesPunctNormalizer(lang=lang)        ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `remove_non_printing_char`

Occurrences: 3

Context: ...ied from transformers.models.xlm.tokenization_xlm.remove_non_printing_char def remove_non_printing_char(text):     """     P...

[View in documentation](tokenization_flaubert.py_docs.md)

### `replace_unicode_punct`

Occurrences: 3

Context: ...ied from transformers.models.xlm.tokenization_xlm.replace_unicode_punct def replace_unicode_punct(text):     """     Port...

[View in documentation](tokenization_flaubert.py_docs.md)

### `return_str`

Occurrences: 1

Context: ...ng]         return moses_tokenizer.tokenize(text, return_str=False, escape=False)      # Copied from transform...

[View in documentation](tokenization_flaubert.py_docs.md)

### `sacremoses`

Occurrences: 11

Context: ...e = do_lowercase          try:             import sacremoses         except ImportError:             raise Imp...

[View in documentation](tokenization_flaubert.py_docs.md)

### `save_directory`

Occurrences: 5

Context: ...zer.save_vocabulary     def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_flaubert.py_docs.md)

### `save_vocabulary`

Occurrences: 2

Context: ...sformers.models.xlm.tokenization_xlm.XLMTokenizer.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_flaubert.py_docs.md)

### `sep_token`

Occurrences: 4

Context: ... is the `cls_token`.              </Tip>          sep_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `sep_token_id`

Occurrences: 1

Context: ...    bos = [self.bos_token_id]         sep = [self.sep_token_id]          if token_ids_1 is None:             ret...

[View in documentation](tokenization_flaubert.py_docs.md)

### `set_special_tokens`

Occurrences: 1

Context: ... The arguments `special_tokens` and the function `set_special_tokens`, can be used to add additional symbols (like    ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...       f.write(json.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `special_tokens`

Occurrences: 1

Context: ...Normalizing all inputs text.     - The arguments `special_tokens` and the function `set_special_tokens`, can be us...

[View in documentation](tokenization_flaubert.py_docs.md)

### `split_tokens`

Occurrences: 3

Context: ...t = self.moses_tokenize(text, lang=lang)          split_tokens = []         for token in text:             if to...

[View in documentation](tokenization_flaubert.py_docs.md)

### `token_index`

Occurrences: 3

Context: ...g="utf-8") as writer:             for bpe_tokens, token_index in sorted(self.bpe_ranks.items(), key=lambda kv: ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ... unicodedata from typing import Optional  from ...tokenization_utils import PreTrainedTokenizer from ...utils import l...

[View in documentation](tokenization_flaubert.py_docs.md)

### `tokenization_xlm`

Occurrences: 19

Context: ..."ignore")   # Copied from transformers.models.xlm.tokenization_xlm.get_pairs def get_pairs(word):     """     Return...

[View in documentation](tokenization_flaubert.py_docs.md)

### `transformers.models.xlm.tokenization_xlm.XLMTokenizer.__getstate__`

Occurrences: 1

Context: ... return vocab_file, merge_file      # Copied from transformers.models.xlm.tokenization_xlm.XLMTokenizer.__getstate__     def __getstate__(self):         state = self....

[View in documentation](tokenization_flaubert.py_docs.md)

### `transformers.models.xlm.tokenization_xlm.XLMTokenizer.__setstate__`

Occurrences: 1

Context: ..."] = None         return state      # Copied from transformers.models.xlm.tokenization_xlm.XLMTokenizer.__setstate__     def __setstate__(self, d):         self.__dic...

[View in documentation](tokenization_flaubert.py_docs.md)

### `transformers.models.xlm.tokenization_xlm.XLMTokenizer._convert_id_to_token`

Occurrences: 1

Context: ...f.encoder.get(self.unk_token))      # Copied from transformers.models.xlm.tokenization_xlm.XLMTokenizer._convert_id_to_token     def _convert_id_to_token(self, index):       ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `transformers.models.xlm.tokenization_xlm.XLMTokenizer._convert_token_to_id`

Occurrences: 1

Context: ...)          return split_tokens      # Copied from transformers.models.xlm.tokenization_xlm.XLMTokenizer._convert_token_to_id     def _convert_token_to_id(self, token):       ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `transformers.models.xlm.tokenization_xlm.XLMTokenizer.bpe`

Occurrences: 1

Context: ..., **self.added_tokens_encoder)      # Copied from transformers.models.xlm.tokenization_xlm.XLMTokenizer.bpe     def bpe(self, token):         word = tuple(to...

[View in documentation](tokenization_flaubert.py_docs.md)

### `transformers.models.xlm.tokenization_xlm.XLMTokenizer.build_inputs_with_special_tokens`

Occurrences: 1

Context: ...ip()         return out_string      # Copied from transformers.models.xlm.tokenization_xlm.XLMTokenizer.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(        ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `transformers.models.xlm.tokenization_xlm.XLMTokenizer.convert_tokens_to_string`

Occurrences: 1

Context: ...der.get(index, self.unk_token)      # Copied from transformers.models.xlm.tokenization_xlm.XLMTokenizer.convert_tokens_to_string     def convert_tokens_to_string(self, tokens):  ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `transformers.models.xlm.tokenization_xlm.XLMTokenizer.do_lower_case`

Occurrences: 1

Context: ...wargs,         )      @property     # Copied from transformers.models.xlm.tokenization_xlm.XLMTokenizer.do_lower_case     def do_lower_case(self):         return self....

[View in documentation](tokenization_flaubert.py_docs.md)

### `transformers.models.xlm.tokenization_xlm.XLMTokenizer.get_special_tokens_mask`

Occurrences: 1

Context: ...ds_0 + sep + token_ids_1 + sep      # Copied from transformers.models.xlm.tokenization_xlm.XLMTokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_flaubert.py_docs.md)

### `transformers.models.xlm.tokenization_xlm.XLMTokenizer.get_vocab`

Occurrences: 1

Context: ...      return len(self.encoder)      # Copied from transformers.models.xlm.tokenization_xlm.XLMTokenizer.get_vocab     def get_vocab(self):         return dict(self...

[View in documentation](tokenization_flaubert.py_docs.md)

### `transformers.models.xlm.tokenization_xlm.XLMTokenizer.ja_tokenize`

Occurrences: 1

Context: ...char(text)         return text      # Copied from transformers.models.xlm.tokenization_xlm.XLMTokenizer.ja_tokenize     def ja_tokenize(self, text):         if self....

[View in documentation](tokenization_flaubert.py_docs.md)

### `transformers.models.xlm.tokenization_xlm.XLMTokenizer.moses_pipeline`

Occurrences: 1

Context: ...eturn_str=False, escape=False)      # Copied from transformers.models.xlm.tokenization_xlm.XLMTokenizer.moses_pipeline     def moses_pipeline(self, text, lang):        ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `transformers.models.xlm.tokenization_xlm.XLMTokenizer.moses_punct_norm`

Occurrences: 1

Context: ...do_lowercase_and_remove_accent      # Copied from transformers.models.xlm.tokenization_xlm.XLMTokenizer.moses_punct_norm     def moses_punct_norm(self, text, lang):      ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `transformers.models.xlm.tokenization_xlm.XLMTokenizer.moses_tokenize`

Occurrences: 1

Context: ...nct_normalizer.normalize(text)      # Copied from transformers.models.xlm.tokenization_xlm.XLMTokenizer.moses_tokenize     def moses_tokenize(self, text, lang):        ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `transformers.models.xlm.tokenization_xlm.XLMTokenizer.save_vocabulary`

Occurrences: 1

Context: ...([0] * len(token_ids_0)) + [1]      # Copied from transformers.models.xlm.tokenization_xlm.XLMTokenizer.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_flaubert.py_docs.md)

### `transformers.models.xlm.tokenization_xlm.XLMTokenizer.vocab_size`

Occurrences: 1

Context: ...zer.getWS(text))      @property     # Copied from transformers.models.xlm.tokenization_xlm.XLMTokenizer.vocab_size     def vocab_size(self):         return len(self...

[View in documentation](tokenization_flaubert.py_docs.md)

### `transformers.models.xlm.tokenization_xlm.get_pairs`

Occurrences: 1

Context: ...ncoding="utf-8", errors="ignore")   # Copied from transformers.models.xlm.tokenization_xlm.get_pairs def get_pairs(word):     """     Return set of sy...

[View in documentation](tokenization_flaubert.py_docs.md)

### `transformers.models.xlm.tokenization_xlm.remove_non_printing_char`

Occurrences: 1

Context: ...replace("％", "%")     return text   # Copied from transformers.models.xlm.tokenization_xlm.remove_non_printing_char def remove_non_printing_char(text):     """     P...

[View in documentation](tokenization_flaubert.py_docs.md)

### `transformers.models.xlm.tokenization_xlm.replace_unicode_punct`

Occurrences: 1

Context: ...prev_char = char     return pairs   # Copied from transformers.models.xlm.tokenization_xlm.replace_unicode_punct def replace_unicode_punct(text):     """     Port...

[View in documentation](tokenization_flaubert.py_docs.md)

### `typing`

Occurrences: 1

Context: ... json import os import re import unicodedata from typing import Optional  from ...tokenization_utils impor...

[View in documentation](tokenization_flaubert.py_docs.md)

### `unicodedata`

Occurrences: 3

Context: ...ubert."""  import json import os import re import unicodedata from typing import Optional  from ...tokenization...

[View in documentation](tokenization_flaubert.py_docs.md)

### `unk_token`

Occurrences: 6

Context: ...lse`):             Controls lower casing.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `vocab_file`

Occurrences: 8

Context: ....get_logger(__name__)  VOCAB_FILES_NAMES = {     "vocab_file": "vocab.json",     "merges_file": "merges.txt", ...

[View in documentation](tokenization_flaubert.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...age IDs to their string identifiers.     """      vocab_files_names = VOCAB_FILES_NAMES      def __init__(         se...

[View in documentation](tokenization_flaubert.py_docs.md)

### `vocab_handle`

Occurrences: 2

Context: ...       with open(vocab_file, encoding="utf-8") as vocab_handle:             self.encoder = json.load(vocab_handl...

[View in documentation](tokenization_flaubert.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...sformers.models.xlm.tokenization_xlm.XLMTokenizer.vocab_size     def vocab_size(self):         return len(self...

[View in documentation](tokenization_flaubert.py_docs.md)

### `zh_word_tokenizer`

Occurrences: 1

Context: ...       self.ja_word_tokenizer = None         self.zh_word_tokenizer = None          with open(vocab_file, encoding="u...

[View in documentation](tokenization_flaubert.py_docs.md)

