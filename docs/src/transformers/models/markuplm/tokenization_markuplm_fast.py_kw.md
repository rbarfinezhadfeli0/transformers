# Keywords: tokenization_markuplm_fast.py

**File**: `src/transformers/models/markuplm/tokenization_markuplm_fast.py`
**Keywords extracted**: 154

---

## Keyword Index

### `AddedToken`

Occurrences: 8

Context: ...ls_base import (     ENCODE_KWARGS_DOCSTRING,     AddedToken,     BatchEncoding,     EncodedInput,     PreToke...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `BatchEncoding`

Occurrences: 9

Context: ...     ENCODE_KWARGS_DOCSTRING,     AddedToken,     BatchEncoding,     EncodedInput,     PreTokenizedInput,     Tex...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `ByteLevel`

Occurrences: 1

Context: ...ffsets=False` we don't need to do add `processors.ByteLevel(trim_offsets=False)`             # because it's n...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `EncodedInput`

Occurrences: 2

Context: ...DOCSTRING,     AddedToken,     BatchEncoding,     EncodedInput,     PreTokenizedInput,     TextInput,     TextIn...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `EncodingFast`

Occurrences: 1

Context: ...]] or list[dict[str, 2D-Tensor]],         #  list[EncodingFast]) with nested dimensions corresponding to batch, ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `MARKUPLM_ENCODE_PLUS_ADDITIONAL_KWARGS_DOCSTRING`

Occurrences: 4

Context: ...import logging from .tokenization_markuplm import MARKUPLM_ENCODE_PLUS_ADDITIONAL_KWARGS_DOCSTRING, MarkupLMTokenizer   logger = logging.get_logger(...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `MarkupLMTokenizerFast`

Occurrences: 4

Context: ...        prev_char = char     return pairs   class MarkupLMTokenizerFast(PreTrainedTokenizerFast):     r"""     Construct ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...because it's not doing anything             raise NotImplementedError(                 "`trim_offsets=True` is not impl...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `Optional`

Occurrences: 57

Context: ...rom functools import lru_cache from typing import Optional, Union  from tokenizers import processors  from ....

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `PaddingStrategy`

Occurrences: 16

Context: ...zers import processors  from ...file_utils import PaddingStrategy, TensorType, add_end_docstrings from ...tokenizat...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `PreTokenizedInput`

Occurrences: 11

Context: ...edToken,     BatchEncoding,     EncodedInput,     PreTokenizedInput,     TextInput,     TextInputPair,     Truncation...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 1

Context: ... `xpath_tags_seq`. This tokenizer inherits from [`PreTrainedTokenizer`] which     contains most of the main methods.   ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...trategy, ) from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import logging from .tokenization_m...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `TensorType`

Occurrences: 4

Context: ...ssors  from ...file_utils import PaddingStrategy, TensorType, add_end_docstrings from ...tokenization_utils_ba...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `TextInput`

Occurrences: 7

Context: ...ing,     EncodedInput,     PreTokenizedInput,     TextInput,     TextInputPair,     TruncationStrategy, ) fro...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `TextInputPair`

Occurrences: 3

Context: ...dInput,     PreTokenizedInput,     TextInput,     TextInputPair,     TruncationStrategy, ) from ...tokenization_u...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `TruncationStrategy`

Occurrences: 8

Context: ...nizedInput,     TextInput,     TextInputPair,     TruncationStrategy, ) from ...tokenization_utils_fast import PreTrai...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...atch_text_or_text_pairs, list):             raise TypeError(f"batch_text_or_text_pairs has to be a list (got ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ..._is_valid_text_input(text):                 raise ValueError("text input must of type `str` (single example) o...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `__call__`

Occurrences: 2

Context: ..._ENCODE_PLUS_ADDITIONAL_KWARGS_DOCSTRING)     def __call__(         self,         text: Union[TextInput, Pre...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...slow_tokenizer_class = MarkupLMTokenizer      def __init__(         self,         vocab_file,         merges...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `_batch_encode_plus`

Occurrences: 4

Context: ...tes 2 methods of the slow tokenizer class, namely _batch_encode_plus and _encode_plus, in which the Rust tokenizer is ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `_encode_plus`

Occurrences: 3

Context: ...ow tokenizer class, namely _batch_encode_plus and _encode_plus, in which the Rust tokenizer is used. """  import...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `_is_valid_text_input`

Occurrences: 2

Context: ...Input type checking for clearer error         def _is_valid_text_input(t):             if isinstance(t, str):           ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `_pad`

Occurrences: 1

Context: ... verbose)          return batched_output      def _pad(         self,         encoded_inputs: Union[dict...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `add_end_docstrings`

Occurrences: 4

Context: ......file_utils import PaddingStrategy, TensorType, add_end_docstrings from ...tokenization_utils_base import (     ENCO...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `add_prefix_space`

Occurrences: 9

Context: ...oken which the model will try to predict.         add_prefix_space (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `add_special_tokens`

Occurrences: 20

Context: ...nion[list[int], list[list[int]]]] = None,         add_special_tokens: bool = True,         padding: Union[bool, str, P...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `attention_mask`

Occurrences: 8

Context: ...rn HTML strings into to token-level `input_ids`, `attention_mask`,     `token_type_ids`, `xpath_tags_seq` and `xpa...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `attribute`

Occurrences: 1

Context: ...           Default value is picked from the class attribute of the same name.             return_attention_ma...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `backend_tokenizer`

Occurrences: 2

Context: ...      tokenizer_component_instance = getattr(self.backend_tokenizer, tokenizer_component, None)         if tokenizer_...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `batch_encode_plus`

Occurrences: 2

Context: ...ol(text_pair is not None)             return self.batch_encode_plus(                 batch_text_or_text_pairs=batch_t...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `batch_index`

Occurrences: 12

Context: ..._seq = []         xpath_subs_seq = []         for batch_index in range(len(sanitized_tokens["input_ids"])):    ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `batch_text_or_text_pairs`

Occurrences: 13

Context: ... {len(text_pair)}."                 )             batch_text_or_text_pairs = list(zip(text, text_pair)) if text_pair is not ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `batched_input`

Occurrences: 4

Context: ...ns: bool = False, **kwargs) -> list[str]:         batched_input = [(text, pair)] if pair else [text]         enco...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `batched_node_labels`

Occurrences: 2

Context: ... [text]         batched_xpaths = [xpaths]         batched_node_labels = [node_labels] if node_labels is not None else N...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `batched_output`

Occurrences: 6

Context: ...els] if node_labels is not None else None         batched_output = self._batch_encode_plus(             batched_in...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `batched_xpaths`

Occurrences: 2

Context: ...ext, text_pair)] if text_pair else [text]         batched_xpaths = [xpaths]         batched_node_labels = [node_la...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `bos_token`

Occurrences: 8

Context: ....html#bytes.decode) for more information.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...ng_side))          return encoded_inputs      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `bytes_to_unicode`

Occurrences: 1

Context: ...kenizer_file": "tokenizer.json"}   @lru_cache def bytes_to_unicode():     """     Returns list of utf-8 byte and a m...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `changes_to_apply`

Occurrences: 3

Context: ...  state["cls"] = tuple(state["cls"])              changes_to_apply = False              if state.get("add_prefix_spa...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `cls_token`

Occurrences: 9

Context: ...g of             sequence. The token used is the `cls_token`.              </Tip>          eos_token (`str`, ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `cls_token_id`

Occurrences: 4

Context: ...         else:                     if id in [self.cls_token_id, self.sep_token_id, self.pad_token_id]:          ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `component_class`

Occurrences: 2

Context: ...             if changes_to_apply:                 component_class = getattr(processors, state.pop("type"))         ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 1

Context: ... + token_ids_0 + sep + token_ids_1 + sep      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `encode_batch`

Occurrences: 2

Context: ...r else [text]         encodings = self._tokenizer.encode_batch(             batched_input, add_special_tokens=ad...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `encode_plus`

Occurrences: 2

Context: ...          )         else:             return self.encode_plus(                 text=text,                 text_...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `encoded_inputs`

Occurrences: 42

Context: ...tched_output      def _pad(         self,         encoded_inputs: Union[dict[str, EncodedInput], BatchEncoding],  ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `eos_token`

Occurrences: 8

Context: ... is the `cls_token`.              </Tip>          eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `file_utils`

Occurrences: 1

Context: ...Union  from tokenizers import processors  from ...file_utils import PaddingStrategy, TensorType, add_end_docst...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `filename_prefix`

Occurrences: 2

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         fil...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `functools`

Occurrences: 1

Context: ...the Rust tokenizer is used. """  import json from functools import lru_cache from typing import Optional, Uni...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...S_DOCSTRING, MarkupLMTokenizer   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `get_pairs`

Occurrences: 1

Context: ...) for n in cs]     return dict(zip(bs, cs))   def get_pairs(word):     """     Return set of symbol pairs in ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `get_xpath_seq`

Occurrences: 2

Context: ...first_subword = only_label_first_subword      def get_xpath_seq(self, xpath):         """         Given the xpath...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `input_ids`

Occurrences: 10

Context: ...be used to turn HTML strings into to token-level `input_ids`, `attention_mask`,     `token_type_ids`, `xpath_...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `is_batched`

Occurrences: 4

Context: ... )          if text_pair is not None:             is_batched = isinstance(text, (list, tuple))         else:  ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `is_pair`

Occurrences: 10

Context: ...)) if text_pair is not None else text             is_pair = bool(text_pair is not None)             return ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `is_pretokenized`

Occurrences: 2

Context: ...hed_input, add_special_tokens=add_special_tokens, is_pretokenized=False, **kwargs         )          return encodin...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `json`

Occurrences: 4

Context: ... in which the Rust tokenizer is used. """  import json from functools import lru_cache from typing impor...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `labels_example`

Occurrences: 6

Context: ...     original_index = batch_index                 labels_example = []                 for id, offset, word_id in z...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `list`

Occurrences: 119

Context: ...cache def bytes_to_unicode():     """     Returns list of utf-8 byte and a mapping to unicode strings. W...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `logging`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import logging from .tokenization_markuplm import MARKUPLM_ENCOD...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `lru_cache`

Occurrences: 2

Context: ...r is used. """  import json from functools import lru_cache from typing import Optional, Union  from tokenize...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `mask_token`

Occurrences: 8

Context: ... batching sequences of different lengths.         mask_token (`str`, *optional*, defaults to `"<mask>"`):     ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `max_depth`

Occurrences: 11

Context: ..."<mask>",         add_prefix_space=False,         max_depth=50,         max_width=1000,         pad_width=100...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `max_length`

Occurrences: 34

Context: ...on[bool, str, TruncationStrategy] = None,         max_length: Optional[int] = None,         stride: int = 0,  ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `max_width`

Occurrences: 6

Context: ...prefix_space=False,         max_depth=50,         max_width=1000,         pad_width=1001,         pad_token_l...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `merges_file`

Occurrences: 5

Context: ...VOCAB_FILES_NAMES = {"vocab_file": "vocab.json", "merges_file": "merges.txt", "tokenizer_file": "tokenizer.json...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `model`

Occurrences: 9

Context: ...values. This is the token used when training this model with masked language             modeling. This i...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `model_input_names`

Occurrences: 4

Context: ... return_attention_mask = "attention_mask" in self.model_input_names          required_input = encoded_inputs[self.mod...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `multiple`

Occurrences: 2

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `name_subs`

Occurrences: 4

Context: ...nit.strip():                 continue             name_subs = unit.strip().split("[")             tag_name = ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `needs_to_be_padded`

Occurrences: 2

Context: ...o_multiple_of) + 1) * pad_to_multiple_of          needs_to_be_padded = padding_strategy != PaddingStrategy.DO_NOT_PAD ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `new_value`

Occurrences: 2

Context: ...tr(processors, state.pop("type"))                 new_value = component_class(**state)                 setatt...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `node_labels`

Occurrences: 21

Context: ...st[int]], list[list[list[int]]]]] = None,         node_labels: Optional[Union[list[int], list[list[int]]]] = No...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `nodes_example`

Occurrences: 2

Context: ... for an equal amount of examples"             for nodes_example, xpaths_example in zip(nodes, xpaths):           ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `offset_mapping`

Occurrences: 2

Context: ...tch_index],                     sanitized_tokens["offset_mapping"][batch_index],                     sanitized_enc...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `only_label_first_subword`

Occurrences: 6

Context: ...width=1001,         pad_token_label=-100,         only_label_first_subword=True,         trim_offsets=False,         **kwarg...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `original_index`

Occurrences: 7

Context: ...    if return_overflowing_tokens:                 original_index = sanitized_tokens["overflow_to_sample_mapping"][...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `overflow_to_sample_mapping`

Occurrences: 7

Context: ... original sample in the batch         # we add an overflow_to_sample_mapping array (see below)         sanitized_tokens = {}  ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `pad_tag_id`

Occurrences: 3

Context: ...elf.unk_tag_id = len(self.tags_dict)         self.pad_tag_id = self.unk_tag_id + 1         self.pad_xpath_tags...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `pad_to_max_length`

Occurrences: 2

Context: ...ackward compatibility for 'truncation_strategy', 'pad_to_max_length'         padding_strategy, truncation_strategy, m...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 27

Context: ...nal[int] = None,         stride: int = 0,         pad_to_multiple_of: Optional[int] = None,         padding_side: Opti...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `pad_token`

Occurrences: 8

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...id in [self.cls_token_id, self.sep_token_id, self.pad_token_id]:                         xpath_tags_seq_example....

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `pad_token_label`

Occurrences: 9

Context: ...  max_width=1000,         pad_width=1001,         pad_token_label=-100,         only_label_first_subword=True,     ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `pad_token_type_id`

Occurrences: 2

Context: ...         encoded_inputs["token_type_ids"] + [self.pad_token_type_id] * difference                     )              ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `pad_width`

Occurrences: 7

Context: ...    max_depth=50,         max_width=1000,         pad_width=1001,         pad_token_label=-100,         only_...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `pad_xpath_subs_seq`

Occurrences: 5

Context: ...= [self.pad_tag_id] * self.max_depth         self.pad_xpath_subs_seq = [self.pad_width] * self.max_depth         self....

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `pad_xpath_tags_seq`

Occurrences: 5

Context: ...elf.pad_tag_id = self.unk_tag_id + 1         self.pad_xpath_tags_seq = [self.pad_tag_id] * self.max_depth         self...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `padding_side`

Occurrences: 27

Context: ...pad_to_multiple_of: Optional[int] = None,         padding_side: Optional[str] = None,         return_tensors: Op...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `padding_strategy`

Occurrences: 16

Context: ...truncation_strategy', 'pad_to_max_length'         padding_strategy, truncation_strategy, max_length, kwargs = self._...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `post_processor`

Occurrences: 1

Context: ..._dict = tags_dict          tokenizer_component = "post_processor"         tokenizer_component_instance = getattr(s...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `post_processor_class`

Occurrences: 1

Context: ...and 'cls' must be cased in tuples for the object `post_processor_class`             if "sep" in state:                 s...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `prev_char`

Occurrences: 3

Context: ...ength     strings).     """     pairs = set()     prev_char = word[0]     for char in word[1:]:         pairs...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `processors`

Occurrences: 4

Context: ...ng import Optional, Union  from tokenizers import processors  from ...file_utils import PaddingStrategy, Tenso...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `required_input`

Occurrences: 7

Context: ...ttention_mask" in self.model_input_names          required_input = encoded_inputs[self.model_input_names[0]]      ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `return_attention_mask`

Occurrences: 24

Context: ...rn_token_type_ids: Optional[bool] = None,         return_attention_mask: Optional[bool] = None,         return_overflowin...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `return_length`

Occurrences: 17

Context: ...    return_offsets_mapping: bool = False,         return_length: bool = False,         verbose: bool = True,     ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `return_offsets_mapping`

Occurrences: 18

Context: ...return_special_tokens_mask: bool = False,         return_offsets_mapping: bool = False,         return_length: bool = Fals...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 21

Context: ...rn_attention_mask: Optional[bool] = None,         return_overflowing_tokens: bool = False,         return_special_tokens_mask...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 17

Context: ... return_overflowing_tokens: bool = False,         return_special_tokens_mask: bool = False,         return_offsets_mapping: bo...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `return_tensors`

Occurrences: 17

Context: ...      padding_side: Optional[str] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `return_token_type_ids`

Occurrences: 17

Context: ... Optional[Union[str, TensorType]] = None,         return_token_type_ids: Optional[bool] = None,         return_attention_...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `sanitized_encodings`

Occurrences: 5

Context: ...            sanitized_tokens[key] = stack         sanitized_encodings = [e for _, item in tokens_and_encodings for e in...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `sanitized_tokens`

Occurrences: 16

Context: ...rflow_to_sample_mapping array (see below)         sanitized_tokens = {}         for key in tokens_and_encodings[0][0...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `save_directory`

Occurrences: 2

Context: ...ids_1 + sep) * [0]      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...n_ids_0 + sep + token_ids_1 + sep) * [0]      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `sep_token`

Occurrences: 9

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          sep_token (`str`, ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `sep_token_id`

Occurrences: 4

Context: ...                if id in [self.cls_token_id, self.sep_token_id, self.pad_token_id]:                         xpat...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `sequence_id`

Occurrences: 2

Context: ...  xpath_subs_seq_example = []             for id, sequence_id, word_id in zip(                 sanitized_tokens...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `sequence_ids`

Occurrences: 1

Context: ...                 sanitized_encodings[batch_index].sequence_ids,                 sanitized_encodings[batch_index]...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `set_truncation_and_padding`

Occurrences: 1

Context: ...nd restore the initial configuration         self.set_truncation_and_padding(             padding_strategy=padding_strategy,  ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = MarkupLMTokenizer      def __init__(         se...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `special_tokens_mask`

Occurrences: 6

Context: ...pad_token_label] * difference                 if "special_tokens_mask" in encoded_inputs:                     encoded_i...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `tag_name`

Occurrences: 2

Context: ...  name_subs = unit.strip().split("[")             tag_name = name_subs[0]             sub = 0 if len(name_su...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `tags_dict`

Occurrences: 7

Context: ...         vocab_file,         merges_file,         tags_dict,         tokenizer_file=None,         errors="rep...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...chEncoding(sanitized_tokens, sanitized_encodings, tensor_type=return_tensors)      def _encode_plus(         se...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `text_pair`

Occurrences: 30

Context: ...ist[TextInput], list[PreTokenizedInput]],         text_pair: Optional[Union[PreTokenizedInput, list[PreTokeni...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `token_type_ids`

Occurrences: 7

Context: ...o token-level `input_ids`, `attention_mask`,     `token_type_ids`, `xpath_tags_seq` and `xpath_tags_seq`. This tok...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `tokenization_markuplm`

Occurrences: 1

Context: ...dTokenizerFast from ...utils import logging from .tokenization_markuplm import MARKUPLM_ENCODE_PLUS_ADDITIONAL_KWARGS_DOC...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...gStrategy, TensorType, add_end_docstrings from ...tokenization_utils_base import (     ENCODE_KWARGS_DOCSTRING,     AddedTo...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ... TextInputPair,     TruncationStrategy, ) from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `tokenize`

Occurrences: 2

Context: ...BatchEncoding:         """         Main method to tokenize and prepare for the model one or several sequence...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `tokenizer_component`

Occurrences: 3

Context: ...   )          self.tags_dict = tags_dict          tokenizer_component = "post_processor"         tokenizer_component_in...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `tokenizer_component_instance`

