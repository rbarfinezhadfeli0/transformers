# Keywords: tokenization_cpm.py

**File**: `src/transformers/models/cpm/tokenization_cpm.py`
**Keywords extracted**: 86

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ...cepiece as spm  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import SPIECE_...

[View in documentation](tokenization_cpm.py_docs.md)

### `CpmTokenizer`

Occurrences: 3

Context: ..."}   @requires(backends=("sentencepiece",)) class CpmTokenizer(PreTrainedTokenizer):     """Runs pre-tokenizatio...

[View in documentation](tokenization_cpm.py_docs.md)

### `CpmTokenizerFast`

Occurrences: 1

Context: ...You need to install rjieba to use CpmTokenizer or CpmTokenizerFast. "                 "See https://pypi.org/project/...

[View in documentation](tokenization_cpm.py_docs.md)

### `EncodeAsPieces`

Occurrences: 1

Context: ...git():                 cur_pieces = self.sp_model.EncodeAsPieces(piece[:-1].replace(SPIECE_UNDERLINE, ""))        ...

[View in documentation](tokenization_cpm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... 2018 The Google AI Language Team Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_cpm.py_docs.md)

### `IdToPiece`

Occurrences: 1

Context: ... using the vocab."""         return self.sp_model.IdToPiece(index)      # Copied from transformers.models.xln...

[View in documentation](tokenization_cpm.py_docs.md)

### `ModuleNotFoundError`

Occurrences: 1

Context: ...    try:             import rjieba         except ModuleNotFoundError as error:             raise error.__class__(     ...

[View in documentation](tokenization_cpm.py_docs.md)

### `PieceToId`

Occurrences: 1

Context: ... using the vocab."""         return self.sp_model.PieceToId(token)      # Copied from transformers.models.xln...

