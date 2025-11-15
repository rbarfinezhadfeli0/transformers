# Keywords: tokenization_big_bird.py

**File**: `src/transformers/models/big_bird/tokenization_big_bird.py`
**Keywords extracted**: 83

---

## Keyword Index

### `AddedToken`

Occurrences: 8

Context: ...cepiece as spm  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging...

[View in documentation](tokenization_big_bird.py_docs.md)

### `AlbertTokenizer`

Occurrences: 1

Context: ...om transformers.models.albert.tokenization_albert.AlbertTokenizer.convert_tokens_to_string     def convert_tokens_t...

[View in documentation](tokenization_big_bird.py_docs.md)

### `BigBird`

Occurrences: 2

Context: ...ns under the License. """Tokenization classes for BigBird."""  import os import re from shutil import copyf...

[View in documentation](tokenization_big_bird.py_docs.md)

### `BigBirdTokenizer`

Occurrences: 2

Context: ..."}   @requires(backends=("sentencepiece",)) class BigBirdTokenizer(PreTrainedTokenizer):     """     Construct a Big...

[View in documentation](tokenization_big_bird.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ng=utf-8 # Copyright 2021 Google Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_big_bird.py_docs.md)

### `IdToPiece`

Occurrences: 1

Context: ...using the vocab."""         token = self.sp_model.IdToPiece(index)         return token      # Copied from tr...

[View in documentation](tokenization_big_bird.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...pm  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging from ...utils.import...

[View in documentation](tokenization_big_bird.py_docs.md)

### `SentencePiece`

Occurrences: 3

Context: ... """     Construct a BigBird tokenizer. Based on [SentencePiece](https://github.com/google/sentencepiece).      T...

[View in documentation](tokenization_big_bird.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 3

Context: ..., *optional*):             Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for      ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `__getstate__`

Occurrences: 1

Context: ...ded_tokens_encoder)         return vocab      def __getstate__(self):         state = self.__dict__.copy()      ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...    Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for             Se...

[View in documentation](tokenization_big_bird.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ...["sp_model"] = None         return state      def __setstate__(self, d):         self.__dict__ = d          # fo...

[View in documentation](tokenization_big_bird.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ... return self.sp_model.piece_to_id(token)      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...self.sp_model.encode(text, out_type=str)      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_big_bird.py_docs.md)

### `_decode`

Occurrences: 1

Context: ...okens)         return out_string.strip()      def _decode(         self,         token_ids: list[int],     ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...     self.sp_model.Load(self.vocab_file)      def _tokenize(self, text: str) -> list[str]:         """Take as...

[View in documentation](tokenization_big_bird.py_docs.md)

### `added_tokens_encoder`

Occurrences: 2

Context: ...range(self.vocab_size)}         vocab.update(self.added_tokens_encoder)         return vocab      def __getstate__(self)...

[View in documentation](tokenization_big_bird.py_docs.md)

### `all_special_ids`

Occurrences: 1

Context: ...         if skip_special_tokens and token in self.all_special_ids:                 continue             if token in...

[View in documentation](tokenization_big_bird.py_docs.md)

### `all_special_tokens`

Occurrences: 1

Context: ... sentencepiece model             if token in self.all_special_tokens:                 if not prev_is_special:         ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     prefix_tokens: list[int] = []      def __in...

[View in documentation](tokenization_big_bird.py_docs.md)

### `bos_token`

Occurrences: 8

Context: ...set to be this             token instead.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...model)          return (out_vocab_file,)      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_big_bird.py_docs.md)

### `clean_text`

Occurrences: 2

Context: ...     if clean_up_tokenization_spaces:             clean_text = self.clean_up_tokenization(text)             re...

[View in documentation](tokenization_big_bird.py_docs.md)

### `clean_up_tokenization`

Occurrences: 1

Context: ...okenization_spaces:             clean_text = self.clean_up_tokenization(text)             return clean_text         else:...

[View in documentation](tokenization_big_bird.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 6

Context: ...       skip_special_tokens: bool = False,         clean_up_tokenization_spaces: Optional[bool] = None,         spaces_between_sp...

[View in documentation](tokenization_big_bird.py_docs.md)

### `cls_token`

Occurrences: 8

Context: ...oken which the model will try to predict.         cls_token (`str`, *optional*, defaults to `"[CLS]"`):      ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `cls_token_id`

Occurrences: 2

Context: ... if token_ids_1 is None:             return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `content_spiece_model`

Occurrences: 2

Context: ...open(out_vocab_file, "wb") as fi:                 content_spiece_model = self.sp_model.serialized_model_proto()         ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 2

Context: ...)      def get_vocab(self):         vocab = {self.convert_ids_to_tokens(i): i for i in range(self.vocab_size)}         vo...

[View in documentation](tokenization_big_bird.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 4

Context: ...models.albert.tokenization_albert.AlbertTokenizer.convert_tokens_to_string     def convert_tokens_to_string(self, tokens):  ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...gBird."""  import os import re from shutil import copyfile from typing import Any, Optional  import sentence...

[View in documentation](tokenization_big_bird.py_docs.md)

### `current_sub_text`

Occurrences: 7

Context: ...ormers/issues/1133         sub_texts = []         current_sub_text = []         for token in filtered_tokens:       ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `current_sub_tokens`

Occurrences: 5

Context: ...of tokens (string) in a single string."""         current_sub_tokens = []         out_string = ""         prev_is_spec...

[View in documentation](tokenization_big_bird.py_docs.md)

### `enable_sampling`

Occurrences: 1

Context: ...other things,             to set:              - `enable_sampling`: Enable subword regularization.             - `n...

[View in documentation](tokenization_big_bird.py_docs.md)

### `eos_token`

Occurrences: 8

Context: ...             The begin of sequence token.         eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `filtered_tokens`

Occurrences: 2

Context: ...wargs.pop("use_source_tokenizer", False)          filtered_tokens = self.convert_ids_to_tokens(token_ids, skip_spec...

[View in documentation](tokenization_big_bird.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s.import_utils import requires   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "sp...

[View in documentation](tokenization_big_bird.py_docs.md)

### `get_piece_size`

Occurrences: 1

Context: ...ef vocab_size(self):         return self.sp_model.get_piece_size()      def get_vocab(self):         vocab = {self...

[View in documentation](tokenization_big_bird.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 2

Context: ... + token_ids_0 + sep + token_ids_1 + sep      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_big_bird.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...   return self.sp_model.get_piece_size()      def get_vocab(self):         vocab = {self.convert_ids_to_token...

[View in documentation](tokenization_big_bird.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...enizer from ...utils import logging from ...utils.import_utils import requires   logger = logging.get_logger(__n...

[View in documentation](tokenization_big_bird.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     prefix_tokens: list[int] ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `logging`

Occurrences: 2

Context: ...edToken, PreTrainedTokenizer from ...utils import logging from ...utils.import_utils import requires   logg...

[View in documentation](tokenization_big_bird.py_docs.md)

### `mask_token`

Occurrences: 8

Context: ... of a sequence built with special tokens.         mask_token (`str`, *optional*, defaults to `"[MASK]"`):     ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     prefix_toke...

[View in documentation](tokenization_big_bird.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_big_bird.py_docs.md)

### `nbest_size`

Occurrences: 6

Context: ...g`: Enable subword regularization.             - `nbest_size`: Sampling parameters for unigram. Invalid for BP...

[View in documentation](tokenization_big_bird.py_docs.md)

### `out_string`

Occurrences: 5

Context: ...tring."""         current_sub_tokens = []         out_string = ""         prev_is_special = False         for ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `out_type`

Occurrences: 1

Context: ...ords"""         return self.sp_model.encode(text, out_type=str)      def _convert_token_to_id(self, token): ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `out_vocab_file`

Occurrences: 5

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_big_bird.py_docs.md)

### `pad_token`

Occurrences: 8

Context: ...):             The end of sequence token.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `piece_to_id`

Occurrences: 1

Context: ... using the vocab."""         return self.sp_model.piece_to_id(token)      def _convert_id_to_token(self, index)...

[View in documentation](tokenization_big_bird.py_docs.md)

### `prefix_tokens`

Occurrences: 1

Context: ...input_names = ["input_ids", "attention_mask"]     prefix_tokens: list[int] = []      def __init__(         self, ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_big_bird.py_docs.md)

### `prev_is_special`

Occurrences: 4

Context: ...t_sub_tokens = []         out_string = ""         prev_is_special = False         for token in tokens:             ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `requires`

Occurrences: 2

Context: ... import logging from ...utils.import_utils import requires   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_big_bird.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...       return text      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_big_bird.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...xt         else:             return text      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_big_bird.py_docs.md)

### `sentencepiece`

Occurrences: 6

Context: ...copyfile from typing import Any, Optional  import sentencepiece as spm  from ...tokenization_utils import AddedTo...

[View in documentation](tokenization_big_bird.py_docs.md)

### `sep_token`

Occurrences: 8

Context: ... batching sequences of different lengths.         sep_token (`str`, *optional*, defaults to `"[SEP]"`):      ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `sep_token_id`

Occurrences: 2

Context: ... return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls = [self.cls_token_id]         sep = ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `serialized_model_proto`

Occurrences: 1

Context: ...             content_spiece_model = self.sp_model.serialized_model_proto()                 fi.write(content_spiece_model) ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...classes for BigBird."""  import os import re from shutil import copyfile from typing import Any, Optional ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `skip_special_tokens`

Occurrences: 4

Context: ...      self,         token_ids: list[int],         skip_special_tokens: bool = False,         clean_up_tokenization_spac...

[View in documentation](tokenization_big_bird.py_docs.md)

### `sp_model`

Occurrences: 12

Context: ...       self.vocab_file = vocab_file          self.sp_model = spm.SentencePieceProcessor(**self.sp_model_kwar...

[View in documentation](tokenization_big_bird.py_docs.md)

### `sp_model_kwargs`

Occurrences: 11

Context: ... sequence when built with special tokens.         sp_model_kwargs (`dict`, *optional*):             Will be passed ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `spaces_between_special_tokens`

Occurrences: 2

Context: ...kenization_spaces: Optional[bool] = None,         spaces_between_special_tokens: bool = True,         **kwargs,     ) -> str:    ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `sub_texts`

Occurrences: 6

Context: ....com/huggingface/transformers/issues/1133         sub_texts = []         current_sub_text = []         for to...

[View in documentation](tokenization_big_bird.py_docs.md)

### `token_ids`

Occurrences: 2

Context: ...g.strip()      def _decode(         self,         token_ids: list[int],         skip_special_tokens: bool = F...

[View in documentation](tokenization_big_bird.py_docs.md)

### `tokenization_albert`

Occurrences: 1

Context: ...ken      # Copied from transformers.models.albert.tokenization_albert.AlbertTokenizer.convert_tokens_to_string     def ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...y, Optional  import sentencepiece as spm  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...ut...

[View in documentation](tokenization_big_bird.py_docs.md)

### `transformers.models.albert.tokenization_albert.AlbertTokenizer.convert_tokens_to_string`

Occurrences: 1

Context: ...ce(index)         return token      # Copied from transformers.models.albert.tokenization_albert.AlbertTokenizer.convert_tokens_to_string     def convert_tokens_to_string(self, tokens):  ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ort os import re from shutil import copyfile from typing import Any, Optional  import sentencepiece as spm...

[View in documentation](tokenization_big_bird.py_docs.md)

### `unk_token`

Occurrences: 8

Context: ...ary necessary to instantiate a tokenizer.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_big_bird.py_docs.md)

### `use_source_tokenizer`

Occurrences: 1

Context: ...  self._decode_use_source_tokenizer = kwargs.pop("use_source_tokenizer", False)          filtered_tokens = self.convert_...

[View in documentation](tokenization_big_bird.py_docs.md)

### `vocab_file`

Occurrences: 12

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "spiece.model"}   @requires(backends=("sentence...

[View in documentation](tokenization_big_bird.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...tions for               BPE-dropout.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_big_bird.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...       **kwargs,         )      @property     def vocab_size(self):         return self.sp_model.get_piece_siz...

[View in documentation](tokenization_big_bird.py_docs.md)

