# Keywords: tokenization_roc_bert.py

**File**: `src/transformers/models/roc_bert/tokenization_roc_bert.py`
**Keywords extracted**: 193

---

## Keyword Index

### `BasicTokenizer`

Occurrences: 3

Context: ... from  transformers.models.bert.tokenization_bert.BasicTokenizer with BasicTokenizer->RoCBertBasicTokenizer class ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `BatchEncoding`

Occurrences: 9

Context: ...     ENCODE_PLUS_ADDITIONAL_KWARGS_DOCSTRING,     BatchEncoding,     EncodedInput,     EncodedInputPair,     Padd...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `BertTokenizer`

Occurrences: 6

Context: ...d from transformers.models.bert.tokenization_bert.BertTokenizer.get_vocab     def get_vocab(self):         return...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `EncodedInput`

Occurrences: 5

Context: ...DITIONAL_KWARGS_DOCSTRING,     BatchEncoding,     EncodedInput,     EncodedInputPair,     PaddingStrategy,     P...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `EncodedInputPair`

Occurrences: 2

Context: ...CSTRING,     BatchEncoding,     EncodedInput,     EncodedInputPair,     PaddingStrategy,     PreTokenizedInput,     ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 WeChatAI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ...     if return_offsets_mapping:             raise NotImplementedError(                 "return_offset_mapping is not av...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `Optional`

Occurrences: 40

Context: ...n import os import unicodedata from typing import Optional, Union  from ...tokenization_utils import PreTrai...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...ile into a dictionary."""     vocab = collections.OrderedDict()     with open(vocab_file, "r", encoding="utf-8"...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `PaddingStrategy`

Occurrences: 14

Context: ...ding,     EncodedInput,     EncodedInputPair,     PaddingStrategy,     PreTokenizedInput,     PreTokenizedInputPair...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `PreTokenizedInput`

Occurrences: 4

Context: ...t,     EncodedInputPair,     PaddingStrategy,     PreTokenizedInput,     PreTokenizedInputPair,     TensorType,     T...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `PreTokenizedInputPair`

Occurrences: 5

Context: ...,     PaddingStrategy,     PreTokenizedInput,     PreTokenizedInputPair,     TensorType,     TextInput,     TextInputPair...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 4

Context: ...ptional, Union  from ...tokenization_utils import PreTrainedTokenizer, _is_control, _is_punctuation, _is_whitespace fro...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...one deriving from "                 "transformers.PreTrainedTokenizerFast. "                 "More information on available...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `RoCBertBasicTokenizer`

Occurrences: 4

Context: ...asic_tokenize:             self.basic_tokenizer = RoCBertBasicTokenizer(                 do_lower_case=do_lower_case,    ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `RoCBertTokenizer`

Occurrences: 4

Context: ...  tokens = text.split()     return tokens   class RoCBertTokenizer(PreTrainedTokenizer):     r"""     Args:     Cons...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `RoCBertWordpieceTokenizer`

Occurrences: 3

Context: ...             )         self.wordpiece_tokenizer = RoCBertWordpieceTokenizer(vocab=self.vocab, unk_token=str(unk_token))      ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `TensorType`

Occurrences: 4

Context: ...PreTokenizedInput,     PreTokenizedInputPair,     TensorType,     TextInput,     TextInputPair,     Truncation...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `TextInput`

Occurrences: 4

Context: ...t,     PreTokenizedInputPair,     TensorType,     TextInput,     TextInputPair,     TruncationStrategy, ) fro...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `TextInputPair`

Occurrences: 2

Context: ...izedInputPair,     TensorType,     TextInput,     TextInputPair,     TruncationStrategy, ) from ...utils import a...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `TruncationStrategy`

Occurrences: 10