[View in documentation](tokenization_cpm.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...pm  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import SPIECE_UNDERLINE, logging fr...

[View in documentation](tokenization_cpm.py_docs.md)

### `SPIECE_UNDERLINE`

Occurrences: 5

Context: ...edToken, PreTrainedTokenizer from ...utils import SPIECE_UNDERLINE, logging from ...utils.import_utils import requir...

[View in documentation](tokenization_cpm.py_docs.md)

### `SentencePiece`

Occurrences: 3

Context: ...S](https://pypi.org/project/rjieba/) and         [SentencePiece](https://github.com/google/sentencepiece).       ...

[View in documentation](tokenization_cpm.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 3

Context: ...izer.          Attributes:             sp_model (`SentencePieceProcessor`):                 The *SentencePiece* processor ...

[View in documentation](tokenization_cpm.py_docs.md)

### `__getstate__`

Occurrences: 2

Context: ...rs.models.xlnet.tokenization_xlnet.XLNetTokenizer.__getstate__     def __getstate__(self):         state = self....

[View in documentation](tokenization_cpm.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   vocab_files_names = VOCAB_FILES_NAMES      def __init__(         self,         vocab_file,         do_low...

[View in documentation](tokenization_cpm.py_docs.md)

### `__setstate__`

Occurrences: 2

Context: ...rs.models.xlnet.tokenization_xlnet.XLNetTokenizer.__setstate__     def __setstate__(self, d):         self.__dic...

[View in documentation](tokenization_cpm.py_docs.md)

### `_convert_id_to_token`

Occurrences: 2

Context: ...rs.models.xlnet.tokenization_xlnet.XLNetTokenizer._convert_id_to_token     def _convert_id_to_token(self, index):       ...

[View in documentation](tokenization_cpm.py_docs.md)

### `_convert_token_to_id`

Occurrences: 2

Context: ...rs.models.xlnet.tokenization_xlnet.XLNetTokenizer._convert_token_to_id     def _convert_token_to_id(self, token):       ...

[View in documentation](tokenization_cpm.py_docs.md)

### `_decode`

Occurrences: 2

Context: ...model)          return (out_vocab_file,)      def _decode(self, *args, **kwargs):         text = super()._d...

[View in documentation](tokenization_cpm.py_docs.md)

### `_tokenize`

Occurrences: 2

Context: ...rs.models.xlnet.tokenization_xlnet.XLNetTokenizer._tokenize     def _tokenize(self, text: str) -> list[str]: ...

[View in documentation](tokenization_cpm.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...range(self.vocab_size)}         vocab.update(self.added_tokens_encoder)         return vocab      # Copied from transfor...

[View in documentation](tokenization_cpm.py_docs.md)

### `additional_special_tokens`

Occurrences: 4

Context: ...ken="<cls>",         mask_token="<mask>",         additional_special_tokens=["<eop>", "<eod>"],         sp_model_kwargs: Opti...

[View in documentation](tokenization_cpm.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_cpm.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...e_space=True,         keep_accents=False,         bos_token="<s>",         eos_token="</s>",         unk_toke...

[View in documentation](tokenization_cpm.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...rs.models.xlnet.tokenization_xlnet.XLNetTokenizer.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(        ...

[View in documentation](tokenization_cpm.py_docs.md)

### `cls_segment_id`

Occurrences: 3

Context: ...    """         sep = [self.sep_token_id]         cls_segment_id = [2]          if token_ids_1 is None:           ...

[View in documentation](tokenization_cpm.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ...token="<sep>",         pad_token="<pad>",         cls_token="<cls>",         mask_token="<mask>",         add...

[View in documentation](tokenization_cpm.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...    sep = [self.sep_token_id]         cls = [self.cls_token_id]         if token_ids_1 is None:             retu...

[View in documentation](tokenization_cpm.py_docs.md)

### `content_spiece_model`

Occurrences: 2

Context: ...open(out_vocab_file, "wb") as fi:                 content_spiece_model = self.sp_model.serialized_model_proto()         ...

[View in documentation](tokenization_cpm.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...ab     def get_vocab(self):         vocab = {self.convert_ids_to_tokens(i): i for i in range(self.vocab_size)}         vo...

[View in documentation](tokenization_cpm.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 2

Context: ...rs.models.xlnet.tokenization_xlnet.XLNetTokenizer.convert_tokens_to_string     def convert_tokens_to_string(self, tokens):  ...

[View in documentation](tokenization_cpm.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...  import os import unicodedata from shutil import copyfile from typing import Any, Optional  import sentence...

[View in documentation](tokenization_cpm.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 2

Context: ...rs.models.xlnet.tokenization_xlnet.XLNetTokenizer.create_token_type_ids_from_sequences     def create_token_type_ids_from_sequences(    ...

[View in documentation](tokenization_cpm.py_docs.md)

### `cur_pieces`

Occurrences: 9

Context: ...] == "," and piece[-2].isdigit():                 cur_pieces = self.sp_model.EncodeAsPieces(piece[:-1].replace...

[View in documentation](tokenization_cpm.py_docs.md)

### `do_lower_case`

Occurrences: 7

Context: ...init__(         self,         vocab_file,         do_lower_case=False,         remove_space=True,         keep_ac...

[View in documentation](tokenization_cpm.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...p_accents=False,         bos_token="<s>",         eos_token="</s>",         unk_token="<unk>",         sep_to...

[View in documentation](tokenization_cpm.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_cpm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s.import_utils import requires   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "sp...

[View in documentation](tokenization_cpm.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 3

Context: ...rs.models.xlnet.tokenization_xlnet.XLNetTokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_cpm.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...rs.models.xlnet.tokenization_xlnet.XLNetTokenizer.get_vocab     def get_vocab(self):         vocab = {self.co...

[View in documentation](tokenization_cpm.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...ls import SPIECE_UNDERLINE, logging from ...utils.import_utils import requires   logger = logging.get_logger(__n...

[View in documentation](tokenization_cpm.py_docs.md)

### `keep_accents`

Occurrences: 7

Context: ...er_case=False,         remove_space=True,         keep_accents=False,         bos_token="<s>",         eos_token...

[View in documentation](tokenization_cpm.py_docs.md)

### `mask_token`

Occurrences: 8

Context: ...token="<pad>",         cls_token="<cls>",         mask_token="<mask>",         additional_special_tokens=["<eo...

[View in documentation](tokenization_cpm.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences                 for...

[View in documentation](tokenization_cpm.py_docs.md)

### `new_pieces`

Occurrences: 4

Context: ... self.sp_model.encode(text, out_type=str)         new_pieces = []         for piece in pieces:             if ...

[View in documentation](tokenization_cpm.py_docs.md)

### `out_string`

Occurrences: 2

Context: ...ngs for sub-words) in a single string."""         out_string = "".join(tokens).replace(SPIECE_UNDERLINE, " ")....

[View in documentation](tokenization_cpm.py_docs.md)

### `out_type`

Occurrences: 1

Context: ...text)         pieces = self.sp_model.encode(text, out_type=str)         new_pieces = []         for piece in...

[View in documentation](tokenization_cpm.py_docs.md)

### `out_vocab_file`

Occurrences: 5

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_cpm.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...token="<unk>",         sep_token="<sep>",         pad_token="<pad>",         cls_token="<cls>",         mask_...

[View in documentation](tokenization_cpm.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_cpm.py_docs.md)

### `preprocess_text`

Occurrences: 3

Context: ...rs.models.xlnet.tokenization_xlnet.XLNetTokenizer.preprocess_text     def preprocess_text(self, inputs):         if...

[View in documentation](tokenization_cpm.py_docs.md)

### `remove_space`

Occurrences: 7

Context: ... vocab_file,         do_lower_case=False,         remove_space=True,         keep_accents=False,         bos_tok...

[View in documentation](tokenization_cpm.py_docs.md)

### `requires`

Occurrences: 2

Context: ...ERLINE, logging from ...utils.import_utils import requires   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_cpm.py_docs.md)

### `rjieba`

Occurrences: 5

Context: ...zer. Based on [Jieba-RS](https://pypi.org/project/rjieba/) and         [SentencePiece](https://github.com/...

[View in documentation](tokenization_cpm.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...zer.save_vocabulary     def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_cpm.py_docs.md)

### `save_vocabulary`

Occurrences: 2

Context: ...rs.models.xlnet.tokenization_xlnet.XLNetTokenizer.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_cpm.py_docs.md)

### `sentencepiece`

Occurrences: 4

Context: ...copyfile from typing import Any, Optional  import sentencepiece as spm  from ...tokenization_utils import AddedTo...

[View in documentation](tokenization_cpm.py_docs.md)

### `sep_token`

Occurrences: 5

Context: ..._token="</s>",         unk_token="<unk>",         sep_token="<sep>",         pad_token="<pad>",         cls_t...

[View in documentation](tokenization_cpm.py_docs.md)

### `sep_token_id`

Occurrences: 2

Context: ...e special tokens.         """         sep = [self.sep_token_id]         cls = [self.cls_token_id]         if tok...

[View in documentation](tokenization_cpm.py_docs.md)

### `serialized_model_proto`

Occurrences: 1

Context: ...             content_spiece_model = self.sp_model.serialized_model_proto()                 fi.write(content_spiece_model) ...

[View in documentation](tokenization_cpm.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...on classes."""  import os import unicodedata from shutil import copyfile from typing import Any, Optional ...

[View in documentation](tokenization_cpm.py_docs.md)

### `sp_model`

Occurrences: 12

Context: ...y the tokenizer.          Attributes:             sp_model (`SentencePieceProcessor`):                 The *...

[View in documentation](tokenization_cpm.py_docs.md)

### `sp_model_kwargs`

Occurrences: 10

Context: ...tional_special_tokens=["<eop>", "<eod>"],         sp_model_kwargs: Optional[dict[str, Any]] = None,         **kwarg...

[View in documentation](tokenization_cpm.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...y, Optional  import sentencepiece as spm  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...ut...

[View in documentation](tokenization_cpm.py_docs.md)

### `tokenization_xlnet`

Occurrences: 13

Context: ...perty     # Copied from transformers.models.xlnet.tokenization_xlnet.XLNetTokenizer.vocab_size     def vocab_size(self...

[View in documentation](tokenization_cpm.py_docs.md)

### `transformers.models.xlnet.tokenization_xlnet.XLNetTokenizer.__getstate__`

Occurrences: 1

Context: ..._encoder)         return vocab      # Copied from transformers.models.xlnet.tokenization_xlnet.XLNetTokenizer.__getstate__     def __getstate__(self):         state = self....

[View in documentation](tokenization_cpm.py_docs.md)

### `transformers.models.xlnet.tokenization_xlnet.XLNetTokenizer.__setstate__`

Occurrences: 1

Context: ..."] = None         return state      # Copied from transformers.models.xlnet.tokenization_xlnet.XLNetTokenizer.__setstate__     def __setstate__(self, d):         self.__dic...

[View in documentation](tokenization_cpm.py_docs.md)

### `transformers.models.xlnet.tokenization_xlnet.XLNetTokenizer._convert_id_to_token`

Occurrences: 1

Context: ...self.sp_model.PieceToId(token)      # Copied from transformers.models.xlnet.tokenization_xlnet.XLNetTokenizer._convert_id_to_token     def _convert_id_to_token(self, index):       ...

[View in documentation](tokenization_cpm.py_docs.md)

### `transformers.models.xlnet.tokenization_xlnet.XLNetTokenizer._convert_token_to_id`

Occurrences: 1

Context: ...ce)          return new_pieces      # Copied from transformers.models.xlnet.tokenization_xlnet.XLNetTokenizer._convert_token_to_id     def _convert_token_to_id(self, token):       ...

[View in documentation](tokenization_cpm.py_docs.md)

### `transformers.models.xlnet.tokenization_xlnet.XLNetTokenizer._tokenize`

Occurrences: 1

Context: ...ower()          return outputs      # Copied from transformers.models.xlnet.tokenization_xlnet.XLNetTokenizer._tokenize     def _tokenize(self, text: str) -> list[str]: ...

[View in documentation](tokenization_cpm.py_docs.md)

### `transformers.models.xlnet.tokenization_xlnet.XLNetTokenizer.build_inputs_with_special_tokens`

Occurrences: 1

Context: ...ip()         return out_string      # Copied from transformers.models.xlnet.tokenization_xlnet.XLNetTokenizer.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(        ...

[View in documentation](tokenization_cpm.py_docs.md)

### `transformers.models.xlnet.tokenization_xlnet.XLNetTokenizer.convert_tokens_to_string`

Occurrences: 1

Context: ...self.sp_model.IdToPiece(index)      # Copied from transformers.models.xlnet.tokenization_xlnet.XLNetTokenizer.convert_tokens_to_string     def convert_tokens_to_string(self, tokens):  ...

[View in documentation](tokenization_cpm.py_docs.md)

### `transformers.models.xlnet.tokenization_xlnet.XLNetTokenizer.create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...] * len(token_ids_0)) + [1, 1]      # Copied from transformers.models.xlnet.tokenization_xlnet.XLNetTokenizer.create_token_type_ids_from_sequences     def create_token_type_ids_from_sequences(    ...

[View in documentation](tokenization_cpm.py_docs.md)

### `transformers.models.xlnet.tokenization_xlnet.XLNetTokenizer.get_special_tokens_mask`

Occurrences: 1

Context: ... sep + token_ids_1 + sep + cls      # Copied from transformers.models.xlnet.tokenization_xlnet.XLNetTokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_cpm.py_docs.md)

### `transformers.models.xlnet.tokenization_xlnet.XLNetTokenizer.get_vocab`

Occurrences: 1

Context: ...     return len(self.sp_model)      # Copied from transformers.models.xlnet.tokenization_xlnet.XLNetTokenizer.get_vocab     def get_vocab(self):         vocab = {self.co...

[View in documentation](tokenization_cpm.py_docs.md)

### `transformers.models.xlnet.tokenization_xlnet.XLNetTokenizer.preprocess_text`

Occurrences: 1

Context: ...sp_model.Load(self.vocab_file)      # Copied from transformers.models.xlnet.tokenization_xlnet.XLNetTokenizer.preprocess_text     def preprocess_text(self, inputs):         if...

[View in documentation](tokenization_cpm.py_docs.md)

### `transformers.models.xlnet.tokenization_xlnet.XLNetTokenizer.save_vocabulary`

Occurrences: 1

Context: ... + sep) * [1] + cls_segment_id      # Copied from transformers.models.xlnet.tokenization_xlnet.XLNetTokenizer.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_cpm.py_docs.md)

### `transformers.models.xlnet.tokenization_xlnet.XLNetTokenizer.vocab_size`

Occurrences: 1

Context: ...oken_type_id = 3      @property     # Copied from transformers.models.xlnet.tokenization_xlnet.XLNetTokenizer.vocab_size     def vocab_size(self):         return len(self...

[View in documentation](tokenization_cpm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...port unicodedata from shutil import copyfile from typing import Any, Optional  import sentencepiece as spm...

[View in documentation](tokenization_cpm.py_docs.md)

### `unicodedata`

Occurrences: 3

Context: ...se. """Tokenization classes."""  import os import unicodedata from shutil import copyfile from typing import An...

[View in documentation](tokenization_cpm.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ...os_token="<s>",         eos_token="</s>",         unk_token="<unk>",         sep_token="<sep>",         pad_t...

[View in documentation](tokenization_cpm.py_docs.md)

### `vocab_file`

Occurrences: 12

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "spiece.model"}   @requires(backends=("sentence...

[View in documentation](tokenization_cpm.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...mentation tool. It is used in CPM models."""      vocab_files_names = VOCAB_FILES_NAMES      def __init__(         se...

[View in documentation](tokenization_cpm.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ...rs.models.xlnet.tokenization_xlnet.XLNetTokenizer.vocab_size     def vocab_size(self):         return len(self...

[View in documentation](tokenization_cpm.py_docs.md)

