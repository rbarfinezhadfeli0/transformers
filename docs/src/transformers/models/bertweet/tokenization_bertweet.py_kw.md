# Keywords: tokenization_bertweet.py

**File**: `src/transformers/models/bertweet/tokenization_bertweet.py`
**Keywords extracted**: 97

---

## Keyword Index

### `BertweetTokenizer`

Occurrences: 2

Context: ...      pairs = set(pairs)     return pairs   class BertweetTokenizer(PreTrainedTokenizer):     """     Constructs a BE...

[View in documentation](tokenization_bertweet.py_docs.md)

### `FileNotFoundError`

Occurrences: 1

Context: ...        self.add_from_file(fd)             except FileNotFoundError as fnfe:                 raise fnfe             e...

[View in documentation](tokenization_bertweet.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...tf-8 # Copyright (c) 2020, VinAI Research and the HuggingFace Inc. team. # Copyright 2018 The Open AI Team Auth...

[View in documentation](tokenization_bertweet.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...         self.demojizer = demojize         except ImportError:             logger.warning(                 "emo...

[View in documentation](tokenization_bertweet.py_docs.md)

### `Optional`

Occurrences: 8

Context: ...re from shutil import copyfile from typing import Optional  import regex  from ...tokenization_utils import ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `OverflowError`

Occurrences: 1

Context: ...eturn chr(number)             except (ValueError, OverflowError):                 pass          return "" if remo...

[View in documentation](tokenization_bertweet.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...  import regex  from ...tokenization_utils import PreTrainedTokenizer from ...utils import logging   logger = logging.g...

[View in documentation](tokenization_bertweet.py_docs.md)

### `ToDo`

Occurrences: 1

Context: ...espace-based tokenization of whatever is left.  # ToDo: Update with http://en.wikipedia.org/wiki/List_of...

[View in documentation](tokenization_bertweet.py_docs.md)

### `Tokenizer`

Occurrences: 4

Context: ...lf.encoder)   # Natural Language Toolkit: Twitter Tokenizer # # Copyright (C) 2001-2020 NLTK Project # Author...

[View in documentation](tokenization_bertweet.py_docs.md)

### `TweetTokenizer`

Occurrences: 6

Context: ... = normalization         self.tweetPreprocessor = TweetTokenizer()         self.special_puncts = {"’": "'", "…": "...

[View in documentation](tokenization_bertweet.py_docs.md)

### `UnicodeError`

Occurrences: 1

Context: ...fe:                 raise fnfe             except UnicodeError:                 raise Exception(f"Incorrect enco...

[View in documentation](tokenization_bertweet.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...  j = word.index(first, i)                 except ValueError:                     new_word.extend(word[i:])   ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...   vocab_files_names = VOCAB_FILES_NAMES      def __init__(         self,         vocab_file,         merges...

[View in documentation](tokenization_bertweet.py_docs.md)

### `_convert_entity`

Occurrences: 2

Context: ...&pound;100"))     Price: £100     ```"""      def _convert_entity(match):         entity_body = match.group(3)     ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...token, self.encoder.get(self.unk_token))      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...n         else:             return token      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_bertweet.py_docs.md)

### `_replace_html_entities`

Occurrences: 5