Context: ...TensorType,     TextInput,     TextInputPair,     TruncationStrategy, ) from ...utils import add_end_docstrings, loggi...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...t os.path.isfile(cur_file):                 raise ValueError(                     f"Can't find a vocabulary fi...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `WordPiece`

Occurrences: 3

Context: ...Args:     Construct a RoCBert tokenizer. Based on WordPiece. This tokenizer inherits from [`PreTrainedTokeniz...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `WordPieceTokenizer`

Occurrences: 1

Context: ...f a piece of text. For sub-word tokenization, see WordPieceTokenizer.          Args:             never_split (`List[st...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `WordpieceTokenizer`

Occurrences: 2

Context: ... from  transformers.models.bert.tokenization_bert.WordpieceTokenizer with WordpieceTokenizer->RoCBertWordpieceTokenize...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...   vocab_files_names = VOCAB_FILES_NAMES      def __init__(         self,         vocab_file,         word_s...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `_batch_encode_plus`

Occurrences: 1

Context: ...ng_side))          return encoded_inputs      def _batch_encode_plus(         self,         batch_text_or_text_pairs: ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `_batch_prepare_for_model`

Occurrences: 2

Context: ... second_proun_ids))          batch_outputs = self._batch_prepare_for_model(             input_ids,             batch_shape_i...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `_clean_text`

Occurrences: 2

Context: ...r_split else self.never_split         text = self._clean_text(text)          # This was added on November 1st, ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `_convert_id_to_token`

Occurrences: 2

Context: ...rmers.models.bert.tokenization_bert.BertTokenizer._convert_id_to_token     def _convert_id_to_token(self, index):       ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `_convert_token_to_id`

Occurrences: 2

Context: ...rmers.models.bert.tokenization_bert.BertTokenizer._convert_token_to_id     def _convert_token_to_id(self, token):       ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `_convert_token_to_pronunciation_id`

Occurrences: 2

Context: ...n_to_shape_id(token))         return ids      def _convert_token_to_pronunciation_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `_convert_token_to_shape_id`

Occurrences: 2

Context: ...t(token, self.vocab.get(self.unk_token))      def _convert_token_to_shape_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `_encode_plus`

Occurrences: 1

Context: ...kenize(text)         return split_tokens      def _encode_plus(         self,         text: Union[TextInput, Pre...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `_is_chinese_char`

Occurrences: 2

Context: ...t:             cp = ord(char)             if self._is_chinese_char(cp):                 output.append(" ")          ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `_pad`

Occurrences: 1

Context: ...         )          return batch_outputs      def _pad(         self,         encoded_inputs: Union[dict...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `_run_split_on_punc`

Occurrences: 2

Context: ...cents(token)             split_tokens.extend(self._run_split_on_punc(token, never_split))          output_tokens = whi...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `_run_strip_accents`

Occurrences: 3

Context: ...s not False:                         token = self._run_strip_accents(token)                 elif self.strip_accents:  ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `_tokenize`

Occurrences: 2

Context: ...rmers.models.bert.tokenization_bert.BertTokenizer._tokenize     def _tokenize(self, text, split_special_token...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `_tokenize_chinese_chars`

Occurrences: 2

Context: ...f.tokenize_chinese_chars:             text = self._tokenize_chinese_chars(text)         # prevents treating the same charac...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `add_end_docstrings`

Occurrences: 3

Context: ...r,     TruncationStrategy, ) from ...utils import add_end_docstrings, logging   logger = logging.get_logger(__name__) ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `add_special_tokens`

Occurrences: 16

Context: ...PreTokenizedInput, EncodedInput]] = None,         add_special_tokens: bool = True,         padding_strategy: PaddingSt...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...cab(self):         return dict(self.vocab, **self.added_tokens_encoder)      # Copied from transformers.models.bert.toke...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `all_special_tokens`

Occurrences: 1

Context: ....tokenize(                 text, never_split=self.all_special_tokens if not split_special_tokens else None            ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `attention_mask`

Occurrences: 8

Context: ...ask is None:             return_attention_mask = "attention_mask" in self.model_input_names          encoded_input...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `basic_tokenizer`

Occurrences: 4

Context: ...ze         if do_basic_tokenize:             self.basic_tokenizer = RoCBertBasicTokenizer(                 do_lower...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `batch_ids_pairs`

Occurrences: 3

Context: ...f _batch_prepare_for_model(         self,         batch_ids_pairs: list[Union[PreTokenizedInputPair, tuple[list[int...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `batch_outputs`

Occurrences: 13

Context: ...gth"] = len(encoded_inputs["input_ids"])          batch_outputs = BatchEncoding(             encoded_inputs, tens...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `batch_pronunciation_ids_pairs`

Occurrences: 4

Context: ...atch_shape_ids_pairs=input_shape_ids,             batch_pronunciation_ids_pairs=input_pronunciation_ids,             add_special_...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `batch_shape_ids_pairs`

Occurrences: 4

Context: ...are_for_model(             input_ids,             batch_shape_ids_pairs=input_shape_ids,             batch_pronunciation_...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `batch_text_or_text_pairs`

Occurrences: 2

Context: ...    def _batch_encode_plus(         self,         batch_text_or_text_pairs: Union[             list[TextInput],             ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 4

Context: ...f add_special_tokens:             sequence = self.build_inputs_with_special_tokens(ids, pair_ids)             token_type_ids = self....

[View in documentation](tokenization_roc_bert.py_docs.md)

### `cls_token`

Occurrences: 4

Context: ... batching sequences of different lengths.         cls_token (`str`, *optional*, defaults to `"[CLS]"`):      ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `cls_token_id`

Occurrences: 4

Context: ... token_ids_1: Optional[list[int]] = None,         cls_token_id: Optional[int] = None,         sep_token_id: Opti...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `collections`

Occurrences: 3

Context: .... """Tokenization classes for RoCBert."""  import collections import itertools import json import os import uni...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `convert_token_to_pronunciation_id`

Occurrences: 2

Context: ...g by chaining the `tokenize` and                 `convert_token_to_pronunciation_id` methods.             pair_ids (`List[int]`, *opt...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `convert_token_to_shape_id`

Occurrences: 2

Context: ...g by chaining the `tokenize` and                 `convert_token_to_shape_id` methods.             pronunciation_ids (`List[in...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `convert_tokens_to_id`

Occurrences: 2

Context: ...g by chaining the `tokenize` and                 `convert_tokens_to_id` methods.             shape_ids (`List[int]`):   ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 6

Context: ...text, **kwargs)                 tokens_ids = self.convert_tokens_to_ids(tokens)                 tokens_shape_ids = self.c...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `convert_tokens_to_pronunciation_ids`

Occurrences: 7

Context: ...s(tokens)                 tokens_proun_ids = self.convert_tokens_to_pronunciation_ids(tokens)                 return tokens_ids, tokens...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `convert_tokens_to_shape_ids`

Occurrences: 7

Context: ...s(tokens)                 tokens_shape_ids = self.convert_tokens_to_shape_ids(tokens)                 tokens_proun_ids = self.c...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 2

Context: ...rmers.models.bert.tokenization_bert.BertTokenizer.convert_tokens_to_string     def convert_tokens_to_string(self, tokens):  ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...(ids, pair_ids)             token_type_ids = self.create_token_type_ids_from_sequences(ids, pair_ids)             input_shape_ids = self...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `cur_file`

Occurrences: 3

Context: ...ccents=None,         **kwargs,     ):         for cur_file in [vocab_file, word_shape_file, word_pronunciati...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `cur_substr`

Occurrences: 4

Context: ...                 end = len(chars)                 cur_substr = None                 while start < end:        ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `do_basic_tokenize`

Occurrences: 10

Context: ...t to lowercase the input when tokenizing.         do_basic_tokenize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `do_lower_case`

Occurrences: 13

Context: ...ontaining the word => pronunciation info.         do_lower_case (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `do_split_on_punc`

Occurrences: 5

Context: ...or `lowercase` (as in the original BERT).         do_split_on_punc (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `encoded_inputs`

Occurrences: 44

Context: ...ttention_mask" in self.model_input_names          encoded_inputs = {}          # Compute the total size of the ret...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `ensure_ascii`

Occurrences: 2

Context: ...r:             json.dump(self.word_shape, writer, ensure_ascii=False, indent=4, separators=(", ", ": "))        ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `filename_prefix`

Occurrences: 7

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str, str, str]:  ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `first_ids`

Occurrences: 6

Context: ...ce/transformers/pull/2674"             )          first_ids, first_shape_ids, first_proun_ids = get_input_ids...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `first_pronunciation_ids`

Occurrences: 2

Context: ..._shape_ids = batch_shape_ids_pairs[i]             first_pronunciation_ids, second_pronunciation_ids = batch_pronunciation_i...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `first_proun_ids`

Occurrences: 4

Context: ...           )          first_ids, first_shape_ids, first_proun_ids = get_input_ids(text)         if text_pair is not...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `first_shape_ids`

Occurrences: 6

Context: ...mers/pull/2674"             )          first_ids, first_shape_ids, first_proun_ids = get_input_ids(text)         if...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...retrained model use `tokenizer = RoCBertTokenizer.from_pretrained(PRETRAINED_MODEL_NAME)`"                 )       ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `get_input_ids`

Occurrences: 6

Context: ...    **kwargs,     ) -> BatchEncoding:         def get_input_ids(text):             if isinstance(text, str):     ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt add_end_docstrings, logging   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {     "vocab_file"...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 4

Context: ...     encoded_inputs["special_tokens_mask"] = self.get_special_tokens_mask(ids, pair_ids)             else:                 ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...rmers.models.bert.tokenization_bert.BertTokenizer.get_vocab     def get_vocab(self):         return dict(self...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `ids_or_pair_ids`

Occurrences: 6

Context: ...         input_pronunciation_ids = []         for ids_or_pair_ids in batch_text_or_text_pairs:             if not i...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `ids_to_tokens`

Occurrences: 2

Context: ..._pronunciation = json.load(in_file)          self.ids_to_tokens = collections.OrderedDict([(ids, tok) for tok, id...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `in_file`

Occurrences: 4

Context: ...th open(word_shape_file, "r", encoding="utf8") as in_file:             self.word_shape = json.load(in_file)...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ...# Build output dictionary         encoded_inputs["input_ids"] = sequence         encoded_inputs["input_shape_...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `input_pronunciation_ids`

Occurrences: 9

Context: ...elf.word_shape["[UNK]"]             )             input_pronunciation_ids = self.build_inputs_with_special_tokens(         ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `input_shape_ids`

Occurrences: 9

Context: ...ype_ids_from_sequences(ids, pair_ids)             input_shape_ids = self.build_inputs_with_special_tokens(         ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `is_bad`

Occurrences: 3

Context: ....unk_token)                 continue              is_bad = False             start = 0             sub_tok...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `is_split_into_words`

Occurrences: 9

Context: ...nal[int] = None,         stride: int = 0,         is_split_into_words: bool = False,         pad_to_multiple_of: Option...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `itertools`

Occurrences: 3

Context: ...lasses for RoCBert."""  import collections import itertools import json import os import unicodedata from typ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `json`

Occurrences: 7

Context: ...t."""  import collections import itertools import json import os import unicodedata from typing import O...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `len_ids`

Occurrences: 2

Context: ...        pair = bool(pair_ids is not None)         len_ids = len(ids)         len_pair_ids = len(pair_ids) i...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `len_pair_ids`

Occurrences: 2

Context: ...s is not None)         len_ids = len(ids)         len_pair_ids = len(pair_ids) if pair else 0          if return...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `level`

Occurrences: 1

Context: ...poses. Now implemented directly at the base class level (see                 [`PreTrainedTokenizer.tokeni...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `load_vocab`

Occurrences: 3

Context: ...d from transformers.models.bert.tokenization_bert.load_vocab def load_vocab(vocab_file):     """Loads a vocabu...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `longest_first`

Occurrences: 3

Context: ... different than `None` and *truncation_strategy = longest_first* or `True`, it is not possible to return         ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `mask_token`

Occurrences: 4

Context: ... sequence when built with special tokens.         mask_token (`str`, *optional*, defaults to `"[MASK]"`):     ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `max_input_chars_per_word`

Occurrences: 4

Context: ...ion."""      def __init__(self, vocab, unk_token, max_input_chars_per_word=100):         self.vocab = vocab         self.unk...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `max_length`

Occurrences: 32

Context: ...egy = TruncationStrategy.DO_NOT_TRUNCATE,         max_length: Optional[int] = None,         stride: int = 0,  ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `model`

Occurrences: 10

Context: ...values. This is the token used when training this model with masked language             modeling. This i...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `model_input_names`

Occurrences: 6

Context: ... return_token_type_ids = "token_type_ids" in self.model_input_names         if return_attention_mask is None:        ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `needs_to_be_padded`

Occurrences: 2

Context: ...o_multiple_of) + 1) * pad_to_multiple_of          needs_to_be_padded = padding_strategy != PaddingStrategy.DO_NOT_PAD ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `never_split`

Occurrences: 27

Context: ...o do basic tokenization before WordPiece.         never_split (`Iterable`, *optional*):             Collection ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `num_special_tokens_to_add`

Occurrences: 1

Context: ...       total_len = len_ids + len_pair_ids + (self.num_special_tokens_to_add(pair=pair) if add_special_tokens else 0)         ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `num_tokens_to_remove`

Occurrences: 3

Context: ...               pair_ids=pair_ids,                 num_tokens_to_remove=total_len - max_length,                 truncatio...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `num_truncated_tokens`

Occurrences: 1

Context: ... = overflowing_tokens             encoded_inputs["num_truncated_tokens"] = total_len - max_length          # Add special...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `only_first`

Occurrences: 1

Context: ..."                 "for instance `only_second` or `only_first`."             )          # Load from model defau...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `only_second`

Occurrences: 1

Context: ...`longest_first`, "                 "for instance `only_second` or `only_first`."             )          # Load ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `orig_tokens`

Occurrences: 2

Context: ...text = unicodedata.normalize("NFC", text)         orig_tokens = whitespace_tokenize(unicode_normalized_text)   ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `out_string`

Occurrences: 2

Context: ...of tokens (string) in a single string."""         out_string = " ".join(tokens).replace(" ##", "").strip()    ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `output_tokens`

Occurrences: 7

Context: ...._run_split_on_punc(token, never_split))          output_tokens = whitespace_tokenize(" ".join(split_tokens))    ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `overflowing_tokens`

Occurrences: 4

Context: ... # Truncation: Handle max sequence length         overflowing_tokens = []         if truncation_strategy != Truncation...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `pad_to_max_length`

Occurrences: 1

Context: ...ackward compatibility for 'truncation_strategy', 'pad_to_max_length'         padding_strategy, truncation_strategy, m...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 20

Context: ...       is_split_into_words: bool = False,         pad_to_multiple_of: Optional[int] = None,         padding_side: Opti...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ... of a sequence built with special tokens.         pad_token (`str`, *optional*, defaults to `"[PAD]"`):      ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...encoded_inputs[key] = encoded_inputs[key] + [self.pad_token_id] * difference                 encoded_inputs[self...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `pad_token_type_id`

Occurrences: 2

Context: ...         encoded_inputs["token_type_ids"] + [self.pad_token_type_id] * difference                     )              ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `pad_value`

Occurrences: 2

Context: ...n(text), [0] * len(text)  # shape and proun id is pad_value             else:                 if is_split_int...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `padding_side`

Occurrences: 21

Context: ...pad_to_multiple_of: Optional[int] = None,         padding_side: Optional[str] = None,         return_tensors: Op...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `padding_strategy`

Occurrences: 13

Context: ...         add_special_tokens: bool = True,         padding_strategy: PaddingStrategy = PaddingStrategy.DO_NOT_PAD,   ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `pair_ids`

Occurrences: 25

Context: ...ape_ids,             first_proun_ids,             pair_ids=second_ids,             pair_shape_ids=second_sha...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `pair_pronunciation_ids`

Occurrences: 9

Context: ...     pair_shape_ids=second_shape_ids,             pair_pronunciation_ids=second_proun_ids,             add_special_tokens=...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `pair_shape_ids`

Occurrences: 9

Context: ...ids,             pair_ids=second_ids,             pair_shape_ids=second_shape_ids,             pair_pronunciation_...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `prepare_for_model`

Occurrences: 4

Context: ...proun_ids = None, None, None          return self.prepare_for_model(             first_ids,             first_shape_i...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `prepend_batch_axis`

Occurrences: 5

Context: ...       return_tensors=return_tensors,             prepend_batch_axis=True,             return_attention_mask=return_at...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `pronunciation_ids`

Occurrences: 7

Context: ... list[int],         shape_ids: list[int],         pronunciation_ids: list[int],         pair_ids: Optional[list[int]]...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `required_input`

Occurrences: 7

Context: ...ttention_mask" in self.model_input_names          required_input = encoded_inputs[self.model_input_names[0]]      ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `return_attention_mask`

Occurrences: 22

Context: ...rn_token_type_ids: Optional[bool] = None,         return_attention_mask: Optional[bool] = None,         return_overflowin...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `return_length`

Occurrences: 11

Context: ...    return_offsets_mapping: bool = False,         return_length: bool = False,         verbose: bool = True,     ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `return_offset_mapping`

Occurrences: 2

Context: ...      raise NotImplementedError(                 "return_offset_mapping is not available when using Python tokenizers. " ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `return_offsets_mapping`

Occurrences: 5

Context: ...return_special_tokens_mask: bool = False,         return_offsets_mapping: bool = False,         return_length: bool = Fals...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 12

Context: ...rn_attention_mask: Optional[bool] = None,         return_overflowing_tokens: bool = False,         return_special_tokens_mask...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 11

Context: ... return_overflowing_tokens: bool = False,         return_special_tokens_mask: bool = False,         return_offsets_mapping: bo...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `return_tensors`

Occurrences: 11

Context: ...      padding_side: Optional[str] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `return_token_type_ids`

Occurrences: 15

Context: ... Optional[Union[str, TensorType]] = None,         return_token_type_ids: Optional[bool] = None,         return_attention_...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `save_directory`

Occurrences: 6

Context: ...oken_ids_0)) + [1]      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...urn [1] + ([0] * len(token_ids_0)) + [1]      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `second_ids`

Occurrences: 8

Context: ...xt)         if text_pair is not None:             second_ids, second_shape_ids, second_proun_ids = get_input_i...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `second_pronunciation_ids`

Occurrences: 2

Context: ...ids_pairs[i]             first_pronunciation_ids, second_pronunciation_ids = batch_pronunciation_ids_pairs[i]             ou...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `second_proun_ids`

Occurrences: 6

Context: ...t None:             second_ids, second_shape_ids, second_proun_ids = get_input_ids(text_pair)         else:         ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `second_shape_ids`

Occurrences: 8

Context: ...if text_pair is not None:             second_ids, second_shape_ids, second_proun_ids = get_input_ids(text_pair)     ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `sep_token`

Occurrences: 4

Context: ...set to be this             token instead.         sep_token (`str`, *optional*, defaults to `"[SEP]"`):      ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `sep_token_id`

Occurrences: 4

Context: ...      cls_token_id: Optional[int] = None,         sep_token_id: Optional[int] = None,     ) -> list[int]:       ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `shape_id`

Occurrences: 2

Context: ..., token):         """Converts a token (str) in an shape_id using the shape vocab."""         return self.wor...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `shape_ids`

Occurrences: 7

Context: ...el(         self,         ids: list[int],         shape_ids: list[int],         pronunciation_ids: list[int],...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `special_tokens_mask`

Occurrences: 8

Context: ...d_special_tokens:                 encoded_inputs["special_tokens_mask"] = self.get_special_tokens_mask(ids, pair_ids)  ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `split_special_tokens`

Occurrences: 2

Context: ...Tokenizer._tokenize     def _tokenize(self, text, split_special_tokens=False):         split_tokens = []         if self...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `split_tokens`

Occurrences: 8

Context: ...(self, text, split_special_tokens=False):         split_tokens = []         if self.do_basic_tokenize:          ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `start_new_word`

Occurrences: 4

Context: ...         chars = list(text)         i = 0         start_new_word = True         output = []         while i < len(...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `strip_accents`

Occurrences: 12

Context: ...om/huggingface/transformers/issues/328)).         strip_accents (`bool`, *optional*):             Whether or not ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `sub_tokens`

Occurrences: 3

Context: ... is_bad = False             start = 0             sub_tokens = []             while start < len(chars):       ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `tensor_type`

Occurrences: 2

Context: ...puts = BatchEncoding(             encoded_inputs, tensor_type=return_tensors, prepend_batch_axis=prepend_batch_...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `text_pair`

Occurrences: 3

Context: ...tInput, PreTokenizedInput, EncodedInput],         text_pair: Optional[Union[TextInput, PreTokenizedInput, Enc...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `token_index`

Occurrences: 3

Context: ...coding="utf-8") as writer:             for token, token_index in sorted(self.vocab.items(), key=lambda kv: kv[1...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `token_type_ids`

Occurrences: 12

Context: ...ise ValueError(                 "Asking to return token_type_ids while setting add_special_tokens to False "      ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `tokenization_bert`

Occurrences: 10

Context: ...json", }   # Copied from transformers.models.bert.tokenization_bert.load_vocab def load_vocab(vocab_file):     """Loa...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...edata from typing import Optional, Union  from ...tokenization_utils import PreTrainedTokenizer, _is_control, _is_punc...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ..._control, _is_punctuation, _is_whitespace from ...tokenization_utils_base import (     ENCODE_KWARGS_DOCSTRING,     ENCODE_...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `tokenize`

Occurrences: 18

Context: ...efaults to `True`):             Whether or not to tokenize Chinese characters. This should likely be deactiv...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `tokenize_chinese_chars`

Occurrences: 11

Context: ...oken which the model will try to predict.         tokenize_chinese_chars (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `tokens_ids`

Occurrences: 12

Context: ...s = self.tokenize(text, **kwargs)                 tokens_ids = self.convert_tokens_to_ids(tokens)             ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `tokens_proun_ids`

Occurrences: 12

Context: ...nvert_tokens_to_shape_ids(tokens)                 tokens_proun_ids = self.convert_tokens_to_pronunciation_ids(tokens...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `tokens_shape_ids`

Occurrences: 12

Context: ...elf.convert_tokens_to_ids(tokens)                 tokens_shape_ids = self.convert_tokens_to_shape_ids(tokens)       ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `total_len`

Occurrences: 6

Context: ... the total size of the returned encodings         total_len = len_ids + len_pair_ids + (self.num_special_toke...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `transformers.models.bert.tokenization_bert.BasicTokenizer`

Occurrences: 1

Context: ...rd_pronunciation_file,         )   # Copied from  transformers.models.bert.tokenization_bert.BasicTokenizer with BasicTokenizer->RoCBertBasicTokenizer class ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `transformers.models.bert.tokenization_bert.BertTokenizer._convert_id_to_token`

Occurrences: 1

Context: ..._id(token))         return ids      # Copied from transformers.models.bert.tokenization_bert.BertTokenizer._convert_id_to_token     def _convert_id_to_token(self, index):       ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `transformers.models.bert.tokenization_bert.BertTokenizer._convert_token_to_id`

Occurrences: 1

Context: ...          return batch_outputs      # Copied from transformers.models.bert.tokenization_bert.BertTokenizer._convert_token_to_id     def _convert_token_to_id(self, token):       ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `transformers.models.bert.tokenization_bert.BertTokenizer._tokenize`

Occurrences: 1

Context: ..., **self.added_tokens_encoder)      # Copied from transformers.models.bert.tokenization_bert.BertTokenizer._tokenize     def _tokenize(self, text, split_special_token...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `transformers.models.bert.tokenization_bert.BertTokenizer.convert_tokens_to_string`

Occurrences: 1

Context: ...ens.get(index, self.unk_token)      # Copied from transformers.models.bert.tokenization_bert.BertTokenizer.convert_tokens_to_string     def convert_tokens_to_string(self, tokens):  ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `transformers.models.bert.tokenization_bert.BertTokenizer.get_special_tokens_mask`

Occurrences: 1

Context: ...ds_0 + sep + token_ids_1 + sep      # Copied from transformers.models.bert.tokenization_bert.BertTokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `transformers.models.bert.tokenization_bert.BertTokenizer.get_vocab`

Occurrences: 1

Context: ...        return len(self.vocab)      # Copied from transformers.models.bert.tokenization_bert.BertTokenizer.get_vocab     def get_vocab(self):         return dict(self...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `transformers.models.bert.tokenization_bert.WordpieceTokenizer`

Occurrences: 1

Context: ...)         return "".join(output)   # Copied from  transformers.models.bert.tokenization_bert.WordpieceTokenizer with WordpieceTokenizer->RoCBertWordpieceTokenize...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `transformers.models.bert.tokenization_bert.load_vocab`

Occurrences: 1

Context: ...le": "word_pronunciation.json", }   # Copied from transformers.models.bert.tokenization_bert.load_vocab def load_vocab(vocab_file):     """Loads a vocabu...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `transformers.models.bert.tokenization_bert.whitespace_tokenize`

Occurrences: 1

Context: ...b[token] = index     return vocab   # Copied from transformers.models.bert.tokenization_bert.whitespace_tokenize def whitespace_tokenize(text):     """Runs basic ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `truncate_sequences`

Occurrences: 3

Context: ...         ids, pair_ids, overflowing_tokens = self.truncate_sequences(                 ids,                 pair_ids=pa...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `truncation_strategy`

Occurrences: 18

Context: ...ingStrategy = PaddingStrategy.DO_NOT_PAD,         truncation_strategy: TruncationStrategy = TruncationStrategy.DO_NOT_T...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ols import json import os import unicodedata from typing import Optional, Union  from ...tokenization_util...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `unicode_normalized_text`

Occurrences: 2

Context: ...nicode codepoints as different characters         unicode_normalized_text = unicodedata.normalize("NFC", text)         orig...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `unicodedata`

Occurrences: 4

Context: ...ons import itertools import json import os import unicodedata from typing import Optional, Union  from ...token...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `unk_token`

Occurrences: 15

Context: ...when             `do_basic_tokenize=True`         unk_token (`str`, *optional*, defaults to `"[UNK]"`):      ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `vocab_file`

Occurrences: 13

Context: ....get_logger(__name__)  VOCAB_FILES_NAMES = {     "vocab_file": "vocab.txt",     "word_shape_file": "word_shape...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `vocab_files_names`

Occurrences: 4

Context: ...owercase` (as in the original BERT).     """      vocab_files_names = VOCAB_FILES_NAMES      def __init__(         se...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...ic_tokenizer.do_lower_case      @property     def vocab_size(self):         return len(self.vocab)      # Copi...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `whitespace_tokenize`

Occurrences: 5

Context: ...d from transformers.models.bert.tokenization_bert.whitespace_tokenize def whitespace_tokenize(text):     """Runs basic ...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `word_pronunciation`

Occurrences: 7

Context: ...word_shape.json",     "word_pronunciation_file": "word_pronunciation.json", }   # Copied from transformers.models.bert...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `word_pronunciation_file`

Occurrences: 9

Context: ...",     "word_shape_file": "word_shape.json",     "word_pronunciation_file": "word_pronunciation.json", }   # Copied from tr...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `word_shape`

Occurrences: 7

Context: ...vocab_file": "vocab.txt",     "word_shape_file": "word_shape.json",     "word_pronunciation_file": "word_pronu...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `word_shape_file`

Occurrences: 9

Context: ...LES_NAMES = {     "vocab_file": "vocab.txt",     "word_shape_file": "word_shape.json",     "word_pronunciation_file...

[View in documentation](tokenization_roc_bert.py_docs.md)

### `wordpiece_tokenizer`

Occurrences: 3

Context: ...accents=strip_accents,             )         self.wordpiece_tokenizer = RoCBertWordpieceTokenizer(vocab=self.vocab, unk...

[View in documentation](tokenization_roc_bert.py_docs.md)

