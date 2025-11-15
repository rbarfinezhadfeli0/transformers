# Keywords: generation_whisper.py

**File**: `src/transformers/models/whisper/generation_whisper.py`
**Keywords extracted**: 320

---

## Keyword Index

### `AutoFeatureExtractor`

Occurrences: 2

Context: ...To prepare the array into `input_features`, the [`AutoFeatureExtractor`] should be used for extracting the mel          ...

[View in documentation](generation_whisper.py_docs.md)

### `AutoProcessor`

Occurrences: 4

Context: ...import torch         >>> from transformers import AutoProcessor, WhisperForConditionalGeneration         >>> from...

[View in documentation](generation_whisper.py_docs.md)

### `BaseModelOutput`

Occurrences: 4

Context: ...ppingCriteriaList from ...modeling_outputs import BaseModelOutput from ...utils import logging from .tokenization_w...

[View in documentation](generation_whisper.py_docs.md)

### `Callable`

Occurrences: 5

Context: ... warnings import zlib from collections.abc import Callable, Iterator from typing import Optional, Union  imp...

[View in documentation](generation_whisper.py_docs.md)

### `DeepSpeed`

Occurrences: 1

Context: ...th                 `FullyShardedDataParallel` and DeepSpeed ZeRO Stage 3).             return_timestamps (`bo...

[View in documentation](generation_whisper.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 3

Context: ...h import nn  from transformers.cache_utils import EncoderDecoderCache  from ...generation import GenerationConfig, Gene...

[View in documentation](generation_whisper.py_docs.md)

### `FloatTensor`

Occurrences: 5

Context: ...dding and conversion into a tensor of type `torch.FloatTensor`.                 See [`~WhisperFeatureExtractor....

[View in documentation](generation_whisper.py_docs.md)

### `FullyShardedDataParallel`

Occurrences: 1

Context: ...needed to avoid deadlocking with                 `FullyShardedDataParallel` and DeepSpeed ZeRO Stage 3).             return_...

[View in documentation](generation_whisper.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ...o use `input_features` instead.",                 FutureWarning,             )          # 1. prepare generation c...

[View in documentation](generation_whisper.py_docs.md)

### `GenerateBeamEncoderDecoderOutput`

Occurrences: 1

Context: ...erDecoderOutput`]                 - [`~generation.GenerateBeamEncoderDecoderOutput`]                  `segments` is a list of lists ...

[View in documentation](generation_whisper.py_docs.md)

### `GenerateEncoderDecoderOutput`

Occurrences: 1

Context: ...tput`] types are:                 - [`~generation.GenerateEncoderDecoderOutput`]                 - [`~generation.GenerateBeamEnc...

[View in documentation](generation_whisper.py_docs.md)

### `GenerationConfig`

Occurrences: 7

Context: ...rt EncoderDecoderCache  from ...generation import GenerationConfig, GenerationMixin from ...generation.logits_proces...

[View in documentation](generation_whisper.py_docs.md)

### `GenerationMixin`

Occurrences: 14

Context: ...ache  from ...generation import GenerationConfig, GenerationMixin from ...generation.logits_process import (     Lo...

[View in documentation](generation_whisper.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](generation_whisper.py_docs.md)

### `LogitsProcessorList`

Occurrences: 3

Context: ...in from ...generation.logits_process import (     LogitsProcessorList,     SuppressTokensAtBeginLogitsProcessor,     Su...

[View in documentation](generation_whisper.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ...utils.ModelOutput`] or `dict[str, Any]` or `torch.LongTensor`:                  One of the following:         ...

[View in documentation](generation_whisper.py_docs.md)

### `ModelOutput`

Occurrences: 6

Context: ...              Whether or not to return a [`~utils.ModelOutput`] instead of just returning the generated tokens....

[View in documentation](generation_whisper.py_docs.md)

### `Optional`

Occurrences: 26

Context: ....abc import Callable, Iterator from typing import Optional, Union  import numpy as np import torch import to...

