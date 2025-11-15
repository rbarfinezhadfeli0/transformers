# Keywords: tokenization_ernie_m.py

**File**: `src/transformers/models/deprecated/ernie_m/tokenization_ernie_m.py`
**Keywords extracted**: 85

---

## Keyword Index

### `EncodeAsPieces`

Occurrences: 1

Context: ...able_sampling:             pieces = self.sp_model.EncodeAsPieces(text)         else:             pieces = self.sp_...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `ErnieMTokenizer`

Occurrences: 6

Context: ...ted from paddlenlp.transformers.ernie_m.tokenizer.ErnieMTokenizer @requires(backends=("sentencepiece",)) class Erni...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...g, Yu Sun, Hao Tian, Hua Wu, Haifeng Wang and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...epiece as spm  from ....tokenization_utils import PreTrainedTokenizer from ....utils import logging from ....utils.impo...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `SampleEncodeAsPieces`

Occurrences: 1

Context: ...         else:             pieces = self.sp_model.SampleEncodeAsPieces(text, nbest_size, alpha)         new_pieces = [] ...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 2

Context: ...tencepiece_model_ckpt         self.sp_model = spm.SentencePieceProcessor(**self.sp_model_kwargs)         self.sp_model.Loa...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...if token_ids_1 is not None:                 raise ValueError(                     "You should not supply a sec...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `__getstate__`

Occurrences: 1

Context: ...self.vocab, **self.added_tokens_encoder)      def __getstate__(self):         state = self.__dict__.copy()      ...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ource_files_names = RESOURCE_FILES_NAMES      def __init__(         self,         sentencepiece_model_ckpt, ...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ...["sp_model"] = None         return state      def __setstate__(self, d):         self.__dict__ = d          # fo...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...e_m.tokenizer.ErnieMTokenizer functioning     def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...e_m.tokenizer.ErnieMTokenizer functioning     def _convert_token_to_id(self, token):         return self.vocab.get(token...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...SP_CHAR_MAPPING.get(c, c) for c in text)      def _tokenize(self, text, enable_sampling=False, nbest_size=64,...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...oken type ids.         """         # called when `add_special_tokens` is True, so align with `build_inputs_with_specia...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...cab(self):         return dict(self.vocab, **self.added_tokens_encoder)      def __getstate__(self):         state = sel...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `already_has_special_tokens`

Occurrences: 3

Context: ..._tokens_mask(self, token_ids_0, token_ids_1=None, already_has_special_tokens=False):         r"""         Retrieves sequence i...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...reverse_vocab.get(index, self.unk_token)      def build_inputs_with_special_tokens(self, token_ids_0, token_ids_1=None):         r""...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `build_offset_mapping_with_special_tokens`

Occurrences: 1

Context: ...ids_0 + _sep + _sep + token_ids_1 + _sep      def build_offset_mapping_with_special_tokens(self, offset_mapping_0, offset_mapping_1=None):  ...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `char_mapping`

Occurrences: 4

Context: ...ns = self.tokenize(text)         normalized_text, char_mapping = "", []          for i, ch in enumerate(text):  ...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `clean_text`

Occurrences: 1

Context: ...odel.Load(self.sentencepiece_model_ckpt)      def clean_text(self, text):         """Performs invalid characte...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `cls_token`

Occurrences: 4

Context: ...kens the same size for batching purposes.         cls_token (`str`, *optional*, defaults to `"[CLS]"`):      ...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `cls_token_id`

Occurrences: 3

Context: ... if token_ids_1 is None:             return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         _cls...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `content_spiece_model`

Occurrences: 2

Context: ...en(tokenizer_model_file, "wb") as fi:             content_spiece_model = self.sp_model.serialized_model_proto()         ...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `convert_ids_to_string`

Occurrences: 1

Context: ..., " ").strip()         return out_string      def convert_ids_to_string(self, ids):         """         Converts a sequen...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ... single string.         """         tokens = self.convert_ids_to_tokens(ids)         out_string = "".join(tokens).replace...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...piece[lst_i:])         return new_pieces      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...urn [1] + ([0] * len(token_ids_0)) + [1]      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `do_lower_case`

Occurrences: 7

Context: ...         The file path of the vocabulary.         do_lower_case (`str`, *optional*, defaults to `True`):         ...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `enable_sampling`

Occurrences: 4

