# Keywords: modeling_kyutai_speech_to_text.py

**File**: `src/transformers/models/kyutai_speech_to_text/modeling_kyutai_speech_to_text.py`
**Keywords extracted**: 325

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, S...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `AttentionMaskConverter`

Occurrences: 3

Context: ...tionMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_flash_attention_utils import fla...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...h_flex_attn_available, logging from ..auto import AutoModel from .configuration_kyutai_speech_to_text import ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 4

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_uti...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `BlockMask`

Occurrences: 2

Context: ...    from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_attention import m...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `Cache`

Occurrences: 12

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, StaticCache from ...generation imp...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...ort math import types from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, StaticCache from ...generation import Generation...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `FloatTensor`

Occurrences: 9

Context: ...weight[i]`.           Args:             x (`torch.FloatTensor): input to the layer of shape `(batch, num_layers...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...namicCache, StaticCache from ...generation import GenerationConfig, GenerationMixin from ...modeling_attn_mask_utils...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `GenerationMixin`

Occurrences: 6

Context: ...Cache from ...generation import GenerationConfig, GenerationMixin from ...modeling_attn_mask_utils import Attention...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ash_attn_available from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨 # coding=utf-8 # Copyright 2025 Kyutai and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToText`

Occurrences: 4

Context: ...a.modeling_gemma.GemmaFlashAttention2 with Gemma->KyutaiSpeechToText # TODO cyril: modular class KyutaiSpeechToTextFla...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextAttention`

Occurrences: 7

Context: ..._key_value_heads * n_rep, slen, head_dim)   class KyutaiSpeechToTextAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextAttention.forward`

Occurrences: 1

Context: ...dapt to     SDPA API.     """      # Adapted from KyutaiSpeechToTextAttention.forward     def forward(         self,         hidden_sta...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextConfig`

Occurrences: 8

Context: ... from .configuration_kyutai_speech_to_text import KyutaiSpeechToTextConfig   if is_flash_attn_available():     from ...model...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextConv1dPaddingCache`

Occurrences: 3

Context: ...:             init.normal_(module.weight)   class KyutaiSpeechToTextConv1dPaddingCache:     """     Padding cache for KyutaiSpeechToText...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextDecoderLayer`

Occurrences: 3

Context: ...nt_checkpointing = True     _no_split_modules = ["KyutaiSpeechToTextDecoderLayer", "MimiTransformerLayer"]     _supports_flash_att...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextEmbeddings`

Occurrences: 2

Context: ...ding_states          return current_cache   class KyutaiSpeechToTextEmbeddings(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextFlashAttention2`

Occurrences: 2

Context: ...a->KyutaiSpeechToText # TODO cyril: modular class KyutaiSpeechToTextFlashAttention2(KyutaiSpeechToTextAttention):     """     KyutaiS...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextFlexibleLinear`

Occurrences: 6

