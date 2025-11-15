# Keywords: tokenization_whisper_fast.py

**File**: `src/transformers/models/whisper/tokenization_whisper_fast.py`
**Keywords extracted**: 156

---

## Keyword Index

### `.tokenization_whisper`

Occurrences: 15

Context: ...gs)      # Copied from transformers.models.whisper.tokenization_whisper.WhisperTokenizer._decode_with_timestamps     def ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `AddedToken`

Occurrences: 4

Context: ...tional  import numpy as np from tokenizers import AddedToken, processors  from ...tokenization_utils_base impo...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `BasicTextNormalizer`

Occurrences: 3

Context: ...ls import logging from .english_normalizer import BasicTextNormalizer, EnglishTextNormalizer from .tokenization_whisper...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `BatchEncoding`

Occurrences: 3

Context: ...rocessors  from ...tokenization_utils_base import BatchEncoding from ...tokenization_utils_fast import PreTrained...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `EnglishTextNormalizer`

Occurrences: 3

Context: ...m .english_normalizer import BasicTextNormalizer, EnglishTextNormalizer from .tokenization_whisper import LANGUAGES, TASK...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `LANGUAGES`

Occurrences: 2

Context: ...hTextNormalizer from .tokenization_whisper import LANGUAGES, TASK_IDS, TO_LANGUAGE_CODE, WhisperTokenizer, _d...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `Optional`

Occurrences: 8

Context: ...rom functools import lru_cache from typing import Optional  import numpy as np from tokenizers import AddedT...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...chEncoding from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import logging from .english_normal...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `Spanish`

Occurrences: 3

Context: ...ecognition and speech translation tasks, e.g. for Spanish the token             `"<|es|>"` is appended to t...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `TemplateProcessing`

Occurrences: 1

