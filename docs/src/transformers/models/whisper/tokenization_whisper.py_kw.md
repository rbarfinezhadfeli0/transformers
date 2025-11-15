# Keywords: tokenization_whisper.py

**File**: `src/transformers/models/whisper/tokenization_whisper.py`
**Keywords extracted**: 222

---

## Keyword Index

### `AddedToken`

Occurrences: 5

Context: ...rt regex as re  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging...

[View in documentation](tokenization_whisper.py_docs.md)

### `BasicTextNormalizer`

Occurrences: 3

Context: ...ls import logging from .english_normalizer import BasicTextNormalizer, EnglishTextNormalizer   VOCAB_FILES_NAMES = {   ...

[View in documentation](tokenization_whisper.py_docs.md)

### `EnglishTextNormalizer`

Occurrences: 3

Context: ...m .english_normalizer import BasicTextNormalizer, EnglishTextNormalizer   VOCAB_FILES_NAMES = {     "vocab_file": "vocab....

[View in documentation](tokenization_whisper.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_whisper.py_docs.md)

### `Optional`

Occurrences: 9

Context: ...rom functools import lru_cache from typing import Optional, Union  import numpy as np import regex as re  fr...

[View in documentation](tokenization_whisper.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...re  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging from .english_normal...

[View in documentation](tokenization_whisper.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...if len(left) != len(right):                 raise RuntimeError(                     "There is a bug within whisp...

[View in documentation](tokenization_whisper.py_docs.md)

### `Spanish`

Occurrences: 3

Context: ...ecognition and speech translation tasks, e.g. for Spanish the token             `"<|es|>"` is appended to t...

[View in documentation](tokenization_whisper.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...  j = word.index(first, i)                 except ValueError:                     new_word.extend(word[i:])   ...

[View in documentation](tokenization_whisper.py_docs.md)

### `WhisperForConditionalGeneration`

Occurrences: 1

Context: ...verts prompt text to IDs that can be passed to [`~WhisperForConditionalGeneration.generate`]."""         batch_encoding = self("<|s...

[View in documentation](tokenization_whisper.py_docs.md)

### `WhisperTimeStampLogitsProcessor`

Occurrences: 1

Context: ...ddle of a word. "                 "Also make sure WhisperTimeStampLogitsProcessor was used during generation."             )       ...

[View in documentation](tokenization_whisper.py_docs.md)

### `WhisperTokenizer`

Occurrences: 3

Context: ...}  TASK_IDS = ["translate", "transcribe"]   class WhisperTokenizer(PreTrainedTokenizer):     """     Construct a Whi...

[View in documentation](tokenization_whisper.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_file,         merges...

[View in documentation](tokenization_whisper.py_docs.md)

### `_collate_word_timestamps`

Occurrences: 3

Context: ...rd":                             chunk["words"] = _collate_word_timestamps(                                 tokenizer, resol...

[View in documentation](tokenization_whisper.py_docs.md)

### `_combine_tokens_into_words`

Occurrences: 2

Context: ..., return_language):     words, _, token_indices = _combine_tokens_into_words(tokenizer, tokens, language)      optional_langua...

[View in documentation](tokenization_whisper.py_docs.md)

### `_compute_offsets`

Occurrences: 2

Context: ...       ]         return "".join(outputs)      def _compute_offsets(self, token_ids, time_precision=0.02, segment_siz...

[View in documentation](tokenization_whisper.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...token, self.encoder.get(self.unk_token))      def _convert_id_to_token(self, index):         """         Converts an ind...

[View in documentation](tokenization_whisper.py_docs.md)

### `_convert_to_list`

Occurrences: 2

Context: ...ce(token_ids, list):             token_ids = self._convert_to_list(token_ids)          # handle case of empty token_...

[View in documentation](tokenization_whisper.py_docs.md)

### `_convert_token_to_id`

Occurrences: 2

Context: ...rmers.models.gpt2.tokenization_gpt2.GPT2Tokenizer._convert_token_to_id with GPT2 -> Whisper     def _convert_token_to_id...

[View in documentation](tokenization_whisper.py_docs.md)

### `_decode`

Occurrences: 2

Context: ...en_ids(sliced_tokens)                 text = self._decode(sliced_tokens)                 text = self._filte...

[View in documentation](tokenization_whisper.py_docs.md)

### `_decode_asr`

Occurrences: 3

Context: ...kens)]         return forced_decoder_ids      def _decode_asr(self, model_outputs, *, return_timestamps, return...

[View in documentation](tokenization_whisper.py_docs.md)

### `_decode_with_timestamps`

Occurrences: 2

Context: ...critics)         return normalizer(text)      def _decode_with_timestamps(         self, token_ids, skip_special_tokens=Fal...

[View in documentation](tokenization_whisper.py_docs.md)

### `_filter_timestamp_ids`

Occurrences: 3

Context: ...decode(sliced_tokens)                 text = self._filter_timestamp_ids(text)                 offsets.append(            ...

[View in documentation](tokenization_whisper.py_docs.md)

### `_find_longest_common_sequence`

Occurrences: 4

Context: ...tokens)                         resolved_tokens = _find_longest_common_sequence(previous_tokens)                         resolved...

[View in documentation](tokenization_whisper.py_docs.md)

### `_merge_punctuations`

Occurrences: 2

Context: ...= _split_tokens_on_spaces(tokenizer, tokens)      _merge_punctuations(words, word_tokens, token_indices, prepend_punctu...

[View in documentation](tokenization_whisper.py_docs.md)

### `_preprocess_token_ids`

Occurrences: 3

Context: ... text output                 sliced_tokens = self._preprocess_token_ids(sliced_tokens)                 text = self._decod...

[View in documentation](tokenization_whisper.py_docs.md)

### `_split_tokens_on_spaces`

Occurrences: 2

Context: ...else:         words, word_tokens, token_indices = _split_tokens_on_spaces(tokenizer, tokens)      _merge_punctuations(words...

[View in documentation](tokenization_whisper.py_docs.md)

### `_split_tokens_on_unicode`

Occurrences: 3

Context: ...aces.         words, word_tokens, token_indices = _split_tokens_on_unicode(tokenizer, tokens)     else:         words, word_...

[View in documentation](tokenization_whisper.py_docs.md)

### `_strip_prompt`

Occurrences: 3

Context: ...tartoftranscript|>")             token_ids = self._strip_prompt(token_ids, prompt_token_id, decoder_start_token_i...

[View in documentation](tokenization_whisper.py_docs.md)

### `_tokenize`

Occurrences: 2

Context: ...rmers.models.gpt2.tokenization_gpt2.GPT2Tokenizer._tokenize with GPT2 -> Whisper     def _tokenize(self, text...

[View in documentation](tokenization_whisper.py_docs.md)

### `add_prefix_space`

Occurrences: 10

Context: ... batching sequences of different lengths.         add_prefix_space (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_whisper.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...ing = self("<|startofprev|>", " " + text.strip(), add_special_tokens=False)          # Check for special tokens       ...

[View in documentation](tokenization_whisper.py_docs.md)

### `added_tokens_encoder`

Occurrences: 2

Context: ...range(self.vocab_size)}         vocab.update(self.added_tokens_encoder)         return vocab      # Copied from transfor...

[View in documentation](tokenization_whisper.py_docs.md)

### `all_special_ids`

Occurrences: 7

Context: ...08|>".         """         timestamp_begin = self.all_special_ids[-1] + 1         outputs = [[]]          cur_max_t...

[View in documentation](tokenization_whisper.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_whisper.py_docs.md)

### `append_punctuations`

Occurrences: 2

Context: ...    prepend_punctuations: str = "\"'“¡¿([{-",     append_punctuations: str = "\"'.。,，!！?？:：”)]}、", ):     """     Group...

[View in documentation](tokenization_whisper.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_whisper.py_docs.md)

### `basic_normalize`

Occurrences: 8

Context: ...eturn normalizer(text)      @staticmethod     def basic_normalize(text, remove_diacritics=False):         """      ...

[View in documentation](tokenization_whisper.py_docs.md)

### `batch_encoding`

Occurrences: 4

Context: ...erForConditionalGeneration.generate`]."""         batch_encoding = self("<|startofprev|>", " " + text.strip(), add...

[View in documentation](tokenization_whisper.py_docs.md)

### `bos_sequence`

Occurrences: 5

Context: ...f.task}. Task should be in: {TASK_IDS}")          bos_sequence = [bos_token_id]         if self.language is not ...

[View in documentation](tokenization_whisper.py_docs.md)

### `bos_token`

Occurrences: 8

Context: ...set to be this             token instead.         bos_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_whisper.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...    def prefix_tokens(self) -> list[int]:         bos_token_id = self.convert_tokens_to_ids("<|startoftranscript...

[View in documentation](tokenization_whisper.py_docs.md)

### `bpe_merges`

Occurrences: 5

Context: ..., encoding="utf-8") as merges_handle:             bpe_merges = merges_handle.read().split("\n")[1:-1]         ...

[View in documentation](tokenization_whisper.py_docs.md)

### `bpe_ranks`

Occurrences: 4

Context: ...ge.split()) for merge in bpe_merges]         self.bpe_ranks = dict(zip(bpe_merges, range(len(bpe_merges))))  ...

[View in documentation](tokenization_whisper.py_docs.md)

### `bpe_token`

Occurrences: 2

Context: ...spaces in our case)             bpe_tokens.extend(bpe_token for bpe_token in self.bpe(token).split(" "))     ...

[View in documentation](tokenization_whisper.py_docs.md)

### `bpe_tokens`

Occurrences: 5

Context: ..., text):         """Tokenize a string."""         bpe_tokens = []         for token in re.findall(self.pat, te...

[View in documentation](tokenization_whisper.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ....tokenization_speech_to_text.Speech2TextTokenizer.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(self, to...

[View in documentation](tokenization_whisper.py_docs.md)

### `byte_decoder`

Occurrences: 2

Context: ...lf.byte_encoder = bytes_to_unicode()         self.byte_decoder = {v: k for k, v in self.byte_encoder.items()}   ...

[View in documentation](tokenization_whisper.py_docs.md)

### `byte_encoder`

Occurrences: 3

Context: ...  # how to handle errors in decoding         self.byte_encoder = bytes_to_unicode()         self.byte_decoder = ...

[View in documentation](tokenization_whisper.py_docs.md)

### `bytes_to_unicode`

Occurrences: 3

Context: ...d from transformers.models.gpt2.tokenization_gpt2.bytes_to_unicode def bytes_to_unicode():     """     Returns list ...

[View in documentation](tokenization_whisper.py_docs.md)

### `chunk_id`

Occurrences: 1

Context: ...ript|>")     # - iterate over all outputs     for chunk_id, output in enumerate(model_outputs):         # We...

[View in documentation](tokenization_whisper.py_docs.md)

### `chunk_len`

Occurrences: 3

Context: ...= 0.0          if "stride" in output:             chunk_len, stride_left, stride_right = output["stride"]    ...

[View in documentation](tokenization_whisper.py_docs.md)

### `clean_text`

Occurrences: 4

Context: ...oin(sub_texts)          if normalize:             clean_text = self.normalize(text)             return clean_t...

[View in documentation](tokenization_whisper.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 5

Context: ...       skip_special_tokens: bool = False,         clean_up_tokenization_spaces: Optional[bool] = None,         output_offsets: b...

[View in documentation](tokenization_whisper.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 4

Context: ...)      def get_vocab(self):         vocab = {self.convert_ids_to_tokens(i): i for i in range(self.vocab_size)}         vo...

[View in documentation](tokenization_whisper.py_docs.md)

### `convert_to_tensors`

Occurrences: 1

Context: ...special token: {token}.")          batch_encoding.convert_to_tensors(tensor_type=return_tensors)         return batch_...

[View in documentation](tokenization_whisper.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 10

Context: ...s(self) -> list[int]:         bos_token_id = self.convert_tokens_to_ids("<|startoftranscript|>")         translate_token_...

[View in documentation](tokenization_whisper.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 5

Context: ...enization spaces.          Similar to doing `self.convert_tokens_to_string(self.convert_ids_to_tokens(token_ids))`.         ...

[View in documentation](tokenization_whisper.py_docs.md)

### `cur_max_timestamp`

Occurrences: 14

Context: ...ecial_ids[-1] + 1         outputs = [[]]          cur_max_timestamp = 0.0         prev_segments_len = 0.0         pen...

[View in documentation](tokenization_whisper.py_docs.md)

### `current_indices`

Occurrences: 4

Context: ...   token_indices = []     current_tokens = []     current_indices = []     unicode_offset = 0      for token_idx, t...

[View in documentation](tokenization_whisper.py_docs.md)

### `current_slice`

Occurrences: 3

Context: ...amp = 0         prev_segments_len = 0         for current_slice in consecutive:             sliced_tokens = token...

[View in documentation](tokenization_whisper.py_docs.md)

### `current_sub_text`

Occurrences: 7

Context: ...ormers/issues/1133         sub_texts = []         current_sub_text = []         for token in filtered_tokens:       ...

[View in documentation](tokenization_whisper.py_docs.md)

### `current_token_timestamps`

Occurrences: 6

Context: ...tamp = token          current_tokens = []         current_token_timestamps = []          # - all tokens within output       ...

[View in documentation](tokenization_whisper.py_docs.md)

### `current_tokens`

Occurrences: 14

Context: ...                  last_timestamp = token          current_tokens = []         current_token_timestamps = []       ...

[View in documentation](tokenization_whisper.py_docs.md)

### `decode`

Occurrences: 18

Context: ...n decoding bytes to UTF-8. See             [bytes.decode](https://docs.python.org/3/library/stdtypes.html#...

[View in documentation](tokenization_whisper.py_docs.md)

### `decode_asr`

Occurrences: 1

Context: ...                  "There is a bug within whisper `decode_asr` function, please report it. Dropping to prevent ...

[View in documentation](tokenization_whisper.py_docs.md)

### `decode_with_timestamps`

Occurrences: 5

Context: ...se,         time_precision: float = 0.02,         decode_with_timestamps: bool = False,         normalize: bool = False,  ...

[View in documentation](tokenization_whisper.py_docs.md)

### `decoded_full`

Occurrences: 2

Context: ...okens are decoded as valid unicode points."""     decoded_full = tokenizer.decode(tokens, decode_with_timestamps...

[View in documentation](tokenization_whisper.py_docs.md)

### `decoder_start_token_id`

Occurrences: 8

Context: ...            The beginning of sequence token. The `decoder_start_token_id` is used to set the first token as             `"...

[View in documentation](tokenization_whisper.py_docs.md)

### `end_time`

Occurrences: 2

Context: ...amps[i - 1] + time_offset, 2)                     end_time = round(token_timestamps[i] + time_offset, 2)    ...

[View in documentation](tokenization_whisper.py_docs.md)

### `end_timestamp_position`

Occurrences: 3

Context: ...okens[0].item() - timestamp_begin                 end_timestamp_position = sliced_tokens[-1].item() - timestamp_begin     ...

[View in documentation](tokenization_whisper.py_docs.md)

### `english_normalizer`

Occurrences: 1

Context: ...ainedTokenizer from ...utils import logging from .english_normalizer import BasicTextNormalizer, EnglishTextNormalizer...

[View in documentation](tokenization_whisper.py_docs.md)

### `english_spelling_normalizer`

Occurrences: 5

Context: ...ng="utf-8") as vocab_handle:                 self.english_spelling_normalizer = json.load(vocab_handle)         else:          ...

[View in documentation](tokenization_whisper.py_docs.md)

### `ensure_ascii`

Occurrences: 2

Context: ...son.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index = 0         with op...

[View in documentation](tokenization_whisper.py_docs.md)

### `eos_token`

Occurrences: 8

Context: ..."<|startoftranscript|>"` when generating.         eos_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_whisper.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...""Build model inputs from a sequence by appending eos_token_id."""         if token_ids_1 is None:             r...

[View in documentation](tokenization_whisper.py_docs.md)

### `filename_prefix`

Occurrences: 7

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_whisper.py_docs.md)

### `filtered_ids`

Occurrences: 3

Context: ... `str`: The decoded sentence.         """         filtered_ids = self._preprocess_token_ids(             token_i...

[View in documentation](tokenization_whisper.py_docs.md)

### `filtered_tokens`

Occurrences: 2

Context: ...kwargs.pop("use_source_tokenizer", False)         filtered_tokens = self.convert_ids_to_tokens(token_ids, skip_spec...

[View in documentation](tokenization_whisper.py_docs.md)

### `first_timestamp`

Occurrences: 3

Context: ...   # chunk.         last_timestamp = None         first_timestamp = timestamp_begin          # long form generation...

[View in documentation](tokenization_whisper.py_docs.md)

### `forced_decoder_ids`

Occurrences: 2

Context: ...   forced_tokens = self.prefix_tokens[1:]         forced_decoder_ids = [(rank + 1, token) for rank, token in enumerate...

[View in documentation](tokenization_whisper.py_docs.md)

### `forced_tokens`

Occurrences: 2

Context: ...amps|>         # to get the forced tokens         forced_tokens = self.prefix_tokens[1:]         forced_decoder_i...

[View in documentation](tokenization_whisper.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ... Spanish         >>> tokenizer = WhisperTokenizer.from_pretrained("openai/whisper-tiny", language="spanish")       ...

[View in documentation](tokenization_whisper.py_docs.md)

### `full_text`

Occurrences: 2

Context: ...Preparing and cleaning up the pipeline output     full_text = "".join(chunk["text"] for chunk in chunks)     ...

[View in documentation](tokenization_whisper.py_docs.md)

### `functools`

Occurrences: 1

Context: ...asses for Whisper."""  import json import os from functools import lru_cache from typing import Optional, Uni...

[View in documentation](tokenization_whisper.py_docs.md)

### `get_decoder_prompt_ids`

Occurrences: 1

Context: ..." " + text         return (text, kwargs)      def get_decoder_prompt_ids(self, task=None, language=None, no_timestamps=Tru...

[View in documentation](tokenization_whisper.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...]     return dict(zip(bs, cs))   logger = logging.get_logger(__name__)   # Copied from transformers.models.gpt...

[View in documentation](tokenization_whisper.py_docs.md)

### `get_pairs`

Occurrences: 4

Context: ...d from transformers.models.gpt2.tokenization_gpt2.get_pairs def get_pairs(word):     """     Return set of sy...

[View in documentation](tokenization_whisper.py_docs.md)

### `get_prompt_ids`

Occurrences: 1

Context: ...time_precision=time_precision,         )      def get_prompt_ids(self, text: str, return_tensors="np"):         ""...

[View in documentation](tokenization_whisper.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 3

Context: ....tokenization_speech_to_text.Speech2TextTokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_whisper.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...-> int:         return len(self.encoder)      def get_vocab(self):         vocab = {self.convert_ids_to_token...

[View in documentation](tokenization_whisper.py_docs.md)

### `has_prompt`

Occurrences: 2

Context: ... token_ids:             return token_ids          has_prompt = token_ids[0] == prompt_token_id         if has_...

[View in documentation](tokenization_whisper.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_whisper.py_docs.md)

### `is_language_code`

Occurrences: 2

Context: ...= self.language             else:                 is_language_code = len(self.language) == 2                 raise V...

[View in documentation](tokenization_whisper.py_docs.md)

### `is_single_ending`

Occurrences: 2

Context: ...   # next segment has started                     is_single_ending = last_slice >= 2 and not (                      ...

[View in documentation](tokenization_whisper.py_docs.md)

### `is_split_into_words`

Occurrences: 2

Context: ...sper     def prepare_for_tokenization(self, text, is_split_into_words=False, **kwargs):         add_prefix_space = kwar...

[View in documentation](tokenization_whisper.py_docs.md)

### `json`

Occurrences: 8

Context: .... """Tokenization classes for Whisper."""  import json import os from functools import lru_cache from ty...

[View in documentation](tokenization_whisper.py_docs.md)

### `lang_id`

Occurrences: 2

Context: ...x tokens are of the form: <|startoftranscript|> <|lang_id|> <|task|> <|notimestamps|>         # we don't wa...

[View in documentation](tokenization_whisper.py_docs.md)

### `language_id`

Occurrences: 3

Context: ...elf.language in TO_LANGUAGE_CODE:                 language_id = TO_LANGUAGE_CODE[self.language]             eli...

[View in documentation](tokenization_whisper.py_docs.md)

### `last_language`

Occurrences: 7

Context: ... complexity comes from stride and timestamps      last_language = None      def new_chunk():         return {"lan...

[View in documentation](tokenization_whisper.py_docs.md)

### `last_slice`

Occurrences: 6

Context: ..., np.where(timestamp_tokens)[0][-1] + 1)          last_slice = np.where(timestamp_tokens)[0][0]         cur_ma...

[View in documentation](tokenization_whisper.py_docs.md)

### `last_timestamp`

Occurrences: 5

Context: ...e all tokens in a single         # chunk.         last_timestamp = None         first_timestamp = timestamp_begin ...

[View in documentation](tokenization_whisper.py_docs.md)

### `last_was_single_ending`

Occurrences: 4

Context: ...   # next segment has started                     last_was_single_ending = i >= 2 and not (                         token_...

[View in documentation](tokenization_whisper.py_docs.md)

### `left_length`

Occurrences: 9

Context: ...e same way.      left_sequence = sequences[0]     left_length = len(left_sequence)     total_sequence = []     ...

[View in documentation](tokenization_whisper.py_docs.md)

### `left_mid`

Occurrences: 3

Context: ...he sequence, for the right of the overlap         left_mid = (left_stop + left_start) // 2         right_mid...

[View in documentation](tokenization_whisper.py_docs.md)

### `left_sequence`

Occurrences: 7

Context: ...ose sequences in     # exactly the same way.      left_sequence = sequences[0]     left_length = len(left_sequenc...

[View in documentation](tokenization_whisper.py_docs.md)

### `left_start`

Occurrences: 6

Context: ...tion optimization             # later             left_start = max(0, left_length - i)             left_stop =...

[View in documentation](tokenization_whisper.py_docs.md)

### `left_stop`

Occurrences: 5

Context: ... left_start = max(0, left_length - i)             left_stop = min(left_length, left_length + right_length - i...

[View in documentation](tokenization_whisper.py_docs.md)

### `left_token_timestamp_sequence`

Occurrences: 5

Context: ...e = []      if token_timestamp_sequences:         left_token_timestamp_sequence = token_timestamp_sequences[0]         total_toke...

[View in documentation](tokenization_whisper.py_docs.md)

### `logging`

Occurrences: 2

Context: ...edToken, PreTrainedTokenizer from ...utils import logging from .english_normalizer import BasicTextNormaliz...

[View in documentation](tokenization_whisper.py_docs.md)

### `lru_cache`

Occurrences: 2

Context: ...."""  import json import os from functools import lru_cache from typing import Optional, Union  import numpy ...

[View in documentation](tokenization_whisper.py_docs.md)

### `max_indices`

Occurrences: 3

Context: ...):         # index = 0         max_ = 0.0         max_indices = (left_length, left_length, 0, 0)         # Here...

[View in documentation](tokenization_whisper.py_docs.md)

### `merge_file`

Occurrences: 4

Context: ...VOCAB_FILES_NAMES["vocab_file"]         )         merge_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_whisper.py_docs.md)

### `merges_file`

Occurrences: 5

Context: ...on",     "tokenizer_file": "tokenizer.json",     "merges_file": "merges.txt",     "normalizer_file": "normalize...

[View in documentation](tokenization_whisper.py_docs.md)

### `merges_handle`

Occurrences: 2

Context: ...      with open(merges_file, encoding="utf-8") as merges_handle:             bpe_merges = merges_handle.read().sp...

[View in documentation](tokenization_whisper.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_whisper.py_docs.md)

### `model_outputs`

Occurrences: 5

Context: ...urn forced_decoder_ids      def _decode_asr(self, model_outputs, *, return_timestamps, return_language, time_prec...

[View in documentation](tokenization_whisper.py_docs.md)

### `new_chunk`

Occurrences: 5

Context: ...and timestamps      last_language = None      def new_chunk():         return {"language": last_language, "ti...

[View in documentation](tokenization_whisper.py_docs.md)

### `new_chunks`

Occurrences: 3

Context: ...      if return_timestamps == "word":             new_chunks = []             for chunk in chunks:            ...

[View in documentation](tokenization_whisper.py_docs.md)

### `new_word`

Occurrences: 8

Context: ...ak             first, second = bigram             new_word = []             i = 0             while i < len(...

[View in documentation](tokenization_whisper.py_docs.md)

### `no_timestamps`

Occurrences: 2

Context: ...ecoder_prompt_ids(self, task=None, language=None, no_timestamps=True):         self.set_prefix_tokens(task=task, ...

[View in documentation](tokenization_whisper.py_docs.md)

### `normalize`

Occurrences: 8

Context: ...      return self.decoder.get(index, "")      def normalize(self, text):         """         Normalize a give...

[View in documentation](tokenization_whisper.py_docs.md)

### `normalizer_file`

Occurrences: 10

Context: ...izer.json",     "merges_file": "merges.txt",     "normalizer_file": "normalizer.json", }   MAX_MODEL_INPUT_SIZES = ...

[View in documentation](tokenization_whisper.py_docs.md)

### `notimestamps_token_id`

Occurrences: 2

Context: ...f.convert_tokens_to_ids("<|transcribe|>")         notimestamps_token_id = self.convert_tokens_to_ids("<|notimestamps|>") ...

[View in documentation](tokenization_whisper.py_docs.md)

### `numpy`

Occurrences: 4

Context: ..._cache from typing import Optional, Union  import numpy as np import regex as re  from ...tokenization_ut...

[View in documentation](tokenization_whisper.py_docs.md)

### `optional_language_field`

Occurrences: 2

Context: ...kens_into_words(tokenizer, tokens, language)      optional_language_field = {"language": language} if return_language else ...

[View in documentation](tokenization_whisper.py_docs.md)

### `output_offsets`

Occurrences: 3

Context: ...kenization_spaces: Optional[bool] = None,         output_offsets: bool = False,         time_precision: float = 0....

[View in documentation](tokenization_whisper.py_docs.md)

### `pad_token`

Occurrences: 8

Context: ...):             The end of sequence token.         pad_token (`str`, *optional*):             The token used f...

[View in documentation](tokenization_whisper.py_docs.md)

### `penultimate_timestamp`

Occurrences: 8

Context: ...amp = 0.0         prev_segments_len = 0.0         penultimate_timestamp = 0.0          for i, token in enumerate(token_id...

[View in documentation](tokenization_whisper.py_docs.md)

### `predict_timestamps`

Occurrences: 12

Context: ...and `"translate"` for speech translation.         predict_timestamps (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_whisper.py_docs.md)

### `prefix_ones`

Occurrences: 3

Context: ...dy_has_special_tokens=True             )          prefix_ones = [1] * len(self.prefix_tokens)         suffix_on...

[View in documentation](tokenization_whisper.py_docs.md)

### `prefix_tokens`

Occurrences: 5

Context: ...se self.predict_timestamps      @property     def prefix_tokens(self) -> list[int]:         bos_token_id = self.c...

[View in documentation](tokenization_whisper.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_whisper.py_docs.md)

### `prepare_for_tokenization`

Occurrences: 2

Context: ...rmers.models.gpt2.tokenization_gpt2.GPT2Tokenizer.prepare_for_tokenization with GPT2 -> Whisper     def prepare_for_tokeniza...

[View in documentation](tokenization_whisper.py_docs.md)

### `prepend_punctuations`

Occurrences: 2

Context: ...ist[int],     language: Optional[str] = None,     prepend_punctuations: str = "\"'“¡¿([{-",     append_punctuations: str...

[View in documentation](tokenization_whisper.py_docs.md)

### `prev_char`

Occurrences: 3

Context: ...le-length strings).     """     pairs = set()     prev_char = word[0]     for char in word[1:]:         pairs...

[View in documentation](tokenization_whisper.py_docs.md)

### `prev_segments_len`

Occurrences: 13

Context: ...s = [[]]          cur_max_timestamp = 0.0         prev_segments_len = 0.0         penultimate_timestamp = 0.0        ...

[View in documentation](tokenization_whisper.py_docs.md)

### `previous_token_timestamps`

Occurrences: 7

Context: ...notimestamps|>") + 1     previous_tokens = []     previous_token_timestamps = []     skip = False     right_stride_start = No...

[View in documentation](tokenization_whisper.py_docs.md)

### `previous_tokens`

Occurrences: 13

Context: ...convert_tokens_to_ids("<|notimestamps|>") + 1     previous_tokens = []     previous_token_timestamps = []     skip ...

[View in documentation](tokenization_whisper.py_docs.md)

### `prompt_text_ids`

Occurrences: 2

Context: ...alse)          # Check for special tokens         prompt_text_ids = batch_encoding["input_ids"][1:]         special...

[View in documentation](tokenization_whisper.py_docs.md)

### `prompt_token_id`

Occurrences: 6

Context: ...  """         if skip_special_tokens:             prompt_token_id = self.convert_tokens_to_ids("<|startofprev|>")  ...

[View in documentation](tokenization_whisper.py_docs.md)

### `regex`

Occurrences: 1

Context: ...import Optional, Union  import numpy as np import regex as re  from ...tokenization_utils import AddedTok...

[View in documentation](tokenization_whisper.py_docs.md)

### `remove_diacritics`

Occurrences: 10

Context: ...      @staticmethod     def basic_normalize(text, remove_diacritics=False):         """         Normalize a given str...

[View in documentation](tokenization_whisper.py_docs.md)

### `replacement_char`

Occurrences: 4

Context: ...r.decode(tokens, decode_with_timestamps=True)     replacement_char = "\ufffd"      words = []     word_tokens = []  ...

[View in documentation](tokenization_whisper.py_docs.md)

### `resolved_text`

Occurrences: 6

Context: ...sequence(previous_tokens)                         resolved_text = tokenizer.decode(resolved_tokens)              ...

[View in documentation](tokenization_whisper.py_docs.md)

### `resolved_token_timestamps`

Occurrences: 4

Context: ...estamps)                         resolved_tokens, resolved_token_timestamps = _find_longest_common_sequence(                 ...

[View in documentation](tokenization_whisper.py_docs.md)

### `resolved_tokens`

Occurrences: 8

Context: ...ns.append(current_tokens)                         resolved_tokens = _find_longest_common_sequence(previous_tokens) ...

[View in documentation](tokenization_whisper.py_docs.md)

### `return_language`

Occurrences: 10

Context: ...de_asr(self, model_outputs, *, return_timestamps, return_language, time_precision):         return _decode_asr(    ...

[View in documentation](tokenization_whisper.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...       )      def get_prompt_ids(self, text: str, return_tensors="np"):         """Converts prompt text to IDs tha...

[View in documentation](tokenization_whisper.py_docs.md)

### `return_timestamps`

Occurrences: 15

Context: ..._ids      def _decode_asr(self, model_outputs, *, return_timestamps, return_language, time_precision):         return...

[View in documentation](tokenization_whisper.py_docs.md)

### `right_length`

Occurrences: 4

Context: ...     # [f]         #         # [a] == [f]         right_length = len(right_sequence)         for i in range(1, l...

[View in documentation](tokenization_whisper.py_docs.md)

### `right_mid`

Occurrences: 3

Context: ... left_mid = (left_stop + left_start) // 2         right_mid = (right_stop + right_start) // 2         total_s...

[View in documentation](tokenization_whisper.py_docs.md)

### `right_sequence`

Occurrences: 4

Context: ...l_token_timestamp_sequence = []      for seq_idx, right_sequence in enumerate(sequences[1:]):         # index = 0 ...

[View in documentation](tokenization_whisper.py_docs.md)

### `right_start`

Occurrences: 6

Context: ...left_sequence[left_start:left_stop])              right_start = max(0, i - left_length)             right_stop ...

[View in documentation](tokenization_whisper.py_docs.md)

### `right_stop`

Occurrences: 5

Context: ...right_start = max(0, i - left_length)             right_stop = min(right_length, i)             right = np.arr...

[View in documentation](tokenization_whisper.py_docs.md)

### `right_stride_start`

Occurrences: 3

Context: ...evious_token_timestamps = []     skip = False     right_stride_start = None      all_special_ids = set(tokenizer.all_s...

[View in documentation](tokenization_whisper.py_docs.md)

### `save_directory`

Occurrences: 6

Context: ...       return text      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_whisper.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ... errors=self.errors)         return text      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_whisper.py_docs.md)

### `segment_size`

Occurrences: 7

Context: ..., skip_special_tokens=False, time_precision=0.02, segment_size=1500     ) -> str:         """         Timestamp ...

[View in documentation](tokenization_whisper.py_docs.md)

### `seq_idx`

Occurrences: 3

Context: ...     total_token_timestamp_sequence = []      for seq_idx, right_sequence in enumerate(sequences[1:]):     ...

[View in documentation](tokenization_whisper.py_docs.md)

### `set_prefix_tokens`

Occurrences: 3

Context: ....cache[token] = word         return word      def set_prefix_tokens(         self, language: Optional[str] = None, ta...

[View in documentation](tokenization_whisper.py_docs.md)

### `skip_special_tokens`

Occurrences: 18

Context: ..._decode_with_timestamps(         self, token_ids, skip_special_tokens=False, time_precision=0.02, segment_size=1500    ...

[View in documentation](tokenization_whisper.py_docs.md)

### `sliced_tokens`

Occurrences: 7

Context: ...    for current_slice in consecutive:             sliced_tokens = token_ids[last_slice:current_slice]            ...

[View in documentation](tokenization_whisper.py_docs.md)

### `sort_keys`

Occurrences: 2

Context: ...       f.write(json.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index ...

[View in documentation](tokenization_whisper.py_docs.md)

### `special_token_id`

Occurrences: 3

Context: ...ext_ids = batch_encoding["input_ids"][1:]         special_token_id = next((x for x in prompt_text_ids if x >= self.a...

[View in documentation](tokenization_whisper.py_docs.md)

### `speech_to_text`

Occurrences: 2

Context: ...s_sequence      # Copied from transformers.models.speech_to_text.tokenization_speech_to_text.Speech2TextTokenizer....

[View in documentation](tokenization_whisper.py_docs.md)

### `start_time`

Occurrences: 3

Context: ...               if i == 0:                         start_time = round(0.0 + time_offset, 2)                    ...

[View in documentation](tokenization_whisper.py_docs.md)

### `start_timestamp_position`

Occurrences: 3

Context: ...       if len(sliced_tokens) > 1:                 start_timestamp_position = sliced_tokens[0].item() - timestamp_begin      ...

[View in documentation](tokenization_whisper.py_docs.md)

### `stride`

Occurrences: 7

Context: ... timestamps     # - Lots of complexity comes from stride and timestamps      last_language = None      def...

[View in documentation](tokenization_whisper.py_docs.md)

### `stride_left`

Occurrences: 4

Context: ...    if "stride" in output:             chunk_len, stride_left, stride_right = output["stride"]             # Of...

[View in documentation](tokenization_whisper.py_docs.md)

### `stride_right`

Occurrences: 4

Context: ...e" in output:             chunk_len, stride_left, stride_right = output["stride"]             # Offset the timin...

[View in documentation](tokenization_whisper.py_docs.md)

### `sub_texts`

Occurrences: 5

Context: ....com/huggingface/transformers/issues/1133         sub_texts = []         current_sub_text = []         for to...

[View in documentation](tokenization_whisper.py_docs.md)

### `subword_indices`

Occurrences: 3

Context: ...en_indices = []      for subword, subword_tokens, subword_indices in zip(subwords, subword_tokens_list, subword_ind...

[View in documentation](tokenization_whisper.py_docs.md)

### `subword_indices_list`

Occurrences: 2

Context: ...ion tokens."""     subwords, subword_tokens_list, subword_indices_list = _split_tokens_on_unicode(tokenizer, tokens)    ...

[View in documentation](tokenization_whisper.py_docs.md)

### `subword_tokens`

Occurrences: 4

Context: ...ens = []     token_indices = []      for subword, subword_tokens, subword_indices in zip(subwords, subword_tokens_...

[View in documentation](tokenization_whisper.py_docs.md)

### `subword_tokens_list`

Occurrences: 2

Context: ...itespace and punctuation tokens."""     subwords, subword_tokens_list, subword_indices_list = _split_tokens_on_unicode(...

[View in documentation](tokenization_whisper.py_docs.md)

### `suffix_ones`

Occurrences: 3

Context: ...efix_ones = [1] * len(self.prefix_tokens)         suffix_ones = [1]         if token_ids_1 is None:            ...

[View in documentation](tokenization_whisper.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...en}.")          batch_encoding.convert_to_tensors(tensor_type=return_tensors)         return batch_encoding["in...

[View in documentation](tokenization_whisper.py_docs.md)

### `time_offset`

Occurrences: 7

Context: ...ine !     chunks = []     chunk = new_chunk()     time_offset = 0.0     timestamp_begin = tokenizer.convert_tok...

[View in documentation](tokenization_whisper.py_docs.md)

### `time_precision`

Occurrences: 27

Context: ...      self, token_ids, skip_special_tokens=False, time_precision=0.02, segment_size=1500     ) -> str:         """...

[View in documentation](tokenization_whisper.py_docs.md)

### `timestamp_begin`

Occurrences: 21

Context: ...s annotated, e.g. "<|1.08|>".         """         timestamp_begin = self.all_special_ids[-1] + 1         outputs = ...

[View in documentation](tokenization_whisper.py_docs.md)

### `timestamp_ids`

Occurrences: 1

Context: ...e          return offsets      @lru_cache     def timestamp_ids(self, time_precision=0.02):         """         C...

[View in documentation](tokenization_whisper.py_docs.md)

### `timestamp_pat`

Occurrences: 2

Context: ... ?[^\s\p{L}\p{N}]+|\s+(?!\S)|\s+""")         self.timestamp_pat = re.compile(r"<\|(\d+\.\d+)\|>")          self.l...

[View in documentation](tokenization_whisper.py_docs.md)

### `timestamp_tokens`

Occurrences: 7

Context: ...tamp_begin = self.all_special_ids[-1] + 1         timestamp_tokens = token_ids >= timestamp_begin          consecuti...

[View in documentation](tokenization_whisper.py_docs.md)

### `token`

Occurrences: 90

Context: ...o avoid UNKs. When you're at something like a 10B token dataset you end up needing around 5K for     dece...

[View in documentation](tokenization_whisper.py_docs.md)

### `token_id`

Occurrences: 1

Context: ... a list of strings with the words, and a list of `token_id`     sequences with the tokens making up each wor...

[View in documentation](tokenization_whisper.py_docs.md)

### `token_ids`

Occurrences: 61

Context: ...)      def _decode_with_timestamps(         self, token_ids, skip_special_tokens=False, time_precision=0.02, ...

[View in documentation](tokenization_whisper.py_docs.md)

### `token_idx`

Occurrences: 2

Context: ...rent_indices = []     unicode_offset = 0      for token_idx, token in enumerate(tokens):         current_toke...

[View in documentation](tokenization_whisper.py_docs.md)

### `token_index`

Occurrences: 3

Context: ...te("#version: 0.2\n")             for bpe_tokens, token_index in sorted(self.bpe_ranks.items(), key=lambda kv: ...

[View in documentation](tokenization_whisper.py_docs.md)

### `token_indices`

Occurrences: 13

Context: ...stamps, language, return_language):     words, _, token_indices = _combine_tokens_into_words(tokenizer, tokens, l...

[View in documentation](tokenization_whisper.py_docs.md)

### `token_timestamp_sequences`

Occurrences: 10

Context: ...al   def _find_longest_common_sequence(sequences, token_timestamp_sequences=None):     # It would be much harder to do O(n) b...

[View in documentation](tokenization_whisper.py_docs.md)

### `token_timestamps`

Occurrences: 7

Context: ...      if return_timestamps == "word":             token_timestamps = output["token_timestamps"][0].tolist()         ...

[View in documentation](tokenization_whisper.py_docs.md)

### `tokenization_speech_to_text`

Occurrences: 2

Context: ... # Copied from transformers.models.speech_to_text.tokenization_speech_to_text.Speech2TextTokenizer.build_inputs_with_special_to...

[View in documentation](tokenization_whisper.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...n  import numpy as np import regex as re  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...ut...

[View in documentation](tokenization_whisper.py_docs.md)

### `tokenizer_config`

Occurrences: 1

Context: ....clean_up_tokenization_spaces` (available in the `tokenizer_config`).             output_offsets (`bool`, *optional*...

[View in documentation](tokenization_whisper.py_docs.md)

### `tokenizer_file`

Occurrences: 1

Context: ...ES_NAMES = {     "vocab_file": "vocab.json",     "tokenizer_file": "tokenizer.json",     "merges_file": "merges.tx...

[View in documentation](tokenization_whisper.py_docs.md)

### `total_sequence`

Occurrences: 6

Context: ...ences[0]     left_length = len(left_sequence)     total_sequence = []      if token_timestamp_sequences:         l...

[View in documentation](tokenization_whisper.py_docs.md)

### `total_token_timestamp_sequence`

Occurrences: 4

Context: ...p_sequence = token_timestamp_sequences[0]         total_token_timestamp_sequence = []      for seq_idx, right_sequence in enumerat...

[View in documentation](tokenization_whisper.py_docs.md)

### `transcribe_token_id`

Occurrences: 2

Context: ...lf.convert_tokens_to_ids("<|translate|>")         transcribe_token_id = self.convert_tokens_to_ids("<|transcribe|>")   ...

[View in documentation](tokenization_whisper.py_docs.md)

### `transformers.models.gpt2.tokenization_gpt2.GPT2Tokenizer._convert_token_to_id`

Occurrences: 1

Context: ... "))         return bpe_tokens      # Copied from transformers.models.gpt2.tokenization_gpt2.GPT2Tokenizer._convert_token_to_id with GPT2 -> Whisper     def _convert_token_to_id...

[View in documentation](tokenization_whisper.py_docs.md)

### `transformers.models.gpt2.tokenization_gpt2.GPT2Tokenizer._tokenize`

Occurrences: 1

Context: ...en(token_ids_1)) + suffix_ones      # Copied from transformers.models.gpt2.tokenization_gpt2.GPT2Tokenizer._tokenize with GPT2 -> Whisper     def _tokenize(self, text...

[View in documentation](tokenization_whisper.py_docs.md)

### `transformers.models.gpt2.tokenization_gpt2.GPT2Tokenizer.bpe`

Occurrences: 1

Context: ..._encoder)         return vocab      # Copied from transformers.models.gpt2.tokenization_gpt2.GPT2Tokenizer.bpe with GPT2 -> Whisper     def bpe(self, token):   ...

[View in documentation](tokenization_whisper.py_docs.md)

### `transformers.models.gpt2.tokenization_gpt2.GPT2Tokenizer.convert_tokens_to_string`

Occurrences: 1

Context: ... else:             return text      # Copied from transformers.models.gpt2.tokenization_gpt2.GPT2Tokenizer.convert_tokens_to_string with GPT2 -> Whisper     def convert_tokens_to_st...

[View in documentation](tokenization_whisper.py_docs.md)

### `transformers.models.gpt2.tokenization_gpt2.GPT2Tokenizer.prepare_for_tokenization`

Occurrences: 1

Context: ...e, merge_file, normalizer_file      # Copied from transformers.models.gpt2.tokenization_gpt2.GPT2Tokenizer.prepare_for_tokenization with GPT2 -> Whisper     def prepare_for_tokeniza...

[View in documentation](tokenization_whisper.py_docs.md)

### `transformers.models.gpt2.tokenization_gpt2.bytes_to_unicode`

Occurrences: 1

Context: ...    "openai/whisper-base": 448, }   # Copied from transformers.models.gpt2.tokenization_gpt2.bytes_to_unicode def bytes_to_unicode():     """     Returns list ...

[View in documentation](tokenization_whisper.py_docs.md)

### `transformers.models.gpt2.tokenization_gpt2.get_pairs`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.gpt2.tokenization_gpt2.get_pairs def get_pairs(word):     """     Return set of sy...

[View in documentation](tokenization_whisper.py_docs.md)

### `transformers.models.speech_to_text.tokenization_speech_to_text.Speech2TextTokenizer.build_inputs_with_special_tokens`

Occurrences: 1

Context: ...d)         return bos_sequence      # Copied from transformers.models.speech_to_text.tokenization_speech_to_text.Speech2TextTokenizer.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(self, to...

[View in documentation](tokenization_whisper.py_docs.md)

### `transformers.models.speech_to_text.tokenization_speech_to_text.Speech2TextTokenizer.get_special_tokens_mask`

Occurrences: 1

Context: ...en_ids_1 + [self.eos_token_id]      # Copied from transformers.models.speech_to_text.tokenization_speech_to_text.Speech2TextTokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_whisper.py_docs.md)

### `translate_token_id`

Occurrences: 2

Context: ...rt_tokens_to_ids("<|startoftranscript|>")         translate_token_id = self.convert_tokens_to_ids("<|translate|>")    ...

[View in documentation](tokenization_whisper.py_docs.md)

### `typing`

Occurrences: 1

Context: ...on import os from functools import lru_cache from typing import Optional, Union  import numpy as np import...

[View in documentation](tokenization_whisper.py_docs.md)

### `unicode_offset`

Occurrences: 3

Context: ... current_tokens = []     current_indices = []     unicode_offset = 0      for token_idx, token in enumerate(tokens...

[View in documentation](tokenization_whisper.py_docs.md)

### `unk_token`

Occurrences: 10

Context: ....html#bytes.decode) for more information.         unk_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_whisper.py_docs.md)

### `use_source_tokenizer`

Occurrences: 1

Context: ...  self._decode_use_source_tokenizer = kwargs.pop("use_source_tokenizer", False)         filtered_tokens = self.convert_i...

[View in documentation](tokenization_whisper.py_docs.md)

### `vocab_file`

Occurrences: 8

Context: ...nglishTextNormalizer   VOCAB_FILES_NAMES = {     "vocab_file": "vocab.json",     "tokenizer_file": "tokenizer....

[View in documentation](tokenization_whisper.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ... token at the start of the sequence.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_whisper.py_docs.md)

### `vocab_handle`

Occurrences: 4

Context: ...       with open(vocab_file, encoding="utf-8") as vocab_handle:             self.encoder = json.load(vocab_handl...

[View in documentation](tokenization_whisper.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...tamps = predict_timestamps      @property     def vocab_size(self) -> int:         return len(self.encoder)   ...

[View in documentation](tokenization_whisper.py_docs.md)

### `with_space`

Occurrences: 2

Context: ...bword_tokens[0] >= tokenizer.eos_token_id         with_space = subword.startswith(" ")         punctuation = s...

[View in documentation](tokenization_whisper.py_docs.md)

### `word_tokens`

Occurrences: 11

Context: ...guages don't typically use spaces.         words, word_tokens, token_indices = _split_tokens_on_unicode(tokeniz...

[View in documentation](tokenization_whisper.py_docs.md)

