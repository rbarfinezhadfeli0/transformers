# Keywords: tokenization_realm.py

**File**: `src/transformers/models/deprecated/realm/tokenization_realm.py`
**Keywords extracted**: 98

---

## Keyword Index

### `BasicTokenizer`

Occurrences: 4

Context: ...asic_tokenize:             self.basic_tokenizer = BasicTokenizer(                 do_lower_case=do_lower_case,    ...

[View in documentation](tokenization_realm.py_docs.md)

### `BatchEncoding`

Occurrences: 3

Context: ...hitespace from ....tokenization_utils_base import BatchEncoding from ....utils import PaddingStrategy, logging   ...

[View in documentation](tokenization_realm.py_docs.md)

### `BertTokenizer`

Occurrences: 1

Context: ...enizer.      [`RealmTokenizer`] is identical to [`BertTokenizer`] and runs end-to-end tokenization: punctuation s...

[View in documentation](tokenization_realm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...=utf-8 # Copyright 2022 The REALM authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_realm.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...s import os import unicodedata from typing import Optional  from ....tokenization_utils import PreTrainedTok...

[View in documentation](tokenization_realm.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...ile into a dictionary."""     vocab = collections.OrderedDict()     with open(vocab_file, "r", encoding="utf-8"...

[View in documentation](tokenization_realm.py_docs.md)

### `PaddingStrategy`

Occurrences: 2

Context: ...s_base import BatchEncoding from ....utils import PaddingStrategy, logging   logger = logging.get_logger(__name__) ...

[View in documentation](tokenization_realm.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 4

Context: ...port Optional  from ....tokenization_utils import PreTrainedTokenizer, _is_control, _is_punctuation, _is_whitespace fro...

[View in documentation](tokenization_realm.py_docs.md)

### `RealmTokenizer`

Occurrences: 6

Context: ...  tokens = text.split()     return tokens   class RealmTokenizer(PreTrainedTokenizer):     r"""     Construct a RE...

[View in documentation](tokenization_realm.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...not os.path.isfile(vocab_file):             raise ValueError(                 f"Can't find a vocabulary file a...

[View in documentation](tokenization_realm.py_docs.md)

### `WordPiece`

Occurrences: 2

Context: ...   Whether or not to do basic tokenization before WordPiece.         never_split (`Iterable`, *optional*):   ...

[View in documentation](tokenization_realm.py_docs.md)

### `WordPieceTokenizer`

Occurrences: 1

Context: ...ces" only, for sub-word tokenization, see         WordPieceTokenizer.          Args:             never_split (`List[st...

[View in documentation](tokenization_realm.py_docs.md)

### `WordpieceTokenizer`

Occurrences: 2

Context: ...             )         self.wordpiece_tokenizer = WordpieceTokenizer(vocab=self.vocab, unk_token=str(unk_token))      ...

[View in documentation](tokenization_realm.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...   vocab_files_names = VOCAB_FILES_NAMES      def __init__(         self,         vocab_file,         do_low...

[View in documentation](tokenization_realm.py_docs.md)

### `_clean_text`

Occurrences: 2

Context: ...r_split else self.never_split         text = self._clean_text(text)          # This was added on November 1st, ...

[View in documentation](tokenization_realm.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...t(token, self.vocab.get(self.unk_token))      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_realm.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...kenize(text)         return split_tokens      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_realm.py_docs.md)

### `_is_chinese_char`

Occurrences: 2

Context: ...t:             cp = ord(char)             if self._is_chinese_char(cp):                 output.append(" ")          ...

[View in documentation](tokenization_realm.py_docs.md)

### `_run_split_on_punc`

Occurrences: 2

Context: ...cents(token)             split_tokens.extend(self._run_split_on_punc(token, never_split))          output_tokens = whi...

[View in documentation](tokenization_realm.py_docs.md)

### `_run_strip_accents`

Occurrences: 3

Context: ...s not False:                         token = self._run_strip_accents(token)                 elif self.strip_accents:  ...

[View in documentation](tokenization_realm.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...self.vocab, **self.added_tokens_encoder)      def _tokenize(self, text):         split_tokens = []         if...

[View in documentation](tokenization_realm.py_docs.md)

### `_tokenize_chinese_chars`

Occurrences: 2

Context: ...f.tokenize_chinese_chars:             text = self._tokenize_chinese_chars(text)         orig_tokens = whitespace_tokenize(t...

[View in documentation](tokenization_realm.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...cab(self):         return dict(self.vocab, **self.added_tokens_encoder)      def _tokenize(self, text):         split_to...

[View in documentation](tokenization_realm.py_docs.md)

### `all_special_tokens`

Occurrences: 1

Context: ...f.basic_tokenizer.tokenize(text, never_split=self.all_special_tokens):                 # If the token is part of the n...

[View in documentation](tokenization_realm.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_realm.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...ata = {             "input_ids": [],             "attention_mask": [],             "token_type_ids": [],         }...

[View in documentation](tokenization_realm.py_docs.md)

### `basic_tokenizer`

Occurrences: 4

Context: ...ze         if do_basic_tokenize:             self.basic_tokenizer = BasicTokenizer(                 do_lower_case=d...

[View in documentation](tokenization_realm.py_docs.md)

### `batch_encode_candidates`

Occurrences: 2

Context: ...", "").strip()         return out_string      def batch_encode_candidates(self, text, **kwargs):         r"""         Encod...

[View in documentation](tokenization_realm.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...        1. Handle additional num_candidate axis. (batch_size, num_candidates, text)             2. Always pad ...

[View in documentation](tokenization_realm.py_docs.md)

### `batch_text`

Occurrences: 2

Context: ...["padding"] = PaddingStrategy.MAX_LENGTH          batch_text = text         batch_text_pair = kwargs.pop("text...

[View in documentation](tokenization_realm.py_docs.md)

### `batch_text_pair`

Occurrences: 3

Context: ...egy.MAX_LENGTH          batch_text = text         batch_text_pair = kwargs.pop("text_pair", None)         return_te...

[View in documentation](tokenization_realm.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...output_data, tensor_type=return_tensors)      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_realm.py_docs.md)

### `candidate_text`

Occurrences: 2

Context: ..."token_type_ids": [],         }          for idx, candidate_text in enumerate(batch_text):             if batch_te...

[View in documentation](tokenization_realm.py_docs.md)

### `candidate_text_pair`

Occurrences: 3

Context: ...  if batch_text_pair is not None:                 candidate_text_pair = batch_text_pair[idx]             else:         ...

[View in documentation](tokenization_realm.py_docs.md)

### `cls_token`

Occurrences: 4

Context: ... batching sequences of different lengths.         cls_token (`str`, *optional*, defaults to `"[CLS]"`):      ...

[View in documentation](tokenization_realm.py_docs.md)

### `cls_token_id`

Occurrences: 2

Context: ... if token_ids_1 is None:             return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls ...

[View in documentation](tokenization_realm.py_docs.md)

### `collections`

Occurrences: 3

Context: ...se. """Tokenization classes for REALM."""  import collections import os import unicodedata from typing import O...

[View in documentation](tokenization_realm.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...ids_to_tokens.get(index, self.unk_token)      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_realm.py_docs.md)

### `cur_substr`

Occurrences: 4

Context: ...                 end = len(chars)                 cur_substr = None                 while start < end:        ...

[View in documentation](tokenization_realm.py_docs.md)

### `do_basic_tokenize`

Occurrences: 10

Context: ...t to lowercase the input when tokenizing.         do_basic_tokenize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_realm.py_docs.md)

### `do_lower_case`

Occurrences: 13

Context: ...          File containing the vocabulary.         do_lower_case (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_realm.py_docs.md)

### `encoded_attention_mask`

Occurrences: 3

Context: ...= encoded_candidates.get("input_ids")             encoded_attention_mask = encoded_candidates.get("attention_mask")       ...

[View in documentation](tokenization_realm.py_docs.md)

### `encoded_candidates`

Occurrences: 4

Context: ...          candidate_text_pair = None              encoded_candidates = super().__call__(candidate_text, candidate_text...

[View in documentation](tokenization_realm.py_docs.md)

### `encoded_input_ids`

Occurrences: 3

Context: ...pair, return_tensors=None, **kwargs)              encoded_input_ids = encoded_candidates.get("input_ids")            ...

[View in documentation](tokenization_realm.py_docs.md)

### `encoded_token_type_ids`

Occurrences: 3

Context: ...oded_candidates.get("attention_mask")             encoded_token_type_ids = encoded_candidates.get("token_type_ids")       ...

[View in documentation](tokenization_realm.py_docs.md)

### `filename_prefix`

Occurrences: 5

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         ind...

[View in documentation](tokenization_realm.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...          " model use `tokenizer = RealmTokenizer.from_pretrained(PRETRAINED_MODEL_NAME)`"             )         se...

[View in documentation](tokenization_realm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...mport PaddingStrategy, logging   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_realm.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 2

Context: ... + token_ids_0 + sep + token_ids_1 + sep      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_realm.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...ze(self):         return len(self.vocab)      def get_vocab(self):         return dict(self.vocab, **self.add...

[View in documentation](tokenization_realm.py_docs.md)

### `ids_to_tokens`

Occurrences: 2

Context: ... self.vocab = load_vocab(vocab_file)         self.ids_to_tokens = collections.OrderedDict([(ids, tok) for tok, id...

[View in documentation](tokenization_realm.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...ors", None)          output_data = {             "input_ids": [],             "attention_mask": [],          ...

[View in documentation](tokenization_realm.py_docs.md)

### `is_bad`

Occurrences: 3

Context: ....unk_token)                 continue              is_bad = False             start = 0             sub_tok...

[View in documentation](tokenization_realm.py_docs.md)

### `level`

Occurrences: 1

Context: ...poses. Now implemented directly at the base class level (see                 [`PreTrainedTokenizer.tokeni...

[View in documentation](tokenization_realm.py_docs.md)

### `load_vocab`

Occurrences: 2

Context: ...B_FILES_NAMES = {"vocab_file": "vocab.txt"}   def load_vocab(vocab_file):     """Loads a vocabulary file into ...

[View in documentation](tokenization_realm.py_docs.md)

### `mask_token`

Occurrences: 4

Context: ... sequence when built with special tokens.         mask_token (`str`, *optional*, defaults to `"[MASK]"`):     ...

[View in documentation](tokenization_realm.py_docs.md)

### `max_input_chars_per_word`

Occurrences: 4

Context: ...ion."""      def __init__(self, vocab, unk_token, max_input_chars_per_word=100):         self.vocab = vocab         self.unk...

[View in documentation](tokenization_realm.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...text)             2. Always pad the sequences to *max_length*.             3. Must specify *max_length* in ord...

[View in documentation](tokenization_realm.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_realm.py_docs.md)

### `never_split`

Occurrences: 27

Context: ...o do basic tokenization before WordPiece.         never_split (`Iterable`, *optional*):             Collection ...

[View in documentation](tokenization_realm.py_docs.md)

### `num_candidate`

Occurrences: 1

Context: ...   differences:              1. Handle additional num_candidate axis. (batch_size, num_candidates, text)         ...

[View in documentation](tokenization_realm.py_docs.md)

### `num_candidates`

Occurrences: 4

Context: ...andle additional num_candidate axis. (batch_size, num_candidates, text)             2. Always pad the sequences to...

[View in documentation](tokenization_realm.py_docs.md)

### `orig_tokens`

Occurrences: 2

Context: ...text = self._tokenize_chinese_chars(text)         orig_tokens = whitespace_tokenize(text)         split_tokens ...

[View in documentation](tokenization_realm.py_docs.md)

### `out_string`

Occurrences: 2

Context: ...of tokens (string) in a single string."""         out_string = " ".join(tokens).replace(" ##", "").strip()    ...

[View in documentation](tokenization_realm.py_docs.md)

### `output_data`

Occurrences: 7

Context: ...ors = kwargs.pop("return_tensors", None)          output_data = {             "input_ids": [],             "att...

[View in documentation](tokenization_realm.py_docs.md)

### `output_tokens`

Occurrences: 7

Context: ...._run_split_on_punc(token, never_split))          output_tokens = whitespace_tokenize(" ".join(split_tokens))    ...

[View in documentation](tokenization_realm.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ... of a sequence built with special tokens.         pad_token (`str`, *optional*, defaults to `"[PAD]"`):      ...

[View in documentation](tokenization_realm.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_realm.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...izer.batch_encode_candidates(text, max_length=10, return_tensors="pt")         ```"""          # Always using a fi...

[View in documentation](tokenization_realm.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...oken_ids_0)) + [1]      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_realm.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...urn [1] + ([0] * len(token_ids_0)) + [1]      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_realm.py_docs.md)

### `sep_token`

Occurrences: 4

Context: ...set to be this             token instead.         sep_token (`str`, *optional*, defaults to `"[SEP]"`):      ...

[View in documentation](tokenization_realm.py_docs.md)

### `sep_token_id`

Occurrences: 2

Context: ... return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls = [self.cls_token_id]         sep = ...

[View in documentation](tokenization_realm.py_docs.md)

### `split_tokens`

Occurrences: 8

Context: ..._encoder)      def _tokenize(self, text):         split_tokens = []         if self.do_basic_tokenize:          ...

[View in documentation](tokenization_realm.py_docs.md)

### `start_new_word`

Occurrences: 4

Context: ...         chars = list(text)         i = 0         start_new_word = True         output = []         while i < len(...

[View in documentation](tokenization_realm.py_docs.md)

### `strip_accents`

Occurrences: 12

Context: ...om/huggingface/transformers/issues/328)).         strip_accents (`bool`, *optional*):             Whether or not ...

[View in documentation](tokenization_realm.py_docs.md)

### `sub_tokens`

Occurrences: 3

Context: ... is_bad = False             start = 0             sub_tokens = []             while start < len(chars):       ...

[View in documentation](tokenization_realm.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ... != 0}          return BatchEncoding(output_data, tensor_type=return_tensors)      def build_inputs_with_specia...

[View in documentation](tokenization_realm.py_docs.md)

### `text_pair`

Occurrences: 2

Context: ...               num_candidates, text).             text_pair (`List[List[str]]`, *optional*):                 ...

[View in documentation](tokenization_realm.py_docs.md)

### `token_index`

Occurrences: 3

Context: ...coding="utf-8") as writer:             for token, token_index in sorted(self.vocab.items(), key=lambda kv: kv[1...

[View in documentation](tokenization_realm.py_docs.md)

### `token_type_ids`

Occurrences: 3

Context: ...],             "attention_mask": [],             "token_type_ids": [],         }          for idx, candidate_text ...

[View in documentation](tokenization_realm.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...unicodedata from typing import Optional  from ....tokenization_utils import PreTrainedTokenizer, _is_control, _is_punc...

[View in documentation](tokenization_realm.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...control, _is_punctuation, _is_whitespace from ....tokenization_utils_base import BatchEncoding from ....utils import Paddin...

[View in documentation](tokenization_realm.py_docs.md)

### `tokenize`

Occurrences: 8

Context: ...efaults to `True`):             Whether or not to tokenize Chinese characters.              This should like...

[View in documentation](tokenization_realm.py_docs.md)

### `tokenize_chinese_chars`

Occurrences: 11

Context: ...oken which the model will try to predict.         tokenize_chinese_chars (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_realm.py_docs.md)

### `tokenized_text`

Occurrences: 1

Context: ...le/realm-cc-news-pretrained-encoder")         >>> tokenized_text = tokenizer.batch_encode_candidates(text, max_len...

[View in documentation](tokenization_realm.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...           [issue](https://github.com/huggingface/transformers/issues/328)).         strip_accents (`bool`, *opt...

[View in documentation](tokenization_realm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ort collections import os import unicodedata from typing import Optional  from ....tokenization_utils impo...

[View in documentation](tokenization_realm.py_docs.md)

### `unicodedata`

Occurrences: 3

Context: ...or REALM."""  import collections import os import unicodedata from typing import Optional  from ....tokenizatio...

[View in documentation](tokenization_realm.py_docs.md)

### `unk_token`

Occurrences: 13

Context: ...when             `do_basic_tokenize=True`         unk_token (`str`, *optional*, defaults to `"[UNK]"`):      ...

[View in documentation](tokenization_realm.py_docs.md)

### `vocab_file`

Occurrences: 14

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt"}   def load_vocab(vocab_file):     ...

[View in documentation](tokenization_realm.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...owercase` (as in the original BERT).     """      vocab_files_names = VOCAB_FILES_NAMES      def __init__(         se...

[View in documentation](tokenization_realm.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...ic_tokenizer.do_lower_case      @property     def vocab_size(self):         return len(self.vocab)      def ge...

[View in documentation](tokenization_realm.py_docs.md)

### `whitespace_tokenize`

Occurrences: 4

Context: ...      vocab[token] = index     return vocab   def whitespace_tokenize(text):     """Runs basic whitespace cleaning and ...

[View in documentation](tokenization_realm.py_docs.md)

### `wordpiece_tokenizer`

Occurrences: 3

Context: ...accents=strip_accents,             )         self.wordpiece_tokenizer = WordpieceTokenizer(vocab=self.vocab, unk_token=...

[View in documentation](tokenization_realm.py_docs.md)

