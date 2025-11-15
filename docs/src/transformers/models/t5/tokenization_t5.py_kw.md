# Keywords: tokenization_t5.py

**File**: `src/transformers/models/t5/tokenization_t5.py`
**Keywords extracted**: 108

---

## Keyword Index

### `AddedToken`

Occurrences: 5

Context: ...dTokenizer from ...tokenization_utils_base import AddedToken   if TYPE_CHECKING:     from ...tokenization_util...

[View in documentation](tokenization_t5.py_docs.md)

### `FromString`

Occurrences: 1

Context: ...alse`)")             model = model_pb2.ModelProto.FromString(sp_model)             normalizer_spec = model_pb2...

[View in documentation](tokenization_t5.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ...et to your preferred value.",                     FutureWarning,                 )          return max_model_leng...

[View in documentation](tokenization_t5.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2018 T5 Authors and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_t5.py_docs.md)

### `IdToPiece`

Occurrences: 1

Context: ...using the vocab."""         token = self.sp_model.IdToPiece(index)         return token      def convert_toke...

[View in documentation](tokenization_t5.py_docs.md)

### `LoadFromSerializedProto`

Occurrences: 1

Context: ...= model.SerializeToString()             tokenizer.LoadFromSerializedProto(sp_model)         return tokenizer      @staticme...

[View in documentation](tokenization_t5.py_docs.md)

### `MergeFrom`

Occurrences: 1

Context: ..._prefix = False             model.normalizer_spec.MergeFrom(normalizer_spec)             sp_model = model.Ser...

[View in documentation](tokenization_t5.py_docs.md)

### `ModelProto`

Occurrences: 1

Context: ....legacy = False`)")             model = model_pb2.ModelProto.FromString(sp_model)             normalizer_spec ...

[View in documentation](tokenization_t5.py_docs.md)

### `NormalizerSpec`

Occurrences: 1

Context: ...sp_model)             normalizer_spec = model_pb2.NormalizerSpec()             normalizer_spec.add_dummy_prefix = ...

