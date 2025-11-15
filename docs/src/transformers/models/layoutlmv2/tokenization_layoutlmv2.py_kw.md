# Keywords: tokenization_layoutlmv2.py

**File**: `src/transformers/models/layoutlmv2/tokenization_layoutlmv2.py`
**Keywords extracted**: 175

---

## Keyword Index

### `AddedToken`

Occurrences: 6

Context: ...ptional, Union  from ...tokenization_utils import AddedToken, PreTrainedTokenizer, _is_control, _is_punctuatio...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `BasicTokenizer`

Occurrences: 5

Context: ...asic_tokenize:             self.basic_tokenizer = BasicTokenizer(                 do_lower_case=do_lower_case,    ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `BatchEncoding`

Occurrences: 14

Context: ...pace from ...tokenization_utils_base import (     BatchEncoding,     EncodedInput,     PreTokenizedInput,     Tex...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `BertTokenizer`

Occurrences: 1

Context: ...trained"                 " model use `tokenizer = BertTokenizer.from_pretrained(PRETRAINED_MODEL_NAME)`"         ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `EncodedInput`

Occurrences: 2

Context: ...zation_utils_base import (     BatchEncoding,     EncodedInput,     PreTokenizedInput,     TextInput,     TextIn...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ding=utf-8 # Copyright Microsoft Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `LayoutLMv2Tokenizer`

Occurrences: 4

Context: ...dices[0]     else:         return None, 0   class LayoutLMv2Tokenizer(PreTrainedTokenizer):     r"""     Construct a La...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `NotImplementedError`

Occurrences: 3

Context: ...      Python's tokenizer, this method will raise `NotImplementedError`.             return_length  (`bool`, *optional*,...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `Optional`

Occurrences: 88

Context: ... import sys import unicodedata from typing import Optional, Union  from ...tokenization_utils import AddedTo...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...ile into a dictionary."""     vocab = collections.OrderedDict()     with open(vocab_file, "r", encoding="utf-8"...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `PaddingStrategy`

Occurrences: 23

Context: ...r,     TruncationStrategy, ) from ...utils import PaddingStrategy, TensorType, add_end_docstrings, logging   logger...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `PreTokenizedInput`

Occurrences: 15

Context: ...import (     BatchEncoding,     EncodedInput,     PreTokenizedInput,     TextInput,     TextInputPair,     Truncation...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 4

Context: ...on  from ...tokenization_utils import AddedToken, PreTrainedTokenizer, _is_control, _is_punctuation, _is_whitespace fro...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...ly available on fast tokenizers inheriting from [`PreTrainedTokenizerFast`], if using                 Python's tokenizer, t...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ble values are:                  - `'pt'`: Return PyTorch `torch.Tensor` objects.                 - `'np'`:...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `TensorType`

Occurrences: 9

Context: ...Strategy, ) from ...utils import PaddingStrategy, TensorType, add_end_docstrings, logging   logger = logging.g...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `TextInput`

Occurrences: 9

Context: ...ing,     EncodedInput,     PreTokenizedInput,     TextInput,     TextInputPair,     TruncationStrategy, ) fro...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `TextInputPair`

Occurrences: 3

Context: ...dInput,     PreTokenizedInput,     TextInput,     TextInputPair,     TruncationStrategy, ) from ...utils import P...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `TruncationStrategy`

Occurrences: 25

Context: ...nizedInput,     TextInput,     TextInputPair,     TruncationStrategy, ) from ...utils import PaddingStrategy, TensorTy...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `ValueError`

Occurrences: 12

