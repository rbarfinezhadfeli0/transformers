# Keywords: tokenization_distilbert.py

**File**: `src/transformers/models/distilbert/tokenization_distilbert.py`
**Keywords extracted**: 95

---

## Keyword Index

### `BasicTokenizer`

Occurrences: 5

Context: ...asic_tokenize:             self.basic_tokenizer = BasicTokenizer(                 do_lower_case=do_lower_case,    ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `BertTokenizer`

Occurrences: 10

Context: ...d from transformers.models.bert.tokenization_bert.BertTokenizer.do_lower_case     def do_lower_case(self):       ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `DistilBertTokenizer`

Occurrences: 3

Context: ...  tokens = text.split()     return tokens   class DistilBertTokenizer(PreTrainedTokenizer):     r"""     Construct a Di...

[View in documentation](tokenization_distilbert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2018 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_distilbert.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...s import os import unicodedata from typing import Optional  from ...tokenization_utils import PreTrainedToke...

[View in documentation](tokenization_distilbert.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...ile into a dictionary."""     vocab = collections.OrderedDict()     with open(vocab_file, "r", encoding="utf-8"...

[View in documentation](tokenization_distilbert.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 4

Context: ...mport Optional  from ...tokenization_utils import PreTrainedTokenizer, _is_control, _is_punctuation, _is_whitespace fro...

[View in documentation](tokenization_distilbert.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...not os.path.isfile(vocab_file):             raise ValueError(                 f"Can't find a vocabulary file a...

[View in documentation](tokenization_distilbert.py_docs.md)

### `WordPiece`

Occurrences: 3

Context: ...""     Construct a DistilBERT tokenizer. Based on WordPiece.      This tokenizer inherits from [`PreTrainedTo...

[View in documentation](tokenization_distilbert.py_docs.md)

### `WordPieceTokenizer`

Occurrences: 1

Context: ...f a piece of text. For sub-word tokenization, see WordPieceTokenizer.          Args:             never_split (`List[st...

[View in documentation](tokenization_distilbert.py_docs.md)

### `WordpieceTokenizer`

Occurrences: 3

Context: ...             )         self.wordpiece_tokenizer = WordpieceTokenizer(vocab=self.vocab, unk_token=str(unk_token))      ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `__init__`

Occurrences: 4

Context: ..._names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_file,         do_low...

[View in documentation](tokenization_distilbert.py_docs.md)

### `_clean_text`

Occurrences: 2

Context: ...r_split else self.never_split         text = self._clean_text(text)          # This was added on November 1st, ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `_convert_id_to_token`

Occurrences: 2

Context: ...rmers.models.bert.tokenization_bert.BertTokenizer._convert_id_to_token     def _convert_id_to_token(self, index):       ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `_convert_token_to_id`

Occurrences: 2

Context: ...rmers.models.bert.tokenization_bert.BertTokenizer._convert_token_to_id     def _convert_token_to_id(self, token):       ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `_is_chinese_char`

Occurrences: 2

Context: ...t:             cp = ord(char)             if self._is_chinese_char(cp):                 output.append(" ")          ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `_run_split_on_punc`

Occurrences: 2

Context: ...cents(token)             split_tokens.extend(self._run_split_on_punc(token, never_split))          output_tokens = whi...

[View in documentation](tokenization_distilbert.py_docs.md)

### `_run_strip_accents`

Occurrences: 3

Context: ...s not False:                         token = self._run_strip_accents(token)                 elif self.strip_accents:  ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `_tokenize`

Occurrences: 2

Context: ...rmers.models.bert.tokenization_bert.BertTokenizer._tokenize     def _tokenize(self, text, split_special_token...

[View in documentation](tokenization_distilbert.py_docs.md)

### `_tokenize_chinese_chars`

Occurrences: 2

Context: ...f.tokenize_chinese_chars:             text = self._tokenize_chinese_chars(text)         # prevents treating the same charac...

[View in documentation](tokenization_distilbert.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...cab(self):         return dict(self.vocab, **self.added_tokens_encoder)      # Copied from transformers.models.bert.toke...

[View in documentation](tokenization_distilbert.py_docs.md)

### `all_special_tokens`

Occurrences: 1

Context: ....tokenize(                 text, never_split=self.all_special_tokens if not split_special_tokens else None            ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_distilbert.py_docs.md)

### `basic_tokenizer`

Occurrences: 4

Context: ...ze         if do_basic_tokenize:             self.basic_tokenizer = BasicTokenizer(                 do_lower_case=d...

[View in documentation](tokenization_distilbert.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...rmers.models.bert.tokenization_bert.BertTokenizer.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(        ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 4

Context: ...or `lowercase` (as in the original BERT).         clean_up_tokenization_spaces (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `cls_token`

Occurrences: 4

Context: ... batching sequences of different lengths.         cls_token (`str`, *optional*, defaults to `"[CLS]"`):      ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `cls_token_id`

Occurrences: 2

Context: ... if token_ids_1 is None:             return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `collections`

Occurrences: 3

Context: ...""Tokenization classes for DistilBERT."""  import collections import os import unicodedata from typing import O...

[View in documentation](tokenization_distilbert.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 2

Context: ...rmers.models.bert.tokenization_bert.BertTokenizer.convert_tokens_to_string     def convert_tokens_to_string(self, tokens):  ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `cur_substr`

Occurrences: 4

Context: ...                 end = len(chars)                 cur_substr = None                 while start < end:        ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `do_basic_tokenize`

Occurrences: 10

Context: ...t to lowercase the input when tokenizing.         do_basic_tokenize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `do_lower_case`

Occurrences: 14

Context: ...          File containing the vocabulary.         do_lower_case (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `do_split_on_punc`

Occurrences: 5

Context: ...or `lowercase` (as in the original BERT).         do_split_on_punc (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `filename_prefix`

Occurrences: 5

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         ind...

[View in documentation](tokenization_distilbert.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...     " model use `tokenizer = DistilBertTokenizer.from_pretrained(PRETRAINED_MODEL_NAME)`"             )         se...

[View in documentation](tokenization_distilbert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...e from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_distilbert.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 3

Context: ...rmers.models.bert.tokenization_bert.BertTokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_distilbert.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...rmers.models.bert.tokenization_bert.BertTokenizer.get_vocab     def get_vocab(self):         return dict(self...

[View in documentation](tokenization_distilbert.py_docs.md)

### `ids_to_tokens`

Occurrences: 2

Context: ... self.vocab = load_vocab(vocab_file)         self.ids_to_tokens = collections.OrderedDict([(ids, tok) for tok, id...

[View in documentation](tokenization_distilbert.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_distilbert.py_docs.md)

### `is_bad`

Occurrences: 3

Context: ....unk_token)                 continue              is_bad = False             start = 0             sub_tok...

[View in documentation](tokenization_distilbert.py_docs.md)

### `level`

Occurrences: 1

Context: ...poses. Now implemented directly at the base class level (see                 [`PreTrainedTokenizer.tokeni...

[View in documentation](tokenization_distilbert.py_docs.md)

### `load_vocab`

Occurrences: 3

Context: ...d from transformers.models.bert.tokenization_bert.load_vocab def load_vocab(vocab_file):     """Loads a vocabu...

[View in documentation](tokenization_distilbert.py_docs.md)

### `logging`

Occurrences: 2

Context: ..._punctuation, _is_whitespace from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_distilbert.py_docs.md)

### `mask_token`

Occurrences: 4

Context: ... sequence when built with special tokens.         mask_token (`str`, *optional*, defaults to `"[MASK]"`):     ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `max_input_chars_per_word`

Occurrences: 4

Context: ...ion."""      def __init__(self, vocab, unk_token, max_input_chars_per_word=100):         self.vocab = vocab         self.unk...

[View in documentation](tokenization_distilbert.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_distilbert.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_distilbert.py_docs.md)

### `never_split`

Occurrences: 27

Context: ...o do basic tokenization before WordPiece.         never_split (`Iterable`, *optional*):             Collection ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `orig_tokens`

Occurrences: 2

Context: ...text = unicodedata.normalize("NFC", text)         orig_tokens = whitespace_tokenize(unicode_normalized_text)   ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `out_string`

Occurrences: 2

Context: ...of tokens (string) in a single string."""         out_string = " ".join(tokens).replace(" ##", "").strip()    ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `output_tokens`

Occurrences: 7

Context: ...._run_split_on_punc(token, never_split))          output_tokens = whitespace_tokenize(" ".join(split_tokens))    ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ... of a sequence built with special tokens.         pad_token (`str`, *optional*, defaults to `"[PAD]"`):      ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_distilbert.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...zer.save_vocabulary     def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_distilbert.py_docs.md)

### `save_vocabulary`

Occurrences: 2

Context: ...rmers.models.bert.tokenization_bert.BertTokenizer.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_distilbert.py_docs.md)

### `sep_token`

Occurrences: 4

Context: ...set to be this             token instead.         sep_token (`str`, *optional*, defaults to `"[SEP]"`):      ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `sep_token_id`

Occurrences: 2

Context: ... return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls = [self.cls_token_id]         sep = ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `split_special_tokens`

Occurrences: 2

Context: ...Tokenizer._tokenize     def _tokenize(self, text, split_special_tokens=False):         split_tokens = []         if self...

[View in documentation](tokenization_distilbert.py_docs.md)

### `split_tokens`

Occurrences: 8

Context: ...(self, text, split_special_tokens=False):         split_tokens = []         if self.do_basic_tokenize:          ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `start_new_word`

Occurrences: 4

Context: ...         chars = list(text)         i = 0         start_new_word = True         output = []         while i < len(...

[View in documentation](tokenization_distilbert.py_docs.md)

### `strip_accents`

Occurrences: 12

Context: ...om/huggingface/transformers/issues/328)).         strip_accents (`bool`, *optional*):             Whether or not ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `sub_tokens`

Occurrences: 3

Context: ... is_bad = False             start = 0             sub_tokens = []             while start < len(chars):       ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `token_index`

Occurrences: 3

Context: ...coding="utf-8") as writer:             for token, token_index in sorted(self.vocab.items(), key=lambda kv: kv[1...

[View in documentation](tokenization_distilbert.py_docs.md)

### `tokenization_bert`

Occurrences: 14

Context: ...ab.txt"}   # Copied from transformers.models.bert.tokenization_bert.load_vocab def load_vocab(vocab_file):     """Loa...

[View in documentation](tokenization_distilbert.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ... unicodedata from typing import Optional  from ...tokenization_utils import PreTrainedTokenizer, _is_control, _is_punc...

[View in documentation](tokenization_distilbert.py_docs.md)

### `tokenize`

Occurrences: 8

Context: ...efaults to `True`):             Whether or not to tokenize Chinese characters.              This should like...

[View in documentation](tokenization_distilbert.py_docs.md)

### `tokenize_chinese_chars`

Occurrences: 11

Context: ...oken which the model will try to predict.         tokenize_chinese_chars (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `transformers.models.bert.tokenization_bert.BasicTokenizer`

Occurrences: 1

Context: ...+= 1         return (vocab_file,)   # Copied from transformers.models.bert.tokenization_bert.BasicTokenizer class BasicTokenizer:     """     Constructs a Ba...

[View in documentation](tokenization_distilbert.py_docs.md)

### `transformers.models.bert.tokenization_bert.BertTokenizer._convert_id_to_token`

Occurrences: 1

Context: ...elf.vocab.get(self.unk_token))      # Copied from transformers.models.bert.tokenization_bert.BertTokenizer._convert_id_to_token     def _convert_id_to_token(self, index):       ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `transformers.models.bert.tokenization_bert.BertTokenizer._convert_token_to_id`

Occurrences: 1

Context: ...t)         return split_tokens      # Copied from transformers.models.bert.tokenization_bert.BertTokenizer._convert_token_to_id     def _convert_token_to_id(self, token):       ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `transformers.models.bert.tokenization_bert.BertTokenizer._tokenize`

Occurrences: 1

Context: ..., **self.added_tokens_encoder)      # Copied from transformers.models.bert.tokenization_bert.BertTokenizer._tokenize     def _tokenize(self, text, split_special_token...

[View in documentation](tokenization_distilbert.py_docs.md)

### `transformers.models.bert.tokenization_bert.BertTokenizer.build_inputs_with_special_tokens`

Occurrences: 1

Context: ...ip()         return out_string      # Copied from transformers.models.bert.tokenization_bert.BertTokenizer.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(        ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `transformers.models.bert.tokenization_bert.BertTokenizer.convert_tokens_to_string`

Occurrences: 1

Context: ...ens.get(index, self.unk_token)      # Copied from transformers.models.bert.tokenization_bert.BertTokenizer.convert_tokens_to_string     def convert_tokens_to_string(self, tokens):  ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `transformers.models.bert.tokenization_bert.BertTokenizer.do_lower_case`

Occurrences: 1

Context: ...wargs,         )      @property     # Copied from transformers.models.bert.tokenization_bert.BertTokenizer.do_lower_case     def do_lower_case(self):         return self....

[View in documentation](tokenization_distilbert.py_docs.md)

### `transformers.models.bert.tokenization_bert.BertTokenizer.get_special_tokens_mask`

Occurrences: 1

Context: ...ds_0 + sep + token_ids_1 + sep      # Copied from transformers.models.bert.tokenization_bert.BertTokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_distilbert.py_docs.md)

### `transformers.models.bert.tokenization_bert.BertTokenizer.get_vocab`

Occurrences: 1

Context: ...        return len(self.vocab)      # Copied from transformers.models.bert.tokenization_bert.BertTokenizer.get_vocab     def get_vocab(self):         return dict(self...

[View in documentation](tokenization_distilbert.py_docs.md)

### `transformers.models.bert.tokenization_bert.BertTokenizer.save_vocabulary`

Occurrences: 1

Context: ...([0] * len(token_ids_0)) + [1]      # Copied from transformers.models.bert.tokenization_bert.BertTokenizer.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_distilbert.py_docs.md)

### `transformers.models.bert.tokenization_bert.BertTokenizer.vocab_size`

Occurrences: 1

Context: ...er.do_lower_case      @property     # Copied from transformers.models.bert.tokenization_bert.BertTokenizer.vocab_size     def vocab_size(self):         return len(self...

[View in documentation](tokenization_distilbert.py_docs.md)

### `transformers.models.bert.tokenization_bert.WordpieceTokenizer`

Occurrences: 1

Context: ...r)         return "".join(output)   # Copied from transformers.models.bert.tokenization_bert.WordpieceTokenizer class WordpieceTokenizer:     """Runs WordPiece t...

[View in documentation](tokenization_distilbert.py_docs.md)

### `transformers.models.bert.tokenization_bert.load_vocab`

Occurrences: 1

Context: ...MES = {"vocab_file": "vocab.txt"}   # Copied from transformers.models.bert.tokenization_bert.load_vocab def load_vocab(vocab_file):     """Loads a vocabu...

[View in documentation](tokenization_distilbert.py_docs.md)

### `transformers.models.bert.tokenization_bert.whitespace_tokenize`

Occurrences: 1

Context: ...b[token] = index     return vocab   # Copied from transformers.models.bert.tokenization_bert.whitespace_tokenize def whitespace_tokenize(text):     """Runs basic ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ort collections import os import unicodedata from typing import Optional  from ...tokenization_utils impor...

[View in documentation](tokenization_distilbert.py_docs.md)

### `unicode_normalized_text`

Occurrences: 2

Context: ...nicode codepoints as different characters         unicode_normalized_text = unicodedata.normalize("NFC", text)         orig...

[View in documentation](tokenization_distilbert.py_docs.md)

### `unicodedata`

Occurrences: 4

Context: ...stilBERT."""  import collections import os import unicodedata from typing import Optional  from ...tokenization...

[View in documentation](tokenization_distilbert.py_docs.md)

### `unk_token`

Occurrences: 13

Context: ...when             `do_basic_tokenize=True`         unk_token (`str`, *optional*, defaults to `"[UNK]"`):      ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `vocab_file`

Occurrences: 14

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt"}   # Copied from transformers.model...

[View in documentation](tokenization_distilbert.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...facts like             extra spaces.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_distilbert.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...rmers.models.bert.tokenization_bert.BertTokenizer.vocab_size     def vocab_size(self):         return len(self...

[View in documentation](tokenization_distilbert.py_docs.md)

### `whitespace_tokenize`

Occurrences: 5

Context: ...d from transformers.models.bert.tokenization_bert.whitespace_tokenize def whitespace_tokenize(text):     """Runs basic ...

[View in documentation](tokenization_distilbert.py_docs.md)

### `wordpiece_tokenizer`

Occurrences: 3

Context: ...accents=strip_accents,             )         self.wordpiece_tokenizer = WordpieceTokenizer(vocab=self.vocab, unk_token=...

[View in documentation](tokenization_distilbert.py_docs.md)