Context: ...elf.backend_tokenizer.post_processor = processors.TemplateProcessing(             single=f"{prefix_template} $A:0 {eos...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...1 and len(token_ids.shape) > 1:             raise ValueError("Can only process a single input at a time")     ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `WhisperForConditionalGeneration`

Occurrences: 1

Context: ...verts prompt text to IDs that can be passed to [`~WhisperForConditionalGeneration.generate`]."""         batch_encoding = self("<|s...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `WhisperTokenizer`

Occurrences: 17

Context: ...per import LANGUAGES, TASK_IDS, TO_LANGUAGE_CODE, WhisperTokenizer, _decode_asr   logger = logging.get_logger(__name...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `WhisperTokenizerFast`

Occurrences: 3

Context: ...  "normalizer_file": "normalizer.json", }   class WhisperTokenizerFast(PreTrainedTokenizerFast):     """     Construct a...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... slow_tokenizer_class = WhisperTokenizer      def __init__(         self,         vocab_file=None,         m...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `_batch_encode_plus`

Occurrences: 3

Context: ...els.gpt2.tokenization_gpt2_fast.GPT2TokenizerFast._batch_encode_plus     def _batch_encode_plus(self, *args, **kwargs)...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `_compute_offsets`

Occurrences: 3

Context: ...els.whisper.tokenization_whisper.WhisperTokenizer._compute_offsets     def _compute_offsets(self, token_ids, time_pr...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `_convert_to_list`

Occurrences: 3

Context: ...ce(token_ids, list):             token_ids = self._convert_to_list(token_ids)          # handle case of empty token_...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `_decode`

Occurrences: 3

Context: ...en_ids(sliced_tokens)                 text = self._decode(sliced_tokens)                 text = self._filte...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `_decode_asr`

Occurrences: 3

Context: ...ES, TASK_IDS, TO_LANGUAGE_CODE, WhisperTokenizer, _decode_asr   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `_decode_with_timestamps`

Occurrences: 3

Context: ...els.whisper.tokenization_whisper.WhisperTokenizer._decode_with_timestamps     def _decode_with_timestamps(         self, to...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `_encode_plus`

Occurrences: 3

Context: ...els.gpt2.tokenization_gpt2_fast.GPT2TokenizerFast._encode_plus     def _encode_plus(self, *args, **kwargs) -> Ba...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `_filter_timestamp_ids`

Occurrences: 4

Context: ...decode(sliced_tokens)                 text = self._filter_timestamp_ids(text)                 offsets.append(            ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `_preprocess_token_ids`

Occurrences: 4

Context: ... text output                 sliced_tokens = self._preprocess_token_ids(sliced_tokens)                 text = self._decod...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `_strip_prompt`

Occurrences: 3

Context: ...tartoftranscript|>")             token_ids = self._strip_prompt(token_ids, prompt_token_id, decoder_start_token_i...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `add_bos_token`

Occurrences: 2

Context: ...ce,             **kwargs,         )          self.add_bos_token = kwargs.pop("add_bos_token", False)          if ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `add_prefix_space`

Occurrences: 8

Context: ...):             The end of sequence token.         add_prefix_space (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...ing = self("<|startofprev|>", " " + text.strip(), add_special_tokens=False)          # Check for special tokens       ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `all_special_ids`

Occurrences: 3

Context: ...08|>".         """         timestamp_begin = self.all_special_ids[-1] + 1         outputs = [[]]          cur_max_t...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = WhisperTokenizer    ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `backend_tokenizer`

Occurrences: 1

Context: ...f"{token}:0" for token in prefixes])         self.backend_tokenizer.post_processor = processors.TemplateProcessing(  ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `basic_normalize`

Occurrences: 9

Context: ...= False,         normalize: bool = False,         basic_normalize: bool = False,         remove_diacritics: bool = ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `batch_encoding`

Occurrences: 4

Context: ...erForConditionalGeneration.generate`]."""         batch_encoding = self("<|startofprev|>", " " + text.strip(), add...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `bos_sequence`

Occurrences: 5

Context: ...f.task}. Task should be in: {TASK_IDS}")          bos_sequence = [bos_token_id]         if self.language is not ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `bos_token`

Occurrences: 8

Context: ...set to be this             token instead.         bos_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...    def prefix_tokens(self) -> list[int]:         bos_token_id = self.convert_tokens_to_ids("<|startoftranscript...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...els.whisper.tokenization_whisper.WhisperTokenizer.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(self, to...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `clean_text`

Occurrences: 4

Context: ...rgs, **kwargs)          if normalize:             clean_text = self.normalize(text)             return clean_t...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 5

Context: ...       skip_special_tokens: bool = False,         clean_up_tokenization_spaces: Optional[bool] = None,         output_offsets: b...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 3

Context: ...ilar to doing `self.convert_tokens_to_string(self.convert_ids_to_tokens(token_ids))`.          Args:             token_id...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `convert_to_tensors`

Occurrences: 1

Context: ...special token: {token}.")          batch_encoding.convert_to_tensors(tensor_type=return_tensors)         return batch_...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 7

Context: ...om token to time.         """         return self.convert_tokens_to_ids([("<|%.2f|>" % (i * time_precision)) for i in ran...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...enization spaces.          Similar to doing `self.convert_tokens_to_string(self.convert_ids_to_tokens(token_ids))`.         ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `cur_max_timestamp`

Occurrences: 9

Context: ...ecial_ids[-1] + 1         outputs = [[]]          cur_max_timestamp = 0.0         prev_segments_len = 0.0         pen...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `current_slice`

Occurrences: 3

Context: ...amp = 0         prev_segments_len = 0         for current_slice in consecutive:             sliced_tokens = token...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `decode`

Occurrences: 9

Context: ... the special tokens' id range and are ignored by `decode()`. This method decodes         given tokens with...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `decode_with_timestamps`

Occurrences: 3

Context: ...se,         time_precision: float = 0.02,         decode_with_timestamps: bool = False,         normalize: bool = False,  ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `decoder_start_token_id`

Occurrences: 6

Context: ...            The beginning of sequence token. The `decoder_start_token_id` is used to set the first token as             `"...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `end_timestamp_position`

Occurrences: 3

Context: ...okens[0].item() - timestamp_begin                 end_timestamp_position = sliced_tokens[-1].item() - timestamp_begin     ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `english_normalizer`

Occurrences: 1

Context: ...dTokenizerFast from ...utils import logging from .english_normalizer import BasicTextNormalizer, EnglishTextNormalizer...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `english_spelling_normalizer`

Occurrences: 5

Context: ...ng="utf-8") as vocab_handle:                 self.english_spelling_normalizer = json.load(vocab_handle)         else:          ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...sh_spelling_normalizer, indent=2, sort_keys=True, ensure_ascii=False) + "\n"                 )          return t...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `eos_token`

Occurrences: 9

