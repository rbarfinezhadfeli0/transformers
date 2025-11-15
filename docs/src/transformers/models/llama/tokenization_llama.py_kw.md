# Keywords: tokenization_llama.py

**File**: `src/transformers/models/llama/tokenization_llama.py`
**Keywords extracted**: 96

---

## Keyword Index

### `AddedToken`

Occurrences: 9

Context: ...import_protobuf from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging...

[View in documentation](tokenization_llama.py_docs.md)

### `FromString`

Occurrences: 1

Context: ...alse`)")             model = model_pb2.ModelProto.FromString(sp_model)             normalizer_spec = model_pb2...

[View in documentation](tokenization_llama.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... coding=utf-8 # Copyright 2022 EleutherAI and the HuggingFace Inc. team. All rights reserved. # # This code is ...

[View in documentation](tokenization_llama.py_docs.md)

### `IdToPiece`

Occurrences: 1

Context: ...using the vocab."""         token = self.sp_model.IdToPiece(index)         return token      def convert_toke...

[View in documentation](tokenization_llama.py_docs.md)

### `LlamaTokenizer`

Occurrences: 2

Context: ...ip   @requires(backends=("sentencepiece",)) class LlamaTokenizer(PreTrainedTokenizer):     """     Construct a Lla...

[View in documentation](tokenization_llama.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 4

Context: ...``python             >>> from transformers import LlamaTokenizerFast              >>> tokenizer = LlamaTokenizerFast.f...

[View in documentation](tokenization_llama.py_docs.md)

### `LoadFromSerializedProto`

Occurrences: 2

Context: ...= model.SerializeToString()             tokenizer.LoadFromSerializedProto(sp_model)         return tokenizer      def __get...

[View in documentation](tokenization_llama.py_docs.md)

### `MergeFrom`

Occurrences: 1

Context: ..._prefix = False             model.normalizer_spec.MergeFrom(normalizer_spec)             sp_model = model.Ser...

[View in documentation](tokenization_llama.py_docs.md)

### `ModelProto`

Occurrences: 1

Context: ....legacy = False`)")             model = model_pb2.ModelProto.FromString(sp_model)             normalizer_spec ...

[View in documentation](tokenization_llama.py_docs.md)

### `NormalizerSpec`

Occurrences: 1

Context: ...sp_model)             normalizer_spec = model_pb2.NormalizerSpec()             normalizer_spec.add_dummy_prefix = ...