Occurrences: 3

Context: ...   tokenizer_component = "post_processor"         tokenizer_component_instance = getattr(self.backend_tokenizer, tokenizer_compo...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 4

Context: ...ile": "vocab.json", "merges_file": "merges.txt", "tokenizer_file": "tokenizer.json"}   @lru_cache def bytes_to_uni...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `tokenizers`

Occurrences: 2

Context: ...ru_cache from typing import Optional, Union  from tokenizers import processors  from ...file_utils import Padd...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `tokens_and_encodings`

Occurrences: 5

Context: ...ding to batch, overflows, sequence length         tokens_and_encodings = [             self._convert_encoding(          ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `trim_offsets`

Occurrences: 7

Context: ...0,         only_label_first_subword=True,         trim_offsets=False,         **kwargs,     ):         bos_token...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `truncation_strategy`

Occurrences: 14

Context: ...chEncoding:         # Backward compatibility for 'truncation_strategy', 'pad_to_max_length'         padding_strategy, t...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ... import json from functools import lru_cache from typing import Optional, Union  from tokenizers import pr...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `unk_tag_id`

Occurrences: 3

Context: ...h         self.pad_width = pad_width         self.unk_tag_id = len(self.tags_dict)         self.pad_tag_id = s...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `unk_token`

Occurrences: 8

Context: ... sequence when built with special tokens.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `vocab_file`

Occurrences: 5

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.json", "merges_file": "merges.txt", "tok...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...ng of words by the preceding space).     """      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = Ma...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `word_id`

Occurrences: 7

Context: ...seq_example = []             for id, sequence_id, word_id in zip(                 sanitized_tokens["input_i...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `word_ids`

Occurrences: 2

Context: ...                 sanitized_encodings[batch_index].word_ids,             ):                 if word_id is not...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `xpath_subs_list`

Occurrences: 9

Context: ...         """         xpath_tags_list = []         xpath_subs_list = []          xpath_units = xpath.split("/")     ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `xpath_subs_seq`

Occurrences: 10

Context: ...nd subscripts         xpath_tags_seq = []         xpath_subs_seq = []         for batch_index in range(len(sanitiz...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `xpath_subs_seq_example`

Occurrences: 5

Context: ...          xpath_tags_seq_example = []             xpath_subs_seq_example = []             for id, sequence_id, word_id in ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `xpath_tags_list`

Occurrences: 9

Context: ...aking into account max depth.         """         xpath_tags_list = []         xpath_subs_list = []          xpath_...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `xpath_tags_seq`

Occurrences: 12

Context: ...ut_ids`, `attention_mask`,     `token_type_ids`, `xpath_tags_seq` and `xpath_tags_seq`. This tokenizer inherits fr...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `xpath_tags_seq_example`

Occurrences: 5

Context: ...         original_index = batch_index             xpath_tags_seq_example = []             xpath_subs_seq_example = []     ...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `xpath_units`

Occurrences: 2

Context: ...s_list = []         xpath_subs_list = []          xpath_units = xpath.split("/")         for unit in xpath_unit...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

### `xpaths_example`

Occurrences: 2

Context: ...mount of examples"             for nodes_example, xpaths_example in zip(nodes, xpaths):                 assert len...

[View in documentation](tokenization_markuplm_fast.py_docs.md)