Context: ...k   logger = logging.get_logger(__name__)   class KyutaiSpeechToTextFlexibleLinear(nn.Module):     def __init__(self, input_size, ou...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextForConditionalGeneration`

Occurrences: 4

Context: ...       return causal_mask   @auto_docstring class KyutaiSpeechToTextForConditionalGeneration(KyutaiSpeechToTextPreTrainedModel, GenerationMixi...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextGatingMLP`

Occurrences: 2

Context: ....to(dtype=x.dtype), sin.to(dtype=x.dtype)   class KyutaiSpeechToTextGatingMLP(nn.Module):     def __init__(self, config, use_fl...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextLinear`

Occurrences: 5

Context: ...uple(self.weight.shape)}, eps={self.eps}"   class KyutaiSpeechToTextLinear(nn.Module):     def __init__(self, input_dim, out...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextModel`

Occurrences: 3

Context: ...)          return outputs   @auto_docstring class KyutaiSpeechToTextModel(KyutaiSpeechToTextPreTrainedModel):     def __ini...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextPreTrainedModel`

Occurrences: 4

Context: ...      return x.squeeze(2)   @auto_docstring class KyutaiSpeechToTextPreTrainedModel(PreTrainedModel):     config: KyutaiSpeechToTextC...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextProcessor`

Occurrences: 2

Context: ...taset, Audio         >>> from transformers import KyutaiSpeechToTextProcessor, KyutaiSpeechToTextForConditionalGeneration      ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextRMSNorm`

Occurrences: 5

Context: ...s.sum(dim=2)         return inputs_embeds   class KyutaiSpeechToTextRMSNorm(nn.Module):     def __init__(self, dim: int, eps:...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextRotaryEmbedding`

Occurrences: 2

Context: ...  else:             return self.linear(x)   class KyutaiSpeechToTextRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextSdpaAttention`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class KyutaiSpeechToTextSdpaAttention(KyutaiSpeechToTextAttention):     """     KyutaiS...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `LayerNorms`

Occurrences: 1

Context: ... & inference so it is recommended to not cast the LayerNorms         # in fp32. (KyutaiSpeechToTextRMSNorm han...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `LongTensor`

Occurrences: 19

Context: ...sor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache]...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `MethodType`

Occurrences: 2

Context: ...          setattr(self.codec_model, method, types.MethodType(getattr(self, method).__func__, self.codec_model)...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `MimiTransformerLayer`

Occurrences: 1

Context: ...lit_modules = ["KyutaiSpeechToTextDecoderLayer", "MimiTransformerLayer"]     _supports_flash_attn = True     _supports_s...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...ToTextEmbeddings(config)         self.layers = nn.ModuleList(             [                 KyutaiSpeechToText...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...ode in per_layer_padding_mode):             raise NotImplementedError(                 "`padding_cache` is not supporte...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `Optional`

Occurrences: 60

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch import torch.nn as nn  from ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `RoCm`

Occurrences: 1

Context: ... TODO: Should be removed once Flash Attention for RoCm is bumped to 2.1.         # flash_attn<2.1 genera...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `StaticCache`

Occurrences: 5

Context: ...N from ...cache_utils import Cache, DynamicCache, StaticCache from ...generation import GenerationConfig, Gener...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torch_flex_...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...num_layers.pop() != num_layers:             raise ValueError(                 f"Expected `num_layers` ({num_la...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `__init__`

Occurrences: 23

Context: ...taiSpeechToTextFlexibleLinear(nn.Module):     def __init__(self, input_size, output_size, num_layers):      ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `_flash_attention_forward`

Occurrences: 2

Context: ...    from ...modeling_flash_attention_utils import _flash_attention_forward  if is_torch_flex_attn_available():     from torc...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ..._name = "input_ids"      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `_norm`

Occurrences: 2

Context: ...arameter(torch.ones(dim))  # Ignore copy      def _norm(self, x):         return x * torch.rsqrt(x.pow(2)...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `_prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 2

Context: ...causal mask here (4D).         causal_mask = self._prepare_4d_causal_attention_mask_with_cache_position(             attention_mask,             sequence...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `_prepare_generation_config`

Occurrences: 2

Context: ...attentions=outputs.attentions,         )      def _prepare_generation_config(self, *args, **kwargs):         generation_config...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `_prepare_model_inputs`

Occurrences: 2

Context: ...  return generation_config, model_kwargs      def _prepare_model_inputs(         self,         inputs: Optional[torch.Ten...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `_update_causal_mask`

Occurrences: 2

Context: ..._mask is not None:             causal_mask = self._update_causal_mask(                 attention_mask, inputs_embeds, c...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...=False):         super().__init__()          self.activation_fn = ACT2FN[config.hidden_act]         ffn_dim = con...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...ig=self.config)          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None          for ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 4

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ...creating this class."             )          self.attention_dropout = config.attention_dropout         self.hidden_si...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `attention_mask`

Occurrences: 47

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `attn_implementation`

Occurrences: 2

Context: ...tic` cache implementation is not compatible with `attn_implementation==flash_attention_2` "                 "make sure ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `attn_mask`

Occurrences: 3

Context: ....2) bugged with non-contiguous inputs with custom attn_mask,         # Reference: https://github.com/pytorch/...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `attn_output`

Occurrences: 25

Context: ...ttention_dropout, training=self.training)         attn_output = torch.matmul(attn_weights, value_states)       ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `attn_weights`

Occurrences: 12

Context: ...value_states, self.num_key_value_groups)          attn_weights = torch.matmul(query_states, key_states.transpose...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `audio_bos_token_id`

Occurrences: 1

Context: ...o_tokens[:, cache_position == 0, :] = self.config.audio_bos_token_id              input_ids = model_inputs.pop("input_...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `audio_codes`

Occurrences: 1

Context: ...            new_audio_tokens = codec_model_output.audio_codes.transpose(1, 2)                  audio_tokens.cop...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `audio_pad_token_id`

Occurrences: 1

Context: ...onfig.hidden_size,             padding_idx=config.audio_pad_token_id,         )         audio_tokens_offsets = torch.a...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `audio_tokens`

Occurrences: 4

Context: ...  # initialize audio tokens         model_kwargs["audio_tokens"] = torch.zeros(             (batch_size, audio_w...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `audio_tokens_offsets`

Occurrences: 7

Context: ..._idx=config.audio_pad_token_id,         )         audio_tokens_offsets = torch.arange(config.num_codebooks) * config.cod...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `audio_window_size`

Occurrences: 13

Context: ...s for the input preparation         model_kwargs["audio_window_size"] = (             generation_config.audio_window_...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torch_flex_attn_available, ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...dModel):     config: KyutaiSpeechToTextConfig     base_model_prefix = "model"     input_modalities = ["audio", "text"...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...el.generate(**inputs)         >>> print(processor.batch_decode(output_tokens, skip_special_tokens=True))        ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `batch_size`

Occurrences: 30

Context: ...eights.transpose(1, 2)[None, :, :, :]          # (batch_size, codebooks, 1, hidden_size) x (1, codebooks, hidd...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `bitwise_or_`

Occurrences: 1

Context: ...       )                     diagonal_attend_mask.bitwise_or_(sliding_attend_mask)             causal_mask *= d...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...   inputs: Optional[torch.Tensor] = None,         bos_token_id: Optional[torch.Tensor] = None,         model_kwa...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `cache_implementation`

Occurrences: 1

Context: ...    )          self.codec_model.generation_config.cache_implementation = "dynamic"         self.codec_model._prepare_cac...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `cache_kwargs`

Occurrences: 6

Context: ..._position needed for the static cache             cache_kwargs = (                 {"sin": sin, "cos": cos, "cac...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `cache_methods`

Occurrences: 2

Context: ...thods from GenerationMixin to codec model         cache_methods = [             "_prepare_cache_for_generation", ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `cache_position`

Occurrences: 60

Context: ...= False,         use_cache: bool = False,         cache_position: Optional[torch.LongTensor] = None,     ) -> tupl...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, StaticCache from ...g...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `can_generate`

Occurrences: 1

Context: ...re in an edge case where for the codec_model self.can_generate is False, setting self.codec_model.generation_con...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torch_flex_attn_available, logging from ..aut...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `cast_column`

Occurrences: 1

Context: ...t="validation"         ... )          >>> ds = ds.cast_column("audio", Audio(sampling_rate=24000))         >>> ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `causal_mask`

Occurrences: 28

Context: ...o matter the length, we just slice it             causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `codebook_vocab_size`

Occurrences: 2

Context: ...onfig.vocab_size + (config.num_codebooks * config.codebook_vocab_size) + 1,             config.hidden_size,            ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `codec_config`

Occurrences: 4

Context: ...  self.codec_model = AutoModel.from_config(config.codec_config)          # we are in an edge case where for the ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `codec_model`

Occurrences: 25

Context: ...["logits"])}     _keep_in_fp32_modules_strict = ["codec_model"]     output_modalities = ["audio", "text"]      ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `codec_model_attrs`

Occurrences: 6

Context: ..."codec_"         prefix_len = len(prefix)         codec_model_attrs = {             attr[prefix_len:]: value         ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `codec_model_output`

Occurrences: 2

Context: ...art_idx:input_values_end_idx]                     codec_model_output = self.codec_model.encode(                       ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...under the License.  import math import types from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...embed_tokens.weight"}     _tp_plan = {"lm_head": "colwise_rep"}     _pp_plan = {"lm_head": (["hidden_states"], ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `configuration_kyutai_speech_to_text`

Occurrences: 1

Context: ...lable, logging from ..auto import AutoModel from .configuration_kyutai_speech_to_text import KyutaiSpeechToTextConfig   if is_flash_att...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `current_audio_tokens`

Occurrences: 3

Context: ...he_position - start - 1).clamp(min=0)             current_audio_tokens = audio_tokens[:, current_audio_tokens_idxs, :]  ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `current_audio_tokens_idxs`

Occurrences: 2

Context: ...bos token, so we need to offset by -1             current_audio_tokens_idxs = (cache_position - start - 1).clamp(min=0)      ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `current_cache`

Occurrences: 4

Context: ...   if padding_mode == "constant":                 current_cache = torch.zeros(                     batch_size,   ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `current_input_values`

Occurrences: 2

Context: ...ize) * self.config.frame_size                     current_input_values = input_values[..., input_values_start_idx:input_...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `current_window`

Occurrences: 6

Context: ...dtype=torch.long,         )         model_kwargs["current_window"] = (             torch.tensor([0, 0], device=dev...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...`python         >>> import torch         >>> from datasets import load_dataset, Audio         >>> from trans...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ... = () if output_attentions else None          for decoder_layer in self.layers:             if output_hidden_stat...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...orConditionalGeneration.from_pretrained(model_id, device_map=torch_device)          >>> ds = load_dataset(    ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `device_type`

Occurrences: 5

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `diagonal_attend_mask`

Occurrences: 3

Context: ...e=cache_position.device             )             diagonal_attend_mask = torch.arange(target_length, device=cache_positi...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `dropout_p`

Occurrences: 1

Context: ...s,             attn_mask=causal_mask,             dropout_p=self.attention_dropout if self.training else 0.0,...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `dropout_rate`

Occurrences: 2

Context: ...ue_states = value_states.transpose(1, 2)          dropout_rate = self.attention_dropout if self.training else 0....

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `embed_dim`

Occurrences: 3

Context: ... input to the layer of shape `(batch, num_layers, embed_dim)` or of shape `(batch, seq_length, embed_dim)`   ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `embed_tokens`

Occurrences: 6

Context: ... config):         super().__init__()         self.embed_tokens = nn.Embedding(             config.vocab_size + (...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `encoder_past_key_values`

Occurrences: 4

Context: ...temporary_model_kwargs:             model_kwargs["encoder_past_key_values"] = temporary_model_kwargs["past_key_values"]    ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...float()         return output.type_as(x)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `ffn_dim`

Occurrences: 6

Context: ...activation_fn = ACT2FN[config.hidden_act]         ffn_dim = config.ffn_dim         hidden_size = config.hid...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...                (sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=cache_position.dev...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `flash_attn`

Occurrences: 3

Context: ...sh Attention for RoCm is bumped to 2.1.         # flash_attn<2.1 generates top-left aligned causal mask, while...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `flash_attn_supports_top_left_mask`

Occurrences: 2

Context: ...ter from ...modeling_flash_attention_utils import flash_attn_supports_top_left_mask, is_flash_attn_available from ...modeling_layers ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `flex_attention`

Occurrences: 3

Context: ...lex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `forward`

Occurrences: 19

Context: ...dn(num_layers, output_size, input_size))      def forward(self, x, layer_idx=None):         """         `Ky...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `frame_size`

Occurrences: 3

Context: ...     input_values_start_idx = start * self.config.frame_size                     input_values_end_idx = (start...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `from_args_num_layers`

Occurrences: 3

Context: ...ure correct number of layers for each arg         from_args_num_layers = {len(per_layer_padding), len(per_layer_padding_...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `from_config`

Occurrences: 1

Context: ... bias=False)         self.codec_model = AutoModel.from_config(config.codec_config)          # we are in an edge...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `from_model_config`

Occurrences: 1

Context: ....codec_model.generation_config = GenerationConfig.from_model_config(config.codec_config)          # Initialize weight...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...      >>> processor = KyutaiSpeechToTextProcessor.from_pretrained(model_id)         >>> model = KyutaiSpeechToTextF...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `generate`

Occurrences: 7

Context: ...# In case the provided `attention` mask is 2D, we generate a causal mask here (4D).         causal_mask = se...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `generation_config`

Occurrences: 14

Context: ...f.can_generate is False, setting self.codec_model.generation_config to None         # yet the codec_model needs a gen...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `generation_mode`

Occurrences: 1

Context: ... model_kwargs=temporary_model_kwargs,             generation_mode=None,             batch_size=batch_size,         ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `get_autocast_dtype`

Occurrences: 2

Context: ...       target_dtype = (                     torch.get_autocast_dtype(device_type)                     if hasattr(torch...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `get_autocast_gpu_dtype`

Occurrences: 1

Context: ...t_autocast_dtype")                     else torch.get_autocast_gpu_dtype()                 )             # Handle the case...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `get_encoded_length`

Occurrences: 1

Context: ...             audio_window_size = self.codec_model.get_encoded_length(model_kwargs["input_values"].shape[-1]).item()   ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt make_flex_block_causal_mask   logger = logging.get_logger(__name__)   class KyutaiSpeechToTextFlexibleLinea...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `get_max_cache_shape`

Occurrences: 1

Context: ...ache:             target_length = past_key_values.get_max_cache_shape()         # DynamicCache or no cache         else...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `get_submodule`

Occurrences: 3

Context: ...per_layer_padding.append(self.codec_model.encoder.get_submodule(layer_name).padding_total)             per_layer_...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ... 1             )             text_config = config.get_text_config()             if getattr(text_config, "use_slidin...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `head_dim`

Occurrences: 29

Context: ...ters["rope_theta"]         dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_atten...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...t__()          self.activation_fn = ACT2FN[config.hidden_act]         ffn_dim = config.ffn_dim         hidden_...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `hidden_dim`

Occurrences: 1

Context: ...pe         # batch_size x seq_length x head_dim x hidden_dim         # therefore we just need to keep the orig...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `hidden_size`

Occurrences: 28

Context: ...or each sample         # (codebooks, output_size, hidden_size)         selected_weights = torch.index_select(se...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `hidden_states`

Occurrences: 76

Context: ...cache = [None] * num_layers      def update(self, hidden_states: torch.Tensor, layer_idx: int):         """      ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `in_channels`

Occurrences: 6

Context: ... = self.per_layer_padding_mode[layer_idx]         in_channels = self.per_layer_in_channels[layer_idx]          ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `index_select`

Occurrences: 1

Context: ...ze, hidden_size)         selected_weights = torch.index_select(self.weight, 0, layer_idx) if layer_idx is not No...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...port torch import torch.nn as nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `input_dim`

Occurrences: 3

Context: ...chToTextLinear(nn.Module):     def __init__(self, input_dim, output_dim, num_codebooks, use_flexible_linear=F...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...peechToTextRMSNorm handles it correctly)          input_dtype = query_states.dtype         device_type = query_...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `input_ids`

Occurrences: 19

Context: ...    _supports_sdpa = True      main_input_name = "input_ids"      @torch.no_grad()     def _init_weights(self...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...tingMLP(config, use_flexible_linear)         self.input_layernorm = KyutaiSpeechToTextRMSNorm(self.hidden_size, eps...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...hToTextConfig     base_model_prefix = "model"     input_modalities = ["audio", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `input_name`

Occurrences: 2

Context: ...l[str], dict[str, torch.Tensor]]:         inputs, input_name, model_kwargs = super()._prepare_model_inputs(   ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `input_size`

Occurrences: 3

Context: ...FlexibleLinear(nn.Module):     def __init__(self, input_size, output_size, num_layers):         super().__init...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `input_tensor`

Occurrences: 6

Context: ...n_mask: Union[torch.Tensor, "BlockMask"],         input_tensor: torch.Tensor,         cache_position: torch.Tens...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `input_values`

Occurrences: 7

Context: ...self.codec_model.get_encoded_length(model_kwargs["input_values"].shape[-1]).item()             model_kwargs["aud...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `input_values_end_idx`

Occurrences: 2

Context: ...tart * self.config.frame_size                     input_values_end_idx = (start + audio_window_size) * self.config.frame...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `input_values_start_idx`

Occurrences: 2

Context: ...        with torch.no_grad():                     input_values_start_idx = start * self.config.frame_size                 ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `inputs_embeds`

Occurrences: 15

Context: ...ids + self.audio_tokens_offsets         )         inputs_embeds = self.embed_tokens(input_ids)         inputs_emb...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...KyutaiSpeechToTextRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `is_autocast_enabled`

Occurrences: 1

Context: ...nput_dtype == torch.float32:             if torch.is_autocast_enabled():                 target_dtype = (              ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...          >>> torch_device = "cuda" if torch.cuda.is_available() else "cpu"         >>> model_id = "kyutai/stt-2...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `is_causal`

Occurrences: 8

Context: ...ngs = config.max_position_embeddings         self.is_causal = True         self.scaling = 1 / math.sqrt(self....

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `is_flash_attn_available`

Occurrences: 2

Context: ...n_utils import flash_attn_supports_top_left_mask, is_flash_attn_available from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `is_padding_right`

Occurrences: 2

Context: ... and past_key_values is not None:                 is_padding_right = attention_mask[:, -1].sum().item() != input_ten...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `is_sliding`

Occurrences: 1

Context: ..._key_values, StaticCache) and all(past_key_values.is_sliding)                 if not is_static_sliding_cache o...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `is_static_sliding_cache`

Occurrences: 2

Context: ...rained with sliding window or not                 is_static_sliding_cache = isinstance(past_key_values, StaticCache) and al...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `is_torch_flex_attn_available`

Occurrences: 2

Context: ...sformersKwargs, auto_docstring, can_return_tuple, is_torch_flex_attn_available, logging from ..auto import AutoModel from .confi...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `is_training`

Occurrences: 1

Context: ...indow=self.config.sliding_window,                 is_training=self.training,             ):                 ret...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...books, use_flexible_linear         )         self.k_proj = KyutaiSpeechToTextLinear(             self.hidd...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `k_seqlen`

Occurrences: 1

Context: ...eware that with flash_attn<2.1, using q_seqlen != k_seqlen (except for the case q_seqlen == 1) produces a wr...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `key_sequence_length`

Occurrences: 1

Context: ...h_size, 1,                 query_sequence_length, key_sequence_length)` if default attention is used.             outpu...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `key_states`

Occurrences: 36

Context: ...en_states, cache_position)  # Ignore copy         key_states = self.k_proj(hidden_states, cache_position)  # I...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `key_value_length`

Occurrences: 4

Context: ...l 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape         `(batch_size, k...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `kyutai_speech_to_text`

Occurrences: 1

Context: ...omatically generated from src/transformers/models/kyutai_speech_to_text/modular_kyutai_speech_to_text.py. #              ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `layer_idx`

Occurrences: 38

Context: ...tput_size, input_size))      def forward(self, x, layer_idx=None):         """         `KyutaiSpeechToTextFle...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `layer_name`

Occurrences: 4

Context: ...e, per_layer_in_channels = [], [], []         for layer_name in self.codec_model.encoder._mimiconv1d_layer_nam...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...ll_hidden_states += (hidden_states,)              layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...oad_dataset(         ...     "hf-internal-testing/librispeech_asr_dummy", "clean", split="validation"         ... )      ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}     _tp_pla...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...>>> import torch         >>> from datasets import load_dataset, Audio         >>> from transformers import Kyuta...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `loading_info`

Occurrences: 2

Context: ..."output_loading_info", False):             model, loading_info = super().from_pretrained(*args, **kwargs)       ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ..._flash_attn = True     _supports_sdpa = True      main_input_name = "input_ids"      @torch.no_grad()     def _init...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `make_flex_block_causal_mask`

Occurrences: 2

Context: ...k      from ...integrations.flex_attention import make_flex_block_causal_mask   logger = logging.get_logger(__name__)   class K...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...attention_mask[:, :target_length]                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...mask_length] = causal_mask[:, :, :, :mask_length].masked_fill(                     padding_mask, min_dtype     ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `math`

Occurrences: 2

Context: ...ions and # limitations under the License.  import math import types from collections.abc import Callable...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `max_audio_frames`

Occurrences: 5

Context: ...d to what's done in the original codebase         max_audio_frames = input_values.shape[-1] // self.config.codec_con...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `max_cache_length`

Occurrences: 1

Context: ...e,             batch_size=batch_size,             max_cache_length=self.config.codec_config.sliding_window,         ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `max_new_tokens`

Occurrences: 11

Context: ... method for more information.         """         max_new_tokens = kwargs.pop("max_new_tokens", None)         inpu...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `min_dtype`

Occurrences: 5

Context: ... None          dtype = input_tensor.dtype         min_dtype = torch.finfo(dtype).min         sequence_length ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `model_id`

Occurrences: 3

Context: ... torch.cuda.is_available() else "cpu"         >>> model_id = "kyutai/stt-2.6b-en-trfs"          >>> processo...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `model_inputs`

Occurrences: 5

Context: ...ngCache] = None,         **kwargs,     ):         model_inputs = super().prepare_inputs_for_generation(*args, **...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `model_kwargs`

Occurrences: 16

Context: ...elf, *args, **kwargs):         generation_config, model_kwargs = super()._prepare_generation_config(*args, **kwa...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ... import GenerationConfig, GenerationMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_fl...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 2

Context: ..._mask_utils import AttentionMaskConverter from ...modeling_flash_attention_utils import flash_attn_supports_top_left_mask, is_flas...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `modeling_gemma`

Occurrences: 1

Context: ...ONGER EXIST Copied from transformers.models.gemma.modeling_gemma.GemmaFlashAttention2 with Gemma->KyutaiSpeechToTe...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...ts_top_left_mask, is_flash_attn_available from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...delOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `modular_kyutai_speech_to_text`

Occurrences: 2

Context: ...rom src/transformers/models/kyutai_speech_to_text/modular_kyutai_speech_to_text.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...mbed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `new_audio_tokens`

Occurrences: 2

Context: ..._cache,                     )                     new_audio_tokens = codec_model_output.audio_codes.transpose(1, 2) ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...ue      main_input_name = "input_ids"      @torch.no_grad()     def _init_weights(self, module):         su...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `num_codebooks`

Occurrences: 10

Context: ...mbedding(             config.vocab_size + (config.num_codebooks * config.codebook_vocab_size) + 1,             co...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `num_heads`

Occurrences: 14

Context: ...elf.hidden_size = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...se)                 for layer_idx in range(config.num_hidden_layers)             ]         )         self.norm = Kyut...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `num_key_value_groups`