Context: ...not os.path.isfile(vocab_file):             raise ValueError(                 f"Can't find a vocabulary file a...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `WordPiece`

Occurrences: 2

Context: ...""     Construct a LayoutLMv2 tokenizer. Based on WordPiece. [`LayoutLMv2Tokenizer`] can be used to turn word...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `WordPieceTokenizer`

Occurrences: 1

Context: ...f a piece of text. For sub-word tokenization, see WordPieceTokenizer.          Args:             never_split (`List[st...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `WordpieceTokenizer`

Occurrences: 3

Context: ...             )         self.wordpiece_tokenizer = WordpieceTokenizer(vocab=self.vocab, unk_token=str(unk_token))      ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `__call__`

Occurrences: 2

Context: ..._ENCODE_PLUS_ADDITIONAL_KWARGS_DOCSTRING)     def __call__(         self,         text: Union[TextInput, Pre...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...   vocab_files_names = VOCAB_FILES_NAMES      def __init__(         self,         vocab_file,         do_low...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `_batch_encode_plus`

Occurrences: 2

Context: ...         **kwargs,         )          return self._batch_encode_plus(             batch_text_or_text_pairs=batch_text_...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `_batch_prepare_for_model`

Occurrences: 2

Context: ...ast."             )          batch_outputs = self._batch_prepare_for_model(             batch_text_or_text_pairs=batch_text_...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `_clean_text`

Occurrences: 2

Context: ...r_split else self.never_split         text = self._clean_text(text)          # This was added on November 1st, ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...t(token, self.vocab.get(self.unk_token))      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...kenize(text)         return split_tokens      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `_encode_plus`

Occurrences: 2

Context: ...         **kwargs,         )          return self._encode_plus(             text=text,             boxes=boxes, ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `_is_chinese_char`

Occurrences: 2

Context: ...t:             cp = ord(char)             if self._is_chinese_char(cp):                 output.append(" ")          ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `_is_valid_text_input`

Occurrences: 2

Context: ...Input type checking for clearer error         def _is_valid_text_input(t):             if isinstance(t, str):           ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `_pad`

Occurrences: 1

Context: ...           overflowing_labels,         )      def _pad(         self,         encoded_inputs: Union[dict...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `_run_split_on_punc`

Occurrences: 2

Context: ...cents(token)             split_tokens.extend(self._run_split_on_punc(token, never_split))          output_tokens = whi...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `_run_strip_accents`

Occurrences: 3

Context: ...s not False:                         token = self._run_strip_accents(token)                 elif self.strip_accents:  ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...self.vocab, **self.added_tokens_encoder)      def _tokenize(self, text):         split_tokens = []         if...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `_tokenize_chinese_chars`

Occurrences: 2

Context: ...f.tokenize_chinese_chars:             text = self._tokenize_chinese_chars(text)         # prevents treating the same charac...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `add_end_docstrings`

Occurrences: 7

Context: ...from ...utils import PaddingStrategy, TensorType, add_end_docstrings, logging   logger = logging.get_logger(__name__) ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `add_special_tokens`

Occurrences: 32

Context: ...UTLMV2_ENCODE_KWARGS_DOCSTRING = r"""             add_special_tokens (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...cab(self):         return dict(self.vocab, **self.added_tokens_encoder)      def _tokenize(self, text):         split_to...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `additional_special_tokens`

Occurrences: 3

Context: ...one,         model_max_length: int = 512,         additional_special_tokens: Optional[list[str]] = None,         **kwargs,   ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `all_special_tokens`

Occurrences: 1

Context: ...f.basic_tokenizer.tokenize(text, never_split=self.all_special_tokens):                 # If the token is part of the n...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...Ds?](../glossary#token-type-ids)              - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `attribute`

Occurrences: 3

Context: ...enizer's default, defined by the `return_outputs` attribute.                  [What are token type IDs?](../g...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `basic_tokenizer`

Occurrences: 4

Context: ...ze         if do_basic_tokenize:             self.basic_tokenizer = BasicTokenizer(                 do_lower_case=d...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `batch_encode_plus`

Occurrences: 2

Context: ...ol(text_pair is not None)             return self.batch_encode_plus(                 batch_text_or_text_pairs=batch_t...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `batch_ids_pairs`

Occurrences: 1

Context: ...or overflowing tokens.          Args:             batch_ids_pairs: list of tokenized input ids or input ids pairs  ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `batch_outputs`

Occurrences: 13

Context: ....PreTrainedTokenizerFast."             )          batch_outputs = self._batch_prepare_for_model(             batc...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `batch_text_or_text_pair`

Occurrences: 4

Context: ...ip(batch_text_or_text_pairs, boxes)):             batch_text_or_text_pair, boxes_example = example             outputs = se...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `batch_text_or_text_pairs`

Occurrences: 11

Context: ... {len(text_pair)}."                 )             batch_text_or_text_pairs = list(zip(text, text_pair)) if text_pair is not ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `boxes_example`

Occurrences: 4

Context: ...ount of examples")             for words_example, boxes_example in zip(words, boxes):                 if len(word...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...", "").strip()         return out_string      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `char_end`

Occurrences: 1

Context: ...           Whether or not to return `(char_start, char_end)` for each token.                  This is only a...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `char_start`

Occurrences: 1

Context: ...lse`):                 Whether or not to return `(char_start, char_end)` for each token.                  This...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `cls_token`

Occurrences: 7

Context: ...token="[SEP]",         pad_token="[PAD]",         cls_token="[CLS]",         mask_token="[MASK]",         cls...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `cls_token_box`

Occurrences: 6

Context: ...ken="[CLS]",         mask_token="[MASK]",         cls_token_box=[0, 0, 0, 0],         sep_token_box=[1000, 1000, ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `cls_token_id`

Occurrences: 2

Context: ... if token_ids_1 is None:             return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `collections`

Occurrences: 3

Context: ... """Tokenization class for LayoutLMv2."""  import collections import os import sys import unicodedata from typi...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 4

Context: ...       # Create ids + pair_ids         ids = self.convert_tokens_to_ids(tokens)         pair_ids = self.convert_tokens_to...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...ids_to_tokens.get(index, self.unk_token)      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...(ids, pair_ids)             token_type_ids = self.create_token_type_ids_from_sequences(ids, pair_ids)             token_boxes = [self.cl...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `cur_substr`

Occurrences: 4

Context: ...                 end = len(chars)                 cur_substr = None                 while start < end:        ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `do_basic_tokenize`

Occurrences: 8

Context: ...  vocab_file,         do_lower_case=True,         do_basic_tokenize=True,         never_split=None,         unk_token...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `do_lower_case`

Occurrences: 12

Context: ...init__(         self,         vocab_file,         do_lower_case=True,         do_basic_tokenize=True,         nev...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...t is not provided.                 - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `do_not_truncate`

Occurrences: 2

Context: ...airs) is provided.                 - `False` or `'do_not_truncate'` (default): No truncation (i.e., can output batc...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `do_split_on_punc`

Occurrences: 5

Context: ...or `lowercase` (as in the original BERT).         do_split_on_punc (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `encode`

Occurrences: 2

Context: ...lts to `True`):                 Whether or not to encode the sequences with the special tokens relative to...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `encode_plus`

Occurrences: 3

Context: ...          )         else:             return self.encode_plus(                 text=text,                 text_...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `encoded_inputs`

Occurrences: 55

Context: ...ue,         **kwargs,     ) -> list[int]:         encoded_inputs = self.encode_plus(             text=text,       ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `error_msg`

Occurrences: 4

Context: ...kens_to_remove]             else:                 error_msg = (                     f"We need to remove {num_...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `file_utils`

Occurrences: 2

Context: ...r model.             padding (`bool`, `str` or [`~file_utils.PaddingStrategy`], *optional*, defaults to `False...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `filename_prefix`

Occurrences: 5

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         ind...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...           " model use `tokenizer = BertTokenizer.from_pretrained(PRETRAINED_MODEL_NAME)`"             )         se...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...e, add_end_docstrings, logging   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 3

Context: ... + token_ids_0 + sep + token_ids_1 + sep      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...ze(self):         return len(self.vocab)      def get_vocab(self):         return dict(self.vocab, **self.add...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `ids_to_tokens`

Occurrences: 2

Context: ... self.vocab = load_vocab(vocab_file)         self.ids_to_tokens = collections.OrderedDict([(ids, tok) for tok, id...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ...ing`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model.     ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `is_bad`

Occurrences: 3

Context: ....unk_token)                 continue              is_bad = False             start = 0             sub_tok...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `is_batched`

Occurrences: 4

Context: ... )          if text_pair is not None:             is_batched = isinstance(text, (list, tuple))         else:  ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `is_pair`

Occurrences: 12

Context: ...)) if text_pair is not None else text             is_pair = bool(text_pair is not None)             return ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `len_ids`

