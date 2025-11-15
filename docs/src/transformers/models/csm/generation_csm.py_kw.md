# Keywords: generation_csm.py

**File**: `src/transformers/models/csm/generation_csm.py`
**Keywords extracted**: 140

---

## Keyword Index

### `AutoProcessor`

Occurrences: 1

Context: ...s_available() else "cpu"          >>> processor = AutoProcessor.from_pretrained(model_id)          >>> ds = load_...

[View in documentation](generation_csm.py_docs.md)

### `BaseStreamer`

Occurrences: 4

Context: ...CHECKING:     from ...generation.streamers import BaseStreamer   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](generation_csm.py_docs.md)

### `CsmForConditionalGeneration`

Occurrences: 3

Context: ...enerateDecoderOnlyOutput):     """     Outputs of CsmForConditionalGeneration.generate.      Args:         sequences (`torch.Lo...

[View in documentation](generation_csm.py_docs.md)

### `CsmGenerateOutput`

Occurrences: 4

Context: ...= logging.get_logger(__name__)   @dataclass class CsmGenerateOutput(GenerateDecoderOnlyOutput):     """     Outputs o...

[View in documentation](generation_csm.py_docs.md)

### `CsmGenerationMixin`

Occurrences: 1

Context: ...udio: Optional[list[torch.Tensor]] = None   class CsmGenerationMixin(GenerationMixin):     def _get_stopping_criteria(...

[View in documentation](generation_csm.py_docs.md)

### `CsmProcessor`

Occurrences: 1

Context: ...   ```python         >>> from transformers import CsmProcessor, CsmForConditionalGeneration         >>> from dat...

[View in documentation](generation_csm.py_docs.md)

### `DeepSpeed`

Occurrences: 1

Context: ... to `True` if using `FullyShardedDataParallel` or DeepSpeed ZeRO Stage 3 with multiple GPUs to avoid         ...

[View in documentation](generation_csm.py_docs.md)

### `FloatTensor`

Occurrences: 11

Context: ... the `eos_token_id`.         scores (`tuple(torch.FloatTensor)` *optional*, returned when `output_scores=True`)...

[View in documentation](generation_csm.py_docs.md)

### `FullyShardedDataParallel`

Occurrences: 1

Context: ...g will be set                 to `True` if using `FullyShardedDataParallel` or DeepSpeed ZeRO Stage 3 with multiple GPUs to ...

[View in documentation](generation_csm.py_docs.md)

### `GenerateDecoderOnlyOutput`

Occurrences: 3

Context: ...t torch.nn as nn  from ...generation import (     GenerateDecoderOnlyOutput,     GenerationConfig,     GenerationMixin,     G...

[View in documentation](generation_csm.py_docs.md)

### `GenerateNonBeamOutput`

Occurrences: 3

Context: ...ppingCriteriaList from ...generation.utils import GenerateNonBeamOutput from ...utils import logging   if TYPE_CHECKING: ...

[View in documentation](generation_csm.py_docs.md)

### `GenerationConfig`

Occurrences: 7

Context: ...ation import (     GenerateDecoderOnlyOutput,     GenerationConfig,     GenerationMixin,     GenerationMode, ) from ...

[View in documentation](generation_csm.py_docs.md)

### `GenerationMixin`

Occurrences: 5

Context: ...erateDecoderOnlyOutput,     GenerationConfig,     GenerationMixin,     GenerationMode, ) from ...generation.logits_...

[View in documentation](generation_csm.py_docs.md)

### `GenerationMode`

Occurrences: 3

Context: ...t,     GenerationConfig,     GenerationMixin,     GenerationMode, ) from ...generation.logits_process import Logit...

[View in documentation](generation_csm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](generation_csm.py_docs.md)

### `LogitsProcessorList`

Occurrences: 4

Context: ...nMode, ) from ...generation.logits_process import LogitsProcessorList from ...generation.stopping_criteria import MaxLe...

[View in documentation](generation_csm.py_docs.md)

### `LongTensor`

Occurrences: 6

Context: ...on.generate.      Args:         sequences (`torch.LongTensor` of shape `(batch_size, sequence_length)`):      ...

[View in documentation](generation_csm.py_docs.md)

### `MaxLengthCriteria`

Occurrences: 4

Context: ...rList from ...generation.stopping_criteria import MaxLengthCriteria, StoppingCriteriaList from ...generation.utils im...

[View in documentation](generation_csm.py_docs.md)

### `SoftMax`

Occurrences: 2

Context: ...ing head (scores for each vocabulary token before SoftMax)             at each generation step. Tuple of `t...

[View in documentation](generation_csm.py_docs.md)

### `StoppingCriteriaList`

Occurrences: 6

Context: ...ation.stopping_criteria import MaxLengthCriteria, StoppingCriteriaList from ...generation.utils import GenerateNonBeamOu...

[View in documentation](generation_csm.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...m dataclasses import dataclass from typing import TYPE_CHECKING, Any, Optional, Union  import torch import torch....

[View in documentation](generation_csm.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...self.config.num_codebooks - 1}:             raise ValueError(                 f"depth_decoder_generation_confi...

[View in documentation](generation_csm.py_docs.md)

### `_get_stopping_criteria`

Occurrences: 2

Context: ...lass CsmGenerationMixin(GenerationMixin):     def _get_stopping_criteria(         self,         *args,         **kwargs,  ...

[View in documentation](generation_csm.py_docs.md)

### `_prepare_generation_config`

Occurrences: 3

Context: ...(criterion)         return kept_criteria      def _prepare_generation_config(         self, generation_config: Optional[Genera...

[View in documentation](generation_csm.py_docs.md)

### `_sample`

Occurrences: 2

Context: ...  return generation_config, model_kwargs      def _sample(         self,         input_ids: torch.LongTenso...

[View in documentation](generation_csm.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...ds[4]["text"]}]})          >>> inputs = processor.apply_chat_template(         ...     conversation,         ...     to...

[View in documentation](generation_csm.py_docs.md)

### `arguments`

Occurrences: 4

Context: ...mplement the default logits processors built from arguments and                 generation config. If a logit...

[View in documentation](generation_csm.py_docs.md)

### `assistant_model`

Occurrences: 2

Context: ...ion_mode          def patched_get_generation_mode(assistant_model=None):             generation_mode = original_get...

[View in documentation](generation_csm.py_docs.md)

### `audio_codes_batch`

Occurrences: 6

Context: ...codec model works as intended                 for audio_codes_batch in generated_audio_codes:                     eos...

[View in documentation](generation_csm.py_docs.md)

### `audio_values`

Occurrences: 1

Context: ...                 audio.append(codec_decode_output.audio_values[0, 0])                 # ========================...

[View in documentation](generation_csm.py_docs.md)

### `backbone_last_hidden_state`

Occurrences: 4

Context: ...holder in position 0 that will be replaced by the backbone_last_hidden_state             depth_decoder_input_ids = nn.function...

[View in documentation](generation_csm.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...         sequences (`torch.LongTensor` of shape `(batch_size, sequence_length)`):             The generated se...

[View in documentation](generation_csm.py_docs.md)

### `cast_column`

Occurrences: 1

Context: ...> # ensure the audio is 24kHz         >>> ds = ds.cast_column("audio", Audio(sampling_rate=24000))          >>>...

[View in documentation](generation_csm.py_docs.md)

### `class`

Occurrences: 2

Context: ...ogger = logging.get_logger(__name__)   @dataclass class CsmGenerateOutput(GenerateDecoderOnlyOutput):    ...

[View in documentation](generation_csm.py_docs.md)

### `codebook_eos_token_id`

Occurrences: 3

Context: ...op when all the generated codebook tokens are the codebook_eos_token_id         """         # init values         # *****...

[View in documentation](generation_csm.py_docs.md)

### `codebook_ids`

Occurrences: 4

Context: ...st_hidden_state.clone()             )             codebook_ids = (                 depth_decoder_outputs        ...

[View in documentation](generation_csm.py_docs.md)

### `codebook_pad_token_id`

Occurrences: 1

Context: ...**************         pad_token_id = self.config.codebook_pad_token_id         has_eos_stopping_criteria = generation_co...

[View in documentation](generation_csm.py_docs.md)

### `codec_decode_output`

Occurrences: 2

Context: ...udio_codes_batch[:cutoff_idx]                     codec_decode_output = self.codec_model.decode(audio_codes_batch.trans...

[View in documentation](generation_csm.py_docs.md)

### `codec_model`

Occurrences: 1

Context: ...x]                     codec_decode_output = self.codec_model.decode(audio_codes_batch.transpose(0, 1).unsqueez...

[View in documentation](generation_csm.py_docs.md)

### `compile_config`

Occurrences: 1

Context: ...         self.get_compiled_call(generation_config.compile_config)             if self._valid_auto_compile_criteria...

[View in documentation](generation_csm.py_docs.md)

### `cur_len`

Occurrences: 4

Context: ...equences are already finished         batch_size, cur_len = input_ids.shape[:2]         this_peer_finished ...

[View in documentation](generation_csm.py_docs.md)

### `cutoff_idx`

Occurrences: 3

Context: ...if eos_idxs.numel() != 0:                         cutoff_idx = eos_idxs.min()                     else:       ...

[View in documentation](generation_csm.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions under the License.  from dataclasses import dataclass from typing import TYPE_CHECKING, Any, Optional, ...

[View in documentation](generation_csm.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from dataclasses import dataclass from typing import TYPE_CHECKING...

[View in documentation](generation_csm.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...sor, CsmForConditionalGeneration         >>> from datasets import load_dataset, Audio          >>> model_id ...

[View in documentation](generation_csm.py_docs.md)

### `decoder_attentions`

Occurrences: 3

Context: ..._in_generate and output_logits) else None         decoder_attentions = () if (return_dict_in_generate and output_atten...

[View in documentation](generation_csm.py_docs.md)

### `decoder_hidden_states`

Occurrences: 3

Context: ...generate and output_attentions) else None         decoder_hidden_states = () if (return_dict_in_generate and output_hidde...

[View in documentation](generation_csm.py_docs.md)

### `depth_decoder`

Occurrences: 8

Context: ...e_model_defaults, **kwargs         )         self.depth_decoder.generation_config.update(**depth_decoder_kwargs) ...

[View in documentation](generation_csm.py_docs.md)

### `depth_decoder_`

Occurrences: 5

Context: ...ion config is initialized and that passed args as depth_decoder_* are properly handled.         """         # extr...

[View in documentation](generation_csm.py_docs.md)

### `depth_decoder_generation_config`

Occurrences: 2

Context: ...:             raise ValueError(                 f"depth_decoder_generation_config's min_new_tokens ({depth_decoder_min_new_tokens})...

[View in documentation](generation_csm.py_docs.md)

### `depth_decoder_input_ids`

Occurrences: 2

Context: ...ced by the backbone_last_hidden_state             depth_decoder_input_ids = nn.functional.pad(first_codebook_ids, (1, 0), v...

[View in documentation](generation_csm.py_docs.md)

### `depth_decoder_kwargs`

Occurrences: 2

Context: ...args and remove them from the main kwargs         depth_decoder_kwargs = {             k[len("depth_decoder_") :]: v for...

[View in documentation](generation_csm.py_docs.md)

### `depth_decoder_max_new_tokens`

Occurrences: 4

Context: ...  self.config.num_codebooks - 1         )         depth_decoder_max_new_tokens = getattr(self.depth_decoder.generation_config, "...

[View in documentation](generation_csm.py_docs.md)

### `depth_decoder_min_new_tokens`

Occurrences: 4

Context: ... depth decoder generation config is valid         depth_decoder_min_new_tokens = getattr(self.depth_decoder.generation_config, "...

[View in documentation](generation_csm.py_docs.md)

### `depth_decoder_outputs`

Occurrences: 5

Context: ... outputs.hidden_states[-1][:, -1, :]              depth_decoder_outputs = self.depth_decoder.generate(                 in...

[View in documentation](generation_csm.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...orConditionalGeneration.from_pretrained(model_id, device_map=torch_device)         >>> audio = model.generate(...

[View in documentation](generation_csm.py_docs.md)

### `do_sample`

Occurrences: 4

Context: ...generation_config.return_dict_in_generate         do_sample = generation_config.do_sample          # init att...

[View in documentation](generation_csm.py_docs.md)

### `eos_idxs`

Occurrences: 3

Context: ...tch in generated_audio_codes:                     eos_idxs = (audio_codes_batch == self.config.codebook_eos_...

[View in documentation](generation_csm.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...        if all batches finished early due to the `eos_token_id`.         scores (`tuple(torch.FloatTensor)` *opt...

[View in documentation](generation_csm.py_docs.md)

### `first_codebook_ids`

Occurrences: 2

Context: ...            # infer the depth decoder             first_codebook_ids = next_tokens[:, None]             # adds place h...

[View in documentation](generation_csm.py_docs.md)

### `from`

Occurrences: 16

Context: ...permissions and # limitations under the License.  from dataclasses import dataclass from typing import T...

[View in documentation](generation_csm.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...else "cpu"          >>> processor = AutoProcessor.from_pretrained(model_id)          >>> ds = load_dataset("hf-inte...

[View in documentation](generation_csm.py_docs.md)

### `generate`

Occurrences: 13

Context: ...   """     Outputs of CsmForConditionalGeneration.generate.      Args:         sequences (`torch.LongTensor`...

[View in documentation](generation_csm.py_docs.md)

### `generate_output`

Occurrences: 6

Context: ...io, "output.wav")         ```         """         generate_output = super().generate(             input_ids=input_i...

[View in documentation](generation_csm.py_docs.md)

### `generate_returned_dict`

Occurrences: 3

Context: ...treamer,             **kwargs,         )          generate_returned_dict = not isinstance(generate_output, torch.Tensor)  ...

[View in documentation](generation_csm.py_docs.md)

### `generated_audio_codes`

Occurrences: 2

Context: ...audio = None         if output_audio:             generated_audio_codes = generate_output.sequences if generate_returned_...

[View in documentation](generation_csm.py_docs.md)

### `generated_length`

Occurrences: 2

Context: ...ch.FloatTensor` of shape `(batch_size, num_heads, generated_length, sequence_length)`.         hidden_states (`tuple...

[View in documentation](generation_csm.py_docs.md)

### `generation_config`

Occurrences: 33

Context: ...    def _prepare_generation_config(         self, generation_config: Optional[GenerationConfig], use_model_defaults: ...

[View in documentation](generation_csm.py_docs.md)

### `generation_mode`

Occurrences: 4

Context: ...eneration_mode(assistant_model=None):             generation_mode = original_get_generation_mode(assistant_model)  ...

[View in documentation](generation_csm.py_docs.md)

### `get_compiled_call`

Occurrences: 1

Context: ...=====          model_forward = (             self.get_compiled_call(generation_config.compile_config)             if ...

[View in documentation](generation_csm.py_docs.md)

### `get_generation_mode`

Occurrences: 3

Context: ...ecoder_max_new_tokens          # Monkey patch the get_generation_mode method to support CSM model         original_get_...

[View in documentation](generation_csm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ....streamers import BaseStreamer   logger = logging.get_logger(__name__)   @dataclass class CsmGenerateOutput(Ge...

[View in documentation](generation_csm.py_docs.md)

### `has_eos_stopping_criteria`

Occurrences: 2

Context: ...en_id = self.config.codebook_pad_token_id         has_eos_stopping_criteria = generation_config._eos_token_tensor is not None...

[View in documentation](generation_csm.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...tTensor` of shape `(batch_size, generated_length, hidden_size)`.         past_key_values (`Cache`, *optional*, ...

[View in documentation](generation_csm.py_docs.md)

### `hidden_states`

Occurrences: 5

Context: ...ads, generated_length, sequence_length)`.         hidden_states (`tuple(tuple(torch.FloatTensor))`, *optional*, r...

[View in documentation](generation_csm.py_docs.md)

### `input_ids`

Occurrences: 27

Context: ...el_kwargs      def _sample(         self,         input_ids: torch.LongTensor,         logits_processor: Logi...

[View in documentation](generation_csm.py_docs.md)

### `input_values`

Occurrences: 4

Context: ...input_ids: Optional[torch.Tensor] = None,         input_values: Optional[torch.Tensor] = None,         input_val...

[View in documentation](generation_csm.py_docs.md)

### `input_values_cutoffs`

Occurrences: 5

Context: ...ut_values: Optional[torch.Tensor] = None,         input_values_cutoffs: Optional[torch.Tensor] = None,         generatio...

[View in documentation](generation_csm.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...     if input_ids.ndim == 2 and model_kwargs.get("inputs_embeds") is None:             # in the case where the pa...

[View in documentation](generation_csm.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ....         </Tip>          Parameters:             inputs_ids (`torch.Tensor` of shape (batch_size, seq_length)...

[View in documentation](generation_csm.py_docs.md)

### `is_available`

Occurrences: 1

Context: ..."         >>> torch_device = "cuda" if torch.cuda.is_available() else "cpu"          >>> processor = AutoProcess...

[View in documentation](generation_csm.py_docs.md)

### `is_prefill`

Occurrences: 3

Context: ...            else self.__call__         )          is_prefill = True         while self._has_unfinished_sequenc...

[View in documentation](generation_csm.py_docs.md)

### `kept_criteria`

Occurrences: 3

Context: ...._get_stopping_criteria(*args, **kwargs)          kept_criteria = StoppingCriteriaList()         for criterion in...

[View in documentation](generation_csm.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...tionalGeneration         >>> from datasets import load_dataset, Audio          >>> model_id = "sesame/csm-1b"   ...

[View in documentation](generation_csm.py_docs.md)

### `logging`

Occurrences: 2

Context: ...import GenerateNonBeamOutput from ...utils import logging   if TYPE_CHECKING:     from ...generation.stream...

[View in documentation](generation_csm.py_docs.md)

### `logits_process`

Occurrences: 1

Context: ...onMixin,     GenerationMode, ) from ...generation.logits_process import LogitsProcessorList from ...generation.sto...

[View in documentation](generation_csm.py_docs.md)

### `logits_processor`

Occurrences: 6

Context: ...elf,         input_ids: torch.LongTensor,         logits_processor: LogitsProcessorList,         stopping_criteria: ...

[View in documentation](generation_csm.py_docs.md)

### `max_concatenated_audio_length`

Occurrences: 1

Context: ...s (`torch.Tensor` of shape (batch_size, channels, max_concatenated_audio_length), *optional*):                 The batched audio ...

[View in documentation](generation_csm.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...d dimension (sequence_length) is either equal to `max_length` or shorter             if all batches finished e...

[View in documentation](generation_csm.py_docs.md)

### `max_new_tokens`

Occurrences: 5

Context: ...on step. Tuple of `torch.FloatTensor` with up to `max_new_tokens` elements (one element for             each gener...

[View in documentation](generation_csm.py_docs.md)

### `max_num_audio`

Occurrences: 1

Context: ...ues_cutoffs (`torch.Tensor` of shape (batch_size, max_num_audio), *optional*):                 Specify the end po...

[View in documentation](generation_csm.py_docs.md)

### `min_new_tokens`

Occurrences: 3

Context: ... = getattr(self.depth_decoder.generation_config, "min_new_tokens") or (             self.config.num_codebooks - 1 ...

[View in documentation](generation_csm.py_docs.md)

### `model_forward`

Occurrences: 2

Context: ...========================================          model_forward = (             self.get_compiled_call(generation...

[View in documentation](generation_csm.py_docs.md)

### `model_id`

Occurrences: 3

Context: ... datasets import load_dataset, Audio          >>> model_id = "sesame/csm-1b"         >>> torch_device = "cud...

[View in documentation](generation_csm.py_docs.md)

### `model_inputs`

Occurrences: 5

Context: ...):             # prepare model inputs             model_inputs = self.prepare_inputs_for_generation(input_ids, *...

[View in documentation](generation_csm.py_docs.md)

### `model_kwargs`

Occurrences: 11

Context: ... the generation config         generation_config, model_kwargs = super()._prepare_generation_config(            ...

[View in documentation](generation_csm.py_docs.md)

### `next_token_logits`

Occurrences: 5

Context: ... # (the clone itself is always small)             next_token_logits = outputs.logits[:, -1, :].clone().float()       ...

[View in documentation](generation_csm.py_docs.md)

### `next_token_scores`

Occurrences: 4

Context: ...           # pre-process distribution             next_token_scores = logits_processor(input_ids, next_token_logits) ...

[View in documentation](generation_csm.py_docs.md)

### `next_tokens`

Occurrences: 9

Context: ...ncompatible ops']", find solution                 next_tokens = torch.multinomial(probs, num_samples=1).squeeze...

[View in documentation](generation_csm.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...del             audio = []             with torch.no_grad():                 # ============================...

[View in documentation](generation_csm.py_docs.md)

### `num_codebooks`

Occurrences: 5

Context: ...g, "min_new_tokens") or (             self.config.num_codebooks - 1         )         depth_decoder_max_new_token...

[View in documentation](generation_csm.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...       `torch.FloatTensor` of shape `(batch_size, num_heads, generated_length, sequence_length)`.         hid...

[View in documentation](generation_csm.py_docs.md)

### `num_samples`

Occurrences: 1

Context: ...           next_tokens = torch.multinomial(probs, num_samples=1).squeeze(1)             else:                 n...

[View in documentation](generation_csm.py_docs.md)

### `original_get_generation_mode`

Occurrences: 2

Context: ...neration_mode method to support CSM model         original_get_generation_mode = generation_config.get_generation_mode          ...

[View in documentation](generation_csm.py_docs.md)

### `output_attentions`

Occurrences: 8

Context: ...(torch.FloatTensor))`, *optional*, returned when `output_attentions=True`):             Tuple (one element for each g...

[View in documentation](generation_csm.py_docs.md)

### `output_audio`

Occurrences: 6

Context: ...treamer: Optional["BaseStreamer"] = None,         output_audio: Optional[bool] = False,         **kwargs,     ) ...

[View in documentation](generation_csm.py_docs.md)

### `output_hidden_states`

Occurrences: 6

Context: ...(torch.FloatTensor))`, *optional*, returned when `output_hidden_states=True`):             Tuple (one element for each g...

[View in documentation](generation_csm.py_docs.md)

### `output_logits`

Occurrences: 5

Context: ...le(torch.FloatTensor)` *optional*, returned when `output_logits=True`):             Unprocessed prediction scores...

[View in documentation](generation_csm.py_docs.md)

### `output_scores`

Occurrences: 6

Context: ...le(torch.FloatTensor)` *optional*, returned when `output_scores=True`):             Processed prediction scores o...

[View in documentation](generation_csm.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...************ Csm specific ***************         pad_token_id = self.config.codebook_pad_token_id         has_e...

[View in documentation](generation_csm.py_docs.md)

### `past_key_values`

Occurrences: 3

Context: ...ch_size, generated_length, hidden_size)`.         past_key_values (`Cache`, *optional*, returned when `use_cache=Tr...

[View in documentation](generation_csm.py_docs.md)

### `patched_get_generation_mode`

Occurrences: 2

Context: ...eneration_config.get_generation_mode          def patched_get_generation_mode(assistant_model=None):             generation_mod...

[View in documentation](generation_csm.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...pare model inputs             model_inputs = self.prepare_inputs_for_generation(input_ids, **model_kwargs)              # prepare...

[View in documentation](generation_csm.py_docs.md)

### `raw_logits`

Occurrences: 3

Context: ..._in_generate and output_scores) else None         raw_logits = () if (return_dict_in_generate and output_logit...

[View in documentation](generation_csm.py_docs.md)

### `return_dict`

Occurrences: 3

Context: ...l:                 outputs = self(**model_inputs, return_dict=True)                 is_prefill = False         ...

[View in documentation](generation_csm.py_docs.md)

### `return_dict_in_generate`

Occurrences: 14

Context: ...        elif self.depth_decoder.generation_config.return_dict_in_generate:             logger.warning(                 "dep...

[View in documentation](generation_csm.py_docs.md)

### `sampling_rate`

Occurrences: 1

Context: ...Hz         >>> ds = ds.cast_column("audio", Audio(sampling_rate=24000))          >>> conversation = []         >>...

[View in documentation](generation_csm.py_docs.md)

### `save_audio`

Occurrences: 1

Context: ...*inputs, output_audio=True)         >>> processor.save_audio(audio, "output.wav")         ```         """     ...

[View in documentation](generation_csm.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ... inputs_ids (`torch.Tensor` of shape (batch_size, seq_length), *optional*):                 The sequence used ...

[View in documentation](generation_csm.py_docs.md)

### `sequence_length`

Occurrences: 3

Context: ...uences (`torch.LongTensor` of shape `(batch_size, sequence_length)`):             The generated sequences. The seco...

[View in documentation](generation_csm.py_docs.md)

### `speaker_id`

Occurrences: 4

Context: ... corresponding audio         >>> for text, audio, speaker_id in zip(ds[:4]["text"], ds[:4]["audio"], ds[:4]["s...

[View in documentation](generation_csm.py_docs.md)

### `stopping_criteria`

Occurrences: 8

Context: ...ess import LogitsProcessorList from ...generation.stopping_criteria import MaxLengthCriteria, StoppingCriteriaList fr...

[View in documentation](generation_csm.py_docs.md)

### `synced_gpus`

Occurrences: 8

Context: ...     generation_config: GenerationConfig,         synced_gpus: bool = False,         streamer: Optional["BaseSt...

[View in documentation](generation_csm.py_docs.md)

### `this_peer_finished`

Occurrences: 4

Context: ...batch_size, cur_len = input_ids.shape[:2]         this_peer_finished = False         unfinished_sequences = torch.ones...

[View in documentation](generation_csm.py_docs.md)

### `token_ids`

Occurrences: 1

Context: ... are passed                 through `streamer.put(token_ids)` and the streamer is responsible for any further...

[View in documentation](generation_csm.py_docs.md)

### `torch`

Occurrences: 35

Context: ...mport TYPE_CHECKING, Any, Optional, Union  import torch import torch.nn as nn  from ...generation import ...

[View in documentation](generation_csm.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...ECKING, Any, Optional, Union  import torch import torch.nn as nn  from ...generation import (     GenerateDe...

[View in documentation](generation_csm.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...       >>> model_id = "sesame/csm-1b"         >>> torch_device = "cuda" if torch.cuda.is_available() else "cpu" ...

[View in documentation](generation_csm.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...     Example:          ```python         >>> from transformers import CsmProcessor, CsmForConditionalGeneration ...

[View in documentation](generation_csm.py_docs.md)

### `typing`

Occurrences: 1

Context: ... License.  from dataclasses import dataclass from typing import TYPE_CHECKING, Any, Optional, Union  impor...

[View in documentation](generation_csm.py_docs.md)

### `unfinished_sequences`

Occurrences: 8

Context: ...pe[:2]         this_peer_finished = False         unfinished_sequences = torch.ones(batch_size, dtype=torch.long, device...

[View in documentation](generation_csm.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True`):             Returns the model cache, used...

[View in documentation](generation_csm.py_docs.md)

### `use_model_defaults`

Occurrences: 2

Context: ...f, generation_config: Optional[GenerationConfig], use_model_defaults: Optional[bool] = None, **kwargs: Any     ) -> tu...

[View in documentation](generation_csm.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...), with each tensor of shape `(batch_size, config.vocab_size)`.         logits (`tuple(torch.FloatTensor)` *op...

[View in documentation](generation_csm.py_docs.md)