Context: ... c) for c in text)      def _tokenize(self, text, enable_sampling=False, nbest_size=64, alpha=0.1):         """Toke...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `ernie_m`

Occurrences: 4

Context: ...b.txt", }   # Adapted from paddlenlp.transformers.ernie_m.tokenizer.ErnieMTokenizer @requires(backends=("se...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `filename_prefix`

Occurrences: 5

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         ind...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s.import_utils import requires   logger = logging.get_logger(__name__)  SPIECE_UNDERLINE = "▁"  VOCAB_FILES_NA...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `get_offset_mapping`

Occurrences: 1

Context: ..._kwargs,             **kwargs,         )      def get_offset_mapping(self, text):         if text is None:            ...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `get_piece_size`

Occurrences: 1

Context: ...id_to_piece(id): id for id in range(self.sp_model.get_piece_size())}         self.reverse_vocab = {v: k for k, v i...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 1

Context: ...), (0, 0)] + offset_mapping_1 + [(0, 0)]      def get_special_tokens_mask(self, token_ids_0, token_ids_1=None, already_has_...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...ze(self):         return len(self.vocab)      def get_vocab(self):         return dict(self.vocab, **self.add...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `id_to_piece`

Occurrences: 1

Context: ...    else:             self.vocab = {self.sp_model.id_to_piece(id): id for id in range(self.sp_model.get_piece_s...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...izer from ....utils import logging from ....utils.import_utils import requires   logger = logging.get_logger(__n...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `input_id`

Occurrences: 1

Context: ...        Returns:             `list[int]`: List of input_id with the appropriate special tokens.         """ ...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...e embedding.     model_input_names: list[str] = ["input_ids"]      vocab_files_names = VOCAB_FILES_NAMES     ...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `is_alpha`

Occurrences: 2

Context: ...        return True         return False      def is_alpha(self, char):         """         is_alpha        ...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `is_ch_char`

Occurrences: 3

Context: ...                 continue                 if self.is_ch_char(chunk) or self.is_punct(chunk):                  ...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `is_punct`

Occurrences: 3

Context: ...                if self.is_ch_char(chunk) or self.is_punct(chunk):                     if i > lst_i and piec...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `is_whitespace`

Occurrences: 2

Context: ...odedata.normalize("NFKC", ch)             if self.is_whitespace(ch):                 continue             normali...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `load_vocab`

Occurrences: 2

Context: ...b_file is not None:             self.vocab = self.load_vocab(filepath=vocab_file)         else:             se...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `logging`

Occurrences: 2

Context: ... import PreTrainedTokenizer from ....utils import logging from ....utils.import_utils import requires   log...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `lst_i`

Occurrences: 15

Context: ...   else:                     continue             lst_i = 0             for i, chunk in enumerate(piece):...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `mask_token`

Occurrences: 4

Context: ...en built with             special tokens.         mask_token (`str`, *optional*, defaults to `"[MASK]"`):     ...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...ie-M model doesn't have token_type embedding.     model_input_names: list[str] = ["input_ids"]      vocab_files_names...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `nbest_size`

Occurrences: 5

Context: ... def _tokenize(self, text, enable_sampling=False, nbest_size=64, alpha=0.1):         """Tokenize a string.""" ...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `new_pieces`

Occurrences: 8

Context: ...leEncodeAsPieces(text, nbest_size, alpha)         new_pieces = []         for pi, piece in enumerate(pieces): ...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `normalized_text`

Occurrences: 3

Context: ...       split_tokens = self.tokenize(text)         normalized_text, char_mapping = "", []          for i, ch in enum...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `offset_mapping`

Occurrences: 1

Context: ...ing offsets of special tokens. An Ernie-M         offset_mapping has the following format:          - single seque...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `out_string`

Occurrences: 4

Context: ...ngs for sub-words) in a single string."""         out_string = "".join(tokens).replace(SPIECE_UNDERLINE, " ")....

[View in documentation](tokenization_ernie_m.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...wo different sentences in the same input.         pad_token (`str`, *optional*, defaults to `"[PAD]"`):      ...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `paddlenlp.transformers.ernie_m.tokenizer.ErnieMTokenizer`

Occurrences: 4

Context: ...    "vocab_file": "vocab.txt", }   # Adapted from paddlenlp.transformers.ernie_m.tokenizer.ErnieMTokenizer @requires(backends=("sentencepiece",)) class Erni...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `requires`

