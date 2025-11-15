# Keywords: tokenization_utils_base.py

**File**: `src/transformers/tokenization_utils_base.py`
**Keywords extracted**: 482

---

## Keyword Index

### `AddedToken`

Occurrences: 72

Context: ...okenizers_available():     from tokenizers import AddedToken else:      @dataclass(frozen=False, eq=True)     ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `AddedTokens`

Occurrences: 5

Context: ...the tokenizer (they are never split), similar to `AddedTokens`.         - You can easily refer to special token...

[View in documentation](tokenization_utils_base.py_docs.md)

### `AttributeError`

Occurrences: 4

Context: ...[item]         except KeyError:             raise AttributeError      def __getstate__(self):         return {"dat...

[View in documentation](tokenization_utils_base.py_docs.md)

### `AudioInput`

Occurrences: 1

Context: ...type aliases for text-related non-text modalities AudioInput = Union[np.ndarray, "torch.Tensor", list[np.ndarr...

[View in documentation](tokenization_utils_base.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...      from .models.auto.configuration_auto import AutoConfig  # tests_ignore              # Second attempt. If...

[View in documentation](tokenization_utils_base.py_docs.md)

### `AutoTokenizer`

Occurrences: 6

Context: ...:                     init_kwargs["auto_map"] = {"AutoTokenizer": init_kwargs["auto_map"]}          if config_tok...

[View in documentation](tokenization_utils_base.py_docs.md)

### `BatchEncoding`

Occurrences: 35

Context: ... token mixing (host the special tokens logic) and BatchEncoding (wrap the dictionary of output with special metho...

[View in documentation](tokenization_utils_base.py_docs.md)

### `BertModel`

Occurrences: 1

Context: ...("google-bert/bert-base-uncased")         model = BertModel.from_pretrained("google-bert/bert-base-uncased") ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `BertTokenizer`

Occurrences: 7

Context: ...rovided pretrained models (for instance         [`BertTokenizer`] `cls_token` is already registered to be `'[CLS]...

[View in documentation](tokenization_utils_base.py_docs.md)

### `BertTokenizerFast`

Occurrences: 1

Context: ...y of Bert model and tokenizer         tokenizer = BertTokenizerFast.from_pretrained("google-bert/bert-base-uncased") ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `Callable`

Occurrences: 6

Context: ...tions import UserDict from collections.abc import Callable, Mapping, Sequence, Sized from contextlib import ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `CharSpan`

Occurrences: 11

Context: ..."     DO_NOT_TRUNCATE = "do_not_truncate"   class CharSpan(NamedTuple):     """     Character span in the or...

[View in documentation](tokenization_utils_base.py_docs.md)

### `DecodeError`

Occurrences: 2

Context: ...le():         from google.protobuf.message import DecodeError          return DecodeError     else:         rai...

[View in documentation](tokenization_utils_base.py_docs.md)

### `EncodedInput`

Occurrences: 13

Context: ...les TextInput = str PreTokenizedInput = list[str] EncodedInput = list[int] TextInputPair = tuple[str, str] PreTo...

[View in documentation](tokenization_utils_base.py_docs.md)

### `EncodedInputPair`

Occurrences: 3

Context: ...eTokenizedInputPair = tuple[list[str], list[str]] EncodedInputPair = tuple[list[int], list[int]]  # Define type alia...

[View in documentation](tokenization_utils_base.py_docs.md)

### `Encoding`

Occurrences: 7

Context: ...le() or TYPE_CHECKING:     from tokenizers import Encoding as EncodingFast  if is_tokenizers_available():   ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `EncodingFast`

Occurrences: 6

Context: ..._CHECKING:     from tokenizers import Encoding as EncodingFast  if is_tokenizers_available():     from tokenizer...

[View in documentation](tokenization_utils_base.py_docs.md)

### `ExplicitEnum`

Occurrences: 2

Context: ...   CHAT_TEMPLATE_DIR,     CHAT_TEMPLATE_FILE,     ExplicitEnum,     PaddingStrategy,     PushToHubMixin,     Ten...

[View in documentation](tokenization_utils_base.py_docs.md)

### `FutureWarning`

Occurrences: 3

Context: ...BatchEncoding.word_ids()` property.",             FutureWarning,         )         return self.word_ids(batch_ind...

[View in documentation](tokenization_utils_base.py_docs.md)

### `HalfTensor`

Occurrences: 1

Context: ...Tensor containing the token idxs         # into a HalfTensor         if isinstance(device, str) or is_torch_de...

[View in documentation](tokenization_utils_base.py_docs.md)

### `HuggingFace`

Occurrences: 5

Context: ...# coding=utf-8 # Copyright 2020 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_utils_base.py_docs.md)

### `ImportError`

Occurrences: 3

Context: ...       return DecodeError     else:         raise ImportError(PROTOBUF_IMPORT_ERROR.format(error_message))   de...

[View in documentation](tokenization_utils_base.py_docs.md)

### `KeyError`

Occurrences: 3

Context: ...key in self.data}         else:             raise KeyError(                 "Invalid key. Only three types o...

[View in documentation](tokenization_utils_base.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ... Otherwise it passes the casts down and casts the LongTensor containing the token idxs         # into a HalfTe...

[View in documentation](tokenization_utils_base.py_docs.md)

### `NamedTuple`

Occurrences: 5

Context: ...h from typing import TYPE_CHECKING, Any, Literal, NamedTuple, Optional, Union, overload  import numpy as np fr...

[View in documentation](tokenization_utils_base.py_docs.md)

### `NamedTuples`

Occurrences: 1

Context: ...han VERY_LARGE_INTEGER  # Define type aliases and NamedTuples TextInput = str PreTokenizedInput = list[str] Enc...

[View in documentation](tokenization_utils_base.py_docs.md)

### `NotImplementedError`

Occurrences: 12

Context: ...ecial_tokens: bool = False) -> int:         raise NotImplementedError      @property     def pad_token_type_id(self) ->...

[View in documentation](tokenization_utils_base.py_docs.md)

### `NumPy`

Occurrences: 2

Context: ...Tensor` objects.                 - `'np'`: Return NumPy `np.ndarray` objects.             return_dict (`b...

[View in documentation](tokenization_utils_base.py_docs.md)

### `PROTOBUF_IMPORT_ERROR`

Occurrences: 2

Context: ...er_jinja_template from .utils.import_utils import PROTOBUF_IMPORT_ERROR   if TYPE_CHECKING:     if is_torch_available(): ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `PaddingStrategy`

Occurrences: 41

Context: ...IR,     CHAT_TEMPLATE_FILE,     ExplicitEnum,     PaddingStrategy,     PushToHubMixin,     TensorType,     add_end_...

[View in documentation](tokenization_utils_base.py_docs.md)

### `Path`

Occurrences: 4

Context: ... dataclasses import dataclass from pathlib import Path from typing import TYPE_CHECKING, Any, Literal, N...

[View in documentation](tokenization_utils_base.py_docs.md)

### `PathLike`

Occurrences: 8

Context: ...     pretrained_model_name_or_path: Union[str, os.PathLike],         *init_inputs,         cache_dir: Option...

[View in documentation](tokenization_utils_base.py_docs.md)

### `PreTokenizedInput`

Occurrences: 21

Context: ...fine type aliases and NamedTuples TextInput = str PreTokenizedInput = list[str] EncodedInput = list[int] TextInputPai...

[View in documentation](tokenization_utils_base.py_docs.md)

### `PreTokenizedInputPair`

Occurrences: 3

Context: ...Input = list[int] TextInputPair = tuple[str, str] PreTokenizedInputPair = tuple[list[str], list[str]] EncodedInputPair = ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ....          In order to do that, please use the [`~PreTrainedModel.resize_token_embeddings`] method.          Using ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...cialTokensMixin:     """     A mixin derived by [`PreTrainedTokenizer`] and [`PreTrainedTokenizerFast`] to handle speci...

[View in documentation](tokenization_utils_base.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 16

Context: ... both the slow and the fast tokenization classes: PreTrainedTokenizerBase (host all the user fronting encoding methods) Spe...

[View in documentation](tokenization_utils_base.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 7

Context: ...chEncoding`] was generated from the result of a [`PreTrainedTokenizerFast`]         or not.         """         return self...

[View in documentation](tokenization_utils_base.py_docs.md)

### `PretrainedTokenizerBase`

Occurrences: 1

Context: ...es. This will use the underlying                 `PretrainedTokenizerBase.build_inputs_with_special_tokens` function, which...

[View in documentation](tokenization_utils_base.py_docs.md)

### `PushToHubMixin`

Occurrences: 3

Context: ..._FILE,     ExplicitEnum,     PaddingStrategy,     PushToHubMixin,     TensorType,     add_end_docstrings,     cach...

[View in documentation](tokenization_utils_base.py_docs.md)

### `PyTorch`

Occurrences: 16

Context: ...sor_type here to convert the lists of integers in PyTorch/Numpy Tensors at             initialization.     ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `RuntimeError`

Occurrences: 2

Context: ...        )             return False         except RuntimeError as e:             if "sentencepiece_processor.cc"...

[View in documentation](tokenization_utils_base.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...will be attempted instead."                     "(SentencePiece RuntimeError: Tried to load SPM model with non-SP...

[View in documentation](tokenization_utils_base.py_docs.md)

### `SpecialTokensMixin`

Occurrences: 2

Context: ...s is not supported.")         return self   class SpecialTokensMixin:     """     A mixin derived by [`PreTrainedToken...

[View in documentation](tokenization_utils_base.py_docs.md)

### `TOKENIZER_MAPPING_NAMES`

Occurrences: 3

Context: ...       from .models.auto.tokenization_auto import TOKENIZER_MAPPING_NAMES  # tests_ignore                  if hasattr(confi...

[View in documentation](tokenization_utils_base.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 3

Context: ...class from pathlib import Path from typing import TYPE_CHECKING, Any, Literal, NamedTuple, Optional, Union, overl...

[View in documentation](tokenization_utils_base.py_docs.md)

### `TensorType`

Occurrences: 27

Context: ...num,     PaddingStrategy,     PushToHubMixin,     TensorType,     add_end_docstrings,     cached_file,     cop...

[View in documentation](tokenization_utils_base.py_docs.md)

### `TextInput`

Occurrences: 21

Context: ...GE_INTEGER  # Define type aliases and NamedTuples TextInput = str PreTokenizedInput = list[str] EncodedInput ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `TextInputPair`

Occurrences: 3

Context: ...kenizedInput = list[str] EncodedInput = list[int] TextInputPair = tuple[str, str] PreTokenizedInputPair = tuple[l...

[View in documentation](tokenization_utils_base.py_docs.md)

### `TikToken`

Occurrences: 2

Context: ...le to load tokenizer model from SPM, loading from TikToken will be attempted instead."                 "(Goo...

[View in documentation](tokenization_utils_base.py_docs.md)

### `TokenSpan`

Occurrences: 5

Context: ...ing.     """      start: int     end: int   class TokenSpan(NamedTuple):     """     Token span in an encoded...

[View in documentation](tokenization_utils_base.py_docs.md)

### `TruncationStrategy`

Occurrences: 33

Context: ...le = re.compile(r"tokenizer\.(.*)\.json")   class TruncationStrategy(ExplicitEnum):     """     Possible values for th...

[View in documentation](tokenization_utils_base.py_docs.md)

### `TypeError`

Occurrences: 4

Context: ...)                 else:                     raise TypeError(f"Special token {key} has to be either str or Add...

[View in documentation](tokenization_utils_base.py_docs.md)

### `UserDict`

Occurrences: 2

Context: ...import re import warnings from collections import UserDict from collections.abc import Callable, Mapping, Se...

[View in documentation](tokenization_utils_base.py_docs.md)

### `ValueError`

Occurrences: 43

Context: ...        if not self._encodings:             raise ValueError(                 "tokens() is not available when ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `XxxTokenizerFast`

Occurrences: 4

Context: ...en using non-fast tokenizers (e.g. instance of a `XxxTokenizerFast`"                 " class)."             )       ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `__call__`

Occurrences: 14

Context: ...truncation` argument in [`PreTrainedTokenizerBase.__call__`]. Useful for tab-completion in     an IDE.     "...

[View in documentation](tokenization_utils_base.py_docs.md)

### `__future__`

Occurrences: 1

Context: ...special method for the Fast tokenizers) """  from __future__ import annotations  import copy import json impor...

[View in documentation](tokenization_utils_base.py_docs.md)

### `__getattr__`

Occurrences: 3

Context: ...ices for data subsetting."             )      def __getattr__(self, item: str):         try:             return...

[View in documentation](tokenization_utils_base.py_docs.md)

### `__getitem__`

Occurrences: 1

Context: ...      return self._encodings is not None      def __getitem__(self, item: Union[int, str]) -> Union[Any, Encodi...

[View in documentation](tokenization_utils_base.py_docs.md)

### `__getstate__`

Occurrences: 4

Context: ...malized is not None else not special          def __getstate__(self):             return self.__dict__          ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `__init__`

Occurrences: 11

Context: ...in         `tokenizers`.         """          def __init__(             self, content: str, single_word=Fals...

[View in documentation](tokenization_utils_base.py_docs.md)

### `__len__`

Occurrences: 1

Context: ..._tokens_decoder_rep + "\n}\n)"         )      def __len__(self) -> int:         raise NotImplementedError()...

[View in documentation](tokenization_utils_base.py_docs.md)

### `__repr__`

Occurrences: 2

Context: ...en]:         raise NotImplementedError()      def __repr__(self) -> str:         added_tokens_decoder_rep = ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `__setattr__`

Occurrences: 2

Context: ..."         return self._pad_token_type_id      def __setattr__(self, key, value):         key_without_id = key  ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ...self.data, "encodings": self._encodings}      def __setstate__(self, state):         if "data" in state:        ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `__str__`

Occurrences: 1

Context: ...f):             return self.__dict__          def __str__(self):             return self.content   logger =...

[View in documentation](tokenization_utils_base.py_docs.md)

### `__version__`

Occurrences: 2

Context: ...s np from packaging import version  from . import __version__ from .dynamic_module_utils import custom_object_s...

[View in documentation](tokenization_utils_base.py_docs.md)

### `_add_tokens`

Occurrences: 2

Context: ...   new_tokens = [new_tokens]          return self._add_tokens(new_tokens, special_tokens=special_tokens)      d...

[View in documentation](tokenization_utils_base.py_docs.md)

### `_batch_encode_plus`

Occurrences: 2

Context: ...         **kwargs,         )          return self._batch_encode_plus(             batch_text_or_text_pairs=batch_text_...

[View in documentation](tokenization_utils_base.py_docs.md)

### `_call_one`

Occurrences: 3

Context: ...itch_to_input_mode()             encodings = self._call_one(text=text, text_pair=text_pair, **all_kwargs)    ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `_decode`

Occurrences: 2

Context: ...n_ids = to_py_obj(token_ids)          return self._decode(             token_ids=token_ids,             ski...

[View in documentation](tokenization_utils_base.py_docs.md)

### `_encode_plus`

Occurrences: 2

Context: ...         **kwargs,         )          return self._encode_plus(             text=text,             text_pair=tex...

[View in documentation](tokenization_utils_base.py_docs.md)

### `_eventual_warn_about_too_long_sequence`

Occurrences: 2

Context: ...n(sequence)          # Check lengths         self._eventual_warn_about_too_long_sequence(encoded_inputs["input_ids"], max_length, verbose)...

[View in documentation](tokenization_utils_base.py_docs.md)

### `_eventually_correct_t5_max_length`

Occurrences: 1

Context: ...      return tokenizer      @staticmethod     def _eventually_correct_t5_max_length(pretrained_model_name_or_path, max_model_length, ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `_from_pretrained`

Occurrences: 3

Context: ...olved_vocab_files[file_id]}")          return cls._from_pretrained(             resolved_vocab_files,             pr...

[View in documentation](tokenization_utils_base.py_docs.md)

### `_get_padding_truncation_strategies`

Occurrences: 5

Context: ...> int:         raise NotImplementedError      def _get_padding_truncation_strategies(         self, padding=False, truncation=None, ma...

[View in documentation](tokenization_utils_base.py_docs.md)

### `_is_valid_text_input`

Occurrences: 3

Context: ...Input type checking for clearer error         def _is_valid_text_input(t):             if isinstance(t, str):           ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `_pad`

Occurrences: 3

Context: ...(list, tuple)):             encoded_inputs = self._pad(                 encoded_inputs,                 ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `_save_pretrained`

Occurrences: 4

Context: ...w_chat_template_files)          save_files = self._save_pretrained(             save_directory=save_directory,      ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `_set_model_specific_special_tokens`

Occurrences: 2

Context: ..._to_ids(all_toks)         return all_ids      def _set_model_specific_special_tokens(self, special_tokens: list[str]):         """    ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `_set_processor_class`

Occurrences: 1

Context: ...d. This value is automatically set up.")      def _set_processor_class(self, processor_class: str):         """Sets proc...

[View in documentation](tokenization_utils_base.py_docs.md)

### `_switch_to_input_mode`

Occurrences: 4

Context: ...._in_target_context_manager:                 self._switch_to_input_mode()             encodings = self._call_one(text=tex...

[View in documentation](tokenization_utils_base.py_docs.md)

### `_switch_to_target_mode`

Occurrences: 3

Context: ...     if text_target is not None:             self._switch_to_target_mode()             target_encodings = self._call_one(t...

[View in documentation](tokenization_utils_base.py_docs.md)

### `add_end_docstrings`

Occurrences: 7

Context: ...Strategy,     PushToHubMixin,     TensorType,     add_end_docstrings,     cached_file,     copy_func,     download_url...

[View in documentation](tokenization_utils_base.py_docs.md)

### `add_generation_prompt`

Occurrences: 17

Context: ...     chat_template: Optional[str] = None,         add_generation_prompt: bool = False,         continue_final_message: bo...

[View in documentation](tokenization_utils_base.py_docs.md)

### `add_special_tokens`

Occurrences: 38

Context: ...al_tokens_extended, special_tokens=True)      def add_special_tokens(         self,         special_tokens_dict: dict[...

[View in documentation](tokenization_utils_base.py_docs.md)

### `add_tokens`

Occurrences: 4

Context: ...removed in transformers v5.")         return self.add_tokens(self.all_special_tokens_extended, special_tokens=...

[View in documentation](tokenization_utils_base.py_docs.md)

### `add_type_field`

Occurrences: 8

Context: ...ens(cls, obj: Union[AddedToken, Any], save=False, add_type_field=True):         if isinstance(obj, dict) and "__ty...

[View in documentation](tokenization_utils_base.py_docs.md)

### `added_tok_encoder`

Occurrences: 2

Context: ...f-8") as added_tokens_handle:                     added_tok_encoder = json.load(added_tokens_handle)                 ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `added_tokens`

Occurrences: 17

Context: ... = "special_tokens_map.json" ADDED_TOKENS_FILE = "added_tokens.json" TOKENIZER_CONFIG_FILE = "tokenizer_config.j...

[View in documentation](tokenization_utils_base.py_docs.md)

### `added_tokens_decoder`

Occurrences: 22

Context: ...t the                 `added_tokens_encoder` and `added_tokens_decoder`. This means that the previous                 `a...

[View in documentation](tokenization_utils_base.py_docs.md)

### `added_tokens_decoder_rep`

Occurrences: 2

Context: ...edError()      def __repr__(self) -> str:         added_tokens_decoder_rep = "\n\t".join([f"{k}: {v.__repr__()}," for k, v i...

[View in documentation](tokenization_utils_base.py_docs.md)

### `added_tokens_encoder`

Occurrences: 3

Context: ...skipped during decoding, not the                 `added_tokens_encoder` and `added_tokens_decoder`. This means that the ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `added_tokens_file`

Occurrences: 10

Context: ...  additional_files_names = {                     "added_tokens_file": ADDED_TOKENS_FILE,  # kept only for legacy     ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `added_tokens_handle`

Occurrences: 2

Context: ...with open(added_tokens_file, encoding="utf-8") as added_tokens_handle:                     added_tok_encoder = json.loa...

[View in documentation](tokenization_utils_base.py_docs.md)

### `added_tokens_map`

Occurrences: 7

Context: ...okens_decoder: dict[int, AddedToken] = {}         added_tokens_map: dict[str, AddedToken] = {}         # if we have ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `added_vocab`

Occurrences: 3

Context: ...nd tokens that have an index < vocab_size         added_vocab = {tok: index for tok, index in self.added_tokens...

[View in documentation](tokenization_utils_base.py_docs.md)

### `additional_files_names`

Occurrences: 2

Context: ...ectory or a model identifier name                 additional_files_names = {                     "added_tokens_file": ADDE...

[View in documentation](tokenization_utils_base.py_docs.md)

### `additional_special_tokens`

Occurrences: 23

Context: ...ining objectives, like             BERT).         additional_special_tokens (tuple or list of `str` or `tokenizers.AddedToken...

[View in documentation](tokenization_utils_base.py_docs.md)

### `all_ids`

Occurrences: 2

Context: ...       all_toks = self.all_special_tokens         all_ids = self.convert_tokens_to_ids(all_toks)         re...

[View in documentation](tokenization_utils_base.py_docs.md)

### `all_kwargs`

Occurrences: 4

Context: ...       """         # To avoid duplicating         all_kwargs = {             "add_special_tokens": add_special...

[View in documentation](tokenization_utils_base.py_docs.md)

### `all_special_ids`

Occurrences: 4

Context: ...d]         return all_toks      @property     def all_special_ids(self) -> list[int]:         """         `list[int...

[View in documentation](tokenization_utils_base.py_docs.md)

### `all_special_tokens`

Occurrences: 2

Context: ...         return all_tokens      @property     def all_special_tokens(self) -> list[str]:         """         `list[str...

[View in documentation](tokenization_utils_base.py_docs.md)

### `all_special_tokens_extended`

Occurrences: 3

Context: ...formers v5.")         return self.add_tokens(self.all_special_tokens_extended, special_tokens=True)      def add_special_tokens...

[View in documentation](tokenization_utils_base.py_docs.md)

### `all_tokens`

Occurrences: 3

Context: ...special tokens are tokenized.         """         all_tokens = []         seen = set()         for value in se...

[View in documentation](tokenization_utils_base.py_docs.md)

### `all_toks`

Occurrences: 4

Context: ...s.AddedToken` type to string.         """         all_toks = [str(s) for s in self.all_special_tokens_extend...

[View in documentation](tokenization_utils_base.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `annotations`

Occurrences: 1

Context: ... the Fast tokenizers) """  from __future__ import annotations  import copy import json import os import re impo...

[View in documentation](tokenization_utils_base.py_docs.md)

### `apply_chat_template`

Occurrences: 10

Context: ...e → returns rendered string     @overload     def apply_chat_template(         self,         conversation: Union[list[d...

[View in documentation](tokenization_utils_base.py_docs.md)

### `args_name`

Occurrences: 3

Context: ....pop("special_tokens_map_file", None)         for args_name, file_path in resolved_vocab_files.items():      ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `as_target_tokenizer`

Occurrences: 3

Context: ...outputs)         """      @contextmanager     def as_target_tokenizer(self):         """         Temporarily sets the t...

[View in documentation](tokenization_utils_base.py_docs.md)

### `as_tensor`

Occurrences: 5

Context: ...lled.")             import torch              def as_tensor(value, dtype=None):                 if isinstance...

[View in documentation](tokenization_utils_base.py_docs.md)

### `assistant_end_char`

Occurrences: 2

Context: ...                        for assistant_start_char, assistant_end_char in generation_indices[i]:                        ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `assistant_masks`

Occurrences: 6

Context: ...return_assistant_tokens_mask:                     assistant_masks = []                     if is_batched or return_...

[View in documentation](tokenization_utils_base.py_docs.md)

### `assistant_start_char`

Occurrences: 2

Context: ...] * len(input_ids[i])                         for assistant_start_char, assistant_end_char in generation_indices[i]:    ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `attention_mask`

Occurrences: 19

Context: ...h_encode_plus` methods             ('input_ids', 'attention_mask', etc.).         encoding (`tokenizers.Encoding` ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `attention_masks`

Occurrences: 1

Context: ...okenizerBase.batch_encode_plus`] methods (tokens, attention_masks, etc).      This class is derived from a python d...

[View in documentation](tokenization_utils_base.py_docs.md)

### `attr_as_tokens`

Occurrences: 3

Context: ...r tok in value]             else:                 attr_as_tokens = getattr(self, key_without_id)                 r...

[View in documentation](tokenization_utils_base.py_docs.md)

### `attr_value`

Occurrences: 6

Context: ...tr in self.SPECIAL_TOKENS_ATTRIBUTES:             attr_value = getattr(self, attr)             if attr_value: ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `attribute`

Occurrences: 16

Context: ...AttributeError(f"{self.__class__.__name__} has no attribute {key}")         else:             return super()....

[View in documentation](tokenization_utils_base.py_docs.md)

### `attributes`

Occurrences: 9

Context: ...pecial tokens. In particular, this class hold the attributes which can be used to directly access these specia...

[View in documentation](tokenization_utils_base.py_docs.md)

### `auto_class`

Occurrences: 8

Context: ...@classmethod     def register_for_auto_class(cls, auto_class="AutoTokenizer"):         """         Register th...

[View in documentation](tokenization_utils_base.py_docs.md)

### `auto_map`

Occurrences: 5

Context: ...plates          if not _is_local:             if "auto_map" in init_kwargs:                 # For backward c...

[View in documentation](tokenization_utils_base.py_docs.md)

### `auto_module`

Occurrences: 2

Context: ...ame__          import transformers.models.auto as auto_module          if not hasattr(auto_module, auto_class):...

[View in documentation](tokenization_utils_base.py_docs.md)

### `available_versions`

Occurrences: 2

Context: ...           tokenizer_files_map[v] = file_name     available_versions = sorted(tokenizer_files_map.keys())      # Defau...

[View in documentation](tokenization_utils_base.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...sponse[0], str)):                 response = self.batch_decode(response)             return [recursive_parse(sin...

[View in documentation](tokenization_utils_base.py_docs.md)

### `batch_encode_plus`

Occurrences: 4

Context: ...`~tokenization_utils_base.PreTrainedTokenizerBase.batch_encode_plus`] methods (tokens, attention_masks, etc).      Th...

[View in documentation](tokenization_utils_base.py_docs.md)

### `batch_index`

Occurrences: 49

Context: ...     return self._encodings      def tokens(self, batch_index: int = 0) -> list[str]:         """         Retur...

[View in documentation](tokenization_utils_base.py_docs.md)

### `batch_or_char_index`

Occurrences: 8

Context: ...e else None      def char_to_token(         self, batch_or_char_index: int, char_index: Optional[int] = None, sequence_...

[View in documentation](tokenization_utils_base.py_docs.md)

### `batch_or_token_index`

Occurrences: 19

Context: ..._index].word_ids      def token_to_sequence(self, batch_or_token_index: int, token_index: Optional[int] = None) -> int: ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `batch_or_word_index`

Occurrences: 8

Context: ...ken_index)      def word_to_tokens(         self, batch_or_word_index: int, word_index: Optional[int] = None, sequence_...

[View in documentation](tokenization_utils_base.py_docs.md)

### `batch_outputs`

Occurrences: 7

Context: ...ng_strategy = PaddingStrategy.MAX_LENGTH          batch_outputs = {}         for i in range(batch_size):         ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...oded_inputs, tensor_type=return_tensors)          batch_size = len(required_input)         assert all(len(v) =...

[View in documentation](tokenization_utils_base.py_docs.md)

### `batch_text_or_text_pairs`

Occurrences: 8

Context: ... {len(text_pair)}."                 )             batch_text_or_text_pairs = list(zip(text, text_pair)) if text_pair is not ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `bos_token`

Occurrences: 7

Context: ...and update the special tokens.      Args:         bos_token (`str` or `tokenizers.AddedToken`, *optional*):  ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...ociated to `self.bos_token` and             `self.bos_token_id`.         eos_token (`str` or `tokenizers.AddedTo...

[View in documentation](tokenization_utils_base.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 3

Context: ...derlying                 `PretrainedTokenizerBase.build_inputs_with_special_tokens` function, which defines which tokens are        ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `cache`

Occurrences: 6

Context: ... should be cached if the                 standard cache should not be used.             force_download (`...

[View in documentation](tokenization_utils_base.py_docs.md)

### `cache_dir`

Occurrences: 15

Context: ...[str, os.PathLike],         *init_inputs,         cache_dir: Optional[Union[str, os.PathLike]] = None,       ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `cached_file`

Occurrences: 5

Context: ...ixin,     TensorType,     add_end_docstrings,     cached_file,     copy_func,     download_url,     extract_com...

[View in documentation](tokenization_utils_base.py_docs.md)

### `can_save_slow_tokenizer`

Occurrences: 1

Context: ...kenizer_class.endswith("Fast") and getattr(self, "can_save_slow_tokenizer", False):             tokenizer_class = tokenizer...

[View in documentation](tokenization_utils_base.py_docs.md)

### `casting`

Occurrences: 1

Context: ...s and not strings to the class to prevent it from casting the string to a different AddedToken         # co...

[View in documentation](tokenization_utils_base.py_docs.md)

### `char_end`

Occurrences: 1

Context: ...           Whether or not to return `(char_start, char_end)` for each token.                  This is only a...

[View in documentation](tokenization_utils_base.py_docs.md)

### `char_index`

Occurrences: 14

Context: ...to_token(         self, batch_or_char_index: int, char_index: Optional[int] = None, sequence_index: int = 0   ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `char_start`

Occurrences: 1

Context: ...lse`):                 Whether or not to return `(char_start, char_end)` for each token.                  This...

[View in documentation](tokenization_utils_base.py_docs.md)

### `char_to_token`

Occurrences: 7

Context: ...s) if span_indices is not None else None      def char_to_token(         self, batch_or_char_index: int, char_ind...

[View in documentation](tokenization_utils_base.py_docs.md)

### `char_to_word`

Occurrences: 5

Context: ...d_to_chars(word_index, sequence_index)))      def char_to_word(self, batch_or_char_index: int, char_index: Optio...

[View in documentation](tokenization_utils_base.py_docs.md)

### `chat_extras`

Occurrences: 1

Context: ...uide](https://huggingface.co/docs/transformers/en/chat_extras#passing-tools)                 for more informati...

[View in documentation](tokenization_utils_base.py_docs.md)

### `chat_parsing_utils`

Occurrences: 1

Context: ...  requires_backends,     to_py_obj, ) from .utils.chat_parsing_utils import recursive_parse from .utils.chat_template_...

[View in documentation](tokenization_utils_base.py_docs.md)

### `chat_response_parsing`

Occurrences: 1

Context: ...(https://huggingface.co/docs/transformers/main/en/chat_response_parsing) documentation.          Args:             respon...

[View in documentation](tokenization_utils_base.py_docs.md)

### `chat_template`

Occurrences: 50

Context: ...rom the class attribute of the same name.         chat_template (`str`, *optional*):             A Jinja template...

[View in documentation](tokenization_utils_base.py_docs.md)

### `chat_template_`

Occurrences: 4

Context: ...a")                                 vocab_files[f"chat_template_{template_name}"] = (                             ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `chat_template_dir`

Occurrences: 3

Context: ...x else "") + CHAT_TEMPLATE_FILE         )         chat_template_dir = os.path.join(             save_directory, (file...

[View in documentation](tokenization_utils_base.py_docs.md)

### `chat_template_file`

Occurrences: 12

Context: ..._file": FULL_TOKENIZER_FILE,                     "chat_template_file": CHAT_TEMPLATE_FILE,                 }          ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `chat_template_handle`

Occurrences: 4

Context: ...ith open(chat_template_file, encoding="utf-8") as chat_template_handle:                 chat_templates["default"] = chat...

[View in documentation](tokenization_utils_base.py_docs.md)

### `chat_template_utils`

Occurrences: 1

Context: ..._parsing_utils import recursive_parse from .utils.chat_template_utils import render_jinja_template from .utils.import_u...

[View in documentation](tokenization_utils_base.py_docs.md)

### `chat_templates`

Occurrences: 9

Context: ... template entries in the tokenizer config         chat_templates = {}         chat_template_file = resolved_vocab_...

[View in documentation](tokenization_utils_base.py_docs.md)

### `chat_templating`

Occurrences: 3

Context: ...         https://huggingface.co/docs/transformers/chat_templating for a full description.         model_input_names...

[View in documentation](tokenization_utils_base.py_docs.md)

### `clean_up_tokenization`

Occurrences: 1

Context: ...rn special_tokens_mask      @staticmethod     def clean_up_tokenization(out_string: str) -> str:         """         Clea...

[View in documentation](tokenization_utils_base.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 17

Context: ...at the end             of the vocabulary.         clean_up_tokenization_spaces (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `cls_len`

Occurrences: 3

Context: ...st[int]`: The token type ids.         """         cls_len = int(getattr(self, "cls_token_id", None) is not ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `cls_token`

Occurrences: 12

Context: ...attention mechanisms or loss computation.         cls_token (`str` or `tokenizers.AddedToken`, *optional*):  ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `cls_token_id`

Occurrences: 2

Context: ...ociated to             `self.cls_token` and `self.cls_token_id`.         mask_token (`str` or `tokenizers.AddedT...

[View in documentation](tokenization_utils_base.py_docs.md)

### `collate_fn`

Occurrences: 1

Context: ...     # We do this to allow using this method as a collate_fn function in PyTorch Dataloader         if isinsta...

[View in documentation](tokenization_utils_base.py_docs.md)

### `collections`

Occurrences: 2

Context: ...ort json import os import re import warnings from collections import UserDict from collections.abc import Calla...

[View in documentation](tokenization_utils_base.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...rt warnings from collections import UserDict from collections.abc import Callable, Mapping, Sequence, Sized from co...

[View in documentation](tokenization_utils_base.py_docs.md)

### `commit_hash`

Occurrences: 8

Context: ...o_class = kwargs.pop("_from_auto", False)         commit_hash = kwargs.pop("_commit_hash", None)         gguf_f...

[View in documentation](tokenization_utils_base.py_docs.md)

### `commit_message`

Occurrences: 4

Context: ...ist_ok=True)          if push_to_hub:             commit_message = kwargs.pop("commit_message", None)             ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `config_tokenizer_class`

Occurrences: 11

Context: ...to check mismatch between tokenizers.             config_tokenizer_class = init_kwargs.get("tokenizer_class")             ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `config_tokenizer_class_fast`

Occurrences: 2

Context: ...None:                     config_tokenizer_class, config_tokenizer_class_fast = TOKENIZER_MAPPING_NAMES.get(                   ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...move this entirely?             from .models.auto.configuration_auto import AutoConfig  # tests_ignore              # ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `contextlib`

Occurrences: 1

Context: ...bc import Callable, Mapping, Sequence, Sized from contextlib import contextmanager from dataclasses import dat...

[View in documentation](tokenization_utils_base.py_docs.md)

### `contextmanager`

Occurrences: 2

Context: ..., Mapping, Sequence, Sized from contextlib import contextmanager from dataclasses import dataclass from pathlib im...

[View in documentation](tokenization_utils_base.py_docs.md)

### `continue_final_message`

Occurrences: 11

Context: ...     add_generation_prompt: bool = False,         continue_final_message: bool = False,         tokenize: Literal[False] =...

[View in documentation](tokenization_utils_base.py_docs.md)

### `conversation_history`

Occurrences: 6

Context: ...   self,         message: dict[str, str],         conversation_history: Optional[list[dict[str, str]]] = None,         *...

[View in documentation](tokenization_utils_base.py_docs.md)

### `convert_added_tokens`

Occurrences: 6

Context: ... = added_tokens_decoder         init_kwargs = cls.convert_added_tokens(init_kwargs, save=False)         for key in cls.S...

[View in documentation](tokenization_utils_base.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 3

Context: ...           value = (                         self.convert_ids_to_tokens(value)                         if key != "additio...

[View in documentation](tokenization_utils_base.py_docs.md)

### `convert_to_tensors`

Occurrences: 3

Context: ...    self._n_sequences = n_sequences          self.convert_to_tensors(tensor_type=tensor_type, prepend_batch_axis=prepe...

[View in documentation](tokenization_utils_base.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 12

Context: ...self, key_without_id)                 return self.convert_tokens_to_ids(attr_as_tokens) if attr_as_tokens is not None els...

[View in documentation](tokenization_utils_base.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 2

Context: ...g_side}")          return encoded_inputs      def convert_tokens_to_string(self, tokens: list[str]) -> str:         """     ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `copy`

Occurrences: 12

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](tokenization_utils_base.py_docs.md)

### `copy_func`

Occurrences: 2

Context: ...ype,     add_end_docstrings,     cached_file,     copy_func,     download_url,     extract_commit_hash,     i...

[View in documentation](tokenization_utils_base.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 2

Context: ...tch_outputs, tensor_type=return_tensors)      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_utils_base.py_docs.md)

### `current_mask`

Occurrences: 3

Context: ...in range(len(input_ids)):                         current_mask = [0] * len(input_ids[i])                        ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `custom_object_save`

Occurrences: 2

Context: ...ort __version__ from .dynamic_module_utils import custom_object_save from .utils import (     CHAT_TEMPLATE_DIR,     C...

[View in documentation](tokenization_utils_base.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...lib import contextmanager from dataclasses import dataclass from pathlib import Path from typing import TYPE_...

[View in documentation](tokenization_utils_base.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ... Sized from contextlib import contextmanager from dataclasses import dataclass from pathlib import Path from ty...

[View in documentation](tokenization_utils_base.py_docs.md)

### `decode`

Occurrences: 6

Context: ...e(response, str):                 response = self.decode(response)             return recursive_parse(resp...

[View in documentation](tokenization_utils_base.py_docs.md)

### `deprecation_warnings`

Occurrences: 15

Context: ....pop("split_special_tokens", False)          self.deprecation_warnings = {}  # Use to store when we have already noticed...

[View in documentation](tokenization_utils_base.py_docs.md)

### `device_map`

Occurrences: 2

Context: ...er_config.pop("tokenizer_file", None)         if "device_map" in tokenizer_config:             tokenizer_confi...

[View in documentation](tokenization_utils_base.py_docs.md)

### `do_lower_case`

Occurrences: 1

Context: ...ation (for         instance, modifying `tokenizer.do_lower_case` after creation).          Args:             save...

[View in documentation](tokenization_utils_base.py_docs.md)

### `do_not_pad`

Occurrences: 4

Context: ...t is not provided.                 - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](tokenization_utils_base.py_docs.md)

### `do_not_truncate`

Occurrences: 5

Context: ...ST_FIRST = "longest_first"     DO_NOT_TRUNCATE = "do_not_truncate"   class CharSpan(NamedTuple):     """     Charac...

[View in documentation](tokenization_utils_base.py_docs.md)

### `download_url`

Occurrences: 2

Context: ...d_docstrings,     cached_file,     copy_func,     download_url,     extract_commit_hash,     is_mlx_available,  ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `dynamic_module_utils`

Occurrences: 1

Context: ...g import version  from . import __version__ from .dynamic_module_utils import custom_object_save from .utils import (   ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `encode`

Occurrences: 5

Context: ...  Will be passed to the underlying model specific encode method. See details in                 [`~PreTrai...

[View in documentation](tokenization_utils_base.py_docs.md)

### `encode_message_with_chat_template`

Occurrences: 2

Context: ...  else:             return rendered_chat      def encode_message_with_chat_template(         self,         message: dict[str, str],  ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `encode_plus`

Occurrences: 7

Context: ...`~tokenization_utils_base.PreTrainedTokenizerBase.encode_plus`] and     [`~tokenization_utils_base.PreTrainedTo...

[View in documentation](tokenization_utils_base.py_docs.md)

### `encoded_inputs`

Occurrences: 60

Context: ...ids`                 method).         """         encoded_inputs = self.encode_plus(             text,            ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `encodings`

Occurrences: 11

Context: ...tate__(self):         return {"data": self.data, "encodings": self._encodings}      def __setstate__(self, st...

[View in documentation](tokenization_utils_base.py_docs.md)

### `end_token`

Occurrences: 3

Context: ...assistant_start_char)                             end_token = out.char_to_token(i, assistant_end_char - 1)   ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `ensure_ascii`

Occurrences: 3

Context: ...dumps(tokenizer_config, indent=2, sort_keys=True, ensure_ascii=False) + "\n"             f.write(out_str)       ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `eos_token`

Occurrences: 7

Context: ...representing the beginning of a sentence.         eos_token (`str` or `tokenizers.AddedToken`, *optional*):  ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...ociated to `self.eos_token` and             `self.eos_token_id`.         unk_token (`str` or `tokenizers.AddedTo...

[View in documentation](tokenization_utils_base.py_docs.md)

### `error_message`

Occurrences: 2

Context: ...  import torch   def import_protobuf_decode_error(error_message=""):     if is_protobuf_available():         from...

[View in documentation](tokenization_utils_base.py_docs.md)

### `error_msg`

Occurrences: 4

Context: ... or 'right'.")              else:                 error_msg = (                     f"We need to remove {num_...

[View in documentation](tokenization_utils_base.py_docs.md)

### `except`

Occurrences: 11

Context: ... 2.0 (the "License"); # you may not use this file except in compliance with the License. # You may obtain ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `exist_ok`

Occurrences: 2

Context: ...                    Path(chat_template_dir).mkdir(exist_ok=True)                     template_filepath = os....

[View in documentation](tokenization_utils_base.py_docs.md)

### `exposes`

Occurrences: 1

Context: ... be used as a dictionary. In addition, this class exposes     utility methods to map from word/character sp...

[View in documentation](tokenization_utils_base.py_docs.md)

### `extra_chat_template`

Occurrences: 3

Context: ...fault"] = chat_template_handle.read()         for extra_chat_template in extra_chat_templates:             template_fil...

[View in documentation](tokenization_utils_base.py_docs.md)

### `extra_chat_templates`

Occurrences: 2

Context: ...cab_files.pop("chat_template_file", None)         extra_chat_templates = [key for key in resolved_vocab_files if key.sta...

[View in documentation](tokenization_utils_base.py_docs.md)

### `extra_special_tokens`

Occurrences: 7

Context: ...         super().__init__(**kwargs)          self.extra_special_tokens = kwargs.pop("extra_special_tokens", {})         ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `extract_commit_hash`

Occurrences: 3

Context: ...cached_file,     copy_func,     download_url,     extract_commit_hash,     is_mlx_available,     is_numpy_array,     is...

[View in documentation](tokenization_utils_base.py_docs.md)

### `fast_tokenizer_file`

Occurrences: 3

Context: ...re versioned tokenizer files.                     fast_tokenizer_file = FULL_TOKENIZER_FILE                      try:  ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `fast_tokenizer_files`

Occurrences: 2

Context: ...json.load(reader)                             if "fast_tokenizer_files" in tokenizer_config:                            ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `file_id`

Occurrences: 15

Context: ...         FutureWarning,             )             file_id = list(cls.vocab_files_names.keys())[0]          ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `file_name`

Occurrences: 3

Context: ...use.     """     tokenizer_files_map = {}     for file_name in tokenization_files:         search = _re_token...

[View in documentation](tokenization_utils_base.py_docs.md)

### `file_names`

Occurrences: 5

Context: ...ile saved in {special_tokens_map_file}")          file_names = (tokenizer_config_file, special_tokens_map_file...

[View in documentation](tokenization_utils_base.py_docs.md)

### `file_path`

Occurrences: 12

Context: ...   resolved_vocab_files = {}         for file_id, file_path in vocab_files.items():             if file_path ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `file_type`

Occurrences: 1

Context: ...= kwargs.get("gguf_file")          user_agent = {"file_type": "tokenizer", "from_auto_class": from_auto_class...

[View in documentation](tokenization_utils_base.py_docs.md)

### `filename_prefix`

Occurrences: 21

Context: ...athLike],         tokenizer_config: dict,         filename_prefix: Optional[str],     ):         """         Writes...

[View in documentation](tokenization_utils_base.py_docs.md)

### `files_timestamps`

Occurrences: 2

Context: ... self._create_repo(repo_id, **kwargs)             files_timestamps = self._get_files_timestamps(save_directory)     ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `first_element`

Occurrences: 10

Context: ... device the tensor may be on for PyTorch          first_element = required_input[0]         if isinstance(first_e...

[View in documentation](tokenization_utils_base.py_docs.md)

### `first_remove`

Occurrences: 4

Context: ...else 0             len_ids = len(ids)             first_remove = min(abs(len_pair_ids - len_ids), num_tokens_to_...

[View in documentation](tokenization_utils_base.py_docs.md)

### `flatten`

Occurrences: 5

Context: ...ROTOBUF_IMPORT_ERROR.format(error_message))   def flatten(arr: list):     res = []     if len(arr) > 0:    ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `force_download`

Occurrences: 6

Context: ...Optional[Union[str, os.PathLike]] = None,         force_download: bool = False,         local_files_only: bool = F...

[View in documentation](tokenization_utils_base.py_docs.md)

### `formatted_warning`

Occurrences: 2

Context: ...ys.         """         # docstyle-ignore         formatted_warning = """ `prepare_seq2seq_batch` is deprecated and w...

[View in documentation](tokenization_utils_base.py_docs.md)

### `from`

Occurrences: 78

Context: ...with special method for the Fast tokenizers) """  from __future__ import annotations  import copy import...

[View in documentation](tokenization_utils_base.py_docs.md)

### `from_auto_class`

Occurrences: 3

Context: ...line = kwargs.pop("_from_pipeline", None)         from_auto_class = kwargs.pop("_from_auto", False)         commit_...

[View in documentation](tokenization_utils_base.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...0], np.ndarray):                     return torch.from_numpy(np.array(value))                 if len(flatten(v...

[View in documentation](tokenization_utils_base.py_docs.md)

### `from_pipeline`

Occurrences: 3

Context: ...subfolder = kwargs.pop("subfolder", None)         from_pipeline = kwargs.pop("_from_pipeline", None)         from...

[View in documentation](tokenization_utils_base.py_docs.md)

### `from_pretrained`

Occurrences: 17

Context: ... token to GPT-2         tokenizer = GPT2Tokenizer.from_pretrained("openai-community/gpt2")         model = GPT2Mode...

[View in documentation](tokenization_utils_base.py_docs.md)

### `from_slow`

Occurrences: 4

Context: ...ccess to the tokenizer.json         # file or if `from_slow` is set to True.         from_slow = kwargs.get("...

[View in documentation](tokenization_utils_base.py_docs.md)

### `generation_indices`

Occurrences: 2

Context: ...tokens if both are present         rendered_chat, generation_indices = render_jinja_template(             conversation...

[View in documentation](tokenization_utils_base.py_docs.md)

### `get_added_vocab`

Occurrences: 1

Context: ...) + ADDED_TOKENS_FILE         )         # the new get_added_vocab() also returns special tokens and tokens that hav...

[View in documentation](tokenization_utils_base.py_docs.md)

### `get_chat_template`

Occurrences: 2

Context: ...kenizer_kwargs = {}          chat_template = self.get_chat_template(chat_template, tools)          if isinstance(conv...

[View in documentation](tokenization_utils_base.py_docs.md)

### `get_fast_tokenizer_file`

Occurrences: 2

Context: ...                            fast_tokenizer_file = get_fast_tokenizer_file(tokenizer_config["fast_tokenizer_files"])        ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...           return self.content   logger = logging.get_logger(__name__)  VERY_LARGE_INTEGER = int(1e30)  # This...

[View in documentation](tokenization_utils_base.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 2

Context: ...     encoded_inputs["special_tokens_mask"] = self.get_special_tokens_mask(ids, pair_ids)             else:                 ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...int:         raise NotImplementedError()      def get_vocab(self) -> dict[str, int]:         """         Retu...

[View in documentation](tokenization_utils_base.py_docs.md)

### `gguf_file`

Occurrences: 9

Context: ...t_hash = kwargs.pop("_commit_hash", None)         gguf_file = kwargs.get("gguf_file")          user_agent = {...

[View in documentation](tokenization_utils_base.py_docs.md)

### `google.protobuf.message`

Occurrences: 1

Context: ...""):     if is_protobuf_available():         from google.protobuf.message import DecodeError          return DecodeError   ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `has_tokenizer_file`

Occurrences: 3

Context: ...      gguf_file = kwargs.get("gguf_file")         has_tokenizer_file = resolved_vocab_files.get("tokenizer_file", None...

[View in documentation](tokenization_utils_base.py_docs.md)

### `hold`

Occurrences: 2

Context: ...oding` instance or list of instance (for batches) hold this             information.         tensor_type...

[View in documentation](tokenization_utils_base.py_docs.md)

### `huggingface.co`

Occurrences: 12

Context: ...t lists of chat messages. See             https://huggingface.co/docs/transformers/chat_templating for a full desc...

[View in documentation](tokenization_utils_base.py_docs.md)

### `ids_to_move`

Occurrences: 5

Context: ...       if len_ids > len_pair_ids:                 ids_to_move = first_remove + second_remove // 2              ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `import_protobuf_decode_error`

Occurrences: 2

Context: ... is_torch_available():         import torch   def import_protobuf_decode_error(error_message=""):     if is_protobuf_available()...

[View in documentation](tokenization_utils_base.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...te_utils import render_jinja_template from .utils.import_utils import PROTOBUF_IMPORT_ERROR   if TYPE_CHECKING: ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `init_configuration`

Occurrences: 5

Context: ...el_name_or_path)         vocab_files = {}         init_configuration = {}          is_local = os.path.isdir(pretrained...

[View in documentation](tokenization_utils_base.py_docs.md)

### `init_inputs`

Occurrences: 12

Context: ...retrained`` and ``save_pretrained``)         self.init_inputs = ()         for key in kwargs:             if ha...

[View in documentation](tokenization_utils_base.py_docs.md)

### `init_kwargs`

Occurrences: 38

Context: ...key} in {self.__class__.__name__}")          self.init_kwargs = copy.deepcopy(kwargs)         self.name_or_path...

[View in documentation](tokenization_utils_base.py_docs.md)

### `init_max_model_length`

Occurrences: 1

Context: ...(pretrained_model_name_or_path, max_model_length, init_max_model_length):         # This method should be deleted in Tran...

[View in documentation](tokenization_utils_base.py_docs.md)

### `input_ids`

Occurrences: 24

Context: ...e_plus`/`batch_encode_plus` methods             ('input_ids', 'attention_mask', etc.).         encoding (`tok...

[View in documentation](tokenization_utils_base.py_docs.md)

### `is_batched`

Occurrences: 8

Context: ...         conversations = conversation             is_batched = True         else:             conversations = ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `is_dir`

Occurrences: 1

Context: ...LATE_DIR)                         if template_dir.is_dir():                             for template_file ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `is_fast`

Occurrences: 4

Context: ...  return self._n_sequences      @property     def is_fast(self) -> bool:         """         `bool`: Indica...

[View in documentation](tokenization_utils_base.py_docs.md)

### `is_local`

Occurrences: 4

Context: ...les = {}         init_configuration = {}          is_local = os.path.isdir(pretrained_model_name_or_path)   ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `is_mlx_available`

Occurrences: 2

Context: ...c,     download_url,     extract_commit_hash,     is_mlx_available,     is_numpy_array,     is_offline_mode,     is_...

[View in documentation](tokenization_utils_base.py_docs.md)

### `is_numpy_array`

Occurrences: 2

Context: ...   extract_commit_hash,     is_mlx_available,     is_numpy_array,     is_offline_mode,     is_protobuf_available, ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `is_offline_mode`

Occurrences: 2

Context: ...sh,     is_mlx_available,     is_numpy_array,     is_offline_mode,     is_protobuf_available,     is_remote_url,   ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `is_protobuf_available`

Occurrences: 2

Context: ...ble,     is_numpy_array,     is_offline_mode,     is_protobuf_available,     is_remote_url,     is_tokenizers_available, ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `is_remote_url`

Occurrences: 3

Context: ...  is_offline_mode,     is_protobuf_available,     is_remote_url,     is_tokenizers_available,     is_torch_availa...

[View in documentation](tokenization_utils_base.py_docs.md)

### `is_split_into_words`

Occurrences: 22

Context: ...nes the number of overlapping tokens.             is_split_into_words (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `is_tensor`

Occurrences: 5

Context: ...urn torch.tensor(value, dtype=dtype)              is_tensor = torch.is_tensor          elif tensor_type == Te...

[View in documentation](tokenization_utils_base.py_docs.md)

### `is_tokenizers_available`

Occurrences: 3

Context: ...    is_protobuf_available,     is_remote_url,     is_tokenizers_available,     is_torch_available,     is_torch_device,    ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...  is_remote_url,     is_tokenizers_available,     is_torch_available,     is_torch_device,     is_torch_tensor,     li...

[View in documentation](tokenization_utils_base.py_docs.md)

### `is_torch_device`

Occurrences: 2

Context: ...tokenizers_available,     is_torch_available,     is_torch_device,     is_torch_tensor,     list_repo_templates,   ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `is_torch_tensor`

Occurrences: 2

Context: ...     is_torch_available,     is_torch_device,     is_torch_tensor,     list_repo_templates,     logging,     requir...

[View in documentation](tokenization_utils_base.py_docs.md)

### `json`

Occurrences: 18

Context: ...__future__ import annotations  import copy import json import os import re import warnings from collecti...

[View in documentation](tokenization_utils_base.py_docs.md)

### `key_is_special_id`

Occurrences: 6

Context: ...key, value):         key_without_id = key         key_is_special_id = key.endswith("_id") or key.endswith("_ids")    ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `key_without_id`

Occurrences: 8

Context: ...d      def __setattr__(self, key, value):         key_without_id = key         key_is_special_id = key.endswith("_...

[View in documentation](tokenization_utils_base.py_docs.md)

### `legacy_format`

Occurrences: 6

Context: ... save_directory: Union[str, os.PathLike],         legacy_format: Optional[bool] = None,         filename_prefix: ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `len_ids`

Occurrences: 5

Context: ...   )          pair = pair_ids is not None         len_ids = len(ids)         len_pair_ids = len(pair_ids) i...

[View in documentation](tokenization_utils_base.py_docs.md)

### `len_pair_ids`

Occurrences: 5

Context: ...ds is not None         len_ids = len(ids)         len_pair_ids = len(pair_ids) if pair else 0          if return...

[View in documentation](tokenization_utils_base.py_docs.md)

### `length`

Occurrences: 77

Context: ... = int(1e30)  # This is used to set the max input length for a model with infinite size input LARGE_INTEGE...

[View in documentation](tokenization_utils_base.py_docs.md)

### `list_repo_templates`

Occurrences: 2

Context: ...le,     is_torch_device,     is_torch_tensor,     list_repo_templates,     logging,     requires_backends,     to_py_ob...

[View in documentation](tokenization_utils_base.py_docs.md)

### `local_files_only`

Occurrences: 18

Context: ...ne,         force_download: bool = False,         local_files_only: bool = False,         token: Optional[Union[str,...

[View in documentation](tokenization_utils_base.py_docs.md)

### `longest_first`

Occurrences: 15

Context: ... ONLY_SECOND = "only_second"     LONGEST_FIRST = "longest_first"     DO_NOT_TRUNCATE = "do_not_truncate"   class ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `mask_token`

Occurrences: 6

Context: ...of the input (used by BERT for instance).         mask_token (`str` or `tokenizers.AddedToken`, *optional*):  ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `mask_token_id`

Occurrences: 1

Context: ...Will be associated to `self.mask_token` and `self.mask_token_id`.         additional_special_tokens (tuple or lis...

[View in documentation](tokenization_utils_base.py_docs.md)

### `matches`

Occurrences: 3

Context: ...of the         model so that its embedding matrix matches the tokenizer.          In order to do that, plea...

[View in documentation](tokenization_utils_base.py_docs.md)

### `max_len`

Occurrences: 2

Context: ...tibility we fallback to set model_max_length from max_len if provided         model_max_length = kwargs.pop...

[View in documentation](tokenization_utils_base.py_docs.md)

### `max_len_sentences_pair`

Occurrences: 8

Context: ..._tokens_to_add(pair=False)      @property     def max_len_sentences_pair(self) -> int:         """         `int`: The maxi...

[View in documentation](tokenization_utils_base.py_docs.md)

### `max_len_single_sentence`

Occurrences: 8

Context: ...self.extra_special_tokens)      @property     def max_len_single_sentence(self) -> int:         """         `int`: The maxi...

[View in documentation](tokenization_utils_base.py_docs.md)

### `max_length`

Occurrences: 118

Context: ...       sequence is provided).                 - `'max_length'`: Pad to a maximum length specified with the arg...

[View in documentation](tokenization_utils_base.py_docs.md)

### `max_model_input_sizes`

Occurrences: 1

Context: ...        value stored for the associated model in `max_model_input_sizes` (see above). If no value is provided, will      ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `max_model_length`

Occurrences: 2

Context: ...rect_t5_max_length(pretrained_model_name_or_path, max_model_length, init_max_model_length):         # This method sh...

[View in documentation](tokenization_utils_base.py_docs.md)

### `max_target_length`

Occurrences: 5

Context: ...        max_length: Optional[int] = None,         max_target_length: Optional[int] = None,         padding: str = "lo...

[View in documentation](tokenization_utils_base.py_docs.md)

### `method`

Occurrences: 62

Context: ...oding (wrap the dictionary of output with special method for the Fast tokenizers) """  from __future__ imp...

[View in documentation](tokenization_utils_base.py_docs.md)

### `min_len`

Occurrences: 3

Context: ...        # EOS tokens after user messages.         min_len = min(len(prefix_tokens), len(tokens))         fo...

[View in documentation](tokenization_utils_base.py_docs.md)

### `mlx.core`

Occurrences: 1

Context: ...ormat, MLX is not installed.")             import mlx.core as mx              def as_tensor(value, dtype=Non...

[View in documentation](tokenization_utils_base.py_docs.md)

### `model`

Occurrences: 109

Context: ... # This is used to set the max input length for a model with infinite size input LARGE_INTEGER = int(1e20...

[View in documentation](tokenization_utils_base.py_docs.md)

### `model_input_names`

Occurrences: 18

Context: ...r               if *"token_type_ids"* is in `self.model_input_names`).                [What are token type IDs?](../g...

[View in documentation](tokenization_utils_base.py_docs.md)

### `model_inputs`

Occurrences: 7

Context: ...ur inputs and targets.  Here is a short example:  model_inputs = tokenizer(src_texts, text_target=tgt_texts, ......

[View in documentation](tokenization_utils_base.py_docs.md)

### `model_max_length`

Occurrences: 22

Context: ...ould be `'right'` or `'left'`.      Args:         model_max_length (`int`, *optional*):             The maximum leng...

[View in documentation](tokenization_utils_base.py_docs.md)

### `model_type`

Occurrences: 7

Context: ...tests_ignore                  if hasattr(config, "model_type"):                     model_type = config.model_...

[View in documentation](tokenization_utils_base.py_docs.md)

### `my_model_directory`

Occurrences: 2

Context: ...e_pretrained`] method, e.g.,                   `./my_model_directory/`.                 - (**Deprecated**, not applica...

[View in documentation](tokenization_utils_base.py_docs.md)

### `my_new`

Occurrences: 1

Context: ...m_added_toks = tokenizer.add_tokens(["new_tok1", "my_new-tok2"])         print("We have added", num_added_...

[View in documentation](tokenization_utils_base.py_docs.md)

### `my_vocab`

Occurrences: 1

Context: ...BertTokenizer.from_pretrained("./test/saved_model/my_vocab.txt")          # You can link tokens to special v...

[View in documentation](tokenization_utils_base.py_docs.md)

### `n_sequences`

Occurrences: 7

Context: ..._type` is set, *otherwise has no effect*.         n_sequences (`Optional[int]`, *optional*):             You ca...

[View in documentation](tokenization_utils_base.py_docs.md)

### `name_or_path`

Occurrences: 7

Context: ....init_kwargs = copy.deepcopy(kwargs)         self.name_or_path = kwargs.pop("name_or_path", "")         self._pr...

[View in documentation](tokenization_utils_base.py_docs.md)

### `needs_to_be_padded`

Occurrences: 2

Context: ...o_multiple_of) + 1) * pad_to_multiple_of          needs_to_be_padded = padding_strategy != PaddingStrategy.DO_NOT_PAD ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `new_tokens`

Occurrences: 8

Context: ...n added_tokens      def add_tokens(         self, new_tokens: Union[str, AddedToken, Sequence[Union[str, Added...

[View in documentation](tokenization_utils_base.py_docs.md)

### `non_blocking`

Occurrences: 6

Context: ...def to(self, device: Union[str, torch.device], *, non_blocking: bool = False) -> BatchEncoding:         """     ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `num_added_toks`

Occurrences: 4

Context: ...ial_tokens_dict = {"cls_token": "<CLS>"}          num_added_toks = tokenizer.add_special_tokens(special_tokens_dic...

[View in documentation](tokenization_utils_base.py_docs.md)

### `num_special_tokens_to_add`

Occurrences: 6

Context: ...  """         return self.model_max_length - self.num_special_tokens_to_add(pair=False)      @property     def max_len_senten...

[View in documentation](tokenization_utils_base.py_docs.md)

### `num_tokens_to_remove`

Occurrences: 16

Context: ...               pair_ids=pair_ids,                 num_tokens_to_remove=total_len - max_length,                 truncatio...

[View in documentation](tokenization_utils_base.py_docs.md)

### `num_truncated_tokens`

Occurrences: 2

Context: ...return_overflowing_tokens=True`).             - **num_truncated_tokens** -- Number of tokens truncated (when a `max_leng...

[View in documentation](tokenization_utils_base.py_docs.md)

### `numpy`

Occurrences: 5

Context: ...al, NamedTuple, Optional, Union, overload  import numpy as np from packaging import version  from . impor...

[View in documentation](tokenization_utils_base.py_docs.md)

### `object_class`

Occurrences: 1

Context: ...o_hub.__doc__.format(         object="tokenizer", object_class="AutoTokenizer", object_files="tokenizer files"  ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `object_files`

Occurrences: 1

Context: ...object="tokenizer", object_class="AutoTokenizer", object_files="tokenizer files"     ) ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `only_first`

Occurrences: 6

Context: ...pletion in     an IDE.     """      ONLY_FIRST = "only_first"     ONLY_SECOND = "only_second"     LONGEST_FIRS...

[View in documentation](tokenization_utils_base.py_docs.md)

### `only_second`

Occurrences: 6

Context: ...     ONLY_FIRST = "only_first"     ONLY_SECOND = "only_second"     LONGEST_FIRST = "longest_first"     DO_NOT_T...

[View in documentation](tokenization_utils_base.py_docs.md)

### `out_str`

Occurrences: 6

Context: ...ig_file, "w", encoding="utf-8") as f:             out_str = json.dumps(tokenizer_config, indent=2, sort_key...

[View in documentation](tokenization_utils_base.py_docs.md)

### `out_string`

Occurrences: 5

Context: ...      @staticmethod     def clean_up_tokenization(out_string: str) -> str:         """         Clean up a list...

[View in documentation](tokenization_utils_base.py_docs.md)

### `overflowing_tokens`

Occurrences: 12

Context: ...except Exception as e:                 if key == "overflowing_tokens":                     raise ValueError(          ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...ptional, Union, overload  import numpy as np from packaging import version  from . import __version__ from .d...

[View in documentation](tokenization_utils_base.py_docs.md)

### `pad_to_max_length`

Occurrences: 2

Context: ...ackward compatibility for 'truncation_strategy', 'pad_to_max_length'         padding_strategy, truncation_strategy, m...

[View in documentation](tokenization_utils_base.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 44

Context: ...eful for NER or token classification.             pad_to_multiple_of (`int`, *optional*):                 If set will ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `pad_token`

Occurrences: 10

Context: ...e same input (used by BERT for instance).         pad_token (`str` or `tokenizers.AddedToken`, *optional*):  ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ... Will be associated to `self.pad_token` and `self.pad_token_id`.         cls_token (`str` or `tokenizers.AddedTo...

[View in documentation](tokenization_utils_base.py_docs.md)

### `pad_token_type_id`

Occurrences: 4

Context: ... raise NotImplementedError      @property     def pad_token_type_id(self) -> int:         """         `int`: Id of th...

[View in documentation](tokenization_utils_base.py_docs.md)

### `padding_side`

Occurrences: 50

Context: ...ity                 `>= 7.5` (Volta).             padding_side (`str`, *optional*):                 The side on ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `padding_strategy`

Occurrences: 32

Context: ...gth'`."                         )                 padding_strategy = PaddingStrategy.LONGEST  # Default to pad to th...

[View in documentation](tokenization_utils_base.py_docs.md)

### `pair_ids`

Occurrences: 39

Context: ...el(         self,         ids: list[int],         pair_ids: Optional[list[int]] = None,         add_special_...

[View in documentation](tokenization_utils_base.py_docs.md)

### `pair_ids_to_move`

Occurrences: 5

Context: ...first_remove + second_remove // 2                 pair_ids_to_move = second_remove - second_remove // 2             ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `parse_response`

Occurrences: 1

Context: ...         )          return chat_template      def parse_response(         self,         response: str | list[str |...

[View in documentation](tokenization_utils_base.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...extmanager from dataclasses import dataclass from pathlib import Path from typing import TYPE_CHECKING, Any...

[View in documentation](tokenization_utils_base.py_docs.md)

### `prefix_tokens`

Occurrences: 3

Context: ...e, return_dict=False, **kwargs         )          prefix_tokens = self.apply_chat_template(             conversat...

[View in documentation](tokenization_utils_base.py_docs.md)

### `prepare_for_model`

Occurrences: 2

Context: ... ENCODE_PLUS_ADDITIONAL_KWARGS_DOCSTRING)     def prepare_for_model(         self,         ids: list[int],         pa...

[View in documentation](tokenization_utils_base.py_docs.md)

### `prepare_seq2seq_batch`

Occurrences: 3

Context: ...")          cls._auto_class = auto_class      def prepare_seq2seq_batch(         self,         src_texts: list[str],     ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `prepend_batch_axis`

Occurrences: 11

Context: ...py Tensors at             initialization.         prepend_batch_axis (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 24

Context: ...hod     def from_pretrained(         cls,         pretrained_model_name_or_path: Union[str, os.PathLike],         *init_inputs,  ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `pretrained_vocab_files_map`

Occurrences: 2

Context: ...e associated file           (string).         - **pretrained_vocab_files_map** (`dict[str, dict[str, str]]`) -- A dictionary o...

[View in documentation](tokenization_utils_base.py_docs.md)

### `processor_class`

Occurrences: 4

Context: ..., "")         self._processor_class = kwargs.pop("processor_class", None)          # For backward compatibility we ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `push_to_hub`

Occurrences: 10

Context: ...   filename_prefix: Optional[str] = None,         push_to_hub: bool = False,         **kwargs,     ) -> tuple[s...

[View in documentation](tokenization_utils_base.py_docs.md)

### `recursive_parse`

Occurrences: 3

Context: ...o_py_obj, ) from .utils.chat_parsing_utils import recursive_parse from .utils.chat_template_utils import render_jin...

[View in documentation](tokenization_utils_base.py_docs.md)

### `register_for_auto_class`

Occurrences: 1

Context: ..._switch_to_input_mode()      @classmethod     def register_for_auto_class(cls, auto_class="AutoTokenizer"):         """    ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `render_jinja_template`

Occurrences: 2

Context: ...sive_parse from .utils.chat_template_utils import render_jinja_template from .utils.import_utils import PROTOBUF_IMPORT_E...

[View in documentation](tokenization_utils_base.py_docs.md)

### `rendered_chat`

Occurrences: 5

Context: ...rwrite special tokens if both are present         rendered_chat, generation_indices = render_jinja_template(     ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `replace_additional_special_tokens`

Occurrences: 4

Context: ...oken, Sequence[Union[str, AddedToken]]]],         replace_additional_special_tokens=True,     ) -> int:         """         Add a dic...

[View in documentation](tokenization_utils_base.py_docs.md)

### `repo_id`

Occurrences: 6

Context: ...             repository you want to push to with `repo_id` (will default to the name of `save_directory` in...

[View in documentation](tokenization_utils_base.py_docs.md)

### `required_input`

Occurrences: 18

Context: ...t(encoded_inputs.keys())}"             )          required_input = encoded_inputs[self.model_input_names[0]]      ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...tensor,     list_repo_templates,     logging,     requires_backends,     to_py_obj, ) from .utils.chat_parsing_utils ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `resize_token_embeddings`

Occurrences: 6

Context: ...der to do that, please use the [`~PreTrainedModel.resize_token_embeddings`] method.          Using `add_special_tokens` wil...

[View in documentation](tokenization_utils_base.py_docs.md)

### `resolved_config_file`

Occurrences: 4

Context: ...                     try:                         resolved_config_file = cached_file(                             pretra...

[View in documentation](tokenization_utils_base.py_docs.md)

### `resolved_vocab_files`

Occurrences: 21

Context: ...url, cache, or disk depending on the case         resolved_vocab_files = {}         for file_id, file_path in vocab_file...

[View in documentation](tokenization_utils_base.py_docs.md)

### `response_schema`

Occurrences: 11

Context: ...for template in self.chat_template}          self.response_schema = kwargs.pop("response_schema", None)          su...

[View in documentation](tokenization_utils_base.py_docs.md)

### `return_assistant_tokens_mask`

Occurrences: 12

Context: ... None,         return_dict: bool = False,         return_assistant_tokens_mask: bool = False,         tokenizer_kwargs: Optional...

[View in documentation](tokenization_utils_base.py_docs.md)

### `return_attention_mask`

Occurrences: 38

Context: ...ype IDs?](../glossary#token-type-ids)             return_attention_mask (`bool`, *optional*):                 Whether to ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `return_dict`

Occurrences: 15

Context: ... Optional[Union[str, TensorType]] = None,         return_dict: bool = False,         return_assistant_tokens_ma...

[View in documentation](tokenization_utils_base.py_docs.md)

### `return_length`

Occurrences: 20

Context: ...hod will raise `NotImplementedError`.             return_length  (`bool`, *optional*, defaults to `False`):      ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `return_offsets_mapping`

Occurrences: 18

Context: ...turn special tokens mask information.             return_offsets_mapping (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `return_outputs`

Occurrences: 3

Context: ...the specific tokenizer's default, defined by the `return_outputs` attribute.                  [What are token type...

[View in documentation](tokenization_utils_base.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 23

Context: ...overflowing tokens returned when                 `return_overflowing_tokens=True` will contain some tokens from the end of th...

[View in documentation](tokenization_utils_base.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 21

Context: ...     of returning overflowing tokens.             return_special_tokens_mask (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `return_tensors`

Occurrences: 52

Context: ...the class attribute of the same name.             return_tensors (`str` or [`~utils.TensorType`], *optional*):    ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `return_token_type_ids`

Occurrences: 24

Context: ...US_ADDITIONAL_KWARGS_DOCSTRING = r"""             return_token_type_ids (`bool`, *optional*):                 Whether to ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `sanitize_special_tokens`

Occurrences: 3

Context: ...r or AddedToken but got: {type(value)}")      def sanitize_special_tokens(self) -> int:         """         The `sanitize_s...

[View in documentation](tokenization_utils_base.py_docs.md)

### `save_chat_templates`

Occurrences: 2

Context: ... k, v in obj.items()}         return obj      def save_chat_templates(         self,         save_directory: Union[str,...

[View in documentation](tokenization_utils_base.py_docs.md)

### `save_directory`

Occurrences: 25

Context: ...   def save_chat_templates(         self,         save_directory: Union[str, os.PathLike],         tokenizer_confi...

[View in documentation](tokenization_utils_base.py_docs.md)

### `save_files`

Occurrences: 2

Context: ...ap_file, *saved_raw_chat_template_files)          save_files = self._save_pretrained(             save_directo...

[View in documentation](tokenization_utils_base.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...ing and re-loading (see ``from_pretrained`` and ``save_pretrained``)         self.init_inputs = ()         for key ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `save_vocabulary`

Occurrences: 2

Context: ...{added_tokens_file}")          vocab_files = self.save_vocabulary(save_directory, filename_prefix=filename_prefix) ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `saved_init_inputs`

Occurrences: 2

Context: ...it_kwargs.pop("tokenizer_file", None)             saved_init_inputs = init_kwargs.pop("init_inputs", ())             ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `saved_model`

Occurrences: 3

Context: ...okenizer was saved using *save_pretrained('./test/saved_model/')*)         tokenizer = BertTokenizer.from_pretr...

[View in documentation](tokenization_utils_base.py_docs.md)

### `saved_raw_chat_template_files`

Occurrences: 7

Context: ...x else "") + CHAT_TEMPLATE_DIR         )          saved_raw_chat_template_files = []         if isinstance(self.chat_template, st...

[View in documentation](tokenization_utils_base.py_docs.md)

### `second_remove`

Occurrences: 7

Context: ...ids - len_ids), num_tokens_to_remove)             second_remove = num_tokens_to_remove - first_remove            ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `sentencepiece_processor`

Occurrences: 1

Context: ...        except RuntimeError as e:             if "sentencepiece_processor.cc" in str(e):                 logger.info(      ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `sep_len`

Occurrences: 4

Context: ...(self, "cls_token_id", None) is not None)         sep_len = int(getattr(self, "sep_token_id", None) is not ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `sep_token`

Occurrences: 6

Context: ... representing an out-of-vocabulary token.         sep_token (`str` or `tokenizers.AddedToken`, *optional*):  ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `sep_token_id`

Occurrences: 2

Context: ...         associated to `self.sep_token` and `self.sep_token_id`.         pad_token (`str` or `tokenizers.AddedTo...

[View in documentation](tokenization_utils_base.py_docs.md)

### `sequence_ids`

Occurrences: 3

Context: ...turn self._encodings[batch_index].tokens      def sequence_ids(self, batch_index: int = 0) -> list[Optional[int]...

[View in documentation](tokenization_utils_base.py_docs.md)

### `sequence_index`

Occurrences: 14

Context: ...ord_index: int, word_index: Optional[int] = None, sequence_index: int = 0     ) -> Optional[TokenSpan]:         ""...

[View in documentation](tokenization_utils_base.py_docs.md)

### `serialized_tokens`

Occurrences: 3

Context: ...le_handle.pop("added_tokens")                 for serialized_tokens in added_tokens:                     idx = serial...

[View in documentation](tokenization_utils_base.py_docs.md)

### `set_attr`

Occurrences: 6

Context: ...s.AddedToken` type to string.         """         set_attr = {}         for attr in self.SPECIAL_TOKENS_ATTR...

[View in documentation](tokenization_utils_base.py_docs.md)

### `single_file_id`

Occurrences: 3

Context: ...path.isdir(pretrained_model_name_or_path)         single_file_id = None         if os.path.isfile(pretrained_model...

[View in documentation](tokenization_utils_base.py_docs.md)

### `single_response`

Occurrences: 2

Context: ...ode(response)             return [recursive_parse(single_response, schema) for single_response in response]        ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `single_word`

Occurrences: 3

Context: ...    def __init__(             self, content: str, single_word=False, lstrip=False, rstrip=False, special=False,...

[View in documentation](tokenization_utils_base.py_docs.md)

### `skip_special_tokens`

Occurrences: 12

Context: ...hey will be             skipped when decoding if `skip_special_tokens` is set to `True`.     """      SPECIAL_TOKENS_AT...

[View in documentation](tokenization_utils_base.py_docs.md)

### `slow_tokenizer`

Occurrences: 4

Context: ..._class is not None and not gguf_file:             slow_tokenizer = (cls.slow_tokenizer_class)._from_pretrained(   ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 3

Context: ... = "right"     truncation_side: str = "right"     slow_tokenizer_class = None      def __init__(self, **kwargs):        ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `sort_keys`

Occurrences: 3

Context: ... out_str = json.dumps(tokenizer_config, indent=2, sort_keys=True, ensure_ascii=False) + "\n"             f.wr...

[View in documentation](tokenization_utils_base.py_docs.md)

### `span_indices`

Occurrences: 3

Context: ...       token_index = batch_or_token_index         span_indices = self._encodings[batch_index].token_to_chars(tok...

[View in documentation](tokenization_utils_base.py_docs.md)

### `special_tokens`

Occurrences: 17

Context: ...self.add_tokens(self.all_special_tokens_extended, special_tokens=True)      def add_special_tokens(         self, ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `special_tokens_dict`

Occurrences: 7

Context: ...    def add_special_tokens(         self,         special_tokens_dict: dict[str, Union[str, AddedToken, Sequence[Union[...

[View in documentation](tokenization_utils_base.py_docs.md)

### `special_tokens_map`

Occurrences: 9

Context: ... three separated files SPECIAL_TOKENS_MAP_FILE = "special_tokens_map.json" ADDED_TOKENS_FILE = "added_tokens.json" TOK...

[View in documentation](tokenization_utils_base.py_docs.md)

### `special_tokens_map_extended`

Occurrences: 3

Context: ...ue         return set_attr      @property     def special_tokens_map_extended(self) -> dict[str, Union[str, AddedToken, list[Un...

[View in documentation](tokenization_utils_base.py_docs.md)

### `special_tokens_map_file`

Occurrences: 11

Context: ...ILE,  # kept only for legacy                     "special_tokens_map_file": SPECIAL_TOKENS_MAP_FILE,  # kept only for legac...

[View in documentation](tokenization_utils_base.py_docs.md)

### `special_tokens_map_handle`

Occurrences: 2

Context: ...pen(special_tokens_map_file, encoding="utf-8") as special_tokens_map_handle:                     special_tokens_map = json.lo...

[View in documentation](tokenization_utils_base.py_docs.md)

### `special_tokens_mask`

Occurrences: 11

Context: ...return_overflowing_tokens=True`).             - **special_tokens_mask** -- List of 0s and 1s, with 1 specifying added s...

[View in documentation](tokenization_utils_base.py_docs.md)

### `split_special_tokens`

Occurrences: 20

Context: ...ing the             tokenization process.         split_special_tokens (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `src_lang`

Occurrences: 1

Context: ...d be ignored by other models.         kwargs.pop("src_lang", None)         kwargs.pop("tgt_lang", None)     ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `src_texts`

Occurrences: 5

Context: ... def prepare_seq2seq_batch(         self,         src_texts: list[str],         tgt_texts: Optional[list[str]...

[View in documentation](tokenization_utils_base.py_docs.md)

### `start_token`

Occurrences: 4

Context: ...eneration_indices[i]:                             start_token = out.char_to_token(i, assistant_start_char)     ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `str_token`

Occurrences: 4

Context: ...son.load(added_tokens_handle)                 for str_token, index in added_tok_encoder.items():             ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `sub_arr`

Occurrences: 3

Context: ...t):     res = []     if len(arr) > 0:         for sub_arr in arr:             if isinstance(arr[0], (list, ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `target_encodings`

Occurrences: 3

Context: ...        self._switch_to_target_mode()             target_encodings = self._call_one(text=text_target, text_pair=text...

[View in documentation](tokenization_utils_base.py_docs.md)

### `target_keys`

Occurrences: 3

Context: ...gs)          # Let's save the init kwargs         target_keys = set(self.init_kwargs.keys())         # Let's sa...

[View in documentation](tokenization_utils_base.py_docs.md)

### `template_dict`

Occurrences: 8

Context: ...isinstance(self.chat_template, dict):             template_dict = self.chat_template             if chat_template...

[View in documentation](tokenization_utils_base.py_docs.md)

### `template_dir`

Occurrences: 3

Context: ...             if is_local:                         template_dir = Path(pretrained_model_name_or_path, CHAT_TEMPLA...

[View in documentation](tokenization_utils_base.py_docs.md)

### `template_file`

Occurrences: 6

Context: ...ate_dir.is_dir():                             for template_file in template_dir.glob("*.jinja"):                 ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `template_filepath`

Occurrences: 4

Context: ...ate_dir).mkdir(exist_ok=True)                     template_filepath = os.path.join(chat_template_dir, f"{template_nam...

[View in documentation](tokenization_utils_base.py_docs.md)

### `template_kwargs`

Occurrences: 2

Context: ...ble with return_assistant_tokens_mask.")          template_kwargs = {**self.special_tokens_map, **kwargs}  # kwargs...

[View in documentation](tokenization_utils_base.py_docs.md)

### `template_name`

Occurrences: 7

Context: ....glob("*.jinja"):                                 template_name = template_file.name.removesuffix(".jinja")      ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `tensor_type`

Occurrences: 20

Context: ...tches) hold this             information.         tensor_type (`Union[None, str, TensorType]`, *optional*):    ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `test_add_tokens_tokenizer`

Occurrences: 1

Context: ...   # for legacy purpose we default to stripping. `test_add_tokens_tokenizer` depends on this                         token = ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `tests_ignore`

Occurrences: 2

Context: ...dels.auto.configuration_auto import AutoConfig  # tests_ignore              # Second attempt. If we have not yet...

[View in documentation](tokenization_utils_base.py_docs.md)

### `text_pair`

Occurrences: 27

Context: ...tInput, PreTokenizedInput, EncodedInput],         text_pair: Optional[Union[TextInput, PreTokenizedInput, Enc...

[View in documentation](tokenization_utils_base.py_docs.md)

### `text_pair_target`

Occurrences: 3

Context: ...], list[PreTokenizedInput], None] = None,         text_pair_target: Optional[             Union[TextInput, PreTokeni...

[View in documentation](tokenization_utils_base.py_docs.md)

### `text_target`

Occurrences: 11

Context: ...Input], list[PreTokenizedInput]]] = None,         text_target: Union[TextInput, PreTokenizedInput, list[TextInp...

[View in documentation](tokenization_utils_base.py_docs.md)

### `tgt_lang`

Occurrences: 1

Context: ... kwargs.pop("src_lang", None)         kwargs.pop("tgt_lang", None)         if max_length is None:           ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `tgt_texts`

Occurrences: 9

Context: ...      self,         src_texts: list[str],         tgt_texts: Optional[list[str]] = None,         max_length: ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `this`

Occurrences: 96

Context: ...e, Version 2.0 (the "License"); # you may not use this file except in compliance with the License. # You...

[View in documentation](tokenization_utils_base.py_docs.md)

### `to_add`

Occurrences: 6

Context: ...ken instances"                 )                  to_add = []                 for token in value:         ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `to_py_obj`

Occurrences: 3

Context: ...emplates,     logging,     requires_backends,     to_py_obj, ) from .utils.chat_parsing_utils import recursiv...

[View in documentation](tokenization_utils_base.py_docs.md)

### `token`

Occurrences: 173

Context: ...t all the user fronting encoding methods) Special token mixing (host the special tokens logic) and BatchE...

[View in documentation](tokenization_utils_base.py_docs.md)

### `token_id`

Occurrences: 2

Context: ...            break                             for token_id in range(start_token, end_token + 1 if end_token ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `token_ids`

Occurrences: 8

Context: ...         ]      def decode(         self,         token_ids: Union[int, list[int], np.ndarray, torch.Tensor],...

[View in documentation](tokenization_utils_base.py_docs.md)

### `token_index`

Occurrences: 27

Context: ...oken_to_sequence(self, batch_or_token_index: int, token_index: Optional[int] = None) -> int:         """       ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `token_to_chars`

Occurrences: 5

Context: ...pan(*span) if span is not None else None      def token_to_chars(self, batch_or_token_index: int, token_index: Opt...

[View in documentation](tokenization_utils_base.py_docs.md)

### `token_to_sequence`

Occurrences: 5

Context: ...rn self._encodings[batch_index].word_ids      def token_to_sequence(self, batch_or_token_index: int, token_index: Opt...

[View in documentation](tokenization_utils_base.py_docs.md)

### `token_to_word`

Occurrences: 5

Context: ...ch_index].token_to_sequence(token_index)      def token_to_word(self, batch_or_token_index: int, token_index: Opt...

[View in documentation](tokenization_utils_base.py_docs.md)

### `token_type_ids`

Occurrences: 16

Context: ...put IDs?](../glossary#input-ids)              - **token_type_ids** -- List of token type ids to be fed to a model ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `tokenization_auto`

Occurrences: 1

Context: ...figuration file                 from .models.auto.tokenization_auto import TOKENIZER_MAPPING_NAMES  # tests_ignore   ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `tokenization_files`

Occurrences: 3

Context: ...return model_inputs   def get_fast_tokenizer_file(tokenization_files: list[str]) -> str:     """     Get the tokenizat...

[View in documentation](tokenization_utils_base.py_docs.md)

### `tokenization_utils_base`

Occurrences: 14

Context: ...UserDict):     """     Holds the output of the [`~tokenization_utils_base.PreTrainedTokenizerBase.__call__`],     [`~tokeni...

[View in documentation](tokenization_utils_base.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...cab + added-tokens} using the         specific [`~tokenization_utils_fast.PreTrainedTokenizerFast._save_pretrained`]       ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `tokenize`

Occurrences: 40

Context: ...g it on whitespace)                 which it will tokenize. This is useful for NER or token classification. ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `tokenizer_class`

Occurrences: 11

Context: ...onfig_handle)             # First attempt. We get tokenizer_class from tokenizer_config to check mismatch between t...

[View in documentation](tokenization_utils_base.py_docs.md)

### `tokenizer_config`

Occurrences: 37

Context: ...LE = "added_tokens.json" TOKENIZER_CONFIG_FILE = "tokenizer_config.json"  # Fast tokenizers (provided by HuggingFace...

[View in documentation](tokenization_utils_base.py_docs.md)

### `tokenizer_config_file`

Occurrences: 9

Context: ...ILE,  # kept only for legacy                     "tokenizer_config_file": TOKENIZER_CONFIG_FILE,                     # to...

[View in documentation](tokenization_utils_base.py_docs.md)

### `tokenizer_config_handle`

Occurrences: 2

Context: ... open(tokenizer_config_file, encoding="utf-8") as tokenizer_config_handle:                 init_kwargs = json.load(tokenize...

[View in documentation](tokenization_utils_base.py_docs.md)

### `tokenizer_file`

Occurrences: 14

Context: ...le": TOKENIZER_CONFIG_FILE,                     # tokenizer_file used to initialize a slow from a fast. Properly c...

[View in documentation](tokenization_utils_base.py_docs.md)

### `tokenizer_file_handle`

Occurrences: 4

Context: ...   with open(tokenizer_file, encoding="utf-8") as tokenizer_file_handle:                     tokenizer_file_handle = json...

[View in documentation](tokenization_utils_base.py_docs.md)

### `tokenizer_files_map`

Occurrences: 4

Context: ... `str`: The tokenization file to use.     """     tokenizer_files_map = {}     for file_name in tokenization_files:    ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `tokenizer_kwargs`

Occurrences: 8

Context: ...turn_assistant_tokens_mask: bool = False,         tokenizer_kwargs: Optional[dict[str, Any]] = None,         **kwarg...

[View in documentation](tokenization_utils_base.py_docs.md)

### `tokenizers`

Occurrences: 69

Context: ...ionary of output with special method for the Fast tokenizers) """  from __future__ import annotations  import ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `tokens`

Occurrences: 163

Context: ...g methods) Special token mixing (host the special tokens logic) and BatchEncoding (wrap the dictionary of ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `tokens_to_add`

Occurrences: 4

Context: ...isinstance(value, (list, tuple)):                 tokens_to_add = [token for token in value if str(token) not in ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `tool_use`

Occurrences: 2

Context: ...s None:                 if tools is not None and "tool_use" in template_dict:                     chat_templ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `torch`

Occurrences: 22

Context: ...KING:     if is_torch_available():         import torch   def import_protobuf_decode_error(error_message=...

[View in documentation](tokenization_utils_base.py_docs.md)

### `total_len`

Occurrences: 4

Context: ... the total size of the returned encodings         total_len = len_ids + len_pair_ids + (self.num_special_toke...

[View in documentation](tokenization_utils_base.py_docs.md)

### `transformers.models.auto`

Occurrences: 1

Context: ... auto_class = auto_class.__name__          import transformers.models.auto as auto_module          if not hasattr(auto_modul...

[View in documentation](tokenization_utils_base.py_docs.md)

### `transformers_version`

Occurrences: 2

Context: ...ons.     tokenizer_file = FULL_TOKENIZER_FILE     transformers_version = version.parse(__version__)     for v in availab...

[View in documentation](tokenization_utils_base.py_docs.md)

### `trim_offsets`

Occurrences: 1

Context: ...nd whitespace is                    trimmed with `trim_offsets=True`.         """          if not self._encoding...

[View in documentation](tokenization_utils_base.py_docs.md)

### `truncate_sequences`

Occurrences: 2

Context: ...         ids, pair_ids, overflowing_tokens = self.truncate_sequences(                 ids,                 pair_ids=pa...

[View in documentation](tokenization_utils_base.py_docs.md)

### `truncation_side`

Occurrences: 19

Context: ...     Should be `'right'` or `'left'`.         - **truncation_side** (`str`) -- The default value for the side on wh...

[View in documentation](tokenization_utils_base.py_docs.md)

### `truncation_strategy`

Occurrences: 37

Context: ...batch                 of pairs) is provided with `truncation_strategy = longest_first` or `True`, an error is raised in...

[View in documentation](tokenization_utils_base.py_docs.md)

### `trust_remote_code`

Occurrences: 7

Context: ...] = None,         revision: str = "main",         trust_remote_code=False,         **kwargs,     ):         r"""     ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `typing`

Occurrences: 1

Context: ...es import dataclass from pathlib import Path from typing import TYPE_CHECKING, Any, Literal, NamedTuple, O...

[View in documentation](tokenization_utils_base.py_docs.md)

### `unk_token`

Occurrences: 13

Context: ...token representing the end of a sentence.         unk_token (`str` or `tokenizers.AddedToken`, *optional*):  ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `unk_token_id`

Occurrences: 1

Context: ...ociated to `self.unk_token` and             `self.unk_token_id`.         sep_token (`str` or `tokenizers.AddedTo...

[View in documentation](tokenization_utils_base.py_docs.md)

### `user_agent`

Occurrences: 6

Context: ...     gguf_file = kwargs.get("gguf_file")          user_agent = {"file_type": "tokenizer", "from_auto_class": f...

[View in documentation](tokenization_utils_base.py_docs.md)

### `using_pipeline`

Occurrences: 1

Context: ...rom_pipeline is not None:             user_agent["using_pipeline"] = from_pipeline          if is_offline_mode() a...

[View in documentation](tokenization_utils_base.py_docs.md)

### `value_lens`

Occurrences: 2

Context: ....ndarray))                 ):                     value_lens = [len(val) for val in value]                    ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `version`

Occurrences: 7

Context: ...verload  import numpy as np from packaging import version  from . import __version__ from .dynamic_module_u...

[View in documentation](tokenization_utils_base.py_docs.md)

### `vocab_file`

Occurrences: 1

Context: ...       if gguf_file:                 vocab_files["vocab_file"] = gguf_file             else:                 #...

[View in documentation](tokenization_utils_base.py_docs.md)

### `vocab_files`

Occurrences: 12

Context: ...path = str(pretrained_model_name_or_path)         vocab_files = {}         init_configuration = {}          is_...

[View in documentation](tokenization_utils_base.py_docs.md)

### `vocab_files_names`

Occurrences: 6

Context: ...utes (overridden by derived classes)          - **vocab_files_names** (`dict[str, str]`) -- A dictionary with, as key...

[View in documentation](tokenization_utils_base.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...me_or_path='{self.name_or_path}',"             f" vocab_size={self.vocab_size}, model_max_length={self.model_m...

[View in documentation](tokenization_utils_base.py_docs.md)

### `warning_advice`

Occurrences: 1

Context: ...a-fast-tokenizer", False):                 logger.warning_advice(                     f"You're using a {self.__cla...

[View in documentation](tokenization_utils_base.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...      transformers v5.         """         logger.warning_once("The `sanitize_special_tokens` will be removed in...

[View in documentation](tokenization_utils_base.py_docs.md)

### `warnings`

Occurrences: 9

Context: ...mport copy import json import os import re import warnings from collections import UserDict from collections...

[View in documentation](tokenization_utils_base.py_docs.md)

### `window_len`

Occurrences: 6

Context: ... len(ids) > num_tokens_to_remove:                 window_len = min(len(ids), stride + num_tokens_to_remove)   ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `with`

Occurrences: 120

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](tokenization_utils_base.py_docs.md)

### `word`

Occurrences: 32

Context: ...his class exposes     utility methods to map from word/character space to token space.      Args:       ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `word_ids`

Occurrences: 5

Context: ...        "but more self-explanatory `BatchEncoding.word_ids()` property.",             FutureWarning,        ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `word_index`

Occurrences: 17

Context: ...o_tokens(         self, batch_or_word_index: int, word_index: Optional[int] = None, sequence_index: int = 0   ...

[View in documentation](tokenization_utils_base.py_docs.md)

### `word_to_chars`

Occurrences: 5

Context: ...har_to_token(char_index, sequence_index)      def word_to_chars(         self, batch_or_word_index: int, word_ind...

[View in documentation](tokenization_utils_base.py_docs.md)

### `word_to_tokens`

Occurrences: 5

Context: ...[batch_index].token_to_word(token_index)      def word_to_tokens(         self, batch_or_word_index: int, word_ind...

[View in documentation](tokenization_utils_base.py_docs.md)

### `words`

Occurrences: 17

Context: ...es,             - `0` for tokens corresponding to words in the first sequence,             - `1` for toke...

[View in documentation](tokenization_utils_base.py_docs.md)

### `write_dict`

Occurrences: 2

Context: ...for FC, special should not be save either         write_dict = self.convert_added_tokens(self.special_tokens_m...

[View in documentation](tokenization_utils_base.py_docs.md)

