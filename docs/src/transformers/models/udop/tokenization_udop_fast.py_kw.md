# Keywords: tokenization_udop_fast.py

**File**: `src/transformers/models/udop/tokenization_udop_fast.py`
**Keywords extracted**: 146

---

## Keyword Index

### `BatchEncoding`

Occurrences: 12

Context: ...ion  from ...tokenization_utils_base import (     BatchEncoding,     EncodedInput,     PreTokenizedInput,     Tex...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 1

Context: ...ch is the `ignore_index` of PyTorch's             CrossEntropyLoss.         only_label_first_subword (`bool`, *optio...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `EncodedInput`

Occurrences: 4

Context: ...zation_utils_base import (     BatchEncoding,     EncodedInput,     PreTokenizedInput,     TextInput,     TextIn...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `EncodingFast`

Occurrences: 1

Context: ...2D-Tensor]],         #                       list[EncodingFast]         #                    ]         # with ne...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...      Python's tokenizer, this method will raise `NotImplementedError`.             return_length  (`bool`, *optional*,...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `Optional`

Occurrences: 67

Context: ...os from shutil import copyfile from typing import Optional, Union  from ...tokenization_utils_base import ( ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `PaddingStrategy`

Occurrences: 18

Context: ...port PreTrainedTokenizerFast from ...utils import PaddingStrategy, TensorType, add_end_docstrings, is_sentencepiece...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `PreTokenizedInput`

Occurrences: 21

Context: ...import (     BatchEncoding,     EncodedInput,     PreTokenizedInput,     TextInput,     TextInputPair,     Truncation...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 4

Context: ...trategy, ) from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import PaddingStrategy, TensorType,...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ble values are:                  - `'pt'`: Return PyTorch `torch.Tensor` objects.                 - `'np'`:...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `TensorType`

Occurrences: 6

Context: ...kenizerFast from ...utils import PaddingStrategy, TensorType, add_end_docstrings, is_sentencepiece_available, ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `TextInput`

Occurrences: 15

Context: ...ing,     EncodedInput,     PreTokenizedInput,     TextInput,     TextInputPair,     TruncationStrategy, ) fro...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `TextInputPair`

Occurrences: 3

Context: ...dInput,     PreTokenizedInput,     TextInput,     TextInputPair,     TruncationStrategy, ) from ...tokenization_u...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `TruncationStrategy`

Occurrences: 10