Occurrences: 5

Context: ...e_heads = config.num_key_value_heads         self.num_key_value_groups = self.num_heads // self.num_key_value_heads     ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `num_key_value_heads`

Occurrences: 15

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `num_layers`

Occurrences: 17

Context: ...:     def __init__(self, input_size, output_size, num_layers):         super().__init__()         # Stack the ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `o_proj`

Occurrences: 4

Context: ...books, use_flexible_linear         )         self.o_proj = KyutaiSpeechToTextLinear(             self.num_...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `output_attentions`

Occurrences: 26

Context: ... past_key_values: Optional[Cache] = None,         output_attentions: bool = False,         use_cache: bool = False,  ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `output_dim`

Occurrences: 3

Context: ...ear(nn.Module):     def __init__(self, input_dim, output_dim, num_codebooks, use_flexible_linear=False):      ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `output_hidden_states`

Occurrences: 8

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `output_loading_info`

Occurrences: 2

Context: ...ned(cls, *args, **kwargs):         if kwargs.get("output_loading_info", False):             model, loading_info = super...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `output_modalities`

Occurrences: 1

Context: ...keep_in_fp32_modules_strict = ["codec_model"]     output_modalities = ["audio", "text"]      def __init__(self, confi...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `output_size`

Occurrences: 8

Context: ...ar(nn.Module):     def __init__(self, input_size, output_size, num_layers):         super().__init__()         ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `output_tokens`

Occurrences: 2

Context: ...         >>> inputs.to(torch_device)          >>> output_tokens = model.generate(**inputs)         >>> print(proc...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `pad_mode`

Occurrences: 2

Context: ...elf.codec_model.encoder.get_submodule(layer_name).pad_mode)             per_layer_in_channels.append(self.co...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `padding_cache`

Occurrences: 9

Context: ...     raise NotImplementedError(                 "`padding_cache` is not supported for convolutions using other th...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `padding_idx`

Occurrences: 3

Context: ... + 1,             config.hidden_size,             padding_idx=config.audio_pad_token_id,         )         audi...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `padding_mask`

Occurrences: 6

Context: ...length = attention_mask.shape[-1]                 padding_mask = causal_mask[:, :, :, :mask_length] + attention_...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `padding_mode`

Occurrences: 3

Context: ...dding = self.per_layer_padding[layer_idx]         padding_mode = self.per_layer_padding_mode[layer_idx]         ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `padding_side`

Occurrences: 2

Context: ...are attempting to perform batched generation with padding_side='right'"                         " this may lead ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `padding_states`

Occurrences: 3

Context: ...ate the cache         if padding > 0:             padding_states = hidden_states[:, :, -padding:]         else:   ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `padding_total`

Occurrences: 2

Context: ...elf.codec_model.encoder.get_submodule(layer_name).padding_total)             per_layer_padding_mode.append(self.c...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `past_key_values`

Occurrences: 46

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         output_attention...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `past_key_values_length`

Occurrences: 1

Context: ...      inputs_embeds=input_tensor,                 past_key_values_length=past_seen_tokens,                 sliding_window=...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `past_seen_tokens`

Occurrences: 6

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `per_layer_in_channels`

Occurrences: 11

Context: ...       per_layer_padding_mode: list[str],         per_layer_in_channels: list[int],     ):         # ensure correct numbe...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `per_layer_is_init`

Occurrences: 1

Context: ..._in_channels = per_layer_in_channels         self.per_layer_is_init = [True] * num_layers          self.padding_cache...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `per_layer_padding`

Occurrences: 11

Context: ..._(         self,         num_layers: int,         per_layer_padding: list[int],         per_layer_padding_mode: list[...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `per_layer_padding_mode`

Occurrences: 12

Context: ...nt,         per_layer_padding: list[int],         per_layer_padding_mode: list[str],         per_layer_in_channels: list[i...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `position_ids`

Occurrences: 30

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = KyutaiSpeechToTextRMSNorm(self.hidden_size, eps...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `prefix_len`

Occurrences: 2

Context: ...neration config         prefix = "codec_"         prefix_len = len(prefix)         codec_model_attrs = {      ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ... return inputs, input_name, model_kwargs      def prepare_inputs_for_generation(         self,         *args,         audio_token...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `q_len`

Occurrences: 19

Context: ...or], Optional[tuple[torch.Tensor]]]:         bsz, q_len, _ = hidden_states.size()          query_states =...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `q_proj`

Occurrences: 5

Context: ...: {self.num_heads})."             )          self.q_proj = KyutaiSpeechToTextLinear(             self.hidd...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `q_seqlen`

Occurrences: 2

Context: ...         # Beware that with flash_attn<2.1, using q_seqlen != k_seqlen (except for the case q_seqlen == 1) p...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `query_length`

Occurrences: 2

Context: ...reates a causal 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape      ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `query_sequence_length`

Occurrences: 1

Context: ...ntion is used or `(batch_size, 1,                 query_sequence_length, key_sequence_length)` if default attention is us...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `query_states`

Occurrences: 29

Context: ...    bsz, q_len, _ = hidden_states.size()          query_states = self.q_proj(hidden_states, cache_position)  # I...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `register_buffer`

Occurrences: 3

Context: ...one 0 to the left for the text token         self.register_buffer("audio_tokens_offsets", audio_tokens_offsets, per...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `repeat_kv`

Occurrences: 5

Context: ..._half(k) * sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `return_dict`

Occurrences: 5

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `rms_norm_eps`

Occurrences: 3

Context: ...iSpeechToTextRMSNorm(self.hidden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = KyutaiSp...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `rotary_emb`

Occurrences: 11

Context: ...gs are not used in the depth decoder         self.rotary_emb = None         if use_rope:             self.rota...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...es, layer_idx)         return hidden_states   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `sampling_rate`

Occurrences: 1

Context: ...)          >>> ds = ds.cast_column("audio", Audio(sampling_rate=24000))         >>> inputs = processor(         ....

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...ODO: @eustlb, this should be standardized     def save_pretrained(self, *args, **kwargs):         prefix = "codec_"...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 3

Context: ...ToText attention module using torch.nn.functional.scaled_dot_product_attention. This module inherits from     `KyutaiSpeechToTex...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `selected_weights`

Occurrences: 4

Context: ...  # (codebooks, output_size, hidden_size)         selected_weights = torch.index_select(self.weight, 0, layer_idx) i...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...exible_linear = use_flexible_linear          self.self_attn = KYUTAI_SPEECH_TO_TEXT_ATTENTION_CLASSES[config....

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `seq_len`

Occurrences: 6

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...        But if `layer_idx` is a tensor of shape `(seq_length,)`, it will matmul each i-th element of the input...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `sequence_length`

Occurrences: 15

Context: ...ple ways to use it.         In the default case, `sequence_length=num_layers`, so each element of the sequence will...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...  >>> print(processor.batch_decode(output_tokens, skip_special_tokens=True))         ```"""         outputs: BaseModelO...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `sliding_attend_mask`

Occurrences: 2

Context: ...uence_length > target_length:                     sliding_attend_mask = torch.arange(target_length, device=cache_positi...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `sliding_window`

Occurrences: 9

Context: ...ds,             dropout=dropout_rate,             sliding_window=getattr(self, "sliding_window", None),           ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...del"     input_modalities = ["audio", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["KyutaiSpeechToTe...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `target_dtype`

Occurrences: 7

Context: ...  if torch.is_autocast_enabled():                 target_dtype = (                     torch.get_autocast_dtype(...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `target_length`

Occurrences: 12

Context: ...cCache         if using_static_cache:             target_length = past_key_values.get_max_cache_shape()         #...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `temporary_model_kwargs`

Occurrences: 4

Context: ... to prepare the cache for the codec model         temporary_model_kwargs = {}          # monkey patching the codec model w...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `text_config`

Occurrences: 4

Context: ...(                 -1, 1             )             text_config = config.get_text_config()             if getattr...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `that`

Occurrences: 8

Context: ...osition_ids] and             sin[position_ids] so that they can be properly broadcasted to the dimension...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `to_diff_dict`

Occurrences: 1

Context: ..._model_attrs = self.codec_model.generation_config.to_diff_dict()         codec_model_attrs.pop("transformers_ver...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `torch`

Occurrences: 134

Context: ...llable from typing import Optional, Union  import torch import torch.nn as nn  from ... import initializa...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `torch.nn`

Occurrences: 4

Context: ...yping import Optional, Union  import torch import torch.nn as nn  from ... import initialization as init fro...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `torch.nn.attention.flex_attention`

Occurrences: 1

Context: ...ward  if is_torch_flex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...SpeechToTextForConditionalGeneration          >>> torch_device = "cuda" if torch.cuda.is_available() else "cpu" ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...   This file was automatically generated from src/transformers/models/kyutai_speech_to_text/modular_kyutai_speec...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `transformers.models.gemma.modeling_gemma.GemmaFlashAttention2`

Occurrences: 1

Context: ...put, attn_weights   # NO LONGER EXIST Copied from transformers.models.gemma.modeling_gemma.GemmaFlashAttention2 with Gemma->KyutaiSpeechToText # TODO cyril: modu...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `transformers_version`

Occurrences: 1

Context: ...fig.to_diff_dict()         codec_model_attrs.pop("transformers_version", None)         for attr, value in codec_model_at...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...utput * self.weight.float()         return output.type_as(x)      def extra_repr(self):         return f"{t...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `types`

Occurrences: 4

Context: ...imitations under the License.  import math import types from collections.abc import Callable from typing ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t types from collections.abc import Callable from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `update`

Occurrences: 6

Context: ...self.padding_cache = [None] * num_layers      def update(self, hidden_states: torch.Tensor, layer_idx: int...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `use_cache`

Occurrences: 22

Context: ...         output_attentions: bool = False,         use_cache: bool = False,         cache_position: Optional[t...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `use_flexible_linear`

Occurrences: 20

Context: ...nit__(self, input_dim, output_dim, num_codebooks, use_flexible_linear=False):         super().__init__()          self....

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if self.gradient_checkpointing and self....

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `use_rope`

Occurrences: 5

Context: ... None,         use_flexible_linear=False,         use_rope=True,     ):         super().__init__()         s...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `use_sliding_window`

Occurrences: 1

Context: ...ext_config()             if getattr(text_config, "use_sliding_window", True) and text_config.sliding_window is not Non...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `use_top_left_mask`

Occurrences: 1

Context: ...            is_causal=self.is_causal,             use_top_left_mask=self._flash_attn_uses_top_left_mask,         )   ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `using_static_cache`

Occurrences: 3

Context: ...h() if past_key_values is not None else 0         using_static_cache = isinstance(past_key_values, StaticCache)       ...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...books, use_flexible_linear         )         self.v_proj = KyutaiSpeechToTextLinear(             self.hidd...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `value_states`

Occurrences: 31

Context: ...en_states, cache_position)  # Ignore copy         value_states = self.v_proj(hidden_states, cache_position)  # I...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `vocab_size`

Occurrences: 11

Context: ...f.embed_tokens = nn.Embedding(             config.vocab_size + (config.num_codebooks * config.codebook_vocab_s...

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

### `warning_once`

Occurrences: 4

Context: ...         if layer_idx is None:             logger.warning_once(                 f"Instantiating {self.__class__....

[View in documentation](modeling_kyutai_speech_to_text.py_docs.md)

