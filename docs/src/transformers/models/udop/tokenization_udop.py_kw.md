# Keywords: tokenization_udop.py

**File**: `src/transformers/models/udop/tokenization_udop.py`
**Keywords extracted**: 190

---

## Keyword Index

### `AddedToken`

Occurrences: 5

Context: ...izer from ...tokenization_utils_base import (     AddedToken,     BatchEncoding,     EncodedInput,     PreToke...

[View in documentation](tokenization_udop.py_docs.md)

### `BatchEncoding`

Occurrences: 15

Context: ...enization_utils_base import (     AddedToken,     BatchEncoding,     EncodedInput,     PreTokenizedInput,     Tex...

[View in documentation](tokenization_udop.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 1

Context: ...ch is the `ignore_index` of PyTorch's             CrossEntropyLoss.         only_label_first_subword (`bool`, *optio...

[View in documentation](tokenization_udop.py_docs.md)

### `EncodedInput`

Occurrences: 4

Context: ...e import (     AddedToken,     BatchEncoding,     EncodedInput,     PreTokenizedInput,     TextInput,     TextIn...

[View in documentation](tokenization_udop.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_udop.py_docs.md)

### `IdToPiece`

Occurrences: 1

Context: ... using the vocab."""         return self.sp_model.IdToPiece(index)      # Copied from transformers.models.t5....

[View in documentation](tokenization_udop.py_docs.md)

### `NotImplementedError`

Occurrences: 3

Context: ...      Python's tokenizer, this method will raise `NotImplementedError`.             return_length  (`bool`, *optional*,...

[View in documentation](tokenization_udop.py_docs.md)

### `PaddingStrategy`

Occurrences: 23

Context: ...r,     TruncationStrategy, ) from ...utils import PaddingStrategy, TensorType, add_end_docstrings, logging from ......

[View in documentation](tokenization_udop.py_docs.md)

### `PreTokenizedInput`

Occurrences: 23

Context: ...edToken,     BatchEncoding,     EncodedInput,     PreTokenizedInput,     TextInput,     TextInputPair,     Truncation...

[View in documentation](tokenization_udop.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...cepiece as spm  from ...tokenization_utils import PreTrainedTokenizer from ...tokenization_utils_base import (     Adde...

[View in documentation](tokenization_udop.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...ly available on fast tokenizers inheriting from [`PreTrainedTokenizerFast`], if using                 Python's tokenizer, t...

[View in documentation](tokenization_udop.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ble values are:                  - `'pt'`: Return PyTorch `torch.Tensor` objects.                 - `'np'`:...

[View in documentation](tokenization_udop.py_docs.md)

### `SentencePiece`

Occurrences: 3

Context: ...XLMTokenizer`] and [`T5Tokenizer`]. Based on     [SentencePiece](https://github.com/google/sentencepiece).      T...

[View in documentation](tokenization_udop.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 4

Context: ..., *optional*):             Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for      ...

[View in documentation](tokenization_udop.py_docs.md)

### `T5Tokenizer`

Occurrences: 17

Context: ..."""     Adapted from [`LayoutXLMTokenizer`] and [`T5Tokenizer`]. Based on     [SentencePiece](https://github.co...

[View in documentation](tokenization_udop.py_docs.md)

### `TensorType`

Occurrences: 9

Context: ...Strategy, ) from ...utils import PaddingStrategy, TensorType, add_end_docstrings, logging from ...utils.import...

[View in documentation](tokenization_udop.py_docs.md)

### `TextInput`

Occurrences: 17

Context: ...ing,     EncodedInput,     PreTokenizedInput,     TextInput,     TextInputPair,     TruncationStrategy, ) fro...

[View in documentation](tokenization_udop.py_docs.md)

### `TextInputPair`

Occurrences: 3

Context: ...dInput,     PreTokenizedInput,     TextInput,     TextInputPair,     TruncationStrategy, ) from ...utils import P...

[View in documentation](tokenization_udop.py_docs.md)

### `TruncationStrategy`

Occurrences: 21

Context: ...nizedInput,     TextInput,     TextInputPair,     TruncationStrategy, ) from ...utils import PaddingStrategy, TensorTy...

[View in documentation](tokenization_udop.py_docs.md)

### `UdopTokenizer`

Occurrences: 2

Context: ..."}   @requires(backends=("sentencepiece",)) class UdopTokenizer(PreTrainedTokenizer):     """     Adapted from [`...

[View in documentation](tokenization_udop.py_docs.md)

### `ValueError`

Occurrences: 11

Context: ...s None and text_target is None:             raise ValueError("You need to specify either `text` or `text_targe...

[View in documentation](tokenization_udop.py_docs.md)

### `__call__`

Occurrences: 2

Context: ..._docstrings(UDOP_ENCODE_KWARGS_DOCSTRING)     def __call__(         self,         text: Optional[Union[TextI...

[View in documentation](tokenization_udop.py_docs.md)

### `__getstate__`

Occurrences: 2

Context: ...ransformers.models.t5.tokenization_t5.T5Tokenizer.__getstate__     def __getstate__(self):         state = self....

[View in documentation](tokenization_udop.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...    Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for             Se...

[View in documentation](tokenization_udop.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ...["sp_model"] = None         return state      def __setstate__(self, d):         self.__dict__.update(d)        ...

[View in documentation](tokenization_udop.py_docs.md)

### `_add_eos_if_not_present`

Occurrences: 4

Context: ...ransformers.models.t5.tokenization_t5.T5Tokenizer._add_eos_if_not_present     def _add_eos_if_not_present(self, token_ids: ...

[View in documentation](tokenization_udop.py_docs.md)

### `_batch_encode_plus_boxes`

Occurrences: 2

Context: ...         **kwargs,         )          return self._batch_encode_plus_boxes(             batch_text_or_text_pairs=batch_text_...

[View in documentation](tokenization_udop.py_docs.md)

### `_batch_prepare_for_model_boxes`

Occurrences: 2

Context: ...ast."             )          batch_outputs = self._batch_prepare_for_model_boxes(             batch_text_or_text_pairs=batch_text_...

[View in documentation](tokenization_udop.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ... return self.sp_model.piece_to_id(token)      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_udop.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...ns) >= self.unk_token_length else tokens      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_udop.py_docs.md)

### `_encode_plus_boxes`

Occurrences: 2

Context: ...         **kwargs,         )          return self._encode_plus_boxes(             text=text,             text_pair=tex...

[View in documentation](tokenization_udop.py_docs.md)

### `_is_valid_text_input`

Occurrences: 2

Context: ...Input type checking for clearer error         def _is_valid_text_input(t):             if isinstance(t, str):           ...

[View in documentation](tokenization_udop.py_docs.md)

### `_pad`

Occurrences: 2

Context: ...youtxlm.tokenization_layoutxlm.LayoutXLMTokenizer._pad     def _pad(         self,         encoded_input...

[View in documentation](tokenization_udop.py_docs.md)

### `_tokenize`

Occurrences: 2

Context: ...ransformers.models.t5.tokenization_t5.T5Tokenizer._tokenize     def _tokenize(self, text, **kwargs):         ...

[View in documentation](tokenization_udop.py_docs.md)

### `add_dummy_prefix`

Occurrences: 1

Context: ...a tokenized string.          We de-activated the `add_dummy_prefix` option, thus the sentencepiece internals will al...

[View in documentation](tokenization_udop.py_docs.md)

### `add_end_docstrings`

Occurrences: 4

Context: ...from ...utils import PaddingStrategy, TensorType, add_end_docstrings, logging from ...utils.import_utils import requir...

[View in documentation](tokenization_udop.py_docs.md)

### `add_prefix_space`

Occurrences: 8

Context: ...pull/24565) for             more details.         add_prefix_space (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_udop.py_docs.md)

### `add_special_tokens`

Occurrences: 32

Context: ...  UDOP_ENCODE_KWARGS_DOCSTRING = r"""             add_special_tokens (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_udop.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...range(self.vocab_size)}         vocab.update(self.added_tokens_encoder)         return vocab      # Copied from transfor...

[View in documentation](tokenization_udop.py_docs.md)

### `additional_special_tokens`

Occurrences: 5

Context: ...ubword, in case word labels are provided.         additional_special_tokens (`list[str]`, *optional*, defaults to `["<s>NOTUS...

[View in documentation](tokenization_udop.py_docs.md)

### `all_special_tokens`

Occurrences: 2

Context: ...kens[0] == SPIECE_UNDERLINE and tokens[1] in self.all_special_tokens:             tokens = tokens[1:]         return t...

[View in documentation](tokenization_udop.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_udop.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...Ds?](../glossary#token-type-ids)              - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](tokenization_udop.py_docs.md)

### `attribute`

Occurrences: 3

Context: ...enizer's default, defined by the `return_outputs` attribute.                  [What are token type IDs?](../g...

[View in documentation](tokenization_udop.py_docs.md)

### `batch_encode_plus_boxes`

Occurrences: 2

Context: ...ol(text_pair is not None)             return self.batch_encode_plus_boxes(                 batch_text_or_text_pairs=batch_t...

[View in documentation](tokenization_udop.py_docs.md)

### `batch_ids_pairs`

Occurrences: 1

Context: ...for overflowing tokens          Args:             batch_ids_pairs: list of tokenized input ids or input ids pairs  ...

[View in documentation](tokenization_udop.py_docs.md)

### `batch_outputs`

Occurrences: 13

Context: ....PreTrainedTokenizerFast."             )          batch_outputs = self._batch_prepare_for_model_boxes(           ...

[View in documentation](tokenization_udop.py_docs.md)

### `batch_text_or_text_pair`

Occurrences: 4

Context: ...ip(batch_text_or_text_pairs, boxes)):             batch_text_or_text_pair, boxes_example = example             outputs = se...

[View in documentation](tokenization_udop.py_docs.md)

### `batch_text_or_text_pairs`

Occurrences: 12

Context: ... {len(text_pair)}."                 )             batch_text_or_text_pairs = list(zip(text, text_pair)) if text_pair is not ...

[View in documentation](tokenization_udop.py_docs.md)

### `boxes_example`

Occurrences: 4

Context: ...ount of examples")             for words_example, boxes_example in zip(words, boxes):                 if len(word...

[View in documentation](tokenization_udop.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 3

Context: ...ransformers.models.t5.tokenization_t5.T5Tokenizer.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(        ...

[View in documentation](tokenization_udop.py_docs.md)

### `call_boxes`

Occurrences: 2

Context: ...itch_to_input_mode()             encodings = self.call_boxes(text=text, text_pair=text_pair, boxes=boxes, word...

[View in documentation](tokenization_udop.py_docs.md)

### `char_end`

Occurrences: 1

Context: ...           Whether or not to return `(char_start, char_end)` for each token.                  This is only a...

[View in documentation](tokenization_udop.py_docs.md)

### `char_start`

Occurrences: 1

Context: ...lse`):                 Whether or not to return `(char_start, char_end)` for each token.                  This...

[View in documentation](tokenization_udop.py_docs.md)

### `content_spiece_model`

Occurrences: 2

Context: ...open(out_vocab_file, "wb") as fi:                 content_spiece_model = self.sp_model.serialized_model_proto()         ...

[View in documentation](tokenization_udop.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...ab     def get_vocab(self):         vocab = {self.convert_ids_to_tokens(i): i for i in range(self.vocab_size)}         vo...

[View in documentation](tokenization_udop.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 10

Context: ...et_sentinel_token_ids(self):         return [self.convert_tokens_to_ids(token) for token in self.get_sentinel_tokens()]  ...

[View in documentation](tokenization_udop.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 2

Context: ...ransformers.models.t5.tokenization_t5.T5Tokenizer.convert_tokens_to_string     def convert_tokens_to_string(self, tokens):  ...

[View in documentation](tokenization_udop.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...t os import re import warnings from shutil import copyfile from typing import Any, Optional, Union  import s...

[View in documentation](tokenization_udop.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 3

Context: ...ransformers.models.t5.tokenization_t5.T5Tokenizer.create_token_type_ids_from_sequences     def create_token_type_ids_from_sequences(    ...

[View in documentation](tokenization_udop.py_docs.md)

### `current_sub_tokens`

Occurrences: 5

Context: ...e:             tokens[0] = tokens[0][1:]          current_sub_tokens = []         out_string = ""         prev_is_spec...

[View in documentation](tokenization_udop.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...t is not provided.                 - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](tokenization_udop.py_docs.md)

### `do_not_truncate`

Occurrences: 2

Context: ...airs) is provided.                 - `False` or `'do_not_truncate'` (default): No truncation (i.e., can output batc...

[View in documentation](tokenization_udop.py_docs.md)

### `enable_sampling`

Occurrences: 1

Context: ...other things,             to set:              - `enable_sampling`: Enable subword regularization.             - `n...

[View in documentation](tokenization_udop.py_docs.md)

### `encode_boxes`

Occurrences: 1

Context: ...verbose,             **kwargs,         )      def encode_boxes(         self,         text: Union[TextInput, Pre...

[View in documentation](tokenization_udop.py_docs.md)

### `encode_plus`

Occurrences: 1

Context: ...ces/int-sequence (see                 details in `encode_plus`).         """          # Backward compatibility ...

[View in documentation](tokenization_udop.py_docs.md)

### `encode_plus_boxes`

Occurrences: 3

Context: ...          )         else:             return self.encode_plus_boxes(                 text=text,                 text_...

[View in documentation](tokenization_udop.py_docs.md)

### `encoded_inputs`

Occurrences: 55

Context: ...ids`                 method).         """         encoded_inputs = self.encode_plus_boxes(             text,      ...

[View in documentation](tokenization_udop.py_docs.md)

### `eos_token`

Occurrences: 9

Context: ...            Path to the vocabulary file.          eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_udop.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  if len(token_ids) > 0 and token_ids[-1] == self.eos_token_id:             warnings.warn(                 f"Thi...

[View in documentation](tokenization_udop.py_docs.md)

### `extra_id_`

Occurrences: 1

Context: ...           set(filter(lambda x: bool(re.search(r"<extra_id_\d+>", x)) is not None, self.additional_special_to...

[View in documentation](tokenization_udop.py_docs.md)

### `file_utils`

Occurrences: 2

Context: ...r model.             padding (`bool`, `str` or [`~file_utils.PaddingStrategy`], *optional*, defaults to `False...

[View in documentation](tokenization_udop.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_udop.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...okenizer              >>> tokenizer = T5Tokenizer.from_pretrained("t5-base", legacy=True)             >>> tokenizer...

[View in documentation](tokenization_udop.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s.import_utils import requires   logger = logging.get_logger(__name__)   SPIECE_UNDERLINE = "▁"   UDOP_ENCODE_...

[View in documentation](tokenization_udop.py_docs.md)

### `get_sentinel_token_ids`

Occurrences: 2

Context: ...ransformers.models.t5.tokenization_t5.T5Tokenizer.get_sentinel_token_ids     def get_sentinel_token_ids(self):         ret...

[View in documentation](tokenization_udop.py_docs.md)

### `get_sentinel_tokens`

Occurrences: 3

Context: ...ransformers.models.t5.tokenization_t5.T5Tokenizer.get_sentinel_tokens     def get_sentinel_tokens(self):         return...

[View in documentation](tokenization_udop.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 4

Context: ...ransformers.models.t5.tokenization_t5.T5Tokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_udop.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...ransformers.models.t5.tokenization_t5.T5Tokenizer.get_vocab     def get_vocab(self):         vocab = {self.co...

[View in documentation](tokenization_udop.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...r padding tokens. Defaults to -100, which is the `ignore_index` of PyTorch's             CrossEntropyLoss.      ...

[View in documentation](tokenization_udop.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...orType, add_end_docstrings, logging from ...utils.import_utils import requires   logger = logging.get_logger(__n...

[View in documentation](tokenization_udop.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ...ing`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model.     ...

[View in documentation](tokenization_udop.py_docs.md)

### `is_batched`

Occurrences: 4

Context: ... )          if text_pair is not None:             is_batched = isinstance(text, (list, tuple))         else:  ...

[View in documentation](tokenization_udop.py_docs.md)

### `is_pair`

Occurrences: 12

Context: ...)) if text_pair is not None else text             is_pair = bool(text_pair is not None)             return ...

[View in documentation](tokenization_udop.py_docs.md)

### `is_split_into_words`

Occurrences: 6

Context: ...nal[int] = None,         stride: int = 0,         is_split_into_words: bool = False,         pad_to_multiple_of: Option...

[View in documentation](tokenization_udop.py_docs.md)

### `len_ids`

Occurrences: 2

Context: ...        pair = bool(pair_ids is not None)         len_ids = len(ids)         len_pair_ids = len(pair_ids) i...

[View in documentation](tokenization_udop.py_docs.md)

### `len_pair_ids`

Occurrences: 2

Context: ...s is not None)         len_ids = len(ids)         len_pair_ids = len(pair_ids) if pair else 0         total_len ...

[View in documentation](tokenization_udop.py_docs.md)

### `longest_first`

Occurrences: 6

Context: ... following values:                  - `True` or `'longest_first'`: Truncate to a maximum length specified with th...

[View in documentation](tokenization_udop.py_docs.md)

### `max_length`

Occurrences: 63

Context: ...       sequence if provided).                 - `'max_length'`: Pad to a maximum length specified with the arg...

[View in documentation](tokenization_udop.py_docs.md)

### `model`

Occurrences: 31

Context: ...nder the License """Tokenization classes for UDOP model."""  import os import re import warnings from shu...

[View in documentation](tokenization_udop.py_docs.md)

### `model_input_names`

Occurrences: 9

Context: ...r               if *"token_type_ids"* is in `self.model_input_names`).                [What are token type IDs?](../g...

[View in documentation](tokenization_udop.py_docs.md)

### `multiple`

Occurrences: 3

Context: ...                If set will pad the sequence to a multiple of the provided value. This is especially useful ...

[View in documentation](tokenization_udop.py_docs.md)

### `nbest_size`

Occurrences: 6

Context: ...g`: Enable subword regularization.             - `nbest_size`: Sampling parameters for unigram. Invalid for BP...

[View in documentation](tokenization_udop.py_docs.md)

### `needs_to_be_padded`

Occurrences: 2

Context: ...o_multiple_of) + 1) * pad_to_multiple_of          needs_to_be_padded = padding_strategy != PaddingStrategy.DO_NOT_PAD ...

[View in documentation](tokenization_udop.py_docs.md)

### `num_special_tokens_to_add`

Occurrences: 1

Context: ...       total_len = len_ids + len_pair_ids + (self.num_special_tokens_to_add(pair=pair) if add_special_tokens else 0)         ...

[View in documentation](tokenization_udop.py_docs.md)

### `num_tokens_to_remove`

Occurrences: 16

Context: ...s,                 labels=labels,                 num_tokens_to_remove=total_len - max_length,                 truncatio...

[View in documentation](tokenization_udop.py_docs.md)

### `num_truncated_tokens`

Occurrences: 2

Context: ...return_overflowing_tokens=True`).             - **num_truncated_tokens** -- Number of tokens truncated (when a `max_leng...

[View in documentation](tokenization_udop.py_docs.md)

### `only_first`

Occurrences: 3

Context: ... batch of pairs) is provided.                 - `'only_first'`: Truncate to a maximum length specified with th...

[View in documentation](tokenization_udop.py_docs.md)

### `only_label_first_subword`

Occurrences: 7

Context: ...f PyTorch's             CrossEntropyLoss.         only_label_first_subword (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_udop.py_docs.md)

### `only_second`

Occurrences: 3

Context: ... batch of pairs) is provided.                 - `'only_second'`: Truncate to a maximum length specified with th...

[View in documentation](tokenization_udop.py_docs.md)

### `out_string`

Occurrences: 5

Context: ...s[0][1:]          current_sub_tokens = []         out_string = ""         prev_is_special = False         for ...

[View in documentation](tokenization_udop.py_docs.md)

### `out_type`

Occurrences: 4

Context: ...: `self.sp_model.encode(f"{SPIECE_UNDERLINE}Hey", out_type = str)` will give         `['H', 'e', 'y']` inste...

[View in documentation](tokenization_udop.py_docs.md)

### `out_vocab_file`

Occurrences: 5

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_udop.py_docs.md)

### `overflowing_labels`

Occurrences: 8

Context: ...= []         overflowing_token_boxes = []         overflowing_labels = []         if truncation_strategy != Truncation...

[View in documentation](tokenization_udop.py_docs.md)

### `overflowing_token_boxes`

Occurrences: 10

Context: ...ce length         overflowing_tokens = []         overflowing_token_boxes = []         overflowing_labels = []         if t...

[View in documentation](tokenization_udop.py_docs.md)

### `overflowing_tokens`

Occurrences: 13

Context: ...when `word_labels` is specified).             - **overflowing_tokens** -- List of overflowing tokens sequences (when a...

[View in documentation](tokenization_udop.py_docs.md)

### `pad_to_max_length`

Occurrences: 3

Context: ...ackward compatibility for 'truncation_strategy', 'pad_to_max_length'         padding_strategy, truncation_strategy, m...

[View in documentation](tokenization_udop.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 37

Context: ...nes the number of overlapping tokens.             pad_to_multiple_of (`int`, *optional*):                 If set will ...

[View in documentation](tokenization_udop.py_docs.md)

### `pad_token`

Occurrences: 8

Context: ...of a sequence built with special tokens.          pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_udop.py_docs.md)

### `pad_token_box`

Occurrences: 9

Context: ...g box to use for the special [SEP] token.         pad_token_box (`list[int]`, *optional*, defaults to `[0, 0, 0, ...

[View in documentation](tokenization_udop.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...lf.model_input_names[0]] = required_input + [self.pad_token_id] * difference             elif padding_side == "l...

[View in documentation](tokenization_udop.py_docs.md)

### `pad_token_label`

Occurrences: 10

Context: ...g box to use for the special [PAD] token.         pad_token_label (`int`, *optional*, defaults to -100):           ...

[View in documentation](tokenization_udop.py_docs.md)

### `pad_token_type_id`

Occurrences: 2

Context: ...         encoded_inputs["token_type_ids"] + [self.pad_token_type_id] * difference                     )              ...

[View in documentation](tokenization_udop.py_docs.md)

### `padding_side`

Occurrences: 34

Context: ...pad_to_multiple_of: Optional[int] = None,         padding_side: Optional[str] = None,         return_tensors: Op...

[View in documentation](tokenization_udop.py_docs.md)

### `padding_strategy`

Occurrences: 20

Context: ...truncation_strategy', 'pad_to_max_length'         padding_strategy, truncation_strategy, max_length, kwargs = self._...

[View in documentation](tokenization_udop.py_docs.md)

### `pair_ids`

Occurrences: 30

Context: ...[box] * len(word_tokens))          # Create ids + pair_ids         ids = self.convert_tokens_to_ids(tokens) ...

[View in documentation](tokenization_udop.py_docs.md)

### `pair_token_boxes`

Occurrences: 19

Context: ...pair_tokens = []         token_boxes = []         pair_token_boxes = []         labels = []          if text_pair is...

[View in documentation](tokenization_udop.py_docs.md)

### `pair_tokens`

Occurrences: 4

Context: ... **kwargs,         )          tokens = []         pair_tokens = []         token_boxes = []         pair_token_...

[View in documentation](tokenization_udop.py_docs.md)

### `piece_to_id`

Occurrences: 1

Context: ... using the vocab."""         return self.sp_model.piece_to_id(token)      def _convert_id_to_token(self, index)...

[View in documentation](tokenization_udop.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_udop.py_docs.md)

### `prepare_for_model_boxes`

Occurrences: 3

Context: ...oxes_example = example             outputs = self.prepare_for_model_boxes(                 batch_text_or_text_pair[0] if is...

[View in documentation](tokenization_udop.py_docs.md)

### `prepend_batch_axis`

Occurrences: 5

Context: ...whole batch to tensors at the end                 prepend_batch_axis=False,                 verbose=verbose,          ...

[View in documentation](tokenization_udop.py_docs.md)

### `prev_is_special`

Occurrences: 4

Context: ...t_sub_tokens = []         out_string = ""         prev_is_special = False         for token in tokens:             ...

[View in documentation](tokenization_udop.py_docs.md)

### `required_input`

Occurrences: 7

Context: ...ttention_mask" in self.model_input_names          required_input = encoded_inputs[self.model_input_names[0]]      ...

[View in documentation](tokenization_udop.py_docs.md)

### `requires`

Occurrences: 2

Context: ...trings, logging from ...utils.import_utils import requires   logger = logging.get_logger(__name__)   SPIECE_...

[View in documentation](tokenization_udop.py_docs.md)

### `return_attention_mask`

Occurrences: 36

Context: ...ype IDs?](../glossary#token-type-ids)             return_attention_mask (`bool`, *optional*):                 Whether to ...

[View in documentation](tokenization_udop.py_docs.md)

### `return_length`

Occurrences: 24

Context: ...hod will raise `NotImplementedError`.             return_length  (`bool`, *optional*, defaults to `False`):      ...

[View in documentation](tokenization_udop.py_docs.md)

### `return_offset_mapping`

Occurrences: 2

Context: ...      raise NotImplementedError(                 "return_offset_mapping is not available when using Python tokenizers. " ...

[View in documentation](tokenization_udop.py_docs.md)

### `return_offsets_mapping`

Occurrences: 17

Context: ...turn special tokens mask information.             return_offsets_mapping (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_udop.py_docs.md)

### `return_outputs`

Occurrences: 2

Context: ...the specific tokenizer's default, defined by the `return_outputs` attribute.                  [What are token type...

[View in documentation](tokenization_udop.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 26

Context: ...overflowing tokens returned when                 `return_overflowing_tokens=True` will contain some tokens from the end of th...

[View in documentation](tokenization_udop.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 24

Context: ...     of returning overflowing tokens.             return_special_tokens_mask (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_udop.py_docs.md)

### `return_tensors`

Occurrences: 26

Context: ... compute capability `>= 7.5` (Volta).             return_tensors (`str` or [`~file_utils.TensorType`], *optional*)...

[View in documentation](tokenization_udop.py_docs.md)

### `return_token_type_ids`

Occurrences: 28

Context: ...`: Return Numpy `np.ndarray` objects.             return_token_type_ids (`bool`, *optional*):                 Whether to ...

[View in documentation](tokenization_udop.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...zer.save_vocabulary     def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_udop.py_docs.md)

### `save_vocabulary`

Occurrences: 2

Context: ...ransformers.models.t5.tokenization_t5.T5Tokenizer.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_udop.py_docs.md)

### `sentencepiece`

Occurrences: 6

Context: ...e from typing import Any, Optional, Union  import sentencepiece as spm  from ...tokenization_utils import PreTrai...

[View in documentation](tokenization_udop.py_docs.md)

### `sep_token`

Occurrences: 9

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          unk_token (`str`, ...

[View in documentation](tokenization_udop.py_docs.md)

### `sep_token_box`

Occurrences: 8

Context: ... batching sequences of different lengths.         sep_token_box (`list[int]`, *optional*, defaults to `[1000, 100...

[View in documentation](tokenization_udop.py_docs.md)

### `serialized_model_proto`

Occurrences: 1

Context: ...             content_spiece_model = self.sp_model.serialized_model_proto()                 fi.write(content_spiece_model) ...

[View in documentation](tokenization_udop.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...del."""  import os import re import warnings from shutil import copyfile from typing import Any, Optional,...

[View in documentation](tokenization_udop.py_docs.md)

### `sp_model`

Occurrences: 16

Context: ...            other word.       Attributes:         sp_model (`SentencePieceProcessor`):             The *Sent...

[View in documentation](tokenization_udop.py_docs.md)

### `sp_model_kwargs`

Occurrences: 9

Context: ...al special tokens used by the tokenizer.          sp_model_kwargs (`dict`, *optional*):             Will be passed ...

[View in documentation](tokenization_udop.py_docs.md)

### `special_tokens_mask`

Occurrences: 9

Context: ...return_overflowing_tokens=True`).             - **special_tokens_mask** -- List of 0s and 1s, with 1 specifying added s...

[View in documentation](tokenization_udop.py_docs.md)

### `target_encodings`

Occurrences: 3

Context: ...        self._switch_to_target_mode()             target_encodings = self._call_one(text=text_target, text_pair=text...

[View in documentation](tokenization_udop.py_docs.md)

### `tensor_type`

Occurrences: 2

Context: ...     batch_outputs = BatchEncoding(batch_outputs, tensor_type=return_tensors)          return batch_outputs    ...

[View in documentation](tokenization_udop.py_docs.md)

### `text_pair`

Occurrences: 38

Context: ...Input], list[PreTokenizedInput]]] = None,         text_pair: Optional[Union[PreTokenizedInput, list[PreTokeni...

[View in documentation](tokenization_udop.py_docs.md)

### `text_pair_target`

Occurrences: 2

Context: ...Input], list[PreTokenizedInput]]] = None,         text_pair_target: Optional[             Union[TextInput, PreTokeni...

[View in documentation](tokenization_udop.py_docs.md)

### `text_target`

Occurrences: 7

Context: ...nion[list[int], list[list[int]]]] = None,         text_target: Optional[Union[TextInput, PreTokenizedInput, lis...

[View in documentation](tokenization_udop.py_docs.md)

### `token_boxes`

Occurrences: 19

Context: ...     tokens = []         pair_tokens = []         token_boxes = []         pair_token_boxes = []         labels...

[View in documentation](tokenization_udop.py_docs.md)

### `token_ids`

Occurrences: 5

Context: ...not_present     def _add_eos_if_not_present(self, token_ids: list[int]) -> list[int]:         """Do not add e...

[View in documentation](tokenization_udop.py_docs.md)

### `token_type_ids`

Occurrences: 14

Context: ...ding boxes to be fed to a model.              - **token_type_ids** -- List of token type ids to be fed to a model ...

[View in documentation](tokenization_udop.py_docs.md)

### `tokenization_layoutxlm`

Occurrences: 2

Context: ...      # Copied from transformers.models.layoutxlm.tokenization_layoutxlm.LayoutXLMTokenizer.truncate_sequences     def tru...

[View in documentation](tokenization_udop.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...onal, Union  import sentencepiece as spm  from ...tokenization_utils import PreTrainedTokenizer from ...tokenization_u...

[View in documentation](tokenization_udop.py_docs.md)

### `tokenization_utils_base`

Occurrences: 3

Context: ...nization_utils import PreTrainedTokenizer from ...tokenization_utils_base import (     AddedToken,     BatchEncoding,     E...

[View in documentation](tokenization_udop.py_docs.md)

### `tokenize`

Occurrences: 17

Context: ...rnings.             **kwargs: passed to the `self.tokenize()` method          Return:             [`BatchEnc...

[View in documentation](tokenization_udop.py_docs.md)

### `tokenizer_file`

Occurrences: 1

Context: ...CAB_FILES_NAMES = {"vocab_file": "spiece.model", "tokenizer_file": "tokenizer.json"}   @requires(backends=("senten...

[View in documentation](tokenization_udop.py_docs.md)

### `total_len`

Occurrences: 4

Context: ...n_pair_ids = len(pair_ids) if pair else 0         total_len = len_ids + len_pair_ids + (self.num_special_toke...

[View in documentation](tokenization_udop.py_docs.md)

### `transformers`

Occurrences: 20

Context: ...True`:             ```python             >>> from transformers import T5Tokenizer              >>> tokenizer = T...

[View in documentation](tokenization_udop.py_docs.md)

### `transformers.models.layoutxlm.tokenization_layoutxlm.LayoutXLMTokenizer._pad`

Occurrences: 1

Context: ... overflowing_labels,         )      # Copied from transformers.models.layoutxlm.tokenization_layoutxlm.LayoutXLMTokenizer._pad     def _pad(         self,         encoded_input...

[View in documentation](tokenization_udop.py_docs.md)

### `transformers.models.layoutxlm.tokenization_layoutxlm.LayoutXLMTokenizer.truncate_sequences`

Occurrences: 1

Context: ...          return batch_outputs      # Copied from transformers.models.layoutxlm.tokenization_layoutxlm.LayoutXLMTokenizer.truncate_sequences     def truncate_sequences(         self,        ...

[View in documentation](tokenization_udop.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer.__getstate__`

Occurrences: 1

Context: ...turn token_ids_0 + token_ids_1      # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer.__getstate__     def __getstate__(self):         state = self....

[View in documentation](tokenization_udop.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer._add_eos_if_not_present`

Occurrences: 1

Context: ...in self.get_sentinel_tokens()]      # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer._add_eos_if_not_present     def _add_eos_if_not_present(self, token_ids: ...

[View in documentation](tokenization_udop.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer._tokenize`

Occurrences: 1

Context: ...kens[1:]         return tokens      # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer._tokenize     def _tokenize(self, text, **kwargs):         ...

[View in documentation](tokenization_udop.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer.build_inputs_with_special_tokens`

Occurrences: 1

Context: ...eos + token_ids_1 + eos) * [0]      # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(        ...

[View in documentation](tokenization_udop.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer.convert_tokens_to_string`

Occurrences: 1

Context: ...self.sp_model.IdToPiece(index)      # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer.convert_tokens_to_string     def convert_tokens_to_string(self, tokens):  ...

[View in documentation](tokenization_udop.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer.create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...oken_ids + [self.eos_token_id]      # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer.create_token_type_ids_from_sequences     def create_token_type_ids_from_sequences(    ...

[View in documentation](tokenization_udop.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer.get_sentinel_token_ids`

Occurrences: 1

Context: ...nal_special_tokens))         )      # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer.get_sentinel_token_ids     def get_sentinel_token_ids(self):         ret...

[View in documentation](tokenization_udop.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer.get_sentinel_tokens`

Occurrences: 1

Context: ...([0] * len(token_ids_1)) + [1]      # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer.get_sentinel_tokens     def get_sentinel_tokens(self):         return...

[View in documentation](tokenization_udop.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer.get_special_tokens_mask`

Occurrences: 1

Context: ..._encoder)         return vocab      # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_udop.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer.get_vocab`

Occurrences: 1

Context: ...     return len(self.sp_model)      # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer.get_vocab     def get_vocab(self):         vocab = {self.co...

[View in documentation](tokenization_udop.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer.save_vocabulary`

Occurrences: 1

Context: ...     return out_string.strip()      # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_udop.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer.tokenize`

Occurrences: 1

Context: ...sp_model.Load(self.vocab_file)      # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer.tokenize     def tokenize(self, text: "TextInput", **kwarg...

[View in documentation](tokenization_udop.py_docs.md)

### `truncate_sequences`

Occurrences: 3

Context: ...         overflowing_labels,             ) = self.truncate_sequences(                 ids,                 token_boxes...

[View in documentation](tokenization_udop.py_docs.md)

### `truncation_strategy`

Occurrences: 31

Context: ...batch                 of pairs) is provided with `truncation_strategy = longest_first` or `True`, an error is raised in...

[View in documentation](tokenization_udop.py_docs.md)

### `typing`

Occurrences: 1

Context: ... import warnings from shutil import copyfile from typing import Any, Optional, Union  import sentencepiece...

[View in documentation](tokenization_udop.py_docs.md)

### `unk_token`

Occurrences: 13

Context: ... is the `sep_token`.              </Tip>          unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_udop.py_docs.md)

### `unk_token_length`

Occurrences: 3

Context: ...ere is an example with `unk_token = "<unk>"` and `unk_token_length = 4`.         `self.tokenizer.sp_model.encode("<u...

[View in documentation](tokenization_udop.py_docs.md)

### `vocab_file`

Occurrences: 12

Context: ...`return_length=True`). """  VOCAB_FILES_NAMES = {"vocab_file": "spiece.model", "tokenizer_file": "tokenizer.js...

[View in documentation](tokenization_udop.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...conversion (string, tokens and IDs).     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_udop.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...       **kwargs,         )      @property     def vocab_size(self):         return len(self.sp_model)      # C...

[View in documentation](tokenization_udop.py_docs.md)

### `warnings`

Occurrences: 3

Context: ...es for UDOP model."""  import os import re import warnings from shutil import copyfile from typing import An...

[View in documentation](tokenization_udop.py_docs.md)

### `window_len`

Occurrences: 16

Context: ...f not overflowing_tokens:                         window_len = min(len(ids), stride + 1)                     e...

[View in documentation](tokenization_udop.py_docs.md)

### `word_labels`

Occurrences: 33

Context: ...** -- List of labels to be fed to a model. (when `word_labels` is specified).             - **overflowing_token...

[View in documentation](tokenization_udop.py_docs.md)

### `word_tokens`

Occurrences: 11

Context: ...                     continue                     word_tokens = self.tokenize(word)                     tokens....

[View in documentation](tokenization_udop.py_docs.md)

### `words_example`

Occurrences: 2

Context: ...for an equal amount of examples")             for words_example, boxes_example in zip(words, boxes):             ...

[View in documentation](tokenization_udop.py_docs.md)

