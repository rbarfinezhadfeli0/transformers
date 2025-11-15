# Keywords: tokenization_layoutlmv2_fast.py

**File**: `src/transformers/models/layoutlmv2/tokenization_layoutlmv2_fast.py`
**Keywords extracted**: 123

---

## Keyword Index

### `BatchEncoding`

Occurrences: 9

Context: ...ers  from ...tokenization_utils_base import (     BatchEncoding,     EncodedInput,     PaddingStrategy,     PreTo...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 1

Context: ...ch is the `ignore_index` of PyTorch's             CrossEntropyLoss.         only_label_first_subword (`bool`, *optio...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `EncodedInput`

Occurrences: 2

Context: ...zation_utils_base import (     BatchEncoding,     EncodedInput,     PaddingStrategy,     PreTokenizedInput,     ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `EncodingFast`

Occurrences: 1

Context: ...2D-Tensor]],         #                       List[EncodingFast]         #                    ]         # with ne...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `LayoutLMv2TokenizerFast`

Occurrences: 2

Context: ...txt", "tokenizer_file": "tokenizer.json"}   class LayoutLMv2TokenizerFast(PreTrainedTokenizerFast):     r"""     Construct ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `Optional`

Occurrences: 54

Context: ...izer is used. """  import json from typing import Optional, Union  from tokenizers import normalizers  from ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `PaddingStrategy`

Occurrences: 16

Context: ...import (     BatchEncoding,     EncodedInput,     PaddingStrategy,     PreTokenizedInput,     TensorType,     TextI...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `PreTokenizedInput`

Occurrences: 11

Context: ...oding,     EncodedInput,     PaddingStrategy,     PreTokenizedInput,     TensorType,     TextInput,     TextInputPair...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...trategy, ) from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import add_end_docstrings, logging ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... Defaults to -100, which is the `ignore_index` of PyTorch's             CrossEntropyLoss.         only_labe...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `TensorType`

Occurrences: 4

Context: ...,     PaddingStrategy,     PreTokenizedInput,     TensorType,     TextInput,     TextInputPair,     Truncation...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `TextInput`

Occurrences: 7

Context: ...ategy,     PreTokenizedInput,     TensorType,     TextInput,     TextInputPair,     TruncationStrategy, ) fro...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `TextInputPair`

Occurrences: 3

Context: ...okenizedInput,     TensorType,     TextInput,     TextInputPair,     TruncationStrategy, ) from ...tokenization_u...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `TruncationStrategy`

Occurrences: 8

Context: ...TensorType,     TextInput,     TextInputPair,     TruncationStrategy, ) from ...tokenization_utils_fast import PreTrai...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...atch_text_or_text_pairs, list):             raise TypeError(f"batch_text_or_text_pairs has to be a list (got ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `ValueError`

Occurrences: 10

Context: ..._is_valid_text_input(text):                 raise ValueError("text input must of type `str` (single example) o...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `WordPiece`

Occurrences: 1

Context: ... by HuggingFace's *tokenizers* library). Based on WordPiece.      This tokenizer inherits from [`PreTrainedTo...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `__call__`

Occurrences: 2

Context: ..._ENCODE_PLUS_ADDITIONAL_KWARGS_DOCSTRING)     def __call__(         self,         text: Union[TextInput, Pre...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ow_tokenizer_class = LayoutLMv2Tokenizer      def __init__(         self,         vocab_file=None,         t...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `_batch_encode_plus`

Occurrences: 4

Context: ...tes 2 methods of the slow tokenizer class, namely _batch_encode_plus and _encode_plus, in which the Rust tokenizer is ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `_encode_plus`

Occurrences: 3

Context: ...ow tokenizer class, namely _batch_encode_plus and _encode_plus, in which the Rust tokenizer is used. """  import...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `_is_valid_text_input`

Occurrences: 2

Context: ...Input type checking for clearer error         def _is_valid_text_input(t):             if isinstance(t, str):           ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `_pad`

Occurrences: 1

