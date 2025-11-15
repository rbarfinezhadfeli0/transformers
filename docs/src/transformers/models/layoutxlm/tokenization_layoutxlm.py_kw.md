# Keywords: tokenization_layoutxlm.py

**File**: `src/transformers/models/layoutxlm/tokenization_layoutxlm.py`
**Keywords extracted**: 165

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ...cepiece as spm  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...tokenization_utils_b...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `BatchEncoding`

Occurrences: 12

Context: ...izer from ...tokenization_utils_base import (     BatchEncoding,     EncodedInput,     PreTokenizedInput,     Tex...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 1

Context: ...ch is the `ignore_index` of PyTorch's             CrossEntropyLoss.         only_label_first_subword (`bool`, *optio...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `EncodedInput`

Occurrences: 2

Context: ...zation_utils_base import (     BatchEncoding,     EncodedInput,     PreTokenizedInput,     TextInput,     TextIn...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `IdToPiece`

Occurrences: 1

Context: ...ids_to_tokens[index]         return self.sp_model.IdToPiece(index - self.fairseq_offset)      def convert_tok...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `LayoutXLMTokenizer`

Occurrences: 2

Context: ...""   @requires(backends=("sentencepiece",)) class LayoutXLMTokenizer(PreTrainedTokenizer):     """     Adapted from [`...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `LoadFromSerializedProto`

Occurrences: 1

Context: ...sor(**self.sp_model_kwargs)         self.sp_model.LoadFromSerializedProto(self.sp_model_proto)      def build_inputs_with_s...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `NotImplementedError`

Occurrences: 3

Context: ...      Python's tokenizer, this method will raise `NotImplementedError`.             return_length  (`bool`, *optional*,...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `PaddingStrategy`

Occurrences: 20

Context: ...r,     TruncationStrategy, ) from ...utils import PaddingStrategy, TensorType, add_end_docstrings, logging from ......

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `PieceToId`

Occurrences: 1

Context: ...kens_to_ids[token]         spm_id = self.sp_model.PieceToId(token)          # Need to return unknown token if...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `PreTokenizedInput`

Occurrences: 10

Context: ...import (     BatchEncoding,     EncodedInput,     PreTokenizedInput,     TextInput,     TextInputPair,     Truncation...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...pm  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...tokenization_utils_base import (     Batc...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...ly available on fast tokenizers inheriting from [`PreTrainedTokenizerFast`], if using                 Python's tokenizer, t...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ble values are:                  - `'pt'`: Return PyTorch `torch.Tensor` objects.                 - `'np'`:...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `RobertaTokenizer`

Occurrences: 1

Context: ...(PreTrainedTokenizer):     """     Adapted from [`RobertaTokenizer`] and [`XLNetTokenizer`]. Based on     [SentenceP...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `SentencePiece`

Occurrences: 3

Context: ...Tokenizer`] and [`XLNetTokenizer`]. Based on     [SentencePiece](https://github.com/google/sentencepiece).      T...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 4

Context: ..., *optional*):             Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for      ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `TensorType`

Occurrences: 6

Context: ...Strategy, ) from ...utils import PaddingStrategy, TensorType, add_end_docstrings, logging from ...utils.import...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `TextInput`

Occurrences: 6

Context: ...ing,     EncodedInput,     PreTokenizedInput,     TextInput,     TextInputPair,     TruncationStrategy, ) fro...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `TextInputPair`

Occurrences: 2

Context: ...dInput,     PreTokenizedInput,     TextInput,     TextInputPair,     TruncationStrategy, ) from ...utils import P...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `TruncationStrategy`

Occurrences: 18

Context: ...nizedInput,     TextInput,     TextInputPair,     TruncationStrategy, ) from ...utils import PaddingStrategy, TensorTy...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `ValueError`

Occurrences: 10

Context: ..._is_valid_text_input(text):                 raise ValueError("text input must of type `str` (single example) o...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...trings(LAYOUTXLM_ENCODE_KWARGS_DOCSTRING)     def __call__(         self,         text: Union[TextInput, Pre...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `__getstate__`

Occurrences: 1

Context: ..._kwargs,             **kwargs,         )      def __getstate__(self):         state = self.__dict__.copy()      ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...    Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for             Se...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ...lized_model_proto()         return state      def __setstate__(self, d):         self.__dict__.update(d)        ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `_batch_encode_plus`

Occurrences: 1

Context: ...                 **kwargs,             )      def _batch_encode_plus(         self,         batch_text_or_text_pairs: ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `_batch_prepare_for_model`

Occurrences: 2

Context: ...ast."             )          batch_outputs = self._batch_prepare_for_model(             batch_text_or_text_pairs=batch_text_...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ..._offset if spm_id else self.unk_token_id      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...self.sp_model.encode(text, out_type=str)      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `_encode_plus`

Occurrences: 1

Context: ...n_tensors)          return batch_outputs      def _encode_plus(         self,         text: Union[TextInput, Pre...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `_is_valid_text_input`

Occurrences: 2

Context: ...Input type checking for clearer error         def _is_valid_text_input(t):             if isinstance(t, str):           ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `_pad`

Occurrences: 1

Context: ...           overflowing_labels,         )      def _pad(         self,         encoded_inputs: Union[dict...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...ded_tokens_encoder)         return vocab      def _tokenize(self, text: str) -> list[str]:         return sel...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `add_end_docstrings`

Occurrences: 4

Context: ...from ...utils import PaddingStrategy, TensorType, add_end_docstrings, logging from ...utils.import_utils import requir...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `add_special_tokens`

Occurrences: 23

Context: ...OUTXLM_ENCODE_KWARGS_DOCSTRING = r"""             add_special_tokens (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...range(self.vocab_size)}         vocab.update(self.added_tokens_encoder)         return vocab      def _tokenize(self, te...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...Ds?](../glossary#token-type-ids)              - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `attribute`

Occurrences: 3

Context: ...enizer's default, defined by the `return_outputs` attribute.                  [What are token type IDs?](../g...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `batch_encode_plus`

Occurrences: 1

Context: ...ol(text_pair is not None)             return self.batch_encode_plus(                 batch_text_or_text_pairs=batch_t...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `batch_ids_pairs`

Occurrences: 1

Context: ...for overflowing tokens          Args:             batch_ids_pairs: list of tokenized input ids or input ids pairs  ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `batch_outputs`

Occurrences: 13

Context: ....PreTrainedTokenizerFast."             )          batch_outputs = self._batch_prepare_for_model(             batc...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `batch_text_or_text_pair`

Occurrences: 4

Context: ...ip(batch_text_or_text_pairs, boxes)):             batch_text_or_text_pair, boxes_example = example             outputs = se...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `batch_text_or_text_pairs`

Occurrences: 8

Context: ... {len(text_pair)}."                 )             batch_text_or_text_pairs = list(zip(text, text_pair)) if text_pair is not ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...             Path to the vocabulary file.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `boxes_example`

Occurrences: 4

Context: ...ount of examples")             for words_example, boxes_example in zip(words, boxes):                 if len(word...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...FromSerializedProto(self.sp_model_proto)      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `char_end`

Occurrences: 1

Context: ...           Whether or not to return `(char_start, char_end)` for each token.                  This is only a...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `char_start`

Occurrences: 1

Context: ...lse`):                 Whether or not to return `(char_start, char_end)` for each token.                  This...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ...g of             sequence. The token used is the `cls_token`.              </Tip>          eos_token (`str`, ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `cls_token_box`

Occurrences: 7

Context: ...oken which the model will try to predict.         cls_token_box (`list[int]`, *optional*, defaults to `[0, 0, 0, ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `cls_token_id`

Occurrences: 3

Context: ... if token_ids_1 is None:             return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `content_spiece_model`

Occurrences: 2

Context: ...open(out_vocab_file, "wb") as fi:                 content_spiece_model = self.sp_model.serialized_model_proto()         ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...n      def get_vocab(self):         vocab = {self.convert_ids_to_tokens(i): i for i in range(self.vocab_size)}         vo...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 4

Context: ...       # Create ids + pair_ids         ids = self.convert_tokens_to_ids(tokens)         pair_ids = self.convert_tokens_to...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...l.IdToPiece(index - self.fairseq_offset)      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...LayoutXLM model."""  import os from shutil import copyfile from typing import Any, Optional, Union  import s...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 2

Context: ... [1, 1] + ([0] * len(token_ids_1)) + [1]      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...t is not provided.                 - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `do_not_truncate`

Occurrences: 2

Context: ...airs) is provided.                 - `False` or `'do_not_truncate'` (default): No truncation (i.e., can output batc...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `enable_sampling`

Occurrences: 1

Context: ...other things,             to set:              - `enable_sampling`: Enable subword regularization.             - `n...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `encode_plus`

Occurrences: 1

Context: ...          )         else:             return self.encode_plus(                 text=text,                 text_...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `encoded_inputs`

Occurrences: 53

Context: ...ttention_mask" in self.model_input_names          encoded_inputs = {}          if return_overflowing_tokens:      ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ... is the `cls_token`.              </Tip>          eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `fairseq_ids_to_tokens`

Occurrences: 3

Context: ...self.sp_model) + self.fairseq_offset         self.fairseq_ids_to_tokens = {v: k for k, v in self.fairseq_tokens_to_ids.it...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `fairseq_offset`

Occurrences: 5

Context: ...ocab and position 3 in the spm vocab         self.fairseq_offset = 1          self.fairseq_tokens_to_ids["<mask>"]...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `fairseq_tokens_to_ids`

Occurrences: 5

Context: ...o-id alignment for the first 4 token         self.fairseq_tokens_to_ids = {"<s>": 0, "<pad>": 1, "</s>": 2, "<unk>": 3}  ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `file_utils`

Occurrences: 2

Context: ...r model.             padding (`bool`, `str` or [`~file_utils.PaddingStrategy`], *optional*, defaults to `False...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...LINE,     VOCAB_FILES_NAMES, )   logger = logging.get_logger(__name__)   LAYOUTXLM_ENCODE_KWARGS_DOCSTRING = r...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 3

Context: ...en_ids_0 + sep + sep + token_ids_1 + sep      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...irseq_offset + 1  # Add the <mask> token      def get_vocab(self):         vocab = {self.convert_ids_to_token...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...r padding tokens. Defaults to -100, which is the `ignore_index` of PyTorch's             CrossEntropyLoss.      ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...orType, add_end_docstrings, logging from ...utils.import_utils import requires from ..xlm_roberta.tokenization_x...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ...ing`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model.     ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `is_batched`

Occurrences: 4

Context: ... )          if text_pair is not None:             is_batched = isinstance(text, (list, tuple))         else:  ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `is_pair`

Occurrences: 9

Context: ...)) if text_pair is not None else text             is_pair = bool(text_pair is not None)             return ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `len_ids`

Occurrences: 2

Context: ...        pair = bool(pair_ids is not None)         len_ids = len(ids)         len_pair_ids = len(pair_ids) i...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `len_pair_ids`

Occurrences: 2

Context: ...s is not None)         len_ids = len(ids)         len_pair_ids = len(pair_ids) if pair else 0         total_len ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `longest_first`

Occurrences: 6

Context: ... following values:                  - `True` or `'longest_first'`: Truncate to a maximum length specified with th...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `mask_token`

Occurrences: 8

Context: ... batching sequences of different lengths.         mask_token (`str`, *optional*, defaults to `"<mask>"`):     ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `max_length`

Occurrences: 48

Context: ...       sequence if provided).                 - `'max_length'`: Pad to a maximum length specified with the arg...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `model`

