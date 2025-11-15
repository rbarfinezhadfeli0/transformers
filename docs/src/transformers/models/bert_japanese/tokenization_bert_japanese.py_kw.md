# Keywords: tokenization_bert_japanese.py

**File**: `src/transformers/models/bert_japanese/tokenization_bert_japanese.py`
**Keywords extracted**: 153

---

## Keyword Index

### `AlbertTokenizer`

Occurrences: 1

Context: ...on transformers.models.albert.tokenization_albert.AlbertTokenizer.     """      def __init__(         self,        ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...              " pretrained model use `tokenizer = AutoTokenizer.from_pretrained(PRETRAINED_MODEL_NAME)`"         ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `BasicTokenizer`

Occurrences: 6

Context: ...== "basic":                 self.word_tokenizer = BasicTokenizer(                     do_lower_case=do_lower_case,...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `BertJapaneseTokenizer`

Occurrences: 2

Context: ...  tokens = text.split()     return tokens   class BertJapaneseTokenizer(PreTrainedTokenizer):     r"""     Construct a BE...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `BertTokenizer`

Occurrences: 2

Context: ...d from transformers.models.bert.tokenization_bert.BertTokenizer.build_inputs_with_special_tokens     def build_in...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `CharacterTokenizer`

Occurrences: 4

Context: ...racter":                 self.subword_tokenizer = CharacterTokenizer(vocab=self.vocab, unk_token=str(unk_token))      ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `EncodeAsPieces`

Occurrences: 1

Context: ...git():                 cur_pieces = self.sp_model.EncodeAsPieces(piece[:-1].replace(SPIECE_UNDERLINE, ""))        ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `GenericTagger`

Occurrences: 1

Context: ...}" ' + mecab_option          self.mecab = fugashi.GenericTagger(mecab_option)      def tokenize(self, text, never...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... 2018 The Google AI Language Team Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `IdToPiece`

Occurrences: 1

