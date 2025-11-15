# Keywords: tokenization_wav2vec2.py

**File**: `src/transformers/models/wav2vec2/tokenization_wav2vec2.py`
**Keywords extracted**: 144

---

## Keyword Index

### `AddedToken`

Occurrences: 5

Context: ...dTokenizer from ...tokenization_utils_base import AddedToken, BatchEncoding from ...utils import (     ModelOu...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 2

Context: ...      >>> from transformers import AutoTokenizer, AutoFeatureExtractor, AutoModelForCTC         >>> from datasets import...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ... for a model         >>> from transformers import AutoTokenizer, AutoFeatureExtractor, AutoModelForCTC         >>...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `BatchEncoding`

Occurrences: 3

Context: ...rom ...tokenization_utils_base import AddedToken, BatchEncoding from ...utils import (     ModelOutput,     Paddi...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ... or `Wav2Vec2CTCTokenizer` instead.",             FutureWarning,         )          self._word_delimiter_token = ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...=utf-8 # Copyright 2021 The Facebook Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `ListOfDict`

Occurrences: 5

Context: ... not to print more information and warnings. """  ListOfDict = list[dict[str, Union[int, str]]]   @dataclass c...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ...edToken, BatchEncoding from ...utils import (     ModelOutput,     PaddingStrategy,     TensorType,     add_end...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `PaddingStrategy`

Occurrences: 3

Context: ...oding from ...utils import (     ModelOutput,     PaddingStrategy,     TensorType,     add_end_docstrings,     logg...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 7

Context: ...rt numpy as np  from ...tokenization_utils import PreTrainedTokenizer from ...tokenization_utils_base import AddedToken...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ble values are:                  - `'pt'`: Return PyTorch `torch.Tensor` objects.                 - `'np'`:...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ... from itertools import groupby from typing import TYPE_CHECKING, Optional, Union  import numpy as np  from ...tok...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...mport (     ModelOutput,     PaddingStrategy,     TensorType,     add_end_docstrings,     logging,     to_py_o...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ... if self.vocab == self.encoder:             raise ValueError(f"{self.vocab} is not a multi-lingual, nested tok...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `Wav2Vec2CTCTokenizer`

Occurrences: 8

Context: ...utput(ModelOutput):     """     Output type of [` Wav2Vec2CTCTokenizer`], with transcription.      Args:         text (l...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `Wav2Vec2Tokenizer`

Occurrences: 6

Context: ...""         special _decode function is needed for Wav2Vec2Tokenizer because added tokens should be treated exactly th...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...f tokenized input ids. Can be obtained using the `__call__` method.             skip_special_tokens (`bool`,...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `__init__`

Occurrences: 4

Context: ..._names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_file,         bos_to...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `_add_tokens`

Occurrences: 2

Context: ...ded_tokens_encoder)         return vocab      def _add_tokens(self, new_tokens: Union[list[str], list[AddedToke...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `_compute_offsets`

Occurrences: 2

Context: ...put_word_offsets:             char_offsets = self._compute_offsets(char_repetitions, chars, self.pad_token)         ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `_convert_id_to_token`

Occurrences: 2

Context: ...token, self.encoder.get(self.unk_token))      def _convert_id_to_token(self, index: int) -> str:         """Converts an ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `_convert_token_to_id`

Occurrences: 2

Context: ...replace(" ", self.word_delimiter_token))      def _convert_token_to_id(self, token: str) -> int:         """Converts a t...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `_decode`

Occurrences: 5

Context: ..." " + text         return (text, kwargs)      def _decode(         self,         token_ids: list[int],     ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `_get_word_offsets`

Occurrences: 2

Context: ...word_offsets:                 word_offsets = self._get_word_offsets(char_offsets, self.replace_word_delimiter_char)  ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...er()._add_tokens(to_add, special_tokens)      def _tokenize(self, text, **kwargs):         """         Conver...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `add_end_docstrings`

Occurrences: 2

Context: ...lOutput,     PaddingStrategy,     TensorType,     add_end_docstrings,     logging,     to_py_obj, )   logger = logging...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `add_tokens`

Occurrences: 2

Context: ...          if len(token) > 1:                 self.add_tokens(AddedToken(token, rstrip=True, lstrip=True, norma...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `added_tokens_encoder`

Occurrences: 2

Context: ...ab = dict(self.encoder)         vocab.update(self.added_tokens_encoder)         return vocab      def _add_tokens(self, ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `all_special_ids`

Occurrences: 2

Context: ...pecial_tokens and (                 token in self.all_special_ids or (token != self.pad_token and token in self.all...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `all_special_tokens`

Occurrences: 2

Context: ...ids or (token != self.pad_token and token in self.all_special_tokens)             ):                 continue         ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `attribute`

Occurrences: 1

Context: ...           Default value is picked from the class attribute of the same name.         """          is_batched...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ... need docs for `output_char_offsets` here     def batch_decode(         self,         sequences: Union[list[int]...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `batch_decoded`

Occurrences: 4

Context: ...output_word_offsets == True`.         """         batch_decoded = [             self.decode(                 seq,...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `bos_token`

Occurrences: 8

Context: ...          File containing the vocabulary.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `cast_column`

Occurrences: 1

Context: ...n", streaming=True)         >>> dataset = dataset.cast_column("audio", datasets.Audio(sampling_rate=16_000))   ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `char_offsets`

Occurrences: 16

Context: ...t from. Usually the speech transcription.         char_offsets (list of `list[dict[str, Union[int, str]]]` or `l...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `char_repetitions`

Occurrences: 5

Context: ...oding         if group_tokens:             chars, char_repetitions = zip(*((token, len(list(group_iter))) for token,...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `character`

Occurrences: 4

Context: ...fsets can be used to compute time stamps for each character. Total logit score of the beam associated with   ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `class`

Occurrences: 6

Context: ... # limitations under the License. """Tokenization class for Wav2Vec2."""  import json import os import wa...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `clean_text`

Occurrences: 2

Context: ...     if clean_up_tokenization_spaces:             clean_text = self.clean_up_tokenization(text)             re...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `clean_up_tokenization`

Occurrences: 2

Context: ...n_up_tokenization_spaces:             text = self.clean_up_tokenization(text)          if output_word_offsets or output_c...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 20

Context: ...       skip_special_tokens: bool = False,         clean_up_tokenization_spaces: Optional[bool] = None,         group_tokens: boo...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `common_voice`

Occurrences: 1

Context: ...60h")          >>> # load first sample of English common_voice         >>> dataset = load_dataset("mozilla-found...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 3

Context: ...tokens         """         filtered_tokens = self.convert_ids_to_tokens(token_ids, skip_special_tokens=skip_special_token...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 4

Context: ...None:             return None         return self.convert_tokens_to_ids(self.word_delimiter_token)      @word_delimiter_t...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 7

Context: ...x, self.unk_token)         return result      def convert_tokens_to_string(         self,         tokens: list[str],        ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `ctc_token`

Occurrences: 2

Context: ...   char_repetitions: list[int], chars: list[str], ctc_token: int     ) -> list[dict[str, Union[str, int]]]:  ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...import os import warnings from dataclasses import dataclass from itertools import groupby from typing import ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...2."""  import json import os import warnings from dataclasses import dataclass from itertools import groupby fr...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `dataset_iter`

Occurrences: 2

Context: ...datasets.Audio(sampling_rate=16_000))         >>> dataset_iter = iter(dataset)         >>> sample = next(dataset...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `datasets`

Occurrences: 4

Context: ...eatureExtractor, AutoModelForCTC         >>> from datasets import load_dataset         >>> import datasets  ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `decode`

Occurrences: 8

Context: ...ts of token ids into a list of strings by calling decode.          Args:             sequences (`Union[lis...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `do_lower_case`

Occurrences: 15

Context: ...oken used for defining the end of a word.         do_lower_case (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `do_normalize`

Occurrences: 7

Context: ...ot to lowercase the output when decoding.         do_normalize (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...t is not provided.                 - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `encoded_inputs`

Occurrences: 2

Context: ...# convert into correct format for padding         encoded_inputs = BatchEncoding({"input_values": raw_speech})    ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `end_indices`

Occurrences: 3

Context: ...   ) -> list[dict[str, Union[str, int]]]:         end_indices = np.asarray(char_repetitions).cumsum()         s...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `end_offset`

Occurrences: 11

Context: ...s = [             {"char": t, "start_offset": s, "end_offset": e} for t, s, e in zip(chars, start_indices, end...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `end_time`

Occurrences: 4

Context: ..._offset"] * time_offset, 2),         ...         "end_time": round(d["end_offset"] * time_offset, 2),       ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `ensure_ascii`

Occurrences: 2

Context: ...(json.dumps(self.vocab, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          return (vocab_file,)   cl...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `eos_token`

Occurrences: 8

Context: ...         The beginning of sentence token.         eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `feat_extract_norm`

Occurrences: 2

Context: ...            Wav2Vec2 models that have set `config.feat_extract_norm == "group"`, such as             [wav2vec2-base](...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...rained("facebook/wav2vec2-base-960h")         >>> feature_extractor = AutoFeatureExtractor.from_pretrained("facebook/...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `filename_prefix`

Occurrences: 6

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `filtered_tokens`

Occurrences: 6

Context: ... individually on added tokens         """         filtered_tokens = self.convert_ids_to_tokens(token_ids, skip_spec...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `from`

Occurrences: 15

Context: ...v2Vec2."""  import json import os import warnings from dataclasses import dataclass from itertools impor...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...or, tokenizer         >>> model = AutoModelForCTC.from_pretrained("facebook/wav2vec2-base-960h")         >>> tokeni...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...     logging,     to_py_obj, )   logger = logging.get_logger(__name__)   if TYPE_CHECKING:     import torch   ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...-> int:         return len(self.decoder)      def get_vocab(self) -> dict:         vocab = dict(self.encoder)...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `group_iter`

Occurrences: 2

Context: ... chars, char_repetitions = zip(*((token, len(list(group_iter))) for token, group_iter in groupby(tokens)))    ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `group_tokens`

Occurrences: 5

Context: ...         self,         tokens: list[str],         group_tokens: bool = True,         spaces_between_special_toke...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `groupby`

Occurrences: 3

Context: ...ataclasses import dataclass from itertools import groupby from typing import TYPE_CHECKING, Optional, Union...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `grouped_tokens`

Occurrences: 2

Context: ...on-repeating tokens in CTC style decoding         grouped_tokens = [token_group[0] for token_group in groupby(toke...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...      self.target_lang = target_lang         self.init_kwargs["target_lang"] = target_lang         self.encoder...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `input_values`

Occurrences: 6

Context: ... greedily predicted transcription ids         >>> input_values = feature_extractor(sample["audio"]["array"], ret...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `inputs_to_logits_ratio`

Occurrences: 1

Context: ...pling_rate         >>> time_offset = model.config.inputs_to_logits_ratio / feature_extractor.sampling_rate          >>> wo...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `is_batched`

Occurrences: 4

Context: ... audio is supported for input to {self}")         is_batched = is_batched_numpy or (             isinstance(ra...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `is_batched_numpy`

Occurrences: 3

Context: ... attribute of the same name.         """          is_batched_numpy = isinstance(raw_speech, np.ndarray) and len(raw_...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `is_split_into_words`

Occurrences: 2

Context: ...ets      def prepare_for_tokenization(self, text, is_split_into_words=False, **kwargs):         if is_split_into_words:...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `itertools`

Occurrences: 1

Context: ...t warnings from dataclasses import dataclass from itertools import groupby from typing import TYPE_CHECKING, ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `join_char`

Occurrences: 2

Context: ..._offsets = None          # join to string         join_char = " " if spaces_between_special_tokens else ""   ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `json`

Occurrences: 9

Context: ...e. """Tokenization class for Wav2Vec2."""  import json import os import warnings from dataclasses import...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `last_state`

Occurrences: 4

Context: ...[str, float]]:         word_offsets = []          last_state = "SPACE"         word = ""         start_offset ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ... AutoModelForCTC         >>> from datasets import load_dataset         >>> import datasets         >>> import to...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `max_length`

Occurrences: 6

Context: ...       sequence if provided).                 - `'max_length'`: Pad to a maximum length specified with the arg...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `model`

Occurrences: 19

Context: ...                  acceptable input length for the model if that argument is not provided.                ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `model_input_names`

Occurrences: 2

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `new_tokens`

Occurrences: 2

Context: ...)         return vocab      def _add_tokens(self, new_tokens: Union[list[str], list[AddedToken]], special_toke...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...ing import TYPE_CHECKING, Optional, Union  import numpy as np  from ...tokenization_utils import PreTrain...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `output_char_offsets`

Occurrences: 23

Context: ...ces_between_special_tokens: bool = False,         output_char_offsets: bool = False,         output_word_offsets: bool ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `output_word_offsets`

Occurrences: 22

Context: ...       output_char_offsets: bool = False,         output_word_offsets: bool = False,     ) -> dict[str, Union[str, floa...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 4

Context: ...a maximum length will be deactivated.             pad_to_multiple_of (`int`, *optional*):                 If set will ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `pad_token`

Occurrences: 15

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `padded_inputs`

Occurrences: 2

Context: ...chEncoding({"input_values": raw_speech})          padded_inputs = self.pad(             encoded_inputs,          ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `padding_side`

Occurrences: 4

Context: ...pad_to_multiple_of: Optional[int] = None,         padding_side: Optional[str] = None,         return_tensors: Op...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `pred_ids`

Occurrences: 2

Context: ...ogits = model(input_values).logits[0]         >>> pred_ids = torch.argmax(logits, axis=-1)          >>> # re...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `prepare_for_tokenization`

Occurrences: 1

Context: ...nd_offset})          return word_offsets      def prepare_for_tokenization(self, text, is_split_into_words=False, **kwargs):...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `pretrained_vocab_files_map`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     pretrained_vocab_files_map = {         "vocab_file": {             "facebook...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `processed_chars`

Occurrences: 8

Context: ...ad_token which is used as CTC-blank token         processed_chars = list(filter(lambda char: char != self.pad_token...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `processed_tokens`

Occurrences: 2

Context: ...            f"`char_offsets`: {char_offsets} and `processed_tokens`: {processed_chars}"                     " have t...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `raw_speech`

Occurrences: 18

Context: ...OCSTRING)     def __call__(         self,         raw_speech: Union[np.ndarray, list[float], list[np.ndarray],...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `replace_word_delimiter_char`

Occurrences: 7

Context: ...<pad>",         word_delimiter_token="|",         replace_word_delimiter_char=" ",         do_lower_case=False,         target_...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `return_attention_mask`

Occurrences: 8

Context: ...tps://huggingface.co/models?search=lv60).         return_attention_mask (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ... compute capability `>= 7.5` (Volta).             return_tensors (`str` or [`~utils.TensorType`], *optional*):    ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `sampling_rate`

Occurrences: 3

Context: ...set = dataset.cast_column("audio", datasets.Audio(sampling_rate=16_000))         >>> dataset_iter = iter(dataset)...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `save_directory`

Occurrences: 8

Context: ...*kwargs,         )      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `save_vocabulary`

Occurrences: 2

Context: ...offsets,             **kwargs,         )      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `set_target_lang`

Occurrences: 1

Context: ...ip=True, lstrip=True, normalized=False))      def set_target_lang(self, target_lang: str):         """         Set ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `skip_special_tokens`

Occurrences: 16

Context: ...      self,         token_ids: list[int],         skip_special_tokens: bool = False,         clean_up_tokenization_spac...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `sort_keys`

Occurrences: 2

Context: ...         f.write(json.dumps(self.vocab, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          return...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `spaces_between_special_tokens`

Occurrences: 5

Context: ...[str],         group_tokens: bool = True,         spaces_between_special_tokens: bool = False,         output_char_offsets: bool ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `special_tokens`

Occurrences: 2

Context: ..., new_tokens: Union[list[str], list[AddedToken]], special_tokens: bool = False) -> int:         # Overwritten to n...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `start_indices`

Occurrences: 2

Context: ...s = np.asarray(char_repetitions).cumsum()         start_indices = np.concatenate(([0], end_indices[:-1]))        ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `start_offset`

Occurrences: 9

Context: ...]))          offsets = [             {"char": t, "start_offset": s, "end_offset": e} for t, s, e in zip(chars, s...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `start_time`

Occurrences: 4

Context: ....         "word": d["word"],         ...         "start_time": round(d["start_offset"] * time_offset, 2),     ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `string_output`

Occurrences: 4

Context: ...ontinue             result.append(token)          string_output = self.convert_tokens_to_string(             resu...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `target_lang`

Occurrences: 17

Context: ...t and lowercase the output when decoding.         target_lang (`str`, *optional*):             A target languag...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `time_offset`

Occurrences: 4

Context: ... output_word_offsets=True)         >>> # compute `time_offset` in seconds as product of downsampling ratio and ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `to_add`

Occurrences: 4

Context: ...nt:         # Overwritten to never strip!         to_add = []         for token in new_tokens:            ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `to_py_obj`

Occurrences: 2

Context: ...sorType,     add_end_docstrings,     logging,     to_py_obj, )   logger = logging.get_logger(__name__)   if T...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `token_group`

Occurrences: 2

Context: ...s in CTC style decoding         grouped_tokens = [token_group[0] for token_group in groupby(tokens)]          #...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `token_ids`

Occurrences: 11

Context: ..., kwargs)      def _decode(         self,         token_ids: list[int],         skip_special_tokens: bool = F...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...ING, Optional, Union  import numpy as np  from ...tokenization_utils import PreTrainedTokenizer from ...tokenization_u...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `tokenization_utils_base`

Occurrences: 3

Context: ...nization_utils import PreTrainedTokenizer from ...tokenization_utils_base import AddedToken, BatchEncoding from ...utils im...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `tokenizer_config`

Occurrences: 1

Context: ...ile": "vocab.json",     "tokenizer_config_file": "tokenizer_config.json", }   # Wav2Vec2 has no max input length  WA...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `tokenizer_config_file`

Occurrences: 2

Context: ...ES_NAMES = {     "vocab_file": "vocab.json",     "tokenizer_config_file": "tokenizer_config.json", }   # Wav2Vec2 has no ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `torch`

Occurrences: 8

Context: ...t_logger(__name__)   if TYPE_CHECKING:     import torch   VOCAB_FILES_NAMES = {     "vocab_file": "vocab....

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... retrieve time steps for a model         >>> from transformers import AutoTokenizer, AutoFeatureExtractor, AutoM...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...port dataclass from itertools import groupby from typing import TYPE_CHECKING, Optional, Union  import num...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `unk_token`

Occurrences: 12

Context: ...):             The end of sentence token.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `vocab_file`

Occurrences: 16

Context: ...NG:     import torch   VOCAB_FILES_NAMES = {     "vocab_file": "vocab.json",     "tokenizer_config_file": "tok...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `vocab_files_names`

Occurrences: 2

Context: ...sed along to [`PreTrainedTokenizer`]     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `vocab_handle`

Occurrences: 4

Context: ...       with open(vocab_file, encoding="utf-8") as vocab_handle:             self.vocab = json.load(vocab_handle)...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...nvert_tokens_to_ids(value)      @property     def vocab_size(self) -> int:         return len(self.decoder)   ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `warnings`

Occurrences: 3

Context: ...ss for Wav2Vec2."""  import json import os import warnings from dataclasses import dataclass from itertools ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `word_delimiter_char`

Occurrences: 2

Context: ...s(         offsets: dict[str, Union[str, float]], word_delimiter_char: str = " "     ) -> dict[str, Union[str, float]]:...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `word_delimiter_token`

Occurrences: 25

Context: ... batching sequences of different lengths.         word_delimiter_token (`str`, *optional*, defaults to `"|"`):          ...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `word_delimiter_token_id`

Occurrences: 6

Context: ...elf._word_delimiter_token)      @property     def word_delimiter_token_id(self) -> Optional[int]:         """         `Opti...

[View in documentation](tokenization_wav2vec2.py_docs.md)

### `word_offsets`

Occurrences: 17

Context: ...ssociated with             produced text.         word_offsets (list of `list[dict[str, Union[int, str]]]` or `l...

[View in documentation](tokenization_wav2vec2.py_docs.md)

