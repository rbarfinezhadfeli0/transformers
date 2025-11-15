# Keywords: tokenization_vits.py

**File**: `src/transformers/models/vits/tokenization_vits.py`
**Keywords extracted**: 53

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...o Enterprise Authors, the MMS-TTS Authors and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_vits.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ... is_phonemizer_available():                 raise ImportError("Please install the `phonemizer` Python package t...

[View in documentation](tokenization_vits.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...ptional, Union  from ...tokenization_utils import PreTrainedTokenizer from ...utils import is_phonemizer_available, is_...

[View in documentation](tokenization_vits.py_docs.md)

### `VitsTokenizer`

Occurrences: 2

Context: ...atch is not None     return has_non_roman   class VitsTokenizer(PreTrainedTokenizer):     """     Construct a VIT...

[View in documentation](tokenization_vits.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_file,         pad_to...

[View in documentation](tokenization_vits.py_docs.md)

### `_convert_id_to_token`

Occurrences: 2

Context: ... self.add_blank:             interspersed = [self._convert_id_to_token(0)] * (len(tokens) * 2 + 1)             intersper...

[View in documentation](tokenization_vits.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...ens[1::2]         return "".join(tokens)      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_vits.py_docs.md)

### `_preprocess_char`

Occurrences: 2

Context: ...    i += 1          return filtered_text      def _preprocess_char(self, text):         """Special treatment of char...

[View in documentation](tokenization_vits.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...()          return filtered_text, kwargs      def _tokenize(self, text: str) -> list[str]:         """Tokeniz...

[View in documentation](tokenization_vits.py_docs.md)

### `add_blank`

Occurrences: 8

Context: ...ional*):             Language identifier.         add_blank (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_vits.py_docs.md)

### `added_tokens_encoder`

Occurrences: 2

Context: ...range(self.vocab_size)}         vocab.update(self.added_tokens_encoder)         return vocab      def normalize_text(sel...

[View in documentation](tokenization_vits.py_docs.md)

### `all_vocabulary`

Occurrences: 2

Context: ...t may be part or entirely upper-cased."""         all_vocabulary = list(self.encoder.keys()) + list(self.added_tok...

[View in documentation](tokenization_vits.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_vits.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...)      def get_vocab(self):         vocab = {self.convert_ids_to_tokens(i): i for i in range(self.vocab_size)}         vo...

[View in documentation](tokenization_vits.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...ns = interspersed          return tokens      def convert_tokens_to_string(self, tokens: list[str]) -> str:         if self....

[View in documentation](tokenization_vits.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...son.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          return (vocab_file,)   __...

[View in documentation](tokenization_vits.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> Union[tuple[str], None]...

[View in documentation](tokenization_vits.py_docs.md)

### `filtered_text`

Occurrences: 15

Context: ... + list(self.added_tokens_encoder.keys())         filtered_text = ""          i = 0         while i < len(input_s...

[View in documentation](tokenization_vits.py_docs.md)

### `found_match`

Occurrences: 3

Context: ...         while i < len(input_string):             found_match = False             for word in all_vocabulary:  ...

[View in documentation](tokenization_vits.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...able():     import uroman as ur  logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_vits.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...(self):         return len(self.encoder)      def get_vocab(self):         vocab = {self.convert_ids_to_token...

[View in documentation](tokenization_vits.py_docs.md)

### `has_non_roman`

Occurrences: 2

Context: ...atch = non_roman_pattern.search(input_string)     has_non_roman = match is not None     return has_non_roman   cl...

[View in documentation](tokenization_vits.py_docs.md)

### `has_non_roman_characters`

Occurrences: 2

Context: ..._FILES_NAMES = {"vocab_file": "vocab.json"}   def has_non_roman_characters(input_string):     # Find any character outside t...

[View in documentation](tokenization_vits.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_vits.py_docs.md)

### `input_string`

Occurrences: 6

Context: ...le": "vocab.json"}   def has_non_roman_characters(input_string):     # Find any character outside the ASCII rang...

[View in documentation](tokenization_vits.py_docs.md)

### `is_phonemizer_available`

Occurrences: 3

Context: ...s import PreTrainedTokenizer from ...utils import is_phonemizer_available, is_uroman_available, logging   if is_phonemizer_...

[View in documentation](tokenization_vits.py_docs.md)

### `is_split_into_words`

Occurrences: 2

Context: ...repare_for_tokenization(         self, text: str, is_split_into_words: bool = False, normalize: Optional[bool] = None, ...

[View in documentation](tokenization_vits.py_docs.md)

### `is_uroman`

Occurrences: 7

Context: ... to convert the input text into phonemes.         is_uroman (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_vits.py_docs.md)

### `is_uroman_available`

Occurrences: 3

Context: ...zer from ...utils import is_phonemizer_available, is_uroman_available, logging   if is_phonemizer_available():     impo...

[View in documentation](tokenization_vits.py_docs.md)

### `json`

Occurrences: 4

Context: ...cense. """Tokenization class for VITS."""  import json import os import re from typing import Any, Optio...

[View in documentation](tokenization_vits.py_docs.md)

### `kwargs`

Occurrences: 9

Context: ...honemize=True,         is_uroman=False,         **kwargs,     ) -> None:         with open(vocab_file, enc...

[View in documentation](tokenization_vits.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_vits.py_docs.md)

### `non_roman_pattern`

Occurrences: 2

Context: ... # Find any character outside the ASCII range     non_roman_pattern = re.compile(r"[^\x00-\x7F]")      # Search the i...

[View in documentation](tokenization_vits.py_docs.md)

### `normalize_text`

Occurrences: 2

Context: ...ded_tokens_encoder)         return vocab      def normalize_text(self, input_string):         """Lowercase the inp...

[View in documentation](tokenization_vits.py_docs.md)

### `pad_token`

Occurrences: 3

Context: ...init__(         self,         vocab_file,         pad_token="<pad>",         unk_token="<unk>",         langu...

[View in documentation](tokenization_vits.py_docs.md)

### `phonemizer`

Occurrences: 3

Context: ...ogging   if is_phonemizer_available():     import phonemizer  if is_uroman_available():     import uroman as u...

[View in documentation](tokenization_vits.py_docs.md)

### `prepare_for_tokenization`

Occurrences: 1

Context: ...xt.replace("ț", "ţ")         return text      def prepare_for_tokenization(         self, text: str, is_split_into_words: bo...

[View in documentation](tokenization_vits.py_docs.md)

### `preserve_punctuation`

Occurrences: 1

Context: ...eak",                 strip=True,                 preserve_punctuation=True,                 with_stress=True,          ...

[View in documentation](tokenization_vits.py_docs.md)

### `romanize_string`

Occurrences: 1

Context: ...r.Uroman()                 filtered_text = uroman.romanize_string(filtered_text)          if self.phonemize:       ...

[View in documentation](tokenization_vits.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...decoder.get(index)      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> U...

[View in documentation](tokenization_vits.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ..."         return self.decoder.get(index)      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_vits.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...       f.write(json.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          return...

[View in documentation](tokenization_vits.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ... from typing import Any, Optional, Union  from ...tokenization_utils import PreTrainedTokenizer from ...utils import i...

[View in documentation](tokenization_vits.py_docs.md)

### `typing`

Occurrences: 1

Context: ...or VITS."""  import json import os import re from typing import Any, Optional, Union  from ...tokenization...

[View in documentation](tokenization_vits.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ...   vocab_file,         pad_token="<pad>",         unk_token="<unk>",         language=None,         add_blank...

[View in documentation](tokenization_vits.py_docs.md)

### `uroman`

Occurrences: 9

Context: ... phonemizer  if is_uroman_available():     import uroman as ur  logger = logging.get_logger(__name__)  VOC...

[View in documentation](tokenization_vits.py_docs.md)

### `vocab_file`

Occurrences: 8

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.json"}   def has_non_roman_characters(in...

[View in documentation](tokenization_vits.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ... the input text prior to tokenizing.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_vits.py_docs.md)

### `vocab_handle`

Occurrences: 2

Context: ...       with open(vocab_file, encoding="utf-8") as vocab_handle:             self.encoder = json.load(vocab_handl...

[View in documentation](tokenization_vits.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...       **kwargs,         )      @property     def vocab_size(self):         return len(self.encoder)      def ...

[View in documentation](tokenization_vits.py_docs.md)

### `with_stress`

Occurrences: 1

Context: ...       preserve_punctuation=True,                 with_stress=True,             )             filtered_text = r...

[View in documentation](tokenization_vits.py_docs.md)