[View in documentation](generation_whisper.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...           j -= 1         else:             raise RuntimeError(                 f"Internal error in dynamic time...

[View in documentation](generation_whisper.py_docs.md)

### `StoppingCriteriaList`

Occurrences: 3

Context: ...or, ) from ...generation.stopping_criteria import StoppingCriteriaList from ...modeling_outputs import BaseModelOutput f...

[View in documentation](generation_whisper.py_docs.md)

### `SuppressTokensAtBeginLogitsProcessor`

Occurrences: 2

Context: ...its_process import (     LogitsProcessorList,     SuppressTokensAtBeginLogitsProcessor,     SuppressTokensLogitsProcessor,     WhisperNo...

[View in documentation](generation_whisper.py_docs.md)

### `SuppressTokensLogitsProcessor`

Occurrences: 3

Context: ...st,     SuppressTokensAtBeginLogitsProcessor,     SuppressTokensLogitsProcessor,     WhisperNoSpeechDetection,     WhisperTimeSta...

[View in documentation](generation_whisper.py_docs.md)

### `TASK_IDS`

Occurrences: 3

Context: ... import logging from .tokenization_whisper import TASK_IDS, TO_LANGUAGE_CODE   logger = logging.get_logger(_...

[View in documentation](generation_whisper.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...is None for l in language):                 raise TypeError(                     "Expected `language` to be `...

[View in documentation](generation_whisper.py_docs.md)

### `ValueError`

Occurrences: 24

Context: ...idth <= 0 or filter_width % 2 != 1:         raise ValueError("`filter_width` should be an odd number")      pa...

[View in documentation](generation_whisper.py_docs.md)

### `WhisperFeatureExtractor`

Occurrences: 2

Context: ... type `torch.FloatTensor`.                 See [`~WhisperFeatureExtractor.__call__`] for details.             generation_co...

[View in documentation](generation_whisper.py_docs.md)

### `WhisperForConditionalGeneration`

Occurrences: 4

Context: ...      >>> from transformers import AutoProcessor, WhisperForConditionalGeneration         >>> from datasets import load_dataset, Au...

[View in documentation](generation_whisper.py_docs.md)

### `WhisperGenerationMixin`

Occurrences: 1

Context: ...stamps     else:         return sequences   class WhisperGenerationMixin(GenerationMixin):     def _extract_token_timestam...

[View in documentation](generation_whisper.py_docs.md)

### `WhisperNoSpeechDetection`

Occurrences: 4

Context: ...Processor,     SuppressTokensLogitsProcessor,     WhisperNoSpeechDetection,     WhisperTimeStampLogitsProcessor, ) from ...g...

[View in documentation](generation_whisper.py_docs.md)

### `WhisperProcessor`

Occurrences: 1

Context: ...tensor of token IDs created by passing text to [`~WhisperProcessor.get_prompt_ids`] that is                 provided...

[View in documentation](generation_whisper.py_docs.md)

### `WhisperTimeStampLogitsProcessor`

Occurrences: 2

Context: ...ogitsProcessor,     WhisperNoSpeechDetection,     WhisperTimeStampLogitsProcessor, ) from ...generation.stopping_criteria import St...

[View in documentation](generation_whisper.py_docs.md)

### `WhisperTimestampsLogitsProcessor`

Occurrences: 1

Context: ...n the timestamps with the text. This enables the `WhisperTimestampsLogitsProcessor`.                 For audios longer than 30 secon...

[View in documentation](generation_whisper.py_docs.md)

### `_check_decoder_input_ids`

Occurrences: 2

Context: ...ed explicitly by the generate method         self._check_decoder_input_ids(kwargs=kwargs)         # `output_attentions` is d...

[View in documentation](generation_whisper.py_docs.md)

### `_dynamic_time_warping`

Occurrences: 2

Context: ...sort()[0][..., pad_width]     return result   def _dynamic_time_warping(matrix: np.ndarray):     """     Measures similar...

[View in documentation](generation_whisper.py_docs.md)

### `_expand_variables_for_generation`

Occurrences: 2

Context: ...    do_condition_on_prev_tokens,         ) = self._expand_variables_for_generation(             input_features=input_features,      ...

[View in documentation](generation_whisper.py_docs.md)

### `_extract_token_timestamps`

Occurrences: 2

Context: ... WhisperGenerationMixin(GenerationMixin):     def _extract_token_timestamps(         self, generate_outputs, alignment_heads,...

[View in documentation](generation_whisper.py_docs.md)

### `_get_attr_from_logit_processors`

Occurrences: 4

Context: ...::-1]     return text_indices, time_indices   def _get_attr_from_logit_processors(logits_processor, logit_processor_class, attribut...

[View in documentation](generation_whisper.py_docs.md)

### `_get_input_segment`

Occurrences: 2

Context: ...m input features             segment_input = self._get_input_segment(                 input_features=input_features,  ...

[View in documentation](generation_whisper.py_docs.md)

### `_maybe_reduce_batch`

Occurrences: 2

Context: ...    input_features, cur_bsz, batch_idx_map = self._maybe_reduce_batch(                 input_features=input_features,  ...

[View in documentation](generation_whisper.py_docs.md)

### `_maybe_warn_unused_inputs`

Occurrences: 1

Context: ...puts` to `generate`.")      @staticmethod     def _maybe_warn_unused_inputs(         condition_on_prev_tokens,         temper...

[View in documentation](generation_whisper.py_docs.md)

### `_median_filter`

Occurrences: 3

Context: ...ODE   logger = logging.get_logger(__name__)   def _median_filter(inputs: torch.Tensor, filter_width: int) -> torch...

[View in documentation](generation_whisper.py_docs.md)

### `_need_fallback`

Occurrences: 3

Context: ...since it is needed for avg logprob calculation in _need_fallback                         num_paddings -= 1        ...

[View in documentation](generation_whisper.py_docs.md)

### `_pad_to_max_length`

Occurrences: 4

Context: ...ssor, attribute_name, None)     return None   def _pad_to_max_length(     current_segments,     pad_token_id,     devi...

[View in documentation](generation_whisper.py_docs.md)

### `_postprocess_outputs`

Occurrences: 2

Context: ...m             seek_sequences, seek_outputs = self._postprocess_outputs(                 seek_outputs=seek_outputs,      ...

[View in documentation](generation_whisper.py_docs.md)

### `_prepare_decoder_input_ids`

Occurrences: 2

Context: ...  )              decoder_input_ids, kwargs = self._prepare_decoder_input_ids(                 cur_bsz=cur_bsz,                ...

[View in documentation](generation_whisper.py_docs.md)

### `_prepare_segments`

Occurrences: 2

Context: ...onfig,         )          current_segments = self._prepare_segments(             prompt_ids=prompt_ids,             b...

[View in documentation](generation_whisper.py_docs.md)

### `_retrieve_avg_logprobs`

Occurrences: 2

Context: ...[index]["scores"]                 logprobs = self._retrieve_avg_logprobs(                     scores,                     ...

[View in documentation](generation_whisper.py_docs.md)

### `_retrieve_compression_ratio`

Occurrences: 2

Context: ...is not None:             compression_ratio = self._retrieve_compression_ratio(seek_sequence, vocab_size)              if compre...

[View in documentation](generation_whisper.py_docs.md)

### `_retrieve_init_tokens`

Occurrences: 2

Context: ...backward compatibility         init_tokens = self._retrieve_init_tokens(             input_features,             batch_si...

[View in documentation](generation_whisper.py_docs.md)

### `_retrieve_logit_processors`

Occurrences: 2

Context: ...ss_tokens = None          logits_processor = self._retrieve_logit_processors(             generation_config=generation_config,...

[View in documentation](generation_whisper.py_docs.md)

### `_retrieve_max_frames_and_seek`

Occurrences: 2

Context: ... temperatures[0]          max_frames, seek = self._retrieve_max_frames_and_seek(             batch_size=batch_size,             a...

[View in documentation](generation_whisper.py_docs.md)

### `_retrieve_segment`

Occurrences: 2

Context: ...                  segments, segment_offset = self._retrieve_segment(                     seek_sequence=seek_sequence,...

[View in documentation](generation_whisper.py_docs.md)

### `_retrieve_total_input_frames`

Occurrences: 2

Context: ...ons         batch_size, total_input_frames = self._retrieve_total_input_frames(             input_features=input_features, input...

[View in documentation](generation_whisper.py_docs.md)

### `_set_condition_on_prev_tokens`

Occurrences: 2

Context: ...retrieve global generation variables         self._set_condition_on_prev_tokens(             condition_on_prev_tokens=condition_o...

[View in documentation](generation_whisper.py_docs.md)

### `_set_language_and_task`

Occurrences: 2

Context: ...n_config=generation_config         )         self._set_language_and_task(             language=language, task=task, is_mul...

[View in documentation](generation_whisper.py_docs.md)

### `_set_max_new_tokens_and_length`

Occurrences: 2

Context: ...set max new tokens or max length             self._set_max_new_tokens_and_length(                 config=self.config,             ...

[View in documentation](generation_whisper.py_docs.md)

### `_set_num_frames`

Occurrences: 2

Context: ...n_config=generation_config         )         self._set_num_frames(             return_token_timestamps=return_token...

[View in documentation](generation_whisper.py_docs.md)

### `_set_prompt_condition_type`

Occurrences: 2

Context: ...=condition_on_prev_tokens,         )         self._set_prompt_condition_type(             generation_config=generation_config,...

[View in documentation](generation_whisper.py_docs.md)

### `_set_return_outputs`

Occurrences: 2

Context: ...ned or not         return_dict_in_generate = self._set_return_outputs(             return_dict_in_generate=return_dict_...

[View in documentation](generation_whisper.py_docs.md)

### `_set_return_timestamps`

Occurrences: 2

Context: ..._config,         )         timestamp_begin = self._set_return_timestamps(             return_timestamps=return_timestamps,...

[View in documentation](generation_whisper.py_docs.md)

### `_set_thresholds_and_condition`

Occurrences: 2

Context: ...            kwargs=kwargs,         )         self._set_thresholds_and_condition(             generation_config=generation_config,...

[View in documentation](generation_whisper.py_docs.md)

### `_setup_no_speech_detection`

Occurrences: 2

Context: ...no_speech_threshold is not None:             self._setup_no_speech_detection(logits_processor, segment_input, decoder_input_id...

[View in documentation](generation_whisper.py_docs.md)

### `_stack_split_outputs`

Occurrences: 2

Context: ...n return a ModelOutput             outputs = self._stack_split_outputs(seek_outputs, model_output_type, self.device, kwa...

[View in documentation](generation_whisper.py_docs.md)

### `active_segments`

Occurrences: 2

Context: ...73f346223433/whisper/decoding.py#L609             active_segments = [current_segments[i] if do_condition_on_prev_to...

[View in documentation](generation_whisper.py_docs.md)

### `alignment_heads`

Occurrences: 6

Context: ...token_timestamps(         self, generate_outputs, alignment_heads, time_precision=0.02, num_frames=None, num_input_...

[View in documentation](generation_whisper.py_docs.md)

### `all_past_key_values`

Occurrences: 6

Context: ...m                     return None                 all_past_key_values = []                 for layer_idx in range(self....

[View in documentation](generation_whisper.py_docs.md)

### `allowed_cond_types`

Occurrences: 4

Context: ...eneration_config, prompt_condition_type):         allowed_cond_types = ["first-segment", "all-segments"]          # de...

[View in documentation](generation_whisper.py_docs.md)

### `arguments`

Occurrences: 5

Context: ...mplement the default logits processors built from arguments and                 generation config. If a logit...

[View in documentation](generation_whisper.py_docs.md)

### `as_tensor`

Occurrences: 1

Context: ...tokens[i] if t is not None]          return torch.as_tensor(init_tokens, dtype=torch.long, device=self.device...

[View in documentation](generation_whisper.py_docs.md)

### `assistant_model`

Occurrences: 8

Context: ...ot None             else 1,         )         if "assistant_model" in kwargs:             # speculative decoding: t...

[View in documentation](generation_whisper.py_docs.md)

### `attention_heads`

Occurrences: 1

Context: ...ensor of shape         # (batch size * num beams, attention_heads, output length, input length).         cross_atte...

[View in documentation](generation_whisper.py_docs.md)

### `attention_mask`

Occurrences: 25

Context: ...num_segment_frames: Optional[int] = None,         attention_mask: Optional[torch.Tensor] = None,         time_prec...

[View in documentation](generation_whisper.py_docs.md)

### `attribute_name`

Occurrences: 2

Context: ...ocessors(logits_processor, logit_processor_class, attribute_name):     if logits_processor is not None:         lo...

[View in documentation](generation_whisper.py_docs.md)

### `avg_logprob`

Occurrences: 1

Context: ... don't remove the eos token logprob! it counts in avg_logprob calculation in the original implementation       ...

[View in documentation](generation_whisper.py_docs.md)

### `avg_logprobs`

Occurrences: 2

Context: ...s[i]] for i in range(logprobs.shape[0]))          avg_logprobs = sum_logprobs / len(tokens)         return avg_l...

[View in documentation](generation_whisper.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...amps=True)          >>> transcription = processor.batch_decode(generated_ids, skip_special_tokens=True)         ...

[View in documentation](generation_whisper.py_docs.md)

### `batch_id`

Occurrences: 2

Context: ...d. This function takes 2 arguments: the batch ID `batch_id` and                 `input_ids`. It has to retur...

[View in documentation](generation_whisper.py_docs.md)

### `batch_idx`

Occurrences: 14

Context: ...warping on each element of the batch.         for batch_idx in range(batch_size):             if num_frames i...

[View in documentation](generation_whisper.py_docs.md)

### `batch_idx_map`

Occurrences: 28

Context: ...config.num_return_sequences         (             batch_idx_map,             cur_bsz,             input_features,...

[View in documentation](generation_whisper.py_docs.md)

### `batch_size`

Occurrences: 48

Context: ...ht_length or cross_attentions[0].shape[2]         batch_size = generate_outputs.sequences.shape[0]         tim...

[View in documentation](generation_whisper.py_docs.md)

### `beam_idx`

Occurrences: 2

Context: ...ne and key == "scores":                 return [v[beam_idx].cpu() for (v, beam_idx) in zip(values, beam_indi...

[View in documentation](generation_whisper.py_docs.md)

### `beam_indices`

Occurrences: 18

Context: ...2, 3])          weight_length = None          if "beam_indices" in generate_outputs:             # If beam searc...

[View in documentation](generation_whisper.py_docs.md)

### `beam_indices_first_step_unrolled`

Occurrences: 2

Context: ...eight_length += num_input_ids - 1                 beam_indices_first_step_unrolled = (                     torch.ones(beam_indices.s...

[View in documentation](generation_whisper.py_docs.md)

### `begin_index`

Occurrences: 11

Context: ...uts" in kwargs else input_features.device         begin_index = init_tokens.shape[1]         num_beams = kwargs...

[View in documentation](generation_whisper.py_docs.md)

### `begin_suppress_processor`

Occurrences: 3

Context: ...ig.begin_suppress_tokens is not None:             begin_suppress_processor = SuppressTokensAtBeginLogitsProcessor(          ...

[View in documentation](generation_whisper.py_docs.md)

### `begin_suppress_tokens`

Occurrences: 4

Context: ...to return eos token             generation_config.begin_suppress_tokens = None          logits_processor = self._retrieve...

[View in documentation](generation_whisper.py_docs.md)

### `bos_token_tensor`

Occurrences: 8

Context: ... padding_side="right",     padding="longest",     bos_token_tensor=None,     cut_off_length=None,     return_token_t...

[View in documentation](generation_whisper.py_docs.md)

### `cache_implementation`

Occurrences: 2

Context: ...put_ids.shape[0]             if generation_config.cache_implementation == "static" and cur_bsz < batch_size:            ...

[View in documentation](generation_whisper.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...onal as F from torch import nn  from transformers.cache_utils import EncoderDecoderCache  from ...generation im...

[View in documentation](generation_whisper.py_docs.md)

### `cast_column`

Occurrences: 1

Context: ...      >>> # resample to 16kHz         >>> ds = ds.cast_column("audio", Audio(sampling_rate=16000))         >>> ...

[View in documentation](generation_whisper.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...copy import math import warnings import zlib from collections.abc import Callable, Iterator from typing import Opti...

[View in documentation](generation_whisper.py_docs.md)

### `compression_ratio`

Occurrences: 4

Context: ...pression_ratio_threshold is not None:             compression_ratio = self._retrieve_compression_ratio(seek_sequence,...

[View in documentation](generation_whisper.py_docs.md)

### `compression_ratio_threshold`

Occurrences: 18

Context: ...[Union[float, tuple[float, ...]]] = None,         compression_ratio_threshold: Optional[float] = None,         logprob_threshol...

[View in documentation](generation_whisper.py_docs.md)

### `condition_on_prev_tokens`

Occurrences: 32

Context: ...7).     2. In the middle of generation, e.g. when condition_on_prev_tokens=True and we want to use the last generated tokens...

[View in documentation](generation_whisper.py_docs.md)

### `constant_values`

Occurrences: 1

Context: ...    jumps = np.pad(np.diff(text_indices), (1, 0), constant_values=1).astype(bool)             jump_times = time_ind...

[View in documentation](generation_whisper.py_docs.md)

### `copy`

Occurrences: 8

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](generation_whisper.py_docs.md)

### `cross_attention_cache`

Occurrences: 3

Context: ..._idx][None].cpu(),                         values.cross_attention_cache.layers[layer_idx].keys[batch_idx][None].cpu(),   ...

[View in documentation](generation_whisper.py_docs.md)

### `cross_attention_k`

Occurrences: 2

Context: ...              self_attention_k, self_attention_v, cross_attention_k, cross_attention_v = (                           ...

[View in documentation](generation_whisper.py_docs.md)

### `cross_attention_v`

Occurrences: 2

Context: ...attention_k, self_attention_v, cross_attention_k, cross_attention_v = (                             torch.stack(     ...

[View in documentation](generation_whisper.py_docs.md)

### `cross_attentions`

Occurrences: 8

Context: ...tion_heads, output length, input length).         cross_attentions = []         for i in range(self.config.decoder_l...

[View in documentation](generation_whisper.py_docs.md)

### `cur_bsz`

Occurrences: 40

Context: ...         (             batch_idx_map,             cur_bsz,             input_features,             seek,   ...

[View in documentation](generation_whisper.py_docs.md)

### `current_segment_list`

Occurrences: 5

Context: ...oken_timestamps         return sequences      for current_segment_list in current_segments:         if current_segment_l...

[View in documentation](generation_whisper.py_docs.md)

### `current_segments`

Occurrences: 18

Context: ...ne)     return None   def _pad_to_max_length(     current_segments,     pad_token_id,     device,     padding_side="...

[View in documentation](generation_whisper.py_docs.md)

### `current_slice`

Occurrences: 5

Context: ...egment to list of all segments             for i, current_slice in enumerate(slices):                 is_last_sli...

[View in documentation](generation_whisper.py_docs.md)

### `cut_index`

Occurrences: 3

Context: ...ek[prev_i] >= max_frames[prev_i]:                 cut_index = i + (cur_bsz - prev_bsz)                 cur_bs...

[View in documentation](generation_whisper.py_docs.md)

### `cut_off_length`

Occurrences: 10

Context: ...padding="longest",     bos_token_tensor=None,     cut_off_length=None,     return_token_timestamps=False,     forc...

[View in documentation](generation_whisper.py_docs.md)

### `datasets`

Occurrences: 2

Context: ... WhisperForConditionalGeneration         >>> from datasets import load_dataset, Audio          >>> processor...

[View in documentation](generation_whisper.py_docs.md)

### `decoder_attention_mask`

Occurrences: 12

Context: ...        )                 if generate_kwargs.get("decoder_attention_mask") is not None:                     generate_kwarg...

[View in documentation](generation_whisper.py_docs.md)

### `decoder_attentions`

Occurrences: 2

Context: ...x].cpu() for v in values]             if key in ["decoder_attentions", "decoder_hidden_states", "cross_attentions"]:  ...

[View in documentation](generation_whisper.py_docs.md)

### `decoder_hidden_states`

Occurrences: 2

Context: ...es]             if key in ["decoder_attentions", "decoder_hidden_states", "cross_attentions"]:                 return tup...

[View in documentation](generation_whisper.py_docs.md)

### `decoder_input_ids`

Occurrences: 60

Context: ...e and we want to use the last generated tokens as decoder_input_ids:        we must skip one of the double ending tim...

[View in documentation](generation_whisper.py_docs.md)

### `decoder_layers`

Occurrences: 3

Context: ...d token         """         # Create a list with `decoder_layers` elements, each a tensor of shape         # (batc...

[View in documentation](generation_whisper.py_docs.md)

### `decoder_start_token_id`

Occurrences: 3

Context: ...correctly. It cannot be used in conjunction with `decoder_start_token_id` as it overwrites this value.             prompt_...

[View in documentation](generation_whisper.py_docs.md)

### `detect_language`

Occurrences: 2

Context: ...er language detection             lang_ids = self.detect_language(                 input_features=input_features,  ...

[View in documentation](generation_whisper.py_docs.md)

### `do_condition_on_prev_tokens`

Occurrences: 15

Context: ... max_frames,             init_tokens,             do_condition_on_prev_tokens,         ) = self._expand_variables_for_generatio...

[View in documentation](generation_whisper.py_docs.md)

### `do_sample`

Occurrences: 6

Context: ... generate(), e.g. `.generate(inputs, num_beams=4, do_sample=True)`.          For an overview of generation st...

[View in documentation](generation_whisper.py_docs.md)

### `encoder_attentions`

Occurrences: 7

Context: ...quences > 1:                 if hasattr(outputs, "encoder_attentions") and outputs.encoder_attentions is not None:    ...

[View in documentation](generation_whisper.py_docs.md)

### `encoder_hidden_states`

Occurrences: 7

Context: ...           )                 if hasattr(outputs, "encoder_hidden_states") and outputs.encoder_hidden_states is not None: ...

[View in documentation](generation_whisper.py_docs.md)

### `encoder_outputs`

Occurrences: 25

Context: ...trieve logits processors         device = kwargs["encoder_outputs"][0].device if "encoder_outputs" in kwargs else i...

[View in documentation](generation_whisper.py_docs.md)

### `encoder_outputs_shape`

Occurrences: 3

Context: ...      if "encoder_outputs" in kwargs:             encoder_outputs_shape = (                 kwargs["encoder_outputs"][0]....

[View in documentation](generation_whisper.py_docs.md)

### `end_timestamp_pos`

Occurrences: 2

Context: ...r single_timestamp_ending else -2                 end_timestamp_pos = sliced_tokens[idx_sliced_tokens] - timestamp_be...

[View in documentation](generation_whisper.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...neration_config.pad_token_id == generation_config.eos_token_id:                         # we do not remove the e...

[View in documentation](generation_whisper.py_docs.md)

### `every`

Occurrences: 2

Context: ...wargs=kwargs,             )              # 6.7 In every generated sequence, split by timestamp tokens and...

[View in documentation](generation_whisper.py_docs.md)

### `extra_kwargs`

Occurrences: 2

Context: ..., WhisperNoSpeechDetection, "set_inputs")         extra_kwargs = {k: v for k, v in kwargs.items() if torch.is_te...

[View in documentation](generation_whisper.py_docs.md)

### `fallback_idx`

Occurrences: 2

Context: ...nt_input, decoder_input_ids, kwargs)          for fallback_idx, temperature in enumerate(temperatures):         ...

[View in documentation](generation_whisper.py_docs.md)

### `fallback_index_map`

Occurrences: 7

Context: ...ld_skip = [False for _ in range(cur_bsz)]         fallback_index_map = list(range(cur_bsz))         if generation_conf...

[View in documentation](generation_whisper.py_docs.md)

### `feature_size`

Occurrences: 2

Context: ...t_features (`torch.Tensor` of shape `(batch_size, feature_size, sequence_length)`, *optional*):                 ...

[View in documentation](generation_whisper.py_docs.md)

### `filter_width`

Occurrences: 7

Context: ...ame__)   def _median_filter(inputs: torch.Tensor, filter_width: int) -> torch.Tensor:     """     Applies a medi...

[View in documentation](generation_whisper.py_docs.md)

### `final_segments`

Occurrences: 4

Context: ... size > 1, we make sure to pad the output         final_segments = (             [x[1:] for x in current_segments]...

[View in documentation](generation_whisper.py_docs.md)

### `force_unique_generate_call`

Occurrences: 18

Context: ...ngth=None,     return_token_timestamps=False,     force_unique_generate_call=False,     skip_ending_double_timestamps=False,  ...

[View in documentation](generation_whisper.py_docs.md)

### `forced_decoder_ids`

Occurrences: 24

Context: ...rt_token_id]          # TL;DR we silently ignore `forced_decoder_ids` (old flag) when `task` or `language` (new flags)...

[View in documentation](generation_whisper.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...set, Audio          >>> processor = AutoProcessor.from_pretrained("openai/whisper-tiny.en")         >>> model = Whi...

[View in documentation](generation_whisper.py_docs.md)

### `generate`

Occurrences: 32

Context: ...s: the input audio and the output tokens. Used to generate     token-level timestamps.     """     output_le...

