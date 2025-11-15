# Keywords: tokenization_mpnet.py

**File**: `src/transformers/models/mpnet/tokenization_mpnet.py`
**Keywords extracted**: 87

---

## Keyword Index

### `AddedToken`

Occurrences: 8

Context: ...mport Optional  from ...tokenization_utils import AddedToken, PreTrainedTokenizer, _is_control, _is_punctuatio...

[View in documentation](tokenization_mpnet.py_docs.md)

### `AutoTokenizer`

Occurrences: 1

Context: ...trained"                 " model use `tokenizer = AutoTokenizer.from_pretrained(PRETRAINED_MODEL_NAME)`"         ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `BasicTokenizer`

Occurrences: 5

Context: ...asic_tokenize:             self.basic_tokenizer = BasicTokenizer(                 do_lower_case=do_lower_case,    ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `BertTokenizer`

Occurrences: 1

Context: ...zer):     """      This tokenizer inherits from [`BertTokenizer`] which contains most of the methods. Users shoul...

[View in documentation](tokenization_mpnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2018 The HuggingFace Inc. team, Microsoft Corporation. # Copyright (c)...

[View in documentation](tokenization_mpnet.py_docs.md)

### `MPNetTokenizer`

Occurrences: 2

Context: ...  tokens = text.split()     return tokens   class MPNetTokenizer(PreTrainedTokenizer):     """      This tokenizer...

[View in documentation](tokenization_mpnet.py_docs.md)

### `Optional`

Occurrences: 8

Context: ...s import os import unicodedata from typing import Optional  from ...tokenization_utils import AddedToken, Pr...