Occurrences: 30

Context: ...the License """Tokenization classes for LayoutXLM model."""  import os from shutil import copyfile from t...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `model_input_names`

Occurrences: 9

Context: ...r               if *"token_type_ids"* is in `self.model_input_names`).                [What are token type IDs?](../g...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `multiple`

Occurrences: 3

Context: ...                If set will pad the sequence to a multiple of the provided value. This is especially useful ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `nbest_size`

Occurrences: 6

Context: ...g`: Enable subword regularization.             - `nbest_size`: Sampling parameters for unigram. Invalid for BP...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `needs_to_be_padded`

Occurrences: 2

Context: ...o_multiple_of) + 1) * pad_to_multiple_of          needs_to_be_padded = padding_strategy != PaddingStrategy.DO_NOT_PAD ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `num_special_tokens_to_add`

Occurrences: 1

Context: ...       total_len = len_ids + len_pair_ids + (self.num_special_tokens_to_add(pair=pair) if add_special_tokens else 0)         ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `num_tokens_to_remove`

Occurrences: 16

Context: ...s,                 labels=labels,                 num_tokens_to_remove=total_len - max_length,                 truncatio...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `num_truncated_tokens`

Occurrences: 2

Context: ...return_overflowing_tokens=True`).             - **num_truncated_tokens** -- Number of tokens truncated (when a `max_leng...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `only_first`

Occurrences: 3

Context: ... batch of pairs) is provided.                 - `'only_first'`: Truncate to a maximum length specified with th...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `only_label_first_subword`

Occurrences: 7

Context: ...f PyTorch's             CrossEntropyLoss.         only_label_first_subword (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `only_second`

Occurrences: 3

Context: ... batch of pairs) is provided.                 - `'only_second'`: Truncate to a maximum length specified with th...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `out_string`

Occurrences: 2

Context: ...ngs for sub-words) in a single string."""         out_string = "".join(tokens).replace(SPIECE_UNDERLINE, " ")....

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `out_type`

Occurrences: 1

Context: ...t[str]:         return self.sp_model.encode(text, out_type=str)      def _convert_token_to_id(self, token): ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `out_vocab_file`

Occurrences: 5

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `overflowing_labels`

Occurrences: 8

Context: ...= []         overflowing_token_boxes = []         overflowing_labels = []         if truncation_strategy != Truncation...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `overflowing_token_boxes`

Occurrences: 10

Context: ...ce length         overflowing_tokens = []         overflowing_token_boxes = []         overflowing_labels = []         if t...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `overflowing_tokens`

Occurrences: 13

Context: ...when `word_labels` is specified).             - **overflowing_tokens** -- List of overflowing tokens sequences (when a...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `pad_to_max_length`

Occurrences: 1

Context: ...ackward compatibility for 'truncation_strategy', 'pad_to_max_length'         padding_strategy, truncation_strategy, m...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 27

Context: ...nes the number of overlapping tokens.             pad_to_multiple_of (`int`, *optional*):                 If set will ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `pad_token_box`

Occurrences: 9

Context: ...g box to use for the special [SEP] token.         pad_token_box (`list[int]`, *optional*, defaults to `[0, 0, 0, ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...lf.model_input_names[0]] = required_input + [self.pad_token_id] * difference             elif padding_side == "l...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `pad_token_label`

Occurrences: 11

Context: ...g box to use for the special [PAD] token.         pad_token_label (`int`, *optional*, defaults to -100):           ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `pad_token_type_id`

Occurrences: 2

Context: ...         encoded_inputs["token_type_ids"] + [self.pad_token_type_id] * difference                     )              ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `padding_side`

