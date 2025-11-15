# Keywords: tokenization_clip.py

**File**: `src/transformers/models/clip/tokenization_clip.py`
**Keywords extracted**: 90

---

## Keyword Index

### `AddedToken`

Occurrences: 4

Context: ...rt regex as re  from ...tokenization_utils import AddedToken, PreTrainedTokenizer, _is_control, _is_punctuatio...

[View in documentation](tokenization_clip.py_docs.md)

### `BasicTokenizer`

Occurrences: 5

Context: ...d from transformers.models.bert.tokenization_bert.BasicTokenizer class BasicTokenizer:     """     Constructs a Ba...

[View in documentation](tokenization_clip.py_docs.md)

### `CLIPTokenizer`

Occurrences: 2

Context: ...pend(char)         return "".join(output)   class CLIPTokenizer(PreTrainedTokenizer):     """     Construct a CLI...

[View in documentation](tokenization_clip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The Open AI Team Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_clip.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...     self.fix_text = ftfy.fix_text         except ImportError:             logger.info("ftfy or spacy is not in...

[View in documentation](tokenization_clip.py_docs.md)

### `Optional`

Occurrences: 8

Context: ...rom functools import lru_cache from typing import Optional  import regex as re  from ...tokenization_utils i...

[View in documentation](tokenization_clip.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 4

Context: ...re  from ...tokenization_utils import AddedToken, PreTrainedTokenizer, _is_control, _is_punctuation, _is_whitespace fro...

[View in documentation](tokenization_clip.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...  j = word.index(first, i)                 except ValueError:                     new_word.extend(word[i:])   ...

[View in documentation](tokenization_clip.py_docs.md)

### `WordPieceTokenizer`

Occurrences: 1

Context: ...f a piece of text. For sub-word tokenization, see WordPieceTokenizer.          Args:             never_split (`List[st...

[View in documentation](tokenization_clip.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...the words, such as contractions.     """      def __init__(         self,         do_lower_case=True,       ...

[View in documentation](tokenization_clip.py_docs.md)

### `_clean_text`

Occurrences: 2

Context: ...r_split else self.never_split         text = self._clean_text(text)          # This was added on November 1st, ...

[View in documentation](tokenization_clip.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...token, self.encoder.get(self.unk_token))      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_clip.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...n).split(" "))         return bpe_tokens      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_clip.py_docs.md)

### `_is_chinese_char`

Occurrences: 2

Context: ...t:             cp = ord(char)             if self._is_chinese_char(cp):                 output.append(" ")          ...

[View in documentation](tokenization_clip.py_docs.md)

### `_run_split_on_punc`

Occurrences: 2

Context: ...cents(token)             split_tokens.extend(self._run_split_on_punc(token, never_split))          output_tokens = whi...

[View in documentation](tokenization_clip.py_docs.md)

### `_run_strip_accents`

Occurrences: 3

Context: ...s not False:                         token = self._run_strip_accents(token)                 elif self.strip_accents:  ...

[View in documentation](tokenization_clip.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ....cache[token] = word         return word      def _tokenize(self, text):         """Tokenize a string."""    ...

[View in documentation](tokenization_clip.py_docs.md)

### `_tokenize_chinese_chars`

Occurrences: 2

Context: ...f.tokenize_chinese_chars:             text = self._tokenize_chinese_chars(text)         # prevents treating the same charac...

[View in documentation](tokenization_clip.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...b(self):         return dict(self.encoder, **self.added_tokens_encoder)      def build_inputs_with_special_tokens(      ...

[View in documentation](tokenization_clip.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_clip.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_clip.py_docs.md)

### `bos_token`

Occurrences: 14

Context: ...set to be this             token instead.         bos_token (`str`, *optional*, defaults to `"<|startoftext|>...

[View in documentation](tokenization_clip.py_docs.md)

### `bos_token_id`

Occurrences: 2

Context: ...ial tokens.         """         bos_token = [self.bos_token_id]         eos_token = [self.eos_token_id]         ...

[View in documentation](tokenization_clip.py_docs.md)

### `bpe_merges`

Occurrences: 5

Context: ..., encoding="utf-8") as merges_handle:             bpe_merges = merges_handle.read().strip().split("\n")[1 : 49...

[View in documentation](tokenization_clip.py_docs.md)

### `bpe_ranks`

Occurrences: 4

Context: ...ge.split()) for merge in bpe_merges]         self.bpe_ranks = dict(zip(bpe_merges, range(len(bpe_merges))))  ...

[View in documentation](tokenization_clip.py_docs.md)

### `bpe_token`

Occurrences: 2

Context: ...spaces in our case)             bpe_tokens.extend(bpe_token for bpe_token in self.bpe(token).split(" "))     ...

[View in documentation](tokenization_clip.py_docs.md)

### `bpe_tokens`

Occurrences: 5

Context: ..., text):         """Tokenize a string."""         bpe_tokens = []         if self.fix_text is None:           ...

[View in documentation](tokenization_clip.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...lf.encoder, **self.added_tokens_encoder)      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_clip.py_docs.md)

### `byte_array`

Occurrences: 2

Context: ...string."""         text = "".join(tokens)         byte_array = bytearray([self.byte_decoder[c] for c in text])...

[View in documentation](tokenization_clip.py_docs.md)

### `byte_decoder`

Occurrences: 2

Context: ...lf.byte_encoder = bytes_to_unicode()         self.byte_decoder = {v: k for k, v in self.byte_encoder.items()}   ...

[View in documentation](tokenization_clip.py_docs.md)

### `byte_encoder`

Occurrences: 3

Context: ...  # how to handle errors in decoding         self.byte_encoder = bytes_to_unicode()         self.byte_decoder = ...

[View in documentation](tokenization_clip.py_docs.md)

### `bytes_to_unicode`

Occurrences: 2

Context: ...  "merges_file": "merges.txt", }   @lru_cache def bytes_to_unicode():     """     Returns list of utf-8 byte and a m...

[View in documentation](tokenization_clip.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ..."         return self.decoder.get(index)      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_clip.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...] + [1] + ([0] * len(token_ids_1)) + [1]      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_clip.py_docs.md)

### `do_basic_tokenize`

Occurrences: 1

Context: ...okenization. Only has an effect when             `do_basic_tokenize=True`         tokenize_chinese_chars (`bool`, *op...

[View in documentation](tokenization_clip.py_docs.md)

### `do_lower_case`

Occurrences: 5

Context: ...plitting, lower casing, etc.).      Args:         do_lower_case (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_clip.py_docs.md)

### `do_split_on_punc`

Occurrences: 6

Context: ...or `lowercase` (as in the original BERT).         do_split_on_punc (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_clip.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...son.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index = 0         with op...

[View in documentation](tokenization_clip.py_docs.md)

### `eos_token`

Occurrences: 18

Context: ...         The beginning of sequence token.         eos_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_clip.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...n = [self.bos_token_id]         eos_token = [self.eos_token_id]          if token_ids_1 is None:             ret...

[View in documentation](tokenization_clip.py_docs.md)

### `filename_prefix`

Occurrences: 5

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_clip.py_docs.md)

### `fix_text`

Occurrences: 5

Context: ...   try:             import ftfy              self.fix_text = ftfy.fix_text         except ImportError:      ...

[View in documentation](tokenization_clip.py_docs.md)

### `ftfy`

Occurrences: 4

Context: ...r) else unk_token         try:             import ftfy              self.fix_text = ftfy.fix_text       ...

[View in documentation](tokenization_clip.py_docs.md)

### `functools`

Occurrences: 1

Context: ...""  import json import os import unicodedata from functools import lru_cache from typing import Optional  imp...

[View in documentation](tokenization_clip.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...e from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {     "vocab_file"...

[View in documentation](tokenization_clip.py_docs.md)

### `get_pairs`

Occurrences: 3

Context: ...) for n in cs]     return dict(zip(bs, cs))   def get_pairs(word):     """     Return set of symbol pairs in ...

[View in documentation](tokenization_clip.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 2

Context: ...en + eos_token + token_ids_1 + eos_token      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_clip.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...(self):         return len(self.encoder)      def get_vocab(self):         return dict(self.encoder, **self.a...

[View in documentation](tokenization_clip.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_clip.py_docs.md)

### `json`

Occurrences: 4

Context: ...nse. """Tokenization classes for CLIP."""  import json import os import unicodedata from functools impor...

[View in documentation](tokenization_clip.py_docs.md)

### `level`

Occurrences: 2

Context: ...poses. Now implemented directly at the base class level (see                 [`PreTrainedTokenizer.tokeni...

[View in documentation](tokenization_clip.py_docs.md)

### `logging`

Occurrences: 2

Context: ..._punctuation, _is_whitespace from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_clip.py_docs.md)

### `lru_cache`

Occurrences: 2

Context: ...mport os import unicodedata from functools import lru_cache from typing import Optional  import regex as re  ...

[View in documentation](tokenization_clip.py_docs.md)

### `merge_file`

Occurrences: 4

Context: ...VOCAB_FILES_NAMES["vocab_file"]         )         merge_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_clip.py_docs.md)

### `merges_file`

Occurrences: 5

Context: ...ES_NAMES = {     "vocab_file": "vocab.json",     "merges_file": "merges.txt", }   @lru_cache def bytes_to_unico...

[View in documentation](tokenization_clip.py_docs.md)

### `merges_handle`

Occurrences: 2

Context: ...      with open(merges_file, encoding="utf-8") as merges_handle:             bpe_merges = merges_handle.read().st...

[View in documentation](tokenization_clip.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_clip.py_docs.md)

### `never_split`

Occurrences: 18

Context: ...t to lowercase the input when tokenizing.         never_split (`Iterable`, *optional*):             Collection ...

[View in documentation](tokenization_clip.py_docs.md)

### `new_word`

Occurrences: 8

Context: ...ak             first, second = bigram             new_word = []             i = 0             while i < len(...

[View in documentation](tokenization_clip.py_docs.md)

### `orig_tokens`

Occurrences: 2

Context: ...text = unicodedata.normalize("NFC", text)         orig_tokens = whitespace_tokenize(unicode_normalized_text)   ...

[View in documentation](tokenization_clip.py_docs.md)

### `output_tokens`

Occurrences: 2

Context: ...._run_split_on_punc(token, never_split))          output_tokens = whitespace_tokenize(" ".join(split_tokens))    ...

[View in documentation](tokenization_clip.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...):             The end of sequence token.         pad_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_clip.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_clip.py_docs.md)

### `prev_char`

Occurrences: 3

Context: ...le-length strings).     """     pairs = set()     prev_char = word[0]     for char in word[1:]:         pairs...

[View in documentation](tokenization_clip.py_docs.md)

### `regex`

Occurrences: 1

Context: ...ort lru_cache from typing import Optional  import regex as re  from ...tokenization_utils import AddedTok...

[View in documentation](tokenization_clip.py_docs.md)

### `save_directory`

Occurrences: 5

Context: ...       return text      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_clip.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ..."</w>", " ").strip()         return text      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_clip.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...       f.write(json.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index ...

[View in documentation](tokenization_clip.py_docs.md)

### `split_tokens`

Occurrences: 3

Context: ...tespace_tokenize(unicode_normalized_text)         split_tokens = []         for token in orig_tokens:           ...

[View in documentation](tokenization_clip.py_docs.md)

### `start_new_word`

Occurrences: 4

Context: ...         chars = list(text)         i = 0         start_new_word = True         output = []         while i < len(...

[View in documentation](tokenization_clip.py_docs.md)

### `strip_accents`

Occurrences: 7

Context: ...om/huggingface/transformers/issues/328)).         strip_accents (`bool`, *optional*):             Whether or not ...

[View in documentation](tokenization_clip.py_docs.md)

### `token_index`

Occurrences: 3

Context: ...te("#version: 0.2\n")             for bpe_tokens, token_index in sorted(self.bpe_ranks.items(), key=lambda kv: ...

[View in documentation](tokenization_clip.py_docs.md)

### `tokenization_bert`

Occurrences: 2

Context: ...urn text   # Copied from transformers.models.bert.tokenization_bert.whitespace_tokenize def whitespace_tokenize(text)...

[View in documentation](tokenization_clip.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...ping import Optional  import regex as re  from ...tokenization_utils import AddedToken, PreTrainedTokenizer, _is_contr...

[View in documentation](tokenization_clip.py_docs.md)

### `tokenize`

Occurrences: 4

Context: ...efaults to `True`):             Whether or not to tokenize Chinese characters.              This should like...

[View in documentation](tokenization_clip.py_docs.md)

### `tokenize_chinese_chars`

Occurrences: 5

Context: ...when             `do_basic_tokenize=True`         tokenize_chinese_chars (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_clip.py_docs.md)

### `transformers.models.bert.tokenization_bert.BasicTokenizer`

Occurrences: 1

Context: ... = text.split()     return tokens   # Copied from transformers.models.bert.tokenization_bert.BasicTokenizer class BasicTokenizer:     """     Constructs a Ba...

[View in documentation](tokenization_clip.py_docs.md)

### `transformers.models.bert.tokenization_bert.whitespace_tokenize`

Occurrences: 1

Context: ...xt = text.strip()     return text   # Copied from transformers.models.bert.tokenization_bert.whitespace_tokenize def whitespace_tokenize(text):     """Runs basic ...

[View in documentation](tokenization_clip.py_docs.md)

### `typing`

Occurrences: 1

Context: ... unicodedata from functools import lru_cache from typing import Optional  import regex as re  from ...toke...

[View in documentation](tokenization_clip.py_docs.md)

### `unicode_normalized_text`

Occurrences: 2

Context: ...nicode codepoints as different characters         unicode_normalized_text = unicodedata.normalize("NFC", text)         orig...

[View in documentation](tokenization_clip.py_docs.md)

### `unicodedata`

Occurrences: 4

Context: ...lasses for CLIP."""  import json import os import unicodedata from functools import lru_cache from typing impor...

[View in documentation](tokenization_clip.py_docs.md)

### `unk_token`

Occurrences: 9

Context: ....html#bytes.decode) for more information.         unk_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_clip.py_docs.md)

### `vocab_file`

Occurrences: 8

Context: ....get_logger(__name__)  VOCAB_FILES_NAMES = {     "vocab_file": "vocab.json",     "merges_file": "merges.txt", ...

[View in documentation](tokenization_clip.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...hing sequences of different lengths.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_clip.py_docs.md)

### `vocab_handle`

Occurrences: 2

Context: ...       with open(vocab_file, encoding="utf-8") as vocab_handle:             self.encoder = json.load(vocab_handl...

[View in documentation](tokenization_clip.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       **kwargs,         )      @property     def vocab_size(self):         return len(self.encoder)      def ...

[View in documentation](tokenization_clip.py_docs.md)

### `whitespace_clean`

Occurrences: 2

Context: ...)         prev_char = char     return pairs   def whitespace_clean(text):     text = re.sub(r"\s+", " ", text)     t...

[View in documentation](tokenization_clip.py_docs.md)

### `whitespace_tokenize`

Occurrences: 4

Context: ...d from transformers.models.bert.tokenization_bert.whitespace_tokenize def whitespace_tokenize(text):     """Runs basic ...

[View in documentation](tokenization_clip.py_docs.md)