[View in documentation](tokenization_mpnet.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...ile into a dictionary."""     vocab = collections.OrderedDict()     with open(vocab_file, "r", encoding="utf-8"...

[View in documentation](tokenization_mpnet.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...al  from ...tokenization_utils import AddedToken, PreTrainedTokenizer, _is_control, _is_punctuation, _is_whitespace fro...

[View in documentation](tokenization_mpnet.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...not os.path.isfile(vocab_file):             raise ValueError(                 f"Can't find a vocabulary file a...

[View in documentation](tokenization_mpnet.py_docs.md)

### `WordPiece`

Occurrences: 2

Context: ...   Whether or not to do basic tokenization before WordPiece.         never_split (`Iterable`, *optional*):   ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `WordPieceTokenizer`

Occurrences: 1

Context: ...f a piece of text. For sub-word tokenization, see WordPieceTokenizer.          Args:             never_split (`List[st...

[View in documentation](tokenization_mpnet.py_docs.md)

### `WordpieceTokenizer`

Occurrences: 3

Context: ...             )         self.wordpiece_tokenizer = WordpieceTokenizer(vocab=self.vocab, unk_token=str(unk_token))      ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `__init__`

Occurrences: 4

Context: ..._names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_file,         do_low...

[View in documentation](tokenization_mpnet.py_docs.md)

### `_clean_text`

Occurrences: 2

Context: ...r_split else self.never_split         text = self._clean_text(text)          # This was added on November 1st, ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...t(token, self.vocab.get(self.unk_token))      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...kenize(text)         return split_tokens      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_mpnet.py_docs.md)

### `_is_chinese_char`

Occurrences: 2

Context: ...t:             cp = ord(char)             if self._is_chinese_char(cp):                 output.append(" ")          ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `_run_split_on_punc`

Occurrences: 2

Context: ...cents(token)             split_tokens.extend(self._run_split_on_punc(token, never_split))          output_tokens = whi...

[View in documentation](tokenization_mpnet.py_docs.md)

### `_run_strip_accents`

Occurrences: 3

Context: ...s not False:                         token = self._run_strip_accents(token)                 elif self.strip_accents:  ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ....update(self.vocab)         return vocab      def _tokenize(self, text):         split_tokens = []         if...

[View in documentation](tokenization_mpnet.py_docs.md)

### `_tokenize_chinese_chars`

Occurrences: 2

Context: ...f.tokenize_chinese_chars:             text = self._tokenize_chinese_chars(text)         # prevents treating the same charac...

[View in documentation](tokenization_mpnet.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...ex in the fast saved version         vocab = self.added_tokens_encoder.copy()         vocab.update(self.vocab)         r...

[View in documentation](tokenization_mpnet.py_docs.md)

### `all_special_tokens`

Occurrences: 1

Context: ...f.basic_tokenizer.tokenize(text, never_split=self.all_special_tokens):                 # If the token is part of the n...

[View in documentation](tokenization_mpnet.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_mpnet.py_docs.md)

### `basic_tokenizer`

Occurrences: 4

Context: ...ze         if do_basic_tokenize:             self.basic_tokenizer = BasicTokenizer(                 do_lower_case=d...

[View in documentation](tokenization_mpnet.py_docs.md)

### `bos_token`

Occurrences: 8

Context: ...when             `do_basic_tokenize=True`         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...", "").strip()         return out_string      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_mpnet.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 4

Context: ...or `lowercase` (as in the original BERT).         clean_up_tokenization_spaces (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `cls_token`

Occurrences: 9

Context: ...g of             sequence. The token used is the `cls_token`.              </Tip>          eos_token (`str`, ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `cls_token_id`

Occurrences: 3

Context: ... if token_ids_1 is None:             return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `collections`

Occurrences: 3

Context: ...se. """Tokenization classes for MPNet."""  import collections import os import unicodedata from typing import O...

[View in documentation](tokenization_mpnet.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...ids_to_tokens.get(index, self.unk_token)      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 1

Context: ... [1, 1] + ([0] * len(token_ids_1)) + [1]      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_mpnet.py_docs.md)

### `cur_substr`

Occurrences: 4

Context: ...                 end = len(chars)                 cur_substr = None                 while start < end:        ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `do_basic_tokenize`

Occurrences: 10

Context: ...t to lowercase the input when tokenizing.         do_basic_tokenize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `do_lower_case`

Occurrences: 13

Context: ...             Path to the vocabulary file.         do_lower_case (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `do_split_on_punc`

Occurrences: 5

Context: ...or `lowercase` (as in the original BERT).         do_split_on_punc (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `eos_token`

Occurrences: 8

Context: ... is the `cls_token`.              </Tip>          eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `filename_prefix`

Occurrences: 5

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         ind...

[View in documentation](tokenization_mpnet.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...           " model use `tokenizer = AutoTokenizer.from_pretrained(PRETRAINED_MODEL_NAME)`"             )         se...

[View in documentation](tokenization_mpnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...e from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_mpnet.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 2

Context: ...en_ids_0 + sep + sep + token_ids_1 + sep      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_mpnet.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...ze(self):         return len(self.vocab)      def get_vocab(self):         # "<mask>" is part of the vocab, b...

[View in documentation](tokenization_mpnet.py_docs.md)

### `ids_to_tokens`

Occurrences: 2

Context: ... self.vocab = load_vocab(vocab_file)         self.ids_to_tokens = collections.OrderedDict([(ids, tok) for tok, id...

[View in documentation](tokenization_mpnet.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_mpnet.py_docs.md)

### `is_bad`

Occurrences: 3

Context: ....unk_token)                 continue              is_bad = False             start = 0             sub_tok...

[View in documentation](tokenization_mpnet.py_docs.md)

### `level`

Occurrences: 1

Context: ...poses. Now implemented directly at the base class level (see                 [`PreTrainedTokenizer.tokeni...

[View in documentation](tokenization_mpnet.py_docs.md)

### `load_vocab`

Occurrences: 2

Context: ...B_FILES_NAMES = {"vocab_file": "vocab.txt"}   def load_vocab(vocab_file):     """Loads a vocabulary file into ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `logging`

Occurrences: 2

Context: ..._punctuation, _is_whitespace from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_mpnet.py_docs.md)

### `mask_token`

Occurrences: 8

Context: ... batching sequences of different lengths.         mask_token (`str`, *optional*, defaults to `"<mask>"`):     ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `max_input_chars_per_word`

Occurrences: 4

Context: ...ion."""      def __init__(self, vocab, unk_token, max_input_chars_per_word=100):         self.vocab = vocab         self.unk...

[View in documentation](tokenization_mpnet.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_mpnet.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_mpnet.py_docs.md)

### `never_split`

Occurrences: 27

Context: ...o do basic tokenization before WordPiece.         never_split (`Iterable`, *optional*):             Collection ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `orig_tokens`

Occurrences: 2

Context: ...text = unicodedata.normalize("NFC", text)         orig_tokens = whitespace_tokenize(unicode_normalized_text)   ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `out_string`

Occurrences: 2

Context: ...of tokens (string) in a single string."""         out_string = " ".join(tokens).replace(" ##", "").strip()    ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `output_tokens`

Occurrences: 7