Occurrences: 2

Context: ...        pair = bool(pair_ids is not None)         len_ids = len(ids)         len_pair_ids = len(pair_ids) i...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `len_pair_ids`

Occurrences: 2

Context: ...s is not None)         len_ids = len(ids)         len_pair_ids = len(pair_ids) if pair else 0         total_len ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `level`

Occurrences: 12

Context: ...utLMv2Tokenizer`] can be used to turn words, word-level     bounding boxes and optional word labels to to...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `load_vocab`

Occurrences: 2

Context: ...the inputs (when `return_length=True`). """   def load_vocab(vocab_file):     """Loads a vocabulary file into ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `longest_first`

Occurrences: 10

Context: ... following values:                  - `True` or `'longest_first'`: Truncate to a maximum length specified with th...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `mask_token`

Occurrences: 7

Context: ...token="[PAD]",         cls_token="[CLS]",         mask_token="[MASK]",         cls_token_box=[0, 0, 0, 0],    ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `max_input_chars_per_word`

Occurrences: 4

Context: ...ion."""      def __init__(self, vocab, unk_token, max_input_chars_per_word=100):         self.vocab = vocab         self.unk...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `max_length`

Occurrences: 63

Context: ...       sequence if provided).                 - `'max_length'`: Pad to a maximum length specified with the arg...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `model`

Occurrences: 28

Context: ...quences with the special tokens relative to their model.             padding (`bool`, `str` or [`~file_ut...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `model_input_names`