Context: ... verbose)          return batched_output      def _pad(         self,         encoded_inputs: Union[dict...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `add_end_docstrings`

Occurrences: 4

Context: ...port PreTrainedTokenizerFast from ...utils import add_end_docstrings, logging from .tokenization_layoutlmv2 import (  ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `add_special_tokens`

Occurrences: 20

Context: ...nion[list[int], list[list[int]]]] = None,         add_special_tokens: bool = True,         padding: Union[bool, str, P...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `attention_mask`

Occurrences: 7

Context: ...ask is None:             return_attention_mask = "attention_mask" in self.model_input_names          required_inpu...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `attribute`

Occurrences: 1

Context: ...           Default value is picked from the class attribute of the same name.             return_attention_ma...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `backend_tokenizer`

Occurrences: 2

Context: ...       )          pre_tok_state = json.loads(self.backend_tokenizer.normalizer.__getstate__())         if (          ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `batch_encode_plus`

Occurrences: 2

Context: ...ol(text_pair is not None)             return self.batch_encode_plus(                 batch_text_or_text_pairs=batch_t...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `batch_index`

Occurrences: 12

Context: ... token boxes         token_boxes = []         for batch_index in range(len(sanitized_tokens["input_ids"])):    ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `batch_text_or_text_pairs`

Occurrences: 13

Context: ... {len(text_pair)}."                 )             batch_text_or_text_pairs = list(zip(text, text_pair)) if text_pair is not ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `batched_boxes`

Occurrences: 2

Context: ...ext, text_pair)] if text_pair else [text]         batched_boxes = [boxes]         batched_word_labels = [word_lab...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `batched_input`

Occurrences: 4

Context: ...ns: bool = False, **kwargs) -> list[str]:         batched_input = [(text, pair)] if pair else [text]         enco...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `batched_output`

Occurrences: 6

Context: ...els] if word_labels is not None else None         batched_output = self._batch_encode_plus(             batched_in...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `batched_word_labels`

Occurrences: 2

Context: ...se [text]         batched_boxes = [boxes]         batched_word_labels = [word_labels] if word_labels is not None else N...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `boxes_example`

Occurrences: 2

Context: ...ount of examples")             for words_example, boxes_example in zip(words, boxes):                 if len(word...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...ng_side))          return encoded_inputs      def build_inputs_with_special_tokens(self, token_ids_0, token_ids_1=None):         """...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `cls_token`

Occurrences: 4

Context: ... batching sequences of different lengths.         cls_token (`str`, *optional*, defaults to `"[CLS]"`):      ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `cls_token_box`

Occurrences: 7

Context: ...oken which the model will try to predict.         cls_token_box (`List[int]`, *optional*, defaults to `[0, 0, 0, ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `cls_token_id`

Occurrences: 2

Context: ...          else:                     if id == self.cls_token_id:                         token_boxes_example.appe...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `do_lower_case`

Occurrences: 9

Context: ...          File containing the vocabulary.         do_lower_case (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `encode_batch`

Occurrences: 2

Context: ...r else [text]         encodings = self._tokenizer.encode_batch(             batched_input, add_special_tokens=ad...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `encode_plus`

Occurrences: 2

Context: ...          )         else:             return self.encode_plus(                 text=text,                 text_...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `encoded_inputs`

Occurrences: 36

Context: ...tched_output      def _pad(         self,         encoded_inputs: Union[dict[str, EncodedInput], BatchEncoding],  ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `filename_prefix`

Occurrences: 2

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         fil...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...NG,     LayoutLMv2Tokenizer, )   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...r padding tokens. Defaults to -100, which is the `ignore_index` of PyTorch's             CrossEntropyLoss.      ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ...    overflow_to_sample_mapping += [i] * len(toks["input_ids"])             sanitized_tokens["overflow_to_samp...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `is_batched`

Occurrences: 4

Context: ... )          if text_pair is not None:             is_batched = isinstance(text, (list, tuple))         else:  ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `is_pair`

Occurrences: 10

Context: ...)) if text_pair is not None else text             is_pair = bool(text_pair is not None)             return ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `is_pretokenized`

Occurrences: 2

Context: ...hed_input, add_special_tokens=add_special_tokens, is_pretokenized=False, **kwargs         )          return encodin...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `json`

Occurrences: 3

Context: ... in which the Rust tokenizer is used. """  import json from typing import Optional, Union  from tokenize...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `labels_example`

Occurrences: 6

Context: ...     original_index = batch_index                 labels_example = []                 for id, offset, word_id in z...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `list`

Occurrences: 66

Context: ...        text: Union[TextInput, PreTokenizedInput, list[TextInput], list[PreTokenizedInput]],         tex...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `mask_token`

Occurrences: 4

Context: ... sequence when built with special tokens.         mask_token (`str`, *optional*, defaults to `"[MASK]"`):     ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `max_length`

Occurrences: 34

Context: ...on[bool, str, TruncationStrategy] = None,         max_length: Optional[int] = None,         stride: int = 0,  ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `model`

Occurrences: 9

Context: ...values. This is the token used when training this model with masked language             modeling. This i...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `model_input_names`

Occurrences: 4

Context: ... return_attention_mask = "attention_mask" in self.model_input_names          required_input = encoded_inputs[self.mod...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `multiple`

Occurrences: 2

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `needs_to_be_padded`

Occurrences: 2

Context: ...o_multiple_of) + 1) * pad_to_multiple_of          needs_to_be_padded = padding_strategy != PaddingStrategy.DO_NOT_PAD ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `normalizers`

Occurrences: 2

Context: ...ng import Optional, Union  from tokenizers import normalizers  from ...tokenization_utils_base import (     Bat...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `offset_mapping`

Occurrences: 2

Context: ...tch_index],                     sanitized_tokens["offset_mapping"][batch_index],                     sanitized_enc...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `only_label_first_subword`

Occurrences: 7

Context: ...f PyTorch's             CrossEntropyLoss.         only_label_first_subword (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `original_index`

Occurrences: 7

Context: ...    if return_overflowing_tokens:                 original_index = sanitized_tokens["overflow_to_sample_mapping"][...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `overflow_to_sample_mapping`

Occurrences: 7

Context: ... original sample in the batch         # we add an overflow_to_sample_mapping array (see below)         sanitized_tokens = {}  ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `pad_to_max_length`

Occurrences: 2

Context: ...ackward compatibility for 'truncation_strategy', 'pad_to_max_length'         padding_strategy, truncation_strategy, m...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 27

Context: ...nal[int] = None,         stride: int = 0,         pad_to_multiple_of: Optional[int] = None,         padding_side: Opti...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ... of a sequence built with special tokens.         pad_token (`str`, *optional*, defaults to `"[PAD]"`):      ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `pad_token_box`

Occurrences: 10

Context: ...g box to use for the special [SEP] token.         pad_token_box (`List[int]`, *optional*, defaults to `[0, 0, 0, ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...ep_token_box)                     elif id == self.pad_token_id:                         token_boxes_example.appe...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `pad_token_label`

Occurrences: 10

Context: ...g box to use for the special [PAD] token.         pad_token_label (`int`, *optional*, defaults to -100):           ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `pad_token_type_id`

Occurrences: 2

Context: ...         encoded_inputs["token_type_ids"] + [self.pad_token_type_id] * difference                     )              ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `padding_side`

Occurrences: 27

Context: ...pad_to_multiple_of: Optional[int] = None,         padding_side: Optional[str] = None,         return_tensors: Op...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `padding_strategy`

Occurrences: 16

Context: ...truncation_strategy', 'pad_to_max_length'         padding_strategy, truncation_strategy, max_length, kwargs = self._...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `pre_tok_class`

Occurrences: 2

Context: ..._accents) != strip_accents         ):             pre_tok_class = getattr(normalizers, pre_tok_state.pop("type"))...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `pre_tok_state`

