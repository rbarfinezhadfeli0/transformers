# Keywords: tokenization_deberta_v2.py

**File**: `src/transformers/models/deberta_v2/tokenization_deberta_v2.py`
**Keywords extracted**: 99

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ...ncepiece as sp  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `AutoTokenizer`

Occurrences: 1

Context: ...trained"                 " model use `tokenizer = AutoTokenizer.from_pretrained(PRETRAINED_MODEL_NAME)`"         ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `DebertaTokenizer`

Occurrences: 2

Context: ...):         logger.warning_once(             "The `DebertaTokenizer.part_of_whole_word` method is deprecated and will...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `DebertaV2Tokenizer`

Occurrences: 2

Context: ..."}   @requires(backends=("sentencepiece",)) class DebertaV2Tokenizer(PreTrainedTokenizer):     r"""     Constructs a D...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `FileNotFoundError`

Occurrences: 1

Context: ...not os.path.exists(vocab_file):             raise FileNotFoundError(f"{vocab_file} does not exist!")         spm.load...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `GetPieceSize`

Occurrences: 1

Context: ...spm.load(vocab_file)         bpe_vocab_size = spm.GetPieceSize()         # Token map         # <unk> 0+1        ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2020 Microsoft and the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `IdToPiece`

Occurrences: 3

Context: ... the vocab."""         return self._tokenizer.spm.IdToPiece(index) if index < self.vocab_size else self.unk_t...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `PieceToId`

Occurrences: 1

Context: ... the vocab."""         return self._tokenizer.spm.PieceToId(token)      def _convert_id_to_token(self, index)...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...sp  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging from ...utils.import...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `SPMTokenizer`

Occurrences: 2

Context: ...vocab_file = vocab_file         self._tokenizer = SPMTokenizer(             vocab_file, None, split_by_punct=spl...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `SentencePiece`

Occurrences: 6

Context: ...     Constructs a DeBERTa-v2 tokenizer. Based on [SentencePiece](https://github.com/google/sentencepiece).      A...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 4

Context: ..., *optional*):             Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for      ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...decode("utf-8", "ignore")     else:         raise TypeError(f"Unsupported string type: {type(text)}")   __all...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...not os.path.isfile(vocab_file):             raise ValueError(                 f"Can't find a vocabulary file a...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `__getstate__`

Occurrences: 1

Context: ...    self.special_tokens = special_tokens      def __getstate__(self):         state = self.__dict__.copy()      ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `__init__`

Occurrences: 5

Context: ...    Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for             Se...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ...state["spm"] = None         return state      def __setstate__(self, d):         self.__dict__ = d          # fo...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...urn self._tokenizer.spm.PieceToId(token)      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...   return self._tokenizer.tokenize(text)      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `_encode_as_pieces`

Occurrences: 3

Context: ...    def tokenize(self, text):         return self._encode_as_pieces(text)      def convert_ids_to_tokens(self, ids): ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `_is_control`

Occurrences: 2

Context: ...           and (_is_whitespace(list(token)[0]) or _is_control(list(token)[0]) or _is_punctuation(list(token)[0]...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `_is_punctuation`

Occurrences: 3

Context: ...list(token)[0]) or _is_control(list(token)[0]) or _is_punctuation(list(token)[0]))         ) or token in self.speci...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `_is_whitespace`

Occurrences: 2

Context: ...if (             len(token) == 1             and (_is_whitespace(list(token)[0]) or _is_control(list(token)[0]) or...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `_run_split_on_punc`

Occurrences: 2

Context: ... if self.split_by_punct:             words = self._run_split_on_punc(text)             pieces = [self.spm.encode(w, ou...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ....get_added_vocab())         return vocab      def _tokenize(self, text: str) -> list[str]:         """Take as...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `add_prefix_space`

Occurrences: 3

Context: ...xt, is_split_into_words=False, **kwargs):         add_prefix_space = kwargs.pop("add_prefix_space", False)         i...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `add_special_token`

Occurrences: 1

Context: ...can have different behaviour from our API     def add_special_token(self, token):         if token not in self.specia...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `all_special_tokens`

Occurrences: 1

Context: ...  )         self._tokenizer.special_tokens = self.all_special_tokens      @property     def vocab_size(self):         ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ..._tokens_mask(self, token_ids_0, token_ids_1=None, already_has_special_tokens=False):         """         Retrieves sequence id...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...t to lowercase the input when tokenizing.         bos_token (`string`, *optional*, defaults to `"[CLS]"`):   ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `bpe_vocab_size`

Occurrences: 3

Context: ...not exist!")         spm.load(vocab_file)         bpe_vocab_size = spm.GetPieceSize()         # Token map         ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...   return self._tokenizer.decode(tokens)      def build_inputs_with_special_tokens(self, token_ids_0, token_ids_1=None):         """...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ...g of             sequence. The token used is the `cls_token`.         eos_token (`string`, *optional*, defaul...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `cls_token_id`

Occurrences: 2

Context: ... if token_ids_1 is None:             return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...     return self._encode_as_pieces(text)      def convert_ids_to_tokens(self, ids):         tokens = []         for i in ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `convert_to_unicode`

Occurrences: 2

Context: ...def _encode_as_pieces(self, text):         text = convert_to_unicode(text)         if self.split_by_punct:            ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...ex < self.vocab_size else self.unk_token      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `current_sub_tokens`

Occurrences: 5

Context: ...t=None):         if raw_text is None:             current_sub_tokens = []             out_string = ""             prev...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `decode`

Occurrences: 5

Context: ... single string."""         return self._tokenizer.decode(tokens)      def build_inputs_with_special_tokens...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `decode_pieces`

Occurrences: 2

Context: ...+= " "                     out_string += self.spm.decode_pieces(current_sub_tokens) + token                     p...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `do_lower_case`

Occurrences: 7

Context: ...ary necessary to instantiate a tokenizer.         do_lower_case (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `enable_sampling`

Occurrences: 2

Context: ...other things,             to set:              - `enable_sampling`: Enable subword regularization.             - `n...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `encode_plus`

Occurrences: 1

Context: ...okens using the tokenizer `prepare_for_model` or `encode_plus` methods.          Args:             token_ids_0 ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...uence. The token used is the `cls_token`.         eos_token (`string`, *optional*, defaults to `"[SEP]"`):   ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `filename_prefix`

Occurrences: 6

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         ret...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...           " model use `tokenizer = AutoTokenizer.from_pretrained(PRETRAINED_MODEL_NAME)`"             )         se...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `full_path`

Occurrences: 3

Context: ...lename = filename_prefix + "-" + filename         full_path = os.path.join(path, filename)         with open(...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `get_added_vocab`

Occurrences: 1

Context: ...cab = self.vocab.copy()         vocab.update(self.get_added_vocab())         return vocab      def _tokenize(self, ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s.import_utils import requires   logger = logging.get_logger(__name__)   VOCAB_FILES_NAMES = {"vocab_file": "s...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 2

Context: ... + token_ids_0 + sep + token_ids_1 + sep      def get_special_tokens_mask(self, token_ids_0, token_ids_1=None, already_has_...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...f):         return self._tokenizer.vocab      def get_vocab(self):         vocab = self.vocab.copy()         ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `ids_to_tokens`

Occurrences: 4

Context: ...): i for i in range(bpe_vocab_size)}         self.ids_to_tokens = [spm.IdToPiece(i) for i in range(bpe_vocab_size...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...enizer from ...utils import logging from ...utils.import_utils import requires   logger = logging.get_logger(__n...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `is_bos`

Occurrences: 2

Context: ...d(token)      def part_of_whole_word(self, token, is_bos=False):         logger.warning_once(             ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `is_split_into_words`

Occurrences: 2

Context: ...[1]      def prepare_for_tokenization(self, text, is_split_into_words=False, **kwargs):         add_prefix_space = kwar...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `logging`

Occurrences: 2

Context: ...edToken, PreTrainedTokenizer from ...utils import logging from ...utils.import_utils import requires   logg...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `mask`

Occurrences: 1

Context: ...   def unk(self):         return "[UNK]"      def mask(self):         return "[MASK]"      def sym(self,...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `mask_token`

Occurrences: 4

Context: ... sequence when built with special tokens.         mask_token (`str`, *optional*, defaults to `"[MASK]"`):     ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `nbest_size`

Occurrences: 12

Context: ...g`: Enable subword regularization.             - `nbest_size`: Sampling parameters for unigram. Invalid for BP...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `out_string`

Occurrences: 5

Context: ...:             current_sub_tokens = []             out_string = ""             prev_is_special = False         ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `out_type`

Occurrences: 2

Context: ...nc(text)             pieces = [self.spm.encode(w, out_type=str) for w in words]             return [p for w ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ... of a sequence built with special tokens.         pad_token (`str`, *optional*, defaults to `"[PAD]"`):      ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `part_of_whole_word`

Occurrences: 2

Context: ...end(token)         return self.id(token)      def part_of_whole_word(self, token, is_bos=False):         logger.warnin...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` or `encode_plus` methods.          Args:        ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `prepare_for_tokenization`

Occurrences: 1

Context: ...urn [1] + ([0] * len(token_ids_0)) + [1]      def prepare_for_tokenization(self, text, is_split_into_words=False, **kwargs):...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `prev_end`

Occurrences: 6

Context: ...8")         words = []         offset = 0         prev_end = 0         for i, p in enumerate(pieces):       ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `prev_is_special`

Occurrences: 4

Context: ...kens = []             out_string = ""             prev_is_special = False             for token in tokens:         ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `raw_text`

Occurrences: 3

Context: ...s      def decode(self, tokens, start=-1, end=-1, raw_text=None):         if raw_text is None:             c...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `requires`

Occurrences: 2

Context: ... import logging from ...utils.import_utils import requires   logger = logging.get_logger(__name__)   VOCAB_F...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `save_directory`

Occurrences: 2

Context: ...urn (text, kwargs)      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...ne) -> tuple[str]:         return self._tokenizer.save_pretrained(save_directory, filename_prefix=filename_prefix) ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ..." " + text         return (text, kwargs)      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `sentencepiece`

Occurrences: 9

Context: ...codedata from typing import Any, Optional  import sentencepiece as sp  from ...tokenization_utils import AddedTok...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `sep_token`

Occurrences: 5

Context: ...d for the end of sequence. The token used is the `sep_token`.         unk_token (`str`, *optional*, defaults ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `sep_token_id`

Occurrences: 2

Context: ... return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls = [self.cls_token_id]         sep = ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `serialized_model_proto`

Occurrences: 1

Context: ..._path, "wb") as fs:             fs.write(self.spm.serialized_model_proto())         return (full_path,)   def _is_whitespa...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `sp_model_kwargs`

Occurrences: 18

Context: ...oken which the model will try to predict.         sp_model_kwargs (`dict`, *optional*):             Will be passed ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `special_tokens`

Occurrences: 8

Context: ...      **kwargs,         )         self._tokenizer.special_tokens = self.all_special_tokens      @property     def ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `split_by_punct`

Occurrences: 11

Context: ... vocab_file,         do_lower_case=False,         split_by_punct=False,         bos_token="[CLS]",         eos_tok...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `split_to_words`

Occurrences: 2

Context: ...ng.strip()         else:             words = self.split_to_words(raw_text)             word_tokens = [self.tokeniz...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `start_new_word`

Occurrences: 4

Context: ...         chars = list(text)         i = 0         start_new_word = True         output = []         while i < len(...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...ny, Optional  import sentencepiece as sp  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...ut...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `tokenize`

Occurrences: 3

Context: ...ext = text.lower()         return self._tokenizer.tokenize(text)      def _convert_token_to_id(self, token):...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...el DeBERTa."""  import os import unicodedata from typing import Any, Optional  import sentencepiece as sp ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `unicodedata`

Occurrences: 4

Context: ...ion class for model DeBERTa."""  import os import unicodedata from typing import Any, Optional  import sentence...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `unk_token`

Occurrences: 9

Context: ...uence. The token used is the `sep_token`.         unk_token (`str`, *optional*, defaults to `"[UNK]"`):      ...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `vocab`

Occurrences: 18

Context: ...    def vocab_size(self):         return len(self.vocab)      @property     def vocab(self):         retu...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `vocab_file`

Occurrences: 16

Context: ...ging.get_logger(__name__)   VOCAB_FILES_NAMES = {"vocab_file": "spm.model"}   @requires(backends=("sentencepie...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...tions for               BPE-dropout.     """      vocab_files_names = VOCAB_FILES_NAMES      def __init__(         se...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ... = self.all_special_tokens      @property     def vocab_size(self):         return len(self.vocab)      @prope...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...e_word(self, token, is_bos=False):         logger.warning_once(             "The `DebertaTokenizer.part_of_whole...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `word_end`

Occurrences: 2

Context: ...      word_start = token2words[start]             word_end = token2words[end] if end < len(tokens) else len(...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `word_start`

Occurrences: 8

Context: ...tid] = i                     tid += 1             word_start = token2words[start]             word_end = token...

[View in documentation](tokenization_deberta_v2.py_docs.md)

### `word_tokens`

Occurrences: 2

Context: ...words = self.split_to_words(raw_text)             word_tokens = [self.tokenize(w) for w in words]             t...

[View in documentation](tokenization_deberta_v2.py_docs.md)

