# Keywords: tokenization_wav2vec2_phoneme.py

**File**: `src/transformers/models/wav2vec2_phoneme/tokenization_wav2vec2_phoneme.py`
**Keywords extracted**: 103

---

## Keyword Index

### `AddedToken`

Occurrences: 3

Context: ...dTokenizer from ...tokenization_utils_base import AddedToken from ...utils import (     ModelOutput,     loggi...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `BACKENDS`

Occurrences: 2

Context: ...onemizer")         from phonemizer.backend import BACKENDS          self.backend = BACKENDS[self.phonemizer_...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...=utf-8 # Copyright 2021 The Facebook Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `ListOfDict`

Occurrences: 3

Context: ..., }   # Wav2Vec2Phoneme has no max input length   ListOfDict = list[dict[str, Union[int, str]]]   @dataclass c...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ...base import AddedToken from ...utils import (     ModelOutput,     logging,     requires_backends,     to_py_ob...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 4

Context: ...rt numpy as np  from ...tokenization_utils import PreTrainedTokenizer from ...tokenization_utils_base import AddedToken...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `Separator`

Occurrences: 2

Context: ... -> str:         from phonemizer.separator import Separator          word_delimiter = self.word_delimiter_tok...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ... from itertools import groupby from typing import TYPE_CHECKING, Any, Optional, Union  import numpy as np  from ....

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...s) != len(processed_chars):                 raise ValueError(                     f"`char_offsets`: {char_offs...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `Wav2Vec2PhonemeCTCTokenizer`

Occurrences: 3

Context: ...utput(ModelOutput):     """     Output type of [` Wav2Vec2PhonemeCTCTokenizer`], with transcription.      Args:         text (l...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_file,         bos_to...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `_add_tokens`

Occurrences: 2

Context: ...ded_tokens_encoder)         return vocab      def _add_tokens(self, new_tokens: Union[list[str], list[AddedToke...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `_compute_offsets`

Occurrences: 2

Context: ...one             )             char_offsets = self._compute_offsets(                 char_repetitions, chars, self.pa...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...token, self.encoder.get(self.unk_token))      def _convert_id_to_token(self, index: int) -> str:         """Converts an ...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...oken = self.convert_tokens_to_ids(value)      def _convert_token_to_id(self, token: str) -> int:         """Converts a t...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `_decode`

Occurrences: 3

Context: ...token, offsets))          return offsets      def _decode(         self,         token_ids: list[int],     ...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...nemizer_lang)          return (text, {})      def _tokenize(self, text, **kwargs):         """         Conver...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...ct(self.encoder.copy())         vocab.update(self.added_tokens_encoder)         return vocab      def _add_tokens(self, ...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `all_special_ids`

Occurrences: 1

Context: ...         if skip_special_tokens and token in self.all_special_ids:                 continue             result.appe...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...el.wav2vec2_phoneme.tokenization_wav2vec2_phoneme.batch_decode`] works the same way with                 phoneme...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `batch_decoded`

Occurrences: 4

Context: ...output_char_offsets == True`.         """         batch_decoded = [             self.decode(                 seq,...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...          File containing the vocabulary.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `char_offsets`

Occurrences: 13

Context: ...t from. Usually the speech transcription.         char_offsets (list of `list[dict[str, Union[int, str]]]` or `l...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `char_repetitions`

Occurrences: 5

Context: ...oding         if group_tokens:             chars, char_repetitions = zip(*((token, len(list(group_iter))) for token,...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `class`

Occurrences: 3

Context: ... # limitations under the License. """Tokenization class for Wav2Vec2Phoneme."""  import json import os fr...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `clean_up_tokenization`

Occurrences: 1

Context: ...n_up_tokenization_spaces:             text = self.clean_up_tokenization(text)          if output_char_offsets:           ...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 14

Context: ...       skip_special_tokens: bool = False,         clean_up_tokenization_spaces: Optional[bool] = None,         group_tokens: boo...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 2

Context: ...tokens         """         filtered_tokens = self.convert_ids_to_tokens(token_ids, skip_special_tokens=skip_special_token...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 4

Context: ...None:             return None         return self.convert_tokens_to_ids(self.word_delimiter_token)      @word_delimiter_t...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 4

Context: ...x, self.unk_token)         return result      def convert_tokens_to_string(         self,         tokens: list[str],        ...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `ctc_token`

Occurrences: 2

Context: ...   char_repetitions: list[int], chars: list[str], ctc_token: int, word_delimiter_token: Optional[int] = None ...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...""  import json import os from dataclasses import dataclass from itertools import groupby from typing import ...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...r Wav2Vec2Phoneme."""  import json import os from dataclasses import dataclass from itertools import groupby fr...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `decode`

Occurrences: 7

Context: ... need docs for `output_char_offsets` here     def decode(         self,         token_ids: Union[int, list...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `do_phonemize`

Occurrences: 15

Context: ... batching sequences of different lengths.         do_phonemize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `end_indices`

Occurrences: 3

Context: ...   ) -> list[dict[str, Union[str, int]]]:         end_indices = np.asarray(char_repetitions).cumsum()         s...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `end_offset`

Occurrences: 1

Context: ...s = [             {"char": t, "start_offset": s, "end_offset": e} for t, s, e in zip(chars, start_indices, end...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...son.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          return (vocab_file,)   __...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...         The beginning of sentence token.         eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `filter_word_delimiter_token`

Occurrences: 6

Context: ...ces_between_special_tokens: bool = False,         filter_word_delimiter_token: bool = True,         output_char_offsets: bool =...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `filtered_tokens`

Occurrences: 2

Context: ... individually on added tokens         """         filtered_tokens = self.convert_ids_to_tokens(token_ids, skip_spec...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `from`

Occurrences: 13

Context: ...ss for Wav2Vec2Phoneme."""  import json import os from dataclasses import dataclass from itertools impor...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...res_backends,     to_py_obj, )   logger = logging.get_logger(__name__)   if TYPE_CHECKING:     import torch   ...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...-> int:         return len(self.decoder)      def get_vocab(self) -> dict:         vocab = dict(self.encoder....

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `group_iter`

Occurrences: 2

Context: ... chars, char_repetitions = zip(*((token, len(list(group_iter))) for token, group_iter in groupby(tokens)))    ...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `group_tokens`

Occurrences: 5

Context: ...         self,         tokens: list[str],         group_tokens: bool = True,         spaces_between_special_toke...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `groupby`

Occurrences: 2

Context: ...ataclasses import dataclass from itertools import groupby from typing import TYPE_CHECKING, Any, Optional, ...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `init_backend`

Occurrences: 4

Context: ...ackend          if do_phonemize:             self.init_backend(self.phonemizer_lang)          with open(vocab_fi...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `is_split_into_words`

Occurrences: 3

Context: ...ization(         self,         text: str,         is_split_into_words: bool = False,         phonemizer_lang: Optional[...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `itertools`

Occurrences: 1

Context: ... import os from dataclasses import dataclass from itertools import groupby from typing import TYPE_CHECKING, ...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `json`

Occurrences: 5

Context: ...okenization class for Wav2Vec2Phoneme."""  import json import os from dataclasses import dataclass from ...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `kwargs`

Occurrences: 14

Context: ...nemizer#readme). for more information.          **kwargs             Additional keyword arguments passed a...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `language_switch`

Occurrences: 1

Context: ...ACKENDS[self.phonemizer_backend](phonemizer_lang, language_switch="remove-flags")      def prepare_for_tokenization...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `new_tokens`

Occurrences: 2

Context: ...)         return vocab      def _add_tokens(self, new_tokens: Union[list[str], list[AddedToken]], special_toke...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...mport TYPE_CHECKING, Any, Optional, Union  import numpy as np  from ...tokenization_utils import PreTrain...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `output_char_offsets`

Occurrences: 19

Context: ...filter_word_delimiter_token: bool = True,         output_char_offsets: bool = False,     ) -> str:         """         ...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `output_word_offsets`

Occurrences: 2

Context: ...er                 understand how to make use of `output_word_offsets`.                 [`~model.wav2vec2_phoneme.token...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `pad_token`

Occurrences: 7

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `phone_delimiter_token`

Occurrences: 11

Context: ...token="<unk>",         pad_token="<pad>",         phone_delimiter_token=" ",         word_delimiter_token=None,         d...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `phone_delimiter_token_id`

Occurrences: 3

Context: ...lf._phone_delimiter_token)      @property     def phone_delimiter_token_id(self) -> Optional[int]:         """         `Opti...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `phonemize`

Occurrences: 5

Context: ... " + text          # set whether tokenizer should phonemize or not         if do_phonemize is not None:      ...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `phonemizer.backend`

Occurrences: 1

Context: ...equires_backends(self, "phonemizer")         from phonemizer.backend import BACKENDS          self.backend = BACKENDS[...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `phonemizer.separator`

Occurrences: 1

Context: ..._lang: Optional[str] = None) -> str:         from phonemizer.separator import Separator          word_delimiter = self.w...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `phonemizer_backend`

Occurrences: 7

Context: ...nizer should phonetize the input text to.         phonemizer_backend (`str`, *optional*. defaults to `"espeak"`):     ...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `phonemizer_lang`

Occurrences: 24

Context: ... `do_phonemize` should be set to `False`.         phonemizer_lang (`str`, *optional*, defaults to `"en-us"`):      ...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `prepare_for_tokenization`

Occurrences: 1

Context: ...er_lang, language_switch="remove-flags")      def prepare_for_tokenization(         self,         text: str,         is_spli...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `processed_chars`

Occurrences: 8

Context: ...ad_token which is used as CTC-blank token         processed_chars = list(filter(lambda char: char != self.pad_token...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `processed_tokens`

Occurrences: 2

Context: ...            f"`char_offsets`: {char_offsets} and `processed_tokens`: {processed_chars}"                     " have t...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ....utils import (     ModelOutput,     logging,     requires_backends,     to_py_obj, )   logger = logging.get_logger(_...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...turn batch_decoded      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...coded[0]})          return batch_decoded      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `skip_special_tokens`

Occurrences: 12

Context: ...      self,         token_ids: list[int],         skip_special_tokens: bool = False,         clean_up_tokenization_spac...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...       f.write(json.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          return...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `spaces_between_special_tokens`

Occurrences: 4

Context: ...[str],         group_tokens: bool = True,         spaces_between_special_tokens: bool = False,         filter_word_delimiter_toke...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `special_tokens`

Occurrences: 3

Context: ..., new_tokens: Union[list[str], list[AddedToken]], special_tokens: bool = False) -> int:         # Overwritten to n...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `start_indices`

Occurrences: 2

Context: ...s = np.asarray(char_repetitions).cumsum()         start_indices = np.concatenate(([0], end_indices[:-1]))        ...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `start_offset`

Occurrences: 1

Context: ...]))          offsets = [             {"char": t, "start_offset": s, "end_offset": e} for t, s, e in zip(chars, s...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `string_output`

Occurrences: 3

Context: ...ontinue             result.append(token)          string_output = self.convert_tokens_to_string(             resu...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `to_add`

Occurrences: 4

Context: ...nt:         # Overwritten to never strip!         to_add = []         for token in new_tokens:            ...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `to_py_obj`

Occurrences: 2

Context: ...elOutput,     logging,     requires_backends,     to_py_obj, )   logger = logging.get_logger(__name__)   if T...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `token_ids`

Occurrences: 9

Context: ...n offsets      def _decode(         self,         token_ids: list[int],         skip_special_tokens: bool = F...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...Any, Optional, Union  import numpy as np  from ...tokenization_utils import PreTrainedTokenizer from ...tokenization_u...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `tokenization_utils_base`

Occurrences: 3

Context: ...nization_utils import PreTrainedTokenizer from ...tokenization_utils_base import AddedToken from ...utils import (     Mode...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `tokenizer_config`

Occurrences: 1

Context: ...ile": "vocab.json",     "tokenizer_config_file": "tokenizer_config.json", }   # Wav2Vec2Phoneme has no max input len...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `tokenizer_config_file`

Occurrences: 1

Context: ...ES_NAMES = {     "vocab_file": "vocab.json",     "tokenizer_config_file": "tokenizer_config.json", }   # Wav2Vec2Phoneme ...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `torch`

Occurrences: 5

Context: ...t_logger(__name__)   if TYPE_CHECKING:     import torch   VOCAB_FILES_NAMES = {     "vocab_file": "vocab....

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `typing`

Occurrences: 1

Context: ...port dataclass from itertools import groupby from typing import TYPE_CHECKING, Any, Optional, Union  impor...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `unk_token`

Occurrences: 6

Context: ...):             The end of sentence token.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `vocab_file`

Occurrences: 8

Context: ...NG:     import torch   VOCAB_FILES_NAMES = {     "vocab_file": "vocab.json",     "tokenizer_config_file": "tok...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...sed along to [`PreTrainedTokenizer`]     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `vocab_handle`

Occurrences: 2

Context: ...       with open(vocab_file, encoding="utf-8") as vocab_handle:             self.encoder = json.load(vocab_handl...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       **kwargs,         )      @property     def vocab_size(self) -> int:         return len(self.decoder)   ...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `word_delimiter`

Occurrences: 2

Context: ...om phonemizer.separator import Separator          word_delimiter = self.word_delimiter_token + " " if self.word_de...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `word_delimiter_token`

Occurrences: 20

Context: ...pad>",         phone_delimiter_token=" ",         word_delimiter_token=None,         do_phonemize=True,         phonemiz...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `word_delimiter_token_for_offsets`

Occurrences: 2

Context: ... None         if output_char_offsets:             word_delimiter_token_for_offsets = (                 self.word_delimiter_token if ...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

### `word_delimiter_token_id`

Occurrences: 3

Context: ...elf._word_delimiter_token)      @property     def word_delimiter_token_id(self) -> Optional[int]:         """         `Opti...

[View in documentation](tokenization_wav2vec2_phoneme.py_docs.md)