Occurrences: 8

Context: ...r               if *"token_type_ids"* is in `self.model_input_names`).                [What are token type IDs?](../g...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `model_max_length`

Occurrences: 3

Context: ...e_chars=True,         strip_accents=None,         model_max_length: int = 512,         additional_special_tokens: Op...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `needs_to_be_padded`

Occurrences: 2

Context: ...o_multiple_of) + 1) * pad_to_multiple_of          needs_to_be_padded = padding_strategy != PaddingStrategy.DO_NOT_PAD ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `never_split`

Occurrences: 26

Context: ...ase=True,         do_basic_tokenize=True,         never_split=None,         unk_token="[UNK]",         sep_toke...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `num_special_tokens_to_add`

Occurrences: 1

Context: ...       total_len = len_ids + len_pair_ids + (self.num_special_tokens_to_add(pair=pair) if add_special_tokens else 0)         ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `num_tokens_to_remove`

Occurrences: 16

Context: ...s,                 labels=labels,                 num_tokens_to_remove=total_len - max_length,                 truncatio...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `num_truncated_tokens`

Occurrences: 2

Context: ...return_overflowing_tokens=True`).             - **num_truncated_tokens** -- Number of tokens truncated (when a `max_leng...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `only_first`

Occurrences: 4

Context: ... batch of pairs) is provided.                 - `'only_first'`: Truncate to a maximum length specified with th...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `only_label_first_subword`

Occurrences: 6

Context: ..., 0, 0, 0],         pad_token_label=-100,         only_label_first_subword=True,         tokenize_chinese_chars=True,       ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `only_second`

Occurrences: 4

Context: ... batch of pairs) is provided.                 - `'only_second'`: Truncate to a maximum length specified with th...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `orig_tokens`

Occurrences: 2

Context: ...text = unicodedata.normalize("NFC", text)         orig_tokens = whitespace_tokenize(unicode_normalized_text)   ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `out_string`

Occurrences: 2