[View in documentation](generation_whisper.py_docs.md)

### `generate_config`

Occurrences: 1

Context: ...nal*):                 Ad hoc parametrization of `generate_config` and/or additional model-specific kwargs that wil...

[View in documentation](generation_whisper.py_docs.md)

### `generate_kwargs`

Occurrences: 10

Context: ...     generation_config.num_beams = 1              generate_kwargs = copy.copy(kwargs)             for key in ["do_s...

[View in documentation](generation_whisper.py_docs.md)

### `generate_outputs`

Occurrences: 7

Context: ...     def _extract_token_timestamps(         self, generate_outputs, alignment_heads, time_precision=0.02, num_frames...

[View in documentation](generation_whisper.py_docs.md)

### `generate_with_fallback`

Occurrences: 3

Context: ...          model_output_type,             ) = self.generate_with_fallback(                 segment_input=segment_input,    ...

[View in documentation](generation_whisper.py_docs.md)

### `generated_ids`

Occurrences: 6

Context: ...        >>> # transcribe audio to ids         >>> generated_ids = model.generate(**inputs, return_timestamps=True...

[View in documentation](generation_whisper.py_docs.md)

### `generation_config`

Occurrences: 212

Context: ..._features: Optional[torch.Tensor] = None,         generation_config: Optional[GenerationConfig] = None,         logit...

[View in documentation](generation_whisper.py_docs.md)

### `generation_strategies`

Occurrences: 1

Context: ...amples, check out the [following         guide](./generation_strategies).          </Tip>          Parameters:           ...

[View in documentation](generation_whisper.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort TASK_IDS, TO_LANGUAGE_CODE   logger = logging.get_logger(__name__)   def _median_filter(inputs: torch.Tens...

[View in documentation](generation_whisper.py_docs.md)

### `get_prompt_ids`

Occurrences: 1

Context: ...Ds created by passing text to [`~WhisperProcessor.get_prompt_ids`] that is                 provided as a prompt to...

[View in documentation](generation_whisper.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...en_state` of shape `(batch_size, sequence_length, hidden_size)`, *optional*) is a sequence of                 h...

[View in documentation](generation_whisper.py_docs.md)

### `hidden_states`

Occurrences: 1

Context: ...le consists of (`last_hidden_state`, *optional*: `hidden_states`, *optional*: `attentions`)                 `last...

[View in documentation](generation_whisper.py_docs.md)

### `idx_offset`

Occurrences: 9

Context: ...amps"] if return_token_timestamps else []         idx_offset = decoder_input_ids.shape[-1]         device = se...

[View in documentation](generation_whisper.py_docs.md)

### `idx_sliced_tokens`

Occurrences: 2

Context: ...liced_tokens[0] - timestamp_begin                 idx_sliced_tokens = -1 if not is_last_slice or single_timestamp_end...

[View in documentation](generation_whisper.py_docs.md)

### `index_select`

Occurrences: 2

Context: ...      # We need to replace the index with 0 since index_select gives an error if any of the indexes is -1.      ...

[View in documentation](generation_whisper.py_docs.md)

### `init_tokens`

Occurrences: 43

Context: ...ss self.config for backward compatibility         init_tokens = self._retrieve_init_tokens(             input_f...

[View in documentation](generation_whisper.py_docs.md)

### `input`

Occurrences: 26

Context: ...th `filter_width` along the last dimension of the input.      The `inputs` tensor is assumed to be 3- or ...

[View in documentation](generation_whisper.py_docs.md)

### `input_features`

Occurrences: 51

Context: ...mestamps      def generate(         self,         input_features: Optional[torch.Tensor] = None,         generatio...

[View in documentation](generation_whisper.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...nts: the batch ID `batch_id` and                 `input_ids`. It has to return a list with the allowed tokens...

[View in documentation](generation_whisper.py_docs.md)

### `input_length`

Occurrences: 6

Context: ...oken-level timestamps.     """     output_length, input_length = matrix.shape     cost = np.ones((output_length ...

[View in documentation](generation_whisper.py_docs.md)

### `input_stride`

Occurrences: 11

Context: ...       # 2. set global generate variables         input_stride = self.model.encoder.conv1.stride[0] * self.model...

[View in documentation](generation_whisper.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...D `batch_id` and the previously generated tokens `inputs_ids`. This argument is useful                 for con...

[View in documentation](generation_whisper.py_docs.md)

### `is_lang_id_undefined`

Occurrences: 2

Context: ..._ids[0][0]}.",                         )          is_lang_id_undefined = len(init_tokens) <= 1 or (len(init_tokens) > 1 ...

[View in documentation](generation_whisper.py_docs.md)

### `is_language_code`

Occurrences: 2

Context: ...<|{language}|>"             else:                 is_language_code = len(language) == 2                 raise ValueE...

[View in documentation](generation_whisper.py_docs.md)

### `is_last_slice`

Occurrences: 2

Context: ...rrent_slice in enumerate(slices):                 is_last_slice = i == len(slices) - 1                 sliced_tok...

[View in documentation](generation_whisper.py_docs.md)

### `is_low_temperature`

Occurrences: 2

Context: ...k_index_map[i]] = seek_outputs[i]                 is_low_temperature = temperature is None or temperature < 0.5       ...

[View in documentation](generation_whisper.py_docs.md)

### `is_multilingual`

Occurrences: 13

Context: ...: Optional[Union[str, list[str]]] = None,         is_multilingual: Optional[bool] = None,         prompt_ids: Optio...

[View in documentation](generation_whisper.py_docs.md)

### `is_shortform`

Occurrences: 19

Context: ...ide=input_stride, kwargs=kwargs         )         is_shortform = total_input_frames <= num_segment_frames       ...

[View in documentation](generation_whisper.py_docs.md)

### `is_tensor`

Occurrences: 1

Context: ...wargs = {k: v for k, v in kwargs.items() if torch.is_tensor(v)}         set_inputs({"inputs": segment_input, ...

[View in documentation](generation_whisper.py_docs.md)

### `jump_times`

Occurrences: 3

Context: ..., 0), constant_values=1).astype(bool)             jump_times = time_indices[jumps] * time_precision           ...

[View in documentation](generation_whisper.py_docs.md)

### `lang_ids`

Occurrences: 9

Context: ...      # Update init_tokens with languages         lang_ids = None         if language is not None:          ...

[View in documentation](generation_whisper.py_docs.md)

### `lang_to_id`

Occurrences: 8

Context: ...           tokens in the `model.generation_config.lang_to_id` dictionary.             is_multilingual (`bool`,...

[View in documentation](generation_whisper.py_docs.md)

### `language_to_id`

Occurrences: 2

Context: ...t.append(num)             return lst          def language_to_id(language: str) -> int:             language = lan...

[View in documentation](generation_whisper.py_docs.md)

### `language_token`

Occurrences: 6

Context: ... in generation_config.lang_to_id:                 language_token = language             elif language in TO_LANGUA...

[View in documentation](generation_whisper.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ... *optional*):                 Tuple consists of (`last_hidden_state`, *optional*: `hidden_states`, *optional*: `atten...

[View in documentation](generation_whisper.py_docs.md)

### `last_slice`

Occurrences: 6

Context: ...ding                 slices[-1] += 1              last_slice = 0             # Add each segment to list of all...

[View in documentation](generation_whisper.py_docs.md)

### `last_timestamp_pos`

Occurrences: 5

Context: ...g right in the middle of an audio                 last_timestamp_pos = seek_sequence[last_slice - 2].item() - timestam...

[View in documentation](generation_whisper.py_docs.md)

### `layer_cache`

Occurrences: 2

Context: ...(self.config.decoder_layers):                     layer_cache = (                         values.self_attention...

[View in documentation](generation_whisper.py_docs.md)

### `layer_idx`

Occurrences: 7

Context: ...     all_past_key_values = []                 for layer_idx in range(self.config.decoder_layers):            ...

[View in documentation](generation_whisper.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...       >>> ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")          >>> input...

[View in documentation](generation_whisper.py_docs.md)

### `load_dataset`

Occurrences: 4

Context: ...tionalGeneration         >>> from datasets import load_dataset, Audio          >>> processor = AutoProcessor.fro...

[View in documentation](generation_whisper.py_docs.md)

### `log_softmax`

Occurrences: 1

Context: ... tokens[-scores.shape[0] :]          logprobs = F.log_softmax((scores * rescale_temperature).float(), dim=-1).t...

[View in documentation](generation_whisper.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tputs import BaseModelOutput from ...utils import logging from .tokenization_whisper import TASK_IDS, TO_LA...

[View in documentation](generation_whisper.py_docs.md)

### `logit_processor`

Occurrences: 3

Context: ...me):     if logits_processor is not None:         logit_processor = next((cls for cls in logits_processor if isinst...

[View in documentation](generation_whisper.py_docs.md)

### `logit_processor_class`

Occurrences: 2

Context: ..._get_attr_from_logit_processors(logits_processor, logit_processor_class, attribute_name):     if logits_processor is not ...

[View in documentation](generation_whisper.py_docs.md)

### `logits_process`

Occurrences: 1

Context: ...erationConfig, GenerationMixin from ...generation.logits_process import (     LogitsProcessorList,     SuppressTok...

[View in documentation](generation_whisper.py_docs.md)

### `logits_processor`

Occurrences: 36

Context: ...ime_indices   def _get_attr_from_logit_processors(logits_processor, logit_processor_class, attribute_name):     if l...

[View in documentation](generation_whisper.py_docs.md)

### `logprob_threshold`

Occurrences: 24

Context: ..._ratio_threshold: Optional[float] = None,         logprob_threshold: Optional[float] = None,         no_speech_thresh...

[View in documentation](generation_whisper.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...    unrolled_beam_indices = unrolled_beam_indices.masked_fill(unrolled_beam_indices == -1, 0)              # Se...

[View in documentation](generation_whisper.py_docs.md)

### `math`

Occurrences: 2

Context: ...limitations under the License. import copy import math import warnings import zlib from collections.abc ...

[View in documentation](generation_whisper.py_docs.md)

### `max_frames`

Occurrences: 18

Context: ...re         temperature = temperatures[0]          max_frames, seek = self._retrieve_max_frames_and_seek(      ...

[View in documentation](generation_whisper.py_docs.md)

### `max_length`

Occurrences: 14

Context: ...dding_side}")      if padding not in ["longest", "max_length"]:         raise ValueError(f"`padding` must be e...

[View in documentation](generation_whisper.py_docs.md)

### `max_new_tokens`

Occurrences: 15

Context: ...g, decoder_input_ids, generation_config):         max_new_tokens = generation_config.max_new_tokens if generation_...

[View in documentation](generation_whisper.py_docs.md)

### `max_source_positions`

Occurrences: 1

Context: ...  num_segment_frames = input_stride * self.config.max_source_positions         batch_size, total_input_frames = self._re...

[View in documentation](generation_whisper.py_docs.md)

### `max_target_positions`

Occurrences: 9

Context: ...nput_ids, kwargs          cut_off_length = config.max_target_positions // 2 - 1          decoder_input_ids = init_tokens...

[View in documentation](generation_whisper.py_docs.md)

### `max_total_length`

Occurrences: 6

Context: ...huggingface/transformers/pull/35750).     """     max_total_length = 0     sequences = []     token_timestamps_list ...

[View in documentation](generation_whisper.py_docs.md)

### `median_filter_width`

Occurrences: 2

Context: ...    weights = _median_filter(weights, self.config.median_filter_width)              # Average the different cross-atten...

[View in documentation](generation_whisper.py_docs.md)

### `model_output_type`

Occurrences: 7

Context: ...     do_condition_on_prev_tokens,                 model_output_type,             ) = self.generate_with_fallback(    ...

[View in documentation](generation_whisper.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...ping_criteria import StoppingCriteriaList from ...modeling_outputs import BaseModelOutput from ...utils import loggi...

[View in documentation](generation_whisper.py_docs.md)

### `monitor_progress`

Occurrences: 8

Context: ...que_generate_call: Optional[bool] = None,         monitor_progress: Optional[Callable[[torch.Tensor], None]] = None,...

[View in documentation](generation_whisper.py_docs.md)

### `needs_fallback`

Occurrences: 8

Context: ...uts_list = [None for _ in range(cur_bsz)]         needs_fallback = [False for _ in range(cur_bsz)]         should_...

[View in documentation](generation_whisper.py_docs.md)

### `new_batch_idx_map`

Occurrences: 3

Context: ...atch_idx_map):         prev_bsz = cur_bsz         new_batch_idx_map = []         for i in range(prev_bsz):           ...

[View in documentation](generation_whisper.py_docs.md)

### `new_decoder_attention_mask`

Occurrences: 3

Context: ...           new_decoder_input_ids = []             new_decoder_attention_mask = []              for i, seek_sequence in enumera...

[View in documentation](generation_whisper.py_docs.md)

### `new_decoder_input_ids`

Occurrences: 3

Context: ...[]             new_segment_input = []             new_decoder_input_ids = []             new_decoder_attention_mask = [] ...

[View in documentation](generation_whisper.py_docs.md)

### `new_fallback_index_map`

Occurrences: 3

Context: ...decoding can be of a different length             new_fallback_index_map = []             new_segment_input = []          ...

[View in documentation](generation_whisper.py_docs.md)

### `new_segment_input`

Occurrences: 3

Context: ...          new_fallback_index_map = []             new_segment_input = []             new_decoder_input_ids = []      ...

[View in documentation](generation_whisper.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...oder_start_token_id         )          with torch.no_grad():             logits = self(**inputs, decoder_in...

[View in documentation](generation_whisper.py_docs.md)

### `no_speech_detector`

Occurrences: 4

Context: ...nfig.no_speech_threshold is not None:             no_speech_detector = WhisperNoSpeechDetection(                 no_sp...

[View in documentation](generation_whisper.py_docs.md)

### `no_speech_prob`

Occurrences: 3

Context: ...nfig.no_speech_threshold is not None:             no_speech_prob = _get_attr_from_logit_processors(               ...

[View in documentation](generation_whisper.py_docs.md)

### `no_speech_threshold`

Occurrences: 17

Context: ...ogprob_threshold: Optional[float] = None,         no_speech_threshold: Optional[float] = None,         num_segment_fram...

[View in documentation](generation_whisper.py_docs.md)

### `no_speech_token`

Occurrences: 1

Context: ...ector = WhisperNoSpeechDetection(                 no_speech_token=generation_config.no_timestamps_token_id - 1,    ...

[View in documentation](generation_whisper.py_docs.md)

### `no_timestamps_token_id`

Occurrences: 10

Context: ...rn_timestamps and not hasattr(generation_config, "no_timestamps_token_id"):             raise ValueError(                 ...

[View in documentation](generation_whisper.py_docs.md)

### `non_lang_mask`

Occurrences: 3

Context: ...nput_ids, use_cache=False).logits[:, -1]          non_lang_mask = torch.ones_like(logits[0], dtype=torch.bool)   ...

[View in documentation](generation_whisper.py_docs.md)

### `num_beams`

Occurrences: 12

Context: ...parameters to generate(), e.g. `.generate(inputs, num_beams=4, do_sample=True)`.          For an overview of ...

[View in documentation](generation_whisper.py_docs.md)

### `num_frames`

Occurrences: 48

Context: ...te_outputs, alignment_heads, time_precision=0.02, num_frames=None, num_input_ids=None     ):         """      ...

[View in documentation](generation_whisper.py_docs.md)

### `num_initial_tokens`

Occurrences: 2

Context: ...ig.max_target_positions}."             )          num_initial_tokens = min(config.max_target_positions // 2 - 1, decod...

[View in documentation](generation_whisper.py_docs.md)

### `num_input_ids`

Occurrences: 10

Context: ...ment_heads, time_precision=0.02, num_frames=None, num_input_ids=None     ):         """         Calculates token-...

[View in documentation](generation_whisper.py_docs.md)

### `num_paddings`

Occurrences: 4

Context: ...neration_config.pad_token_id:                     num_paddings = (seek_sequence == generation_config.pad_token_i...

[View in documentation](generation_whisper.py_docs.md)

### `num_return_sequences`

Occurrences: 14

Context: ...tch_size,) whereas batch_size is truly batch_size*num_return_sequences                 repeat_time = batch_size if isins...

[View in documentation](generation_whisper.py_docs.md)

### `num_segment_frames`

Occurrences: 19

Context: ...speech_threshold: Optional[float] = None,         num_segment_frames: Optional[int] = None,         attention_mask: Op...

[View in documentation](generation_whisper.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...erator from typing import Optional, Union  import numpy as np import torch import torch.nn.functional as ...

[View in documentation](generation_whisper.py_docs.md)

### `one_tensor`

Occurrences: 2

Context: ...ds = prompt_ids             else:                 one_tensor = torch.ones((cur_bsz, 1), device=device, dtype=t...

[View in documentation](generation_whisper.py_docs.md)

### `ones_like`

Occurrences: 3

Context: ...tamps = torch.cat(                         [torch.ones_like(bos_token_tensor, device=device) * 0.0, token_tim...

[View in documentation](generation_whisper.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...check_decoder_input_ids(kwargs=kwargs)         # `output_attentions` is deprecated - we force eager attention if this...

[View in documentation](generation_whisper.py_docs.md)

### `output_length`

Occurrences: 5

Context: ... generate     token-level timestamps.     """     output_length, input_length = matrix.shape     cost = np.ones((...

[View in documentation](generation_whisper.py_docs.md)

### `output_scores`

Occurrences: 2

Context: ...t_attentions = True             generation_config.output_scores = True          if logprob_threshold is not None:...

[View in documentation](generation_whisper.py_docs.md)

### `p_batch`

Occurrences: 3

Context: ...s") as pbar:         >>>     def monitor_progress(p_batch):         >>>         i = torch.argmax(p_batch[:,...

[View in documentation](generation_whisper.py_docs.md)

### `pad_length`

Occurrences: 3

Context: ...   for i in range(len(current_segments)):         pad_length = max_total_length - len(sequences[i])         pa...

[View in documentation](generation_whisper.py_docs.md)

### `pad_token_id`

Occurrences: 10

Context: ...def _pad_to_max_length(     current_segments,     pad_token_id,     device,     padding_side="right",     paddin...

[View in documentation](generation_whisper.py_docs.md)

### `pad_width`

Occurrences: 5

Context: ...or("`filter_width` should be an odd number")      pad_width = filter_width // 2     if inputs.shape[-1] <= pa...

[View in documentation](generation_whisper.py_docs.md)

### `padded_outputs`

Occurrences: 4

Context: ...            )             return outputs          padded_outputs = _pad_to_max_length(             current_segment...

[View in documentation](generation_whisper.py_docs.md)

### `padding_side`

Occurrences: 7

Context: ...rrent_segments,     pad_token_id,     device,     padding_side="right",     padding="longest",     bos_token_ten...

[View in documentation](generation_whisper.py_docs.md)

### `past_key_values`

Occurrences: 3

Context: ...w in v) for v in values)             elif key == "past_key_values":                 if not is_shortform:           ...

[View in documentation](generation_whisper.py_docs.md)

### `prefix_allowed_tokens_fn`

Occurrences: 7

Context: ...a: Optional[StoppingCriteriaList] = None,         prefix_allowed_tokens_fn: Optional[Callable[[int, torch.Tensor], list[int]...

[View in documentation](generation_whisper.py_docs.md)

### `prev_bsz`

Occurrences: 3

Context: ...eek, max_frames, cur_bsz, batch_idx_map):         prev_bsz = cur_bsz         new_batch_idx_map = []         ...

[View in documentation](generation_whisper.py_docs.md)

### `prev_i`

Occurrences: 14

Context: ...nce in enumerate(seek_sequences):                 prev_i = batch_idx_map[i]                  if should_ski...

[View in documentation](generation_whisper.py_docs.md)

### `prev_ids`

Occurrences: 3

Context: ...condition_type == "all-segments":                 prev_ids = prompt_ids             else:                 on...

[View in documentation](generation_whisper.py_docs.md)

### `prev_idx`

Occurrences: 11

Context: ...   input_stride=input_stride,                     prev_idx=prev_i,                     idx=i,               ...

[View in documentation](generation_whisper.py_docs.md)

### `prev_sot_token_id`

Occurrences: 4

Context: ...pt_condition_type == "first-segment":             prev_sot_token_id = getattr(generation_config, "prev_sot_token_id",...

[View in documentation](generation_whisper.py_docs.md)

### `prev_start_of_text`

Occurrences: 6

Context: ...r_input_ids = init_tokens[batch_idx_map]          prev_start_of_text = getattr(generation_config, "prev_sot_token_id",...

[View in documentation](generation_whisper.py_docs.md)

### `prev_tokens`

Occurrences: 4

Context: ...mentation == "static" else "longest"              prev_tokens = _pad_to_max_length(                 active_segm...

[View in documentation](generation_whisper.py_docs.md)

### `prompt_condition_type`

Occurrences: 18

Context: ...rompt_ids: Optional[torch.Tensor] = None,         prompt_condition_type: Optional[str] = None,  # first-segment, all-segm...

[View in documentation](generation_whisper.py_docs.md)

### `prompt_ids`

Occurrences: 23

Context: ...  is_multilingual: Optional[bool] = None,         prompt_ids: Optional[torch.Tensor] = None,         prompt_co...

[View in documentation](generation_whisper.py_docs.md)

### `repeat_interleave`

Occurrences: 4

Context: ...ap))]             input_features = input_features.repeat_interleave(generation_config.num_return_sequences, dim=0)   ...

[View in documentation](generation_whisper.py_docs.md)

### `repeat_time`

Occurrences: 2

Context: ...y batch_size*num_return_sequences                 repeat_time = batch_size if isinstance(num_frames, int) else ...

[View in documentation](generation_whisper.py_docs.md)

### `replace_or_add`

Occurrences: 2

Context: ... config, num_segment_frames, kwargs):         def replace_or_add(lst: list[int], num: int, itr: Iterator[int]):   ...

[View in documentation](generation_whisper.py_docs.md)

### `rescale_temperature`

Occurrences: 2

Context: ...vg_logprobs(scores, tokens, temperature):         rescale_temperature = temperature if temperature > 0.0 else 1        ...

[View in documentation](generation_whisper.py_docs.md)

### `return_attention_mask`

Occurrences: 4

Context: ...ensors="pt", truncation=False, padding="longest", return_attention_mask=True, sampling_rate=16_000)         >>> inputs = ...

[View in documentation](generation_whisper.py_docs.md)

### `return_dict_in_generate`

Occurrences: 25

Context: ...e,         return_segments: bool = False,         return_dict_in_generate: Optional[bool] = None,         force_unique_gene...

[View in documentation](generation_whisper.py_docs.md)

### `return_segments`

Occurrences: 8

Context: ..._token_timestamps: Optional[bool] = None,         return_segments: bool = False,         return_dict_in_generate: O...

[View in documentation](generation_whisper.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...ngest audio         >>> inputs = processor(audio, return_tensors="pt", truncation=False, padding="longest", return...

[View in documentation](generation_whisper.py_docs.md)

### `return_timestamps`

Occurrences: 33

Context: ... None,         synced_gpus: bool = False,         return_timestamps: Optional[bool] = None,         task: Optional[st...

[View in documentation](generation_whisper.py_docs.md)

### `return_token_timestamps`

Occurrences: 44

Context: ...s_token_tensor=None,     cut_off_length=None,     return_token_timestamps=False,     force_unique_generate_call=False,     ...

[View in documentation](generation_whisper.py_docs.md)

### `sampling_rate`

Occurrences: 2

Context: ...Hz         >>> ds = ds.cast_column("audio", Audio(sampling_rate=16000))         >>> # take first 8 audios and ret...

[View in documentation](generation_whisper.py_docs.md)

### `scores_is_logprobs`

Occurrences: 1

Context: ...         begin_index=begin_index,                 scores_is_logprobs=num_beams > 1,             )             logits_p...

[View in documentation](generation_whisper.py_docs.md)

### `seek_num_frames`

Occurrences: 12

Context: ...recision / input_stride             )             seek_num_frames = (max_frames - seek).clamp(max=num_segment_frame...

[View in documentation](generation_whisper.py_docs.md)

### `seek_outputs`

Occurrences: 47

Context: ...(                 seek_sequences,                 seek_outputs,                 should_skip,                 do_...

[View in documentation](generation_whisper.py_docs.md)

### `seek_outputs_list`

Occurrences: 3

Context: ...nce_list = [None for _ in range(cur_bsz)]         seek_outputs_list = [None for _ in range(cur_bsz)]         needs_fa...

[View in documentation](generation_whisper.py_docs.md)

### `seek_sequence`

Occurrences: 26

Context: ...mp tokens and extract segments             for i, seek_sequence in enumerate(seek_sequences):                 pre...

[View in documentation](generation_whisper.py_docs.md)

### `seek_sequence_list`

Occurrences: 3

Context: ...       # 6.6 Batch generate current chunk         seek_sequence_list = [None for _ in range(cur_bsz)]         seek_out...

[View in documentation](generation_whisper.py_docs.md)

### `seek_sequences`

Occurrences: 8

Context: ...erate with fallback             (                 seek_sequences,                 seek_outputs,                 sh...

[View in documentation](generation_whisper.py_docs.md)

### `segment_input`

Occurrences: 17

Context: ... next 30s segment from input features             segment_input = self._get_input_segment(                 input_...

[View in documentation](generation_whisper.py_docs.md)

### `segment_input_slice`

Occurrences: 6

Context: ...            prev_i = batch_idx_map[i]             segment_input_slice = input_features[i : i + 1, :, seek[prev_i] : see...

[View in documentation](generation_whisper.py_docs.md)

### `segment_offset`

Occurrences: 6

Context: ...              continue                  segments, segment_offset = self._retrieve_segment(                     see...

[View in documentation](generation_whisper.py_docs.md)

### `self_attention_cache`

Occurrences: 3

Context: ...   layer_cache = (                         values.self_attention_cache.layers[layer_idx].keys[batch_idx][None].cpu(),   ...

[View in documentation](generation_whisper.py_docs.md)

### `self_attention_k`

Occurrences: 2

Context: ...n(seek_outputs[0][key])):                         self_attention_k, self_attention_v, cross_attention_k, cross_atten...

[View in documentation](generation_whisper.py_docs.md)

### `self_attention_v`

Occurrences: 2

Context: ...key])):                         self_attention_k, self_attention_v, cross_attention_k, cross_attention_v = (        ...

[View in documentation](generation_whisper.py_docs.md)

### `sequence_length`

Occurrences: 3

Context: ...orch.Tensor` of shape `(batch_size, feature_size, sequence_length)`, *optional*):                 Float values of l...

[View in documentation](generation_whisper.py_docs.md)

### `sequence_tokens`

Occurrences: 3

Context: ...          return values[batch_idx].cpu()          sequence_tokens = seek_outputs["sequences"][:, start_idx:]       ...

[View in documentation](generation_whisper.py_docs.md)

### `sequences_list`

Occurrences: 7

Context: ...h'`")      if force_unique_generate_call:         sequences_list = []         timestamps_list = []         for seg...

[View in documentation](generation_whisper.py_docs.md)

### `sequences_scores`

Occurrences: 3

Context: ...key]))                 )             elif key == "sequences_scores":                 outputs[key] = torch.stack([v[k...

[View in documentation](generation_whisper.py_docs.md)

### `set_begin_index`

Occurrences: 2

Context: ..._processor:                     if hasattr(proc, "set_begin_index"):                         proc.set_begin_index(d...

[View in documentation](generation_whisper.py_docs.md)

### `set_inputs`

Occurrences: 3

Context: ...egment_input, decoder_input_ids, kwargs):         set_inputs = _get_attr_from_logit_processors(logits_processo...

[View in documentation](generation_whisper.py_docs.md)

### `set_model`

Occurrences: 1

Context: ...ssor             )             no_speech_detector.set_model(self)          return logits_processor      @stat...

[View in documentation](generation_whisper.py_docs.md)

### `should_skip`

Occurrences: 8

Context: ...es,                 seek_outputs,                 should_skip,                 do_condition_on_prev_tokens,    ...

[View in documentation](generation_whisper.py_docs.md)

### `single_timestamp_ending`

Occurrences: 4

Context: ...ensor = seek_sequence.ge(timestamp_begin)         single_timestamp_ending = timestamp_tokens[-2:].tolist() == [False, True]...

[View in documentation](generation_whisper.py_docs.md)

### `skip_ending_double_timestamps`

Occurrences: 4

Context: ...=False,     force_unique_generate_call=False,     skip_ending_double_timestamps=False,     timestamp_begin=None, ):     """     s...

[View in documentation](generation_whisper.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...scription = processor.batch_decode(generated_ids, skip_special_tokens=True)         >>> transcription[0]         " Folk...

[View in documentation](generation_whisper.py_docs.md)

### `sliced_tokens`

Occurrences: 4

Context: ...last_slice = i == len(slices) - 1                 sliced_tokens = seek_sequence[last_slice:current_slice]        ...

[View in documentation](generation_whisper.py_docs.md)

### `split_by_batch_index`

Occurrences: 3

Context: ...r_input_ids.shape[-1],             )          def split_by_batch_index(values, key, batch_idx, is_shortform, beam_indice...

[View in documentation](generation_whisper.py_docs.md)

### `start_idx`

Occurrences: 3

Context: ...only if it is the first generated segment         start_idx = decoder_input_ids.shape[-1]          if isinsta...

[View in documentation](generation_whisper.py_docs.md)

### `start_timestamp_pos`

Occurrences: 2

Context: ...equence[last_slice:current_slice]                 start_timestamp_pos = sliced_tokens[0] - timestamp_begin             ...

[View in documentation](generation_whisper.py_docs.md)

### `stopping_criteria`

Occurrences: 8

Context: ...perTimeStampLogitsProcessor, ) from ...generation.stopping_criteria import StoppingCriteriaList from ...modeling_outp...

[View in documentation](generation_whisper.py_docs.md)

### `sub_cache`

Occurrences: 2

Context: ...                 getattr(getattr(sub_output[key], sub_cache).layers[layer_idx], sub_key)                     ...

[View in documentation](generation_whisper.py_docs.md)

### `sub_key`

Occurrences: 2

Context: ...tr(sub_output[key], sub_cache).layers[layer_idx], sub_key)                                     for sub_outp...

[View in documentation](generation_whisper.py_docs.md)

### `sub_output`

Occurrences: 2

Context: ...                                  getattr(getattr(sub_output[key], sub_cache).layers[layer_idx], sub_key)     ...

[View in documentation](generation_whisper.py_docs.md)

### `sum_logprobs`

Occurrences: 2

Context: ...alculation in the original implementation         sum_logprobs = sum(logprobs[i][tokens[i]] for i in range(logpr...

[View in documentation](generation_whisper.py_docs.md)

### `suppress_tokens`

Occurrences: 11

Context: ...      # 6.3 prepare decoder input ids             suppress_tokens = _get_attr_from_logit_processors(               ...

[View in documentation](generation_whisper.py_docs.md)

### `suppress_tokens_processor`

Occurrences: 3

Context: ...n_config.suppress_tokens is not None:             suppress_tokens_processor = SuppressTokensLogitsProcessor(generation_config...

[View in documentation](generation_whisper.py_docs.md)

### `synced_gpus`

Occurrences: 7

Context: ...[[int, torch.Tensor], list[int]]] = None,         synced_gpus: bool = False,         return_timestamps: Optiona...

[View in documentation](generation_whisper.py_docs.md)

### `task_id`

Occurrences: 2

Context: ...o_id[generation_config.task])                     task_id = generation_config.task_to_id[generation_config....

[View in documentation](generation_whisper.py_docs.md)

### `task_to_id`

Occurrences: 7

Context: ...e:             if not hasattr(generation_config, "task_to_id"):                 raise ValueError(             ...

[View in documentation](generation_whisper.py_docs.md)

### `text_indices`

Occurrences: 7

Context: ... - 1     trace[0, :] = 2     trace[:, 0] = 1      text_indices = []     time_indices = []     while i > 0 or j >...

[View in documentation](generation_whisper.py_docs.md)

### `time_indices`

Occurrences: 7

Context: ... 2     trace[:, 0] = 1      text_indices = []     time_indices = []     while i > 0 or j > 0:         text_indic...

[View in documentation](generation_whisper.py_docs.md)

### `time_offset`

Occurrences: 10

Context: ..._idx_map=batch_idx_map,             )             time_offset = (                 seek.to(torch.float32 if devi...

[View in documentation](generation_whisper.py_docs.md)

### `time_precision`

Occurrences: 12

Context: ...         self, generate_outputs, alignment_heads, time_precision=0.02, num_frames=None, num_input_ids=None     ): ...

[View in documentation](generation_whisper.py_docs.md)

### `time_precision_features`

Occurrences: 6

Context: ...ne,         time_precision: float = 0.02,         time_precision_features: float = 0.01,         return_token_timestamps: O...

[View in documentation](generation_whisper.py_docs.md)

### `timestamp_begin`

Occurrences: 20

Context: ...lse,     skip_ending_double_timestamps=False,     timestamp_begin=None, ):     """     skip_ending_double_timestamp...

[View in documentation](generation_whisper.py_docs.md)

### `timestamp_processor`

Occurrences: 3

Context: ...ion_config.return_timestamps is True:             timestamp_processor = WhisperTimeStampLogitsProcessor(generation_conf...

[View in documentation](generation_whisper.py_docs.md)

### `timestamp_segment_indices`

Occurrences: 4

Context: ...amp_tokens[-2:].tolist() == [False, True]         timestamp_segment_indices = torch.where(timestamp_tokens[:-1] & timestamp_t...

[View in documentation](generation_whisper.py_docs.md)

### `timestamp_tokens`

Occurrences: 5

Context: ...enever Whisper predicts a timestamp token         timestamp_tokens: torch.Tensor = seek_sequence.ge(timestamp_begin)...

[View in documentation](generation_whisper.py_docs.md)

### `timestamps_list`

Occurrences: 3

Context: ...enerate_call:         sequences_list = []         timestamps_list = []         for segments in current_segments:   ...

[View in documentation](generation_whisper.py_docs.md)

### `to_bytes`

Occurrences: 1

Context: ..._size) / 8) + 1         token_bytes = b"".join([t.to_bytes(length, "little") for t in tokens.tolist()])     ...

[View in documentation](generation_whisper.py_docs.md)

### `token_bytes`

Occurrences: 3

Context: ...ngth = int(math.log2(vocab_size) / 8) + 1         token_bytes = b"".join([t.to_bytes(length, "little") for t in...

[View in documentation](generation_whisper.py_docs.md)

### `token_timestamps`

Occurrences: 26

Context: ...s:                 timestamps_list.append(result["token_timestamps"])          sequences = torch.stack(sequences_lis...

[View in documentation](generation_whisper.py_docs.md)

### `token_timestamps_list`

Occurrences: 9

Context: ..."     max_total_length = 0     sequences = []     token_timestamps_list = []      if padding_side not in ["right", "left"...

[View in documentation](generation_whisper.py_docs.md)

### `tokenization_whisper`

Occurrences: 1

Context: ...aseModelOutput from ...utils import logging from .tokenization_whisper import TASK_IDS, TO_LANGUAGE_CODE   logger = logg...

[View in documentation](generation_whisper.py_docs.md)

### `torch`

Occurrences: 110

Context: ...import Optional, Union  import numpy as np import torch import torch.nn.functional as F from torch import...

[View in documentation](generation_whisper.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...al, Union  import numpy as np import torch import torch.nn.functional as F from torch import nn  from transformers.cach...

[View in documentation](generation_whisper.py_docs.md)

### `total_input_frames`

Occurrences: 8

Context: ...f.config.max_source_positions         batch_size, total_input_frames = self._retrieve_total_input_frames(             ...

[View in documentation](generation_whisper.py_docs.md)

### `tqdm`

Occurrences: 3

Context: ...transcription:         ```python         >>> from tqdm import tqdm          >>> # prepare inputs like ab...

[View in documentation](generation_whisper.py_docs.md)

### `transformers`

Occurrences: 13

Context: ...rch.nn.functional as F from torch import nn  from transformers.cache_utils import EncoderDecoderCache  from ...g...

[View in documentation](generation_whisper.py_docs.md)

### `transformers.cache_utils`

Occurrences: 1

Context: ...rch.nn.functional as F from torch import nn  from transformers.cache_utils import EncoderDecoderCache  from ...generation im...

[View in documentation](generation_whisper.py_docs.md)

### `typing`

Occurrences: 1

Context: ...om collections.abc import Callable, Iterator from typing import Optional, Union  import numpy as np import...

[View in documentation](generation_whisper.py_docs.md)

### `unrolled_beam_indices`

Occurrences: 7

Context: ...ndices[:, 0:1])                 )                 unrolled_beam_indices = torch.cat([beam_indices_first_step_unrolled, be...

[View in documentation](generation_whisper.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...lf(**inputs, decoder_input_ids=decoder_input_ids, use_cache=False).logits[:, -1]          non_lang_mask = tor...

[View in documentation](generation_whisper.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...eneration_config,                     self.config.vocab_size,                     temperature,                ...

[View in documentation](generation_whisper.py_docs.md)

### `warning_once`

Occurrences: 5

Context: ...onfig.return_dict_in_generate:             logger.warning_once(                 "You have passed `return_dict_in...

[View in documentation](generation_whisper.py_docs.md)

### `warning_prefix`

Occurrences: 5

Context: ...shold,         total_input_frames,     ):         warning_prefix = (             f"Audio input consists of only {t...

[View in documentation](generation_whisper.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...under the License. import copy import math import warnings import zlib from collections.abc import Callable,...

[View in documentation](generation_whisper.py_docs.md)

### `weight_length`

Occurrences: 6

Context: ... weights = weights.permute([1, 0, 2, 3])          weight_length = None          if "beam_indices" in generate_out...

[View in documentation](generation_whisper.py_docs.md)

### `zlib`

Occurrences: 4

Context: ...e. import copy import math import warnings import zlib from collections.abc import Callable, Iterator fr...

[View in documentation](generation_whisper.py_docs.md)

