# Keywords: modeling_zamba2.py

**File**: `src/transformers/models/zamba2/modeling_zamba2.py`
**Keywords extracted**: 364

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache from ...generati...

[View in documentation](modeling_zamba2.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_zamba2.py_docs.md)

### `AttentionMaskConverter`

Occurrences: 2

Context: ...tionMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_zamba2.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, Zamba2ForCausalLM          >>> model = Zamba2For...

[View in documentation](modeling_zamba2.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_zamba2.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast, SequenceClassifierOutput...

[View in documentation](modeling_zamba2.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modeling_zamba2.py_docs.md)

### `Callable`

Occurrences: 3

Context: ... License. import math from collections.abc import Callable from itertools import cycle from typing import An...

[View in documentation](modeling_zamba2.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_zamba2.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 3

Context: ...ter from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_zamba2.py_docs.md)

### `FloatTensor`

Occurrences: 24

Context: ...npack[FlashAttentionKwargs],     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modeling_zamba2.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...modeling_attn_mask_utils import Attention...

[View in documentation](modeling_zamba2.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_zamba2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2024 Zyphra Technologies and the HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modeling_zamba2.py_docs.md)

### `LongTensor`

Occurrences: 20

Context: ...idx]      def reorder_cache(self, beam_idx: torch.LongTensor):         """Reorders the cache for beam search, ...

[View in documentation](modeling_zamba2.py_docs.md)

### `MistralAttention`

Occurrences: 1

Context: ...from transformers.models.mistral.modeling_mistral.MistralAttention:     The input dimension here is attention_hidden...

[View in documentation](modeling_zamba2.py_docs.md)

### `ModuleList`

Occurrences: 5

Context: ...pter:             self.linear_q_adapter_list = nn.ModuleList([])             self.linear_k_adapter_list = nn.M...

[View in documentation](modeling_zamba2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_zamba2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_zamba2.py_docs.md)

### `PretrainedModel`

Occurrences: 1

Context: ...stantiate once and copy inv_dt in init_weights of PretrainedModel         self.dt_bias = nn.Parameter(torch.ones(se...

[View in documentation](modeling_zamba2.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_zamba2.py_docs.md)

### `SequenceClassifierOutputWithPast`

Occurrences: 3

Context: ... BaseModelOutputWithPast, CausalLMOutputWithPast, SequenceClassifierOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNC...

[View in documentation](modeling_zamba2.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import auto_docstring, logging from...

[View in documentation](modeling_zamba2.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ... ^ (inputs_embeds is not None):             raise ValueError(                 "You cannot specify both input_i...

[View in documentation](modeling_zamba2.py_docs.md)

### `Zamba2Attention`

Occurrences: 2

Context: ...alf(k) * sin)     return q_embed, k_embed   class Zamba2Attention(nn.Module):     """     Multi-headed attention fr...

[View in documentation](modeling_zamba2.py_docs.md)

### `Zamba2AttentionDecoderLayer`

Occurrences: 4

Context: ..._proj(hidden_state)         return output   class Zamba2AttentionDecoderLayer(nn.Module):     def __init__(self, config: Zamba2...

[View in documentation](modeling_zamba2.py_docs.md)

### `Zamba2Config`

Occurrences: 13

Context: ...a_ssm_available from .configuration_zamba2 import Zamba2Config   if is_mamba_ssm_available():     from mamba_ssm...

[View in documentation](modeling_zamba2.py_docs.md)

### `Zamba2ForCausalLM`

Occurrences: 4

Context: ...rCausalLM with Jamba->Zamba2, JAMBA->ZAMBA2 class Zamba2ForCausalLM(Zamba2PreTrainedModel, GenerationMixin):     _tie...

[View in documentation](modeling_zamba2.py_docs.md)

### `Zamba2ForSequenceClassification`

Occurrences: 3

Context: ...classification head on top (linear layer).      [`Zamba2ForSequenceClassification`] uses the last token in order to do the classifi...

[View in documentation](modeling_zamba2.py_docs.md)

### `Zamba2HybridDynamicCache`

Occurrences: 17

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class Zamba2HybridDynamicCache:     """     A dynamic cache that can handle both...

[View in documentation](modeling_zamba2.py_docs.md)

### `Zamba2HybridLayer`

Occurrences: 2

Context: ...past_key_values,)          return outputs   class Zamba2HybridLayer(GradientCheckpointingLayer):     def __init__(   ...

[View in documentation](modeling_zamba2.py_docs.md)

### `Zamba2MLP`

Occurrences: 2

Context: ...den_states, cache_params, attention_mask)   class Zamba2MLP(nn.Module):     def __init__(self, config: Zamba2...

[View in documentation](modeling_zamba2.py_docs.md)

### `Zamba2MambaDecoderLayer`

Occurrences: 5

Context: ...lf_attn_weights,)          return outputs   class Zamba2MambaDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_zamba2.py_docs.md)

### `Zamba2MambaMixer`

Occurrences: 3

Context: ... causal_conv1d_fn, causal_conv1d_update))   class Zamba2MambaMixer(nn.Module):     """     Compute ∆, A, B, C, and D...

[View in documentation](modeling_zamba2.py_docs.md)

### `Zamba2Model`

Occurrences: 4

Context: ...     init.ones_(module.D)   @auto_docstring class Zamba2Model(Zamba2PreTrainedModel):     """     Model consist...

[View in documentation](modeling_zamba2.py_docs.md)

### `Zamba2PreTrainedModel`

Occurrences: 5

Context: ...outputs[2:]          return layer_outputs   class Zamba2PreTrainedModel(PreTrainedModel):     config: Zamba2Config     ba...

[View in documentation](modeling_zamba2.py_docs.md)

### `Zamba2RMSNorm`

Occurrences: 6

Context: ...lf.weight * hidden_states.to(input_dtype)   class Zamba2RMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_zamba2.py_docs.md)

### `Zamba2RMSNormGated`

Occurrences: 2

Context: ...ne  logger = logging.get_logger(__name__)   class Zamba2RMSNormGated(torch.nn.Module):     def __init__(self, hidden_s...

[View in documentation](modeling_zamba2.py_docs.md)

### `Zamba2RotaryEmbedding`

Occurrences: 2

Context: ...s.zero_()         self.ssm_states.zero_()   class Zamba2RotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_zamba2.py_docs.md)

### `__init__`

Occurrences: 25

Context: ...lass Zamba2RMSNormGated(torch.nn.Module):     def __init__(self, hidden_size, group_size, eps=1e-6):        ...

[View in documentation](modeling_zamba2.py_docs.md)

### `__len__`

Occurrences: 1

Context: ...or _ in range(config.num_hidden_layers)]      def __len__(self):         return len(self.key_cache)      de...

[View in documentation](modeling_zamba2.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ..._is_stateful = True      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_zamba2.py_docs.md)

### `_update_causal_mask`

Occurrences: 2

Context: ...position.unsqueeze(0)          causal_mask = self._update_causal_mask(attention_mask, inputs_embeds, cache_position)   ...

[View in documentation](modeling_zamba2.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ...n_size, bias=config.add_bias_linear)         self.act_fn = ACT2FN[config.hidden_act]          self.gate_up...

[View in documentation](modeling_zamba2.py_docs.md)

### `adapter_layer_idx`

Occurrences: 4

Context: ....config.use_shared_attention_adapter:             adapter_layer_idx = self.layer_dic[layer_idx]             query_sta...

[View in documentation](modeling_zamba2.py_docs.md)

### `adapter_rank`

Occurrences: 8

Context: ...nn.Linear(self.attention_hidden_size, self.config.adapter_rank, bias=False),                         nn.Linear(s...

[View in documentation](modeling_zamba2.py_docs.md)

### `add_bias_linear`

Occurrences: 4

Context: ...         projection_size,             bias=config.add_bias_linear,         )         # selective projection used to...

[View in documentation](modeling_zamba2.py_docs.md)

### `all_hidden_states`

Occurrences: 4

Context: ...idden_states, position_ids=position_ids)          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_zamba2.py_docs.md)

### `all_self_attns`

Occurrences: 3

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None          for ...

[View in documentation](modeling_zamba2.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_zamba2.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...* -0.5         self.is_causal = True         self.attention_dropout = config.attention_dropout          self.q_proj =...

[View in documentation](modeling_zamba2.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_zamba2.py_docs.md)

### `attention_head_dim`

Occurrences: 1

Context: ...ention_hidden_size         self.head_dim = config.attention_head_dim         self.num_key_value_groups = config.num_at...

[View in documentation](modeling_zamba2.py_docs.md)

### `attention_hidden_size`

Occurrences: 14

Context: ...MistralAttention:     The input dimension here is attention_hidden_size = 2 * hidden_size, and head_dim = attention_hidde...

[View in documentation](modeling_zamba2.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ate(key_states, value_states, layer_idx)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_zamba2.py_docs.md)

### `attention_mask`

Occurrences: 62

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_zamba2.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_zamba2.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_zamba2.py_docs.md)

### `attn_weights`

Occurrences: 13

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_zamba2.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...ocessing_utils import Unpack from ...utils import auto_docstring, logging from ...utils.import_utils import is_cau...

[View in documentation](modeling_zamba2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...el(PreTrainedModel):     config: Zamba2Config     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_zamba2.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_zamba2.py_docs.md)

### `batch_size`

Occurrences: 51

Context: ..., `key_cache` and `value_cache` have a shape of `(batch_size, num_heads, seq_len, head_dim)`,     while `conv_...

[View in documentation](modeling_zamba2.py_docs.md)

### `beam_idx`

Occurrences: 5

Context: ...lue_cache[layer_idx]      def reorder_cache(self, beam_idx: torch.LongTensor):         """Reorders the cache...

[View in documentation](modeling_zamba2.py_docs.md)

### `block_id`

Occurrences: 16

Context: ...num_fwd_mem_blocks: Optional[int] = None,         block_id: Optional[int] = None,     ):         super().__i...