Context: ...of tokens (string) in a single string."""         out_string = " ".join(tokens).replace(" ##", "").strip()    ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `output_tokens`

Occurrences: 7

Context: ...._run_split_on_punc(token, never_split))          output_tokens = whitespace_tokenize(" ".join(split_tokens))    ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `overflowing_labels`

Occurrences: 7

Context: ...= []         overflowing_token_boxes = []         overflowing_labels = []         if truncation_strategy != Truncation...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `overflowing_token_boxes`

Occurrences: 8

Context: ...ce length         overflowing_tokens = []         overflowing_token_boxes = []         overflowing_labels = []         if t...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `overflowing_tokens`

Occurrences: 9

Context: ...when `word_labels` is specified).             - **overflowing_tokens** -- List of overflowing tokens sequences (when a...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `pad_to_max_length`

Occurrences: 3

Context: ...ackward compatibility for 'truncation_strategy', 'pad_to_max_length'         padding_strategy, truncation_strategy, m...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 40

Context: ...nes the number of overlapping tokens.             pad_to_multiple_of (`int`, *optional*):                 If set will ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `pad_token`

Occurrences: 7

Context: ...token="[UNK]",         sep_token="[SEP]",         pad_token="[PAD]",         cls_token="[CLS]",         mask_...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `pad_token_box`

Occurrences: 8

Context: ...  sep_token_box=[1000, 1000, 1000, 1000],         pad_token_box=[0, 0, 0, 0],         pad_token_label=-100,      ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...lf.model_input_names[0]] = required_input + [self.pad_token_id] * difference             elif padding_side == "l...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `pad_token_label`

Occurrences: 10

Context: ...000],         pad_token_box=[0, 0, 0, 0],         pad_token_label=-100,         only_label_first_subword=True,     ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `pad_token_type_id`

Occurrences: 2

Context: ...         encoded_inputs["token_type_ids"] + [self.pad_token_type_id] * difference                     )              ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `padding_side`

Occurrences: 37

Context: ...pad_to_multiple_of: Optional[int] = None,         padding_side: Optional[str] = None,         return_tensors: Op...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `padding_strategy`

Occurrences: 20

Context: ...truncation_strategy', 'pad_to_max_length'         padding_strategy, truncation_strategy, max_length, kwargs = self._...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `pair_ids`

Occurrences: 30

Context: ...[box] * len(word_tokens))          # Create ids + pair_ids         ids = self.convert_tokens_to_ids(tokens) ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `pair_token_boxes`

Occurrences: 18

Context: ...pair_tokens = []         token_boxes = []         pair_token_boxes = []         labels = []          if text_pair is...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `pair_tokens`

Occurrences: 4

Context: ... **kwargs,         )          tokens = []         pair_tokens = []         token_boxes = []         pair_token_...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `prepare_for_model`

Occurrences: 4

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `prepend_batch_axis`

Occurrences: 5

Context: ...whole batch to tensors at the end                 prepend_batch_axis=False,                 verbose=verbose,          ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `required_input`

Occurrences: 7

Context: ...ttention_mask" in self.model_input_names          required_input = encoded_inputs[self.model_input_names[0]]      ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `return_attention_mask`

Occurrences: 39

Context: ...ype IDs?](../glossary#token-type-ids)             return_attention_mask (`bool`, *optional*):                 Whether to ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `return_length`

Occurrences: 27

Context: ...hod will raise `NotImplementedError`.             return_length  (`bool`, *optional*, defaults to `False`):      ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `return_offset_mapping`

Occurrences: 2

Context: ...      raise NotImplementedError(                 "return_offset_mapping is not available when using Python tokenizers. " ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `return_offsets_mapping`

Occurrences: 20

Context: ...turn special tokens mask information.             return_offsets_mapping (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `return_outputs`

Occurrences: 2

Context: ...the specific tokenizer's default, defined by the `return_outputs` attribute.                  [What are token type...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 30

Context: ...overflowing tokens returned when                 `return_overflowing_tokens=True` will contain some tokens from the end of th...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 27

Context: ...     of returning overflowing tokens.             return_special_tokens_mask (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `return_tensors`

Occurrences: 26

Context: ... compute capability `>= 7.5` (Volta).             return_tensors (`str` or [`~file_utils.TensorType`], *optional*)...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `return_token_type_ids`

Occurrences: 31

Context: ...US_ADDITIONAL_KWARGS_DOCSTRING = r"""             return_token_type_ids (`bool`, *optional*):                 Whether to ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...oken_ids_0)) + [1]      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...urn [1] + ([0] * len(token_ids_0)) + [1]      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `sep_token`

Occurrences: 7

Context: ...er_split=None,         unk_token="[UNK]",         sep_token="[SEP]",         pad_token="[PAD]",         cls_t...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `sep_token_box`

Occurrences: 7

Context: ...SK]",         cls_token_box=[0, 0, 0, 0],         sep_token_box=[1000, 1000, 1000, 1000],         pad_token_box=[...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `sep_token_id`

Occurrences: 2

Context: ... return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls = [self.cls_token_id]         sep = ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `special_tokens_mask`

Occurrences: 9

