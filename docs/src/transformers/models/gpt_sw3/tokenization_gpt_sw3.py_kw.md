# Keywords: tokenization_gpt_sw3.py

**File**: `src/transformers/models/gpt_sw3/tokenization_gpt_sw3.py`
**Keywords extracted**: 77

---

## Keyword Index

### `AlbertTokenizer`

Occurrences: 5

Context: ...om transformers.models.albert.tokenization_albert.AlbertTokenizer.__getstate__     def __getstate__(self):         ...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `GPTSw3Tokenizer`

Occurrences: 4

Context: ..."}   @requires(backends=("sentencepiece",)) class GPTSw3Tokenizer(PreTrainedTokenizer):     """     Construct an GP...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... be added as ids afterwards.          Use default HuggingFace tokenization methods for full functionality.     ...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `IdToPiece`

Occurrences: 1

Context: ... using the vocab."""         return self.sp_model.IdToPiece(index)      @staticmethod     def clean_up_tokeni...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `PieceToId`

Occurrences: 1

Context: ... using the vocab."""         return self.sp_model.PieceToId(token)      def _convert_id_to_token(self, index:...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...cepiece as spm  from ...tokenization_utils import PreTrainedTokenizer from ...utils import is_torch_available, logging ...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...        return_tensors (`str` or `bool`): Returns PyTorch tensors if set to True or "pt"          Returns: ...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `SentencePiece`

Occurrences: 4

Context: ... """     Construct an GPTSw3 tokenizer. Based on [SentencePiece](https://github.com/google/sentencepiece).      T...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 4

Context: ..., *optional*):             Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for      ...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `__getstate__`

Occurrences: 2

Context: ...models.albert.tokenization_albert.AlbertTokenizer.__getstate__     def __getstate__(self):         state = self....

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...    Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for             Se...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `__setstate__`

Occurrences: 2

Context: ...models.albert.tokenization_albert.AlbertTokenizer.__setstate__     def __setstate__(self, d):         self.__dic...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...   return self.sp_model.PieceToId(token)      def _convert_id_to_token(self, index: int) -> str:         """Converts an ...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...self.sp_model.encode(text, out_type=str)      def _convert_token_to_id(self, token: str) -> int:         """Converts a t...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...rmalize("NFC", text)         return text      def _tokenize(self, text: str, **kwargs) -> list[str]:         ...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...range(self.vocab_size)}         vocab.update(self.added_tokens_encoder)         return vocab      # Copied from transfor...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `all_special_tokens`

Occurrences: 1

Context: ... sentencepiece model             if token in self.all_special_tokens:                 # TODO: Check if this is needed,...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `bos_token`

Occurrences: 10

Context: ...provided, will default to '<|endoftext|>'         bos_token (`str`, *optional*):             The beginning of...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `clean_up_tokenization`

Occurrences: 1

Context: ...model.IdToPiece(index)      @staticmethod     def clean_up_tokenization(out_string: str) -> str:         """Returns the i...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `content_spiece_model`

Occurrences: 2

Context: ...open(out_vocab_file, "wb") as fi:                 content_spiece_model = self.sp_model.serialized_model_proto()         ...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...ab(self) -> dict[str, int]:         vocab = {self.convert_ids_to_tokens(i): i for i in range(self.vocab_size)}         vo...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...t clean up."""         return out_string      def convert_tokens_to_string(self, tokens: list[str]) -> str:         """Conve...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...s import re import unicodedata from shutil import copyfile from typing import Any, Optional, Union  import s...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `current_sub_tokens`

Occurrences: 5

Context: ... string. Special tokens remain intact."""         current_sub_tokens = []         out_string = ""         prev_is_spec...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `decode_fast`

Occurrences: 1

Context: ...sor(token_ids)          return token_ids      def decode_fast(self, token_ids: Union[int, list[int]]) -> str:  ...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `do_lower_case`

Occurrences: 6

Context: ...ary necessary to instantiate a tokenizer.         do_lower_case (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `enable_sampling`

Occurrences: 1

Context: ...other things,             to set:              - `enable_sampling`: Enable subword regularization.             - `n...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `encode_fast`

Occurrences: 1

Context: ...model)          return (out_vocab_file,)      def encode_fast(         self, text: Union[str, list[str]], retur...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `eos_token`

Occurrences: 8

Context: ...If not provided, will default to '<unk>'.         eos_token (`str`, *optional*):             The end of seque...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...Sw3Tokenizer      >>> tokenizer = GPTSw3Tokenizer.from_pretrained("AI-Sweden-Models/gpt-sw3-126m")     >>> tokenize...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._available():     import torch   logger = logging.get_logger(__name__) VOCAB_FILES_NAMES = {"vocab_file": "spi...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...models.albert.tokenization_albert.AlbertTokenizer.get_vocab     def get_vocab(self) -> dict[str, int]:       ...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ... import is_torch_available, logging from ...utils.import_utils import requires   if is_torch_available():     im...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...-sw3-126m")     >>> tokenizer("Svenska är kul!")["input_ids"]     [1814, 377, 3617, 63504]     ```      Args:...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...s import PreTrainedTokenizer from ...utils import is_torch_available, logging from ...utils.import_utils import requir...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `keep_accents`

Occurrences: 6

Context: ...cess spaces before and after the string).         keep_accents (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `name_or_path`

Occurrences: 6

Context: ...odel_kwargs is None else sp_model_kwargs          name_or_path = kwargs.get("name_or_path")         if name_or_p...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `nbest_size`

Occurrences: 6

Context: ...g`: Enable subword regularization.             - `nbest_size`: Sampling parameters for unigram. Invalid for BP...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `non_printing_characters_re`

Occurrences: 3

Context: ...hitespace normalization in preprocessing.         non_printing_characters_re (`Pattern`):             The compiled regular exp...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `out_string`

Occurrences: 7

Context: ...      @staticmethod     def clean_up_tokenization(out_string: str) -> str:         """Returns the input string...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `out_type`

Occurrences: 1

Context: ...t(text)         return self.sp_model.encode(text, out_type=str)      def _convert_token_to_id(self, token: s...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `out_vocab_file`

Occurrences: 5

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `pad_token`

Occurrences: 10

Context: ...r or not to keep accents when tokenizing.         pad_token (`str`, *optional*):             The token used f...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `preprocess_text`

Occurrences: 4

Context: ...> int:         return len(self.sp_model)      def preprocess_text(self, text: str) -> str:         """         Retu...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `prev_is_special`

Occurrences: 4

Context: ...t_sub_tokens = []         out_string = ""         prev_is_special = False         for token in tokens:             ...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `remove_space`

Occurrences: 6

Context: ...t to lowercase the input when tokenizing.         remove_space (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `requires`

Occurrences: 2

Context: ...ilable, logging from ...utils.import_utils import requires   if is_torch_available():     import torch   log...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ..._fast(         self, text: Union[str, list[str]], return_tensors: Union[str, bool] = False     ) -> Union[list[int...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...zer.save_vocabulary     def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `save_vocabulary`

Occurrences: 2

Context: ...models.albert.tokenization_albert.AlbertTokenizer.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `sentencepiece`

Occurrences: 6

Context: ...e from typing import Any, Optional, Union  import sentencepiece as spm  from ...tokenization_utils import PreTrai...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `serialized_model_proto`

Occurrences: 1

Context: ...             content_spiece_model = self.sp_model.serialized_model_proto()                 fi.write(content_spiece_model) ...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...."""  import os import re import unicodedata from shutil import copyfile from typing import Any, Optional,...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `sp_model`

Occurrences: 16

Context: ...            BPE-dropout.      Attributes:         sp_model (`SentencePieceProcessor`):             The *Sent...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `sp_model_kwargs`

Occurrences: 11

Context: ...'<|endoftext|>', depending on model size.         sp_model_kwargs (`dict`, *optional*):             Will be passed ...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `token_ids`

Occurrences: 8

Context: ...    text = self.preprocess_text(text)             token_ids = self.sp_model.encode(text)         else:       ...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `tokenization_albert`

Occurrences: 5

Context: ...  )      # Copied from transformers.models.albert.tokenization_albert.AlbertTokenizer.__getstate__     def __getstate__...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...onal, Union  import sentencepiece as spm  from ...tokenization_utils import PreTrainedTokenizer from ...utils import i...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `torch`

Occurrences: 4

Context: ...rt requires   if is_torch_available():     import torch   logger = logging.get_logger(__name__) VOCAB_FIL...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...s.      Example usage:     ```python     >>> from transformers import GPTSw3Tokenizer      >>> tokenizer = GPTSw...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `transformers.models.albert.tokenization_albert.AlbertTokenizer.__getstate__`

Occurrences: 1

Context: ...           **kwargs,         )      # Copied from transformers.models.albert.tokenization_albert.AlbertTokenizer.__getstate__     def __getstate__(self):         state = self....

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `transformers.models.albert.tokenization_albert.AlbertTokenizer.__setstate__`

Occurrences: 1

Context: ..."] = None         return state      # Copied from transformers.models.albert.tokenization_albert.AlbertTokenizer.__setstate__     def __setstate__(self, d):         self.__dic...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `transformers.models.albert.tokenization_albert.AlbertTokenizer.get_vocab`

Occurrences: 1

Context: ...ns)          return out_string      # Copied from transformers.models.albert.tokenization_albert.AlbertTokenizer.get_vocab     def get_vocab(self) -> dict[str, int]:       ...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `transformers.models.albert.tokenization_albert.AlbertTokenizer.save_vocabulary`

Occurrences: 1

Context: ..._encoder)         return vocab      # Copied from transformers.models.albert.tokenization_albert.AlbertTokenizer.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `transformers.models.albert.tokenization_albert.AlbertTokenizer.vocab_size`

Occurrences: 1

Context: ...self.vocab_file)      @property     # Copied from transformers.models.albert.tokenization_albert.AlbertTokenizer.vocab_size     def vocab_size(self) -> int:         return l...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...port unicodedata from shutil import copyfile from typing import Any, Optional, Union  import sentencepiece...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `unicodedata`

Occurrences: 2

Context: ...he GPT-SW3 models."""  import os import re import unicodedata from shutil import copyfile from typing import An...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `unk_token`

Occurrences: 8

Context: ...pad>' or '<unk>' depending on model size.         unk_token (`str`, *optional*):             The unknown toke...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `vocab_file`

Occurrences: 12

Context: ...ogging.get_logger(__name__) VOCAB_FILES_NAMES = {"vocab_file": "spiece.model"}   @requires(backends=("sentence...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...rinting characters in preprocessing.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ...models.albert.tokenization_albert.AlbertTokenizer.vocab_size     def vocab_size(self) -> int:         return l...

[View in documentation](tokenization_gpt_sw3.py_docs.md)

