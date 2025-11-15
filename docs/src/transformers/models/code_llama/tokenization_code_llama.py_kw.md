# Keywords: tokenization_code_llama.py

**File**: `src/transformers/models/code_llama/tokenization_code_llama.py`
**Keywords extracted**: 108

---

## Keyword Index

### `AddedToken`

Occurrences: 4

Context: ...import_protobuf from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging...

[View in documentation](tokenization_code_llama.py_docs.md)

### `CodeLlama`

Occurrences: 4

Context: ...zer(PreTrainedTokenizer):     """     Construct a CodeLlama tokenizer. Based on byte-level Byte-Pair-Encoding...

[View in documentation](tokenization_code_llama.py_docs.md)

### `CodeLlamaTokenizer`

Occurrences: 2

Context: ...on   @requires(backends=("sentencepiece",)) class CodeLlamaTokenizer(PreTrainedTokenizer):     """     Construct a Cod...

[View in documentation](tokenization_code_llama.py_docs.md)

### `FromString`

Occurrences: 1

Context: ...otobuf()             model = model_pb2.ModelProto.FromString(sp_model)             normalizer_spec = model_pb2...

[View in documentation](tokenization_code_llama.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 MetaAI and the HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](tokenization_code_llama.py_docs.md)

### `IdToPiece`

Occurrences: 1

Context: ...using the vocab."""         token = self.sp_model.IdToPiece(index)         return token      def convert_toke...

[View in documentation](tokenization_code_llama.py_docs.md)

### `LlamaTokenizer`

Occurrences: 7

Context: ...from transformers.models.llama.tokenization_llama.LlamaTokenizer.get_vocab     def get_vocab(self):         """Ret...

[View in documentation](tokenization_code_llama.py_docs.md)

### `LoadFromSerializedProto`

Occurrences: 2

Context: ...= model.SerializeToString()             tokenizer.LoadFromSerializedProto(sp_model)         return tokenizer      @property...

[View in documentation](tokenization_code_llama.py_docs.md)

### `MergeFrom`

Occurrences: 1

Context: ..._prefix = False             model.normalizer_spec.MergeFrom(normalizer_spec)             sp_model = model.Ser...

[View in documentation](tokenization_code_llama.py_docs.md)

### `ModelProto`

Occurrences: 1

Context: ...= import_protobuf()             model = model_pb2.ModelProto.FromString(sp_model)             normalizer_spec ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `NormalizerSpec`

Occurrences: 1

Context: ...sp_model)             normalizer_spec = model_pb2.NormalizerSpec()             normalizer_spec.add_dummy_prefix = ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...buf from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging, requires_backends f...

[View in documentation](tokenization_code_llama.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...__()` method. The [Python wrapper for             SentencePiece](https://github.com/google/sentencepiece/tree/mas...

[View in documentation](tokenization_code_llama.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 3

Context: ..., *optional*):             Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for      ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `SerializeToString`

Occurrences: 1

Context: ...rom(normalizer_spec)             sp_model = model.SerializeToString()             tokenizer.LoadFromSerializedProto(s...

[View in documentation](tokenization_code_llama.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...elf.middle_id, self.suffix_id):             raise ValueError(                 "The input either includes a `pr...

[View in documentation](tokenization_code_llama.py_docs.md)

### `__getstate__`

Occurrences: 1

Context: ...1 + eos_token_id)          return output      def __getstate__(self):         state = self.__dict__.copy()      ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...    Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for             Se...