Occurrences: 7

Context: ...accents,             **kwargs,         )          pre_tok_state = json.loads(self.backend_tokenizer.normalizer.__...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `required_input`

Occurrences: 7

Context: ...ttention_mask" in self.model_input_names          required_input = encoded_inputs[self.model_input_names[0]]      ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `return_attention_mask`

Occurrences: 24

Context: ...rn_token_type_ids: Optional[bool] = None,         return_attention_mask: Optional[bool] = None,         return_overflowin...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `return_length`

Occurrences: 17

Context: ...    return_offsets_mapping: bool = False,         return_length: bool = False,         verbose: bool = True,     ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `return_offsets_mapping`

Occurrences: 18

Context: ...return_special_tokens_mask: bool = False,         return_offsets_mapping: bool = False,         return_length: bool = Fals...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 21

Context: ...rn_attention_mask: Optional[bool] = None,         return_overflowing_tokens: bool = False,         return_special_tokens_mask...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 17

Context: ... return_overflowing_tokens: bool = False,         return_special_tokens_mask: bool = False,         return_offsets_mapping: bo...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `return_tensors`

Occurrences: 17

Context: ...      padding_side: Optional[str] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `return_token_type_ids`

Occurrences: 17

Context: ... Optional[Union[str, TensorType]] = None,         return_token_type_ids: Optional[bool] = None,         return_attention_...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `sanitized_encodings`

Occurrences: 5

Context: ...            sanitized_tokens[key] = stack         sanitized_encodings = [e for _, item in tokens_and_encodings for e in...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `sanitized_tokens`

Occurrences: 15

Context: ...rflow_to_sample_mapping array (see below)         sanitized_tokens = {}         for key in tokens_and_encodings[0][0...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `save_directory`

Occurrences: 2

Context: ...     return output      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...elf.sep_token_id]          return output      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `sep_token`

Occurrences: 4

Context: ...set to be this             token instead.         sep_token (`str`, *optional*, defaults to `"[SEP]"`):      ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `sep_token_box`

Occurrences: 7

Context: ...g box to use for the special [CLS] token.         sep_token_box (`List[int]`, *optional*, defaults to `[1000, 100...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `sep_token_id`

Occurrences: 3

Context: ...ls_token_box)                     elif id == self.sep_token_id:                         token_boxes_example.appe...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `sequence_id`

Occurrences: 2

Context: ...     token_boxes_example = []             for id, sequence_id, word_id in zip(                 sanitized_tokens...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `sequence_ids`

Occurrences: 1

Context: ...                 sanitized_encodings[batch_index].sequence_ids,                 sanitized_encodings[batch_index]...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `set_truncation_and_padding`

Occurrences: 1

Context: ...nd restore the initial configuration         self.set_truncation_and_padding(             padding_strategy=padding_strategy,  ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = LayoutLMv2Tokenizer      def __init__(         ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `special_tokens_mask`

Occurrences: 6

Context: ...pad_token_label] * difference                 if "special_tokens_mask" in encoded_inputs:                     encoded_i...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `strip_accents`

Occurrences: 9

Context: ...om/huggingface/transformers/issues/328)).         strip_accents (`bool`, *optional*):             Whether or not ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...chEncoding(sanitized_tokens, sanitized_encodings, tensor_type=return_tensors)      def _encode_plus(         se...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `text_pair`

Occurrences: 30

Context: ...ist[TextInput], list[PreTokenizedInput]],         text_pair: Optional[Union[PreTokenizedInput, list[PreTokeni...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `token_boxes`

Occurrences: 3

Context: ...erbose)          # create the token boxes         token_boxes = []         for batch_index in range(len(sanitiz...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `token_boxes_example`

Occurrences: 7

Context: ...         original_index = batch_index             token_boxes_example = []             for id, sequence_id, word_id in ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `token_type_ids`

Occurrences: 6

Context: ...ion_mask"] + [0] * difference                 if "token_type_ids" in encoded_inputs:                     encoded_i...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...nion  from tokenizers import normalizers  from ...tokenization_utils_base import (     BatchEncoding,     EncodedInput,    ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ... TextInputPair,     TruncationStrategy, ) from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `tokenize`

Occurrences: 3

Context: ...efaults to `True`):             Whether or not to tokenize Chinese characters. This should likely be deactiv...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `tokenize_chinese_chars`

Occurrences: 4

Context: ...ubword, in case word labels are provided.         tokenize_chinese_chars (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 4

Context: ... VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt", "tokenizer_file": "tokenizer.json"}   class LayoutLMv2TokenizerFa...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `tokenizers`

Occurrences: 2

Context: ...ort json from typing import Optional, Union  from tokenizers import normalizers  from ...tokenization_utils_ba...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `tokens_and_encodings`

Occurrences: 5

Context: ...ding to batch, overflows, sequence length         tokens_and_encodings = [             self._convert_encoding(          ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `truncation_strategy`

Occurrences: 14

Context: ...chEncoding:         # Backward compatibility for 'truncation_strategy', 'pad_to_max_length'         padding_strategy, t...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...the Rust tokenizer is used. """  import json from typing import Optional, Union  from tokenizers import no...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ...t to lowercase the input when tokenizing.         unk_token (`str`, *optional*, defaults to `"[UNK]"`):      ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt", "tokenizer_file": "tokenizer.json"...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...se` (as in the original LayoutLMv2).     """      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = La...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `word_id`

Occurrences: 7

Context: ...xes_example = []             for id, sequence_id, word_id in zip(                 sanitized_tokens["input_i...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `word_ids`

Occurrences: 2

Context: ...                 sanitized_encodings[batch_index].word_ids,             ):                 if word_id is not...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `word_labels`

Occurrences: 21

Context: ...st[int]], list[list[list[int]]]]] = None,         word_labels: Optional[Union[list[int], list[list[int]]]] = No...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

### `words_example`

Occurrences: 2

Context: ...for an equal amount of examples")             for words_example, boxes_example in zip(words, boxes):             ...

[View in documentation](tokenization_layoutlmv2_fast.py_docs.md)