Occurrences: 28

Context: ...pad_to_multiple_of: Optional[int] = None,         padding_side: Optional[str] = None,         return_tensors: Op...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `padding_strategy`

Occurrences: 14

Context: ...         add_special_tokens: bool = True,         padding_strategy: PaddingStrategy = PaddingStrategy.DO_NOT_PAD,   ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `pair_ids`

Occurrences: 30

Context: ...[box] * len(word_tokens))          # Create ids + pair_ids         ids = self.convert_tokens_to_ids(tokens) ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `pair_token_boxes`

Occurrences: 19

Context: ...pair_tokens = []         token_boxes = []         pair_token_boxes = []         labels = []          if text_pair is...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `pair_tokens`

Occurrences: 4

Context: ... **kwargs,         )          tokens = []         pair_tokens = []         token_boxes = []         pair_token_...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `prepare_for_model`

Occurrences: 4

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `prepend_batch_axis`

Occurrences: 5

Context: ...whole batch to tensors at the end                 prepend_batch_axis=False,                 verbose=verbose,          ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `required_input`

Occurrences: 7

Context: ...ttention_mask" in self.model_input_names          required_input = encoded_inputs[self.model_input_names[0]]      ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `requires`

Occurrences: 2

Context: ...trings, logging from ...utils.import_utils import requires from ..xlm_roberta.tokenization_xlm_roberta impor...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `return_attention_mask`