[View in documentation](modeling_zamba2.py_docs.md)

### `cache`

Occurrences: 13

Context: ...s Zamba2HybridDynamicCache:     """     A dynamic cache that can handle both the attention cache (which h...

[View in documentation](modeling_zamba2.py_docs.md)

### `cache_kwargs`

Occurrences: 1

Context: ...es: torch.Tensor,         layer_idx: int,         cache_kwargs: Optional[dict[str, Any]] = None,     ) -> tuple[...

[View in documentation](modeling_zamba2.py_docs.md)

### `cache_params`

Occurrences: 33

Context: ...elf,         hidden_states: torch.Tensor,         cache_params: Optional[Zamba2HybridDynamicCache] = None,      ...

[View in documentation](modeling_zamba2.py_docs.md)

### `cache_position`

Occurrences: 28

Context: ...lf, layer_idx: int, new_conv_state: torch.Tensor, cache_position: torch.LongTensor     ) -> torch.Tensor:         ...

[View in documentation](modeling_zamba2.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modeling_zamba2.py_docs.md)

### `causal_conv1d`

Occurrences: 1

Context: ..., None  if is_causal_conv1d_available():     from causal_conv1d import causal_conv1d_fn, causal_conv1d_update els...

[View in documentation](modeling_zamba2.py_docs.md)

### `causal_conv1d_fn`

Occurrences: 6

Context: ...conv1d_available():     from causal_conv1d import causal_conv1d_fn, causal_conv1d_update else:     causal_conv1d_upd...

[View in documentation](modeling_zamba2.py_docs.md)

### `causal_mask`

Occurrences: 22

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_zamba2.py_docs.md)

### `chunk_size`

Occurrences: 30

Context: ...  def reshape_into_chunks(input_tensor, pad_size, chunk_size):     """     Padding input_tensor with `pad_size...

[View in documentation](modeling_zamba2.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modeling_zamba2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...# limitations under the License. import math from collections.abc import Callable from itertools import cycle from ...

[View in documentation](modeling_zamba2.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_zamba2.py_docs.md)

### `contextualized_states`

Occurrences: 3

Context: ...and D the state space parameters and compute the `contextualized_states`.     A, D are input independent (see Mamba paper...

[View in documentation](modeling_zamba2.py_docs.md)

### `conv_dim`

Occurrences: 8

Context: ...ime_step_max = config.time_step_max          self.conv_dim = self.intermediate_size + 2 * self.n_groups * se...

[View in documentation](modeling_zamba2.py_docs.md)

### `conv_kernel_size`

Occurrences: 7

Context: ...sm_state_size = config.mamba_d_state         self.conv_kernel_size = config.mamba_d_conv         self.n_mamba_heads ...

[View in documentation](modeling_zamba2.py_docs.md)

### `conv_state`

Occurrences: 16

Context: ...: torch.LongTensor     ) -> torch.Tensor:         conv_state = self.conv_states[layer_idx]         cache_posit...

[View in documentation](modeling_zamba2.py_docs.md)

### `conv_states`

Occurrences: 18

Context: ...cache` and `value_cache` for attention cache and `conv_states`     and `ssm_states` for mamba cache. Each of th...

[View in documentation](modeling_zamba2.py_docs.md)

### `cuda_kernels_forward`

Occurrences: 2

Context: ...m/Dao-AILab/causal-conv1d"             )      def cuda_kernels_forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modeling_zamba2.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...       return model_inputs   @auto_docstring(     custom_intro="""     The Zamba2 Model with a sequence classifi...

[View in documentation](modeling_zamba2.py_docs.md)

### `cycle`

Occurrences: 2

Context: ...ections.abc import Callable from itertools import cycle from typing import Any, Optional, Union  import t...

[View in documentation](modeling_zamba2.py_docs.md)

### `d_conv`

Occurrences: 1

Context: ...n state and has a shape of `(batch_size, d_inner, d_conv)`,     and `ssm_states` represents the ssm state ...

[View in documentation](modeling_zamba2.py_docs.md)

### `d_inner`

Occurrences: 3

Context: ...onvolution state and has a shape of `(batch_size, d_inner, d_conv)`,     and `ssm_states` represents the ss...

[View in documentation](modeling_zamba2.py_docs.md)

### `d_mlp`

Occurrences: 6

Context: ...j(hidden_states.squeeze(1))  # (B 2D)             d_mlp = (in_projected_states.shape[-1] - d_to_remove) /...

[View in documentation](modeling_zamba2.py_docs.md)

### `d_state`

Occurrences: 2

