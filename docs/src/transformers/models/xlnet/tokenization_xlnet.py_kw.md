# Keywords: tokenization_xlnet.py

**File**: `src/transformers/models/xlnet/tokenization_xlnet.py`
**Keywords extracted**: 83

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ...cepiece as spm  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import SPIECE_...

[View in documentation](tokenization_xlnet.py_docs.md)

### `EncodeAsPieces`

Occurrences: 1

Context: ...git():                 cur_pieces = self.sp_model.EncodeAsPieces(piece[:-1].replace(SPIECE_UNDERLINE, ""))        ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...in and Carnegie Mellon University Authors and the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_xlnet.py_docs.md)

### `IdToPiece`

Occurrences: 1

Context: ... using the vocab."""         return self.sp_model.IdToPiece(index)      def convert_tokens_to_string(self, to...

[View in documentation](tokenization_xlnet.py_docs.md)

### `PieceToId`

Occurrences: 1

Context: ... using the vocab."""         return self.sp_model.PieceToId(token)      def _convert_id_to_token(self, index)...

[View in documentation](tokenization_xlnet.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...pm  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import SPIECE_UNDERLINE, logging fr...

[View in documentation](tokenization_xlnet.py_docs.md)

### `SPIECE_UNDERLINE`

Occurrences: 5

Context: ...edToken, PreTrainedTokenizer from ...utils import SPIECE_UNDERLINE, logging from ...utils.import_utils import requir...

[View in documentation](tokenization_xlnet.py_docs.md)

### `SentencePiece`

Occurrences: 4

Context: ...  """     Construct an XLNet tokenizer. Based on [SentencePiece](https://github.com/google/sentencepiece).      T...

[View in documentation](tokenization_xlnet.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 4

Context: ..., *optional*):             Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for      ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `XLNetTokenizer`

Occurrences: 2

Context: ... 4   @requires(backends=("sentencepiece",)) class XLNetTokenizer(PreTrainedTokenizer):     """     Construct an XL...

[View in documentation](tokenization_xlnet.py_docs.md)

### `__getstate__`

Occurrences: 1

Context: ...ded_tokens_encoder)         return vocab      def __getstate__(self):         state = self.__dict__.copy()      ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...    Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for             Se...

