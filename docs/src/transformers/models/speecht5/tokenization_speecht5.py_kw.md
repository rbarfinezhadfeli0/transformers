# Keywords: tokenization_speecht5.py

**File**: `src/transformers/models/speecht5/tokenization_speecht5.py`
**Keywords extracted**: 70

---

## Keyword Index

### `AlbertTokenizer`

Occurrences: 1

Context: ...om transformers.models.albert.tokenization_albert.AlbertTokenizer.convert_tokens_to_string     def convert_tokens_t...

[View in documentation](tokenization_speecht5.py_docs.md)

### `EnglishNumberNormalizer`

Occurrences: 2

Context: ...ls import requires from .number_normalizer import EnglishNumberNormalizer   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_speecht5.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...=utf-8 # Copyright 2023 The Facebook Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_speecht5.py_docs.md)

### `IdToPiece`

Occurrences: 1

Context: ...using the vocab."""         token = self.sp_model.IdToPiece(index)         return token      # Copied from tr...

[View in documentation](tokenization_speecht5.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...cepiece as spm  from ...tokenization_utils import PreTrainedTokenizer from ...utils import logging from ...utils.import...

[View in documentation](tokenization_speecht5.py_docs.md)

### `SentencePiece`

Occurrences: 4

Context: ..."""     Construct a SpeechT5 tokenizer. Based on [SentencePiece](https://github.com/google/sentencepiece).      T...

[View in documentation](tokenization_speecht5.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 4

Context: ..., *optional*):             Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for      ...

[View in documentation](tokenization_speecht5.py_docs.md)

### `SpeechT5Tokenizer`

Occurrences: 2

Context: ..."}   @requires(backends=("sentencepiece",)) class SpeechT5Tokenizer(PreTrainedTokenizer):     """     Construct a Spe...

[View in documentation](tokenization_speecht5.py_docs.md)

### `__getstate__`

Occurrences: 1

Context: ...ded_tokens_encoder)         return vocab      def __getstate__(self):         state = self.__dict__.copy()      ...

