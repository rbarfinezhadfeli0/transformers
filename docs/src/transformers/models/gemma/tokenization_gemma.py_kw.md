# Keywords: tokenization_gemma.py

**File**: `src/transformers/models/gemma/tokenization_gemma.py`
**Keywords extracted**: 80

---

## Keyword Index

### `AddedToken`

Occurrences: 9

Context: ...cepiece as spm  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging...

[View in documentation](tokenization_gemma.py_docs.md)

### `GemmaTokenizer`

Occurrences: 2

Context: ...▁"   @requires(backends=("sentencepiece",)) class GemmaTokenizer(PreTrainedTokenizer):     """     Construct a Gem...

[View in documentation](tokenization_gemma.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2024 Google Inc. HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](tokenization_gemma.py_docs.md)

### `IdToPiece`

Occurrences: 1

Context: ...using the vocab."""         token = self.sp_model.IdToPiece(index)         return token      def convert_toke...

[View in documentation](tokenization_gemma.py_docs.md)

### `LoadFromSerializedProto`

Occurrences: 1

Context: ...sor(**self.sp_model_kwargs)         self.sp_model.LoadFromSerializedProto(self.sp_model_proto)      @property     def vocab...

[View in documentation](tokenization_gemma.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...pm  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging from ...utils.import...

[View in documentation](tokenization_gemma.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...__()` method. The [Python wrapper for             SentencePiece](https://github.com/google/sentencepiece/tree/mas...

[View in documentation](tokenization_gemma.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 3

Context: ..., *optional*):             Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for      ...

[View in documentation](tokenization_gemma.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...os from shutil import copyfile from typing import TYPE_CHECKING, Any, Optional  import sentencepiece as spm  from...

[View in documentation](tokenization_gemma.py_docs.md)

### `TextInput`

Occurrences: 4

Context: ...CKING:     from ...tokenization_utils_base import TextInput  logger = logging.get_logger(__name__)  VOCAB_FIL...

[View in documentation](tokenization_gemma.py_docs.md)

### `__getstate__`

Occurrences: 1

Context: ..._tokens,             **kwargs,         )      def __getstate__(self):         state = self.__dict__.copy()      ...

[View in documentation](tokenization_gemma.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...    Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for             Se...

[View in documentation](tokenization_gemma.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ...lized_model_proto()         return state      def __setstate__(self, d):         self.__dict__.update(d)        ...

[View in documentation](tokenization_gemma.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ... return self.sp_model.piece_to_id(token)      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_gemma.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...self.sp_model.encode(text, out_type=str)      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_gemma.py_docs.md)

### `_decode`

Occurrences: 1

Context: ...1 + eos_token_id)          return output      def _decode(         self,         token_ids: list[int],     ...

[View in documentation](tokenization_gemma.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ... return super().tokenize(text, **kwargs)      def _tokenize(self, text, **kwargs):         """         Args: ...

[View in documentation](tokenization_gemma.py_docs.md)

### `add_bos_token`

Occurrences: 9

Context: ...perations for               BPE-dropout.          add_bos_token (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_gemma.py_docs.md)

### `add_eos_token`

Occurrences: 9