Context: ..."<|startoftranscript|>"` when generating.         eos_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `eos_token_id`

Occurrences: 6

Context: ...x_token_ids)         eos = self.eos_token         eos_token_id = self.eos_token_id         prefix_template = " "...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `filename_prefix`

Occurrences: 4

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         fil...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `filtered_ids`

Occurrences: 3

Context: ... `str`: The decoded sentence.         """         filtered_ids = self._preprocess_token_ids(             token_i...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `forced_decoder_ids`

Occurrences: 2

Context: ...   forced_tokens = self.prefix_tokens[1:]         forced_decoder_ids = [(rank + 1, token) for rank, token in enumerate...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `forced_tokens`

Occurrences: 2

Context: ...amps|>         # to get the forced tokens         forced_tokens = self.prefix_tokens[1:]         forced_decoder_i...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...nish         >>> tokenizer = WhisperTokenizerFast.from_pretrained("openai/whisper-tiny", language="spanish")       ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `functools`

Occurrences: 1

Context: ...Whisper."""  import json import os import re from functools import lru_cache from typing import Optional  imp...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `get_decoder_prompt_ids`

Occurrences: 2

Context: ...els.whisper.tokenization_whisper.WhisperTokenizer.get_decoder_prompt_ids     def get_decoder_prompt_ids(self, task=None, l...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... WhisperTokenizer, _decode_asr   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {     "vocab_file"...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `get_prompt_ids`

Occurrences: 2

Context: ...els.whisper.tokenization_whisper.WhisperTokenizer.get_prompt_ids     def get_prompt_ids(self, text: str, return_te...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 3

Context: ...els.whisper.tokenization_whisper.WhisperTokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `has_prompt`

Occurrences: 2

Context: ... token_ids:             return token_ids          has_prompt = token_ids[0] == prompt_token_id         if has_...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = Wh...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `is_language_code`

Occurrences: 2

Context: ...= self.language             else:                 is_language_code = len(self.language) == 2                 raise V...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `is_single_ending`

Occurrences: 2

Context: ...   # next segment has started                     is_single_ending = last_slice >= 2 and not (                      ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `is_split_into_words`

Occurrences: 6

Context: ...(self, *args, **kwargs) -> BatchEncoding:         is_split_into_words = kwargs.get("is_split_into_words", False)       ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `json`

Occurrences: 7

Context: .... """Tokenization classes for Whisper."""  import json import os import re from functools import lru_cac...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `lang_id`

Occurrences: 2

Context: ...x tokens are of the form: <|startoftranscript|> <|lang_id|> <|task|> <|notimestamps|>         # we don't wa...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `language_id`

Occurrences: 3

Context: ...elf.language in TO_LANGUAGE_CODE:                 language_id = TO_LANGUAGE_CODE[self.language]             eli...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `last_slice`

Occurrences: 6

Context: ..., np.where(timestamp_tokens)[0][-1] + 1)          last_slice = np.where(timestamp_tokens)[0][0]         cur_ma...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `last_was_single_ending`

Occurrences: 2

Context: ...   # next segment has started                     last_was_single_ending = i >= 2 and not (                         token_...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `logging`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import logging from .english_normalizer import BasicTextNormaliz...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `lru_cache`

Occurrences: 2

Context: ...rt json import os import re from functools import lru_cache from typing import Optional  import numpy as np f...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `merges_file`

Occurrences: 4

Context: ...on",     "tokenizer_file": "tokenizer.json",     "merges_file": "merges.txt",     "normalizer_file": "normalize...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokeni...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `model_outputs`

Occurrences: 2

Context: ...urn forced_decoder_ids      def _decode_asr(self, model_outputs, *, return_timestamps, return_language, time_prec...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `no_timestamps`

Occurrences: 2

Context: ...ecoder_prompt_ids(self, task=None, language=None, no_timestamps=True):         self.set_prefix_tokens(task=task, ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `normalize`

Occurrences: 9

Context: ...    decode_with_timestamps: bool = False,         normalize: bool = False,         basic_normalize: bool = Fa...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `normalizer_file`

Occurrences: 10

Context: ...izer.json",     "merges_file": "merges.txt",     "normalizer_file": "normalizer.json", }   class WhisperTokenizerFa...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `notimestamps_token_id`

Occurrences: 2

Context: ...f.convert_tokens_to_ids("<|transcribe|>")         notimestamps_token_id = self.convert_tokens_to_ids("<|notimestamps|>") ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...ort lru_cache from typing import Optional  import numpy as np from tokenizers import AddedToken, processo...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `output_offsets`

Occurrences: 3

Context: ...kenization_spaces: Optional[bool] = None,         output_offsets: bool = False,         time_precision: float = 0....

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `penultimate_timestamp`

Occurrences: 4

Context: ...amp = 0.0         prev_segments_len = 0.0         penultimate_timestamp = 0.0          for i, token in enumerate(token_id...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `post_processor`

Occurrences: 1

Context: ...oken in prefixes])         self.backend_tokenizer.post_processor = processors.TemplateProcessing(             sing...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `predict_timestamps`

Occurrences: 12

Context: ...and `"translate"` for speech translation.         predict_timestamps (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `prefix_ones`

Occurrences: 3

Context: ...dy_has_special_tokens=True             )          prefix_ones = [1] * len(self.prefix_tokens)         suffix_on...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `prefix_template`

Occurrences: 3

Context: ...         eos_token_id = self.eos_token_id         prefix_template = " ".join([f"{token}:0" for token in prefixes]) ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `prefix_token_ids`

Occurrences: 3

Context: ...is not None else self.predict_timestamps          prefix_token_ids = self.prefix_tokens         prefixes = self.conv...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `prefix_tokens`

Occurrences: 7

Context: ...edict_timestamps          prefix_token_ids = self.prefix_tokens         prefixes = self.convert_ids_to_tokens(pre...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `prev_segments_len`

Occurrences: 9

Context: ...s = [[]]          cur_max_timestamp = 0.0         prev_segments_len = 0.0         penultimate_timestamp = 0.0        ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `prompt_text_ids`

Occurrences: 2

Context: ...alse)          # Check for special tokens         prompt_text_ids = batch_encoding["input_ids"][1:]         special...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `prompt_token_id`

Occurrences: 4

Context: ...  """         if skip_special_tokens:             prompt_token_id = self.convert_tokens_to_ids("<|startofprev|>")  ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `remove_diacritics`

Occurrences: 10

Context: ...e,         basic_normalize: bool = False,         remove_diacritics: bool = False,         **kwargs,     ) -> str:   ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `return_language`

Occurrences: 3

Context: ...de_asr(self, model_outputs, *, return_timestamps, return_language, time_precision):         return _decode_asr(    ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...rompt_ids     def get_prompt_ids(self, text: str, return_tensors="np"):         """Converts prompt text to IDs tha...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `return_timestamps`

Occurrences: 3

Context: ..._ids      def _decode_asr(self, model_outputs, *, return_timestamps, return_language, time_precision):         return...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `save_directory`

Occurrences: 3

Context: ...n normalizer(text)      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...critics)         return normalizer(text)      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `segment_size`

Occurrences: 5

Context: ..., skip_special_tokens=False, time_precision=0.02, segment_size=1500     ) -> str:         """         Timestamp ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `set_prefix_tokens`

Occurrences: 3

Context: ...return tuple(files) + (normalizer_file,)      def set_prefix_tokens(         self, language: Optional[str] = None, ta...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `skip_special_tokens`

Occurrences: 14

Context: ..._decode_with_timestamps(         self, token_ids, skip_special_tokens=False, time_precision=0.02, segment_size=1500    ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `sliced_tokens`

Occurrences: 7

Context: ...    for current_slice in consecutive:             sliced_tokens = token_ids[last_slice:current_slice]            ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = WhisperTokenizer      def __init__(         sel...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...dumps(self.english_spelling_normalizer, indent=2, sort_keys=True, ensure_ascii=False) + "\n"                 ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `special_token_id`

Occurrences: 3

Context: ...ext_ids = batch_encoding["input_ids"][1:]         special_token_id = next((x for x in prompt_text_ids if x >= self.a...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `special_tokens`

Occurrences: 1

Context: ...{prefix_template} $A:0 $B:1 {eos}:1",             special_tokens=[                 (eos, eos_token_id),           ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `start_timestamp_position`

Occurrences: 3

Context: ...       if len(sliced_tokens) > 1:                 start_timestamp_position = sliced_tokens[0].item() - timestamp_begin      ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `suffix_ones`

Occurrences: 3

Context: ...efix_ones = [1] * len(self.prefix_tokens)         suffix_ones = [1]         if token_ids_1 is None:            ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...en}.")          batch_encoding.convert_to_tensors(tensor_type=return_tensors)         return batch_encoding["in...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `time_precision`

Occurrences: 21

Context: ...      self, token_ids, skip_special_tokens=False, time_precision=0.02, segment_size=1500     ) -> str:         """...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `timestamp_begin`

Occurrences: 11

Context: ...s annotated, e.g. "<|1.08|>".         """         timestamp_begin = self.all_special_ids[-1] + 1         outputs = ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `timestamp_ids`

Occurrences: 2

Context: ...els.whisper.tokenization_whisper.WhisperTokenizer.timestamp_ids     def timestamp_ids(self, time_precision=0.02):...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `timestamp_pat`

Occurrences: 2

Context: ....english_spelling_normalizer = None          self.timestamp_pat = re.compile(r"<\|(\d+\.\d+)\|>")          self.l...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `timestamp_tokens`

Occurrences: 7

Context: ...tamp_begin = self.all_special_ids[-1] + 1         timestamp_tokens = token_ids >= timestamp_begin          consecuti...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `token`

Occurrences: 39

Context: ...ts to `"<|endoftext|>"`):             The unknown token. A token that is not in the vocabulary cannot be ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `token_ids`

Occurrences: 52

Context: ...ps     def _decode_with_timestamps(         self, token_ids, skip_special_tokens=False, time_precision=0.02, ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...tokenizers import AddedToken, processors  from ...tokenization_utils_base import BatchEncoding from ...tokenization_utils_f...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...enization_utils_base import BatchEncoding from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `tokenization_whisper`

Occurrences: 16

Context: ... BasicTextNormalizer, EnglishTextNormalizer from .tokenization_whisper import LANGUAGES, TASK_IDS, TO_LANGUAGE_CODE, Whi...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `tokenizer_config`

Occurrences: 1

Context: ....clean_up_tokenization_spaces` (available in the `tokenizer_config`).             output_offsets (`bool`, *optional*...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 5

Context: ...ES_NAMES = {     "vocab_file": "vocab.json",     "tokenizer_file": "tokenizer.json",     "merges_file": "merges.tx...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `tokenizers`

Occurrences: 4

Context: ...m typing import Optional  import numpy as np from tokenizers import AddedToken, processors  from ...tokenizati...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `transcribe_token_id`

Occurrences: 2

Context: ...lf.convert_tokens_to_ids("<|translate|>")         transcribe_token_id = self.convert_tokens_to_ids("<|transcribe|>")   ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `transformers.models.gpt2.tokenization_gpt2_fast.GPT2TokenizerFast._batch_encode_plus`

Occurrences: 1

Context: ...imestamps = predict_timestamps      # Copied from transformers.models.gpt2.tokenization_gpt2_fast.GPT2TokenizerFast._batch_encode_plus     def _batch_encode_plus(self, *args, **kwargs)...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `transformers.models.gpt2.tokenization_gpt2_fast.GPT2TokenizerFast._encode_plus`

Occurrences: 1

Context: ...h_encode_plus(*args, **kwargs)      # Copied from transformers.models.gpt2.tokenization_gpt2_fast.GPT2TokenizerFast._encode_plus     def _encode_plus(self, *args, **kwargs) -> Ba...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `transformers.models.whisper.tokenization_whisper.WhisperTokenizer._compute_offsets`

Occurrences: 1

Context: ...       return "".join(outputs)      # Copied from transformers.models.whisper.tokenization_whisper.WhisperTokenizer._compute_offsets     def _compute_offsets(self, token_ids, time_pr...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `transformers.models.whisper.tokenization_whisper.WhisperTokenizer._convert_to_list`

Occurrences: 1

Context: ...rn token_ids      @staticmethod     # Copied from transformers.models.whisper.tokenization_whisper.WhisperTokenizer._convert_to_list     def _convert_to_list(token_ids):         # co...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `transformers.models.whisper.tokenization_whisper.WhisperTokenizer._decode_with_timestamps`

Occurrences: 1

Context: ...._encode_plus(*args, **kwargs)      # Copied from transformers.models.whisper.tokenization_whisper.WhisperTokenizer._decode_with_timestamps     def _decode_with_timestamps(         self, to...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `transformers.models.whisper.tokenization_whisper.WhisperTokenizer._filter_timestamp_ids`

Occurrences: 1

Context: ..._id)          return token_ids      # Copied from transformers.models.whisper.tokenization_whisper.WhisperTokenizer._filter_timestamp_ids     def _filter_timestamp_ids(self, token_ids):  ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `transformers.models.whisper.tokenization_whisper.WhisperTokenizer._preprocess_token_ids`

Occurrences: 1

Context: ...n)) for i in range(1500 + 1)])      # Copied from transformers.models.whisper.tokenization_whisper.WhisperTokenizer._preprocess_token_ids     def _preprocess_token_ids(self, token_ids, sk...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `transformers.models.whisper.tokenization_whisper.WhisperTokenizer._strip_prompt`