Context: ...return_overflowing_tokens=True`).             - **special_tokens_mask** -- List of 0s and 1s, with 1 specifying added s...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `split_tokens`

Occurrences: 8

Context: ..._encoder)      def _tokenize(self, text):         split_tokens = []         if self.do_basic_tokenize:          ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `start_new_word`

Occurrences: 4

Context: ...         chars = list(text)         i = 0         start_new_word = True         output = []         while i < len(...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `strip_accents`

Occurrences: 11

Context: ...rue,         tokenize_chinese_chars=True,         strip_accents=None,         model_max_length: int = 512,       ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `sub_tokens`

Occurrences: 3

Context: ... is_bad = False             start = 0             sub_tokens = []             while start < len(chars):       ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `subfinder`

Occurrences: 1

Context: ...icodedata.category(chr(i)).startswith("P"))   def subfinder(mylist, pattern):     matches = []     indices = ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `tensor_type`

Occurrences: 2

Context: ...     batch_outputs = BatchEncoding(batch_outputs, tensor_type=return_tensors)          return batch_outputs    ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `text_pair`

Occurrences: 34

Context: ...ist[TextInput], list[PreTokenizedInput]],         text_pair: Optional[Union[PreTokenizedInput, list[PreTokeni...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `token_boxes`

Occurrences: 18

Context: ...     tokens = []         pair_tokens = []         token_boxes = []         pair_token_boxes = []         labels...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `token_index`

Occurrences: 3

Context: ...coding="utf-8") as writer:             for token, token_index in sorted(self.vocab.items(), key=lambda kv: kv[1...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `token_type_ids`

Occurrences: 15

Context: ...ding boxes to be fed to a model.              - **token_type_ids** -- List of token type ids to be fed to a model ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `tokenization_bert`

Occurrences: 2

Context: ...d_inputs   # Copied from transformers.models.bert.tokenization_bert.BasicTokenizer class BasicTokenizer:     """     ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...edata from typing import Optional, Union  from ...tokenization_utils import AddedToken, PreTrainedTokenizer, _is_contr...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `tokenization_utils_base`

Occurrences: 3

Context: ..._control, _is_punctuation, _is_whitespace from ...tokenization_utils_base import (     BatchEncoding,     EncodedInput,    ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `tokenize`

Occurrences: 15

Context: ...rnings.             **kwargs: passed to the `self.tokenize()` method          Return:             [`BatchEnc...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `tokenize_chinese_chars`

Occurrences: 10

Context: ...0,         only_label_first_subword=True,         tokenize_chinese_chars=True,         strip_accents=None,         model_m...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `total_len`

Occurrences: 4

Context: ...n_pair_ids = len(pair_ids) if pair else 0         total_len = len_ids + len_pair_ids + (self.num_special_toke...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `transformers.models.bert.tokenization_bert.BasicTokenizer`

Occurrences: 1

Context: ...))          return encoded_inputs   # Copied from transformers.models.bert.tokenization_bert.BasicTokenizer class BasicTokenizer:     """     Constructs a Ba...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `transformers.models.bert.tokenization_bert.WordpieceTokenizer`

Occurrences: 1

Context: ...r)         return "".join(output)   # Copied from transformers.models.bert.tokenization_bert.WordpieceTokenizer class WordpieceTokenizer:     """Runs WordPiece t...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `truncate_sequences`

Occurrences: 2

Context: ...         overflowing_labels,             ) = self.truncate_sequences(                 ids,                 token_boxes...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `truncation_strategy`

Occurrences: 35

Context: ...batch                 of pairs) is provided with `truncation_strategy = longest_first` or `True`, an error is raised in...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ions import os import sys import unicodedata from typing import Optional, Union  from ...tokenization_util...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `unicode_normalized_text`

Occurrences: 2

Context: ...nicode codepoints as different characters         unicode_normalized_text = unicodedata.normalize("NFC", text)         orig...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `unicodedata`

Occurrences: 5

Context: ..."  import collections import os import sys import unicodedata from typing import Optional, Union  from ...token...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `unk_token`

Occurrences: 16

Context: ..._tokenize=True,         never_split=None,         unk_token="[UNK]",         sep_token="[SEP]",         pad_t...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `vocab_file`

Occurrences: 13

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt"}   LAYOUTLMV2_ENCODE_KWARGS_DOCSTRI...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...es into token-level bounding boxes.      """      vocab_files_names = VOCAB_FILES_NAMES      def __init__(         se...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...ic_tokenizer.do_lower_case      @property     def vocab_size(self):         return len(self.vocab)      def ge...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `whitespace_tokenize`

Occurrences: 4

Context: ...      vocab[token] = index     return vocab   def whitespace_tokenize(text):     """Runs basic whitespace cleaning and ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `window_len`

Occurrences: 7

Context: ... len(ids) > num_tokens_to_remove:                 window_len = min(len(ids), stride + num_tokens_to_remove)   ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `word_labels`

Occurrences: 30

Context: ...** -- List of labels to be fed to a model. (when `word_labels` is specified).             - **overflowing_token...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `word_tokens`

Occurrences: 11

Context: ...                     continue                     word_tokens = self.tokenize(word)                     tokens....

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `wordpiece_tokenizer`

Occurrences: 3

Context: ...accents=strip_accents,             )         self.wordpiece_tokenizer = WordpieceTokenizer(vocab=self.vocab, unk_token=...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

### `words_example`

Occurrences: 2

Context: ...for an equal amount of examples")             for words_example, boxes_example in zip(words, boxes):             ...

[View in documentation](tokenization_layoutlmv2.py_docs.md)