Context: ...nizedInput,     TextInput,     TextInputPair,     TruncationStrategy, ) from ...tokenization_utils_fast import PreTrai...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...atch_text_or_text_pairs, list):             raise TypeError(f"batch_text_or_text_pairs has to be a list (got ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `UdopTokenizer`

Occurrences: 3

Context: ...e_available():     from .tokenization_udop import UdopTokenizer else:     UdopTokenizer = None   VOCAB_FILES_NAME...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `UdopTokenizerFast`

Occurrences: 2

Context: ...e inputs (when `return_length=True`). """   class UdopTokenizerFast(PreTrainedTokenizerFast):     """     Construct a...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `ValueError`

Occurrences: 12

Context: ...s None and text_target is None:             raise ValueError("You need to specify either `text` or `text_targe...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `__call__`

Occurrences: 3

Context: ..._docstrings(UDOP_ENCODE_KWARGS_DOCSTRING)     def __call__(         self,         text: Union[TextInput, Pre...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...    slow_tokenizer_class = UdopTokenizer      def __init__(         self,         vocab_file=None,         t...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `_batch_encode_plus_boxes`

Occurrences: 3

Context: ...         **kwargs,         )          return self._batch_encode_plus_boxes(             batch_text_or_text_pairs=batch_text_...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `_encode_plus_boxes`

Occurrences: 2

Context: ...d_encodings, tensor_type=return_tensors)      def _encode_plus_boxes(         self,         text: Union[TextInput, Pre...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `_is_valid_text_input`

Occurrences: 2

Context: ...Input type checking for clearer error         def _is_valid_text_input(t):             if isinstance(t, str):           ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `_pad`

Occurrences: 2

Context: ...okenization_layoutxlm_fast.LayoutXLMTokenizerFast._pad     def _pad(         self,         encoded_input...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `add_end_docstrings`

Occurrences: 3

Context: ...from ...utils import PaddingStrategy, TensorType, add_end_docstrings, is_sentencepiece_available, logging   if is_sent...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `add_special_tokens`

Occurrences: 25

Context: ...  UDOP_ENCODE_KWARGS_DOCSTRING = r"""             add_special_tokens (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `additional_special_tokens`

Occurrences: 4

Context: ...ubword, in case word labels are provided.         additional_special_tokens (`list[str]`, *optional*, defaults to `["<s>NOTUS...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `attention_mask`

Occurrences: 10

Context: ...Ds?](../glossary#token-type-ids)              - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `attribute`

Occurrences: 3

Context: ...enizer's default, defined by the `return_outputs` attribute.                  [What are token type IDs?](../g...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `batch_encode_plus_boxes`

Occurrences: 2

Context: ...ol(text_pair is not None)             return self.batch_encode_plus_boxes(                 batch_text_or_text_pairs=batch_t...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `batch_index`

Occurrences: 12

Context: ... token boxes         token_boxes = []         for batch_index in range(len(sanitized_tokens["input_ids"])):    ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `batch_text_or_text_pairs`

Occurrences: 14

Context: ... {len(text_pair)}."                 )             batch_text_or_text_pairs = list(zip(text, text_pair)) if text_pair is not ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `batched_boxes`

Occurrences: 2

Context: ...ext, text_pair)] if text_pair else [text]         batched_boxes = [boxes]         batched_word_labels = [word_lab...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `batched_input`

Occurrences: 4

Context: ...ns: bool = False, **kwargs) -> list[str]:         batched_input = [(text, pair)] if pair else [text]          sel...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `batched_output`

Occurrences: 6

Context: ...els] if word_labels is not None else None         batched_output = self._batch_encode_plus_boxes(             batc...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `batched_word_labels`

Occurrences: 2

Context: ...se [text]         batched_boxes = [boxes]         batched_word_labels = [word_labels] if word_labels is not None else N...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `boxes_example`

Occurrences: 2

Context: ...ount of examples")             for words_example, boxes_example in zip(words, boxes):                 if len(word...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...ng_side))          return encoded_inputs      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `call_boxes`

Occurrences: 2

Context: ...itch_to_input_mode()             encodings = self.call_boxes(text=text, text_pair=text_pair, boxes=boxes, word...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `can_save_slow_tokenizer`

Occurrences: 1

Context: ...l[str] = None) -> tuple[str]:         if not self.can_save_slow_tokenizer:             raise ValueError(                 "Y...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `char_end`

Occurrences: 1

Context: ...           Whether or not to return `(char_start, char_end)` for each token.                  This is only a...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `char_start`

Occurrences: 1

Context: ...lse`):                 Whether or not to return `(char_start, char_end)` for each token.                  This...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 5

Context: ...nizer and vocabulary. Same as doing         `self.convert_tokens_to_ids(self.tokenize(text))`.             text (`str`, `...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ... for UDOP model."""  import os from shutil import copyfile from typing import Optional, Union  from ...token...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...rn token_ids_0 + sep + token_ids_1 + sep      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...t is not provided.                 - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `do_not_truncate`

Occurrences: 1

Context: ...airs) is provided.                 - `False` or `'do_not_truncate'` (default): No truncation (i.e., can output batc...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `encode_batch`

Occurrences: 2

Context: ...ns         )          encodings = self._tokenizer.encode_batch(             batched_input, add_special_tokens=ad...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `encode_boxes`

Occurrences: 1

Context: ... verbose)          return batched_output      def encode_boxes(         self,         text: Union[TextInput, Pre...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `encode_plus`

Occurrences: 1

Context: ...ces/int-sequence (see                 details in `encode_plus`).         """          # Backward compatibility ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `encode_plus_boxes`

Occurrences: 3

Context: ...          )         else:             return self.encode_plus_boxes(                 text=text,                 text_...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `encode_special_tokens`

Occurrences: 2

Context: ...ir)] if pair else [text]          self._tokenizer.encode_special_tokens = kwargs.pop(             "split_special_tokens",...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `encoded_inputs`

Occurrences: 38

Context: ...ids`                 method).         """         encoded_inputs = self.encode_plus_boxes(             text,      ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...:             Path to the tokenizer file.         eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `file_utils`

Occurrences: 2

Context: ...r model.             padding (`bool`, `str` or [`~file_utils.PaddingStrategy`], *optional*, defaults to `False...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...nizer_file": "tokenizer.json"}   logger = logging.get_logger(__name__)  UDOP_ENCODE_KWARGS_DOCSTRING = r"""   ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...r padding tokens. Defaults to -100, which is the `ignore_index` of PyTorch's             CrossEntropyLoss.      ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `input_ids`

Occurrences: 13

Context: ...ing`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model.     ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `is_batched`

Occurrences: 4

Context: ... )          if text_pair is not None:             is_batched = isinstance(text, (list, tuple))         else:  ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `is_pair`

Occurrences: 10

Context: ...)) if text_pair is not None else text             is_pair = bool(text_pair is not None)             return ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `is_pretokenized`

Occurrences: 2

Context: ...hed_input, add_special_tokens=add_special_tokens, is_pretokenized=False, **kwargs         )          return encodin...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `is_sentencepiece_available`

Occurrences: 2

Context: ... PaddingStrategy, TensorType, add_end_docstrings, is_sentencepiece_available, logging   if is_sentencepiece_available():     f...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `is_split_into_words`

Occurrences: 6

Context: ...nal[int] = None,         stride: int = 0,         is_split_into_words: bool = False,         pad_to_multiple_of: Option...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `labels_example`

Occurrences: 6

Context: ...     original_index = batch_index                 labels_example = []                 previous_token_empty = False...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `list`

Occurrences: 159

Context: ...           If set, will return tensors instead of list of python integers. Acceptable values are:       ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `longest_first`

Occurrences: 2

Context: ... following values:                  - `True` or `'longest_first'`: Truncate to a maximum length specified with th...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `max_length`

Occurrences: 46

Context: ...       sequence if provided).                 - `'max_length'`: Pad to a maximum length specified with the arg...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `model`

Occurrences: 22

Context: ...nder the License """Tokenization classes for UDOP model."""  import os from shutil import copyfile from t...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `model_input_names`

Occurrences: 7

Context: ...r               if *"token_type_ids"* is in `self.model_input_names`).                [What are token type IDs?](../g...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `multiple`

Occurrences: 3

Context: ...                If set will pad the sequence to a multiple of the provided value. This is especially useful ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `needs_to_be_padded`

Occurrences: 2

Context: ...o_multiple_of) + 1) * pad_to_multiple_of          needs_to_be_padded = padding_strategy != PaddingStrategy.DO_NOT_PAD ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `num_truncated_tokens`

Occurrences: 1

Context: ...return_overflowing_tokens=True`).             - **num_truncated_tokens** -- Number of tokens truncated (when a `max_leng...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `offset_mapping`

Occurrences: 2

Context: ...tch_index],                     sanitized_tokens["offset_mapping"][batch_index],                     sanitized_enc...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `only_first`

Occurrences: 1

Context: ... batch of pairs) is provided.                 - `'only_first'`: Truncate to a maximum length specified with th...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `only_label_first_subword`

Occurrences: 7

Context: ...f PyTorch's             CrossEntropyLoss.         only_label_first_subword (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `only_second`

Occurrences: 1

Context: ... batch of pairs) is provided.                 - `'only_second'`: Truncate to a maximum length specified with th...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `original_index`

