# Keywords: tokenization_rembert.py

**File**: `src/transformers/models/rembert/tokenization_rembert.py`
**Keywords extracted**: 62

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ...cepiece as spm  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging...

[View in documentation](tokenization_rembert.py_docs.md)

### `EncodeAsPieces`

Occurrences: 1

Context: ...enize a string."""         pieces = self.sp_model.EncodeAsPieces(text)         return pieces      def _convert_tok...

[View in documentation](tokenization_rembert.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright The HuggingFace Team and The HuggingFace Inc. team. All rights re...

[View in documentation](tokenization_rembert.py_docs.md)

### `IdToPiece`

Occurrences: 1

Context: ... using the vocab."""         return self.sp_model.IdToPiece(index)      def convert_tokens_to_string(self, to...

[View in documentation](tokenization_rembert.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...os from shutil import copyfile from typing import Optional  import sentencepiece as spm  from ...tokenizatio...

[View in documentation](tokenization_rembert.py_docs.md)

### `PieceToId`

Occurrences: 1

Context: ... using the vocab."""         return self.sp_model.PieceToId(token)      def _convert_id_to_token(self, index)...

[View in documentation](tokenization_rembert.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...pm  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging from ...utils.import...

[View in documentation](tokenization_rembert.py_docs.md)

### `RemBertTokenizer`

Occurrences: 2

Context: ..."}   @requires(backends=("sentencepiece",)) class RemBertTokenizer(PreTrainedTokenizer):     """     Construct a Rem...

[View in documentation](tokenization_rembert.py_docs.md)

### `SentencePiece`

Occurrences: 3

Context: ... """     Construct a RemBERT tokenizer. Based on [SentencePiece](https://github.com/google/sentencepiece).      T...

[View in documentation](tokenization_rembert.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 3

Context: ...y to predict.      Attributes:         sp_model (`SentencePieceProcessor`):             The *SentencePiece* processor that...

[View in documentation](tokenization_rembert.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...if token_ids_1 is not None:                 raise ValueError(                     "You should not supply a sec...

[View in documentation](tokenization_rembert.py_docs.md)

### `__getstate__`

Occurrences: 1

Context: ...ded_tokens_encoder)         return vocab      def __getstate__(self):         state = self.__dict__.copy()      ...

[View in documentation](tokenization_rembert.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   vocab_files_names = VOCAB_FILES_NAMES      def __init__(         self,         vocab_file,         do_low...

[View in documentation](tokenization_rembert.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ...["sp_model"] = None         return state      def __setstate__(self, d):         self.__dict__ = d         self....

[View in documentation](tokenization_rembert.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...   return self.sp_model.PieceToId(token)      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_rembert.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...codeAsPieces(text)         return pieces      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_rembert.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...     self.sp_model.Load(self.vocab_file)      def _tokenize(self, text, sample=False):         """Tokenize a ...

[View in documentation](tokenization_rembert.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...range(self.vocab_size)}         vocab.update(self.added_tokens_encoder)         return vocab      def __getstate__(self)...

[View in documentation](tokenization_rembert.py_docs.md)

### `already_has_special_tokens`

Occurrences: 3

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_rembert.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...ary necessary to instantiate a tokenizer.         bos_token (`str`, *optional*, defaults to `"[CLS]"`):      ...

[View in documentation](tokenization_rembert.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...pieces(tokens)         return out_string      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_rembert.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ...g of             sequence. The token used is the `cls_token`.              </Tip>          eos_token (`str`, ...

[View in documentation](tokenization_rembert.py_docs.md)

### `cls_token_id`

Occurrences: 2

Context: ...    sep = [self.sep_token_id]         cls = [self.cls_token_id]         if token_ids_1 is None:             retu...

[View in documentation](tokenization_rembert.py_docs.md)

### `content_spiece_model`

Occurrences: 2

Context: ...open(out_vocab_file, "wb") as fi:                 content_spiece_model = self.sp_model.serialized_model_proto()         ...

[View in documentation](tokenization_rembert.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...)      def get_vocab(self):         vocab = {self.convert_ids_to_tokens(i): i for i in range(self.vocab_size)}         vo...

[View in documentation](tokenization_rembert.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...   return self.sp_model.IdToPiece(index)      def convert_tokens_to_string(self, tokens):         out_string = self.sp_model...

[View in documentation](tokenization_rembert.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...ses for RemBERT."""  import os from shutil import copyfile from typing import Optional  import sentencepiece...

[View in documentation](tokenization_rembert.py_docs.md)

### `decode_pieces`

Occurrences: 1

Context: ...self, tokens):         out_string = self.sp_model.decode_pieces(tokens)         return out_string      def build_...

[View in documentation](tokenization_rembert.py_docs.md)

### `do_lower_case`

Occurrences: 5

Context: ...init__(         self,         vocab_file,         do_lower_case=False,         remove_space=True,         keep_ac...

[View in documentation](tokenization_rembert.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ... is the `cls_token`.              </Tip>          eos_token (`str`, *optional*, defaults to `"[SEP]"`):      ...

[View in documentation](tokenization_rembert.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_rembert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s.import_utils import requires   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "se...

[View in documentation](tokenization_rembert.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 1

Context: ... + token_ids_0 + sep + token_ids_1 + sep      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_rembert.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...self):         return len(self.sp_model)      def get_vocab(self):         vocab = {self.convert_ids_to_token...

[View in documentation](tokenization_rembert.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...enizer from ...utils import logging from ...utils.import_utils import requires   logger = logging.get_logger(__n...

[View in documentation](tokenization_rembert.py_docs.md)

### `keep_accents`

Occurrences: 5

Context: ...er_case=False,         remove_space=True,         keep_accents=True,         bos_token="[CLS]",         eos_toke...

[View in documentation](tokenization_rembert.py_docs.md)

### `logging`

Occurrences: 2

Context: ...edToken, PreTrainedTokenizer from ...utils import logging from ...utils.import_utils import requires   logg...

[View in documentation](tokenization_rembert.py_docs.md)

### `mask_token`

Occurrences: 8

Context: ... sequence when built with special tokens.         mask_token (`str`, *optional*, defaults to `"[MASK]"`):     ...

[View in documentation](tokenization_rembert.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_rembert.py_docs.md)

### `out_string`

Occurrences: 2

Context: ...f convert_tokens_to_string(self, tokens):         out_string = self.sp_model.decode_pieces(tokens)         ret...

[View in documentation](tokenization_rembert.py_docs.md)

### `out_vocab_file`

Occurrences: 5

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_rembert.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ... of a sequence built with special tokens.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_rembert.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_rembert.py_docs.md)

### `remove_space`

Occurrences: 5

Context: ... vocab_file,         do_lower_case=False,         remove_space=True,         keep_accents=True,         bos_toke...

[View in documentation](tokenization_rembert.py_docs.md)

### `requires`

Occurrences: 2

Context: ... import logging from ...utils.import_utils import requires   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_rembert.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...oken_ids_0)) + [1]      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_rembert.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...urn [1] + ([0] * len(token_ids_0)) + [1]      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_rembert.py_docs.md)

### `sentencepiece`

Occurrences: 5

Context: ...port copyfile from typing import Optional  import sentencepiece as spm  from ...tokenization_utils import AddedTo...

[View in documentation](tokenization_rembert.py_docs.md)

### `sep_token`

Occurrences: 5

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          unk_token (`str`, ...

[View in documentation](tokenization_rembert.py_docs.md)

### `sep_token_id`

Occurrences: 2

Context: ...e special tokens.         """         sep = [self.sep_token_id]         cls = [self.cls_token_id]         if tok...

[View in documentation](tokenization_rembert.py_docs.md)

### `serialized_model_proto`

Occurrences: 1

Context: ...             content_spiece_model = self.sp_model.serialized_model_proto()                 fi.write(content_spiece_model) ...

[View in documentation](tokenization_rembert.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...enization classes for RemBERT."""  import os from shutil import copyfile from typing import Optional  impo...

[View in documentation](tokenization_rembert.py_docs.md)

### `sp_model`

Occurrences: 12

Context: ...del will try to predict.      Attributes:         sp_model (`SentencePieceProcessor`):             The *Sent...

[View in documentation](tokenization_rembert.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...rt Optional  import sentencepiece as spm  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...ut...

[View in documentation](tokenization_rembert.py_docs.md)

### `typing`

Occurrences: 1

Context: ...T."""  import os from shutil import copyfile from typing import Optional  import sentencepiece as spm  fro...

[View in documentation](tokenization_rembert.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ... is the `sep_token`.              </Tip>          unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_rembert.py_docs.md)

### `vocab_file`

Occurrences: 12

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "sentencepiece.model"}   @requires(backends=("s...

[View in documentation](tokenization_rembert.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...conversion (string, tokens and IDs).     """      vocab_files_names = VOCAB_FILES_NAMES      def __init__(         se...

[View in documentation](tokenization_rembert.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...       **kwargs,         )      @property     def vocab_size(self):         return len(self.sp_model)      def...

[View in documentation](tokenization_rembert.py_docs.md)