Context: ...._run_split_on_punc(token, never_split))          output_tokens = whitespace_tokenize(" ".join(split_tokens))    ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `pad_token`

Occurrences: 8

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` methods.          Args:             token_ids_0 ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...ids_1 + sep) * [0]      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_mpnet.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...0 + sep + sep + token_ids_1 + sep) * [0]      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_mpnet.py_docs.md)

### `sep_token`

Occurrences: 9

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          sep_token (`str`, ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `sep_token_id`

Occurrences: 3

Context: ... return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls = [self.cls_token_id]         sep = ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `split_tokens`

Occurrences: 8

Context: ...urn vocab      def _tokenize(self, text):         split_tokens = []         if self.do_basic_tokenize:          ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `start_new_word`

Occurrences: 4

Context: ...         chars = list(text)         i = 0         start_new_word = True         output = []         while i < len(...

[View in documentation](tokenization_mpnet.py_docs.md)

### `strip_accents`

Occurrences: 12

Context: ...om/huggingface/transformers/issues/328)).         strip_accents (`bool`, *optional*):             Whether or not ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `sub_tokens`

Occurrences: 3

Context: ... is_bad = False             start = 0             sub_tokens = []             while start < len(chars):       ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `token_index`

Occurrences: 3

Context: ...coding="utf-8") as writer:             for token, token_index in sorted(self.vocab.items(), key=lambda kv: kv[1...

[View in documentation](tokenization_mpnet.py_docs.md)

### `tokenization_bert`

Occurrences: 2

Context: ...b_file,)   # Copied from transformers.models.bert.tokenization_bert.BasicTokenizer class BasicTokenizer:     """     ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ... unicodedata from typing import Optional  from ...tokenization_utils import AddedToken, PreTrainedTokenizer, _is_contr...

[View in documentation](tokenization_mpnet.py_docs.md)

### `tokenize`

Occurrences: 8

Context: ...efaults to `True`):             Whether or not to tokenize Chinese characters.              This should like...

[View in documentation](tokenization_mpnet.py_docs.md)

### `tokenize_chinese_chars`

Occurrences: 11

Context: ...oken which the model will try to predict.         tokenize_chinese_chars (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `transformers.models.bert.tokenization_bert.BasicTokenizer`

Occurrences: 1

Context: ...+= 1         return (vocab_file,)   # Copied from transformers.models.bert.tokenization_bert.BasicTokenizer class BasicTokenizer:     """     Constructs a Ba...

[View in documentation](tokenization_mpnet.py_docs.md)

### `transformers.models.bert.tokenization_bert.WordpieceTokenizer`

Occurrences: 1

Context: ...r)         return "".join(output)   # Copied from transformers.models.bert.tokenization_bert.WordpieceTokenizer class WordpieceTokenizer:     """Runs WordPiece t...

[View in documentation](tokenization_mpnet.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ort collections import os import unicodedata from typing import Optional  from ...tokenization_utils impor...

[View in documentation](tokenization_mpnet.py_docs.md)

### `unicode_normalized_text`

Occurrences: 2

Context: ...nicode codepoints as different characters         unicode_normalized_text = unicodedata.normalize("NFC", text)         orig...

[View in documentation](tokenization_mpnet.py_docs.md)

### `unicodedata`

Occurrences: 4

Context: ...or MPNet."""  import collections import os import unicodedata from typing import Optional  from ...tokenization...

[View in documentation](tokenization_mpnet.py_docs.md)

### `unk_token`

Occurrences: 17

Context: ... sequence when built with special tokens.         unk_token (`str`, *optional*, defaults to `"[UNK]"`):      ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `vocab_file`

Occurrences: 14

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt"}   def load_vocab(vocab_file):     ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...facts like             extra spaces.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_mpnet.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...ic_tokenizer.do_lower_case      @property     def vocab_size(self):         return len(self.vocab)      def ge...

[View in documentation](tokenization_mpnet.py_docs.md)

### `whitespace_tokenize`

Occurrences: 4

Context: ...      vocab[token] = index     return vocab   def whitespace_tokenize(text):     """Runs basic whitespace cleaning and ...

[View in documentation](tokenization_mpnet.py_docs.md)

### `wordpiece_tokenizer`

Occurrences: 3

Context: ...accents=strip_accents,             )         self.wordpiece_tokenizer = WordpieceTokenizer(vocab=self.vocab, unk_token=...

[View in documentation](tokenization_mpnet.py_docs.md)