Context: ...           return self.subword_tokenizer.sp_model.IdToPiece(index)         return self.ids_to_tokens.get(inde...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `ImportError`

Occurrences: 5

Context: ...chipy import dictionary, tokenizer         except ImportError:             raise ImportError(                 "...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `JumanppTokenizer`

Occurrences: 6

Context: ...optional*):             Dictionary passed to the `JumanppTokenizer` constructor.     """      vocab_files_names = VO...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `MeCab`

Occurrences: 3

Context: ...cabTokenizer:     """Runs basic tokenization with MeCab morphological parser."""      def __init__(      ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `MecabTokenizer`

Occurrences: 7

Context: ...optional*):             Dictionary passed to the `MecabTokenizer` constructor.         sudachi_kwargs (`dict`, *op...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `ModuleNotFoundError`

Occurrences: 4

Context: ...   try:             import fugashi         except ModuleNotFoundError as error:             raise error.__class__(     ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...ile into a dictionary."""     vocab = collections.OrderedDict()     with open(vocab_file, "r", encoding="utf-8"...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `PieceToId`

Occurrences: 1

Context: ...           return self.subword_tokenizer.sp_model.PieceToId(token)         return self.vocab.get(token, self....

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 7

Context: ... Any, Optional  from ...tokenization_utils import PreTrainedTokenizer, _is_control, _is_punctuation, _is_whitespace fro...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...os.path.isdir(dic_dir):                     raise RuntimeError(                         "The unidic dictionary i...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `SentencePiece`

Occurrences: 2

Context: ...pm_file (`str`, *optional*):             Path to [SentencePiece](https://github.com/google/sentencepiece) file (g...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 1

Context: ... else sp_model_kwargs         self.sp_model = spm.SentencePieceProcessor(**self.sp_model_kwargs)         self.sp_model.Loa...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `SentencepieceTokenizer`

Occurrences: 2

Context: ...epiece":                 self.subword_tokenizer = SentencepieceTokenizer(vocab=self.spm_file, unk_token=str(unk_token))   ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `SplitMode`

Occurrences: 3

Context: ...            self.split_mode = tokenizer.Tokenizer.SplitMode.A         elif sudachi_split_mode == "B":        ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `SudachiPy`

Occurrences: 1

Context: ...        "See https://github.com/WorksApplications/SudachiPy for installation."             )          if suda...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `SudachiTokenizer`

Occurrences: 6

Context: ...optional*):             Dictionary passed to the `SudachiTokenizer` constructor.         jumanpp_kwargs (`dict`, *op...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...t os.path.isfile(spm_file):                 raise ValueError(                     f"Can't find a vocabulary fi...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `WordPiece`

Occurrences: 1

Context: ...ceTokenizer class WordpieceTokenizer:     """Runs WordPiece tokenization."""      def __init__(self, vocab, u...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `WordPieceTokenizer`

Occurrences: 1

Context: ...f a piece of text. For sub-word tokenization, see WordPieceTokenizer.          Args:             never_split (`List[st...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `WordpieceTokenizer`

Occurrences: 3

Context: ...dpiece":                 self.subword_tokenizer = WordpieceTokenizer(vocab=self.vocab, unk_token=str(unk_token))      ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `WorksApplications`

Occurrences: 1

Context: ...enizer. "                 "See https://github.com/WorksApplications/SudachiPy for installation."             )       ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `__getstate__`

Occurrences: 1

Context: ...se(self):         return self.lower_case      def __getstate__(self):         state = dict(self.__dict__)       ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `__init__`

Occurrences: 9

Context: ...   vocab_files_names = VOCAB_FILES_NAMES      def __init__(         self,         vocab_file,         spm_fi...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ...e["word_tokenizer"]         return state      def __setstate__(self, state):         self.__dict__ = state      ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `_clean_text`

Occurrences: 2

Context: ...r_split else self.never_split         text = self._clean_text(text)          # This was added on November 1st, ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...t(token, self.vocab.get(self.unk_token))      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...self.vocab, **self.added_tokens_encoder)      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `_is_chinese_char`

Occurrences: 2

Context: ...t:             cp = ord(char)             if self._is_chinese_char(cp):                 output.append(" ")          ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `_run_split_on_punc`

Occurrences: 2

Context: ...cents(token)             split_tokens.extend(self._run_split_on_punc(token, never_split))          output_tokens = whi...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `_run_strip_accents`

Occurrences: 3

Context: ...s not False:                         token = self._run_strip_accents(token)                 elif self.strip_accents:  ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...self.jumanpp_kwargs or {})             )      def _tokenize(self, text):         if self.do_word_tokenize:   ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `_tokenize_chinese_chars`

Occurrences: 2

Context: ...f.tokenize_chinese_chars:             text = self._tokenize_chinese_chars(text)         # prevents treating the same charac...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `added_tokens_encoder`

Occurrences: 2

Context: ...e(self.vocab_size)}             vocab.update(self.added_tokens_encoder)             return vocab         return dict(sel...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `all_special_tokens`

Occurrences: 1

Context: ...lf.word_tokenizer.tokenize(text, never_split=self.all_special_tokens)         else:             tokens = [text]       ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `apply_to_sentence`

Occurrences: 1

Context: ...      tokens = []          for mrph in self.juman.apply_to_sentence(text).morphemes:             token = mrph.text   ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...rmers.models.bert.tokenization_bert.BertTokenizer.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(        ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `cls_token`

Occurrences: 3

Context: ...token="[SEP]",         pad_token="[PAD]",         cls_token="[CLS]",         mask_token="[MASK]",         mec...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `cls_token_id`

Occurrences: 2

Context: ... if token_ids_1 is None:             return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `collections`

Occurrences: 3

Context: ... the License. """Tokenization classes."""  import collections import copy import os import unicodedata from typ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `config_path`

Occurrences: 1

Context: ...i_dictionary = dictionary.Dictionary(             config_path=sudachi_config_path, resource_dir=sudachi_resourc...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `content_spiece_model`

Occurrences: 2

Context: ...open(vocab_file, "wb") as writer:                 content_spiece_model = self.subword_tokenizer.sp_model.serialized_mode...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...ype == "sentencepiece":             vocab = {self.convert_ids_to_tokens(i): i for i in range(self.vocab_size)}           ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...ids_to_tokens.get(index, self.unk_token)      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `copy`

Occurrences: 5

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `cur_pieces`

Occurrences: 9

Context: ...] == "," and piece[-2].isdigit():                 cur_pieces = self.sp_model.EncodeAsPieces(piece[:-1].replace...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `cur_substr`

Occurrences: 4

Context: ...                 end = len(chars)                 cur_substr = None                 while start < end:        ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `dic_dir`

Occurrences: 6

Context: ...allation."                     )                  dic_dir = ipadic.DICDIR              elif mecab_dic == "u...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `dictionary`

Occurrences: 10

Context: ...ocab_file):     """Loads a vocabulary file into a dictionary."""     vocab = collections.OrderedDict()     wit...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `dictionary_and_surface`

Occurrences: 1

Context: ...surface", "normalized", "reading", "dictionary", "dictionary_and_surface", "normalized_and_surface", "normalized_nouns"]`....

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `do_basic_tokenize`

Occurrences: 2

Context: ... to lower case the input. Only has an effect when do_basic_tokenize=True.         do_word_tokenize (`bool`, *optional...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `do_lower_case`

Occurrences: 44

Context: ... extension) that contains the vocabulary.         do_lower_case (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `do_split_on_punc`

Occurrences: 5

Context: ...or `lowercase` (as in the original BERT).         do_split_on_punc (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `do_subword_tokenize`

Occurrences: 8

Context: ...         Whether to do word tokenization.         do_subword_tokenize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `do_word_tokenize`

Occurrences: 8

Context: ...as an effect when do_basic_tokenize=True.         do_word_tokenize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `filename_prefix`

Occurrences: 7

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ..." pretrained model use `tokenizer = AutoTokenizer.from_pretrained(PRETRAINED_MODEL_NAME)`"                 )       ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `fugashi`

Occurrences: 4

Context: ...= normalize_text          try:             import fugashi         except ModuleNotFoundError as error:     ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ece as spm else:     spm = None  logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 3

Context: ...rmers.models.bert.tokenization_bert.BertTokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...sp_model)         return len(self.vocab)      def get_vocab(self):         if self.subword_tokenizer_type == ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `ids_to_tokens`

Occurrences: 2

Context: ...f.vocab = load_vocab(vocab_file)             self.ids_to_tokens = collections.OrderedDict([(ids, tok) for tok, id...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `ipadic`

Occurrences: 6

Context: ...     **mecab_dic**: (*optional*) string (default "ipadic")                 Name of dictionary to be used f...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `is_bad`

Occurrences: 3

Context: ....unk_token)                 continue              is_bad = False             start = 0             sub_tok...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `is_sentencepiece_available`

Occurrences: 2

Context: ..._punctuation, _is_whitespace from ...utils import is_sentencepiece_available, is_sudachi_projection_available, logging   if is...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `is_sudachi_projection_available`

Occurrences: 2

Context: ... from ...utils import is_sentencepiece_available, is_sudachi_projection_available, logging   if is_sentencepiece_available():     i...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `jumanpp_kwargs`

Occurrences: 8

Context: ...ed to the `SudachiTokenizer` constructor.         jumanpp_kwargs (`dict`, *optional*):             Dictionary pass...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `keep_accents`

Occurrences: 4

Context: ...er_case=False,         remove_space=True,         keep_accents=True,         sp_model_kwargs: Optional[dict[str,...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `level`

Occurrences: 4

Context: ...poses. Now implemented directly at the base class level (see                 [`PreTrainedTokenizer.tokeni...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `load_vocab`

Occurrences: 3

Context: ...d from transformers.models.bert.tokenization_bert.load_vocab def load_vocab(vocab_file):     """Loads a vocabu...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `lower_case`

Occurrences: 2

Context: ...tokenizer_type = word_tokenizer_type         self.lower_case = do_lower_case         self.never_split = never_...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `mask_token`

Occurrences: 3

Context: ...token="[PAD]",         cls_token="[CLS]",         mask_token="[MASK]",         mecab_kwargs=None,         suda...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `max_input_chars_per_word`

Occurrences: 4

Context: ...ion."""      def __init__(self, vocab, unk_token, max_input_chars_per_word=100):         self.vocab = vocab         self.unk...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `mecab_dic`

Occurrences: 7

Context: ..._split=None,         normalize_text=True,         mecab_dic: Optional[str] = "unidic_lite",         mecab_opt...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `mecab_kwargs`

Occurrences: 8

Context: ...rdpiece", "character", "sentencepiece",].         mecab_kwargs (`dict`, *optional*):             Dictionary pass...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `mecab_option`

Occurrences: 8

Context: ...mecab_dic: Optional[str] = "unidic_lite",         mecab_option: Optional[str] = None,     ):         """        ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `never_split`

Occurrences: 71

Context: ...      subword_tokenizer_type="wordpiece",         never_split=None,         unk_token="[UNK]",         sep_toke...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `new_pieces`

Occurrences: 4

Context: ... self.sp_model.encode(text, out_type=str)         new_pieces = []         for piece in pieces:             if ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `normalize_text`

Occurrences: 20

Context: ...wer_case=False,         never_split=None,         normalize_text=True,         mecab_dic: Optional[str] = "unidic_...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `normalized_and_surface`

Occurrences: 1

Context: ...eading", "dictionary", "dictionary_and_surface", "normalized_and_surface", "normalized_nouns"]`.         """          self...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `normalized_nouns`

Occurrences: 1

Context: ...ctionary_and_surface", "normalized_and_surface", "normalized_nouns"]`.         """          self.do_lower_case = do_...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `orig_tokens`

Occurrences: 2

Context: ...text = unicodedata.normalize("NFC", text)         orig_tokens = whitespace_tokenize(unicode_normalized_text)   ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `out_string`

Occurrences: 2

Context: ...subword_tokenizer.sp_model.decode(tokens)         out_string = " ".join(tokens).replace(" ##", "").strip()    ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `out_type`

Occurrences: 1

Context: ...text)         pieces = self.sp_model.encode(text, out_type=str)         new_pieces = []         for piece in...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `output_tokens`

Occurrences: 11

Context: ...xt = unicodedata.normalize("NFKC", text)          output_tokens = []         for char in text:             if cha...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `pad_token`

Occurrences: 3

Context: ...token="[UNK]",         sep_token="[SEP]",         pad_token="[PAD]",         cls_token="[CLS]",         mask_...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `preprocess_text`

Occurrences: 2

Context: ...)         self.sp_model.Load(self.vocab)      def preprocess_text(self, inputs):         if self.remove_space:     ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `remove_space`

Occurrences: 4

Context: ...  unk_token,         do_lower_case=False,         remove_space=True,         keep_accents=True,         sp_model...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `resource_dir`

Occurrences: 1

Context: ...ary(             config_path=sudachi_config_path, resource_dir=sudachi_resource_dir, dict=sudachi_dict_type     ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `rhoknp`

Occurrences: 4

Context: ... trim_whitespace          try:             import rhoknp         except ImportError:             raise Imp...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `save_directory`

Occurrences: 5

Context: ...oken_ids_0)) + [1]      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...urn [1] + ([0] * len(token_ids_0)) + [1]      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `sentencepiece`

Occurrences: 16

Context: ...ing   if is_sentencepiece_available():     import sentencepiece as spm else:     spm = None  logger = logging.get...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `sep_token`

Occurrences: 3

Context: ...er_split=None,         unk_token="[UNK]",         sep_token="[SEP]",         pad_token="[PAD]",         cls_t...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `sep_token_id`

Occurrences: 2

Context: ... return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls = [self.cls_token_id]         sep = ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `serialized_model_proto`

Occurrences: 1

Context: ...nt_spiece_model = self.subword_tokenizer.sp_model.serialized_model_proto()                 writer.write(content_spiece_mod...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `sp_model`

Occurrences: 9

Context: ...e":             return len(self.subword_tokenizer.sp_model)         return len(self.vocab)      def get_voca...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `sp_model_kwargs`

Occurrences: 5

Context: ...ve_space=True,         keep_accents=True,         sp_model_kwargs: Optional[dict[str, Any]] = None,     ):         ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `split_mode`

Occurrences: 5

Context: ...   if sudachi_split_mode == "A":             self.split_mode = tokenizer.Tokenizer.SplitMode.A         elif su...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `split_tokens`

Occurrences: 6

Context: ...         if self.do_subword_tokenize:             split_tokens = [sub_token for token in tokens for sub_token in...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `spm_file`

Occurrences: 11

Context: ... VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt", "spm_file": "spiece.model"}  SPIECE_UNDERLINE = "▁"   # Cop...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `start_new_word`

Occurrences: 4

Context: ...         chars = list(text)         i = 0         start_new_word = True         output = []         while i < len(...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `strip_accents`

Occurrences: 6

Context: ...om/huggingface/transformers/issues/328)).         strip_accents (`bool`, *optional*):             Whether or not ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `sub_token`

Occurrences: 2

Context: ....do_subword_tokenize:             split_tokens = [sub_token for token in tokens for sub_token in self.subword...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `sub_tokens`

Occurrences: 3

Context: ... is_bad = False             start = 0             sub_tokens = []             while start < len(chars):       ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `subword_tokenizer`

Occurrences: 9

Context: ...kenizer_type == "wordpiece":                 self.subword_tokenizer = WordpieceTokenizer(vocab=self.vocab, unk_token=...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `subword_tokenizer_type`

Occurrences: 19

Context: ...["basic", "mecab", "sudachi", "jumanpp"].         subword_tokenizer_type (`str`, *optional*, defaults to `"wordpiece"`):  ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `sudachi_config_path`

Occurrences: 3

Context: ...ce=False,         sudachi_split_mode="A",         sudachi_config_path=None,         sudachi_resource_dir=None,         ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `sudachi_dict_type`

Occurrences: 3

Context: ...=None,         sudachi_resource_dir=None,         sudachi_dict_type="core",         sudachi_projection=None,     ):  ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `sudachi_dictionary`

Occurrences: 3

Context: ...    self.projection = sudachi_projection          sudachi_dictionary = dictionary.Dictionary(             config_path=...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `sudachi_kwargs`

Occurrences: 9

Context: ...ssed to the `MecabTokenizer` constructor.         sudachi_kwargs (`dict`, *optional*):             Dictionary pass...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `sudachi_projection`

Occurrences: 3

Context: ...r=None,         sudachi_dict_type="core",         sudachi_projection=None,     ):         """         Constructs a Sud...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `sudachi_resource_dir`

Occurrences: 3

Context: ...de="A",         sudachi_config_path=None,         sudachi_resource_dir=None,         sudachi_dict_type="core",         s...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `sudachi_split_mode`

Occurrences: 6

Context: ...text=True,         trim_whitespace=False,         sudachi_split_mode="A",         sudachi_config_path=None,         su...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `sudachipy`

Occurrences: 3

Context: ... = trim_whitespace          try:             from sudachipy import dictionary, tokenizer         except Impor...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `token_index`

Occurrences: 3

Context: ...             index = 0                 for token, token_index in sorted(self.vocab.items(), key=lambda kv: kv[1...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `tokenization_albert`

Occurrences: 1

Context: ...tokenization. Based on transformers.models.albert.tokenization_albert.AlbertTokenizer.     """      def __init__(      ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `tokenization_bert`

Occurrences: 6

Context: ...NE = "▁"   # Copied from transformers.models.bert.tokenization_bert.load_vocab def load_vocab(vocab_file):     """Loa...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...odedata from typing import Any, Optional  from ...tokenization_utils import PreTrainedTokenizer, _is_control, _is_punc...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `tokenize`

Occurrences: 15

Context: ...okenize:             tokens = self.word_tokenizer.tokenize(text, never_split=self.all_special_tokens)       ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `tokenize_chinese_chars`

Occurrences: 6

Context: ...ower_case=do_lower_case, never_split=never_split, tokenize_chinese_chars=False                 )             elif word_tok...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `tokens.`

Occurrences: 3

Context: ...               token = token.lower()              tokens.append(token)          return tokens   class Sudac...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `transformers.models.bert.tokenization_bert.BasicTokenizer`

Occurrences: 1

Context: ...ar)          return output_tokens   # Copied from transformers.models.bert.tokenization_bert.BasicTokenizer class BasicTokenizer:     """     Constructs a Ba...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `transformers.models.bert.tokenization_bert.BertTokenizer.build_inputs_with_special_tokens`

Occurrences: 1

Context: ...ip()         return out_string      # Copied from transformers.models.bert.tokenization_bert.BertTokenizer.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(        ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `transformers.models.bert.tokenization_bert.BertTokenizer.get_special_tokens_mask`

Occurrences: 1

Context: ...ds_0 + sep + token_ids_1 + sep      # Copied from transformers.models.bert.tokenization_bert.BertTokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `transformers.models.bert.tokenization_bert.WordpieceTokenizer`

Occurrences: 1

Context: ...r)         return "".join(output)   # Copied from transformers.models.bert.tokenization_bert.WordpieceTokenizer class WordpieceTokenizer:     """Runs WordPiece t...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `transformers.models.bert.tokenization_bert.load_vocab`

Occurrences: 1

Context: ...e.model"}  SPIECE_UNDERLINE = "▁"   # Copied from transformers.models.bert.tokenization_bert.load_vocab def load_vocab(vocab_file):     """Loads a vocabu...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `transformers.models.bert.tokenization_bert.whitespace_tokenize`

Occurrences: 1

Context: ...b[token] = index     return vocab   # Copied from transformers.models.bert.tokenization_bert.whitespace_tokenize def whitespace_tokenize(text):     """Runs basic ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `trim_whitespace`

Occurrences: 10

Context: ..._split=None,         normalize_text=True,         trim_whitespace=False,         sudachi_split_mode="A",         su...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ons import copy import os import unicodedata from typing import Any, Optional  from ...tokenization_utils ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `unicode_normalized_text`

Occurrences: 2

Context: ...nicode codepoints as different characters         unicode_normalized_text = unicodedata.normalize("NFC", text)         orig...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `unicodedata`

Occurrences: 10

Context: ...  import collections import copy import os import unicodedata from typing import Any, Optional  from ...tokeniz...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `unidic`

Occurrences: 8

Context: ...                     "See https://github.com/polm/unidic-lite for installation."                     )    ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `unidic_lite`

Occurrences: 5

Context: ...ze_text=True,         mecab_dic: Optional[str] = "unidic_lite",         mecab_option: Optional[str] = None,    ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `unk_token`

Occurrences: 24

Context: ...pe="wordpiece",         never_split=None,         unk_token="[UNK]",         sep_token="[SEP]",         pad_t...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `vocab_file`

Occurrences: 16

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt", "spm_file": "spiece.model"}  SPIEC...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ... the `JumanppTokenizer` constructor.     """      vocab_files_names = VOCAB_FILES_NAMES      def __init__(         se...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...       return split_tokens      @property     def vocab_size(self):         if self.subword_tokenizer_type == ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `whitespace_tokenize`

Occurrences: 5

Context: ...d from transformers.models.bert.tokenization_bert.whitespace_tokenize def whitespace_tokenize(text):     """Runs basic ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `word_tokenizer`

Occurrences: 9

Context: ...d_tokenizer_type == "basic":                 self.word_tokenizer = BasicTokenizer(                     do_lower_ca...

[View in documentation](tokenization_bert_japanese.py_docs.md)

### `word_tokenizer_type`

Occurrences: 16

Context: ...      Whether to do subword tokenization.         word_tokenizer_type (`str`, *optional*, defaults to `"basic"`):      ...

[View in documentation](tokenization_bert_japanese.py_docs.md)

