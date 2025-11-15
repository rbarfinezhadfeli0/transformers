# Keywords: tokenization_siglip.py

**File**: `src/transformers/models/siglip/tokenization_siglip.py`
**Keywords extracted**: 106

---

## Keyword Index

### `AddedToken`

Occurrences: 4

Context: ...dTokenizer from ...tokenization_utils_base import AddedToken   if TYPE_CHECKING:     from ...tokenization_util...

[View in documentation](tokenization_siglip.py_docs.md)

### `FromString`

Occurrences: 1

Context: ...otobuf()             model = model_pb2.ModelProto.FromString(sp_model)             normalizer_spec = model_pb2...

[View in documentation](tokenization_siglip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_siglip.py_docs.md)

### `IdToPiece`

Occurrences: 1

Context: ...using the vocab."""         token = self.sp_model.IdToPiece(index)         return token      def convert_toke...

[View in documentation](tokenization_siglip.py_docs.md)

### `LoadFromSerializedProto`

Occurrences: 1

Context: ...= model.SerializeToString()             tokenizer.LoadFromSerializedProto(sp_model)         return tokenizer      @property...

[View in documentation](tokenization_siglip.py_docs.md)

### `MergeFrom`

Occurrences: 1

Context: ..._prefix = False             model.normalizer_spec.MergeFrom(normalizer_spec)             sp_model = model.Ser...

[View in documentation](tokenization_siglip.py_docs.md)

### `ModelProto`

Occurrences: 1

Context: ...= import_protobuf()             model = model_pb2.ModelProto.FromString(sp_model)             normalizer_spec ...

[View in documentation](tokenization_siglip.py_docs.md)

### `NormalizerSpec`

Occurrences: 1

Context: ...sp_model)             normalizer_spec = model_pb2.NormalizerSpec()             normalizer_spec.add_dummy_prefix = ...

[View in documentation](tokenization_siglip.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...import_protobuf from ...tokenization_utils import PreTrainedTokenizer from ...tokenization_utils_base import AddedToken...

[View in documentation](tokenization_siglip.py_docs.md)

### `SentencePiece`

Occurrences: 3

Context: ...  """     Construct a Siglip tokenizer. Based on [SentencePiece](https://github.com/google/sentencepiece).      T...

[View in documentation](tokenization_siglip.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 3

Context: ..., *optional*):             Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for      ...

[View in documentation](tokenization_siglip.py_docs.md)

### `SerializeToString`

Occurrences: 1

Context: ...rom(normalizer_spec)             sp_model = model.SerializeToString()             tokenizer.LoadFromSerializedProto(s...

[View in documentation](tokenization_siglip.py_docs.md)

### `SiglipTokenizer`

Occurrences: 2

Context: ...▁"   @requires(backends=("sentencepiece",)) class SiglipTokenizer(PreTrainedTokenizer):     """     Construct a Sig...

[View in documentation](tokenization_siglip.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...gs from shutil import copyfile from typing import TYPE_CHECKING, Any, Optional  import sentencepiece as spm  from...

[View in documentation](tokenization_siglip.py_docs.md)

### `TextInput`

Occurrences: 2

Context: ...CKING:     from ...tokenization_utils_base import TextInput from ...utils import logging, requires_backends f...

[View in documentation](tokenization_siglip.py_docs.md)

### `__getstate__`

Occurrences: 2

Context: ...ransformers.models.t5.tokenization_t5.T5Tokenizer.__getstate__     def __getstate__(self):         state = self....

[View in documentation](tokenization_siglip.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...    Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for             Se...

[View in documentation](tokenization_siglip.py_docs.md)

### `__setstate__`

Occurrences: 2

Context: ...ransformers.models.t5.tokenization_t5.T5Tokenizer.__setstate__     def __setstate__(self, d):         self.__dic...

[View in documentation](tokenization_siglip.py_docs.md)

### `_add_eos_if_not_present`

Occurrences: 4

Context: ...ransformers.models.t5.tokenization_t5.T5Tokenizer._add_eos_if_not_present     def _add_eos_if_not_present(self, token_ids: ...

[View in documentation](tokenization_siglip.py_docs.md)

### `_convert_id_to_token`

Occurrences: 2

Context: ...ransformers.models.t5.tokenization_t5.T5Tokenizer._convert_id_to_token     def _convert_id_to_token(self, index):       ...

[View in documentation](tokenization_siglip.py_docs.md)

### `_convert_token_to_id`

Occurrences: 2

Context: ...ransformers.models.t5.tokenization_t5.T5Tokenizer._convert_token_to_id     def _convert_token_to_id(self, token):       ...

[View in documentation](tokenization_siglip.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...lf.sp_model.encode(str(self.unk_token)))      def _tokenize(self, text, **kwargs):         """         Return...

[View in documentation](tokenization_siglip.py_docs.md)

### `add_dummy_prefix`

Occurrences: 2

Context: ..._pb2.NormalizerSpec()             normalizer_spec.add_dummy_prefix = False             model.normalizer_spec.MergeFr...

[View in documentation](tokenization_siglip.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...n text      def tokenize(self, text: "TextInput", add_special_tokens=False, **kwargs) -> list[str]:         """       ...

[View in documentation](tokenization_siglip.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...range(self.vocab_size)}         vocab.update(self.added_tokens_encoder)         return vocab      # Copied from transfor...

[View in documentation](tokenization_siglip.py_docs.md)

### `additional_special_tokens`

Occurrences: 4

Context: ... batching sequences of different lengths.         additional_special_tokens (`list[str]`, *optional*):             Additional...

[View in documentation](tokenization_siglip.py_docs.md)

### `all_special_tokens`

Occurrences: 2

Context: ...kens[0] == SPIECE_UNDERLINE and tokens[1] in self.all_special_tokens:             tokens = tokens[1:]         return t...

[View in documentation](tokenization_siglip.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_siglip.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_siglip.py_docs.md)

### `big_vision`

Occurrences: 2

Context: ...     # source: https://github.com/google-research/big_vision/blob/3b8e5ab6ad4f96e32b32826f9e1b8fd277914f9c/big...

[View in documentation](tokenization_siglip.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...ransformers.models.t5.tokenization_t5.T5Tokenizer.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(        ...

[View in documentation](tokenization_siglip.py_docs.md)

### `canonicalize_text`

Occurrences: 2

Context: ...proj/image_text/prompt_engineering.py#L94     def canonicalize_text(self, text, *, keep_punctuation_exact_string=None...

[View in documentation](tokenization_siglip.py_docs.md)

### `content_spiece_model`

Occurrences: 2

Context: ...open(out_vocab_file, "wb") as fi:                 content_spiece_model = self.sp_model.serialized_model_proto()         ...

[View in documentation](tokenization_siglip.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...ab     def get_vocab(self):         vocab = {self.convert_ids_to_tokens(i): i for i in range(self.vocab_size)}         vo...

[View in documentation](tokenization_siglip.py_docs.md)

### `convert_slow_tokenizer`

Occurrences: 1

Context: ...y, Optional  import sentencepiece as spm  from ...convert_slow_tokenizer import import_protobuf from ...tokenization_utils...

[View in documentation](tokenization_siglip.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...el.IdToPiece(index)         return token      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_siglip.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ... import string import warnings from shutil import copyfile from typing import TYPE_CHECKING, Any, Optional  ...

[View in documentation](tokenization_siglip.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 2

Context: ...ransformers.models.t5.tokenization_t5.T5Tokenizer.create_token_type_ids_from_sequences     def create_token_type_ids_from_sequences(    ...

[View in documentation](tokenization_siglip.py_docs.md)

### `current_sub_tokens`

Occurrences: 5

Context: ...of tokens (string) in a single string."""         current_sub_tokens = []         out_string = ""         prev_is_spec...

[View in documentation](tokenization_siglip.py_docs.md)

### `do_lower_case`

Occurrences: 6

Context: ...h (in number of tokens) for model inputs.         do_lower_case (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_siglip.py_docs.md)

### `enable_sampling`

Occurrences: 1

Context: ...other things,             to set:              - `enable_sampling`: Enable subword regularization.             - `n...

[View in documentation](tokenization_siglip.py_docs.md)

### `eos_token`

Occurrences: 9

Context: ...ary necessary to instantiate a tokenizer.         eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_siglip.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  if len(token_ids) > 0 and token_ids[-1] == self.eos_token_id:             warnings.warn(                 f"Thi...

[View in documentation](tokenization_siglip.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_siglip.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s.import_utils import requires   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "sp...

[View in documentation](tokenization_siglip.py_docs.md)

### `get_piece_size`

Occurrences: 1

Context: ...ef vocab_size(self):         return self.sp_model.get_piece_size()      # Copied from transformers.models.t5.token...

[View in documentation](tokenization_siglip.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 3

Context: ...ransformers.models.t5.tokenization_t5.T5Tokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_siglip.py_docs.md)

### `get_spm_processor`

Occurrences: 2

Context: ...b_file = vocab_file          self.sp_model = self.get_spm_processor()         self.vocab_file = vocab_file          s...

[View in documentation](tokenization_siglip.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...ransformers.models.t5.tokenization_t5.T5Tokenizer.get_vocab     def get_vocab(self):         vocab = {self.co...

[View in documentation](tokenization_siglip.py_docs.md)

### `image_text`

Occurrences: 1

Context: ...32826f9e1b8fd277914f9c/big_vision/evaluators/proj/image_text/prompt_engineering.py#L94     def canonicalize_te...

[View in documentation](tokenization_siglip.py_docs.md)

### `import_protobuf`

Occurrences: 2

Context: ...ece as spm  from ...convert_slow_tokenizer import import_protobuf from ...tokenization_utils import PreTrainedToken...

[View in documentation](tokenization_siglip.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...s import logging, requires_backends from ...utils.import_utils import requires   logger = logging.get_logger(__n...

[View in documentation](tokenization_siglip.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_siglip.py_docs.md)

### `keep_punctuation_exact_string`

Occurrences: 6

Context: ...g.py#L94     def canonicalize_text(self, text, *, keep_punctuation_exact_string=None):         """Returns canonicalized `text` (p...

[View in documentation](tokenization_siglip.py_docs.md)

### `logging`

Occurrences: 2

Context: ..._utils_base import TextInput from ...utils import logging, requires_backends from ...utils.import_utils imp...

[View in documentation](tokenization_siglip.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_siglip.py_docs.md)

### `model_max_length`

Occurrences: 4

Context: ...operations for               BPE-dropout.         model_max_length (`int`, *optional*, defaults to 64):             ...

[View in documentation](tokenization_siglip.py_docs.md)

### `nbest_size`

Occurrences: 6

Context: ...g`: Enable subword regularization.             - `nbest_size`: Sampling parameters for unigram. Invalid for BP...

[View in documentation](tokenization_siglip.py_docs.md)

### `normalizer_spec`

Occurrences: 4

Context: ...l_pb2.ModelProto.FromString(sp_model)             normalizer_spec = model_pb2.NormalizerSpec()             normaliz...

[View in documentation](tokenization_siglip.py_docs.md)

### `out_string`

Occurrences: 5

Context: ...tring."""         current_sub_tokens = []         out_string = ""         prev_is_special = False         for ...

[View in documentation](tokenization_siglip.py_docs.md)

### `out_type`

Occurrences: 4

Context: ...: `self.sp_model.encode(f"{SPIECE_UNDERLINE}Hey", out_type = str)` will give `['H', 'e', 'y']` instead of `[...

[View in documentation](tokenization_siglip.py_docs.md)

### `out_vocab_file`

Occurrences: 5

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_siglip.py_docs.md)

### `pad_token`

Occurrences: 8

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_siglip.py_docs.md)

### `piece_to_id`

Occurrences: 1

Context: ... using the vocab."""         return self.sp_model.piece_to_id(token)      # Copied from transformers.models.t5....

[View in documentation](tokenization_siglip.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_siglip.py_docs.md)

### `prev_is_special`

Occurrences: 4

Context: ...t_sub_tokens = []         out_string = ""         prev_is_special = False         for token in tokens:             ...

[View in documentation](tokenization_siglip.py_docs.md)

### `prompt_engineering`

Occurrences: 1

Context: ...fd277914f9c/big_vision/evaluators/proj/image_text/prompt_engineering.py#L94     def canonicalize_text(self, text, *, k...

[View in documentation](tokenization_siglip.py_docs.md)

### `remove_punctuation`

Occurrences: 3

Context: ...     self.sp_model.Load(self.vocab_file)      def remove_punctuation(self, text: str) -> str:         return text.tran...

[View in documentation](tokenization_siglip.py_docs.md)

### `requires`

Occurrences: 2

Context: ...quires_backends from ...utils.import_utils import requires   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_siglip.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...se import TextInput from ...utils import logging, requires_backends from ...utils.import_utils import requires   logg...

[View in documentation](tokenization_siglip.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...zer.save_vocabulary     def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_siglip.py_docs.md)

### `save_vocabulary`

Occurrences: 2

Context: ...ransformers.models.t5.tokenization_t5.T5Tokenizer.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_siglip.py_docs.md)

### `sentencepiece`

Occurrences: 7

Context: ...yping import TYPE_CHECKING, Any, Optional  import sentencepiece as spm  from ...convert_slow_tokenizer import imp...

[View in documentation](tokenization_siglip.py_docs.md)

### `serialized_model_proto`

Occurrences: 1

Context: ...             content_spiece_model = self.sp_model.serialized_model_proto()                 fi.write(content_spiece_model) ...

[View in documentation](tokenization_siglip.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...t os import re import string import warnings from shutil import copyfile from typing import TYPE_CHECKING,...

[View in documentation](tokenization_siglip.py_docs.md)

### `sp_model`

Occurrences: 19

Context: ...       self.vocab_file = vocab_file          self.sp_model = self.get_spm_processor()         self.vocab_fil...

[View in documentation](tokenization_siglip.py_docs.md)

### `sp_model_kwargs`

Occurrences: 11

Context: ...nal special tokens used by the tokenizer.         sp_model_kwargs (`dict`, *optional*):             Will be passed ...

[View in documentation](tokenization_siglip.py_docs.md)

### `string`

Occurrences: 8

Context: ... for SigLIP model."""  import os import re import string import warnings from shutil import copyfile from ...

[View in documentation](tokenization_siglip.py_docs.md)

### `token_ids`

Occurrences: 5

Context: ...not_present     def _add_eos_if_not_present(self, token_ids: list[int]) -> list[int]:         """Do not add e...

[View in documentation](tokenization_siglip.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...ert_slow_tokenizer import import_protobuf from ...tokenization_utils import PreTrainedTokenizer from ...tokenization_u...

[View in documentation](tokenization_siglip.py_docs.md)

### `tokenization_utils_base`

Occurrences: 2

Context: ...nization_utils import PreTrainedTokenizer from ...tokenization_utils_base import AddedToken   if TYPE_CHECKING:     from .....

[View in documentation](tokenization_siglip.py_docs.md)

### `tokenize`

Occurrences: 2

Context: ...text = text.strip()          return text      def tokenize(self, text: "TextInput", add_special_tokens=False...

[View in documentation](tokenization_siglip.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer.__getstate__`

Occurrences: 1

Context: ...turn token_ids_0 + token_ids_1      # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer.__getstate__     def __getstate__(self):         state = self....

[View in documentation](tokenization_siglip.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer.__setstate__`

Occurrences: 1

Context: ..."] = None         return state      # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer.__setstate__     def __setstate__(self, d):         self.__dic...

[View in documentation](tokenization_siglip.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer._add_eos_if_not_present`

Occurrences: 1

Context: ...([0] * len(token_ids_1)) + [1]      # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer._add_eos_if_not_present     def _add_eos_if_not_present(self, token_ids: ...

[View in documentation](tokenization_siglip.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer._convert_id_to_token`

Occurrences: 1

Context: ...lf.sp_model.piece_to_id(token)      # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer._convert_id_to_token     def _convert_id_to_token(self, index):       ...

[View in documentation](tokenization_siglip.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer._convert_token_to_id`

Occurrences: 1

Context: ...f.unk_token_length else tokens      # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer._convert_token_to_id     def _convert_token_to_id(self, token):       ...

[View in documentation](tokenization_siglip.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer.build_inputs_with_special_tokens`

Occurrences: 1

Context: ...eos + token_ids_1 + eos) * [0]      # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(        ...

[View in documentation](tokenization_siglip.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer.create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...oken_ids + [self.eos_token_id]      # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer.create_token_type_ids_from_sequences     def create_token_type_ids_from_sequences(    ...

[View in documentation](tokenization_siglip.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer.get_special_tokens_mask`

Occurrences: 1

Context: ..._encoder)         return vocab      # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_siglip.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer.get_vocab`

Occurrences: 1

Context: ...self.sp_model.get_piece_size()      # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer.get_vocab     def get_vocab(self):         vocab = {self.co...

[View in documentation](tokenization_siglip.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer.save_vocabulary`

Occurrences: 1

Context: ...     return out_string.strip()      # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_siglip.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer.unk_token_length`

Occurrences: 1

Context: ...   return tokens      @property     # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer.unk_token_length     def unk_token_length(self):         return le...

[View in documentation](tokenization_siglip.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer.vocab_size`

Occurrences: 1

Context: ...return tokenizer      @property     # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer.vocab_size     def vocab_size(self):         return self.sp_...

[View in documentation](tokenization_siglip.py_docs.md)

### `typing`

Occurrences: 1

Context: ... import warnings from shutil import copyfile from typing import TYPE_CHECKING, Any, Optional  import sente...

[View in documentation](tokenization_siglip.py_docs.md)

### `unk_token`

Occurrences: 14

Context: ...):             The end of sequence token.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_siglip.py_docs.md)

### `unk_token_length`

Occurrences: 5

Context: ...ransformers.models.t5.tokenization_t5.T5Tokenizer.unk_token_length     def unk_token_length(self):         return le...

[View in documentation](tokenization_siglip.py_docs.md)

### `vocab_file`

Occurrences: 14

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "spiece.model"}   SPIECE_UNDERLINE = "▁"   @req...

[View in documentation](tokenization_siglip.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...lowercase the input when tokenizing.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_siglip.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ...ransformers.models.t5.tokenization_t5.T5Tokenizer.vocab_size     def vocab_size(self):         return self.sp_...

[View in documentation](tokenization_siglip.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...del."""  import os import re import string import warnings from shutil import copyfile from typing import TY...

[View in documentation](tokenization_siglip.py_docs.md)

