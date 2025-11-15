# Keywords: tokenization_jukebox.py

**File**: `src/transformers/models/deprecated/jukebox/tokenization_jukebox.py`
**Keywords extracted**: 89

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ... import regex  from ....tokenization_utils import AddedToken, PreTrainedTokenizer from ....tokenization_utils_...

[View in documentation](tokenization_jukebox.py_docs.md)

### `BatchEncoding`

Occurrences: 3

Context: ...Tokenizer from ....tokenization_utils_base import BatchEncoding from ....utils import TensorType, is_torch_availa...

[View in documentation](tokenization_jukebox.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The Open AI Team Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_jukebox.py_docs.md)

### `INFINITY`

Occurrences: 2

Context: ...rt re import unicodedata from json.encoder import INFINITY from typing import Any, Optional, Union  import n...

[View in documentation](tokenization_jukebox.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...f not is_torch_available():                 raise ImportError("Unable to convert output to PyTorch tensors form...

[View in documentation](tokenization_jukebox.py_docs.md)

### `JukeboxTokenizer`

Occurrences: 4

Context: ...son",     "genres_file": "genres.json", }   class JukeboxTokenizer(PreTrainedTokenizer):     """     Constructs a Ju...

[View in documentation](tokenization_jukebox.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...x  from ....tokenization_utils import AddedToken, PreTrainedTokenizer from ....tokenization_utils_base import BatchEnco...

[View in documentation](tokenization_jukebox.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...   raise ImportError("Unable to convert output to PyTorch tensors format, PyTorch is not installed.")      ...

[View in documentation](tokenization_jukebox.py_docs.md)

### `SentencePieces`

Occurrences: 1

Context: ...or sub-words for sub-word-based vocabularies (BPE/SentencePieces/WordPieces).          Do NOT take care of added t...

[View in documentation](tokenization_jukebox.py_docs.md)

### `TensorType`

Occurrences: 8

Context: ...s_base import BatchEncoding from ....utils import TensorType, is_torch_available, logging from ....utils.gener...

[View in documentation](tokenization_jukebox.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...s)         except:  # noqa E722             raise ValueError(                 "Unable to create tensor, you sh...

[View in documentation](tokenization_jukebox.py_docs.md)

### `WordPieces`

Occurrences: 1

Context: ...r sub-word-based vocabularies (BPE/SentencePieces/WordPieces).          Do NOT take care of added tokens. Only...

[View in documentation](tokenization_jukebox.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...h."             )          return inputs      def __call__(self, artist, genres, lyrics="", return_tensors="...

[View in documentation](tokenization_jukebox.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._names = ["input_ids", "attention_mask"]      def __init__(         self,         artists_file,         genr...

[View in documentation](tokenization_jukebox.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...(artists_file, genres_file, lyrics_file)      def _convert_id_to_token(self, artists_index, genres_index, lyric_index): ...

[View in documentation](tokenization_jukebox.py_docs.md)

### `_convert_token_to_id`

Occurrences: 2

Context: ...encoder": self.lyrics_encoder,         }      def _convert_token_to_id(self, list_artists, list_genres, list_lyrics):   ...

[View in documentation](tokenization_jukebox.py_docs.md)

### `_normalize`

Occurrences: 3

Context: ...        else:                 artists[idx] = self._normalize(artists[idx]) + ".v2"                 genres[idx]...

[View in documentation](tokenization_jukebox.py_docs.md)

### `_run_strip_accents`

Occurrences: 2

Context: ...,:;!?\-+'\"()\[\] \t\n]+")          lyrics = self._run_strip_accents(lyrics)         lyrics = lyrics.replace("\\", "\n...

[View in documentation](tokenization_jukebox.py_docs.md)

### `_tokenize`

Occurrences: 2

Context: ...eturn artists_id, list_genres, lyric_ids      def _tokenize(self, lyrics):         """         Converts a str...

[View in documentation](tokenization_jukebox.py_docs.md)

### `add_prefix_space`

Occurrences: 1

Context: ...     You can get around that behavior by passing `add_prefix_space=True` when instantiating this tokenizer or when y...

[View in documentation](tokenization_jukebox.py_docs.md)

### `artists_decoder`

Occurrences: 2

Context: ...lf.out_of_vocab = regex.compile(oov)         self.artists_decoder = {v: k for k, v in self.artists_encoder.items()}...

[View in documentation](tokenization_jukebox.py_docs.md)

### `artists_encoder`

Occurrences: 7

Context: ...coding="utf-8") as vocab_handle:             self.artists_encoder = json.load(vocab_handle)          with open(genr...

[View in documentation](tokenization_jukebox.py_docs.md)

### `artists_file`

Occurrences: 8

Context: ....get_logger(__name__)  VOCAB_FILES_NAMES = {     "artists_file": "artists.json",     "lyrics_file": "lyrics.json...

[View in documentation](tokenization_jukebox.py_docs.md)

### `artists_id`

Occurrences: 4

Context: ...   the lyrics token sequence.         """         artists_id = [self.artists_encoder.get(artist, 0) for artist...

[View in documentation](tokenization_jukebox.py_docs.md)

### `artists_index`

Occurrences: 3

Context: ... lyrics_file)      def _convert_id_to_token(self, artists_index, genres_index, lyric_index):         """         ...

[View in documentation](tokenization_jukebox.py_docs.md)

### `artists_tokens`

Occurrences: 2

Context: ...   genres = [genres] * len(self.version)          artists_tokens, genres_tokens, lyrics_tokens = self.tokenize(art...

[View in documentation](tokenization_jukebox.py_docs.md)

### `as_tensor`

Occurrences: 3

Context: ...nstalled.")             import torch              as_tensor = torch.tensor             is_tensor = torch.is_t...

[View in documentation](tokenization_jukebox.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         artist...

[View in documentation](tokenization_jukebox.py_docs.md)

### `attention_masks`

Occurrences: 3

Context: ...ts_tokens, genres_tokens, lyrics_tokens)          attention_masks = [-INFINITY] * len(full_tokens[-1])         inpu...

[View in documentation](tokenization_jukebox.py_docs.md)

### `convert_lyric_tokens_to_string`

Occurrences: 1

Context: ..._", text).strip("_")         return text      def convert_lyric_tokens_to_string(self, lyrics: list[str]) -> str:         return "...

[View in documentation](tokenization_jukebox.py_docs.md)

### `convert_to_tensors`

Occurrences: 2

Context: ... -> str:         return " ".join(lyrics)      def convert_to_tensors(         self, inputs, tensor_type: Optional[Unio...

[View in documentation](tokenization_jukebox.py_docs.md)

### `ensure_ascii`

Occurrences: 3

Context: ...         f.write(json.dumps(self.artists_encoder, ensure_ascii=False))          genres_file = os.path.join(     ...

[View in documentation](tokenization_jukebox.py_docs.md)

### `filename_prefix`

Occurrences: 8

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         """...

[View in documentation](tokenization_jukebox.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...oxTokenizer      >>> tokenizer = JukeboxTokenizer.from_pretrained("openai/jukebox-1b-lyrics")     >>> tokenizer("Al...

[View in documentation](tokenization_jukebox.py_docs.md)

### `full_tokens`

Occurrences: 3

Context: ..., genres, lyrics)         artists_id, genres_ids, full_tokens = self._convert_token_to_id(artists_tokens, genre...

[View in documentation](tokenization_jukebox.py_docs.md)

### `genres_decoder`

Occurrences: 2

Context: ..., v in self.artists_encoder.items()}         self.genres_decoder = {v: k for k, v in self.genres_encoder.items()} ...

[View in documentation](tokenization_jukebox.py_docs.md)

### `genres_encoder`

Occurrences: 7

Context: ...coding="utf-8") as vocab_handle:             self.genres_encoder = json.load(vocab_handle)          with open(lyri...

[View in documentation](tokenization_jukebox.py_docs.md)

### `genres_file`

Occurrences: 8

Context: ...sts.json",     "lyrics_file": "lyrics.json",     "genres_file": "genres.json", }   class JukeboxTokenizer(PreTr...

[View in documentation](tokenization_jukebox.py_docs.md)

### `genres_ids`

Occurrences: 2

Context: ...enize(artist, genres, lyrics)         artists_id, genres_ids, full_tokens = self._convert_token_to_id(artists_...

[View in documentation](tokenization_jukebox.py_docs.md)

### `genres_index`

Occurrences: 3

Context: ...    def _convert_id_to_token(self, artists_index, genres_index, lyric_index):         """         Converts an in...

[View in documentation](tokenization_jukebox.py_docs.md)

### `genres_tokens`

Occurrences: 2

Context: ...res] * len(self.version)          artists_tokens, genres_tokens, lyrics_tokens = self.tokenize(artist, genres, ly...

[View in documentation](tokenization_jukebox.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ....generic import is_numpy_array   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {     "artists_fil...

[View in documentation](tokenization_jukebox.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...nres_encoder) + len(self.lyrics_encoder)      def get_vocab(self):         return {             "artists_enco...

[View in documentation](tokenization_jukebox.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ..."Alan Jackson", "Country Rock", "old town road")["input_ids"]     [tensor([[   0,    0,    0, 6785,  546,   4...

[View in documentation](tokenization_jukebox.py_docs.md)

### `is_numpy_array`

Occurrences: 2

Context: ..._available, logging from ....utils.generic import is_numpy_array   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_jukebox.py_docs.md)

### `is_split_into_words`

Occurrences: 2

Context: ...    self, artists: str, genres: str, lyrics: str, is_split_into_words: bool = False     ) -> tuple[str, str, str, dict[...

[View in documentation](tokenization_jukebox.py_docs.md)

### `is_tensor`

Occurrences: 4

Context: ...             as_tensor = torch.tensor             is_tensor = torch.is_tensor         else:             as_te...

[View in documentation](tokenization_jukebox.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...t BatchEncoding from ....utils import TensorType, is_torch_available, logging from ....utils.generic import is_numpy_a...

[View in documentation](tokenization_jukebox.py_docs.md)

### `json`

Occurrences: 11

Context: ...kenization classes for OpenAI Jukebox."""  import json import os import re import unicodedata from json....

[View in documentation](tokenization_jukebox.py_docs.md)

### `json.encoder`

Occurrences: 1

Context: ... json import os import re import unicodedata from json.encoder import INFINITY from typing import Any, Optional,...

[View in documentation](tokenization_jukebox.py_docs.md)

### `list_artists`

Occurrences: 2

Context: ...er,         }      def _convert_token_to_id(self, list_artists, list_genres, list_lyrics):         """Converts t...

[View in documentation](tokenization_jukebox.py_docs.md)

### `list_genres`

Occurrences: 8

Context: ...     def _convert_token_to_id(self, list_artists, list_genres, list_lyrics):         """Converts the artist, ge...

[View in documentation](tokenization_jukebox.py_docs.md)

### `list_lyrics`

Occurrences: 2

Context: ...vert_token_to_id(self, list_artists, list_genres, list_lyrics):         """Converts the artist, genre and lyric...

[View in documentation](tokenization_jukebox.py_docs.md)

### `lyric_ids`

Occurrences: 2

Context: ...elf.n_genres - len(list_genres[genres]))          lyric_ids = [[self.lyrics_encoder.get(character, 0) for cha...

[View in documentation](tokenization_jukebox.py_docs.md)

### `lyric_index`

Occurrences: 3

Context: ...rt_id_to_token(self, artists_index, genres_index, lyric_index):         """         Converts an index (integer)...

[View in documentation](tokenization_jukebox.py_docs.md)

### `lyrics_decoder`

Occurrences: 4

Context: ...k, v in self.genres_encoder.items()}         self.lyrics_decoder = {v: k for k, v in self.lyrics_encoder.items()} ...

[View in documentation](tokenization_jukebox.py_docs.md)

### `lyrics_encoder`

Occurrences: 9

Context: ...coding="utf-8") as vocab_handle:             self.lyrics_encoder = json.load(vocab_handle)          oov = r"[^A-Za...

[View in documentation](tokenization_jukebox.py_docs.md)

### `lyrics_file`

Occurrences: 8

Context: ...AMES = {     "artists_file": "artists.json",     "lyrics_file": "lyrics.json",     "genres_file": "genres.json"...

[View in documentation](tokenization_jukebox.py_docs.md)

### `lyrics_tokens`

Occurrences: 2

Context: ....version)          artists_tokens, genres_tokens, lyrics_tokens = self.tokenize(artist, genres, lyrics)         a...

[View in documentation](tokenization_jukebox.py_docs.md)

### `max_n_lyric_tokens`

Occurrences: 6

Context: ... number of genres to use for composition.         max_n_lyric_tokens (`int`, `optional`, defaults to 512):            ...

[View in documentation](tokenization_jukebox.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_jukebox.py_docs.md)

### `n_genres`

Occurrences: 8

Context: ...genres on which the model should be conditioned (`n_genres`).     ```python     >>> from transformers import...

[View in documentation](tokenization_jukebox.py_docs.md)

### `n_vocab`

Occurrences: 3

Context: ...:;!?\-'\"()\[\] \t\n]+"         # In v2, we had a n_vocab=80 and in v3 we missed + and so n_vocab=79 of cha...

[View in documentation](tokenization_jukebox.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...Y from typing import Any, Optional, Union  import numpy as np import regex  from ....tokenization_utils i...

[View in documentation](tokenization_jukebox.py_docs.md)

### `out_of_vocab`

Occurrences: 4

Context: ... oov = oov.replace(r"\-'", r"\-+'")          self.out_of_vocab = regex.compile(oov)         self.artists_decoder...

[View in documentation](tokenization_jukebox.py_docs.md)

### `prepare_for_tokenization`

Occurrences: 2

Context: ...         """         artist, genre, lyrics = self.prepare_for_tokenization(artist, genre, lyrics)         lyrics = self._tok...

[View in documentation](tokenization_jukebox.py_docs.md)

### `prepend_batch_axis`

Occurrences: 3

Context: ...or_type: Optional[Union[str, TensorType]] = None, prepend_batch_axis: bool = False     ):         """         Convert ...

[View in documentation](tokenization_jukebox.py_docs.md)

### `regex`

Occurrences: 4

Context: ...t Any, Optional, Union  import numpy as np import regex  from ....tokenization_utils import AddedToken, P...

[View in documentation](tokenization_jukebox.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...    def __call__(self, artist, genres, lyrics="", return_tensors="pt") -> BatchEncoding:         """Convert the ra...

[View in documentation](tokenization_jukebox.py_docs.md)

### `save_directory`

Occurrences: 8

Context: ... attention_masks})      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_jukebox.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...ds, "attention_masks": attention_masks})      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_jukebox.py_docs.md)

### `tensor_type`

Occurrences: 7

Context: ...    def convert_to_tensors(         self, inputs, tensor_type: Optional[Union[str, TensorType]] = None, prepend...

[View in documentation](tokenization_jukebox.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ... Union  import numpy as np import regex  from ....tokenization_utils import AddedToken, PreTrainedTokenizer from ....t...

[View in documentation](tokenization_jukebox.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...s import AddedToken, PreTrainedTokenizer from ....tokenization_utils_base import BatchEncoding from ....utils import Tensor...

[View in documentation](tokenization_jukebox.py_docs.md)

### `tokenize`

Occurrences: 3

Context: ...sily handled         return list(lyrics)      def tokenize(self, artist, genre, lyrics, **kwargs):         "...

[View in documentation](tokenization_jukebox.py_docs.md)

### `torch`

Occurrences: 3

Context: ...t, PyTorch is not installed.")             import torch              as_tensor = torch.tensor            ...

[View in documentation](tokenization_jukebox.py_docs.md)

### `total_length`

Occurrences: 1

Context: ... to their index using the vocabulary.         The total_length, offset and duration have to be provided in order...

[View in documentation](tokenization_jukebox.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ditioned (`n_genres`).     ```python     >>> from transformers import JukeboxTokenizer      >>> tokenizer = Juke...

[View in documentation](tokenization_jukebox.py_docs.md)

### `typing`

Occurrences: 1

Context: ...nicodedata from json.encoder import INFINITY from typing import Any, Optional, Union  import numpy as np i...

[View in documentation](tokenization_jukebox.py_docs.md)

### `unicodedata`

Occurrences: 3

Context: ...kebox."""  import json import os import re import unicodedata from json.encoder import INFINITY from typing imp...

[View in documentation](tokenization_jukebox.py_docs.md)

### `unk_token`

Occurrences: 9

Context: ...  Maximum number of lyric tokens to keep.         unk_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_jukebox.py_docs.md)

### `various`

Occurrences: 1

Context: ...s not allow that and only supports composing from various genres.      Args:         artists_file (`str`): ...

[View in documentation](tokenization_jukebox.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...o be this             token instead.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_jukebox.py_docs.md)

### `vocab_handle`

Occurrences: 6

Context: ...     with open(artists_file, encoding="utf-8") as vocab_handle:             self.artists_encoder = json.load(voc...

[View in documentation](tokenization_jukebox.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       **kwargs,         )      @property     def vocab_size(self):         return len(self.artists_encoder) +...

[View in documentation](tokenization_jukebox.py_docs.md)