Occurrences: 1

Context: ...rn batch_encoding["input_ids"]      # Copied from transformers.models.whisper.tokenization_whisper.WhisperTokenizer._strip_prompt     def _strip_prompt(self, token_ids: list[int],...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `transformers.models.whisper.tokenization_whisper.WhisperTokenizer.basic_normalize`

Occurrences: 1

Context: ...alizer(text)      @staticmethod     # Copied from transformers.models.whisper.tokenization_whisper.WhisperTokenizer.basic_normalize     def basic_normalize(text, remove_diacritics=F...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `transformers.models.whisper.tokenization_whisper.WhisperTokenizer.build_inputs_with_special_tokens`

Occurrences: 1

Context: ...d)         return bos_sequence      # Copied from transformers.models.whisper.tokenization_whisper.WhisperTokenizer.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(self, to...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `transformers.models.whisper.tokenization_whisper.WhisperTokenizer.decode`

Occurrences: 1

Context: ....timestamp_pat, "", token_ids)      # Copied from transformers.models.whisper.tokenization_whisper.WhisperTokenizer.decode     def decode(         self,         token_ids, ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `transformers.models.whisper.tokenization_whisper.WhisperTokenizer.get_decoder_prompt_ids`

Occurrences: 1

Context: ...en(token_ids_1)) + suffix_ones      # Copied from transformers.models.whisper.tokenization_whisper.WhisperTokenizer.get_decoder_prompt_ids     def get_decoder_prompt_ids(self, task=None, l...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `transformers.models.whisper.tokenization_whisper.WhisperTokenizer.get_prompt_ids`