[View in documentation](tokenization_llama.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...buf from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging from ...utils.import...

[View in documentation](tokenization_llama.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...__()` method. The [Python wrapper for             SentencePiece](https://github.com/google/sentencepiece/tree/mas...

[View in documentation](tokenization_llama.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 3

Context: ..., *optional*):             Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for      ...

[View in documentation](tokenization_llama.py_docs.md)

### `SerializeToString`

Occurrences: 1

Context: ...rom(normalizer_spec)             sp_model = model.SerializeToString()             tokenizer.LoadFromSerializedProto(s...

[View in documentation](tokenization_llama.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...os from shutil import copyfile from typing import TYPE_CHECKING, Any, Optional  import sentencepiece as spm  from...

[View in documentation](tokenization_llama.py_docs.md)

### `TextInput`

Occurrences: 2

Context: ...CKING:     from ...tokenization_utils_base import TextInput  logger = logging.get_logger(__name__)  VOCAB_FIL...

[View in documentation](tokenization_llama.py_docs.md)

### `__getstate__`

Occurrences: 1

Context: ...Proto(sp_model)         return tokenizer      def __getstate__(self):         state = self.__dict__.copy()      ...

[View in documentation](tokenization_llama.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...    Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for             Se...

[View in documentation](tokenization_llama.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ...lized_model_proto()         return state      def __setstate__(self, d):         self.__dict__.update(d)        ...

[View in documentation](tokenization_llama.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ... return self.sp_model.piece_to_id(token)      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_llama.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...ns) >= self.unk_token_length else tokens      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_llama.py_docs.md)

### `_tokenize`

Occurrences: 2

Context: ...ransformers.models.t5.tokenization_t5.T5Tokenizer._tokenize     def _tokenize(self, text, **kwargs):         ...

[View in documentation](tokenization_llama.py_docs.md)

### `add_bos_token`

Occurrences: 9

Context: ...perations for               BPE-dropout.          add_bos_token (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_llama.py_docs.md)

### `add_dummy_prefix`

Occurrences: 2

Context: ..._pb2.NormalizerSpec()             normalizer_spec.add_dummy_prefix = False             model.normalizer_spec.MergeFr...

[View in documentation](tokenization_llama.py_docs.md)

### `add_eos_token`

Occurrences: 9

Context: ...an `bos_token` at the start of sequences.         add_eos_token (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_llama.py_docs.md)

### `add_prefix_space`

Occurrences: 9

Context: ...ransformers/pull/24565) for more details.         add_prefix_space (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_llama.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...range(self.vocab_size)}         vocab.update(self.added_tokens_encoder)         return vocab      # Copied from transfor...

[View in documentation](tokenization_llama.py_docs.md)

### `all_special_tokens`

Occurrences: 2

Context: ...kens[0] == SPIECE_UNDERLINE and tokens[1] in self.all_special_tokens:             tokens = tokens[1:]         return t...

[View in documentation](tokenization_llama.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_llama.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_llama.py_docs.md)

### `bos_token`

Occurrences: 9

Context: ...set to be this             token instead.         bos_token (`str` or `tokenizers.AddedToken`, *optional*, de...

[View in documentation](tokenization_llama.py_docs.md)

### `bos_token_id`

Occurrences: 12

Context: ...ens(self, token_ids_0, token_ids_1=None):         bos_token_id = [self.bos_token_id] if self.add_bos_token else ...

[View in documentation](tokenization_llama.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...model)          return (out_vocab_file,)      def build_inputs_with_special_tokens(self, token_ids_0, token_ids_1=None):         bos...

[View in documentation](tokenization_llama.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 4

Context: ...d an `eos_token` at the end of sequences.         clean_up_tokenization_spaces (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_llama.py_docs.md)

### `content_spiece_model`

Occurrences: 2

Context: ...open(out_vocab_file, "wb") as fi:                 content_spiece_model = self.sp_model.serialized_model_proto()         ...

[View in documentation](tokenization_llama.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ..."Returns vocab as a dict"""         vocab = {self.convert_ids_to_tokens(i): i for i in range(self.vocab_size)}         vo...

[View in documentation](tokenization_llama.py_docs.md)

### `convert_slow_tokenizer`

Occurrences: 1

Context: ...y, Optional  import sentencepiece as spm  from ...convert_slow_tokenizer import import_protobuf from ...tokenization_utils...

[View in documentation](tokenization_llama.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...el.IdToPiece(index)         return token      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_llama.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...asses for LLaMA."""  import os from shutil import copyfile from typing import TYPE_CHECKING, Any, Optional  ...

[View in documentation](tokenization_llama.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...1))             + eos_token_id         )      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_llama.py_docs.md)

### `current_sub_tokens`

Occurrences: 5

Context: ...e:             tokens[0] = tokens[0][1:]          current_sub_tokens = []         out_string = ""         prev_is_spec...

[View in documentation](tokenization_llama.py_docs.md)

### `enable_sampling`

Occurrences: 1

Context: ...other things,             to set:              - `enable_sampling`: Enable subword regularization.             - `n...

[View in documentation](tokenization_llama.py_docs.md)

### `eos_token`

Occurrences: 9

Context: ... Can be used a sequence classifier token.         eos_token (`str` or `tokenizers.AddedToken`, *optional*, de...

[View in documentation](tokenization_llama.py_docs.md)

### `eos_token_id`

Occurrences: 12

Context: ...s_token_id] if self.add_bos_token else []         eos_token_id = [self.eos_token_id] if self.add_eos_token else ...

[View in documentation](tokenization_llama.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...ng      def save_vocabulary(self, save_directory, filename_prefix: Optional[str] = None) -> tuple[str]:         """...

[View in documentation](tokenization_llama.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...t              >>> tokenizer = LlamaTokenizerFast.from_pretrained("huggyllama/llama-7b", legacy=True, from_slow=Tru...

[View in documentation](tokenization_llama.py_docs.md)

### `from_slow`

Occurrences: 7

Context: ...pecial tokens.             Make sure to also set `from_slow` to `True`.             A simple example:        ...

[View in documentation](tokenization_llama.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ion_utils_base import TextInput  logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "to...

[View in documentation](tokenization_llama.py_docs.md)

### `get_piece_size`

Occurrences: 1

Context: ...eturns vocab size"""         return self.sp_model.get_piece_size()      def get_vocab(self):         """Returns vo...

[View in documentation](tokenization_llama.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 2

Context: ..._1 + eos_token_id          return output      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_llama.py_docs.md)

### `get_spm_processor`

Occurrences: 3

Context: ...efault_system_prompt         self.sp_model = self.get_spm_processor(kwargs.pop("from_slow", False))         self.add_...

[View in documentation](tokenization_llama.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...   return self.sp_model.get_piece_size()      def get_vocab(self):         """Returns vocab as a dict"""     ...

[View in documentation](tokenization_llama.py_docs.md)

### `import_protobuf`

Occurrences: 2

Context: ...ece as spm  from ...convert_slow_tokenizer import import_protobuf from ...tokenization_utils import AddedToken, Pre...

[View in documentation](tokenization_llama.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...enizer from ...utils import logging from ...utils.import_utils import requires   if TYPE_CHECKING:     from ...t...

[View in documentation](tokenization_llama.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_llama.py_docs.md)

### `logging`

Occurrences: 2

Context: ...edToken, PreTrainedTokenizer from ...utils import logging from ...utils.import_utils import requires   if T...

[View in documentation](tokenization_llama.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_llama.py_docs.md)

### `nbest_size`

Occurrences: 6

Context: ...g`: Enable subword regularization.             - `nbest_size`: Sampling parameters for unigram. Invalid for BP...

[View in documentation](tokenization_llama.py_docs.md)

### `normalizer_spec`

Occurrences: 4

Context: ...l_pb2.ModelProto.FromString(sp_model)             normalizer_spec = model_pb2.NormalizerSpec()             normaliz...

[View in documentation](tokenization_llama.py_docs.md)

### `out_string`

Occurrences: 6

Context: ...s[0][1:]          current_sub_tokens = []         out_string = ""         prev_is_special = False         for ...

[View in documentation](tokenization_llama.py_docs.md)

### `out_type`

Occurrences: 4

Context: ...: `self.sp_model.encode(f"{SPIECE_UNDERLINE}Hey", out_type = str)` will give         `['H', 'e', 'y']` inste...

[View in documentation](tokenization_llama.py_docs.md)

### `out_vocab_file`

Occurrences: 5

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_llama.py_docs.md)

### `pad_token`

Occurrences: 8

Context: ...):             The end of sequence token.         pad_token (`str` or `tokenizers.AddedToken`, *optional*):  ...

[View in documentation](tokenization_llama.py_docs.md)

### `piece_to_id`

Occurrences: 1

Context: ... using the vocab."""         return self.sp_model.piece_to_id(token)      def _convert_id_to_token(self, index)...

[View in documentation](tokenization_llama.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_llama.py_docs.md)

### `prev_is_special`

Occurrences: 5

Context: ...t_sub_tokens = []         out_string = ""         prev_is_special = False         for i, token in enumerate(tokens)...

[View in documentation](tokenization_llama.py_docs.md)

### `requires`

Occurrences: 2

Context: ... import logging from ...utils.import_utils import requires   if TYPE_CHECKING:     from ...tokenization_util...

[View in documentation](tokenization_llama.py_docs.md)

### `save_directory`

Occurrences: 5

Context: ... return out_string      def save_vocabulary(self, save_directory, filename_prefix: Optional[str] = None) -> tuple[...

[View in documentation](tokenization_llama.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...nt_sub_tokens)         return out_string      def save_vocabulary(self, save_directory, filename_prefix: Optional[s...

[View in documentation](tokenization_llama.py_docs.md)

### `sentencepiece`

Occurrences: 5

Context: ...yping import TYPE_CHECKING, Any, Optional  import sentencepiece as spm  from ...convert_slow_tokenizer import imp...

[View in documentation](tokenization_llama.py_docs.md)

### `serialized_model_proto`

Occurrences: 2

Context: ...e         state["sp_model_proto"] = self.sp_model.serialized_model_proto()         return state      def __setstate__(self...

[View in documentation](tokenization_llama.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...okenization classes for LLaMA."""  import os from shutil import copyfile from typing import TYPE_CHECKING,...

[View in documentation](tokenization_llama.py_docs.md)

### `sp_model`

Occurrences: 20

Context: ...m_prompt = use_default_system_prompt         self.sp_model = self.get_spm_processor(kwargs.pop("from_slow", ...

[View in documentation](tokenization_llama.py_docs.md)

### `sp_model_kwargs`

Occurrences: 9

Context: ...attention mechanisms or loss computation.         sp_model_kwargs (`dict[str, Any]`, `Optional`, *optional*):      ...

[View in documentation](tokenization_llama.py_docs.md)

### `sp_model_proto`

Occurrences: 2

Context: ...)         state["sp_model"] = None         state["sp_model_proto"] = self.sp_model.serialized_model_proto()       ...

[View in documentation](tokenization_llama.py_docs.md)

### `spaces_between_special_tokens`

Occurrences: 4

Context: ...t system prompt for Llama should be used.         spaces_between_special_tokens (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_llama.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...ert_slow_tokenizer import import_protobuf from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...ut...

[View in documentation](tokenization_llama.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...s import requires   if TYPE_CHECKING:     from ...tokenization_utils_base import TextInput  logger = logging.get_logger(__n...

[View in documentation](tokenization_llama.py_docs.md)

### `tokenize`

Occurrences: 4

Context: ...ransformers.models.t5.tokenization_t5.T5Tokenizer.tokenize     def tokenize(self, text: "TextInput", **kwarg...

[View in documentation](tokenization_llama.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...True`:             ```python             >>> from transformers import LlamaTokenizerFast              >>> tokeni...

[View in documentation](tokenization_llama.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer._tokenize`

Occurrences: 1

Context: ...kens[1:]         return tokens      # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer._tokenize     def _tokenize(self, text, **kwargs):         ...

[View in documentation](tokenization_llama.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer.get_spm_processor`

Occurrences: 1

Context: ...l.encode(str(self.unk_token)))      # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer.get_spm_processor     def get_spm_processor(self, from_slow=False):...

[View in documentation](tokenization_llama.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer.tokenize`

Occurrences: 1

Context: ..._encoder)         return vocab      # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer.tokenize     def tokenize(self, text: "TextInput", **kwarg...

[View in documentation](tokenization_llama.py_docs.md)

### `typing`

Occurrences: 1

Context: ...A."""  import os from shutil import copyfile from typing import TYPE_CHECKING, Any, Optional  import sente...

[View in documentation](tokenization_llama.py_docs.md)

### `unk_token`

Occurrences: 14

Context: ...             Path to the vocabulary file.         unk_token (`str` or `tokenizers.AddedToken`, *optional*, de...

[View in documentation](tokenization_llama.py_docs.md)

### `unk_token_length`

Occurrences: 4

Context: ...       **kwargs,         )      @property     def unk_token_length(self):         return len(self.sp_model.encode(st...

[View in documentation](tokenization_llama.py_docs.md)

### `use_default_system_prompt`

Occurrences: 6

Context: ... artifacts like             extra spaces.         use_default_system_prompt (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_llama.py_docs.md)

### `vocab_file`

Occurrences: 12

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "tokenizer.model"}  SPIECE_UNDERLINE = "▁"  B_I...

[View in documentation](tokenization_llama.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...o make sure it's taken into account.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_llama.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...Proto(self.sp_model_proto)      @property     def vocab_size(self):         """Returns vocab size"""         r...

[View in documentation](tokenization_llama.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...en          if legacy is None:             logger.warning_once(                 f"You are using the default lega...

[View in documentation](tokenization_llama.py_docs.md)

