# Keywords: generation_dia.py

**File**: `src/transformers/models/dia/generation_dia.py`
**Keywords extracted**: 127

---

## Keyword Index

### `BaseStreamer`

Occurrences: 3

Context: ...gCriteriaList from ...generation.streamers import BaseStreamer from ...generation.utils import GenerateOutput, G...

[View in documentation](generation_dia.py_docs.md)

### `Callable`

Occurrences: 4

Context: ...s under the License.  from collections.abc import Callable from typing import Any, Optional, Union  import t...

[View in documentation](generation_dia.py_docs.md)

### `DiaClassifierFreeGuidanceLogitsProcessor`

Occurrences: 2

Context: ...t  from ...generation.logits_process import (     DiaClassifierFreeGuidanceLogitsProcessor,     DiaEOSChannelFilterLogitsProcessor,     DiaE...

[View in documentation](generation_dia.py_docs.md)

### `DiaGenerationMixin`

Occurrences: 1

Context: ...g   logger = logging.get_logger(__name__)   class DiaGenerationMixin(GenerationMixin):     # Indicates CFG which needs...

[View in documentation](generation_dia.py_docs.md)

### `DiaProcessor`

Occurrences: 1

Context: ...                f" This can be achieved via the [`DiaProcessor`] but now defaulting to non-delayed generation." ...

[View in documentation](generation_dia.py_docs.md)

### `GenerateOutput`

Occurrences: 2

Context: ...port BaseStreamer from ...generation.utils import GenerateOutput, GenerationConfig, GenerationMixin, GenerationMod...

[View in documentation](generation_dia.py_docs.md)

### `GenerationConfig`

Occurrences: 6

Context: ...r from ...generation.utils import GenerateOutput, GenerationConfig, GenerationMixin, GenerationMode from ...integrat...

[View in documentation](generation_dia.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...on.utils import GenerateOutput, GenerationConfig, GenerationMixin, GenerationMode from ...integrations.deepspeed im...

[View in documentation](generation_dia.py_docs.md)

### `GenerationMode`

Occurrences: 3

Context: ...enerateOutput, GenerationConfig, GenerationMixin, GenerationMode from ...integrations.deepspeed import is_deepspee...

[View in documentation](generation_dia.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The Nari Labs and HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](generation_dia.py_docs.md)

### `LogitsProcessorList`

Occurrences: 7

Context: ...essor,     DiaEOSDelayPatternLogitsProcessor,     LogitsProcessorList,     TemperatureLogitsWarper, ) from ...generatio...

[View in documentation](generation_dia.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ...= None,         encoder_input_ids: Optional[torch.LongTensor] = None,         prefix_allowed_tokens_fn: Option...

[View in documentation](generation_dia.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ...fsdp_managed_module from ...modeling_utils import PreTrainedModel from ...utils import logging   logger = logging.g...

[View in documentation](generation_dia.py_docs.md)

### `StoppingCriteriaList`

Occurrences: 4

Context: ...er, ) from ...generation.stopping_criteria import StoppingCriteriaList from ...generation.streamers import BaseStreamer ...

[View in documentation](generation_dia.py_docs.md)

### `TemperatureLogitsWarper`

Occurrences: 2

Context: ...ternLogitsProcessor,     LogitsProcessorList,     TemperatureLogitsWarper, ) from ...generation.stopping_criteria import St...

[View in documentation](generation_dia.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ... GenerationMode.GREEDY_SEARCH):             raise ValueError(                 "Got incompatible mode for gener...

[View in documentation](generation_dia.py_docs.md)

### `_get_logits_processor`

Occurrences: 3

Context: ... handled by repeats     _uses_cfg = None      def _get_logits_processor(         self,         generation_config: Generat...

[View in documentation](generation_dia.py_docs.md)

### `_main_generate_loop`

Occurrences: 2

Context: ...t, valid_mask)          return input_ids      def _main_generate_loop(         self,         inputs: Optional[torch.Ten...

[View in documentation](generation_dia.py_docs.md)

### `_prepare_decoder_input_ids_for_generation`

Occurrences: 2

Context: ... return inputs, input_name, model_kwargs      def _prepare_decoder_input_ids_for_generation(         self,         batch_size: int,         m...

[View in documentation](generation_dia.py_docs.md)

### `_prepare_generation_config`

Occurrences: 3

Context: ...rature          return merged_processors      def _prepare_generation_config(         self, generation_config: Optional[Genera...

[View in documentation](generation_dia.py_docs.md)

### `_prepare_model_inputs`

Occurrences: 3

Context: ...  return generation_config, model_kwargs      def _prepare_model_inputs(         self,         inputs: Optional[torch.Ten...

[View in documentation](generation_dia.py_docs.md)

### `apply_delay_mask`

Occurrences: 3

Context: ...         model_inputs["decoder_input_ids"] = self.apply_delay_mask(             input_ids, self.config.pad_token_id,...

[View in documentation](generation_dia.py_docs.md)

### `assistant_model`

Occurrences: 6

Context: ...      synced_gpus: Optional[bool] = None,         assistant_model: Optional["PreTrainedModel"] = None,         stre...

[View in documentation](generation_dia.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...inputs], dim=0)              if model_kwargs.get("attention_mask", None) is not None:                 model_kwargs...

[View in documentation](generation_dia.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...r_input_ids_for_generation(         self,         batch_size: int,         model_input_name: str,         mode...

[View in documentation](generation_dia.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...   inputs: Optional[torch.Tensor] = None,         bos_token_id: Optional[torch.Tensor] = None,         model_kwa...

[View in documentation](generation_dia.py_docs.md)

### `cache_position`

Occurrences: 1

Context: ..._inputs.get("use_cache", False) and model_inputs["cache_position"][0] > 0:             model_inputs["decoder_input...

[View in documentation](generation_dia.py_docs.md)

### `cfg_processor`

Occurrences: 2

Context: ...one and original_guidance_scale != 1:             cfg_processor = DiaClassifierFreeGuidanceLogitsProcessor(      ...

[View in documentation](generation_dia.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections.abc import Callable from typing import Any, Optional,...

[View in documentation](generation_dia.py_docs.md)

### `custom_generate`

Occurrences: 5

Context: ...se_model_defaults: Optional[bool] = None,         custom_generate: Optional[str] = None,         **kwargs,     ):  ...

[View in documentation](generation_dia.py_docs.md)

### `custom_processors`

Occurrences: 4

Context: ...cessors and those we can integrate easily         custom_processors = LogitsProcessorList()          if original_temp...

[View in documentation](generation_dia.py_docs.md)

### `decoder_attention_mask`

Occurrences: 14

Context: ...her the user has defined `decoder_input_ids` and `decoder_attention_mask`; if not error out         decoder_input_ids = de...

[View in documentation](generation_dia.py_docs.md)

### `decoder_config`

Occurrences: 3

Context: ...        )              num_channels = self.config.decoder_config.num_channels             real_batch_size = batch_...

[View in documentation](generation_dia.py_docs.md)

### `decoder_delay_mask`

Occurrences: 3

Context: ..."] = decoder_attention_mask         model_kwargs["decoder_delay_mask"] = delay_mask          return decoder_input_ids,...

[View in documentation](generation_dia.py_docs.md)

### `decoder_input_ids`

Occurrences: 24

Context: ...r, dict[str, torch.Tensor]]:         """Prepares `decoder_input_ids` for generation with encoder-decoder models"""   ...

[View in documentation](generation_dia.py_docs.md)

### `decoder_position_ids`

Occurrences: 1

Context: ... ["decoder_input_ids", "decoder_attention_mask", "decoder_position_ids"]:                 if model_inputs.get(key, None)...

[View in documentation](generation_dia.py_docs.md)

### `decoder_start_token_id`

Occurrences: 3

Context: ...   model_kwargs: dict[str, torch.Tensor],         decoder_start_token_id: torch.Tensor,         device: Optional[torch.dev...

[View in documentation](generation_dia.py_docs.md)

### `delay_mask`

Occurrences: 12

Context: ...t and what works as mask within the input         delay_mask = decoder_input_ids.long()         valid_input_si...

[View in documentation](generation_dia.py_docs.md)

### `delay_pattern`

Occurrences: 4

Context: ...sor(                 num_channels=len(self.config.delay_pattern),                 eos_token_id=self.config.eos_to...

[View in documentation](generation_dia.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...enerates to greedy search when `generation_config.do_sample=False`)         return self._sample(             ...

[View in documentation](generation_dia.py_docs.md)

### `encoder_input_ids`

Occurrences: 4

Context: ...put_ids_seq_length: Optional[int] = None,         encoder_input_ids: Optional[torch.LongTensor] = None,         prefi...

[View in documentation](generation_dia.py_docs.md)

### `encoder_outputs`

Occurrences: 7

Context: ...eration(         self,         input_ids,         encoder_outputs=None,  # Using this to easily get the batch size ...

[View in documentation](generation_dia.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...s=len(self.config.delay_pattern),                 eos_token_id=self.config.eos_token_id,             )         )...

[View in documentation](generation_dia.py_docs.md)

### `generate`

Occurrences: 5

Context: ...logger.warning_once(                 "In order to generate with Dia, we need the processed audio input: Got ...

[View in documentation](generation_dia.py_docs.md)

### `generation_config`

Occurrences: 52

Context: ... def _get_logits_processor(         self,         generation_config: GenerationConfig,         input_ids_seq_length: ...

[View in documentation](generation_dia.py_docs.md)

### `generation_mode`

Occurrences: 4

Context: ...g, use_model_defaults, **kwargs         )         generation_mode = generation_config.get_generation_mode(assistant...

[View in documentation](generation_dia.py_docs.md)

### `generation_mode_kwargs`

Occurrences: 5

Context: ...e it, and validate the `.generate()` call         generation_mode_kwargs = self._extract_generation_mode_kwargs(          ...

[View in documentation](generation_dia.py_docs.md)

### `get_generation_mode`

Occurrences: 1

Context: ...    )         generation_mode = generation_config.get_generation_mode(assistant_model)          if generation_mode not ...

[View in documentation](generation_dia.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...l from ...utils import logging   logger = logging.get_logger(__name__)   class DiaGenerationMixin(GenerationMi...

[View in documentation](generation_dia.py_docs.md)

### `get_world_size`

Occurrences: 1

Context: ...abled() or is_fsdp_managed_module(self)) and dist.get_world_size() > 1          logits_processor = logits_processo...

[View in documentation](generation_dia.py_docs.md)

### `guidance_scale`

Occurrences: 6

Context: ...      original_guidance_scale = generation_config.guidance_scale         original_temperature = generation_config....

[View in documentation](generation_dia.py_docs.md)

### `guidance_top_k`

Occurrences: 1

Context: ...ce_scale=original_guidance_scale,                 guidance_top_k=generation_config.top_k,             )           ...

[View in documentation](generation_dia.py_docs.md)

### `has_default_max_length`

Occurrences: 4

Context: ...   input_ids_length = input_ids.shape[-1]         has_default_max_length = kwargs.get("max_length") is None and generation...

[View in documentation](generation_dia.py_docs.md)

### `has_default_min_length`

Occurrences: 3

Context: ... generation_config.max_length is not None         has_default_min_length = kwargs.get("min_length") is None and generation...

[View in documentation](generation_dia.py_docs.md)

### `heal_tokens`

Occurrences: 1

Context: ...onfig.token_healing:             input_ids = self.heal_tokens(input_ids, generation_mode_kwargs.get("tokenizer"...

[View in documentation](generation_dia.py_docs.md)

### `input_ids`

Occurrences: 27

Context: ...pare_inputs_for_generation(         self,         input_ids,         encoder_outputs=None,  # Using this to e...

[View in documentation](generation_dia.py_docs.md)

### `input_ids_length`

Occurrences: 6

Context: ...incorrect `input_ids.shape[1]` previously         input_ids_length = input_ids.shape[-1]         has_default_max_len...

[View in documentation](generation_dia.py_docs.md)

### `input_ids_seq_length`

Occurrences: 4

Context: ...     generation_config: GenerationConfig,         input_ids_seq_length: Optional[int] = None,         encoder_input_ids:...

[View in documentation](generation_dia.py_docs.md)

### `input_name`

Occurrences: 2

Context: ...l[str], dict[str, torch.Tensor]]:         inputs, input_name, model_kwargs = super()._prepare_model_inputs(   ...

[View in documentation](generation_dia.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...t_ids_length             and model_input_name == "inputs_embeds"             and not self.config.is_encoder_decod...

[View in documentation](generation_dia.py_docs.md)

### `inputs_tensor`

Occurrences: 11

Context: ...s.get("attention_mask", None) is not None         inputs_tensor, model_input_name, model_kwargs = self._prepare_m...

[View in documentation](generation_dia.py_docs.md)

### `is_deepspeed_zero3_enabled`

Occurrences: 2

Context: ...erationMode from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_...

[View in documentation](generation_dia.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...= "inputs_embeds"             and not self.config.is_encoder_decoder         ):             max_cache_length += inputs...

[View in documentation](generation_dia.py_docs.md)

### `is_fsdp_managed_module`

Occurrences: 2

Context: ...ed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_module from ...modeling_utils import PreTrainedModel fro...

[View in documentation](generation_dia.py_docs.md)

### `kwargs_has_attention_mask`

Occurrences: 2

Context: ...aList()          # 3. Define model inputs         kwargs_has_attention_mask = model_kwargs.get("attention_mask", None) is not...

[View in documentation](generation_dia.py_docs.md)

### `logging`

Occurrences: 2

Context: ...utils import PreTrainedModel from ...utils import logging   logger = logging.get_logger(__name__)   class D...

[View in documentation](generation_dia.py_docs.md)

### `logits_process`

Occurrences: 1

Context: ...ort torch.distributed as dist  from ...generation.logits_process import (     DiaClassifierFreeGuidanceLogitsProce...

[View in documentation](generation_dia.py_docs.md)

### `logits_processor`

Occurrences: 12

Context: ...[[int, torch.Tensor], list[int]]] = None,         logits_processor: Optional[LogitsProcessorList] = None,         de...

[View in documentation](generation_dia.py_docs.md)

### `logits_to_keep`

Occurrences: 3

Context: ...ngth,         )          # If the model supports `logits_to_keep` in forward(), set it to 1 to avoid computing the...

[View in documentation](generation_dia.py_docs.md)

### `mask_len`

Occurrences: 4

Context: ...sk is None:             return input_ids          mask_len = min(input_ids.shape[1], delay_mask.shape[1])   ...

[View in documentation](generation_dia.py_docs.md)

### `max_cache_length`

Occurrences: 3

Context: ...sed to determine the maximum cache length         max_cache_length = generation_config.max_length - 1         if (  ...

[View in documentation](generation_dia.py_docs.md)

### `max_generation_len`

Occurrences: 1

Context: ...oken_id=self.config.eos_token_id,                 max_generation_len=generation_config.max_length,                 dev...

[View in documentation](generation_dia.py_docs.md)

### `max_length`

Occurrences: 7

Context: ...             max_generation_len=generation_config.max_length,                 device=device,             )    ...

[View in documentation](generation_dia.py_docs.md)

### `merged_processors`

Occurrences: 4

Context: ...ig.eos_token_id,             )         )          merged_processors = super()._get_logits_processor(             gene...

[View in documentation](generation_dia.py_docs.md)

### `min_length`

Occurrences: 2

Context: ...None         has_default_min_length = kwargs.get("min_length") is None and generation_config.min_length is not...

[View in documentation](generation_dia.py_docs.md)

### `model_input_name`

Occurrences: 8

Context: ...n(         self,         batch_size: int,         model_input_name: str,         model_kwargs: dict[str, torch.Tenso...

[View in documentation](generation_dia.py_docs.md)

### `model_inputs`

Occurrences: 17

Context: ...ngs except CFG and the delay pattern mask         model_inputs = super().prepare_inputs_for_generation(input_ids...

[View in documentation](generation_dia.py_docs.md)

### `model_kwargs`

Occurrences: 47

Context: ...ne,         device: Optional[str] = None,         model_kwargs: Optional[dict[str, Any]] = None,         negativ...

[View in documentation](generation_dia.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ations.fsdp import is_fsdp_managed_module from ...modeling_utils import PreTrainedModel from ...utils import loggi...

[View in documentation](generation_dia.py_docs.md)

### `negative_prompt_attention_mask`

Occurrences: 9

Context: ...rompt_ids: Optional[torch.Tensor] = None,         negative_prompt_attention_mask: Optional[torch.Tensor] = None,     ) -> LogitsPr...

[View in documentation](generation_dia.py_docs.md)

### `negative_prompt_ids`

Occurrences: 9

Context: ..._kwargs: Optional[dict[str, Any]] = None,         negative_prompt_ids: Optional[torch.Tensor] = None,         negative_...

[View in documentation](generation_dia.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...            **model_kwargs,         )      @torch.no_grad()     def generate(         self,         inputs:...

[View in documentation](generation_dia.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...sure that beam search is de-activated by setting `num_beams=1`."             )          self._validate_model_...

[View in documentation](generation_dia.py_docs.md)

### `num_channels`

Occurrences: 9

Context: ...aEOSChannelFilterLogitsProcessor(                 num_channels=len(self.config.delay_pattern),                 e...

[View in documentation](generation_dia.py_docs.md)

### `num_return_sequences`

Occurrences: 3

Context: ..._dict=True)          # 11. expand input_ids with `num_return_sequences` additional sequences per batch         if genera...

[View in documentation](generation_dia.py_docs.md)

### `original_guidance_scale`

Occurrences: 5

Context: ...y disabling those for the super function)         original_guidance_scale = generation_config.guidance_scale         origin...

[View in documentation](generation_dia.py_docs.md)

### `original_temperature`

Occurrences: 5

Context: ..._scale = generation_config.guidance_scale         original_temperature = generation_config.temperature         generatio...

[View in documentation](generation_dia.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...      # 10. Prefill         model_inputs.update({"output_attentions": generation_config.output_attentions})         m...

[View in documentation](generation_dia.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...output_attentions})         model_inputs.update({"output_hidden_states": generation_config.output_hidden_states})       ...

[View in documentation](generation_dia.py_docs.md)

### `output_sequences`

Occurrences: 9

Context: ...          if return_dict_in_generate:             output_sequences = output.sequences         else:             outp...

[View in documentation](generation_dia.py_docs.md)

### `pad_id`

Occurrences: 2

Context: ...    def apply_delay_mask(input_ids: torch.Tensor, pad_id: int, delay_mask: Optional[torch.Tensor]) -> torc...

[View in documentation](generation_dia.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...ask -- force tokens if not allowed to predict (!= pad_token in mask)         model_inputs["decoder_input_ids"...

[View in documentation](generation_dia.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...e[1] - (decoder_input_ids[:, :, 0] == self.config.pad_token_id).sum(dim=-1).max()         )         decoder_inpu...

[View in documentation](generation_dia.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...rent cache name expected by the model (default = "past_key_values")         # - `max_length`, prepared above, is us...

[View in documentation](generation_dia.py_docs.md)

### `prefill_outputs`

Occurrences: 1

Context: ... generation_config=generation_config,             prefill_outputs=outputs,             **generation_mode_kwargs,   ...

[View in documentation](generation_dia.py_docs.md)

### `prefix_allowed_tokens_fn`

Occurrences: 8

Context: ...t_ids: Optional[torch.LongTensor] = None,         prefix_allowed_tokens_fn: Optional[Callable[[int, torch.Tensor], list[int]...

[View in documentation](generation_dia.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 3

Context: ...  return decoder_input_ids, model_kwargs      def prepare_inputs_for_generation(         self,         input_ids,         encoder...

[View in documentation](generation_dia.py_docs.md)

### `prepared_logits_processor`

Occurrences: 2

Context: ...e logits processors and stopping criteria         prepared_logits_processor = self._get_logits_processor(             generat...

[View in documentation](generation_dia.py_docs.md)

### `prepared_stopping_criteria`

Occurrences: 2

Context: ...negative_prompt_attention_mask,         )         prepared_stopping_criteria = self._get_stopping_criteria(             genera...

[View in documentation](generation_dia.py_docs.md)

### `real_batch_size`

Occurrences: 3

Context: ...lf.config.decoder_config.num_channels             real_batch_size = batch_size // 2 if self._uses_cfg else batch_si...

[View in documentation](generation_dia.py_docs.md)

### `repeat_pattern`

Occurrences: 2

Context: ...keep everything else the same                     repeat_pattern = tuple([2] + [1] * (model_inputs[key].ndim - 1))...

[View in documentation](generation_dia.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...n_states})         outputs = self(**model_inputs, return_dict=True)          # 11. expand input_ids with `num_r...

[View in documentation](generation_dia.py_docs.md)

### `return_dict_in_generate`

Occurrences: 3

Context: ...enerate,             **kwargs,         )          return_dict_in_generate = not isinstance(output, torch.Tensor)          i...

[View in documentation](generation_dia.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...utput          # Reshape from 2D (bsz * channels, seq_len) to 3D (bsz, seq_len, channels)         num_chann...

[View in documentation](generation_dia.py_docs.md)

### `stopping_criteria`

Occurrences: 11

Context: ...    TemperatureLogitsWarper, ) from ...generation.stopping_criteria import StoppingCriteriaList from ...generation.st...

[View in documentation](generation_dia.py_docs.md)

### `synced_gpus`

Occurrences: 7

Context: ...[[int, torch.Tensor], list[int]]] = None,         synced_gpus: Optional[bool] = None,         assistant_model: ...

[View in documentation](generation_dia.py_docs.md)

### `token_healing`

Occurrences: 1

Context: ...r.device,         )          if generation_config.token_healing:             input_ids = self.heal_tokens(input_i...

[View in documentation](generation_dia.py_docs.md)

### `top_k`

Occurrences: 1

Context: ...                 guidance_top_k=generation_config.top_k,             )             merged_processors.inse...

[View in documentation](generation_dia.py_docs.md)

### `torch`

Occurrences: 37

Context: ...e from typing import Any, Optional, Union  import torch import torch.distributed as dist  from ...generat...

[View in documentation](generation_dia.py_docs.md)

### `torch.distributed`

Occurrences: 1

Context: ... import Any, Optional, Union  import torch import torch.distributed as dist  from ...generation.logits_process import...

[View in documentation](generation_dia.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense.  from collections.abc import Callable from typing import Any, Optional, Union  import torch import ...

[View in documentation](generation_dia.py_docs.md)

### `unconditioned_inputs`

Occurrences: 2

Context: ...oned parts         if self._uses_cfg:             unconditioned_inputs = torch.zeros_like(inputs)             inputs = t...

[View in documentation](generation_dia.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...pass all or just one         if model_inputs.get("use_cache", False) and model_inputs["cache_position"][0] > ...

[View in documentation](generation_dia.py_docs.md)

### `use_model_defaults`

Occurrences: 7

Context: ...f, generation_config: Optional[GenerationConfig], use_model_defaults: Optional[bool] = None, **kwargs: Any     ) -> tu...

[View in documentation](generation_dia.py_docs.md)

### `valid_input`

Occurrences: 2

Context: ... valid_mask = delay_mask[:, :mask_len, :]         valid_input = input_ids[:, :mask_len, :]          # Overwrite...

[View in documentation](generation_dia.py_docs.md)

### `valid_input_size`

Occurrences: 3

Context: ...    delay_mask = decoder_input_ids.long()         valid_input_size = (             decoder_input_ids.shape[1] - (dec...

[View in documentation](generation_dia.py_docs.md)

### `valid_mask`

Occurrences: 3

Context: ...(input_ids.shape[1], delay_mask.shape[1])         valid_mask = delay_mask[:, :mask_len, :]         valid_input...

[View in documentation](generation_dia.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...ecoder_attention_mask is None:             logger.warning_once(                 "In order to generate with Dia, ...

[View in documentation](generation_dia.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...ses_cfg:             unconditioned_inputs = torch.zeros_like(inputs)             inputs = torch.cat([inputs, u...

[View in documentation](generation_dia.py_docs.md)