Occurrences: 1

Context: ...sion=time_precision,         )      # Copied from transformers.models.whisper.tokenization_whisper.WhisperTokenizer.get_prompt_ids     def get_prompt_ids(self, text: str, return_te...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `transformers.models.whisper.tokenization_whisper.WhisperTokenizer.get_special_tokens_mask`

Occurrences: 1

Context: ...en_ids_1 + [self.eos_token_id]      # Copied from transformers.models.whisper.tokenization_whisper.WhisperTokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `transformers.models.whisper.tokenization_whisper.WhisperTokenizer.normalize`

Occurrences: 1

Context: ... else:             return text      # Copied from transformers.models.whisper.tokenization_whisper.WhisperTokenizer.normalize     def normalize(self, text):         """       ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `transformers.models.whisper.tokenization_whisper.WhisperTokenizer.prefix_tokens`

Occurrences: 1

Context: ...    ],         )      @property     # Copied from transformers.models.whisper.tokenization_whisper.WhisperTokenizer.prefix_tokens     def prefix_tokens(self) -> list[int]:        ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `transformers.models.whisper.tokenization_whisper.WhisperTokenizer.timestamp_ids`

Occurrences: 1

Context: ... return offsets      @lru_cache     # Copied from transformers.models.whisper.tokenization_whisper.WhisperTokenizer.timestamp_ids     def timestamp_ids(self, time_precision=0.02):...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `translate_token_id`

Occurrences: 2

Context: ...rt_tokens_to_ids("<|startoftranscript|>")         translate_token_id = self.convert_tokens_to_ids("<|translate|>")    ...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...os import re from functools import lru_cache from typing import Optional  import numpy as np from tokenize...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `unk_token`

Occurrences: 8

Context: ... everything needed to load the tokenizer.         unk_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ....get_logger(__name__)  VOCAB_FILES_NAMES = {     "vocab_file": "vocab.json",     "tokenizer_file": "tokenizer....

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ... token at the start of the sequence.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_whisper_fast.py_docs.md)

### `vocab_handle`

Occurrences: 2

Context: ...  with open(normalizer_file, encoding="utf-8") as vocab_handle:                 self.english_spelling_normalizer...

[View in documentation](tokenization_whisper_fast.py_docs.md)

