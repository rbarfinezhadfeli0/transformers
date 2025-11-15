# Keywords: modular_switch_transformers.py

**File**: `src/transformers/models/switch_transformers/modular_switch_transformers.py`
**Keywords extracted**: 255

---

## Keyword Index

### `AttentionMaskConverter`

Occurrences: 3

Context: ...tionMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_layers import GradientCheckpoint...

[View in documentation](modular_switch_transformers.py_docs.md)

### `BlockMask`

Occurrences: 2

Context: ...    from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_attention import m...

[View in documentation](modular_switch_transformers.py_docs.md)

### `BoolTensor`

Occurrences: 2

Context: ...e,         decoder_attention_mask: Optional[torch.BoolTensor] = None,         encoder_outputs: Optional[tuple[...

[View in documentation](modular_switch_transformers.py_docs.md)

### `Cache`

Occurrences: 4

Context: ...initialization as init from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modular_switch_transformers.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ... torch import torch.nn as nn from torch.nn import CrossEntropyLoss  from ... import initialization as init from ...c...

[View in documentation](modular_switch_transformers.py_docs.md)

### `DynamicCache`

Occurrences: 4

Context: ...ization as init from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modular_switch_transformers.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 3

Context: ...t from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modular_switch_transformers.py_docs.md)

### `FloatTensor`

Occurrences: 10

Context: ...r] = None,         attention_mask: Optional[torch.FloatTensor] = None,         decoder_input_ids: Optional[torc...

[View in documentation](modular_switch_transformers.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...modeling_attn_mask_utils import Attention...

[View in documentation](modular_switch_transformers.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ntionMaskConverter from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     MoEModelOut...

[View in documentation](modular_switch_transformers.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...8 # Copyright 2022 SwitchTransformers Authors and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modular_switch_transformers.py_docs.md)

### `LongTensor`

Occurrences: 8

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.F...

[View in documentation](modular_switch_transformers.py_docs.md)

### `ModuleDict`

Occurrences: 1

Context: ...e):     pass   class SwitchTransformersExperts(nn.ModuleDict):     def __init__(self, config: SwitchTransforme...

[View in documentation](modular_switch_transformers.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...elf.is_sparse = is_sparse         self.layer = nn.ModuleList()         self.layer.append(             SwitchTr...

[View in documentation](modular_switch_transformers.py_docs.md)

### `Optional`

Occurrences: 26

Context: ...formers model."""  import copy from typing import Optional, Union  import torch import torch.nn as nn from t...

[View in documentation](modular_switch_transformers.py_docs.md)

### `OutputRecorder`

Occurrences: 4

Context: ...ling,     logging, ) from ...utils.generic import OutputRecorder, can_return_tuple, check_model_inputs from ..t5.m...

[View in documentation](modular_switch_transformers.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ...Seq2SeqMoEOutput, ) from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_switch_transformers.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...rmissions and # limitations under the License. """PyTorch SwitchTransformers model."""  import copy from ty...

[View in documentation](modular_switch_transformers.py_docs.md)

### `SwitchTransformers`

Occurrences: 4

Context: ...# coding=utf-8 # Copyright 2022 SwitchTransformers Authors and HuggingFace Inc. team. # # Licensed u...

[View in documentation](modular_switch_transformers.py_docs.md)

### `SwitchTransformersAttention`

Occurrences: 5

Context: ...t(forwarded_states)         return output   class SwitchTransformersAttention(T5Attention):     pass   class SwitchTransformers...

[View in documentation](modular_switch_transformers.py_docs.md)

### `SwitchTransformersBlock`

Occurrences: 5

Context: ...ttention(T5LayerCrossAttention):     pass   class SwitchTransformersBlock(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modular_switch_transformers.py_docs.md)

### `SwitchTransformersConfig`

Occurrences: 10

Context: ...on from .configuration_switch_transformers import SwitchTransformersConfig   if is_torch_flex_attn_available():     from tor...

[View in documentation](modular_switch_transformers.py_docs.md)

### `SwitchTransformersDenseActDense`

Occurrences: 4

Context: ...nsformersLayerNorm(T5LayerNorm):     pass   class SwitchTransformersDenseActDense(T5DenseActDense):     pass   class SwitchTransfor...

[View in documentation](modular_switch_transformers.py_docs.md)

### `SwitchTransformersEncoderModel`

Occurrences: 3

Context: ...odel, SwitchTransformersForConditionalGeneration, SwitchTransformersEncoderModel),         ):             init.normal_(module.shar...

[View in documentation](modular_switch_transformers.py_docs.md)

### `SwitchTransformersExperts`

Occurrences: 2

Context: ...sDenseActDense(T5DenseActDense):     pass   class SwitchTransformersExperts(nn.ModuleDict):     def __init__(self, config: Sw...

[View in documentation](modular_switch_transformers.py_docs.md)

### `SwitchTransformersForConditionalGeneration`

Occurrences: 3

Context: ...    module,             (SwitchTransformersModel, SwitchTransformersForConditionalGeneration, SwitchTransformersEncoderModel),         ):     ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `SwitchTransformersLayerCrossAttention`

Occurrences: 2

Context: ...Attention(T5LayerSelfAttention):     pass   class SwitchTransformersLayerCrossAttention(T5LayerCrossAttention):     pass   class SwitchTr...

[View in documentation](modular_switch_transformers.py_docs.md)

### `SwitchTransformersLayerFF`

Occurrences: 2

Context: ... hidden_dim)         return hidden_states   class SwitchTransformersLayerFF(nn.Module):     r"""     Switch Transformers Feed...

[View in documentation](modular_switch_transformers.py_docs.md)

### `SwitchTransformersLayerNorm`

Occurrences: 4

Context: ...router_probs, expert_index, router_logits   class SwitchTransformersLayerNorm(T5LayerNorm):     pass   class SwitchTransformers...

[View in documentation](modular_switch_transformers.py_docs.md)

### `SwitchTransformersLayerSelfAttention`

Occurrences: 2

Context: ...nsformersAttention(T5Attention):     pass   class SwitchTransformersLayerSelfAttention(T5LayerSelfAttention):     pass   class SwitchTra...

[View in documentation](modular_switch_transformers.py_docs.md)

### `SwitchTransformersModel`

Occurrences: 3

Context: ...elif isinstance(             module,             (SwitchTransformersModel, SwitchTransformersForConditionalGeneration, Swit...

[View in documentation](modular_switch_transformers.py_docs.md)

### `SwitchTransformersPreTrainedModel`

Occurrences: 6

Context: ...     return hidden_states   @auto_docstring class SwitchTransformersPreTrainedModel(PreTrainedModel):     config: SwitchTransformersC...

[View in documentation](modular_switch_transformers.py_docs.md)

### `SwitchTransformersSparseMLP`

Occurrences: 4

Context: ...type))         return final_hidden_states   class SwitchTransformersSparseMLP(nn.Module):  # inherit from mixtral     def __ini...

[View in documentation](modular_switch_transformers.py_docs.md)

### `SwitchTransformersStack`

Occurrences: 6

Context: ...ken_id)          return shifted_input_ids   class SwitchTransformersStack(SwitchTransformersPreTrainedModel):     _can_reco...

[View in documentation](modular_switch_transformers.py_docs.md)

### `SwitchTransformersTop1Router`

Occurrences: 5

Context: ..._per_group_and_expert) * (num_experts**2)   class SwitchTransformersTop1Router(nn.Module):     """     Router using tokens choos...

[View in documentation](modular_switch_transformers.py_docs.md)

### `T5Attention`

Occurrences: 2

Context: ..., check_model_inputs from ..t5.modeling_t5 import T5Attention, T5DenseActDense, T5LayerCrossAttention, T5LayerN...

[View in documentation](modular_switch_transformers.py_docs.md)

### `TransformersKwargs`

Occurrences: 5

Context: ...ng_utils import Unpack from ...utils import (     TransformersKwargs,     auto_docstring,     is_torch_flex_attn_avail...

[View in documentation](modular_switch_transformers.py_docs.md)

### `Unpack`

Occurrences: 5

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import (     TransformersKwargs,   ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...decoder_start_token_id is None:             raise ValueError(                 "self.model.config.decoder_start...

[View in documentation](modular_switch_transformers.py_docs.md)

### `__init__`

Occurrences: 18

Context: ...rt receives at least one token.      """      def __init__(self, config: SwitchTransformersConfig):         ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...TransformersBlock"]      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modular_switch_transformers.py_docs.md)

### `_prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 2

Context: ...causal mask here (4D).         causal_mask = self._prepare_4d_causal_attention_mask_with_cache_position(             attention_mask,             sequence...

[View in documentation](modular_switch_transformers.py_docs.md)

### `_shift_right`

Occurrences: 3

Context: ... mean=0.0, std=factor * (d_model**-0.5))      def _shift_right(self, input_ids):         decoder_start_token_id ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `_unpack_router_logits`

Occurrences: 3

Context: ...oder_router_logits, encoder_expert_indexes = self._unpack_router_logits(encoder_outputs[-1])                 encoder_z_lo...

[View in documentation](modular_switch_transformers.py_docs.md)

### `_update_causal_mask`

Occurrences: 2

Context: ...config.is_decoder:             causal_mask = self._update_causal_mask(                 attention_mask,                 ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `attention_mask`

Occurrences: 45

Context: ...ard(         self,         hidden_states,         attention_mask=None,         position_bias=None,         encoder...

[View in documentation](modular_switch_transformers.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ... rely on its `is_causal` argument instead of its `attn_mask` argument, in         # order to dispatch on Flas...

[View in documentation](modular_switch_transformers.py_docs.md)

### `auto_docstring`

Occurrences: 7

Context: ...rom ...utils import (     TransformersKwargs,     auto_docstring,     is_torch_flex_attn_available,     is_torchdy...

[View in documentation](modular_switch_transformers.py_docs.md)

### `aux_loss`

Occurrences: 2

Context: ...(encoder_z_loss + decoder_z_loss)                 aux_loss = self.router_aux_loss_coef * (encoder_aux_loss +...

[View in documentation](modular_switch_transformers.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...dModel):     config: SwitchTransformersConfig     base_model_prefix = "switch_transformers"     supports_gradient_che...

[View in documentation](modular_switch_transformers.py_docs.md)

### `batch_size`

Occurrences: 19

Context: ...its (`float`):             Input logits of shape [batch_size, sequence_length, num_experts]      Returns:     ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `cache_position`

Occurrences: 26

Context: ...key_values=None,         use_cache=False,         cache_position=None,         **kwargs,     ):         hidden_sta...

[View in documentation](modular_switch_transformers.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...s  from ... import initialization as init from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modular_switch_transformers.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ...g, ) from ...utils.generic import OutputRecorder, can_return_tuple, check_model_inputs from ..t5.modeling_t5 import ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `causal_mask`

Occurrences: 26

Context: ...)          if self.config.is_decoder:             causal_mask = self._update_causal_mask(                 atten...

[View in documentation](modular_switch_transformers.py_docs.md)

### `check_model_inputs`

Occurrences: 3

Context: ....generic import OutputRecorder, can_return_tuple, check_model_inputs from ..t5.modeling_t5 import T5Attention, T5Dense...

[View in documentation](modular_switch_transformers.py_docs.md)

### `clamp_value`

Occurrences: 9

Context: ...and torch.isinf(hidden_states).any():             clamp_value = torch.finfo(hidden_states.dtype).max - 1000    ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `configuration_switch_transformers`

Occurrences: 1

Context: ...ttention, T5LayerNorm, T5LayerSelfAttention from .configuration_switch_transformers import SwitchTransformersConfig   if is_torch_fle...

[View in documentation](modular_switch_transformers.py_docs.md)

### `copy`

Occurrences: 8

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](modular_switch_transformers.py_docs.md)

### `cross_attentions`

Occurrences: 5

Context: ...ention, index=-1, layer_name="layer.0"),         "cross_attentions": OutputRecorder(SwitchTransformersAttention, ind...

[View in documentation](modular_switch_transformers.py_docs.md)

### `current_hidden_states`

Occurrences: 2

Context: ....reshape(-1, hidden_states.shape[-1])             current_hidden_states = self[f"expert_{expert_idx[0]}"](current_state) ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `current_state`

Occurrences: 2

Context: ...e(expert_mask[expert_idx].squeeze(0))             current_state = hidden_states[None, top_x].reshape(-1, hidden_s...

[View in documentation](modular_switch_transformers.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...s.router_logits,         )   @auto_docstring(     custom_intro="""     SWITCH_TRANSFORMERS Model with a `languag...

[View in documentation](modular_switch_transformers.py_docs.md)

### `d_ff`

Occurrences: 1

Context: ...e.wo.weight, mean=0.0, std=factor * ((self.config.d_ff) ** -0.5))             if hasattr(module.wo, "bia...

[View in documentation](modular_switch_transformers.py_docs.md)

### `d_kv`

Occurrences: 2

Context: ...odel             key_value_proj_dim = self.config.d_kv             n_heads = self.config.num_heads      ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `d_model`

Occurrences: 19

Context: ...f.layer_norm = SwitchTransformersLayerNorm(config.d_model, eps=config.layer_norm_epsilon)         self.drop...

[View in documentation](modular_switch_transformers.py_docs.md)

### `decoder_attention_mask`

Occurrences: 4

Context: ...t_ids: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.BoolTensor] = None,         encod...

[View in documentation](modular_switch_transformers.py_docs.md)

### `decoder_attentions`

Occurrences: 2

Context: ...states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modular_switch_transformers.py_docs.md)

### `decoder_aux_loss`

Occurrences: 6

Context: ...loss = None         decoder_z_loss = None         decoder_aux_loss = None          if output_router_logits:         ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `decoder_config`

Occurrences: 9

Context: ... SwitchTransformersStack(encoder_config)          decoder_config = copy.deepcopy(config)         decoder_config.is...

[View in documentation](modular_switch_transformers.py_docs.md)

### `decoder_expert_indexes`

Occurrences: 2

Context: ..._step > 1:                 decoder_router_logits, decoder_expert_indexes = self._unpack_router_logits(decoder_outputs[-1])...

[View in documentation](modular_switch_transformers.py_docs.md)

### `decoder_hidden_states`

Occurrences: 2

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states,             decode...

[View in documentation](modular_switch_transformers.py_docs.md)

### `decoder_input_ids`

Occurrences: 6

Context: ...mask: Optional[torch.FloatTensor] = None,         decoder_input_ids: Optional[torch.LongTensor] = None,         decod...

[View in documentation](modular_switch_transformers.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 5

Context: ...ts_embeds: Optional[torch.Tensor] = None,         decoder_inputs_embeds: Optional[torch.Tensor] = None,         cache_pos...

[View in documentation](modular_switch_transformers.py_docs.md)

### `decoder_outputs`

Occurrences: 15

Context: ...       hidden_states = encoder_outputs[0]         decoder_outputs = self.decoder(             input_ids=decoder_inp...

[View in documentation](modular_switch_transformers.py_docs.md)

### `decoder_router_logits`

Occurrences: 5

Context: ...ons=decoder_outputs.cross_attentions,             decoder_router_logits=decoder_outputs.router_logits,             encode...

[View in documentation](modular_switch_transformers.py_docs.md)

### `decoder_router_probs`

Occurrences: 2

Context: ..._loss_func(decoder_router_logits)                 decoder_router_probs = nn.Softmax(dim=-1)(decoder_router_logits)      ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `decoder_sparse_step`

Occurrences: 2

Context: ...= config.is_decoder          sparse_step = config.decoder_sparse_step if self.is_decoder else config.encoder_sparse_ste...

[View in documentation](modular_switch_transformers.py_docs.md)

### `decoder_start_token_id`

Occurrences: 5

Context: ...)      def _shift_right(self, input_ids):         decoder_start_token_id = self.config.decoder_start_token_id         pad_...

[View in documentation](modular_switch_transformers.py_docs.md)

### `decoder_z_loss`

Occurrences: 6

Context: ...ss = None         encoder_aux_loss = None         decoder_z_loss = None         decoder_aux_loss = None          i...

[View in documentation](modular_switch_transformers.py_docs.md)

### `do_cross_attention`

Occurrences: 2

Context: ...ates, min=-clamp_value, max=clamp_value)          do_cross_attention = self.is_decoder and encoder_hidden_states is no...

[View in documentation](modular_switch_transformers.py_docs.md)

### `dropout_rate`

Occurrences: 2

Context: ...epsilon)         self.dropout = nn.Dropout(config.dropout_rate)      def forward(self, hidden_states, **kwargs):...

[View in documentation](modular_switch_transformers.py_docs.md)

### `embed_tokens`

Occurrences: 8

Context: ...g):         super().__init__(config)         self.embed_tokens = nn.Embedding(config.vocab_size, config.d_model)...

[View in documentation](modular_switch_transformers.py_docs.md)

### `empty_like`

Occurrences: 1

Context: ...ing some noise             hidden_states *= torch.empty_like(hidden_states).uniform_(1.0 - self.jitter_noise, ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `encoder_attention_mask`

Occurrences: 8

Context: ...None,         encoder_hidden_states=None,         encoder_attention_mask=None,         encoder_decoder_position_bias=None,...

[View in documentation](modular_switch_transformers.py_docs.md)

### `encoder_attentions`

Occurrences: 2

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,             encoder_r...

[View in documentation](modular_switch_transformers.py_docs.md)

### `encoder_aux_loss`

Occurrences: 6

Context: ...loss = None         encoder_z_loss = None         encoder_aux_loss = None         decoder_z_loss = None         deco...

[View in documentation](modular_switch_transformers.py_docs.md)

### `encoder_batch_size`

Occurrences: 2

Context: ...nd encoder_hidden_states is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_stat...

[View in documentation](modular_switch_transformers.py_docs.md)

### `encoder_config`

Occurrences: 14

Context: ...dding(config.vocab_size, config.d_model)          encoder_config = copy.deepcopy(config)         encoder_config.is...

[View in documentation](modular_switch_transformers.py_docs.md)

### `encoder_decoder_position_bias`

Occurrences: 4

Context: ...one,         encoder_attention_mask=None,         encoder_decoder_position_bias=None,         past_key_values=None,         use_c...

[View in documentation](modular_switch_transformers.py_docs.md)

### `encoder_expert_indexes`

Occurrences: 2

Context: ..._step > 1:                 encoder_router_logits, encoder_expert_indexes = self._unpack_router_logits(encoder_outputs[-1])...

[View in documentation](modular_switch_transformers.py_docs.md)

### `encoder_extended_attention_mask`

Occurrences: 3

Context: ...n_shape, device=inputs_embeds.device)             encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_ma...

[View in documentation](modular_switch_transformers.py_docs.md)

### `encoder_hidden_shape`

Occurrences: 2

Context: ...gth, _ = encoder_hidden_states.size()             encoder_hidden_shape = (encoder_batch_size, encoder_sequence_length)  ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `encoder_hidden_states`

Occurrences: 11

Context: ...on_mask=None,         position_bias=None,         encoder_hidden_states=None,         encoder_attention_mask=None,       ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 2

Context: ...logits=decoder_outputs.router_logits,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modular_switch_transformers.py_docs.md)

### `encoder_outputs`

Occurrences: 19

Context: ..._mask: Optional[torch.BoolTensor] = None,         encoder_outputs: Optional[tuple[tuple[torch.FloatTensor]]] = None...

[View in documentation](modular_switch_transformers.py_docs.md)

### `encoder_router_logits`

Occurrences: 5

Context: ...ttentions=encoder_outputs.attentions,             encoder_router_logits=encoder_outputs.router_logits,         )   @auto_...

[View in documentation](modular_switch_transformers.py_docs.md)

### `encoder_router_probs`

Occurrences: 2

Context: ..._loss_func(encoder_router_logits)                 encoder_router_probs = nn.Softmax(dim=-1)(encoder_router_logits)      ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...ates is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_states.size()             enc...

[View in documentation](modular_switch_transformers.py_docs.md)

### `encoder_sparse_step`

Occurrences: 2

Context: ...ecoder_sparse_step if self.is_decoder else config.encoder_sparse_step         config.num_layers = config.num_decoder_la...

[View in documentation](modular_switch_transformers.py_docs.md)

### `encoder_z_loss`

Occurrences: 6

Context: ...ead(sequence_output)          loss = None         encoder_z_loss = None         encoder_aux_loss = None         de...

[View in documentation](modular_switch_transformers.py_docs.md)

### `expert_capacity`

Occurrences: 4

Context: ...uted to their choice of expert until the expert's expert_capacity is reached. **There is no guarantee that each    ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `expert_capacity_mask`

Occurrences: 2

Context: ...ken routed to to the expert will overflow         expert_capacity_mask = token_priority <= self.expert_capacity         ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `expert_hit`

Occurrences: 2

Context: ...mask = selected_experts.permute(2, 1, 0)          expert_hit = torch.greater(expert_mask.sum(dim=(-1, -2)), 0)...

[View in documentation](modular_switch_transformers.py_docs.md)

### `expert_idx`

Occurrences: 3

Context: ..._mask.sum(dim=(-1, -2)), 0).nonzero()         for expert_idx in expert_hit:             idx, top_x = torch.whe...

[View in documentation](modular_switch_transformers.py_docs.md)

### `expert_index`

Occurrences: 7

Context: ...type).to(self.input_dtype)         router_logits, expert_index = torch.max(router_probs, dim=-1, keepdim=True)  ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `expert_indexes`

Occurrences: 2

Context: ...put[0].shape) > 1:                 router_logits, expert_indexes = router_output                 total_router_logi...

[View in documentation](modular_switch_transformers.py_docs.md)

### `expert_indices`

Occurrences: 9

Context: ...d_balancing_loss_func(router_probs: torch.Tensor, expert_indices: torch.Tensor) -> float:     r"""     Computes au...

[View in documentation](modular_switch_transformers.py_docs.md)

### `expert_mask`

Occurrences: 9

Context: ...expert_indices = expert_indices.unsqueeze(2)      expert_mask = torch.nn.functional.one_hot(expert_indices, num...

[View in documentation](modular_switch_transformers.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...                (sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=cache_position.dev...

[View in documentation](modular_switch_transformers.py_docs.md)

### `final_hidden_states`

Occurrences: 3

Context: ...ghts: torch.Tensor     ) -> torch.Tensor:         final_hidden_states = torch.zeros_like(hidden_states)         expert_...

[View in documentation](modular_switch_transformers.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...x=i                 )             )          self.final_layer_norm = SwitchTransformersLayerNorm(config.d_model, eps...

[View in documentation](modular_switch_transformers.py_docs.md)

### `flex_attention`

Occurrences: 3

Context: ...lex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modular_switch_transformers.py_docs.md)

### `forward`

Occurrences: 11

Context: ...pe = getattr(torch, config.router_dtype)      def forward(self, hidden_states: torch.Tensor) -> tuple[torch...

[View in documentation](modular_switch_transformers.py_docs.md)

### `forwarded_states`

Occurrences: 4

Context: ...f forward(self, hidden_states, **kwargs):         forwarded_states = self.layer_norm(hidden_states)         forwarde...

[View in documentation](modular_switch_transformers.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...  configuration. Check out the [`~PreTrainedModel.from_pretrained`] method to load the model weights.         is_sp...

[View in documentation](modular_switch_transformers.py_docs.md)

### `get_encoder`

Occurrences: 3

Context: ...der.set_input_embeddings(new_embeddings)      def get_encoder(self):         return self.encoder      @auto_doc...

[View in documentation](modular_switch_transformers.py_docs.md)

### `get_input_embeddings`

Occurrences: 3

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.shared      def set_in...

[View in documentation](modular_switch_transformers.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt make_flex_block_causal_mask   logger = logging.get_logger(__name__)   #####################################...

[View in documentation](modular_switch_transformers.py_docs.md)

### `get_max_cache_shape`

Occurrences: 1

Context: ...ache:             target_length = past_key_values.get_max_cache_shape()         else:             target_length = (    ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         i...

[View in documentation](modular_switch_transformers.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...pout_rate)         self.post_init()          self.gradient_checkpointing = False      @check_model_inputs()     def forwar...

[View in documentation](modular_switch_transformers.py_docs.md)

### `has_relative_attention_bias`

Occurrences: 5

Context: ...eckpointingLayer):     def __init__(self, config, has_relative_attention_bias=False, is_sparse=False, layer_idx: Optional[int] ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `hidden_dim`

Occurrences: 4

Context: ...`):                 (batch_size, sequence_length, hidden_dim) from which router probabilities are computed.   ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...pacity         self.classifier = nn.Linear(config.hidden_size, self.num_experts, bias=config.router_bias)      ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `hidden_states`

Occurrences: 67

Context: ...orch, config.router_dtype)      def forward(self, hidden_states: torch.Tensor) -> tuple[torch.Tensor, torch.Tenso...

[View in documentation](modular_switch_transformers.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...not None:             loss_fct = CrossEntropyLoss(ignore_index=-100)             # move labels to correct device...

[View in documentation](modular_switch_transformers.py_docs.md)

### `ignore_padding_tokens`

Occurrences: 1

Context: ...r_noise = config.router_jitter_noise         self.ignore_padding_tokens = config.router_ignore_padding_tokens         sel...

[View in documentation](modular_switch_transformers.py_docs.md)

### `index_add_`

Occurrences: 1

Context: ...top_x, idx, None]             final_hidden_states.index_add_(0, top_x, current_hidden_states.to(hidden_states....

[View in documentation](modular_switch_transformers.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...torch.nn import CrossEntropyLoss  from ... import initialization as init from ...cache_utils import Cache, Dynamic...

[View in documentation](modular_switch_transformers.py_docs.md)

### `initializer_factor`

Occurrences: 1

Context: ...alize the weights"""         factor = self.config.initializer_factor  # Used for testing weights initialization       ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `input`

Occurrences: 3

Context: ...  r"""         Computes router probabilities from input hidden states.          Args:             hidden_...

[View in documentation](modular_switch_transformers.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ack the output to the previous dtype         self.input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modular_switch_transformers.py_docs.md)

### `input_ids`

Occurrences: 19

Context: ...or * (d_model**-0.5))      def _shift_right(self, input_ids):         decoder_start_token_id = self.config.de...

[View in documentation](modular_switch_transformers.py_docs.md)

### `input_tensor`

Occurrences: 5

Context: ...n_mask: Union[torch.Tensor, "BlockMask"],         input_tensor: torch.Tensor,         cache_position: torch.Tens...

[View in documentation](modular_switch_transformers.py_docs.md)

### `inputs_embeds`

Occurrences: 25

Context: ...one,         encoder_attention_mask=None,         inputs_embeds=None,         past_key_values=None,         use_c...

[View in documentation](modular_switch_transformers.py_docs.md)

### `invert_attention_mask`

Occurrences: 1

Context: ...           encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_mask)         else:            ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...  # For SDPA, when possible, we will rely on its `is_causal` argument instead of its `attn_mask` argument, in...

[View in documentation](modular_switch_transformers.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...         using_compilable_cache = past_key_values.is_compileable if past_key_values is not None else False        ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `is_decoder`

Occurrences: 17

Context: ... = None):         super().__init__()         self.is_decoder = config.is_decoder         self.is_sparse = is_s...

[View in documentation](modular_switch_transformers.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ...ey_values is None:                 if self.config.is_encoder_decoder:                     past_key_values = EncoderDec...

[View in documentation](modular_switch_transformers.py_docs.md)

### `is_sparse`

Occurrences: 13

Context: ...ained`] method to load the model weights.         is_sparse (`bool`):             Whether the MLP layer is a ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `is_torch_flex_attn_available`

Occurrences: 2

Context: ...(     TransformersKwargs,     auto_docstring,     is_torch_flex_attn_available,     is_torchdynamo_compiling,     logging, ) fro...

[View in documentation](modular_switch_transformers.py_docs.md)

### `is_torchdynamo_compiling`

Occurrences: 2

Context: ..._docstring,     is_torch_flex_attn_available,     is_torchdynamo_compiling,     logging, ) from ...utils.generic import Outp...

[View in documentation](modular_switch_transformers.py_docs.md)

### `is_training`

Occurrences: 1

Context: ...y_values_length=past_seen_tokens,                 is_training=self.training,             ):                 ret...

[View in documentation](modular_switch_transformers.py_docs.md)

### `jitter_noise`

Occurrences: 4

Context: ...um_experts, bias=config.router_bias)         self.jitter_noise = config.router_jitter_noise         self.ignore_...

[View in documentation](modular_switch_transformers.py_docs.md)

### `key_value_length`

Occurrences: 4

Context: ...l 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape         `(batch_size, k...

[View in documentation](modular_switch_transformers.py_docs.md)

### `key_value_proj_dim`

Occurrences: 4

Context: ...        d_model = self.config.d_model             key_value_proj_dim = self.config.d_kv             n_heads = self.con...

[View in documentation](modular_switch_transformers.py_docs.md)

### `key_value_states`

Occurrences: 1

Context: ...](                 hidden_states,                 key_value_states=encoder_hidden_states,                 attention_...

[View in documentation](modular_switch_transformers.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_switch_transformers.py_docs.md)

### `layer_idx`

Occurrences: 6

Context: ...s_relative_attention_bias=False, is_sparse=False, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modular_switch_transformers.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...tes = self.dropout(inputs_embeds)          for i, layer_module in enumerate(self.block):             hidden_stat...

[View in documentation](modular_switch_transformers.py_docs.md)

### `layer_name`

Occurrences: 3

Context: ...utRecorder(SwitchTransformersAttention, index=-1, layer_name="layer.0"),         "cross_attentions": OutputRec...

[View in documentation](modular_switch_transformers.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...SwitchTransformersSparseMLP(config)          self.layer_norm = SwitchTransformersLayerNorm(config.d_model, eps...

[View in documentation](modular_switch_transformers.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 2

Context: ...hTransformersLayerNorm(config.d_model, eps=config.layer_norm_epsilon)         self.dropout = nn.Dropout(config.dropout...

[View in documentation](modular_switch_transformers.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...std=factor * 1.0)             if hasattr(module, "lm_head") and not self.config.tie_word_embeddings:       ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `lm_logits`

Occurrences: 5

Context: ...sequence_output * (self.model_dim**-0.5)          lm_logits = self.lm_head(sequence_output)          loss = N...

[View in documentation](modular_switch_transformers.py_docs.md)

### `load_balancing_loss_func`

Occurrences: 3

Context: ...m(z_loss) / (num_groups * tokens_per_group)   def load_balancing_loss_func(router_probs: torch.Tensor, expert_indices: torch...

[View in documentation](modular_switch_transformers.py_docs.md)

### `log_z`

Occurrences: 2

Context: ...ps, tokens_per_group, _ = router_logits.shape     log_z = torch.logsumexp(router_logits, dim=-1)     z_lo...

[View in documentation](modular_switch_transformers.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...s = 0          if labels is not None:             loss_fct = CrossEntropyLoss(ignore_index=-100)            ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `make_flex_block_causal_mask`

Occurrences: 2

Context: ...k      from ...integrations.flex_attention import make_flex_block_causal_mask   logger = logging.get_logger(__name__)   #######...

[View in documentation](modular_switch_transformers.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...ntiguous memory for in-place edit                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modular_switch_transformers.py_docs.md)

### `mask_seq_length`

Occurrences: 2

Context: ...e calculated via length of past cache             mask_seq_length = past_key_values_length + seq_length            ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...mask_length] = causal_mask[:, :, :, :mask_length].masked_fill(                     padding_mask, min_dtype     ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...abels by `pad_token_id`         shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)         ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `mesh_tensorflow`

Occurrences: 1

Context: ...esh/blob/fa19d69eafc9a482aff0b59ddd96b025c0cb207d/mesh_tensorflow/transformer/transformer.py#L586             seque...

[View in documentation](modular_switch_transformers.py_docs.md)

### `min_dtype`

Occurrences: 5

Context: ...hub.com/pytorch/pytorch/issues/110213             min_dtype = torch.finfo(dtype).min             causal_mask ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `mixtral`

Occurrences: 1

Context: ...TransformersSparseMLP(nn.Module):  # inherit from mixtral     def __init__(self, config: SwitchTransformers...

[View in documentation](modular_switch_transformers.py_docs.md)

### `model_dim`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.model_dim = config.d_model          self.shared = nn.Embedd...

[View in documentation](modular_switch_transformers.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_la...

[View in documentation](modular_switch_transformers.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ..._mask_utils import AttentionMaskConverter from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modular_switch_transformers.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     MoEModelOutput,     MoEModelOutputWi...

[View in documentation](modular_switch_transformers.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...eqMoEModelOutput,     Seq2SeqMoEOutput, ) from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modular_switch_transformers.py_docs.md)

### `n_heads`

Occurrences: 3

Context: ...key_value_proj_dim = self.config.d_kv             n_heads = self.config.num_heads             init.normal_(...

[View in documentation](modular_switch_transformers.py_docs.md)

### `new_embeddings`

Occurrences: 11

Context: ...n self.shared      def set_input_embeddings(self, new_embeddings):         self.shared = new_embeddings         se...

[View in documentation](modular_switch_transformers.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...         )          shifted_input_ids = input_ids.new_zeros(input_ids.shape)         shifted_input_ids[..., 1...

[View in documentation](modular_switch_transformers.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...modules = ["SwitchTransformersBlock"]      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modular_switch_transformers.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...index = torch.nn.functional.one_hot(expert_index, num_classes=self.num_experts)         token_priority = torch....

[View in documentation](modular_switch_transformers.py_docs.md)

### `num_decoder_layers`

Occurrences: 2

Context: ...er_sparse_step         config.num_layers = config.num_decoder_layers if self.is_decoder else config.num_layers        ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `num_experts`

Occurrences: 15

Context: ...put logits of shape [batch_size, sequence_length, num_experts]      Returns:         Scalar router z-loss.     ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `num_groups`

Occurrences: 2

Context: ...eturns:         Scalar router z-loss.     """     num_groups, tokens_per_group, _ = router_logits.shape     lo...

[View in documentation](modular_switch_transformers.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ...elf.config.d_kv             n_heads = self.config.num_heads             init.normal_(module.q.weight, mean=0....

[View in documentation](modular_switch_transformers.py_docs.md)

### `num_layers`

Occurrences: 4

Context: ...er else config.encoder_sparse_step         config.num_layers = config.num_decoder_layers if self.is_decoder el...

[View in documentation](modular_switch_transformers.py_docs.md)

### `one_hot`

Occurrences: 2

Context: ...squeeze(2)      expert_mask = torch.nn.functional.one_hot(expert_indices, num_experts)      # For a given t...

[View in documentation](modular_switch_transformers.py_docs.md)

### `output_attentions`

Occurrences: 3

Context: ...h.Tensor,         past_key_values: Cache,         output_attentions: bool = False,     ):         if self.config._att...

[View in documentation](modular_switch_transformers.py_docs.md)

### `output_router_logits`

Occurrences: 3

Context: ...abels: Optional[torch.LongTensor] = None,         output_router_logits: Optional[bool] = False,         cache_position: ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `pad_token_id`

Occurrences: 7

Context: ...n_id = self.config.decoder_start_token_id         pad_token_id = self.config.pad_token_id          if decoder_st...

[View in documentation](modular_switch_transformers.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...length = attention_mask.shape[-1]                 padding_mask = causal_mask[:, :, :, :mask_length] + attention_...

[View in documentation](modular_switch_transformers.py_docs.md)

### `past_key_values`

Occurrences: 35

Context: ...      encoder_decoder_position_bias=None,         past_key_values=None,         use_cache=False,         cache_posi...

[View in documentation](modular_switch_transformers.py_docs.md)

### `past_key_values_length`

Occurrences: 5

Context: ...place             past_key_values = None          past_key_values_length = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_switch_transformers.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...il         # to infer the attention mask.         past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_switch_transformers.py_docs.md)

### `position_bias`

Occurrences: 6

Context: ...dden_states,         attention_mask=None,         position_bias=None,         encoder_hidden_states=None,        ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...ut = nn.Dropout(config.dropout_rate)         self.post_init()          self.gradient_checkpointing = False   ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `prepare_decoder_input_ids_from_labels`

Occurrences: 1

Context: ..., torch.cat(total_expert_indexes, dim=1)      def prepare_decoder_input_ids_from_labels(self, labels: torch.Tensor):         return self....

[View in documentation](modular_switch_transformers.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import (     Transfor...

[View in documentation](modular_switch_transformers.py_docs.md)

### `query_length`

Occurrences: 3

Context: ... past_key_values=past_key_values,                 query_length=cache_position[-1] + 1,                 use_cache...

[View in documentation](modular_switch_transformers.py_docs.md)

### `relative_attention_bias`

Occurrences: 1

Context: ...tention_bias:                 init.normal_(module.relative_attention_bias.weight, mean=0.0, std=factor * ((d_model) ** -0.5...

[View in documentation](modular_switch_transformers.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 3

Context: ...oss_coef = config.router_z_loss_coef         self.router_aux_loss_coef = config.router_aux_loss_coef         self.post_i...

[View in documentation](modular_switch_transformers.py_docs.md)

### `router_bias`

Occurrences: 1

Context: ...config.hidden_size, self.num_experts, bias=config.router_bias)         self.jitter_noise = config.router_jitter...

[View in documentation](modular_switch_transformers.py_docs.md)

### `router_dtype`

Occurrences: 1

Context: ...tokens         self.dtype = getattr(torch, config.router_dtype)      def forward(self, hidden_states: torch.Tens...

[View in documentation](modular_switch_transformers.py_docs.md)

### `router_ignore_padding_tokens`

Occurrences: 1

Context: ...noise         self.ignore_padding_tokens = config.router_ignore_padding_tokens         self.dtype = getattr(torch, config.router...

[View in documentation](modular_switch_transformers.py_docs.md)

### `router_jitter_noise`

Occurrences: 1

Context: ...g.router_bias)         self.jitter_noise = config.router_jitter_noise         self.ignore_padding_tokens = config.route...

[View in documentation](modular_switch_transformers.py_docs.md)

### `router_logits`

Occurrences: 15

Context: ...########################   def router_z_loss_func(router_logits: torch.Tensor) -> float:     r"""     Compute the...

[View in documentation](modular_switch_transformers.py_docs.md)

### `router_output`

Occurrences: 3

Context: ... []         total_expert_indexes = []         for router_output in router_outputs:             if len(router_outp...

[View in documentation](modular_switch_transformers.py_docs.md)

### `router_outputs`

Occurrences: 2

Context: ...s,         )      def _unpack_router_logits(self, router_outputs):         total_router_logits = []         total_...

[View in documentation](modular_switch_transformers.py_docs.md)

### `router_prob_per_group_and_expert`

Occurrences: 2

Context: ...nd_expert = torch.mean(expert_mask, axis=-2)      router_prob_per_group_and_expert = torch.mean(router_probs, axis=-2)     return to...

[View in documentation](modular_switch_transformers.py_docs.md)

### `router_probabilities`

Occurrences: 1

Context: ...lities are computed.         Returns:             router_probabilities (`torch.Tensor`):                 Tensor of shape...

[View in documentation](modular_switch_transformers.py_docs.md)

### `router_probs`

Occurrences: 12

Context: ... tokens_per_group)   def load_balancing_loss_func(router_probs: torch.Tensor, expert_indices: torch.Tensor) -> f...

[View in documentation](modular_switch_transformers.py_docs.md)

### `router_z_loss_coef`

Occurrences: 3

Context: ...del, config.vocab_size, bias=False)          self.router_z_loss_coef = config.router_z_loss_coef         self.router_a...

[View in documentation](modular_switch_transformers.py_docs.md)

### `router_z_loss_func`

Occurrences: 3

Context: ...###########################################   def router_z_loss_func(router_logits: torch.Tensor) -> float:     r"""  ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `routing_weights`

Occurrences: 4

Context: ...es: torch.Tensor, selected_experts: torch.Tensor, routing_weights: torch.Tensor     ) -> torch.Tensor:         fina...

[View in documentation](modular_switch_transformers.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...      # using left padding. This is required by F.scaled_dot_product_attention memory-efficient attention path.             # De...

[View in documentation](modular_switch_transformers.py_docs.md)

### `selected_experts`

Occurrences: 4

Context: ...rward(         self, hidden_states: torch.Tensor, selected_experts: torch.Tensor, routing_weights: torch.Tensor     ...

[View in documentation](modular_switch_transformers.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...  cache_position,                 past_key_values.self_attention_cache                 if isinstance(past_key_values, En...

[View in documentation](modular_switch_transformers.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...self.embed_tokens(input_ids)          batch_size, seq_length = inputs_embeds.shape[:2]          if use_cache i...

[View in documentation](modular_switch_transformers.py_docs.md)

### `sequence_length`

Occurrences: 16

Context: ...):             Input logits of shape [batch_size, sequence_length, num_experts]      Returns:         Scalar router...

[View in documentation](modular_switch_transformers.py_docs.md)

### `sequence_output`

Occurrences: 4

Context: ...osition,             **kwargs,         )          sequence_output = decoder_outputs.last_hidden_state          if s...

[View in documentation](modular_switch_transformers.py_docs.md)

### `set_input_embeddings`

Occurrences: 8

Context: ...ddings(self):         return self.shared      def set_input_embeddings(self, new_embeddings):         self.shared = new_...

[View in documentation](modular_switch_transformers.py_docs.md)

### `shifted_input_ids`

Occurrences: 6

Context: ...docs for more information"             )          shifted_input_ids = input_ids.new_zeros(input_ids.shape)         sh...

[View in documentation](modular_switch_transformers.py_docs.md)

### `shifting`

Occurrences: 1

Context: ...ds is None:             # get decoder inputs from shifting lm labels to the right             decoder_input_...

[View in documentation](modular_switch_transformers.py_docs.md)

### `sparse_step`

Occurrences: 4

Context: ...     self.is_decoder = config.is_decoder          sparse_step = config.decoder_sparse_step if self.is_decoder e...

[View in documentation](modular_switch_transformers.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...    base_model_prefix = "switch_transformers"     supports_gradient_checkpointing = True     _can_compile_fullgraph = False     _no...

[View in documentation](modular_switch_transformers.py_docs.md)

### `switch_transformers`

Occurrences: 1

Context: ...SwitchTransformersConfig     base_model_prefix = "switch_transformers"     supports_gradient_checkpointing = True     _...

[View in documentation](modular_switch_transformers.py_docs.md)

### `target_length`

Occurrences: 8

Context: ...1]         if using_compilable_cache:             target_length = past_key_values.get_max_cache_shape()         e...

[View in documentation](modular_switch_transformers.py_docs.md)

### `tie_encoder_decoder`

Occurrences: 4

Context: ...r_config.use_cache = False         encoder_config.tie_encoder_decoder = False         self.encoder = SwitchTransformers...

[View in documentation](modular_switch_transformers.py_docs.md)

### `tie_word_embeddings`

Occurrences: 2

Context: ...if hasattr(module, "lm_head") and not self.config.tie_word_embeddings:                 init.normal_(module.lm_head.weig...

[View in documentation](modular_switch_transformers.py_docs.md)

### `token_priority`

Occurrences: 2

Context: ...pert_index, num_classes=self.num_experts)         token_priority = torch.cumsum(expert_index, dim=-2)         # ma...

[View in documentation](modular_switch_transformers.py_docs.md)

### `tokens_per_group`

Occurrences: 2

Context: ...    Scalar router z-loss.     """     num_groups, tokens_per_group, _ = router_logits.shape     log_z = torch.logsum...

[View in documentation](modular_switch_transformers.py_docs.md)

### `tokens_per_group_and_expert`

Occurrences: 2

Context: ...  expert_mask = expert_mask.to(torch.float32)     tokens_per_group_and_expert = torch.mean(expert_mask, axis=-2)      router_pr...

[View in documentation](modular_switch_transformers.py_docs.md)

### `top_x`

Occurrences: 4

Context: ...   for expert_idx in expert_hit:             idx, top_x = torch.where(expert_mask[expert_idx].squeeze(0))...

[View in documentation](modular_switch_transformers.py_docs.md)

### `torch`

Occurrences: 101

Context: ...t copy from typing import Optional, Union  import torch import torch.nn as nn from torch.nn import CrossE...

[View in documentation](modular_switch_transformers.py_docs.md)

### `torch.nn`

Occurrences: 5

Context: ...yping import Optional, Union  import torch import torch.nn as nn from torch.nn import CrossEntropyLoss  from...

[View in documentation](modular_switch_transformers.py_docs.md)

### `torch.nn.attention.flex_attention`

Occurrences: 1

Context: ...fig   if is_torch_flex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modular_switch_transformers.py_docs.md)

### `total_expert_indexes`

Occurrences: 3

Context: ...utputs):         total_router_logits = []         total_expert_indexes = []         for router_output in router_outputs:...

[View in documentation](modular_switch_transformers.py_docs.md)

### `total_router_logits`

Occurrences: 3

Context: ...pack_router_logits(self, router_outputs):         total_router_logits = []         total_expert_indexes = []         fo...

[View in documentation](modular_switch_transformers.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ch SwitchTransformers model."""  import copy from typing import Optional, Union  import torch import torch...

[View in documentation](modular_switch_transformers.py_docs.md)

### `use_cache`

Occurrences: 18

Context: ..._bias=None,         past_key_values=None,         use_cache=False,         cache_position=None,         **kwa...

[View in documentation](modular_switch_transformers.py_docs.md)

### `using_compilable_cache`

Occurrences: 3

Context: ...h() if past_key_values is not None else 0         using_compilable_cache = past_key_values.is_compileable if past_key_valu...

[View in documentation](modular_switch_transformers.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...)         self.embed_tokens = nn.Embedding(config.vocab_size, config.d_model)          self.is_decoder = confi...

[View in documentation](modular_switch_transformers.py_docs.md)

### `which`

Occurrences: 1

Context: ...   (batch_size, sequence_length, hidden_dim) from which router probabilities are computed.         Return...

[View in documentation](modular_switch_transformers.py_docs.md)

### `with`

Occurrences: 9

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modular_switch_transformers.py_docs.md)

### `z_loss`

Occurrences: 5

Context: ...og_z = torch.logsumexp(router_logits, dim=-1)     z_loss = log_z**2     return torch.sum(z_loss) / (num_gr...

[View in documentation](modular_switch_transformers.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...torch.Tensor:         final_hidden_states = torch.zeros_like(hidden_states)         expert_mask = selected_exp...

[View in documentation](modular_switch_transformers.py_docs.md)

