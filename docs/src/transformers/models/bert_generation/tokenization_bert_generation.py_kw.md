# Keywords: tokenization_bert_generation.py

**File**: `src/transformers/models/bert_generation/tokenization_bert_generation.py`
**Keywords extracted**: 58

---

## Keyword Index

### `BertGeneration`

Occurrences: 2

Context: ...nder the License. """Tokenization class for model BertGeneration."""  import os from shutil import copyfile from t...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `BertGenerationTokenizer`

Occurrences: 2

Context: ..."}   @requires(backends=("sentencepiece",)) class BertGenerationTokenizer(PreTrainedTokenizer):     """     Construct a Ber...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `IdToPiece`

Occurrences: 1

Context: ...using the vocab."""         token = self.sp_model.IdToPiece(index)         return token      def convert_toke...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...cepiece as spm  from ...tokenization_utils import PreTrainedTokenizer from ...utils import logging from ...utils.import...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `SentencePiece`

Occurrences: 3

Context: ...  Construct a BertGeneration tokenizer. Based on [SentencePiece](https://github.com/google/sentencepiece).      T...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 3

Context: ..., *optional*):             Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for      ...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `__getstate__`

Occurrences: 1

Context: ...ded_tokens_encoder)         return vocab      def __getstate__(self):         state = self.__dict__.copy()      ...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...    Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for             Se...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ...["sp_model"] = None         return state      def __setstate__(self, d):         self.__dict__ = d          # fo...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ... return self.sp_model.piece_to_id(token)      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...self.sp_model.encode(text, out_type=str)      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...     self.sp_model.Load(self.vocab_file)      def _tokenize(self, text: str) -> list[str]:         """Take as...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...range(self.vocab_size)}         vocab.update(self.added_tokens_encoder)         return vocab      def __getstate__(self)...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `all_special_tokens`

Occurrences: 1

Context: ... sentencepiece model             if token in self.all_special_tokens:                 out_string += self.sp_model.deco...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...[int] = []     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...ary necessary to instantiate a tokenizer.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `content_spiece_model`

Occurrences: 2

Context: ...open(out_vocab_file, "wb") as fi:                 content_spiece_model = self.sp_model.serialized_model_proto()         ...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...)      def get_vocab(self):         vocab = {self.convert_ids_to_tokens(i): i for i in range(self.vocab_size)}         vo...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...el.IdToPiece(index)         return token      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ... BertGeneration."""  import os from shutil import copyfile from typing import Any, Optional  import sentence...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `current_sub_tokens`

Occurrences: 5

Context: ...of tokens (string) in a single string."""         current_sub_tokens = []         out_string = ""         for token in...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `enable_sampling`

Occurrences: 1

Context: ...other things,             to set:              - `enable_sampling`: Enable subword regularization.             - `n...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...             The begin of sequence token.         eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `extra_ids`

Occurrences: 1

Context: ...    self.sp_model.Load(vocab_file)          # Add extra_ids to the special token list         super().__init_...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s.import_utils import requires   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "sp...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `get_piece_size`

Occurrences: 1

Context: ...ef vocab_size(self):         return self.sp_model.get_piece_size()      def get_vocab(self):         vocab = {self...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...   return self.sp_model.get_piece_size()      def get_vocab(self):         vocab = {self.convert_ids_to_token...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...enizer from ...utils import logging from ...utils.import_utils import requires   logger = logging.get_logger(__n...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ..._tokens: list[int] = []     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `logging`

Occurrences: 2

Context: ...s import PreTrainedTokenizer from ...utils import logging from ...utils.import_utils import requires   logg...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...FILES_NAMES     prefix_tokens: list[int] = []     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `nbest_size`

Occurrences: 6

Context: ...g`: Enable subword regularization.             - `nbest_size`: Sampling parameters for unigram. Invalid for BP...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `out_string`

Occurrences: 4

Context: ...tring."""         current_sub_tokens = []         out_string = ""         for token in tokens:             # m...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `out_type`

Occurrences: 1

Context: ...ords"""         return self.sp_model.encode(text, out_type=str)      def _convert_token_to_id(self, token): ...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `out_vocab_file`

Occurrences: 5

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `piece_to_id`

Occurrences: 1

Context: ... using the vocab."""         return self.sp_model.piece_to_id(token)      def _convert_id_to_token(self, index)...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `prefix_tokens`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     prefix_tokens: list[int] = []     model_input_names = ["input_i...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `requires`

Occurrences: 2

Context: ... import logging from ...utils.import_utils import requires   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...out_string.strip()      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...okens)         return out_string.strip()      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `sentencepiece`

Occurrences: 6

Context: ...copyfile from typing import Any, Optional  import sentencepiece as spm  from ...tokenization_utils import PreTrai...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `sep_token`

Occurrences: 4

Context: ... batching sequences of different lengths.         sep_token (`str`, *optional*, defaults to `"<::::>"`):     ...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `serialized_model_proto`

Occurrences: 1

Context: ...             content_spiece_model = self.sp_model.serialized_model_proto()                 fi.write(content_spiece_model) ...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...lass for model BertGeneration."""  import os from shutil import copyfile from typing import Any, Optional ...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `sp_model`

Occurrences: 12

Context: ...       self.vocab_file = vocab_file          self.sp_model = spm.SentencePieceProcessor(**self.sp_model_kwar...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `sp_model_kwargs`

Occurrences: 11

Context: ... of a sequence built with special tokens.         sp_model_kwargs (`dict`, *optional*):             Will be passed ...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...y, Optional  import sentencepiece as spm  from ...tokenization_utils import PreTrainedTokenizer from ...utils import l...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `typing`

Occurrences: 1

Context: ...n."""  import os from shutil import copyfile from typing import Any, Optional  import sentencepiece as spm...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ...):             The end of sequence token.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `vocab_file`

Occurrences: 12

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "spiece.model"}   @requires(backends=("sentence...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...tions for               BPE-dropout.     """      vocab_files_names = VOCAB_FILES_NAMES     prefix_tokens: list[int] ...

[View in documentation](tokenization_bert_generation.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...       **kwargs,         )      @property     def vocab_size(self):         return self.sp_model.get_piece_siz...

[View in documentation](tokenization_bert_generation.py_docs.md)