[View in documentation](tokenization_speecht5.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...    Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for             Se...

[View in documentation](tokenization_speecht5.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ...["sp_model"] = None         return state      def __setstate__(self, d):         self.__dict__ = d          # fo...

[View in documentation](tokenization_speecht5.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ... return self.sp_model.piece_to_id(token)      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_speecht5.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...self.sp_model.encode(text, out_type=str)      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_speecht5.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...     self.sp_model.Load(self.vocab_file)      def _tokenize(self, text: str) -> list[str]:         """Take as...

[View in documentation](tokenization_speecht5.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...range(self.vocab_size)}         vocab.update(self.added_tokens_encoder)         return vocab      def __getstate__(self)...

[View in documentation](tokenization_speecht5.py_docs.md)

### `all_special_tokens`

Occurrences: 1

Context: ... sentencepiece model             if token in self.all_special_tokens:                 if not prev_is_special:         ...

[View in documentation](tokenization_speecht5.py_docs.md)

### `already_has_special_tokens`

Occurrences: 3

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         if alre...

[View in documentation](tokenization_speecht5.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_speecht5.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...ary necessary to instantiate a tokenizer.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_speecht5.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...okens)         return out_string.strip()      def build_inputs_with_special_tokens(self, token_ids_0, token_ids_1=None) -> list[int]...

[View in documentation](tokenization_speecht5.py_docs.md)

### `content_spiece_model`

Occurrences: 2

Context: ...open(out_vocab_file, "wb") as fi:                 content_spiece_model = self.sp_model.serialized_model_proto()         ...

[View in documentation](tokenization_speecht5.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...e      def get_vocab(self):         vocab = {self.convert_ids_to_tokens(i): i for i in range(self.vocab_size)}         vo...

[View in documentation](tokenization_speecht5.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 2

Context: ...models.albert.tokenization_albert.AlbertTokenizer.convert_tokens_to_string     def convert_tokens_to_string(self, tokens):  ...

[View in documentation](tokenization_speecht5.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...ss for SpeechT5."""  import os from shutil import copyfile from typing import Any, Optional  import sentence...

[View in documentation](tokenization_speecht5.py_docs.md)

### `current_sub_tokens`

Occurrences: 5

Context: ...of tokens (string) in a single string."""         current_sub_tokens = []         out_string = ""         prev_is_spec...

[View in documentation](tokenization_speecht5.py_docs.md)

### `enable_sampling`

Occurrences: 1

Context: ...other things,             to set:              - `enable_sampling`: Enable subword regularization.             - `n...

[View in documentation](tokenization_speecht5.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...             The begin of sequence token.         eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_speecht5.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...""Build model inputs from a sequence by appending eos_token_id."""         if token_ids_1 is None:             r...

[View in documentation](tokenization_speecht5.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_speecht5.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...import EnglishNumberNormalizer   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "sp...

[View in documentation](tokenization_speecht5.py_docs.md)

### `get_piece_size`

Occurrences: 1

Context: ...ef vocab_size(self):         return self.sp_model.get_piece_size()      @property     def normalizer(self):       ...

[View in documentation](tokenization_speecht5.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 2

Context: ...ds_0 + token_ids_1 + [self.eos_token_id]      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_speecht5.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...value):         self._normalizer = value      def get_vocab(self):         vocab = {self.convert_ids_to_token...

[View in documentation](tokenization_speecht5.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...enizer from ...utils import logging from ...utils.import_utils import requires from .number_normalizer import En...

[View in documentation](tokenization_speecht5.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_speecht5.py_docs.md)

### `is_split_into_words`

Occurrences: 2

Context: ...  )      def prepare_for_tokenization(self, text, is_split_into_words=False, **kwargs):         normalize = kwargs.pop(...

[View in documentation](tokenization_speecht5.py_docs.md)

### `logging`

Occurrences: 2

Context: ...s import PreTrainedTokenizer from ...utils import logging from ...utils.import_utils import requires from ....

[View in documentation](tokenization_speecht5.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_speecht5.py_docs.md)

### `nbest_size`

Occurrences: 6

Context: ...g`: Enable subword regularization.             - `nbest_size`: Sampling parameters for unigram. Invalid for BP...

[View in documentation](tokenization_speecht5.py_docs.md)

### `normalizer`

Occurrences: 4

Context: ...ext         if normalize:             text = self.normalizer(text)         return (text, kwargs)      @propert...

[View in documentation](tokenization_speecht5.py_docs.md)

### `number_normalizer`

Occurrences: 1

Context: ... from ...utils.import_utils import requires from .number_normalizer import EnglishNumberNormalizer   logger = logging...

[View in documentation](tokenization_speecht5.py_docs.md)

### `out_string`

Occurrences: 5

Context: ...tring."""         current_sub_tokens = []         out_string = ""         prev_is_special = False         for ...

[View in documentation](tokenization_speecht5.py_docs.md)

### `out_type`

Occurrences: 1

Context: ...ords"""         return self.sp_model.encode(text, out_type=str)      def _convert_token_to_id(self, token): ...

[View in documentation](tokenization_speecht5.py_docs.md)

### `out_vocab_file`

Occurrences: 5

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_speecht5.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_speecht5.py_docs.md)

### `piece_to_id`

Occurrences: 1

Context: ... using the vocab."""         return self.sp_model.piece_to_id(token)      def _convert_id_to_token(self, index)...

[View in documentation](tokenization_speecht5.py_docs.md)

### `prepare_for_tokenization`

Occurrences: 1

Context: ..._kwargs,             **kwargs,         )      def prepare_for_tokenization(self, text, is_split_into_words=False, **kwargs):...

[View in documentation](tokenization_speecht5.py_docs.md)

### `prev_is_special`

Occurrences: 4

Context: ...t_sub_tokens = []         out_string = ""         prev_is_special = False         for token in tokens:             ...

[View in documentation](tokenization_speecht5.py_docs.md)

### `requires`

Occurrences: 2

Context: ... import logging from ...utils.import_utils import requires from .number_normalizer import EnglishNumberNorma...

[View in documentation](tokenization_speecht5.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ..._1)) + suffix_ones      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_speecht5.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...+ ([0] * len(token_ids_1)) + suffix_ones      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_speecht5.py_docs.md)

### `sentencepiece`

Occurrences: 6

Context: ...copyfile from typing import Any, Optional  import sentencepiece as spm  from ...tokenization_utils import PreTrai...

[View in documentation](tokenization_speecht5.py_docs.md)

### `serialized_model_proto`

Occurrences: 1

Context: ...             content_spiece_model = self.sp_model.serialized_model_proto()                 fi.write(content_spiece_model) ...

[View in documentation](tokenization_speecht5.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...kenization class for SpeechT5."""  import os from shutil import copyfile from typing import Any, Optional ...

[View in documentation](tokenization_speecht5.py_docs.md)

### `sp_model`

Occurrences: 13

Context: ...            BPE-dropout.      Attributes:         sp_model (`SentencePieceProcessor`):             The *Sent...

[View in documentation](tokenization_speecht5.py_docs.md)

### `sp_model_kwargs`

Occurrences: 11

Context: ... to their spelt-out english counterparts.         sp_model_kwargs (`dict`, *optional*):             Will be passed ...

[View in documentation](tokenization_speecht5.py_docs.md)

### `spm_char`

Occurrences: 1

Context: ...er(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "spm_char.model"}   @requires(backends=("sentencepiece",)) ...

[View in documentation](tokenization_speecht5.py_docs.md)

### `suffix_ones`

Occurrences: 3

Context: ...dy_has_special_tokens=True             )          suffix_ones = [1]         if token_ids_1 is None:            ...

[View in documentation](tokenization_speecht5.py_docs.md)

### `tokenization_albert`

Occurrences: 1

Context: ...ken      # Copied from transformers.models.albert.tokenization_albert.AlbertTokenizer.convert_tokens_to_string     def ...

[View in documentation](tokenization_speecht5.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...y, Optional  import sentencepiece as spm  from ...tokenization_utils import PreTrainedTokenizer from ...utils import l...

[View in documentation](tokenization_speecht5.py_docs.md)

### `transformers.models.albert.tokenization_albert.AlbertTokenizer.convert_tokens_to_string`

Occurrences: 1

Context: ...ce(index)         return token      # Copied from transformers.models.albert.tokenization_albert.AlbertTokenizer.convert_tokens_to_string     def convert_tokens_to_string(self, tokens):  ...

[View in documentation](tokenization_speecht5.py_docs.md)

### `typing`

Occurrences: 1

Context: ...5."""  import os from shutil import copyfile from typing import Any, Optional  import sentencepiece as spm...

[View in documentation](tokenization_speecht5.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ...):             The end of sequence token.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_speecht5.py_docs.md)

### `vocab_file`

Occurrences: 12

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "spm_char.model"}   @requires(backends=("senten...

[View in documentation](tokenization_speecht5.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...conversion (string, tokens and IDs).     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_speecht5.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...     return (text, kwargs)      @property     def vocab_size(self):         return self.sp_model.get_piece_siz...

[View in documentation](tokenization_speecht5.py_docs.md)