Context: ...xt.decode(encoding, errors)     return text   def _replace_html_entities(text, keep=(), remove_illegal=True, encoding="utf...

[View in documentation](tokenization_bertweet.py_docs.md)

### `_str_to_unicode`

Occurrences: 2

Context: ...###########################################   def _str_to_unicode(text, encoding=None, errors="strict"):     if enc...

[View in documentation](tokenization_bertweet.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ....cache[token] = word         return word      def _tokenize(self, text):         """Tokenize a string."""    ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `add_from_file`

Occurrences: 3

Context: ...   self.encoder[str(unk_token)] = 3          self.add_from_file(vocab_file)          self.decoder = {v: k for k, ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...b(self):         return dict(self.encoder, **self.added_tokens_encoder)      def bpe(self, token):         if token in s...

[View in documentation](tokenization_bertweet.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `bos_token`

Occurrences: 5

Context: ... not to apply a normalization preprocess.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `bpe_ranks`

Occurrences: 3

Context: ...e.split()[:-1]) for merge in merges]         self.bpe_ranks = dict(zip(merges, range(len(merges))))         s...

[View in documentation](tokenization_bertweet.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...k_token,             **kwargs,         )      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_bertweet.py_docs.md)

### `casual_tokenize`

Occurrences: 1

Context: ...###########################################   def casual_tokenize(text, preserve_case=True, reduce_len=False, strip...

[View in documentation](tokenization_bertweet.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ecode(self, token_ids, skip_special_tokens=False, clean_up_tokenization_spaces=True):     #     filtered_tokens = ' '.join(self....

[View in documentation](tokenization_bertweet.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ...g of             sequence. The token used is the `cls_token`.              </Tip>          eos_token (`str`, ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `cls_token_id`

Occurrences: 3

Context: ... if token_ids_1 is None:             return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `content_spiece_model`

Occurrences: 2

Context: ...open(out_vocab_file, "wb") as fi:                 content_spiece_model = self.sp_model.serialized_model_proto()         ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...=True):     #     filtered_tokens = ' '.join(self.convert_ids_to_tokens(token_ids, skip_special_tokens=skip_special_token...

[View in documentation](tokenization_bertweet.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ... self.decoder.get(index, self.unk_token)      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `copyfile`

Occurrences: 3

Context: ...mport html import os import re from shutil import copyfile from typing import Optional  import regex  from ....

[View in documentation](tokenization_bertweet.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 1

Context: ... [1, 1] + ([0] * len(token_ids_1)) + [1]      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_bertweet.py_docs.md)

### `decode`

Occurrences: 3

Context: ... return out_vocab_file, out_merge_file      # def decode(self, token_ids, skip_special_tokens=False, clean...

[View in documentation](tokenization_bertweet.py_docs.md)

### `demojize`

Occurrences: 2

Context: ...    ):         try:             from emoji import demojize              self.demojizer = demojize         ex...

[View in documentation](tokenization_bertweet.py_docs.md)

### `emoji`

Occurrences: 4

Context: ...   **kwargs,     ):         try:             from emoji import demojize              self.demojizer = dem...

[View in documentation](tokenization_bertweet.py_docs.md)

### `entity_body`

Occurrences: 5

Context: ...  ```"""      def _convert_entity(match):         entity_body = match.group(3)         if match.group(1):      ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `eos_token`

Occurrences: 5

Context: ... is the `cls_token`.              </Tip>          eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `filename_prefix`

Occurrences: 5

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `filtered_tokens`

Occurrences: 2

Context: ...se, clean_up_tokenization_spaces=True):     #     filtered_tokens = ' '.join(self.convert_ids_to_tokens(token_ids, ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...r from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {     "vocab_file"...

[View in documentation](tokenization_bertweet.py_docs.md)

### `get_pairs`

Occurrences: 3

Context: ...cab.txt",     "merges_file": "bpe.codes", }   def get_pairs(word):     """     Return set of symbol pairs in ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 2

Context: ...en_ids_0 + sep + sep + token_ids_1 + sep      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_bertweet.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...(self):         return len(self.encoder)      def get_vocab(self):         return dict(self.encoder, **self.a...

[View in documentation](tokenization_bertweet.py_docs.md)

### `html`

Occurrences: 5

Context: .... """Tokenization classes for BERTweet"""  import html import os import re from shutil import copyfile f...

[View in documentation](tokenization_bertweet.py_docs.md)

### `logging`

Occurrences: 2

Context: ...s import PreTrainedTokenizer from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_bertweet.py_docs.md)

### `lowercased_token`

Occurrences: 3

Context: ...  Normalize tokens in a Tweet         """         lowercased_token = token.lower()         if token.startswith("@"):...

[View in documentation](tokenization_bertweet.py_docs.md)

### `mask_token`

Occurrences: 4

Context: ... batching sequences of different lengths.         mask_token (`str`, *optional*, defaults to `"<mask>"`):     ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `merges_file`

Occurrences: 9

Context: ...LES_NAMES = {     "vocab_file": "vocab.txt",     "merges_file": "bpe.codes", }   def get_pairs(word):     """  ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `merges_handle`

Occurrences: 2

Context: ...      with open(merges_file, encoding="utf-8") as merges_handle:             merges = merges_handle.read().split(...

[View in documentation](tokenization_bertweet.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_bertweet.py_docs.md)

### `new_word`

Occurrences: 8

Context: ...ak             first, second = bigram             new_word = []             i = 0             while i < len(...

[View in documentation](tokenization_bertweet.py_docs.md)

### `nltk.tokenize`

Occurrences: 2

Context: ...tml.py      Examples:      ```python     >>> from nltk.tokenize.casual import _replace_html_entities      >>> _re...

[View in documentation](tokenization_bertweet.py_docs.md)

### `nltk.tokenize.casual`

Occurrences: 1

Context: ...tml.py      Examples:      ```python     >>> from nltk.tokenize.casual import _replace_html_entities      >>> _replace_h...

[View in documentation](tokenization_bertweet.py_docs.md)

### `normalizeToken`

Occurrences: 2

Context: ...okenize(tweet)         normTweet = " ".join([self.normalizeToken(token) for token in tokens])          normTweet =...

[View in documentation](tokenization_bertweet.py_docs.md)

### `normalizeTweet`

Occurrences: 2

Context: ...ion before performing BPE             text = self.normalizeTweet(text)          split_tokens = []         words = ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `out_merge_file`

Occurrences: 4

Context: ...VOCAB_FILES_NAMES["vocab_file"]         )         out_merge_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_bertweet.py_docs.md)

### `out_string`

Occurrences: 2

Context: ...of tokens (string) in a single string."""         out_string = " ".join(tokens).replace("@@ ", "").strip()    ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `out_vocab_file`

Occurrences: 5

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_bertweet.py_docs.md)

### `pad_token`

Occurrences: 5

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `phone_number`

Occurrences: 1

Context: ... that is used for tokenizing. It's important that phone_number # appears first in the final regex (since it can ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_bertweet.py_docs.md)

### `preserve_case`

Occurrences: 9

Context: ...ting Tokenizer objects, there is a single option: preserve_case. By default, it is set to True. If it    is set t...

[View in documentation](tokenization_bertweet.py_docs.md)

### `prev_char`

Occurrences: 3

Context: ...le-length strings).     """     pairs = set()     prev_char = word[0]     for char in word[1:]:         pairs...

[View in documentation](tokenization_bertweet.py_docs.md)

### `reduce_len`

Occurrences: 9

Context: ...']      >>> # Examples using *strip_handles* and *reduce_len parameters*:     >>> tknzr = TweetTokenizer(strip...

[View in documentation](tokenization_bertweet.py_docs.md)

### `reduce_lengthening`

Occurrences: 2

Context: ...ng         if self.reduce_len:             text = reduce_lengthening(text)         # Shorten problematic sequences of ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `regex`

Occurrences: 17

Context: ...port copyfile from typing import Optional  import regex  from ...tokenization_utils import PreTrainedToke...

[View in documentation](tokenization_bertweet.py_docs.md)

### `regex_strings`

Occurrences: 2

Context: ...and tasks. The basic logic is this:  1. The tuple regex_strings defines a list of regular expression strings.  2....

[View in documentation](tokenization_bertweet.py_docs.md)

### `remove_handles`

Occurrences: 2

Context: ...        if self.strip_handles:             text = remove_handles(text)         # Normalize word lengthening       ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `remove_illegal`

Occurrences: 3

Context: ... text   def _replace_html_entities(text, keep=(), remove_illegal=True, encoding="utf-8"):     """     Remove entit...

[View in documentation](tokenization_bertweet.py_docs.md)

### `safe_text`

Occurrences: 2

Context: ...orten problematic sequences of characters         safe_text = HANG_RE.sub(r"\1\1\1", text)         # Tokenize...

[View in documentation](tokenization_bertweet.py_docs.md)

### `save_directory`

Occurrences: 5

Context: ... return out_string      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_bertweet.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...", "").strip()         return out_string      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_bertweet.py_docs.md)

### `sep_token`

Occurrences: 5

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          sep_token (`str`, ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `sep_token_id`

Occurrences: 3

Context: ... return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls = [self.cls_token_id]         sep = ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `serialized_model_proto`

Occurrences: 1

Context: ...             content_spiece_model = self.sp_model.serialized_model_proto()                 fi.write(content_spiece_model) ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...BERTweet"""  import html import os import re from shutil import copyfile from typing import Optional  impo...

[View in documentation](tokenization_bertweet.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...out_merge_file      # def decode(self, token_ids, skip_special_tokens=False, clean_up_tokenization_spaces=True):     # ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `sp_model`

Occurrences: 1

Context: ...s fi:                 content_spiece_model = self.sp_model.serialized_model_proto()                 fi.write...

[View in documentation](tokenization_bertweet.py_docs.md)

### `special_puncts`

Occurrences: 5

Context: ...tweetPreprocessor = TweetTokenizer()         self.special_puncts = {"’": "'", "…": "..."}          super().__init_...

[View in documentation](tokenization_bertweet.py_docs.md)

### `split_tokens`

Occurrences: 3

Context: ...        text = self.normalizeTweet(text)          split_tokens = []         words = re.findall(r"\S+\n?", text) ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `strip_handles`

Occurrences: 9

Context: ...'<', '>', '->', '<--']      >>> # Examples using *strip_handles* and *reduce_len parameters*:     >>> tknzr = Twe...

[View in documentation](tokenization_bertweet.py_docs.md)

### `text`

Occurrences: 34

Context: ... for             sequence classification or for a text and a question for question answering. It is also...

[View in documentation](tokenization_bertweet.py_docs.md)

### `text.`

Occurrences: 1

Context: ...8"     if isinstance(text, bytes):         return text.decode(encoding, errors)     return text   def _re...

[View in documentation](tokenization_bertweet.py_docs.md)

### `token_ids`

Occurrences: 2

Context: ...ocab_file, out_merge_file      # def decode(self, token_ids, skip_special_tokens=False, clean_up_tokenization...

[View in documentation](tokenization_bertweet.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...rom typing import Optional  import regex  from ...tokenization_utils import PreTrainedTokenizer from ...utils import l...

[View in documentation](tokenization_bertweet.py_docs.md)

### `tokenize`

Occurrences: 8

Context: ...[punct])          tokens = self.tweetPreprocessor.tokenize(tweet)         normTweet = " ".join([self.normali...

[View in documentation](tokenization_bertweet.py_docs.md)

### `tokens_generated_so_far`

Occurrences: 4

Context: ...ip_special_tokens=skip_special_tokens))     #     tokens_generated_so_far = re.sub('(@@ )', '', string=filtered_tokens)    ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ort os import re from shutil import copyfile from typing import Optional  import regex  from ...tokenizati...

[View in documentation](tokenization_bertweet.py_docs.md)

### `unk_token`

Occurrences: 7

Context: ... sequence when built with special tokens.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `vocab_file`

Occurrences: 11

Context: ....get_logger(__name__)  VOCAB_FILES_NAMES = {     "vocab_file": "vocab.txt",     "merges_file": "bpe.codes", } ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...which the model will try to predict.     """      vocab_files_names = VOCAB_FILES_NAMES      def __init__(         se...

[View in documentation](tokenization_bertweet.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...+ token_ids_1 + sep) * [0]      @property     def vocab_size(self):         return len(self.encoder)      def ...

[View in documentation](tokenization_bertweet.py_docs.md)

### `word_re`

Occurrences: 2

Context: ... into a compiled regular expression object called word_re.  3. The tokenization is done by word_re.findall(...

[View in documentation](tokenization_bertweet.py_docs.md)

