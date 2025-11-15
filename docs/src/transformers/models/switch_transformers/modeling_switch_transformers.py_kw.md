# Keywords: modeling_switch_transformers.py

**File**: `src/transformers/models/switch_transformers/modeling_switch_transformers.py`
**Keywords extracted**: 301

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `AttentionMaskConverter`

Occurrences: 3

Context: ...tionMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `BlockMask`

Occurrences: 2

Context: ...    from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_attention import m...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `BoolTensor`

Occurrences: 2

Context: ...e,         decoder_attention_mask: Optional[torch.BoolTensor] = None,         encoder_outputs: Optional[tuple[...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `Cache`

Occurrences: 4

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ... torch import torch.nn as nn from torch.nn import CrossEntropyLoss  from ... import initialization as init from ...a...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `DynamicCache`

Occurrences: 5

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `EncDecAttention`

Occurrences: 2

Context: ... = None):         super().__init__()         self.EncDecAttention = SwitchTransformersAttention(             config...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 5

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_switch_transformers.py_docs.md)

### `FloatTensor`

Occurrences: 10

Context: ...r] = None,         attention_mask: Optional[torch.FloatTensor] = None,         decoder_input_ids: Optional[torc...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...modeling_attn_mask_utils import Attention...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ntionMaskConverter from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     MoEModelOut...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...8 # Copyright 2022 SwitchTransformers Authors and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `LongTensor`

Occurrences: 8

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.F...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `Mesh`

Occurrences: 1

Context: ...x_distance=128):         """         Adapted from Mesh Tensorflow:         https://github.com/tensorflow...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `ModuleDict`

Occurrences: 1

Context: ...idden_states   class SwitchTransformersExperts(nn.ModuleDict):     def __init__(self, config: SwitchTransforme...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...elf.is_sparse = is_sparse         self.layer = nn.ModuleList()         self.layer.append(             SwitchTr...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `Optional`

Occurrences: 29

Context: ...ense.  import copy import math from typing import Optional, Union  import torch import torch.nn as nn from t...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `OutputRecorder`

Occurrences: 4

Context: ...ling,     logging, ) from ...utils.generic import OutputRecorder, can_return_tuple, check_model_inputs from .confi...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ...Seq2SeqMoEOutput, ) from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...r"""     Compute the router z-loss implemented in PyTorch.      The router z-loss was introduced in [Design...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `SelfAttention`

Occurrences: 2

Context: ... = None):         super().__init__()         self.SelfAttention = SwitchTransformersAttention(             config...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `SwitchTransformers`

Occurrences: 3

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2022 SwitchTransformers Authors and HuggingFace Inc. team. # # Licensed u...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `SwitchTransformersAttention`

Occurrences: 7

Context: ...t(forwarded_states)         return output   class SwitchTransformersAttention(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `SwitchTransformersBlock`

Occurrences: 5

Context: ... if we output them         return outputs   class SwitchTransformersBlock(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `SwitchTransformersConfig`

Occurrences: 12

Context: ...ts from .configuration_switch_transformers import SwitchTransformersConfig   if is_torch_flex_attn_available():     from tor...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `SwitchTransformersDenseActDense`

Occurrences: 4

Context: ...       return self.weight * hidden_states   class SwitchTransformersDenseActDense(nn.Module):     def __init__(self, config: Switch...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `SwitchTransformersEncoderModel`

Occurrences: 3

Context: ...odel, SwitchTransformersForConditionalGeneration, SwitchTransformersEncoderModel),         ):             init.normal_(module.shar...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `SwitchTransformersExperts`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class SwitchTransformersExperts(nn.ModuleDict):     def __init__(self, config: Sw...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `SwitchTransformersForConditionalGeneration`

Occurrences: 3

Context: ...    module,             (SwitchTransformersModel, SwitchTransformersForConditionalGeneration, SwitchTransformersEncoderModel),         ):     ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `SwitchTransformersLayerCrossAttention`

Occurrences: 2

Context: ... if we output them         return outputs   class SwitchTransformersLayerCrossAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `SwitchTransformersLayerFF`

Occurrences: 2

Context: ... hidden_dim)         return hidden_states   class SwitchTransformersLayerFF(nn.Module):     r"""     Switch Transformers Feed...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `SwitchTransformersLayerNorm`

Occurrences: 6

Context: ...router_probs, expert_index, router_logits   class SwitchTransformersLayerNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `SwitchTransformersLayerSelfAttention`

Occurrences: 2

Context: ... + (attn_weights,)         return outputs   class SwitchTransformersLayerSelfAttention(nn.Module):     def __init__(self, config, has_re...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `SwitchTransformersModel`

Occurrences: 3

Context: ...elif isinstance(             module,             (SwitchTransformersModel, SwitchTransformersForConditionalGeneration, Swit...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `SwitchTransformersPreTrainedModel`

Occurrences: 6

Context: ...     return hidden_states   @auto_docstring class SwitchTransformersPreTrainedModel(PreTrainedModel):     config: SwitchTransformersC...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `SwitchTransformersSparseMLP`

Occurrences: 4

Context: ...type))         return final_hidden_states   class SwitchTransformersSparseMLP(nn.Module):  # inherit from mixtral     def __ini...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `SwitchTransformersStack`

Occurrences: 6

Context: ...ken_id)          return shifted_input_ids   class SwitchTransformersStack(SwitchTransformersPreTrainedModel):     _can_reco...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `SwitchTransformersTop1Router`

Occurrences: 5

Context: ...k   logger = logging.get_logger(__name__)   class SwitchTransformersTop1Router(nn.Module):     """     Router using tokens choos...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `TransformersKwargs`

Occurrences: 5

Context: ...ng_utils import Unpack from ...utils import (     TransformersKwargs,     auto_docstring,     is_torch_flex_attn_avail...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `Unpack`

Occurrences: 5

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import (     TransformersKwargs,   ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...decoder_start_token_id is None:             raise ValueError(                 "self.model.config.decoder_start...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `__init__`

Occurrences: 28

Context: ...rt receives at least one token.      """      def __init__(self, config: SwitchTransformersConfig):         ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...TransformersBlock"]      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `_prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 2

Context: ...causal mask here (4D).         causal_mask = self._prepare_4d_causal_attention_mask_with_cache_position(             attention_mask,             sequence...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `_relative_position_bucket`

Occurrences: 2

Context: ..._checkpointing = False      @staticmethod     def _relative_position_bucket(relative_position, bidirectional=True, num_bucket...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `_shift_right`

Occurrences: 3

Context: ... mean=0.0, std=factor * (d_model**-0.5))      def _shift_right(self, input_ids):         decoder_start_token_id ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `_unpack_router_logits`

Occurrences: 3

Context: ...oder_router_logits, encoder_expert_indexes = self._unpack_router_logits(encoder_outputs[-1])                 encoder_z_lo...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `_update_causal_mask`

Occurrences: 2

Context: ...config.is_decoder:             causal_mask = self._update_causal_mask(                 attention_mask,                 ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `attention_mask`

Occurrences: 49

Context: ...ard(         self,         hidden_states,         attention_mask=None,         position_bias=None,         past_ke...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `attention_output`

Occurrences: 6

Context: ...n_states = self.layer_norm(hidden_states)         attention_output = self.SelfAttention(             normed_hidden_s...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ... rely on its `is_causal` argument instead of its `attn_mask` argument, in         # order to dispatch on Flas...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `attn_output`

Occurrences: 8

Context: ... p=self.dropout, training=self.training)          attn_output = torch.matmul(attn_weights, value_states)       ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `attn_weights`

Occurrences: 5

Context: ...ch_size, n_heads, seq_length, key_length)         attn_weights = nn.functional.softmax(scores.float(), dim=-1).t...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `auto_docstring`

Occurrences: 7

Context: ...rom ...utils import (     TransformersKwargs,     auto_docstring,     is_torch_flex_attn_available,     is_torchdy...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `aux_loss`

Occurrences: 2

Context: ...(encoder_z_loss + decoder_z_loss)                 aux_loss = self.router_aux_loss_coef * (encoder_aux_loss +...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...dModel):     config: SwitchTransformersConfig     base_model_prefix = "switch_transformers"     supports_gradient_che...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `batch_size`

Occurrences: 28

Context: ... hidden_states (`torch.Tensor`):                 (batch_size, sequence_length, hidden_dim) from which router p...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `cache`

Occurrences: 10

Context: ...can subsequently re-use all key/value_states from cache                 curr_past_key_values = past_key_v...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `cache_position`

Occurrences: 43

Context: ...bias(self, query_length, key_length, device=None, cache_position=None):         """Compute binned relative positio...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ...g, ) from ...utils.generic import OutputRecorder, can_return_tuple, check_model_inputs from .configuration_switch_tr...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `causal_mask`

Occurrences: 28

Context: ...             if mask is not None:                 causal_mask = mask[:, :, :, : key_states.shape[-2]]          ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `check_model_inputs`

Occurrences: 3

Context: ....generic import OutputRecorder, can_return_tuple, check_model_inputs from .configuration_switch_transformers import Sw...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `clamp_value`

Occurrences: 9

Context: ...and torch.isinf(hidden_states).any():             clamp_value = torch.finfo(hidden_states.dtype).max - 1000    ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `compute_bias`

Occurrences: 2

Context: ...f_large)         return relative_buckets      def compute_bias(self, query_length, key_length, device=None, cach...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `configuration_switch_transformers`

Occurrences: 1

Context: ...order, can_return_tuple, check_model_inputs from .configuration_switch_transformers import SwitchTransformersConfig   if is_torch_fle...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `context_position`

Occurrences: 3

Context: ...ce         if cache_position is None:             context_position = torch.arange(query_length, dtype=torch.long, de...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `copy`

Occurrences: 8

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `cross_attentions`

Occurrences: 6

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_states = curr_past_key_values.lay...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...e all key/value_states from cache                 curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `current_hidden_states`

Occurrences: 2

Context: ....reshape(-1, hidden_states.shape[-1])             current_hidden_states = self[f"expert_{expert_idx[0]}"](current_state) ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `current_state`

Occurrences: 2

Context: ...e(expert_mask[expert_idx].squeeze(0))             current_state = hidden_states[None, top_x].reshape(-1, hidden_s...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = key_value_states if is_cross_attention else hid...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...expert) * (num_experts**2)   @auto_docstring(     custom_intro="""     SWITCH_TRANSFORMERS Model with a `languag...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `d_ff`

Occurrences: 3

Context: ...       self.wi = nn.Linear(config.d_model, config.d_ff, bias=False)         self.wo = nn.Linear(config.d...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `d_kv`

Occurrences: 3

Context: ....d_model         self.key_value_proj_dim = config.d_kv         self.n_heads = config.num_heads         s...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `d_model`

Occurrences: 29

Context: ...r().__init__()         self.wi = nn.Linear(config.d_model, config.d_ff, bias=False)         self.wo = nn.Li...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `decoder_attention_mask`

Occurrences: 4

Context: ...t_ids: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.BoolTensor] = None,         encod...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `decoder_attentions`

Occurrences: 2

Context: ...states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `decoder_aux_loss`

Occurrences: 6

Context: ...loss = None         decoder_z_loss = None         decoder_aux_loss = None          if output_router_logits:         ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `decoder_config`

Occurrences: 9

Context: ... SwitchTransformersStack(encoder_config)          decoder_config = copy.deepcopy(config)         decoder_config.is...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `decoder_expert_indexes`

Occurrences: 2

Context: ..._step > 1:                 decoder_router_logits, decoder_expert_indexes = self._unpack_router_logits(decoder_outputs[-1])...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `decoder_hidden_states`

Occurrences: 2

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states,             decode...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `decoder_input_ids`

Occurrences: 6

Context: ...mask: Optional[torch.FloatTensor] = None,         decoder_input_ids: Optional[torch.LongTensor] = None,         decod...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 5

Context: ...ts_embeds: Optional[torch.Tensor] = None,         decoder_inputs_embeds: Optional[torch.Tensor] = None,         cache_pos...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `decoder_outputs`

Occurrences: 15

Context: ...       hidden_states = encoder_outputs[0]         decoder_outputs = self.decoder(             input_ids=decoder_inp...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `decoder_router_logits`

Occurrences: 5

Context: ...ons=decoder_outputs.cross_attentions,             decoder_router_logits=decoder_outputs.router_logits,             encode...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `decoder_router_probs`

Occurrences: 2

Context: ..._loss_func(decoder_router_logits)                 decoder_router_probs = nn.Softmax(dim=-1)(decoder_router_logits)      ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `decoder_sparse_step`

Occurrences: 2

Context: ...= config.is_decoder          sparse_step = config.decoder_sparse_step if self.is_decoder else config.encoder_sparse_ste...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `decoder_start_token_id`

Occurrences: 5

Context: ...)      def _shift_right(self, input_ids):         decoder_start_token_id = self.config.decoder_start_token_id         pad_...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `decoder_z_loss`

Occurrences: 6

Context: ...ss = None         encoder_aux_loss = None         decoder_z_loss = None         decoder_aux_loss = None          i...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `dense_act_fn`

Occurrences: 1

Context: ...ig.dropout_rate)         self.act = ACT2FN[config.dense_act_fn]      def forward(self, hidden_states):         h...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `do_cross_attention`

Occurrences: 2

Context: ...ates, min=-clamp_value, max=clamp_value)          do_cross_attention = self.is_decoder and encoder_hidden_states is no...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `dropout_rate`

Occurrences: 6

Context: ...s=False)         self.dropout = nn.Dropout(config.dropout_rate)         self.act = ACT2FN[config.dense_act_fn]  ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `embed_tokens`

Occurrences: 8

Context: ...g):         super().__init__(config)         self.embed_tokens = nn.Embedding(config.vocab_size, config.d_model)...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `empty_like`

Occurrences: 1

Context: ...ing some noise             hidden_states *= torch.empty_like(hidden_states).uniform_(1.0 - self.jitter_noise, ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `encoder_attention_mask`

Occurrences: 8

Context: ...None,         encoder_hidden_states=None,         encoder_attention_mask=None,         encoder_decoder_position_bias=None,...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `encoder_attentions`

Occurrences: 2

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,             encoder_r...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `encoder_aux_loss`

Occurrences: 6

Context: ...loss = None         encoder_z_loss = None         encoder_aux_loss = None         decoder_z_loss = None         deco...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `encoder_batch_size`

Occurrences: 2

Context: ...nd encoder_hidden_states is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_stat...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `encoder_config`

Occurrences: 14

Context: ...dding(config.vocab_size, config.d_model)          encoder_config = copy.deepcopy(config)         encoder_config.is...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `encoder_decoder_position_bias`

Occurrences: 4

Context: ...one,         encoder_attention_mask=None,         encoder_decoder_position_bias=None,         past_key_values=None,         use_c...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `encoder_expert_indexes`

Occurrences: 2

Context: ..._step > 1:                 encoder_router_logits, encoder_expert_indexes = self._unpack_router_logits(encoder_outputs[-1])...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `encoder_extended_attention_mask`

Occurrences: 3

Context: ...n_shape, device=inputs_embeds.device)             encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_ma...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `encoder_hidden_shape`

Occurrences: 2

Context: ...gth, _ = encoder_hidden_states.size()             encoder_hidden_shape = (encoder_batch_size, encoder_sequence_length)  ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `encoder_hidden_states`

Occurrences: 11

Context: ...on_mask=None,         position_bias=None,         encoder_hidden_states=None,         encoder_attention_mask=None,       ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 2

Context: ...logits=decoder_outputs.router_logits,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `encoder_outputs`

Occurrences: 19

Context: ..._mask: Optional[torch.BoolTensor] = None,         encoder_outputs: Optional[tuple[tuple[torch.FloatTensor]]] = None...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `encoder_router_logits`

Occurrences: 5

Context: ...ttentions=encoder_outputs.attentions,             encoder_router_logits=encoder_outputs.router_logits,         )   ######...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `encoder_router_probs`

Occurrences: 2

Context: ..._loss_func(encoder_router_logits)                 encoder_router_probs = nn.Softmax(dim=-1)(encoder_router_logits)      ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...ates is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_states.size()             enc...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `encoder_sparse_step`

Occurrences: 2

Context: ...ecoder_sparse_step if self.is_decoder else config.encoder_sparse_step         config.num_layers = config.num_decoder_la...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `encoder_z_loss`

Occurrences: 6

Context: ...ead(sequence_output)          loss = None         encoder_z_loss = None         encoder_aux_loss = None         de...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `expert_capacity`

Occurrences: 4

Context: ...uted to their choice of expert until the expert's expert_capacity is reached. **There is no guarantee that each    ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `expert_capacity_mask`

Occurrences: 2

Context: ...ken routed to to the expert will overflow         expert_capacity_mask = token_priority <= self.expert_capacity         ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `expert_hit`

Occurrences: 2

Context: ...mask = selected_experts.permute(2, 1, 0)          expert_hit = torch.greater(expert_mask.sum(dim=(-1, -2)), 0)...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `expert_idx`

Occurrences: 3

Context: ..._mask.sum(dim=(-1, -2)), 0).nonzero()         for expert_idx in expert_hit:             idx, top_x = torch.whe...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `expert_index`

Occurrences: 7

Context: ...type).to(self.input_dtype)         router_logits, expert_index = torch.max(router_probs, dim=-1, keepdim=True)  ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `expert_indexes`

Occurrences: 2

Context: ...put[0].shape) > 1:                 router_logits, expert_indexes = router_output                 total_router_logi...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `expert_indices`

Occurrences: 9

Context: ...d_balancing_loss_func(router_probs: torch.Tensor, expert_indices: torch.Tensor) -> float:     r"""     Computes au...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `expert_mask`

Occurrences: 9

Context: ..._states = torch.zeros_like(hidden_states)         expert_mask = selected_experts.permute(2, 1, 0)          expe...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...                (sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=cache_position.dev...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `final_hidden_states`

Occurrences: 3

Context: ...ghts: torch.Tensor     ) -> torch.Tensor:         final_hidden_states = torch.zeros_like(hidden_states)         expert_...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...x=i                 )             )          self.final_layer_norm = SwitchTransformersLayerNorm(config.d_model, eps...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `flex_attention`

Occurrences: 3

Context: ...lex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `forward`

Occurrences: 17

Context: ...pe = getattr(torch, config.router_dtype)      def forward(self, hidden_states: torch.Tensor) -> tuple[torch...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `forwarded_states`

Occurrences: 4

Context: ...f forward(self, hidden_states, **kwargs):         forwarded_states = self.layer_norm(hidden_states)         forwarde...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...  configuration. Check out the [`~PreTrainedModel.from_pretrained`] method to load the model weights.         is_sp...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `full_like`

Occurrences: 1

Context: ...in(             relative_position_if_large, torch.full_like(relative_position_if_large, num_buckets - 1)     ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `get_encoder`

Occurrences: 3

Context: ...der.set_input_embeddings(new_embeddings)      def get_encoder(self):         return self.encoder      @auto_doc...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `get_input_embeddings`

Occurrences: 3

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.shared      def set_in...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt make_flex_block_causal_mask   logger = logging.get_logger(__name__)   class SwitchTransformersTop1Router(nn...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `get_max_cache_shape`

Occurrences: 1

Context: ...ache:             target_length = past_key_values.get_max_cache_shape()         else:             target_length = (    ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         i...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...ttention_num_buckets, self.n_heads)          self.gradient_checkpointing = False      @staticmethod     def _relative_posi...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `has_relative_attention_bias`

Occurrences: 14

Context: ...        config: SwitchTransformersConfig,         has_relative_attention_bias=False,         layer_idx: Optional[int] = None,  ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `hidden_dim`

Occurrences: 4

Context: ...`):                 (batch_size, sequence_length, hidden_dim) from which router probabilities are computed.   ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ...pacity         self.classifier = nn.Linear(config.hidden_size, self.num_experts, bias=config.router_bias)      ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `hidden_states`

Occurrences: 99

Context: ...orch, config.router_dtype)      def forward(self, hidden_states: torch.Tensor) -> tuple[torch.Tensor, torch.Tenso...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...not None:             loss_fct = CrossEntropyLoss(ignore_index=-100)             # move labels to correct device...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `ignore_padding_tokens`

Occurrences: 1

Context: ...r_noise = config.router_jitter_noise         self.ignore_padding_tokens = config.router_ignore_padding_tokens         sel...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `index_add_`

Occurrences: 1

Context: ...top_x, idx, None]             final_hidden_states.index_add_(0, top_x, current_hidden_states.to(hidden_states....

[View in documentation](modeling_switch_transformers.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...torch.nn import CrossEntropyLoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_switch_transformers.py_docs.md)

### `initializer_factor`

Occurrences: 1

Context: ...alize the weights"""         factor = self.config.initializer_factor  # Used for testing weights initialization       ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `inner_dim`

Occurrences: 6

Context: ...  self.dropout = config.dropout_rate         self.inner_dim = self.n_heads * self.key_value_proj_dim         ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `input`

Occurrences: 3

Context: ...  r"""         Computes router probabilities from input hidden states.          Args:             hidden_...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ack the output to the previous dtype         self.input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `input_ids`

Occurrences: 19

Context: ...or * (d_model**-0.5))      def _shift_right(self, input_ids):         decoder_start_token_id = self.config.de...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `input_tensor`

Occurrences: 5

Context: ...n_mask: Union[torch.Tensor, "BlockMask"],         input_tensor: torch.Tensor,         cache_position: torch.Tens...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `inputs_embeds`

Occurrences: 25

Context: ...one,         encoder_attention_mask=None,         inputs_embeds=None,         past_key_values=None,         use_c...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `invert_attention_mask`

Occurrences: 1

Context: ...           encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_mask)         else:            ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...  # For SDPA, when possible, we will rely on its `is_causal` argument instead of its `attn_mask` argument, in...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...         using_compilable_cache = past_key_values.is_compileable if past_key_values is not None else False        ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `is_cross_attention`

Occurrences: 6

Context: ...s a cross-attention layer for the decoder         is_cross_attention = key_value_states is not None          query_sta...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `is_decoder`

Occurrences: 21

Context: ...e,     ):         super().__init__()         self.is_decoder = config.is_decoder         self.has_relative_att...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ...ey_values is None:                 if self.config.is_encoder_decoder:                     past_key_values = EncoderDec...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `is_small`

Occurrences: 2

Context: ...ions         max_exact = num_buckets // 2         is_small = relative_position < max_exact          # The ot...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `is_sparse`

Occurrences: 13

Context: ...ained`] method to load the model weights.         is_sparse (`bool`):             Whether the MLP layer is a ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `is_torch_flex_attn_available`

Occurrences: 2

Context: ...(     TransformersKwargs,     auto_docstring,     is_torch_flex_attn_available,     is_torchdynamo_compiling,     logging, ) fro...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `is_torchdynamo_compiling`

Occurrences: 2

Context: ..._docstring,     is_torch_flex_attn_available,     is_torchdynamo_compiling,     logging, ) from ...utils.generic import Outp...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `is_training`

Occurrences: 1

Context: ...y_values_length=past_seen_tokens,                 is_training=self.training,             ):                 ret...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ... used. Otherwise we'll get `DynamicCache`         is_updated = False         if isinstance(past_key_values, En...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `jitter_noise`

Occurrences: 4

Context: ...um_experts, bias=config.router_bias)         self.jitter_noise = config.router_jitter_noise         self.ignore_...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `key_length`

Occurrences: 12

Context: ...buckets      def compute_bias(self, query_length, key_length, device=None, cache_position=None):         """Co...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `key_states`

Occurrences: 10

Context: ...        # reuse k,v, cross_attentions             key_states = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `key_value_length`

Occurrences: 4

Context: ...l 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape         `(batch_size, k...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `key_value_proj_dim`

Occurrences: 9

Context: ...       self.d_model = config.d_model         self.key_value_proj_dim = config.d_kv         self.n_heads = config.num_h...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `key_value_states`

Occurrences: 10

Context: ...        hidden_states,         mask=None,         key_value_states=None,         position_bias=None,         past_ke...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `layer_idx`

Occurrences: 23

Context: ...       has_relative_attention_bias=False,         layer_idx: Optional[int] = None,     ):         super().__i...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...tes = self.dropout(inputs_embeds)          for i, layer_module in enumerate(self.block):             hidden_stat...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `layer_name`

Occurrences: 3

Context: ...utRecorder(SwitchTransformersAttention, index=-1, layer_name="layer.0"),         "cross_attentions": OutputRec...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `layer_norm`

Occurrences: 7

Context: ...den_states):         # SWITCH_TRANSFORMERS uses a layer_norm which only scales and doesn't shift, which is als...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 4

Context: ...hTransformersLayerNorm(config.d_model, eps=config.layer_norm_epsilon)         self.dropout = nn.Dropout(config.dropout...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `layer_output`

Occurrences: 2

Context: ... cache_position=cache_position,         )         layer_output = hidden_states + self.dropout(attention_output[0...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...std=factor * 1.0)             if hasattr(module, "lm_head") and not self.config.tie_word_embeddings:       ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `lm_logits`

Occurrences: 5

Context: ...sequence_output * (self.model_dim**-0.5)          lm_logits = self.lm_head(sequence_output)          loss = N...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `load_balancing_loss_func`

Occurrences: 3

Context: ...m(z_loss) / (num_groups * tokens_per_group)   def load_balancing_loss_func(router_probs: torch.Tensor, expert_indices: torch...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `log_z`

Occurrences: 2

Context: ...ps, tokens_per_group, _ = router_logits.shape     log_z = torch.logsumexp(router_logits, dim=-1)     z_lo...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...s = 0          if labels is not None:             loss_fct = CrossEntropyLoss(ignore_index=-100)            ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `make_flex_block_causal_mask`

Occurrences: 2

Context: ...k      from ...integrations.flex_attention import make_flex_block_causal_mask   logger = logging.get_logger(__name__)   class S...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...ntiguous memory for in-place edit                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `mask_seq_length`

Occurrences: 2

Context: ...e calculated via length of past cache             mask_seq_length = past_key_values_length + seq_length            ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...mask_length] = causal_mask[:, :, :, :mask_length].masked_fill(                     padding_mask, min_dtype     ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...abels by `pad_token_id`         shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)         ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `math`

Occurrences: 2

Context: ...imitations under the License.  import copy import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `max_distance`

Occurrences: 7

Context: ...ive_position, bidirectional=True, num_buckets=32, max_distance=128):         """         Adapted from Mesh Tenso...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `max_exact`

Occurrences: 6

Context: ...ets are for exact increments in positions         max_exact = num_buckets // 2         is_small = relative_po...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `memory_position`

Occurrences: 3

Context: ...tion. The relative position is defined as         memory_position - query_position, i.e. the distance in tokens fro...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `mesh_tensorflow`

Occurrences: 2

Context: ...esh/blob/0cb87fe07da627bf0b7e60475d59f95ed6b5be3d/mesh_tensorflow/transformer/transformer_layers.py#L593          T...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `min_dtype`

Occurrences: 5

Context: ...hub.com/pytorch/pytorch/issues/110213             min_dtype = torch.finfo(dtype).min             causal_mask ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `mixtral`

Occurrences: 1

Context: ...TransformersSparseMLP(nn.Module):  # inherit from mixtral     def __init__(self, config: SwitchTransformers...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `model_dim`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.model_dim = config.d_model          self.shared = nn.Embedd...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_la...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ..._mask_utils import AttentionMaskConverter from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     MoEModelOutput,     MoEModelOutputWi...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...eqMoEModelOutput,     Seq2SeqMoEOutput, ) from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `modular_switch_transformers`

Occurrences: 2

Context: ... from src/transformers/models/switch_transformers/modular_switch_transformers.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `n_heads`

Occurrences: 11

Context: ...elf.key_value_proj_dim = config.d_kv         self.n_heads = config.num_heads         self.dropout = config....

[View in documentation](modeling_switch_transformers.py_docs.md)

### `new_embeddings`

Occurrences: 11

Context: ...n self.shared      def set_input_embeddings(self, new_embeddings):         self.shared = new_embeddings         se...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...         )          shifted_input_ids = input_ids.new_zeros(input_ids.shape)         shifted_input_ids[..., 1...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...modules = ["SwitchTransformersBlock"]      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `normed_hidden_states`

Occurrences: 4

Context: ...alse,         cache_position=None,     ):         normed_hidden_states = self.layer_norm(hidden_states)         attentio...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `num_buckets`

Occurrences: 9

Context: ...ion_bucket(relative_position, bidirectional=True, num_buckets=32, max_distance=128):         """         Adapte...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...index = torch.nn.functional.one_hot(expert_index, num_classes=self.num_experts)         token_priority = torch....

[View in documentation](modeling_switch_transformers.py_docs.md)

### `num_decoder_layers`

Occurrences: 2

Context: ...er_sparse_step         config.num_layers = config.num_decoder_layers if self.is_decoder else config.num_layers        ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `num_experts`

Occurrences: 15

Context: ...sConfig):         super().__init__()         self.num_experts = config.num_experts         self.expert_capacity...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `num_groups`

Occurrences: 2

Context: ...eturns:         Scalar router z-loss.     """     num_groups, tokens_per_group, _ = router_logits.shape     lo...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `num_heads`

Occurrences: 6

Context: ...j_dim = config.d_kv         self.n_heads = config.num_heads         self.dropout = config.dropout_rate       ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `num_layers`

Occurrences: 4

Context: ...er else config.encoder_sparse_step         config.num_layers = config.num_decoder_layers if self.is_decoder el...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `one_hot`

Occurrences: 2

Context: ...=True)         expert_index = torch.nn.functional.one_hot(expert_index, num_classes=self.num_experts)      ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `output_attentions`

Occurrences: 11

Context: ...ery_length=None,         use_cache=False,         output_attentions=False,         cache_position=None,     ):       ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `output_router_logits`

Occurrences: 3

Context: ...abels: Optional[torch.LongTensor] = None,         output_router_logits: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `pad_token_id`

Occurrences: 7

Context: ...n_id = self.config.decoder_start_token_id         pad_token_id = self.config.pad_token_id          if decoder_st...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...length = attention_mask.shape[-1]                 padding_mask = causal_mask[:, :, :, :mask_length] + attention_...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `past_key_values`

Occurrences: 51

Context: ..._states=None,         position_bias=None,         past_key_values=None,         query_length=None,         use_cach...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `past_key_values_length`

Occurrences: 5

Context: ...place             past_key_values = None          past_key_values_length = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...il         # to infer the attention mask.         past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `position_bias`

Occurrences: 23

Context: ...mask=None,         key_value_states=None,         position_bias=None,         past_key_values=None,         query...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `position_bias_masked`

Occurrences: 2

Context: ...ition_bias = position_bias + causal_mask          position_bias_masked = position_bias         scores += position_bias_m...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...ut = nn.Dropout(config.dropout_rate)         self.post_init()          self.gradient_checkpointing = False   ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `prepare_decoder_input_ids_from_labels`

Occurrences: 1

Context: ..., torch.cat(total_expert_indexes, dim=1)      def prepare_decoder_input_ids_from_labels(self, labels: torch.Tensor):         return self....

[View in documentation](modeling_switch_transformers.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import (     Transfor...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `query_length`

Occurrences: 15

Context: ...turn relative_buckets      def compute_bias(self, query_length, key_length, device=None, cache_position=None):  ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `query_position`

Occurrences: 1

Context: ... position is defined as         memory_position - query_position, i.e. the distance in tokens from the attending p...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `query_states`

Occurrences: 5

Context: ...attention = key_value_states is not None          query_states = self.q(hidden_states)         query_states = qu...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `real_seq_length`

Occurrences: 2

Context: ...eal length of queries (aka with past)             real_seq_length = query_length if query_length is not None else c...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `relative_attention_bias`

Occurrences: 4

Context: ...elf.has_relative_attention_bias:             self.relative_attention_bias = nn.Embedding(self.relative_attention_num_bucket...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `relative_attention_max_distance`

Occurrences: 3

Context: ...onfig.relative_attention_num_buckets         self.relative_attention_max_distance = config.relative_attention_max_distance         ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `relative_attention_num_buckets`

Occurrences: 4

Context: ...n_bias = has_relative_attention_bias         self.relative_attention_num_buckets = config.relative_attention_num_buckets         s...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `relative_buckets`

Occurrences: 4

Context: ...in the range [0, num_buckets)         """         relative_buckets = 0         if bidirectional:             num_buc...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `relative_position`

Occurrences: 16

Context: ...  @staticmethod     def _relative_position_bucket(relative_position, bidirectional=True, num_buckets=32, max_distance...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `relative_position_bucket`

Occurrences: 2

Context: ...ition  # shape (query_length, key_length)         relative_position_bucket = self._relative_position_bucket(             rel...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `relative_position_if_large`

Occurrences: 5

Context: ...gger bins in positions up to max_distance         relative_position_if_large = max_exact + (             torch.log(relative_po...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `relative_positions`

Occurrences: 1

Context: ...e_position and larger buckets for larger absolute relative_positions. All relative         positions >=max_distance ma...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ... self.training:                     position_bias.requires_grad = True             else:                 position...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 3

Context: ...oss_coef = config.router_z_loss_coef         self.router_aux_loss_coef = config.router_aux_loss_coef         self.post_i...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `router_bias`

Occurrences: 1

Context: ...config.hidden_size, self.num_experts, bias=config.router_bias)         self.jitter_noise = config.router_jitter...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `router_dtype`

Occurrences: 1

Context: ...tokens         self.dtype = getattr(torch, config.router_dtype)      def forward(self, hidden_states: torch.Tens...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `router_ignore_padding_tokens`

Occurrences: 1

Context: ...noise         self.ignore_padding_tokens = config.router_ignore_padding_tokens         self.dtype = getattr(torch, config.router...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `router_jitter_noise`

Occurrences: 1

Context: ...g.router_bias)         self.jitter_noise = config.router_jitter_noise         self.ignore_padding_tokens = config.route...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `router_logits`

Occurrences: 15

Context: .... Used for routing tokens to experts.             router_logits (`torch.Tensor`):                 Logits tensor o...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `router_output`

Occurrences: 3

Context: ... []         total_expert_indexes = []         for router_output in router_outputs:             if len(router_outp...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `router_outputs`

Occurrences: 2

Context: ...s,         )      def _unpack_router_logits(self, router_outputs):         total_router_logits = []         total_...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `router_prob_per_group_and_expert`

Occurrences: 2

Context: ...nd_expert = torch.mean(expert_mask, axis=-2)      router_prob_per_group_and_expert = torch.mean(router_probs, axis=-2)     return to...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `router_probabilities`

Occurrences: 1

Context: ...lities are computed.         Returns:             router_probabilities (`torch.Tensor`):                 Tensor of shape...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `router_probs`

Occurrences: 12

Context: ...ens choose their top experts. Items are sorted by router_probs and then     routed to their choice of expert unt...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `router_z_loss_coef`

Occurrences: 3

Context: ...del, config.vocab_size, bias=False)          self.router_z_loss_coef = config.router_z_loss_coef         self.router_a...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `router_z_loss_func`

Occurrences: 3

Context: ...###########################################   def router_z_loss_func(router_logits: torch.Tensor) -> float:     r"""  ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `routing_weights`

Occurrences: 4

Context: ...es: torch.Tensor, selected_experts: torch.Tensor, routing_weights: torch.Tensor     ) -> torch.Tensor:         fina...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...      # using left padding. This is required by F.scaled_dot_product_attention memory-efficient attention path.             # De...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `selected_experts`

Occurrences: 4

Context: ...rward(         self, hidden_states: torch.Tensor, selected_experts: torch.Tensor, routing_weights: torch.Tensor     ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `self_attention_cache`

Occurrences: 2

Context: ...           curr_past_key_values = past_key_values.self_attention_cache         else:             curr_past_key_values = ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `seq_length`

Occurrences: 11

Context: ...tes).         """         # Input is (batch_size, seq_length, dim)         # Mask is (batch_size, 1, 1, key_le...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `sequence_length`

Occurrences: 16

Context: ...es (`torch.Tensor`):                 (batch_size, sequence_length, hidden_dim) from which router probabilities are ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `sequence_output`

Occurrences: 4

Context: ...osition,             **kwargs,         )          sequence_output = decoder_outputs.last_hidden_state          if s...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `set_input_embeddings`

Occurrences: 8

Context: ...ddings(self):         return self.shared      def set_input_embeddings(self, new_embeddings):         self.shared = new_...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `shifted_input_ids`

Occurrences: 6

Context: ...docs for more information"             )          shifted_input_ids = input_ids.new_zeros(input_ids.shape)         sh...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `shifting`

Occurrences: 1

Context: ...ds is None:             # get decoder inputs from shifting lm labels to the right             decoder_input_...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `sparse_step`

Occurrences: 4

Context: ...     self.is_decoder = config.is_decoder          sparse_step = config.decoder_sparse_step if self.is_decoder e...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...    base_model_prefix = "switch_transformers"     supports_gradient_checkpointing = True     _can_compile_fullgraph = False     _no...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `switch_transformers`

Occurrences: 2

Context: ...omatically generated from src/transformers/models/switch_transformers/modular_switch_transformers.py. #               D...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `target_length`

Occurrences: 8

Context: ...1]         if using_compilable_cache:             target_length = past_key_values.get_max_cache_shape()         e...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `tie_encoder_decoder`

Occurrences: 4

Context: ...r_config.use_cache = False         encoder_config.tie_encoder_decoder = False         self.encoder = SwitchTransformers...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `tie_word_embeddings`

Occurrences: 2

Context: ...if hasattr(module, "lm_head") and not self.config.tie_word_embeddings:                 init.normal_(module.lm_head.weig...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `token_priority`

Occurrences: 2

Context: ...pert_index, num_classes=self.num_experts)         token_priority = torch.cumsum(expert_index, dim=-2)         # ma...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `tokens_per_group`

Occurrences: 2

Context: ...    Scalar router z-loss.     """     num_groups, tokens_per_group, _ = router_logits.shape     log_z = torch.logsum...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `tokens_per_group_and_expert`

Occurrences: 2

Context: ...  expert_mask = expert_mask.to(torch.float32)     tokens_per_group_and_expert = torch.mean(expert_mask, axis=-2)      router_pr...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `top_x`

Occurrences: 4

Context: ...   for expert_idx in expert_hit:             idx, top_x = torch.where(expert_mask[expert_idx].squeeze(0))...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `torch`

Occurrences: 125

Context: ...t math from typing import Optional, Union  import torch import torch.nn as nn from torch.nn import CrossE...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `torch.nn`

Occurrences: 5

Context: ...yping import Optional, Union  import torch import torch.nn as nn from torch.nn import CrossEntropyLoss  from...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `torch.nn.attention.flex_attention`

Occurrences: 1

Context: ...fig   if is_torch_flex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `total_expert_indexes`

Occurrences: 3

Context: ...utputs):         total_router_logits = []         total_expert_indexes = []         for router_output in router_outputs:...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `total_router_logits`

Occurrences: 3

Context: ...pack_router_logits(self, router_outputs):         total_router_logits = []         total_expert_indexes = []         fo...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `transformer_layers`

Occurrences: 1

Context: ...e60475d59f95ed6b5be3d/mesh_tensorflow/transformer/transformer_layers.py#L593          Translate relative position to a...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...s = nn.functional.softmax(scores.float(), dim=-1).type_as(scores)         attn_weights = nn.functional.drop...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `typing`

Occurrences: 1

Context: ... under the License.  import copy import math from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `use_cache`

Occurrences: 25

Context: ...y_values=None,         query_length=None,         use_cache=False,         output_attentions=False,         c...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `using_compilable_cache`

Occurrences: 3

Context: ...h() if past_key_values is not None else 0         using_compilable_cache = past_key_values.is_compileable if past_key_valu...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `value_states`

Occurrences: 9

Context: ... generated id, we can subsequently re-use all key/value_states from cache                 curr_past_key_values =...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `variance_epsilon`

Occurrences: 2

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...)         self.embed_tokens = nn.Embedding(config.vocab_size, config.d_model)          self.is_decoder = confi...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...x is None and self.is_decoder:             logger.warning_once(                 f"Instantiating a decoder {self....

[View in documentation](modeling_switch_transformers.py_docs.md)

### `which`

Occurrences: 3

Context: ...   (batch_size, sequence_length, hidden_dim) from which router probabilities are computed.         Return...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `with`

Occurrences: 12

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `z_loss`

Occurrences: 5

Context: ...og_z = torch.logsumexp(router_logits, dim=-1)     z_loss = log_z**2     return torch.sum(z_loss) / (num_gr...

[View in documentation](modeling_switch_transformers.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ...torch.Tensor:         final_hidden_states = torch.zeros_like(hidden_states)         expert_mask = selected_exp...

[View in documentation](modeling_switch_transformers.py_docs.md)