[View in documentation](tokenization_t5.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...import_protobuf from ...tokenization_utils import PreTrainedTokenizer from ...tokenization_utils_base import AddedToken...

[View in documentation](tokenization_t5.py_docs.md)

### `SentencePiece`

Occurrences: 4

Context: ...:     """     Construct a T5 tokenizer. Based on [SentencePiece](https://github.com/google/sentencepiece).      T...

[View in documentation](tokenization_t5.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 5

Context: ..., *optional*):             Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for      ...

[View in documentation](tokenization_t5.py_docs.md)

### `SerializeToString`

Occurrences: 1

Context: ...rom(normalizer_spec)             sp_model = model.SerializeToString()             tokenizer.LoadFromSerializedProto(s...

[View in documentation](tokenization_t5.py_docs.md)

### `T5Tokenizer`

Occurrences: 10

Context: ...▁"   @requires(backends=("sentencepiece",)) class T5Tokenizer(PreTrainedTokenizer):     """     Construct a T5 ...

[View in documentation](tokenization_t5.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...gs from shutil import copyfile from typing import TYPE_CHECKING, Any, Optional  import sentencepiece as spm  from...

[View in documentation](tokenization_t5.py_docs.md)

### `TextInput`

Occurrences: 2

Context: ...CKING:     from ...tokenization_utils_base import TextInput from ...utils import logging from ...utils.import...

[View in documentation](tokenization_t5.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...a_ids != len(extra_tokens):                 raise ValueError(                     f"Both extra_ids ({extra_ids...

[View in documentation](tokenization_t5.py_docs.md)

### `__getstate__`

Occurrences: 1

Context: ...        return token_ids_0 + token_ids_1      def __getstate__(self):         state = self.__dict__.copy()      ...

[View in documentation](tokenization_t5.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...    Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for             Se...

[View in documentation](tokenization_t5.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ...["sp_model"] = None         return state      def __setstate__(self, d):         self.__dict__ = d          # fo...

[View in documentation](tokenization_t5.py_docs.md)

### `_add_eos_if_not_present`

Occurrences: 3

Context: ...for token in self.get_sentinel_tokens()]      def _add_eos_if_not_present(self, token_ids: list[int]) -> list[int]:        ...

[View in documentation](tokenization_t5.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ... return self.sp_model.piece_to_id(token)      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_t5.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...ns) >= self.unk_token_length else tokens      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_t5.py_docs.md)

### `_eventually_correct_t5_max_length`

Occurrences: 1

Context: ...      return tokenizer      @staticmethod     def _eventually_correct_t5_max_length(pretrained_model_name_or_path, max_model_length, ...

[View in documentation](tokenization_t5.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...lf.sp_model.encode(str(self.unk_token)))      def _tokenize(self, text, **kwargs):         """         Return...

[View in documentation](tokenization_t5.py_docs.md)

### `add_dummy_prefix`

Occurrences: 2

Context: ..._pb2.NormalizerSpec()             normalizer_spec.add_dummy_prefix = False             model.normalizer_spec.MergeFr...

[View in documentation](tokenization_t5.py_docs.md)

### `add_prefix_space`

Occurrences: 8

Context: ...ransformers/pull/24565) for more details.         add_prefix_space (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_t5.py_docs.md)

### `added_tokens_decoder`

Occurrences: 1

Context: ...p this. Will be removed and tests updated. (when `added_tokens_decoder` is not passed as kwargs)         self._added_tok...

[View in documentation](tokenization_t5.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...range(self.vocab_size)}         vocab.update(self.added_tokens_encoder)         return vocab      def get_special_tokens...

[View in documentation](tokenization_t5.py_docs.md)

### `additional_special_tokens`

Occurrences: 12

Context: ...et_sentinel_token_ids             method          additional_special_tokens (`list[str]`, *optional*):             Additional...

[View in documentation](tokenization_t5.py_docs.md)

### `all_special_tokens`

Occurrences: 2

Context: ...kens[0] == SPIECE_UNDERLINE and tokens[1] in self.all_special_tokens:             tokens = tokens[1:]         return t...

[View in documentation](tokenization_t5.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_t5.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_t5.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...n_ids_0 + eos + token_ids_1 + eos) * [0]      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_t5.py_docs.md)

### `content_spiece_model`

Occurrences: 2

Context: ...open(out_vocab_file, "wb") as fi:                 content_spiece_model = self.sp_model.serialized_model_proto()         ...

[View in documentation](tokenization_t5.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...)      def get_vocab(self):         vocab = {self.convert_ids_to_tokens(i): i for i in range(self.vocab_size)}         vo...

[View in documentation](tokenization_t5.py_docs.md)

### `convert_slow_tokenizer`

Occurrences: 1

Context: ...y, Optional  import sentencepiece as spm  from ...convert_slow_tokenizer import import_protobuf from ...tokenization_utils...

[View in documentation](tokenization_t5.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...et_sentinel_token_ids(self):         return [self.convert_tokens_to_ids(token) for token in self.get_sentinel_tokens()]  ...

[View in documentation](tokenization_t5.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...el.IdToPiece(index)         return token      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_t5.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...t os import re import warnings from shutil import copyfile from typing import TYPE_CHECKING, Any, Optional  ...

[View in documentation](tokenization_t5.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...  return token_ids + [self.eos_token_id]      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_t5.py_docs.md)

### `current_sub_tokens`

Occurrences: 5

Context: ...e:             tokens[0] = tokens[0][1:]          current_sub_tokens = []         out_string = ""         prev_is_spec...

[View in documentation](tokenization_t5.py_docs.md)

### `deprecated_max_model_length`

Occurrences: 4

Context: ...in T5Tokenizer.max_model_input_sizes:             deprecated_max_model_length = T5Tokenizer.max_model_input_sizes[pretrained_mo...

[View in documentation](tokenization_t5.py_docs.md)

### `enable_sampling`

Occurrences: 1

Context: ...other things,             to set:              - `enable_sampling`: Enable subword regularization.             - `n...

[View in documentation](tokenization_t5.py_docs.md)

### `eos_token`

Occurrences: 9

Context: ...ary necessary to instantiate a tokenizer.         eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_t5.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  if len(token_ids) > 0 and token_ids[-1] == self.eos_token_id:             warnings.warn(                 f"Thi...

[View in documentation](tokenization_t5.py_docs.md)

### `extra_id_`

Occurrences: 6

Context: ...els. These tokens are             accessible as "<extra_id_{%d}>" where "{%d}" is a number between 0 and extr...

[View in documentation](tokenization_t5.py_docs.md)

### `extra_ids`

Occurrences: 14

Context: ... batching sequences of different lengths.         extra_ids (`int`, *optional*, defaults to 100):            ...

[View in documentation](tokenization_t5.py_docs.md)

### `extra_tokens`

Occurrences: 6

Context: ...dditional_special_tokens is not None:             extra_tokens = [x for x in additional_special_tokens if "<extr...

[View in documentation](tokenization_t5.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_t5.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...okenizer              >>> tokenizer = T5Tokenizer.from_pretrained("google-t5/t5-base", legacy=True)             >>>...

[View in documentation](tokenization_t5.py_docs.md)

### `from_slow`

Occurrences: 3

Context: ...elf.sp_model = self.get_spm_processor(kwargs.pop("from_slow", False))         self.add_prefix_space = add_pre...

[View in documentation](tokenization_t5.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s.import_utils import requires   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "sp...

[View in documentation](tokenization_t5.py_docs.md)

### `get_piece_size`

Occurrences: 1

Context: ...ef vocab_size(self):         return self.sp_model.get_piece_size()      def get_vocab(self):         vocab = {self...

[View in documentation](tokenization_t5.py_docs.md)

### `get_sentinel_token_ids`

Occurrences: 2

Context: ...nel_tokens method and token ids can be by calling get_sentinel_token_ids             method          additional_special_to...

[View in documentation](tokenization_t5.py_docs.md)

### `get_sentinel_tokens`

Occurrences: 3

Context: ...se tokens can be             retrieved by calling get_sentinel_tokens method and token ids can be by calling get_sentin...

[View in documentation](tokenization_t5.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 2

Context: ...ded_tokens_encoder)         return vocab      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_t5.py_docs.md)

### `get_spm_processor`

Occurrences: 3

Context: ...self.legacy = legacy         self.sp_model = self.get_spm_processor(kwargs.pop("from_slow", False))         self.add_...

[View in documentation](tokenization_t5.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...   return self.sp_model.get_piece_size()      def get_vocab(self):         vocab = {self.convert_ids_to_token...

[View in documentation](tokenization_t5.py_docs.md)

### `import_protobuf`

Occurrences: 2

Context: ...ece as spm  from ...convert_slow_tokenizer import import_protobuf from ...tokenization_utils import PreTrainedToken...

[View in documentation](tokenization_t5.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...tInput from ...utils import logging from ...utils.import_utils import requires   logger = logging.get_logger(__n...

[View in documentation](tokenization_t5.py_docs.md)

### `init_max_model_length`

Occurrences: 5

Context: ...(pretrained_model_name_or_path, max_model_length, init_max_model_length):         if pretrained_model_name_or_path in T5T...

[View in documentation](tokenization_t5.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_t5.py_docs.md)

### `logging`

Occurrences: 2

Context: ..._utils_base import TextInput from ...utils import logging from ...utils.import_utils import requires   logg...

[View in documentation](tokenization_t5.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...                    " `model_max_length` or pass `max_length` when encoding/padding.\n- To avoid this warning,...

[View in documentation](tokenization_t5.py_docs.md)

### `max_model_input_sizes`

Occurrences: 2

Context: ...  if pretrained_model_name_or_path in T5Tokenizer.max_model_input_sizes:             deprecated_max_model_length = T5Toke...

[View in documentation](tokenization_t5.py_docs.md)

### `max_model_length`

Occurrences: 3

Context: ...rect_t5_max_length(pretrained_model_name_or_path, max_model_length, init_max_model_length):         if pretrained_mo...

[View in documentation](tokenization_t5.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_t5.py_docs.md)

### `model_max_length`

Occurrences: 2

Context: ...tiate this tokenizer with"                     " `model_max_length` or pass `max_length` when encoding/padding.\n- T...

[View in documentation](tokenization_t5.py_docs.md)

### `nbest_size`

Occurrences: 6

Context: ...g`: Enable subword regularization.             - `nbest_size`: Sampling parameters for unigram. Invalid for BP...

[View in documentation](tokenization_t5.py_docs.md)

### `normalizer_spec`

Occurrences: 4

Context: ...l_pb2.ModelProto.FromString(sp_model)             normalizer_spec = model_pb2.NormalizerSpec()             normaliz...

[View in documentation](tokenization_t5.py_docs.md)

### `out_string`

Occurrences: 5

Context: ...s[0][1:]          current_sub_tokens = []         out_string = ""         prev_is_special = False         for ...

[View in documentation](tokenization_t5.py_docs.md)

### `out_type`

Occurrences: 4

Context: ...: `self.sp_model.encode(f"{SPIECE_UNDERLINE}Hey", out_type = str)` will give         `['H', 'e', 'y']` inste...

[View in documentation](tokenization_t5.py_docs.md)

### `out_vocab_file`

Occurrences: 5

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_t5.py_docs.md)

### `pad_token`

Occurrences: 8

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_t5.py_docs.md)

### `piece_to_id`

Occurrences: 1

Context: ... using the vocab."""         return self.sp_model.piece_to_id(token)      def _convert_id_to_token(self, index)...

[View in documentation](tokenization_t5.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_t5.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 4

Context: ...cmethod     def _eventually_correct_t5_max_length(pretrained_model_name_or_path, max_model_length, init_max_model_length):       ...

[View in documentation](tokenization_t5.py_docs.md)

### `prev_is_special`

Occurrences: 4

Context: ...t_sub_tokens = []         out_string = ""         prev_is_special = False         for token in tokens:             ...

[View in documentation](tokenization_t5.py_docs.md)

### `requires`

Occurrences: 2

Context: ... import logging from ...utils.import_utils import requires   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_t5.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...out_string.strip()      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_t5.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...okens)         return out_string.strip()      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_t5.py_docs.md)

### `sentencepiece`

Occurrences: 7

Context: ...yping import TYPE_CHECKING, Any, Optional  import sentencepiece as spm  from ...convert_slow_tokenizer import imp...

[View in documentation](tokenization_t5.py_docs.md)

### `sep_token`

Occurrences: 1

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          unk_token (`str`, ...

[View in documentation](tokenization_t5.py_docs.md)

### `serialized_model_proto`

Occurrences: 1

Context: ...             content_spiece_model = self.sp_model.serialized_model_proto()                 fi.write(content_spiece_model) ...

[View in documentation](tokenization_t5.py_docs.md)

### `shutil`

Occurrences: 1

Context: ... T5."""  import os import re import warnings from shutil import copyfile from typing import TYPE_CHECKING,...

[View in documentation](tokenization_t5.py_docs.md)

### `single_word`

Occurrences: 1

Context: ... = AddedToken(                 f"<extra_id_{i}>", single_word=False, lstrip=True, rstrip=True, special=True, no...

[View in documentation](tokenization_t5.py_docs.md)

### `sp_model`

Occurrences: 23

Context: ...             other word.      Attributes:         sp_model (`SentencePieceProcessor`):             The *Sent...

[View in documentation](tokenization_t5.py_docs.md)

### `sp_model_kwargs`

Occurrences: 12

Context: ...nal special tokens used by the tokenizer.         sp_model_kwargs (`dict`, *optional*):             Will be passed ...

[View in documentation](tokenization_t5.py_docs.md)

### `token_ids`

Occurrences: 5

Context: ..._tokens()]      def _add_eos_if_not_present(self, token_ids: list[int]) -> list[int]:         """Do not add e...

[View in documentation](tokenization_t5.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...ert_slow_tokenizer import import_protobuf from ...tokenization_utils import PreTrainedTokenizer from ...tokenization_u...

[View in documentation](tokenization_t5.py_docs.md)

### `tokenization_utils_base`

Occurrences: 2

Context: ...nization_utils import PreTrainedTokenizer from ...tokenization_utils_base import AddedToken   if TYPE_CHECKING:     from .....

[View in documentation](tokenization_t5.py_docs.md)

### `tokenize`

Occurrences: 3

Context: ...     self.sp_model.Load(self.vocab_file)      def tokenize(self, text: "TextInput", **kwargs) -> list[str]: ...

[View in documentation](tokenization_t5.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...True`:             ```python             >>> from transformers import T5Tokenizer              >>> tokenizer = T...

[View in documentation](tokenization_t5.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer.get_spm_processor`

Occurrences: 1

Context: ...           **kwargs,         )      # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer.get_spm_processor     def get_spm_processor(self, from_slow=False):...

[View in documentation](tokenization_t5.py_docs.md)

### `typing`

Occurrences: 1

Context: ... import warnings from shutil import copyfile from typing import TYPE_CHECKING, Any, Optional  import sente...

[View in documentation](tokenization_t5.py_docs.md)

### `unk_token`

Occurrences: 14

Context: ... is the `sep_token`.              </Tip>          unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_t5.py_docs.md)

### `unk_token_length`

Occurrences: 4

Context: ...[1:]         return tokens      @property     def unk_token_length(self):         return len(self.sp_model.encode(st...

[View in documentation](tokenization_t5.py_docs.md)

### `vocab_file`

Occurrences: 14

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "spiece.model"}   SPIECE_UNDERLINE = "▁"   @req...

[View in documentation](tokenization_t5.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...conversion (string, tokens and IDs).     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_t5.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...   return max_model_length      @property     def vocab_size(self):         return self.sp_model.get_piece_siz...

[View in documentation](tokenization_t5.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ... )          if legacy is None:             logger.warning_once(                 f"You are using the default lega...

[View in documentation](tokenization_t5.py_docs.md)

### `warnings`

Occurrences: 3

Context: ...lass for model T5."""  import os import re import warnings from shutil import copyfile from typing import TY...

[View in documentation](tokenization_t5.py_docs.md)