Context: ...m state and has a shape of `(batch_size, d_inner, d_state)`.     """      is_compileable = False      def _...

[View in documentation](modeling_zamba2.py_docs.md)

### `d_to_remove`

Occurrences: 2

Context: ...ize = self.n_groups * self.ssm_state_size         d_to_remove = 2 * self.intermediate_size + 2 * self.n_groups ...

[View in documentation](modeling_zamba2.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model(             input_...

[View in documentation](modeling_zamba2.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...turn_dict          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modeling_zamba2.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model(         ...

[View in documentation](modeling_zamba2.py_docs.md)

### `decay_chunk`

Occurrences: 2

Context: ...cat([previous_states, states], dim=1)             decay_chunk = torch.exp(segment_sum(nn.functional.pad(A_cumsu...

[View in documentation](modeling_zamba2.py_docs.md)

### `decay_states`

Occurrences: 2

Context: ...ion of off-diagonal blocks; B terms)              decay_states = torch.exp(A_cumsum[:, :, :, -1:] - A_cumsum)   ...

[View in documentation](modeling_zamba2.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_zamba2.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...e_size, bias=config.add_bias_linear)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_zamba2.py_docs.md)

### `dt_bias`

Occurrences: 14

Context: ...t in init_weights of PretrainedModel         self.dt_bias = nn.Parameter(torch.ones(self.num_heads))       ...

[View in documentation](modeling_zamba2.py_docs.md)

### `dt_limit`

Occurrences: 1

Context: ...wargs = {} if self.time_step_limit is None else {"dt_limit": self.time_step_limit}             if attention_...

[View in documentation](modeling_zamba2.py_docs.md)

### `dt_limit_kwargs`

Occurrences: 3

Context: ...s) or (intermediate_size, state_size)             dt_limit_kwargs = {} if self.time_step_limit is None else {"dt_li...

[View in documentation](modeling_zamba2.py_docs.md)

### `dt_softplus`

Occurrences: 2

Context: ...                 dt_bias=dt_bias,                 dt_softplus=True,             )             hidden_states = h...

[View in documentation](modeling_zamba2.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_zamba2.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_zamba2.py_docs.md)

### `embed_dim`

Occurrences: 4

Context: ...f previous Mamba layer of shape `(batch, seq_len, embed_dim)`             original_hidden_states (`torch.Floa...

[View in documentation](modeling_zamba2.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_zamba2.py_docs.md)

### `empty_past_kv`

Occurrences: 4

Context: ...e cache type, `Zamba2HybridDynamicCache`          empty_past_kv = past_key_values is None          # Omit tokens ...

[View in documentation](modeling_zamba2.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_zamba2.py_docs.md)

### `feed_forward`

Occurrences: 2

Context: ...em_blocks=num_gs, block_id=block_id)         self.feed_forward = Zamba2MLP(config, num_fwd_mem_blocks=num_gs, bl...

[View in documentation](modeling_zamba2.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...sk = torch.full((sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=device)         if...

[View in documentation](modeling_zamba2.py_docs.md)

### `final_layernorm`

Occurrences: 2

Context: ...tation = config._attn_implementation         self.final_layernorm = Zamba2RMSNorm(config.hidden_size, eps=config.rm...

[View in documentation](modeling_zamba2.py_docs.md)

### `first_transformer_layer_id`

Occurrences: 2

Context: ...    past_key_values.get_seq_length(layer_idx=self.first_transformer_layer_id)                 if past_key_values is not None  ...

[View in documentation](modeling_zamba2.py_docs.md)

### `forward`

Occurrences: 12

Context: ...eps         self.group_size = group_size      def forward(self, hidden_states, gate=None):         input_dt...

[View in documentation](modeling_zamba2.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...orCausalLM          >>> model = Zamba2ForCausalLM.from_pretrained("Zyphra/Zamba2-7B-v1")         >>> tokenizer = Au...

[View in documentation](modeling_zamba2.py_docs.md)

### `gate_up_proj`

Occurrences: 2

Context: ...ks         self.block_id = block_id          self.gate_up_proj = nn.Linear(self.hidden_size, 2 * self.intermedia...

[View in documentation](modeling_zamba2.py_docs.md)

### `gate_up_proj_adapter`

Occurrences: 3

Context: ...onfig.num_mem_blocks == block_id:                 gate_up_proj_adapter = nn.Sequential(                     nn.Linear(se...

[View in documentation](modeling_zamba2.py_docs.md)

### `gate_up_proj_adapter_list`

Occurrences: 3

Context: ....act_fn = ACT2FN[config.hidden_act]          self.gate_up_proj_adapter_list = nn.ModuleList([])         for i in range(self.n...

[View in documentation](modeling_zamba2.py_docs.md)

### `gate_up_state`

Occurrences: 7

Context: ...ward(self, hidden_state, layer_idx=None):         gate_up_state = self.gate_up_proj(hidden_state)         layer_i...

[View in documentation](modeling_zamba2.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_zamba2.py_docs.md)

### `get_layers`

Occurrences: 2

Context: ...     blocks = cycle(blocks)         layers = self.get_layers(blocks, linear_layers, mamba_layers)         self...

[View in documentation](modeling_zamba2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..., causal_conv1d_fn = None, None  logger = logging.get_logger(__name__)   class Zamba2RMSNormGated(torch.nn.Mod...

[View in documentation](modeling_zamba2.py_docs.md)

### `get_seq_length`

Occurrences: 3

Context: ...ven the selected beam indices."""         if self.get_seq_length() > 0:             for layer_idx in range(len(sel...

[View in documentation](modeling_zamba2.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ..._emb = Zamba2RotaryEmbedding(config)         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_zamba2.py_docs.md)

### `group_count`

Occurrences: 3

Context: ...efix_dims, last_dim = hidden_states.shape         group_count = last_dim // self.group_size         hidden_stat...

[View in documentation](modeling_zamba2.py_docs.md)

### `group_size`

Occurrences: 7

Context: ...h.nn.Module):     def __init__(self, hidden_size, group_size, eps=1e-6):         super().__init__()         se...

[View in documentation](modeling_zamba2.py_docs.md)

### `groups_time_state_size`

Occurrences: 5

Context: ...ch_size, seq_len, _ = hidden_states.shape         groups_time_state_size = self.n_groups * self.ssm_state_size         d_t...

[View in documentation](modeling_zamba2.py_docs.md)

### `has_previous_state`

Occurrences: 8

Context: ...lock_type = config.layers_block_type         self.has_previous_state = False         self.intermediate_size = int(conf...

[View in documentation](modeling_zamba2.py_docs.md)

### `head_dim`

Occurrences: 54

Context: ...have a shape of `(batch_size, num_heads, seq_len, head_dim)`,     while `conv_states` and `ssm_states` have ...

[View in documentation](modeling_zamba2.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ..._bias_linear)         self.act_fn = ACT2FN[config.hidden_act]          self.gate_up_proj_adapter_list = nn.Mod...

[View in documentation](modeling_zamba2.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_zamba2.py_docs.md)

### `hidden_size`

Occurrences: 27

Context: ...ormGated(torch.nn.Module):     def __init__(self, hidden_size, group_size, eps=1e-6):         super().__init__(...

[View in documentation](modeling_zamba2.py_docs.md)

### `hidden_state`

Occurrences: 5

Context: ...numerate(layer_block_map)}      def forward(self, hidden_state, layer_idx=None):         gate_up_state = self.ga...

[View in documentation](modeling_zamba2.py_docs.md)

### `hidden_states`

Occurrences: 143

Context: ...lf.group_size = group_size      def forward(self, hidden_states, gate=None):         input_dtype = hidden_states....

[View in documentation](modeling_zamba2.py_docs.md)

### `hidden_states_group`

Occurrences: 5

Context: ...group_count = last_dim // self.group_size         hidden_states_group = hidden_states.view(*prefix_dims, group_count, s...

[View in documentation](modeling_zamba2.py_docs.md)

### `hidden_states_reshaped`

Occurrences: 2

Context: ..._groups, C.shape[1] // self.n_groups)             hidden_states_reshaped = hidden_states.view(batch_size, self.num_heads, ...

[View in documentation](modeling_zamba2.py_docs.md)

### `hybrid_layer_ids`

Occurrences: 4

Context: ..._mem_blocks         self.layer_block_map = config.hybrid_layer_ids         self.block_id = block_id          if conf...

[View in documentation](modeling_zamba2.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...tils import auto_docstring, logging from ...utils.import_utils import is_causal_conv1d_available, is_mamba_ssm_a...

[View in documentation](modeling_zamba2.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...size         self.conv1d = nn.Conv1d(             in_channels=self.conv_dim,             out_channels=self.conv...

[View in documentation](modeling_zamba2.py_docs.md)

### `in_proj`

Occurrences: 6

Context: ...ize + self.conv_dim + self.num_heads         self.in_proj = nn.Linear(             self.hidden_size,       ...

[View in documentation](modeling_zamba2.py_docs.md)

### `in_projected_states`

Occurrences: 3

Context: ... and cache_params.has_previous_state:             in_projected_states = self.in_proj(hidden_states.squeeze(1))  # (B 2D...

[View in documentation](modeling_zamba2.py_docs.md)

### `index_select`

Occurrences: 4

Context: ....key_cache[layer_idx] = self.key_cache[layer_idx].index_select(0, beam_idx.to(device))                 device = ...

[View in documentation](modeling_zamba2.py_docs.md)

### `init_weights`

Occurrences: 1

Context: ...on)         # instantiate once and copy inv_dt in init_weights of PretrainedModel         self.dt_bias = nn.Para...

[View in documentation](modeling_zamba2.py_docs.md)

### `initialization`

Occurrences: 3

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_zamba2.py_docs.md)

### `input_dtype`

Occurrences: 4

Context: ... forward(self, hidden_states, gate=None):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_zamba2.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...ed tokens             # Exception 1: when passing input_embeds, input_ids may be missing entries             # E...

[View in documentation](modeling_zamba2.py_docs.md)

### `input_ids`

Occurrences: 33

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_zamba2.py_docs.md)

### `input_layernorm`

Occurrences: 4

Context: ...em_blocks=num_gs, block_id=block_id)         self.input_layernorm = Zamba2RMSNorm(config.attention_hidden_size, eps...

[View in documentation](modeling_zamba2.py_docs.md)

### `input_not_masked`

Occurrences: 3

Context: ...   if attention_mask is not None:                 input_not_masked = torch.all(attention_mask == 1)             else...

[View in documentation](modeling_zamba2.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ....Tensor], Optional[tuple[torch.Tensor]]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_zamba2.py_docs.md)

### `input_states`

Occurrences: 7

Context: ...n out      # fmt: off     def torch_forward(self, input_states, cache_params: Optional[Zamba2HybridDynamicCache]...

[View in documentation](modeling_zamba2.py_docs.md)

### `input_tensor`

Occurrences: 30

Context: ... segment sum computation   def pad_tensor_by_size(input_tensor: torch.Tensor, pad_size: int):     """     Paddin...

[View in documentation](modeling_zamba2.py_docs.md)

### `inputs_embeds`

Occurrences: 27

Context: ...ptional[Zamba2HybridDynamicCache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_zamba2.py_docs.md)

### `intermediate_size`

Occurrences: 27

Context: ...     self.has_previous_state = False         self.intermediate_size = int(config.mamba_expand * config.hidden_size)  ...

[View in documentation](modeling_zamba2.py_docs.md)

### `inv_dt`

Occurrences: 3

Context: ...scretization)         # instantiate once and copy inv_dt in init_weights of PretrainedModel         self.d...

[View in documentation](modeling_zamba2.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ..._()   class Zamba2RotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_zamba2.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_zamba2.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...caling = (self.head_dim / 2) ** -0.5         self.is_causal = True         self.attention_dropout = config.at...

[View in documentation](modeling_zamba2.py_docs.md)

### `is_causal_conv1d_available`

Occurrences: 2

Context: ...string, logging from ...utils.import_utils import is_causal_conv1d_available, is_mamba_ssm_available from .configuration_zamba...

[View in documentation](modeling_zamba2.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...of `(batch_size, d_inner, d_state)`.     """      is_compileable = False      def __init__(         self, config: ...

[View in documentation](modeling_zamba2.py_docs.md)

### `is_fast_path_available`

Occurrences: 3

Context: ...ill(~mask, -torch.inf)     return tensor_segsum   is_fast_path_available = all((selective_state_update, causal_conv1d_fn, ...

[View in documentation](modeling_zamba2.py_docs.md)

### `is_mamba_ssm_available`

Occurrences: 2

Context: ...s.import_utils import is_causal_conv1d_available, is_mamba_ssm_available from .configuration_zamba2 import Zamba2Config   ...

[View in documentation](modeling_zamba2.py_docs.md)

### `itertools`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from itertools import cycle from typing import Any, Optional, Un...

[View in documentation](modeling_zamba2.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_zamba2.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...n_heads * self.head_dim, bias=False)         self.k_proj = nn.Linear(config.attention_hidden_size, config....

[View in documentation](modeling_zamba2.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...self.conv_dim,             bias=True,             kernel_size=config.mamba_d_conv,             groups=self.conv...

[View in documentation](modeling_zamba2.py_docs.md)

### `key_cache`

Occurrences: 17

Context: ...    This cache has two sets of lists of tensors: `key_cache` and `value_cache` for attention cache and `conv_...

[View in documentation](modeling_zamba2.py_docs.md)

### `key_states`

Occurrences: 18

Context: ...key_cache)      def update(         self,         key_states: torch.Tensor,         value_states: torch.Tensor...

[View in documentation](modeling_zamba2.py_docs.md)

### `last_dim`

Occurrences: 2

Context: ...ilu(gate.to(torch.float32))         *prefix_dims, last_dim = hidden_states.shape         group_count = last_...

[View in documentation](modeling_zamba2.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...    output = BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_zamba2.py_docs.md)

### `last_non_pad_token`

Occurrences: 4

Context: ... if self.config.pad_token_id is None:             last_non_pad_token = -1         elif input_ids is not None:         ...

[View in documentation](modeling_zamba2.py_docs.md)

### `layer_block_map`

Occurrences: 4

Context: ..._fwd_mem_blocks = num_fwd_mem_blocks         self.layer_block_map = config.hybrid_layer_ids         self.block_id =...

[View in documentation](modeling_zamba2.py_docs.md)

### `layer_dic`

Occurrences: 4

Context: ...apter_list.append(linear_v_adapter)          self.layer_dic = {value: index for index, value in enumerate(sel...

[View in documentation](modeling_zamba2.py_docs.md)

### `layer_id`

Occurrences: 2

Context: ...  self.first_transformer_layer_id = 0         for layer_id, layer_type in enumerate(self.layers_block_type):...

[View in documentation](modeling_zamba2.py_docs.md)

### `layer_idx`

Occurrences: 82

Context: ...nsor,         value_states: torch.Tensor,         layer_idx: int,         cache_kwargs: Optional[dict[str, An...

[View in documentation](modeling_zamba2.py_docs.md)

### `layer_outputs`

Occurrences: 12

Context: ...sion of each attention head.         """          layer_outputs = self.shared_transformer(             hidden_sta...

[View in documentation](modeling_zamba2.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.mod...

[View in documentation](modeling_zamba2.py_docs.md)

### `layer_type`

Occurrences: 2

Context: ...st_transformer_layer_id = 0         for layer_id, layer_type in enumerate(self.layers_block_type):            ...

[View in documentation](modeling_zamba2.py_docs.md)

### `layers_block_type`

Occurrences: 8

Context: ...ne     ):         self.dtype = dtype         self.layers_block_type = config.layers_block_type         self.has_previ...

[View in documentation](modeling_zamba2.py_docs.md)

### `linear_k_adapter`

Occurrences: 3

Context: ...False),                     )                     linear_k_adapter = nn.Sequential(                         nn.Linea...

[View in documentation](modeling_zamba2.py_docs.md)

### `linear_k_adapter_list`

Occurrences: 3

Context: ...adapter_list = nn.ModuleList([])             self.linear_k_adapter_list = nn.ModuleList([])             self.linear_v_ada...

[View in documentation](modeling_zamba2.py_docs.md)

### `linear_layers`

Occurrences: 7

Context: ...um_mem_blocks)]         mamba_layers = []         linear_layers = []         self.layers_block_type = config.laye...

[View in documentation](modeling_zamba2.py_docs.md)

### `linear_q_adapter`

Occurrences: 3

Context: ...g.num_mem_blocks == block_id:                     linear_q_adapter = nn.Sequential(                         nn.Linea...

[View in documentation](modeling_zamba2.py_docs.md)

### `linear_q_adapter_list`

Occurrences: 3

Context: ...ig.use_shared_attention_adapter:             self.linear_q_adapter_list = nn.ModuleList([])             self.linear_k_ada...

[View in documentation](modeling_zamba2.py_docs.md)

### `linear_v_adapter`

Occurrences: 3

Context: ...False),                     )                     linear_v_adapter = nn.Sequential(                         nn.Linea...

[View in documentation](modeling_zamba2.py_docs.md)

### `linear_v_adapter_list`

Occurrences: 3

Context: ...adapter_list = nn.ModuleList([])             self.linear_v_adapter_list = nn.ModuleList([])              for i in range(s...

[View in documentation](modeling_zamba2.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}      def __...

[View in documentation](modeling_zamba2.py_docs.md)

### `logits_to_keep`

Occurrences: 5

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_zamba2.py_docs.md)

### `loss_fct`

Occurrences: 7

Context: ...fig.problem_type == "regression":                 loss_fct = MSELoss()                 if self.num_labels ==...

[View in documentation](modeling_zamba2.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits, labels, self.vocab_size, **kwargs)       ...

[View in documentation](modeling_zamba2.py_docs.md)

### `mamba_chunk_scan_combined`

Occurrences: 3

Context: ...    from mamba_ssm.ops.triton.ssd_combined import mamba_chunk_scan_combined, mamba_split_conv1d_scan_combined else:     selec...

[View in documentation](modeling_zamba2.py_docs.md)

### `mamba_d_conv`

Occurrences: 4

Context: ...ba_d_state         self.conv_kernel_size = config.mamba_d_conv         self.n_mamba_heads = config.n_mamba_heads...

[View in documentation](modeling_zamba2.py_docs.md)

### `mamba_d_state`

Occurrences: 3

Context: ...hidden_size)         self.ssm_state_size = config.mamba_d_state         self.conv_kernel_size = config.mamba_d_co...

[View in documentation](modeling_zamba2.py_docs.md)

### `mamba_decoder`

Occurrences: 2

Context: ...nit__()         self.linear = linear         self.mamba_decoder = mamba         self.shared_transformer = shared_...

[View in documentation](modeling_zamba2.py_docs.md)

### `mamba_expand`

Occurrences: 2

Context: ...False         self.intermediate_size = int(config.mamba_expand * config.hidden_size)         self.ssm_state_size...

[View in documentation](modeling_zamba2.py_docs.md)

### `mamba_headdim`

Occurrences: 2

Context: ...           batch_size, self.n_mamba_heads, config.mamba_headdim, self.ssm_state_size, device=device, dtype=dtype ...

[View in documentation](modeling_zamba2.py_docs.md)

### `mamba_layers`

Occurrences: 9

Context: ...k) for k in range(config.num_mem_blocks)]         mamba_layers = []         linear_layers = []         self.laye...

[View in documentation](modeling_zamba2.py_docs.md)

### `mamba_ngroups`

Occurrences: 2

Context: ...              self.intermediate_size + 2 * config.mamba_ngroups * config.mamba_d_state,                 self.conv...

[View in documentation](modeling_zamba2.py_docs.md)

### `mamba_ssm`

Occurrences: 2

Context: ...ba2Config   if is_mamba_ssm_available():     from mamba_ssm.ops.triton.selective_state_update import selectiv...

[View in documentation](modeling_zamba2.py_docs.md)

### `mamba_ssm.ops.triton.selective_state_update`

Occurrences: 1

Context: ...ba2Config   if is_mamba_ssm_available():     from mamba_ssm.ops.triton.selective_state_update import selective_state_update     from mamba_ssm....

[View in documentation](modeling_zamba2.py_docs.md)

### `mamba_ssm.ops.triton.ssd_combined`

Occurrences: 1

Context: ...ate_update import selective_state_update     from mamba_ssm.ops.triton.ssd_combined import mamba_chunk_scan_combined, mamba_split_con...

[View in documentation](modeling_zamba2.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...    if attention_mask.dim() == 2:                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modeling_zamba2.py_docs.md)

### `masked_fill`

Occurrences: 3

Context: ...ol), diagonal=-1)     input_tensor = input_tensor.masked_fill(~mask, 0)     # 3. compute actual cumsum     tens...

[View in documentation](modeling_zamba2.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...sk.long().cumsum(-1) - 1             position_ids.masked_fill_(attention_mask == 0, 1)             if not empty_...

[View in documentation](modeling_zamba2.py_docs.md)

### `math`

Occurrences: 6

Context: ...sions and # limitations under the License. import math from collections.abc import Callable from itertoo...

[View in documentation](modeling_zamba2.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modeling_zamba2.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_zamba2.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_zamba2.py_docs.md)

### `min_dtype`

Occurrences: 4

Context: ...= input_tensor.dtype, input_tensor.device         min_dtype = torch.finfo(dtype).min         sequence_length ...

[View in documentation](modeling_zamba2.py_docs.md)

### `model_inputs`

Occurrences: 6

Context: ...embeds is not None and empty_past_kv:             model_inputs = {"inputs_embeds": inputs_embeds}         else: ...

[View in documentation](modeling_zamba2.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_fl...

[View in documentation](modeling_zamba2.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ..._mask_utils import AttentionMaskConverter from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_zamba2.py_docs.md)

### `modeling_jamba`

Occurrences: 1

Context: ...layers   # Adapted from transformers.models.jamba.modeling_jamba.JambaForCausalLM with Jamba->Zamba2, JAMBA->ZAMBA...

[View in documentation](modeling_zamba2.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_zamba2.py_docs.md)

### `modeling_mistral`

Occurrences: 1

Context: ...er.      Adapted from transformers.models.mistral.modeling_mistral.MistralAttention:     The input dimension here is...

[View in documentation](modeling_zamba2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modeling_zamba2.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...ithPast, SequenceClassifierOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_zamba2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_zamba2.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_zamba2.py_docs.md)

### `n_groups`

Occurrences: 27

Context: ..._eff_path = config.use_mem_eff_path          self.n_groups = config.mamba_ngroups         self.head_dim = co...

[View in documentation](modeling_zamba2.py_docs.md)

### `n_mamba_heads`

Occurrences: 5

Context: ...nv_kernel_size = config.mamba_d_conv         self.n_mamba_heads = config.n_mamba_heads         self.transformer_l...

[View in documentation](modeling_zamba2.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...ype)   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_zamba2.py_docs.md)

### `new_conv_state`

Occurrences: 2

Context: ... update_conv_state(         self, layer_idx: int, new_conv_state: torch.Tensor, cache_position: torch.LongTensor  ...

[View in documentation](modeling_zamba2.py_docs.md)

### `new_states`

Occurrences: 3

Context: ...permuted[:, :, None, ...]).sum(dim=2)             new_states = result.permute(0, 2, 1, 3, 4)             state...

[View in documentation](modeling_zamba2.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_zamba2.py_docs.md)

### `non_pad_mask`

Occurrences: 2

Context: ...ken that is not equal to pad_token_id             non_pad_mask = (input_ids != self.config.pad_token_id).to(logi...

[View in documentation](modeling_zamba2.py_docs.md)

### `norm_before_gate`

Occurrences: 1

Context: ...       ngroups=self.n_groups,                     norm_before_gate=False,                     return_final_states=Tr...

[View in documentation](modeling_zamba2.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this...

[View in documentation](modeling_zamba2.py_docs.md)

### `num_fwd_mem_blocks`

Occurrences: 10

Context: ...         layer_idx: Optional[int] = None,         num_fwd_mem_blocks: Optional[int] = None,         block_id: Optional...

[View in documentation](modeling_zamba2.py_docs.md)

### `num_gs`

Occurrences: 3

Context: ...init__()         self.block_id = block_id         num_gs = len(config.hybrid_layer_ids)         self.self_...

[View in documentation](modeling_zamba2.py_docs.md)

### `num_heads`

Occurrences: 48

Context: ...` and `value_cache` have a shape of `(batch_size, num_heads, seq_len, head_dim)`,     while `conv_states` and...

[View in documentation](modeling_zamba2.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...elf.ssm_states = {}         for i in range(config.num_hidden_layers):             self.conv_states[i] = torch.zeros( ...

[View in documentation](modeling_zamba2.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...kwargs, ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_zamba2.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_zamba2.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.model = Zamba2Mo...

[View in documentation](modeling_zamba2.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...states` for mamba cache. Each of these lists has `num_layers` tensors. The expected shape for each tensor     ...

[View in documentation](modeling_zamba2.py_docs.md)

### `num_logits_to_keep`

Occurrences: 1

Context: ...sk,                 "logits_to_keep": self.config.num_logits_to_keep,                 "cache_position": cache_position...

[View in documentation](modeling_zamba2.py_docs.md)

### `num_mem_blocks`

Occurrences: 4

Context: ...um_fwd_mem_blocks):                 if i % config.num_mem_blocks == block_id:                     linear_q_adapter...

[View in documentation](modeling_zamba2.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...e_heads * self.head_dim, bias=False)         self.o_proj = nn.Linear(config.num_attention_heads * self.hea...

[View in documentation](modeling_zamba2.py_docs.md)

### `original_hidden_states`

Occurrences: 12

Context: ...2 comes from the input being the concatenation of original_hidden_states with the output of the previous (mamba) layer    ...

[View in documentation](modeling_zamba2.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_zamba2.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_zamba2.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...           in_channels=self.conv_dim,             out_channels=self.conv_dim,             bias=True,            ...

[View in documentation](modeling_zamba2.py_docs.md)

### `out_proj`

Occurrences: 6

Context: ...rameter(torch.ones(self.num_heads))          self.out_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_zamba2.py_docs.md)

### `outproj_bias`

Occurrences: 1

Context: ..._weight=self.out_proj.weight,                     outproj_bias=self.out_proj.bias,                     headdim=s...

[View in documentation](modeling_zamba2.py_docs.md)

### `outproj_weight`

Occurrences: 1

Context: ...s=self.norm.variance_epsilon,                     outproj_weight=self.out_proj.weight,                     outproj...

[View in documentation](modeling_zamba2.py_docs.md)

### `output_attentions`

Occurrences: 35

Context: ...ptional[Zamba2HybridDynamicCache] = None,         output_attentions: Optional[bool] = False,         position_embeddi...

[View in documentation](modeling_zamba2.py_docs.md)

### `output_hidden_states`

Occurrences: 18

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_zamba2.py_docs.md)

### `output_size`

Occurrences: 2

Context: ...nterleave(self.num_heads // self.n_groups, dim=2, output_size=self.num_heads)             C = C.repeat_interlea...

[View in documentation](modeling_zamba2.py_docs.md)

### `pad_shape`

Occurrences: 2

Context: ...ly have tensors of either size 4 or 3     """     pad_shape = (0, 0, 0, 0, 0, pad_size, 0, 0) if len(input_te...

[View in documentation](modeling_zamba2.py_docs.md)

### `pad_size`

Occurrences: 11

Context: ...ef pad_tensor_by_size(input_tensor: torch.Tensor, pad_size: int):     """     Padding x tensor with `pad_siz...

[View in documentation](modeling_zamba2.py_docs.md)

### `pad_tensor_by_size`

Occurrences: 3

Context: ... Helper methods for segment sum computation   def pad_tensor_by_size(input_tensor: torch.Tensor, pad_size: int):     "...

[View in documentation](modeling_zamba2.py_docs.md)

### `pad_token_id`

Occurrences: 7

Context: ...config = config         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_zamba2.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...config)         self.config = config         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_zamba2.py_docs.md)

### `padding_mask`

Occurrences: 2

Context: ...length = attention_mask.shape[-1]                 padding_mask = causal_mask[..., :mask_length].eq(0.0) * attent...

[View in documentation](modeling_zamba2.py_docs.md)

### `past_key_values`

Occurrences: 52

Context: ...tion_mask: Optional[torch.Tensor] = None,         past_key_values: Optional[Zamba2HybridDynamicCache] = None,      ...

[View in documentation](modeling_zamba2.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = (                 past_key_values.get_seq_lengt...

[View in documentation](modeling_zamba2.py_docs.md)

### `pooled_logits`

Occurrences: 7

Context: ...ion with `inputs_embeds.`"             )          pooled_logits = logits[torch.arange(batch_size, device=logits.d...

[View in documentation](modeling_zamba2.py_docs.md)

### `position_embeddings`

Occurrences: 15

Context: ...ptional[Zamba2HybridDynamicCache] = None,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modeling_zamba2.py_docs.md)

### `position_ids`

Occurrences: 38

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_zamba2.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_zamba2.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_zamba2.py_docs.md)

### `pre_ff_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.pre_ff_layernorm = Zamba2RMSNorm(config.hidden_size, eps=config.rm...

[View in documentation](modeling_zamba2.py_docs.md)

### `prefix_dims`

Occurrences: 3

Context: ....functional.silu(gate.to(torch.float32))         *prefix_dims, last_dim = hidden_states.shape         group_cou...

[View in documentation](modeling_zamba2.py_docs.md)

### `prefix_pattern`

Occurrences: 2

Context: ...config.hybrid_layer_ids) > 1:                     prefix_pattern = f"layers.{layer_id}.shared_transformer"        ...

[View in documentation](modeling_zamba2.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...attentions=outputs.attentions,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_zamba2.py_docs.md)

### `previous_states`

Occurrences: 3

Context: ... cache_params.has_previous_state:                 previous_states = cache_params.ssm_states[self.layer_idx][:, None...

[View in documentation](modeling_zamba2.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...bels.to(logits.device)             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_zamba2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import auto_docstring...

[View in documentation](modeling_zamba2.py_docs.md)

### `projected_states`

Occurrences: 8

Context: ...   # 1. Gated MLP's linear projection             projected_states = self.in_proj(hidden_states)             A = -to...

[View in documentation](modeling_zamba2.py_docs.md)

### `projection_size`

Occurrences: 2

Context: ...  # projection of the input hidden states         projection_size = self.intermediate_size + self.conv_dim + self.n...

[View in documentation](modeling_zamba2.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_zamba2.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ..._dropout = config.attention_dropout          self.q_proj = nn.Linear(config.attention_hidden_size, config....

[View in documentation](modeling_zamba2.py_docs.md)

### `query_states`

Occurrences: 10

Context: ...ionally, replaced     attn_weights = torch.matmul(query_states, key_states.transpose(2, 3)) / math.sqrt(self.hea...

[View in documentation](modeling_zamba2.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: Zamba2Config, de...

[View in documentation](modeling_zamba2.py_docs.md)

### `reorder_cache`

Occurrences: 1

Context: ...[layer_idx], self.value_cache[layer_idx]      def reorder_cache(self, beam_idx: torch.LongTensor):         """Reo...

[View in documentation](modeling_zamba2.py_docs.md)

### `repeat_interleave`

Occurrences: 3

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_zamba2.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ...os.to(dtype=x.dtype), sin.to(dtype=x.dtype)   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_zamba2.py_docs.md)

### `reset`

Occurrences: 1

Context: ...      return self.conv_states[layer_idx]      def reset(self):         self.conv_states.zero_()         s...

[View in documentation](modeling_zamba2.py_docs.md)

### `reshape_into_chunks`

Occurrences: 2

Context: ...ensor, pad_shape, mode="constant", value=0)   def reshape_into_chunks(input_tensor, pad_size, chunk_size):     """     ...

[View in documentation](modeling_zamba2.py_docs.md)

### `return_dict`

Occurrences: 19

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_zamba2.py_docs.md)

### `return_final_states`

Occurrences: 2

Context: ...      norm_before_gate=False,                     return_final_states=True,                     **dt_limit_kwargs,     ...

[View in documentation](modeling_zamba2.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_zamba2.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...2RMSNorm(config.attention_hidden_size, eps=config.rms_norm_eps)         self.pre_ff_layernorm = Zamba2RMSNorm(co...

[View in documentation](modeling_zamba2.py_docs.md)

### `rmsnorm_eps`

Occurrences: 1

Context: ...norm_weight=self.norm.weight,                     rmsnorm_eps=self.norm.variance_epsilon,                     o...

[View in documentation](modeling_zamba2.py_docs.md)

### `rmsnorm_weight`

Occurrences: 1

Context: ...  activation=self.activation,                     rmsnorm_weight=self.norm.weight,                     rmsnorm_eps...

[View in documentation](modeling_zamba2.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_zamba2.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_zamba2.py_docs.md)

### `rope_theta`

Occurrences: 2

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_zamba2.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_zamba2.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ..._embeddings`."                 )             self.rotary_emb = Zamba2RotaryEmbedding(config)         self.grad...

[View in documentation](modeling_zamba2.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...ous()      return attn_output, attn_weights   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_zamba2.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...      # using left padding. This is required by F.scaled_dot_product_attention memory-efficient attention path.             # De...

[View in documentation](modeling_zamba2.py_docs.md)

### `scan_output`

Occurrences: 8

Context: ...ntion_mask[:, :, None]).to(dtype)                 scan_output, ssm_state = mamba_chunk_scan_combined(          ...

[View in documentation](modeling_zamba2.py_docs.md)

### `segment_sum`

Occurrences: 3

Context: ...r.shape[2], input_tensor.shape[3]         )   def segment_sum(input_tensor):     """     More stable segment su...

[View in documentation](modeling_zamba2.py_docs.md)

### `selective_state_update`

Occurrences: 6

Context: ...ba_ssm_available():     from mamba_ssm.ops.triton.selective_state_update import selective_state_update     from mamba_ssm....

[View in documentation](modeling_zamba2.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...um_gs = len(config.hybrid_layer_ids)         self.self_attn = Zamba2Attention(config, layer_idx=-1, num_fwd_m...

[View in documentation](modeling_zamba2.py_docs.md)

### `self_attn_weights`

Occurrences: 6

Context: ...t_layernorm(hidden_states)         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_zamba2.py_docs.md)

### `seq_idx`

Occurrences: 2

Context: ...  chunk_size=self.chunk_size,                     seq_idx=None,                     activation=self.activat...

[View in documentation](modeling_zamba2.py_docs.md)

### `seq_len`

Occurrences: 39

Context: ... can handle both the attention cache (which has a seq_len dimension) and the mamba cache     (which has a c...

[View in documentation](modeling_zamba2.py_docs.md)

### `sequence_length`

Occurrences: 9

Context: ...: attention mask of size                 `(batch, sequence_length)` where padding elements are indicated by 0.     ...

[View in documentation](modeling_zamba2.py_docs.md)

### `shared`

Occurrences: 3

Context: ... # `transformer_hidden_states` is the output from shared transformer + linear layer (see fig. 2 in https:/...

[View in documentation](modeling_zamba2.py_docs.md)

### `shared_transformer`

Occurrences: 6

Context: ...ckpointingLayer):     def __init__(         self, shared_transformer: Zamba2AttentionDecoderLayer, linear: nn.Linear, ...

[View in documentation](modeling_zamba2.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_zamba2.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_zamba2.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_zamba2.py_docs.md)

### `split_projection_dim`

Occurrences: 2

Context: ..._states.shape[-1] - d_to_remove) // 2             split_projection_dim = [d_mlp, d_mlp, self.intermediate_size, self.con...

[View in documentation](modeling_zamba2.py_docs.md)

### `ssd_combined`

Occurrences: 1

Context: ...ective_state_update     from mamba_ssm.ops.triton.ssd_combined import mamba_chunk_scan_combined, mamba_split_con...

[View in documentation](modeling_zamba2.py_docs.md)

### `ssm_state`

Occurrences: 11

Context: ...s None and input_not_masked:                 out, ssm_state = mamba_split_conv1d_scan_combined(              ...

[View in documentation](modeling_zamba2.py_docs.md)

### `ssm_state_size`

Occurrences: 16

Context: ...g.mamba_expand * config.hidden_size)         self.ssm_state_size = config.mamba_d_state         self.conv_kernel_s...

[View in documentation](modeling_zamba2.py_docs.md)

### `ssm_states`

Occurrences: 20

Context: ...e` for attention cache and `conv_states`     and `ssm_states` for mamba cache. Each of these lists has `num_la...

[View in documentation](modeling_zamba2.py_docs.md)

### `ssm_states_reshaped`

Occurrences: 2

Context: ...tes to merge the first two dimensions             ssm_states_reshaped = ssm_states.view(batch_size * self.num_heads, se...

[View in documentation](modeling_zamba2.py_docs.md)

### `state_decay_out`

Occurrences: 2

Context: ...tion of off-diagonal blocks; C terms)             state_decay_out = torch.exp(A_cumsum)             # compute Yoff ...

[View in documentation](modeling_zamba2.py_docs.md)

### `state_decay_out_permuted`

Occurrences: 2

Context: ..., None, :] * states[:, :, None, ...])             state_decay_out_permuted = state_decay_out.permute(0, 2, 3, 1)            ...

[View in documentation](modeling_zamba2.py_docs.md)

### `state_size`

Occurrences: 11

Context: ...en multiple of chunk_size, num_heads, head_dim or state_size] -> [bsz, -1, chunk_size, num_heads, head_dim or ...

[View in documentation](modeling_zamba2.py_docs.md)

### `states_permuted`

Occurrences: 2

Context: ...pad(A_cumsum[:, :, :, -1], (1, 0))))              states_permuted = states.permute(0, 2, 1, 3, 4)             resul...

[View in documentation](modeling_zamba2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ... Zamba2Config     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["Zamba2AttentionD...

[View in documentation](modeling_zamba2.py_docs.md)

### `target_length`

Occurrences: 4

Context: ...1]         if cache_position is None:             target_length = sequence_length         else:             targe...

[View in documentation](modeling_zamba2.py_docs.md)

### `tensor_segsum`

Occurrences: 4

Context: ...fill(~mask, 0)     # 3. compute actual cumsum     tensor_segsum = torch.cumsum(input_tensor, dim=-2)      # 4. ap...

[View in documentation](modeling_zamba2.py_docs.md)

### `time_step`

Occurrences: 2

Context: ...   else:                 gate, hidden_states_B_C, time_step = torch.split(                     projected_stat...

[View in documentation](modeling_zamba2.py_docs.md)

### `time_step_floor`

Occurrences: 1

Context: ...ime_step_min)             ).clamp(min=self.config.time_step_floor)             # # Inverse of softplus: https://git...

[View in documentation](modeling_zamba2.py_docs.md)

### `time_step_limit`

Occurrences: 4

Context: ...self.chunk_size = config.chunk_size          self.time_step_limit = config.time_step_limit         self.time_step_m...

[View in documentation](modeling_zamba2.py_docs.md)

### `time_step_max`

Occurrences: 4

Context: ...time_step_min = config.time_step_min         self.time_step_max = config.time_step_max          self.conv_dim = s...

[View in documentation](modeling_zamba2.py_docs.md)

### `time_step_min`

Occurrences: 6

Context: ..._step_limit = config.time_step_limit         self.time_step_min = config.time_step_min         self.time_step_max...

[View in documentation](modeling_zamba2.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...         return output if return_dict else output.to_tuple()      def _update_causal_mask(self, attention_ma...

[View in documentation](modeling_zamba2.py_docs.md)

### `token_indices`

Occurrences: 2

Context: ...en_id).to(logits.device, torch.int32)             token_indices = torch.arange(input_ids.shape[-1], device=logits...

[View in documentation](modeling_zamba2.py_docs.md)

### `torch`

Occurrences: 193

Context: ...e from typing import Any, Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_zamba2.py_docs.md)

### `torch.nn`

Occurrences: 4

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_zamba2.py_docs.md)

### `torch_forward`

Occurrences: 2

Context: ...utput)         return out      # fmt: off     def torch_forward(self, input_states, cache_params: Optional[Zamba2...

[View in documentation](modeling_zamba2.py_docs.md)

### `transformer_hidden_states`

Occurrences: 10

Context: ...n_ids: Optional[torch.LongTensor] = None,         transformer_hidden_states: Optional[torch.Tensor] = None,         **kwargs,...

[View in documentation](modeling_zamba2.py_docs.md)

### `transformer_layers`

Occurrences: 4

Context: ...n_mamba_heads = config.n_mamba_heads         self.transformer_layers = []         self._modules = {}         self._par...

[View in documentation](modeling_zamba2.py_docs.md)

### `transformer_outputs`

Occurrences: 6

Context: ...ot None else self.config.use_return_dict          transformer_outputs = self.model(             input_ids,             ...

[View in documentation](modeling_zamba2.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...   This file was automatically generated from src/transformers/models/zamba2/modular_zamba2.py. #               ...

[View in documentation](modeling_zamba2.py_docs.md)

### `transformers.models.jamba.modeling_jamba.JambaForCausalLM`

Occurrences: 1

Context: ...a_layers))         return layers   # Adapted from transformers.models.jamba.modeling_jamba.JambaForCausalLM with Jamba->Zamba2, JAMBA->ZAMBA2 class Zamba2For...

[View in documentation](modeling_zamba2.py_docs.md)

### `transformers.models.mistral.modeling_mistral.MistralAttention`

Occurrences: 1

Context: ...tention Is All You Need' paper.      Adapted from transformers.models.mistral.modeling_mistral.MistralAttention:     The input dimension here is attention_hidden...

[View in documentation](modeling_zamba2.py_docs.md)

### `typing`

Occurrences: 1

Context: ... import Callable from itertools import cycle from typing import Any, Optional, Union  import torch from to...

[View in documentation](modeling_zamba2.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_zamba2.py_docs.md)

### `update`

Occurrences: 4

Context: ...elf):         return len(self.key_cache)      def update(         self,         key_states: torch.Tensor, ...

[View in documentation](modeling_zamba2.py_docs.md)

### `update_conv_state`

Occurrences: 1

Context: ...turn self.key_cache[layer_idx].shape[-2]      def update_conv_state(         self, layer_idx: int, new_conv_state: to...

[View in documentation](modeling_zamba2.py_docs.md)

### `use_cache`

Occurrences: 31

Context: ...    returned tensors for more detail.             use_cache (`bool`, *optional*):                 If set to `...

[View in documentation](modeling_zamba2.py_docs.md)

### `use_conv_bias`

Occurrences: 3

Context: ...)         self.layer_idx = layer_idx         self.use_conv_bias = config.use_conv_bias         self.activation = ...

[View in documentation](modeling_zamba2.py_docs.md)

### `use_long_context`

Occurrences: 2

Context: ...    if config.use_mem_rope:             if config.use_long_context:                 logger.warning_once(            ...

[View in documentation](modeling_zamba2.py_docs.md)

### `use_mem_eff_path`

Occurrences: 3

Context: ... "silu"         self.act = nn.SiLU()         self.use_mem_eff_path = config.use_mem_eff_path          self.n_groups ...

[View in documentation](modeling_zamba2.py_docs.md)

### `use_mem_rope`

Occurrences: 2

Context: ...en_shape).transpose(1, 2)          if self.config.use_mem_rope:             cos, sin = position_embeddings      ...

[View in documentation](modeling_zamba2.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if (input_ids is None) ^ (inputs_embeds ...

[View in documentation](modeling_zamba2.py_docs.md)

### `use_shared_attention_adapter`

Occurrences: 2

Context: ...      self.block_id = block_id          if config.use_shared_attention_adapter:             self.linear_q_adapter_list = nn.Modu...

[View in documentation](modeling_zamba2.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...e_heads * self.head_dim, bias=False)         self.v_proj = nn.Linear(config.attention_hidden_size, config....

[View in documentation](modeling_zamba2.py_docs.md)

### `value_cache`

Occurrences: 11

Context: ...as two sets of lists of tensors: `key_cache` and `value_cache` for attention cache and `conv_states`     and `s...

[View in documentation](modeling_zamba2.py_docs.md)

### `value_states`

Occurrences: 13

Context: ...  self,         key_states: torch.Tensor,         value_states: torch.Tensor,         layer_idx: int,         ca...

[View in documentation](modeling_zamba2.py_docs.md)

### `variance_epsilon`

Occurrences: 6

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps         self.group_size = group_size      d...

[View in documentation](modeling_zamba2.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_zamba2.py_docs.md)

### `warning_once`

Occurrences: 4

Context: ...if not is_fast_path_available:             logger.warning_once(                 "The fast path is not available ...

[View in documentation](modeling_zamba2.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...    else:                 previous_states = torch.zeros_like(states[:, :1])             states = torch.cat([pr...

[View in documentation](modeling_zamba2.py_docs.md)