[View in documentation](tokenization_code_llama.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ...lized_model_proto()         return state      def __setstate__(self, d):         self.__dict__ = d         self....

[View in documentation](tokenization_code_llama.py_docs.md)

### `_convert_id_to_token`

Occurrences: 2

Context: ...rs.models.llama.tokenization_llama.LlamaTokenizer._convert_id_to_token     def _convert_id_to_token(self, index):       ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `_convert_token_to_id`

Occurrences: 2

Context: ...rs.models.llama.tokenization_llama.LlamaTokenizer._convert_token_to_id     def _convert_token_to_id(self, token):       ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `_tokenize`

Occurrences: 3

Context: ...      return tokens          prefix_tokens = self._tokenize(prefix)  # prefix has an extra `SPIECE_UNDERLINE`...

[View in documentation](tokenization_code_llama.py_docs.md)

### `add_bos_token`

Occurrences: 9

Context: ...operations for               BPE-dropout.         add_bos_token (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `add_dummy_prefix`

Occurrences: 2

Context: ..._pb2.NormalizerSpec()             normalizer_spec.add_dummy_prefix = False             model.normalizer_spec.MergeFr...

[View in documentation](tokenization_code_llama.py_docs.md)

### `add_eos_token`

Occurrences: 9

Context: ...sequence token at the start of sequences.         add_eos_token (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...range(self.vocab_size)}         vocab.update(self.added_tokens_encoder)         return vocab      def tokenize(self, pre...

[View in documentation](tokenization_code_llama.py_docs.md)

### `additional_special_tokens`

Occurrences: 7

Context: ... not to clean up the tokenization spaces.         additional_special_tokens (`list[str]`, *optional*):             Additional...

[View in documentation](tokenization_code_llama.py_docs.md)

### `all_special_tokens`

Occurrences: 2

Context: ...kens[0] == SPIECE_UNDERLINE and tokens[1] in self.all_special_tokens:                 tokens = tokens[1:]             ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_code_llama.py_docs.md)

### `bos_token`

Occurrences: 8

Context: ...set to be this             token instead.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `bos_token_id`

Occurrences: 12

Context: ...ens(self, token_ids_0, token_ids_1=None):         bos_token_id = [self.bos_token_id] if self.add_bos_token else ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...rs.models.llama.tokenization_llama.LlamaTokenizer.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(self, to...

[View in documentation](tokenization_code_llama.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 4

Context: ...f sequence token at the end of sequences.         clean_up_tokenization_spaces (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `content_spiece_model`

Occurrences: 2

Context: ...open(out_vocab_file, "wb") as fi:                 content_spiece_model = self.sp_model.serialized_model_proto()         ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ..."Returns vocab as a dict"""         vocab = {self.convert_ids_to_tokens(i): i for i in range(self.vocab_size)}         vo...

[View in documentation](tokenization_code_llama.py_docs.md)

### `convert_slow_tokenizer`

Occurrences: 1

Context: ...y, Optional  import sentencepiece as spm  from ...convert_slow_tokenizer import import_protobuf from ...tokenization_utils...

[View in documentation](tokenization_code_llama.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 4

Context: ...None:             return None         return self.convert_tokens_to_ids(self.prefix_token)      @property     def middle_...

[View in documentation](tokenization_code_llama.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...el.IdToPiece(index)         return token      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ... for Code LLaMA."""  import os from shutil import copyfile from typing import Any, Optional  import sentence...

[View in documentation](tokenization_code_llama.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 2

Context: ...rs.models.llama.tokenization_llama.LlamaTokenizer.create_token_type_ids_from_sequences     def create_token_type_ids_from_sequences(    ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `current_sub_tokens`

Occurrences: 5

Context: ...):             tokens[0] = tokens[0][1:]          current_sub_tokens = []         out_string = ""         for _, token...

[View in documentation](tokenization_code_llama.py_docs.md)

### `enable_sampling`

Occurrences: 1

Context: ...other things,             to set:              - `enable_sampling`: Enable subword regularization.             - `n...

[View in documentation](tokenization_code_llama.py_docs.md)

### `eos_token`

Occurrences: 8

Context: ... Can be used a sequence classifier token.         eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `eos_token_id`

Occurrences: 12

Context: ...s_token_id] if self.add_bos_token else []         eos_token_id = [self.eos_token_id] if self.add_eos_token else ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `eot_id`

Occurrences: 1

Context: ...    return self._eot_token      @property     def eot_id(self):         if self._eot_token is None:       ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `eot_token`

Occurrences: 8

Context: ...         Suffix token used for infilling.         eot_token (`str`, *optional*, defaults to `"▁<EOT>"`):     ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...ary     def save_vocabulary(self, save_directory, filename_prefix: Optional[str] = None) -> tuple[str]:         """...

[View in documentation](tokenization_code_llama.py_docs.md)

### `fill_token`

Occurrences: 10

Context: ...    End of text token used for infilling.         fill_token (`str`, *optional*, defaults to `"<FILL_ME>"`):  ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s.import_utils import requires   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "to...

[View in documentation](tokenization_code_llama.py_docs.md)

### `get_piece_size`

Occurrences: 1

Context: ...eturns vocab size"""         return self.sp_model.get_piece_size()      # Copied from transformers.models.llama.to...

[View in documentation](tokenization_code_llama.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 3

Context: ...rs.models.llama.tokenization_llama.LlamaTokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_code_llama.py_docs.md)

### `get_spm_processor`

Occurrences: 2

Context: ...first = suffix_first         self.sp_model = self.get_spm_processor()          super().__init__(             bos_toke...

[View in documentation](tokenization_code_llama.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...rs.models.llama.tokenization_llama.LlamaTokenizer.get_vocab     def get_vocab(self):         """Returns vocab...

[View in documentation](tokenization_code_llama.py_docs.md)

### `import_protobuf`

Occurrences: 2

Context: ...ece as spm  from ...convert_slow_tokenizer import import_protobuf from ...tokenization_utils import AddedToken, Pre...

[View in documentation](tokenization_code_llama.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...s import logging, requires_backends from ...utils.import_utils import requires   logger = logging.get_logger(__n...

[View in documentation](tokenization_code_llama.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_code_llama.py_docs.md)

### `logging`

Occurrences: 2

Context: ...edToken, PreTrainedTokenizer from ...utils import logging, requires_backends from ...utils.import_utils imp...

[View in documentation](tokenization_code_llama.py_docs.md)

### `middle_id`

Occurrences: 2

Context: ... return self._middle_token      @property     def middle_id(self):         if self._middle_token is None:    ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `middle_token`

Occurrences: 10

Context: ...         Prefix token used for infilling.         middle_token (`str`, *optional*, defaults to `"▁<MID>"`):     ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_code_llama.py_docs.md)

### `nbest_size`

Occurrences: 6

Context: ...g`: Enable subword regularization.             - `nbest_size`: Sampling parameters for unigram. Invalid for BP...

[View in documentation](tokenization_code_llama.py_docs.md)

### `normalizer_spec`

Occurrences: 4

Context: ...l_pb2.ModelProto.FromString(sp_model)             normalizer_spec = model_pb2.NormalizerSpec()             normaliz...

[View in documentation](tokenization_code_llama.py_docs.md)

### `out_string`

Occurrences: 4

Context: ...s[0][1:]          current_sub_tokens = []         out_string = ""         for _, token in enumerate(tokens):  ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `out_type`

Occurrences: 4

Context: ...: `self.sp_model.encode(f"{SPIECE_UNDERLINE}Hey", out_type = str)` will give         `['H', 'e', 'y']` inste...

[View in documentation](tokenization_code_llama.py_docs.md)

### `out_vocab_file`

Occurrences: 5

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_code_llama.py_docs.md)

### `piece_to_id`

Occurrences: 1

Context: ... using the vocab."""         return self.sp_model.piece_to_id(token)      # Copied from transformers.models.lla...

[View in documentation](tokenization_code_llama.py_docs.md)

### `prefix_id`

Occurrences: 2

Context: ... return self._prefix_token      @property     def prefix_id(self):         if self._prefix_token is None:    ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `prefix_token`

Occurrences: 10

Context: ... is the `sep_token`.              </Tip>          prefix_token (`str`, *optional*, defaults to `"▁<PRE>"`):     ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `prefix_tokens`

Occurrences: 3

Context: ...s = tokens[1:]             return tokens          prefix_tokens = self._tokenize(prefix)  # prefix has an extra `...

[View in documentation](tokenization_code_llama.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_code_llama.py_docs.md)

### `requires`

Occurrences: 2

Context: ...quires_backends from ...utils.import_utils import requires   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_code_llama.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...PreTrainedTokenizer from ...utils import logging, requires_backends from ...utils.import_utils import requires   logg...

[View in documentation](tokenization_code_llama.py_docs.md)

### `save_directory`

Occurrences: 5

Context: ...zer.save_vocabulary     def save_vocabulary(self, save_directory, filename_prefix: Optional[str] = None) -> tuple[...

[View in documentation](tokenization_code_llama.py_docs.md)

### `save_vocabulary`

Occurrences: 2

Context: ...rs.models.llama.tokenization_llama.LlamaTokenizer.save_vocabulary     def save_vocabulary(self, save_directory, fil...

[View in documentation](tokenization_code_llama.py_docs.md)

### `sentencepiece`

Occurrences: 5

Context: ...copyfile from typing import Any, Optional  import sentencepiece as spm  from ...convert_slow_tokenizer import imp...

[View in documentation](tokenization_code_llama.py_docs.md)

### `sep_token`

Occurrences: 1

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          prefix_token (`str...

[View in documentation](tokenization_code_llama.py_docs.md)

### `serialized_model_proto`

Occurrences: 2

Context: ...             content_spiece_model = self.sp_model.serialized_model_proto()                 fi.write(content_spiece_model) ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...zation classes for Code LLaMA."""  import os from shutil import copyfile from typing import Any, Optional ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `sp_model`

Occurrences: 20

Context: ...    self.suffix_first = suffix_first         self.sp_model = self.get_spm_processor()          super().__ini...

[View in documentation](tokenization_code_llama.py_docs.md)

### `sp_model_kwargs`

Occurrences: 9

Context: ...hould be formatted with the suffix first.         sp_model_kwargs (`dict`, *optional*):             Will be passed ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `sp_model_proto`

Occurrences: 2

Context: ...)         state["sp_model"] = None         state["sp_model_proto"] = self.sp_model.serialized_model_proto()       ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `suffix_first`

Occurrences: 12

Context: ... the input between the prefix and suffix.         suffix_first (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `suffix_id`

Occurrences: 2

Context: ... return self._suffix_token      @property     def suffix_id(self):         if self._suffix_token is None:    ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `suffix_token`

Occurrences: 10

Context: ...         Middle token used for infilling.         suffix_token (`str`, *optional*, defaults to `"▁<SUF>"`):     ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `suffix_tokens`

Occurrences: 3

Context: ...s not support `infilling`."             )         suffix_tokens = self._tokenize(suffix)  # make sure CodeLlama s...

[View in documentation](tokenization_code_llama.py_docs.md)

### `tokenization_llama`

Occurrences: 7

Context: ...ze()      # Copied from transformers.models.llama.tokenization_llama.LlamaTokenizer.get_vocab     def get_vocab(self):...

[View in documentation](tokenization_code_llama.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...ert_slow_tokenizer import import_protobuf from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...ut...

[View in documentation](tokenization_code_llama.py_docs.md)

### `tokenize`

Occurrences: 2

Context: ...ded_tokens_encoder)         return vocab      def tokenize(self, prefix, suffix=None, suffix_first=False, **...

[View in documentation](tokenization_code_llama.py_docs.md)

### `tokenizer_config`

Occurrences: 1

Context: ....co/meta-llama/CodeLlama-7b-Instruct-hf/blob/main/tokenizer_config.json)     which supports prompt infilling.      A...

[View in documentation](tokenization_code_llama.py_docs.md)

### `transformers.models.llama.tokenization_llama.LlamaTokenizer._convert_id_to_token`

Occurrences: 1

Context: ...lf.sp_model.piece_to_id(token)      # Copied from transformers.models.llama.tokenization_llama.LlamaTokenizer._convert_id_to_token     def _convert_id_to_token(self, index):       ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `transformers.models.llama.tokenization_llama.LlamaTokenizer._convert_token_to_id`

Occurrences: 1

Context: ...f.unk_token_length else tokens      # Copied from transformers.models.llama.tokenization_llama.LlamaTokenizer._convert_token_to_id     def _convert_token_to_id(self, token):       ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `transformers.models.llama.tokenization_llama.LlamaTokenizer.build_inputs_with_special_tokens`

Occurrences: 1

Context: ...      return (out_vocab_file,)      # Copied from transformers.models.llama.tokenization_llama.LlamaTokenizer.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(self, to...

[View in documentation](tokenization_code_llama.py_docs.md)

### `transformers.models.llama.tokenization_llama.LlamaTokenizer.create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...      + eos_token_id         )      # Copied from transformers.models.llama.tokenization_llama.LlamaTokenizer.create_token_type_ids_from_sequences     def create_token_type_ids_from_sequences(    ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `transformers.models.llama.tokenization_llama.LlamaTokenizer.get_special_tokens_mask`

Occurrences: 1

Context: ...oken_id          return output      # Copied from transformers.models.llama.tokenization_llama.LlamaTokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_code_llama.py_docs.md)

### `transformers.models.llama.tokenization_llama.LlamaTokenizer.get_vocab`

Occurrences: 1

Context: ...self.sp_model.get_piece_size()      # Copied from transformers.models.llama.tokenization_llama.LlamaTokenizer.get_vocab     def get_vocab(self):         """Returns vocab...

[View in documentation](tokenization_code_llama.py_docs.md)

### `transformers.models.llama.tokenization_llama.LlamaTokenizer.save_vocabulary`

Occurrences: 1

Context: ...ens)         return out_string      # Copied from transformers.models.llama.tokenization_llama.LlamaTokenizer.save_vocabulary     def save_vocabulary(self, save_directory, fil...

[View in documentation](tokenization_code_llama.py_docs.md)

### `typing`

Occurrences: 1

Context: ...A."""  import os from shutil import copyfile from typing import Any, Optional  import sentencepiece as spm...

[View in documentation](tokenization_code_llama.py_docs.md)

### `unk_token`

Occurrences: 14

Context: ...             Path to the vocabulary file.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `unk_token_length`

Occurrences: 4

Context: ...       **kwargs,         )      @property     def unk_token_length(self):         return len(self.sp_model.encode(st...

[View in documentation](tokenization_code_llama.py_docs.md)

### `use_default_system_prompt`

Occurrences: 6

Context: ...nal special tokens used by the tokenizer.         use_default_system_prompt (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_code_llama.py_docs.md)

### `vocab_file`

Occurrences: 11

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "tokenizer.model"}  SPIECE_UNDERLINE = "▁"  B_I...

[View in documentation](tokenization_code_llama.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...tem prompt for Llama should be used.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_code_llama.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...ens_to_ids(self.eot_token)      @property     def vocab_size(self):         """Returns vocab size"""         r...

[View in documentation](tokenization_code_llama.py_docs.md)