Occurrences: 2

Context: ...import logging from ....utils.import_utils import requires   logger = logging.get_logger(__name__)  SPIECE_U...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `resource_files_names`

Occurrences: 1

Context: ..."]      vocab_files_names = VOCAB_FILES_NAMES     resource_files_names = RESOURCE_FILES_NAMES      def __init__(        ...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `reverse_vocab`

Occurrences: 2

Context: ...nge(self.sp_model.get_piece_size())}         self.reverse_vocab = {v: k for k, v in self.vocab.items()}          ...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `save_directory`

Occurrences: 5

Context: ...eturn token_to_idx      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ... int(index)          return token_to_idx      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `sentencepiece`

Occurrences: 7

Context: ...codedata from typing import Any, Optional  import sentencepiece as spm  from ....tokenization_utils import PreTra...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `sentencepiece_model_ckpt`

Occurrences: 6

Context: ... VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt", "sentencepiece_model_ckpt": "sentencepiece.bpe.model"}  RESOURCE_FILES_NAME...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `sentencepiece_model_file`

Occurrences: 2

Context: ...epiece.bpe.model"}  RESOURCE_FILES_NAMES = {     "sentencepiece_model_file": "sentencepiece.bpe.model",     "vocab_file": "v...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `sep_token`

Occurrences: 4

Context: ..._token` inorder to be converted to an ID.         sep_token (`str`, *optional*, defaults to `"[SEP]"`):      ...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `sep_token_id`

Occurrences: 3

Context: ... return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         _cls = [self.cls_token_id]         _sep ...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `serialized_model_proto`

Occurrences: 1

Context: ...             content_spiece_model = self.sp_model.serialized_model_proto()             fi.write(content_spiece_model)     ...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `sp_model`

Occurrences: 10

Context: ...odel_ckpt = sentencepiece_model_ckpt         self.sp_model = spm.SentencePieceProcessor(**self.sp_model_kwar...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `sp_model_kwargs`

Occurrences: 15

Context: ...ken="[CLS]",         mask_token="[MASK]",         sp_model_kwargs: Optional[dict[str, Any]] = None,         **kwarg...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `split_tokens`

Occurrences: 2

Context: ...if text is None:             return None          split_tokens = self.tokenize(text)         normalized_text, ch...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `token_index`

Occurrences: 3

Context: ...coding="utf-8") as writer:             for token, token_index in sorted(self.vocab.items(), key=lambda kv: kv[1...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `token_mapping`

Occurrences: 3

Context: ...char_mapping.extend([i] * len(ch))          text, token_mapping, offset = normalized_text, [], 0          if self...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `token_to_idx`

Occurrences: 3

Context: ...alse      def load_vocab(self, filepath):         token_to_idx = {}         with open(filepath, "r", encoding="u...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `token_type`

Occurrences: 1

Context: ...d ones.     """      # Ernie-M model doesn't have token_type embedding.     model_input_names: list[str] = ["i...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ..., Optional  import sentencepiece as spm  from ....tokenization_utils import PreTrainedTokenizer from ....utils import ...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `tokenizer_model_file`

Occurrences: 2

Context: ...token + "\n")                 index += 1          tokenizer_model_file = os.path.join(save_directory, "sentencepiece.bpe...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `typing`

Occurrences: 1

Context: ...or Ernie-M."""  import os import unicodedata from typing import Any, Optional  import sentencepiece as spm...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `unicodedata`

Occurrences: 3

Context: ...ization classes for Ernie-M."""  import os import unicodedata from typing import Any, Optional  import sentence...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `unk_token`

Occurrences: 7

Context: ...t to lowercase the input when tokenizing.         unk_token (`str`, *optional*, defaults to `"[UNK]"`):      ...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `vocab_file`

Occurrences: 14

Context: ..._)  SPIECE_UNDERLINE = "▁"  VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt", "sentencepiece_model_ckpt": "sente...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...model_input_names: list[str] = ["input_ids"]      vocab_files_names = VOCAB_FILES_NAMES     resource_files_names = RE...

[View in documentation](tokenization_ernie_m.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...      return token_mapping      @property     def vocab_size(self):         return len(self.vocab)      def ge...

[View in documentation](tokenization_ernie_m.py_docs.md)