[View in documentation](tokenization_xlnet.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ...["sp_model"] = None         return state      def __setstate__(self, d):         self.__dict__ = d          # fo...

[View in documentation](tokenization_xlnet.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...   return self.sp_model.PieceToId(token)      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...append(piece)          return new_pieces      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_xlnet.py_docs.md)

### `_decode`

Occurrences: 1

Context: ..., " ").strip()         return out_string      def _decode(         self,         token_ids: list[int],     ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ... outputs.lower()          return outputs      def _tokenize(self, text: str) -> list[str]:         """Tokeniz...

[View in documentation](tokenization_xlnet.py_docs.md)

### `added_tokens_encoder`

Occurrences: 2

Context: ...range(self.vocab_size)}         vocab.update(self.added_tokens_encoder)         return vocab      def __getstate__(self)...

[View in documentation](tokenization_xlnet.py_docs.md)

### `additional_special_tokens`

Occurrences: 4

Context: ...oken which the model will try to predict.         additional_special_tokens (`list[str]`, *optional*, defaults to `['<eop>', ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `all_special_ids`

Occurrences: 1

Context: ...         if skip_special_tokens and token in self.all_special_ids:                 continue             if token in...

[View in documentation](tokenization_xlnet.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ... Whether to keep accents when tokenizing.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...xt         else:             return text      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_xlnet.py_docs.md)

### `clean_text`

Occurrences: 2

Context: ...     if clean_up_tokenization_spaces:             clean_text = self.clean_up_tokenization(text)             re...

[View in documentation](tokenization_xlnet.py_docs.md)

### `clean_up_tokenization`

Occurrences: 1

Context: ...okenization_spaces:             clean_text = self.clean_up_tokenization(text)             return clean_text         else:...

[View in documentation](tokenization_xlnet.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 6

Context: ...       skip_special_tokens: bool = False,         clean_up_tokenization_spaces: Optional[bool] = None,         spaces_between_sp...

[View in documentation](tokenization_xlnet.py_docs.md)

### `cls_segment_id`

Occurrences: 3

Context: ...    """         sep = [self.sep_token_id]         cls_segment_id = [2]          if token_ids_1 is None:           ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ...g of             sequence. The token used is the `cls_token`.              </Tip>          eos_token (`str`, ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...    sep = [self.sep_token_id]         cls = [self.cls_token_id]         if token_ids_1 is None:             retu...

[View in documentation](tokenization_xlnet.py_docs.md)

### `content_spiece_model`

Occurrences: 2

Context: ...open(out_vocab_file, "wb") as fi:                 content_spiece_model = self.sp_model.serialized_model_proto()         ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 2

Context: ...)      def get_vocab(self):         vocab = {self.convert_ids_to_tokens(i): i for i in range(self.vocab_size)}         vo...

[View in documentation](tokenization_xlnet.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 3

Context: ...   return self.sp_model.IdToPiece(index)      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...  import os import unicodedata from shutil import copyfile from typing import Any, Optional  import sentence...

[View in documentation](tokenization_xlnet.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...return ([0] * len(token_ids_0)) + [1, 1]      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_xlnet.py_docs.md)

### `cur_pieces`

Occurrences: 9

Context: ...] == "," and piece[-2].isdigit():                 cur_pieces = self.sp_model.EncodeAsPieces(piece[:-1].replace...

[View in documentation](tokenization_xlnet.py_docs.md)

### `current_sub_text`

Occurrences: 7

Context: ...ormers/issues/1133         sub_texts = []         current_sub_text = []         for token in filtered_tokens:       ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `do_lower_case`

Occurrences: 7

Context: ...ary necessary to instantiate a tokenizer.         do_lower_case (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `enable_sampling`

Occurrences: 1

Context: ...other things,             to set:              - `enable_sampling`: Enable subword regularization.             - `n...

[View in documentation](tokenization_xlnet.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ... is the `cls_token`.              </Tip>          eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `filtered_tokens`

Occurrences: 2

Context: ...wargs.pop("use_source_tokenizer", False)          filtered_tokens = self.convert_ids_to_tokens(token_ids, skip_spec...

[View in documentation](tokenization_xlnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s.import_utils import requires   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "sp...

[View in documentation](tokenization_xlnet.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 2

Context: ...en_ids_0 + sep + token_ids_1 + sep + cls      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_xlnet.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...self):         return len(self.sp_model)      def get_vocab(self):         vocab = {self.convert_ids_to_token...

[View in documentation](tokenization_xlnet.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...ls import SPIECE_UNDERLINE, logging from ...utils.import_utils import requires   logger = logging.get_logger(__n...

[View in documentation](tokenization_xlnet.py_docs.md)

### `keep_accents`

Occurrences: 7

Context: ...cess spaces before and after the string).         keep_accents (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `mask_token`

Occurrences: 8

Context: ... sequence when built with special tokens.         mask_token (`str`, *optional*, defaults to `"<mask>"`):     ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_xlnet.py_docs.md)

### `nbest_size`

Occurrences: 6

Context: ...g`: Enable subword regularization.             - `nbest_size`: Sampling parameters for unigram. Invalid for BP...

[View in documentation](tokenization_xlnet.py_docs.md)

### `new_pieces`

Occurrences: 4

Context: ... self.sp_model.encode(text, out_type=str)         new_pieces = []         for piece in pieces:             if ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `out_string`

Occurrences: 2

Context: ...ngs for sub-words) in a single string."""         out_string = "".join(tokens).replace(SPIECE_UNDERLINE, " ")....

[View in documentation](tokenization_xlnet.py_docs.md)

### `out_type`

Occurrences: 1

Context: ...text)         pieces = self.sp_model.encode(text, out_type=str)         new_pieces = []         for piece in...

[View in documentation](tokenization_xlnet.py_docs.md)

### `out_vocab_file`

Occurrences: 5

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_xlnet.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ... of a sequence built with special tokens.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     padding_side = "left"      def __init__(         self,        ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_xlnet.py_docs.md)

### `preprocess_text`

Occurrences: 2

Context: ...     self.sp_model.Load(self.vocab_file)      def preprocess_text(self, inputs):         if self.remove_space:     ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `remove_space`

Occurrences: 7

Context: ...r to lowercase the input when tokenizing.         remove_space (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `requires`

Occurrences: 2

Context: ...ERLINE, logging from ...utils.import_utils import requires   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_xlnet.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...] + cls_segment_id      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_xlnet.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...oken_ids_1 + sep) * [1] + cls_segment_id      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_xlnet.py_docs.md)

### `sentencepiece`

Occurrences: 5

Context: ...copyfile from typing import Any, Optional  import sentencepiece as spm  from ...tokenization_utils import AddedTo...

[View in documentation](tokenization_xlnet.py_docs.md)

### `sep_token`

Occurrences: 5

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          unk_token (`str`, ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `sep_token_id`

Occurrences: 2

Context: ...e special tokens.         """         sep = [self.sep_token_id]         cls = [self.cls_token_id]         if tok...

[View in documentation](tokenization_xlnet.py_docs.md)

### `serialized_model_proto`

Occurrences: 1

Context: ...             content_spiece_model = self.sp_model.serialized_model_proto()                 fi.write(content_spiece_model) ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...LNet model."""  import os import unicodedata from shutil import copyfile from typing import Any, Optional ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `skip_special_tokens`

Occurrences: 4

Context: ...      self,         token_ids: list[int],         skip_special_tokens: bool = False,         clean_up_tokenization_spac...

[View in documentation](tokenization_xlnet.py_docs.md)

### `sp_model`

Occurrences: 12

Context: ...            BPE-dropout.      Attributes:         sp_model (`SentencePieceProcessor`):             The *Sent...

[View in documentation](tokenization_xlnet.py_docs.md)

### `sp_model_kwargs`

Occurrences: 11

Context: ...nal special tokens used by the tokenizer.         sp_model_kwargs (`dict`, *optional*):             Will be passed ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `spaces_between_special_tokens`

Occurrences: 1

Context: ...kenization_spaces: Optional[bool] = None,         spaces_between_special_tokens: bool = True,         **kwargs,     ) -> str:    ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `sub_texts`

Occurrences: 5

Context: ....com/huggingface/transformers/issues/1133         sub_texts = []         current_sub_text = []         for to...

[View in documentation](tokenization_xlnet.py_docs.md)

### `token_ids`

Occurrences: 2

Context: ...ut_string      def _decode(         self,         token_ids: list[int],         skip_special_tokens: bool = F...

[View in documentation](tokenization_xlnet.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...y, Optional  import sentencepiece as spm  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...ut...

[View in documentation](tokenization_xlnet.py_docs.md)

### `typing`

Occurrences: 1

Context: ...port unicodedata from shutil import copyfile from typing import Any, Optional  import sentencepiece as spm...

[View in documentation](tokenization_xlnet.py_docs.md)

### `unicodedata`

Occurrences: 3

Context: ...ion classes for XLNet model."""  import os import unicodedata from shutil import copyfile from typing import An...

[View in documentation](tokenization_xlnet.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ... is the `sep_token`.              </Tip>          unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `use_source_tokenizer`

Occurrences: 1

Context: ...  self._decode_use_source_tokenizer = kwargs.pop("use_source_tokenizer", False)          filtered_tokens = self.convert_...

[View in documentation](tokenization_xlnet.py_docs.md)

### `vocab_file`

Occurrences: 12

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "spiece.model"}   # Segments (not really needed...

[View in documentation](tokenization_xlnet.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...conversion (string, tokens and IDs).     """      vocab_files_names = VOCAB_FILES_NAMES     padding_side = "left"    ...

[View in documentation](tokenization_xlnet.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...elf._pad_token_type_id = 3      @property     def vocab_size(self):         return len(self.sp_model)      def...

[View in documentation](tokenization_xlnet.py_docs.md)