Occurrences: 30

Context: ...ype IDs?](../glossary#token-type-ids)             return_attention_mask (`bool`, *optional*):                 Whether to ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `return_length`

Occurrences: 18

Context: ...hod will raise `NotImplementedError`.             return_length  (`bool`, *optional*, defaults to `False`):      ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `return_offset_mapping`

Occurrences: 2

Context: ...      raise NotImplementedError(                 "return_offset_mapping is not available when using Python tokenizers. " ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `return_offsets_mapping`

Occurrences: 11

Context: ...turn special tokens mask information.             return_offsets_mapping (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `return_outputs`

Occurrences: 2

Context: ...the specific tokenizer's default, defined by the `return_outputs` attribute.                  [What are token type...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 20

Context: ...overflowing tokens returned when                 `return_overflowing_tokens=True` will contain some tokens from the end of th...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 18

Context: ...     of returning overflowing tokens.             return_special_tokens_mask (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `return_tensors`

Occurrences: 17

Context: ... compute capability `>= 7.5` (Volta).             return_tensors (`str` or [`~file_utils.TensorType`], *optional*)...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `return_token_type_ids`

Occurrences: 22

Context: ...`: Return Numpy `np.ndarray` objects.             return_token_type_ids (`bool`, *optional*):                 Whether to ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ... return out_string      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ..., " ").strip()         return out_string      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `sentencepiece`

Occurrences: 4

Context: ...e from typing import Any, Optional, Union  import sentencepiece as spm  from ...tokenization_utils import AddedTo...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `sep_token`

Occurrences: 5

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          sep_token (`str`, ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `sep_token_box`

Occurrences: 9

Context: ...g box to use for the special [CLS] token.         sep_token_box (`list[int]`, *optional*, defaults to `[1000, 100...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `sep_token_id`

Occurrences: 3

Context: ... return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls = [self.cls_token_id]         sep = ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `serialized_model_proto`

Occurrences: 2

Context: ...e         state["sp_model_proto"] = self.sp_model.serialized_model_proto()         return state      def __setstate__(self...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...n classes for LayoutXLM model."""  import os from shutil import copyfile from typing import Any, Optional,...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `sp_model`

Occurrences: 13

Context: ...            BPE-dropout.      Attributes:         sp_model (`SentencePieceProcessor`):             The *Sent...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `sp_model_kwargs`

Occurrences: 11

Context: ...ubword, in case word labels are provided.         sp_model_kwargs (`dict`, *optional*):             Will be passed ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `sp_model_proto`

Occurrences: 2

Context: ...)         state["sp_model"] = None         state["sp_model_proto"] = self.sp_model.serialized_model_proto()       ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `special_tokens_mask`

Occurrences: 9

Context: ...return_overflowing_tokens=True`).             - **special_tokens_mask** -- List of 0s and 1s, with 1 specifying added s...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `spm_id`

Occurrences: 3

Context: ... return self.fairseq_tokens_to_ids[token]         spm_id = self.sp_model.PieceToId(token)          # Need ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `tensor_type`

Occurrences: 2

Context: ...     batch_outputs = BatchEncoding(batch_outputs, tensor_type=return_tensors)          return batch_outputs    ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `text_pair`

Occurrences: 26

Context: ...ist[TextInput], list[PreTokenizedInput]],         text_pair: Optional[Union[PreTokenizedInput, list[PreTokeni...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `token_boxes`

Occurrences: 19

Context: ...     tokens = []         pair_tokens = []         token_boxes = []         pair_token_boxes = []         labels...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `token_type_ids`

Occurrences: 14

Context: ...ding boxes to be fed to a model.              - **token_type_ids** -- List of token type ids to be fed to a model ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...onal, Union  import sentencepiece as spm  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...to...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `tokenization_utils_base`

Occurrences: 3

Context: ...ls import AddedToken, PreTrainedTokenizer from ...tokenization_utils_base import (     BatchEncoding,     EncodedInput,    ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `tokenization_xlm_roberta`

Occurrences: 1

Context: ...s.import_utils import requires from ..xlm_roberta.tokenization_xlm_roberta import (     SPIECE_UNDERLINE,     VOCAB_FILES_NA...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `total_len`

Occurrences: 4

Context: ...n_pair_ids = len(pair_ids) if pair else 0         total_len = len_ids + len_pair_ids + (self.num_special_toke...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `truncate_sequences`

Occurrences: 2

Context: ...         overflowing_labels,             ) = self.truncate_sequences(                 ids,                 token_boxes...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `truncation_strategy`

Occurrences: 23

Context: ...batch                 of pairs) is provided with `truncation_strategy = longest_first` or `True`, an error is raised in...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...l."""  import os from shutil import copyfile from typing import Any, Optional, Union  import sentencepiece...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ... sequence when built with special tokens.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `unk_token_id`

Occurrences: 1

Context: ... spm_id + self.fairseq_offset if spm_id else self.unk_token_id      def _convert_id_to_token(self, index):      ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `vocab_file`

Occurrences: 10

Context: ...ation regarding those methods.      Args:         vocab_file (`str`):             Path to the vocabulary file....

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...conversion (string, tokens and IDs).     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...+ token_ids_1 + sep) * [0]      @property     def vocab_size(self):         return len(self.sp_model) + self.f...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `window_len`

Occurrences: 16

Context: ...f not overflowing_tokens:                         window_len = min(len(ids), stride + 1)                     e...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `word_labels`

Occurrences: 21

Context: ...** -- List of labels to be fed to a model. (when `word_labels` is specified).             - **overflowing_token...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `word_tokens`

Occurrences: 11

Context: ...                     continue                     word_tokens = self.tokenize(word)                     tokens....

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `words_example`

Occurrences: 2

Context: ...for an equal amount of examples")             for words_example, boxes_example in zip(words, boxes):             ...

[View in documentation](tokenization_layoutxlm.py_docs.md)

### `xlm_roberta`

Occurrences: 1

Context: ...from ...utils.import_utils import requires from ..xlm_roberta.tokenization_xlm_roberta import (     SPIECE_UNDE...

[View in documentation](tokenization_layoutxlm.py_docs.md)