Occurrences: 7

Context: ...    if return_overflowing_tokens:                 original_index = sanitized_tokens["overflow_to_sample_mapping"][...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `out_vocab_file`

Occurrences: 4

Context: ...ould be a directory.")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `overflow_to_sample_mapping`

Occurrences: 7

Context: ... original sample in the batch         # we add an overflow_to_sample_mapping array (see below)         sanitized_tokens = {}  ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `overflowing_tokens`

Occurrences: 1

Context: ...when `word_labels` is specified).             - **overflowing_tokens** -- List of overflowing tokens sequences (when a...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `pad_to_max_length`

Occurrences: 2

Context: ...ackward compatibility for 'truncation_strategy', 'pad_to_max_length'         padding_strategy, truncation_strategy, m...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 28

Context: ...nes the number of overlapping tokens.             pad_to_multiple_of (`int`, *optional*):                 If set will ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `pad_token_box`

Occurrences: 10

Context: ...g box to use for the special [SEP] token.         pad_token_box (`list[int]`, *optional*, defaults to `[0, 0, 0, ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...ep_token_box)                     elif id == self.pad_token_id:                         token_boxes_example.appe...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `pad_token_label`

Occurrences: 10

Context: ...g box to use for the special [PAD] token.         pad_token_label (`int`, *optional*, defaults to -100):           ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `pad_token_type_id`

Occurrences: 2

Context: ...         encoded_inputs["token_type_ids"] + [self.pad_token_type_id] * difference                     )              ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `padding_side`

Occurrences: 27

Context: ...pad_to_multiple_of: Optional[int] = None,         padding_side: Optional[str] = None,         return_tensors: Op...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `padding_strategy`

Occurrences: 16

Context: ...truncation_strategy', 'pad_to_max_length'         padding_strategy, truncation_strategy, max_length, kwargs = self._...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `previous_token_empty`

Occurrences: 4

Context: ...              labels_example = []                 previous_token_empty = False                 for id, offset, word_id i...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `required_input`

Occurrences: 7

Context: ...ttention_mask" in self.model_input_names          required_input = encoded_inputs[self.model_input_names[0]]      ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `return_attention_mask`

Occurrences: 26

Context: ...ype IDs?](../glossary#token-type-ids)             return_attention_mask (`bool`, *optional*):                 Whether to ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `return_length`

Occurrences: 19

Context: ...hod will raise `NotImplementedError`.             return_length  (`bool`, *optional*, defaults to `False`):      ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `return_offsets_mapping`

Occurrences: 19

Context: ...turn special tokens mask information.             return_offsets_mapping (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `return_outputs`

Occurrences: 2

Context: ...the specific tokenizer's default, defined by the `return_outputs` attribute.                  [What are token type...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 25

Context: ...overflowing tokens returned when                 `return_overflowing_tokens=True` will contain some tokens from the end of th...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 19

Context: ...     of returning overflowing tokens.             return_special_tokens_mask (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `return_tensors`

Occurrences: 21

Context: ... compute capability `>= 7.5` (Volta).             return_tensors (`str` or [`~file_utils.TensorType`], *optional*)...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `return_token_type_ids`

Occurrences: 19

Context: ...`: Return Numpy `np.ndarray` objects.             return_token_type_ids (`bool`, *optional*):                 Whether to ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `sanitized_encodings`

Occurrences: 5

Context: ...            sanitized_tokens[key] = stack         sanitized_encodings = [e for _, item in tokens_and_encodings for e in...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `sanitized_tokens`

Occurrences: 15

Context: ...rflow_to_sample_mapping array (see below)         sanitized_tokens = {}         for key in tokens_and_encodings[0][0...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...ast.save_vocabulary     def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 2

Context: ...okenization_layoutxlm_fast.LayoutXLMTokenizerFast.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `sep_token`

Occurrences: 5

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          sep_token (`str`, ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `sep_token_box`

Occurrences: 7

Context: ... batching sequences of different lengths.         sep_token_box (`list[int]`, *optional*, defaults to `[1000, 100...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `sep_token_id`

Occurrences: 4

Context: ...          else:                     if id == self.sep_token_id:                         token_boxes_example.appe...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `sequence_id`

Occurrences: 2

Context: ...     token_boxes_example = []             for id, sequence_id, word_id in zip(                 sanitized_tokens...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `sequence_ids`

Occurrences: 1

Context: ...                 sanitized_encodings[batch_index].sequence_ids,                 sanitized_encodings[batch_index]...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `set_truncation_and_padding`

Occurrences: 1

Context: ...nd restore the initial configuration         self.set_truncation_and_padding(             padding_strategy=padding_strategy,  ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...zation classes for UDOP model."""  import os from shutil import copyfile from typing import Optional, Unio...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = UdopTokenizer      def __init__(         self, ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `special_tokens_mask`

Occurrences: 7

Context: ...return_overflowing_tokens=True`).             - **special_tokens_mask** -- List of 0s and 1s, with 1 specifying added s...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `split_special_tokens`

Occurrences: 1

Context: ....encode_special_tokens = kwargs.pop(             "split_special_tokens", self._tokenizer.encode_special_tokens         )...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `target_encodings`

Occurrences: 3

Context: ...        self._switch_to_target_mode()             target_encodings = self._call_one(text=text_target, text_pair=text...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...chEncoding(sanitized_tokens, sanitized_encodings, tensor_type=return_tensors)      def _encode_plus_boxes(     ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `text_pair`

Occurrences: 38

Context: ...tInput], list[PreTokenizedInput]] = None,         text_pair: Optional[Union[PreTokenizedInput, list[PreTokeni...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `text_pair_target`

Occurrences: 2

Context: ...tInput], list[PreTokenizedInput]] = None,         text_pair_target: Optional[             Union[TextInput, PreTokeni...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `text_target`

Occurrences: 7

Context: ...nion[list[int], list[list[int]]]] = None,         text_target: Union[TextInput, PreTokenizedInput, list[TextInp...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `token_boxes`

Occurrences: 3

Context: ...erbose)          # create the token boxes         token_boxes = []         for batch_index in range(len(sanitiz...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `token_boxes_example`

Occurrences: 6

Context: ...         original_index = batch_index             token_boxes_example = []             for id, sequence_id, word_id in ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `token_type_ids`

Occurrences: 8

Context: ...ding boxes to be fed to a model.              - **token_type_ids** -- List of token type ids to be fed to a model ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `tokenization_layoutxlm_fast`

Occurrences: 3

Context: ...      # Copied from transformers.models.layoutxlm.tokenization_layoutxlm_fast.LayoutXLMTokenizerFast.tokenize     def tokenize(...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `tokenization_udop`

Occurrences: 1

Context: ...ging   if is_sentencepiece_available():     from .tokenization_udop import UdopTokenizer else:     UdopTokenizer = No...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `tokenization_utils_base`

Occurrences: 2

Context: ...yfile from typing import Optional, Union  from ...tokenization_utils_base import (     BatchEncoding,     EncodedInput,    ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ... TextInputPair,     TruncationStrategy, ) from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `tokenize`

Occurrences: 9

Context: ...rnings.             **kwargs: passed to the `self.tokenize()` method          Return:             [`BatchEnc...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 5

Context: ...CAB_FILES_NAMES = {"vocab_file": "spiece.model", "tokenizer_file": "tokenizer.json"}   logger = logging.get_logger...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `tokens_and_encodings`

Occurrences: 5

Context: ...ding to batch, overflows, sequence length         tokens_and_encodings = [             self._convert_encoding(          ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `transformers.models.layoutxlm.tokenization_layoutxlm_fast.LayoutXLMTokenizerFast._pad`

Occurrences: 1

Context: ...           **kwargs,         )      # Copied from transformers.models.layoutxlm.tokenization_layoutxlm_fast.LayoutXLMTokenizerFast._pad     def _pad(         self,         encoded_input...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `transformers.models.layoutxlm.tokenization_layoutxlm_fast.LayoutXLMTokenizerFast.save_vocabulary`

Occurrences: 1

Context: ...sep + token_ids_1 + sep) * [0]      # Copied from transformers.models.layoutxlm.tokenization_layoutxlm_fast.LayoutXLMTokenizerFast.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `transformers.models.layoutxlm.tokenization_layoutxlm_fast.LayoutXLMTokenizerFast.tokenize`

Occurrences: 1

Context: ...       **kwargs,             )      # Copied from transformers.models.layoutxlm.tokenization_layoutxlm_fast.LayoutXLMTokenizerFast.tokenize     def tokenize(self, text: str, pair: Optional[...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `truncation_strategy`

Occurrences: 15

Context: ...batch                 of pairs) is provided with `truncation_strategy = longest_first` or `True`, an error is raised in...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...l."""  import os from shutil import copyfile from typing import Optional, Union  from ...tokenization_util...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ... of a sequence built with special tokens.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `vocab_file`

Occurrences: 9

Context: ...     UdopTokenizer = None   VOCAB_FILES_NAMES = {"vocab_file": "spiece.model", "tokenizer_file": "tokenizer.js...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...pecial tokens used by the tokenizer.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `word_id`

Occurrences: 7

Context: ...xes_example = []             for id, sequence_id, word_id in zip(                 sanitized_tokens["input_i...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `word_ids`

Occurrences: 2

Context: ...                 sanitized_encodings[batch_index].word_ids,             ):                 if word_id is not...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `word_labels`

Occurrences: 28

Context: ...** -- List of labels to be fed to a model. (when `word_labels` is specified).             - **overflowing_token...

[View in documentation](tokenization_udop_fast.py_docs.md)

### `words_example`

Occurrences: 2

Context: ...for an equal amount of examples")             for words_example, boxes_example in zip(words, boxes):             ...

[View in documentation](tokenization_udop_fast.py_docs.md)