Context: ...an `bos_token` at the start of sequences.         add_eos_token (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_gemma.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...range(self.vocab_size)}         vocab.update(self.added_tokens_encoder)         return vocab      def tokenize(self, tex...

[View in documentation](tokenization_gemma.py_docs.md)

### `all_special_ids`

Occurrences: 1

Context: ...           if skip_special_tokens and ids in self.all_special_ids:                 continue             if ids in s...

[View in documentation](tokenization_gemma.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_gemma.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_gemma.py_docs.md)

### `bos_token`

Occurrences: 9

Context: ...set to be this             token instead.         bos_token (`str` or `tokenizers.AddedToken`, *optional*, de...

[View in documentation](tokenization_gemma.py_docs.md)

### `bos_token_id`

Occurrences: 12

Context: ...ens(self, token_ids_0, token_ids_1=None):         bos_token_id = [self.bos_token_id] if self.add_bos_token else ...

[View in documentation](tokenization_gemma.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...model)          return (out_vocab_file,)      def build_inputs_with_special_tokens(self, token_ids_0, token_ids_1=None):         bos...

[View in documentation](tokenization_gemma.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 4

Context: ...d an `eos_token` at the end of sequences.         clean_up_tokenization_spaces (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_gemma.py_docs.md)

### `content_spiece_model`

Occurrences: 2

Context: ...open(out_vocab_file, "wb") as fi:                 content_spiece_model = self.sp_model.serialized_model_proto()         ...

[View in documentation](tokenization_gemma.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ..."Returns vocab as a dict"""         vocab = {self.convert_ids_to_tokens(i): i for i in range(self.vocab_size)}         vo...

[View in documentation](tokenization_gemma.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...el.IdToPiece(index)         return token      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_gemma.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...s under the License. import os from shutil import copyfile from typing import TYPE_CHECKING, Any, Optional  ...

[View in documentation](tokenization_gemma.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...1))             + eos_token_id         )      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_gemma.py_docs.md)

### `current_sub_text`

Occurrences: 7

Context: ...rgs,     ) -> str:         sub_texts = []         current_sub_text = []         for ids in token_ids:             if...

[View in documentation](tokenization_gemma.py_docs.md)

### `current_sub_tokens`

Occurrences: 5

Context: ...of tokens (string) in a single string."""         current_sub_tokens = []         out_string = ""         for token in...

[View in documentation](tokenization_gemma.py_docs.md)

### `enable_sampling`

Occurrences: 1

Context: ...other things,             to set:              - `enable_sampling`: Enable subword regularization.             - `n...

[View in documentation](tokenization_gemma.py_docs.md)

### `eos_token`

Occurrences: 9

Context: ... Can be used a sequence classifier token.         eos_token (`str` or `tokenizers.AddedToken`, *optional*, de...

[View in documentation](tokenization_gemma.py_docs.md)

### `eos_token_id`

Occurrences: 12

Context: ...s_token_id] if self.add_bos_token else []         eos_token_id = [self.eos_token_id] if self.add_eos_token else ...

[View in documentation](tokenization_gemma.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...ng      def save_vocabulary(self, save_directory, filename_prefix: Optional[str] = None) -> tuple[str]:         """...

[View in documentation](tokenization_gemma.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ion_utils_base import TextInput  logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "to...

[View in documentation](tokenization_gemma.py_docs.md)

### `get_piece_size`

Occurrences: 1

Context: ...eturns vocab size"""         return self.sp_model.get_piece_size()      def get_vocab(self):         """Returns vo...

[View in documentation](tokenization_gemma.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 2

Context: ..._1 + eos_token_id          return output      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_gemma.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...   return self.sp_model.get_piece_size()      def get_vocab(self):         """Returns vocab as a dict"""     ...

[View in documentation](tokenization_gemma.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...enizer from ...utils import logging from ...utils.import_utils import requires   if TYPE_CHECKING:     from ...t...

[View in documentation](tokenization_gemma.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_gemma.py_docs.md)

### `logging`

Occurrences: 2

Context: ...edToken, PreTrainedTokenizer from ...utils import logging from ...utils.import_utils import requires   if T...

[View in documentation](tokenization_gemma.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_gemma.py_docs.md)

### `modular_gemma`

Occurrences: 2

Context: ...ally generated from src/transformers/models/gemma/modular_gemma.py. #               Do NOT edit this file manuall...

[View in documentation](tokenization_gemma.py_docs.md)

### `nbest_size`

Occurrences: 6

Context: ...g`: Enable subword regularization.             - `nbest_size`: Sampling parameters for unigram. Invalid for BP...

[View in documentation](tokenization_gemma.py_docs.md)

### `out_string`

Occurrences: 4

Context: ...tring."""         current_sub_tokens = []         out_string = ""         for token in tokens:             # m...

[View in documentation](tokenization_gemma.py_docs.md)

### `out_type`

Occurrences: 1

Context: ...    """         return self.sp_model.encode(text, out_type=str)      def _convert_token_to_id(self, token): ...

[View in documentation](tokenization_gemma.py_docs.md)

### `out_vocab_file`

Occurrences: 5

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_gemma.py_docs.md)

### `pad_token`

Occurrences: 8

Context: ...):             The end of sequence token.         pad_token (`str` or `tokenizers.AddedToken`, *optional*, de...

[View in documentation](tokenization_gemma.py_docs.md)

### `piece_to_id`

Occurrences: 1

Context: ... using the vocab."""         return self.sp_model.piece_to_id(token)      def _convert_id_to_token(self, index)...

[View in documentation](tokenization_gemma.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_gemma.py_docs.md)

### `requires`

Occurrences: 2

Context: ... import logging from ...utils.import_utils import requires   if TYPE_CHECKING:     from ...tokenization_util...

[View in documentation](tokenization_gemma.py_docs.md)

### `save_directory`

Occurrences: 5

Context: ... return out_string      def save_vocabulary(self, save_directory, filename_prefix: Optional[str] = None) -> tuple[...

[View in documentation](tokenization_gemma.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...nt_sub_tokens)         return out_string      def save_vocabulary(self, save_directory, filename_prefix: Optional[s...

[View in documentation](tokenization_gemma.py_docs.md)

### `sentencepiece`

Occurrences: 4

Context: ...yping import TYPE_CHECKING, Any, Optional  import sentencepiece as spm  from ...tokenization_utils import AddedTo...

[View in documentation](tokenization_gemma.py_docs.md)

### `serialized_model_proto`

Occurrences: 2

Context: ...e         state["sp_model_proto"] = self.sp_model.serialized_model_proto()         return state      def __setstate__(self...

[View in documentation](tokenization_gemma.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...d # limitations under the License. import os from shutil import copyfile from typing import TYPE_CHECKING,...

[View in documentation](tokenization_gemma.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...      self,         token_ids: list[int],         skip_special_tokens: bool = False,         spaces_between_special_tok...

[View in documentation](tokenization_gemma.py_docs.md)

### `sp_model`

Occurrences: 15

Context: ...m_prompt = use_default_system_prompt         self.sp_model = spm.SentencePieceProcessor(**self.sp_model_kwar...

[View in documentation](tokenization_gemma.py_docs.md)

### `sp_model_kwargs`

Occurrences: 9

Context: ...attention mechanisms or loss computation.         sp_model_kwargs (`dict[str, Any]`, `Optional`, *optional*):      ...

[View in documentation](tokenization_gemma.py_docs.md)

### `sp_model_proto`

Occurrences: 2

Context: ...)         state["sp_model"] = None         state["sp_model_proto"] = self.sp_model.serialized_model_proto()       ...

[View in documentation](tokenization_gemma.py_docs.md)

### `spaces_between_special_tokens`

Occurrences: 6

Context: ...t system prompt for Gemma should be used.         spaces_between_special_tokens (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_gemma.py_docs.md)

### `sub_texts`

Occurrences: 9

Context: ... = False,         **kwargs,     ) -> str:         sub_texts = []         current_sub_text = []         for id...

[View in documentation](tokenization_gemma.py_docs.md)

### `token_ids`

Occurrences: 2

Context: ...rn output      def _decode(         self,         token_ids: list[int],         skip_special_tokens: bool = F...

[View in documentation](tokenization_gemma.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...y, Optional  import sentencepiece as spm  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...ut...

[View in documentation](tokenization_gemma.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...s import requires   if TYPE_CHECKING:     from ...tokenization_utils_base import TextInput  logger = logging.get_logger(__n...

[View in documentation](tokenization_gemma.py_docs.md)

### `tokenize`

Occurrences: 2

Context: ...ded_tokens_encoder)         return vocab      def tokenize(self, text: "TextInput", **kwargs) -> list[str]: ...

[View in documentation](tokenization_gemma.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense. import os from shutil import copyfile from typing import TYPE_CHECKING, Any, Optional  import sente...

[View in documentation](tokenization_gemma.py_docs.md)

### `unk_token`

Occurrences: 8

Context: ...             Path to the vocabulary file.         unk_token (`str` or `tokenizers.AddedToken`, *optional*, de...

[View in documentation](tokenization_gemma.py_docs.md)

### `use_default_system_prompt`

Occurrences: 6

Context: ... artifacts like             extra spaces.         use_default_system_prompt (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_gemma.py_docs.md)

### `vocab_file`

Occurrences: 11

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "tokenizer.model"}  SPIECE_UNDERLINE = "▁"   @r...

[View in documentation](tokenization_gemma.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...o add spaces between special tokens.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_gemma.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...Proto(self.sp_model_proto)      @property     def vocab_size(self):         """Returns vocab size"""         r...

[View in documentation](tokenization_gemma.py_docs.md)

