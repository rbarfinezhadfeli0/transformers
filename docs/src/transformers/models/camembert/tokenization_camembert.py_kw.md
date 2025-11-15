# Keywords: tokenization_camembert.py

**File**: `src/transformers/models/camembert/tokenization_camembert.py`
**Keywords extracted**: 72

---

## Keyword Index

### `AddedToken`

Occurrences: 7

Context: ...cepiece as spm  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging...

[View in documentation](tokenization_camembert.py_docs.md)

### `CamembertTokenizer`

Occurrences: 2

Context: ...▁"   @requires(backends=("sentencepiece",)) class CamembertTokenizer(PreTrainedTokenizer):     """     Adapted from [`...

[View in documentation](tokenization_camembert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...in and Carnegie Mellon University Authors and the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_camembert.py_docs.md)

### `IdToPiece`

Occurrences: 1

Context: ... using the vocab."""         return self.sp_model.IdToPiece(index - self.fairseq_offset)      def convert_tok...

[View in documentation](tokenization_camembert.py_docs.md)

### `PieceToId`

Occurrences: 2

Context: ... point to the unk token.         if self.sp_model.PieceToId(token) == 0:             # Convert sentence piece...

[View in documentation](tokenization_camembert.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...pm  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging from ...utils.import...

[View in documentation](tokenization_camembert.py_docs.md)

### `RobertaTokenizer`

Occurrences: 1

Context: ...(PreTrainedTokenizer):     """     Adapted from [`RobertaTokenizer`] and [`XLNetTokenizer`]. Construct a CamemBERT t...

[View in documentation](tokenization_camembert.py_docs.md)

### `SentencePiece`

Occurrences: 4

Context: ...]. Construct a CamemBERT tokenizer. Based on     [SentencePiece](https://github.com/google/sentencepiece).      T...

[View in documentation](tokenization_camembert.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 4

Context: ..., *optional*):             Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for      ...

[View in documentation](tokenization_camembert.py_docs.md)

### `__getstate__`

Occurrences: 1

Context: ...okens)         return out_string.strip()      def __getstate__(self):         state = self.__dict__.copy()      ...

[View in documentation](tokenization_camembert.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...    Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for             Se...

[View in documentation](tokenization_camembert.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ...["sp_model"] = None         return state      def __setstate__(self, d):         self.__dict__ = d          # fo...

[View in documentation](tokenization_camembert.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ..._offset + self.sp_model.PieceToId(token)      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_camembert.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...self.sp_model.encode(text, out_type=str)      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_camembert.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...ded_tokens_encoder)         return vocab      def _tokenize(self, text: str) -> list[str]:         return sel...

[View in documentation](tokenization_camembert.py_docs.md)

### `added_tokens_decoder`

Occurrences: 2

Context: ...to make sure `"<unk>NOTUSED"` is here         if "added_tokens_decoder" in kwargs:             # this is the only class ...

[View in documentation](tokenization_camembert.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...+ self.fairseq_offset)}         vocab.update(self.added_tokens_encoder)         return vocab      def _tokenize(self, te...

[View in documentation](tokenization_camembert.py_docs.md)

### `additional_special_tokens`

Occurrences: 4

Context: ...oken which the model will try to predict.         additional_special_tokens (`list[str]`, *optional*, defaults to `['<s>NOTUS...

[View in documentation](tokenization_camembert.py_docs.md)

### `all_special_tokens`

Occurrences: 1

Context: ... sentencepiece model             if token in self.all_special_tokens:                 if not prev_is_special:         ...

[View in documentation](tokenization_camembert.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_camembert.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_camembert.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...ary necessary to instantiate a tokenizer.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_camembert.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...model)          return (out_vocab_file,)      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_camembert.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ...g of             sequence. The token used is the `cls_token`.              </Tip>          eos_token (`str`, ...

[View in documentation](tokenization_camembert.py_docs.md)

### `cls_token_id`

Occurrences: 3

Context: ... if token_ids_1 is None:             return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls ...

[View in documentation](tokenization_camembert.py_docs.md)

### `content_spiece_model`

Occurrences: 2

Context: ...open(out_vocab_file, "wb") as fi:                 content_spiece_model = self.sp_model.serialized_model_proto()         ...

[View in documentation](tokenization_camembert.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...)      def get_vocab(self):         vocab = {self.convert_ids_to_tokens(i): i for i in range(self.vocab_size + self.fairs...

[View in documentation](tokenization_camembert.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...l.IdToPiece(index - self.fairseq_offset)      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_camembert.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...Camembert model."""  import os from shutil import copyfile from typing import Any, Optional  import sentence...

[View in documentation](tokenization_camembert.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 1

Context: ... [1, 1] + ([0] * len(token_ids_1)) + [1]      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_camembert.py_docs.md)

### `current_sub_tokens`

Occurrences: 5

Context: ...utputs do not match between fast and slow         current_sub_tokens = []         out_string = ""         prev_is_spec...

[View in documentation](tokenization_camembert.py_docs.md)

### `enable_sampling`

Occurrences: 1

Context: ...other things,             to set:              - `enable_sampling`: Enable subword regularization.             - `n...

[View in documentation](tokenization_camembert.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ... is the `cls_token`.              </Tip>          eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_camembert.py_docs.md)

### `fairseq_offset`

Occurrences: 4

Context: ...>NOTUSED", special=True),         }          self.fairseq_offset = 4  # 3 tokens are newly added, but the offset s...

[View in documentation](tokenization_camembert.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_camembert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s.import_utils import requires   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "se...

[View in documentation](tokenization_camembert.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 2

Context: ...en_ids_0 + sep + sep + token_ids_1 + sep      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_camembert.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...nning.         return len(self.sp_model)      def get_vocab(self):         vocab = {self.convert_ids_to_token...

[View in documentation](tokenization_camembert.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...enizer from ...utils import logging from ...utils.import_utils import requires   logger = logging.get_logger(__n...

[View in documentation](tokenization_camembert.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_camembert.py_docs.md)

### `logging`

Occurrences: 2

Context: ...edToken, PreTrainedTokenizer from ...utils import logging from ...utils.import_utils import requires   logg...

[View in documentation](tokenization_camembert.py_docs.md)

### `mask_token`

Occurrences: 8

Context: ... batching sequences of different lengths.         mask_token (`str`, *optional*, defaults to `"<mask>"`):     ...

[View in documentation](tokenization_camembert.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_camembert.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_camembert.py_docs.md)

### `nbest_size`

Occurrences: 6

Context: ...g`: Enable subword regularization.             - `nbest_size`: Sampling parameters for unigram. Invalid for BP...

[View in documentation](tokenization_camembert.py_docs.md)

### `out_string`

Occurrences: 5

Context: ... and slow         current_sub_tokens = []         out_string = ""         prev_is_special = False         for ...

[View in documentation](tokenization_camembert.py_docs.md)

### `out_type`

Occurrences: 1

Context: ...t[str]:         return self.sp_model.encode(text, out_type=str)      def _convert_token_to_id(self, token): ...

[View in documentation](tokenization_camembert.py_docs.md)

### `out_vocab_file`

Occurrences: 5

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_camembert.py_docs.md)

### `pad_token`

Occurrences: 7

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_camembert.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_camembert.py_docs.md)

### `prev_is_special`

Occurrences: 4

Context: ...t_sub_tokens = []         out_string = ""         prev_is_special = False         for token in tokens:             ...

[View in documentation](tokenization_camembert.py_docs.md)

### `requires`

Occurrences: 3

Context: ... import logging from ...utils.import_utils import requires   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_camembert.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...d(self.vocab_file)      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_camembert.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...     self.sp_model.Load(self.vocab_file)      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_camembert.py_docs.md)

### `sentencepiece`

Occurrences: 8

Context: ...copyfile from typing import Any, Optional  import sentencepiece as spm  from ...tokenization_utils import AddedTo...

[View in documentation](tokenization_camembert.py_docs.md)

### `sep_token`

Occurrences: 5

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          sep_token (`str`, ...

[View in documentation](tokenization_camembert.py_docs.md)

### `sep_token_id`

Occurrences: 3

Context: ... return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls = [self.cls_token_id]         sep = ...

[View in documentation](tokenization_camembert.py_docs.md)

### `serialized_model_proto`

Occurrences: 1

Context: ...             content_spiece_model = self.sp_model.serialized_model_proto()                 fi.write(content_spiece_model) ...

[View in documentation](tokenization_camembert.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...n classes for Camembert model."""  import os from shutil import copyfile from typing import Any, Optional ...

[View in documentation](tokenization_camembert.py_docs.md)

### `sp_model`

Occurrences: 15

Context: ...            BPE-dropout.      Attributes:         sp_model (`SentencePieceProcessor`):             The *Sent...

[View in documentation](tokenization_camembert.py_docs.md)

### `sp_model_kwargs`

Occurrences: 11

Context: ...nal special tokens used by the tokenizer.         sp_model_kwargs (`dict`, *optional*):             Will be passed ...

[View in documentation](tokenization_camembert.py_docs.md)

### `that`

Occurrences: 11

Context: ...ncepiece) file (generally has a *.spm* extension) that             contains the vocabulary necessary to ...

[View in documentation](tokenization_camembert.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...y, Optional  import sentencepiece as spm  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...ut...

[View in documentation](tokenization_camembert.py_docs.md)

### `typing`

Occurrences: 1

Context: ...l."""  import os from shutil import copyfile from typing import Any, Optional  import sentencepiece as spm...

[View in documentation](tokenization_camembert.py_docs.md)

### `unk_token`

Occurrences: 7

Context: ... sequence when built with special tokens.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_camembert.py_docs.md)

### `unk_token_id`

Occurrences: 1

Context: ...o fairseq unk token index             return self.unk_token_id         return self.fairseq_offset + self.sp_mode...

[View in documentation](tokenization_camembert.py_docs.md)

### `vocab_file`

Occurrences: 12

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "sentencepiece.bpe.model"}   SPIECE_UNDERLINE =...

[View in documentation](tokenization_camembert.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...conversion (string, tokens and IDs).     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_camembert.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...       **kwargs,         )      @property     def vocab_size(self):         # The length of the vocabulary wit...

[View in documentation](tokenization_camembert.py_docs.md)

