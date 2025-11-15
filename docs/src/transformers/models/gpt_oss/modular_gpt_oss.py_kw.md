# Keywords: modular_gpt_oss.py

**File**: `src/transformers/models/gpt_oss/modular_gpt_oss.py`
**Keywords extracted**: 176

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `Cache`

Occurrences: 4

Context: ...initialization as init from ...cache_utils import Cache, DynamicCache from ...integrations.hub_kernels im...

[View in documentation](modular_gpt_oss.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...ns under the License. from collections.abc import Callable from typing import Optional  import torch from to...

[View in documentation](modular_gpt_oss.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...ization as init from ...cache_utils import Cache, DynamicCache from ...integrations.hub_kernels import use_kerne...

[View in documentation](modular_gpt_oss.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None...

[View in documentation](modular_gpt_oss.py_docs.md)

### `GptOssAttention`

Occurrences: 4

Context: ...us()     return attn_output, attn_weights   class GptOssAttention(Qwen2Attention):     def __init__(self, config: G...

[View in documentation](modular_gpt_oss.py_docs.md)

### `GptOssConfig`

Occurrences: 3

Context: ...otaryEmbedding from .configuration_gpt_oss import GptOssConfig   logger = logging.get_logger(__name__)   class G...

[View in documentation](modular_gpt_oss.py_docs.md)

### `GptOssDecoderLayer`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class GptOssDecoderLayer(LlamaDecoderLayer):     def __init__(self, config...

[View in documentation](modular_gpt_oss.py_docs.md)

### `GptOssExperts`

Occurrences: 3

Context: ...).to(input_dtype)  # main diff with Llama   class GptOssExperts(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `GptOssForCausalLM`

Occurrences: 2

Context: ...ast_key_values=past_key_values,         )   class GptOssForCausalLM(MixtralForCausalLM):     pass   class GptOssForSe...

[View in documentation](modular_gpt_oss.py_docs.md)

### `GptOssForSequenceClassification`

Occurrences: 2

Context: ...ForCausalLM(MixtralForCausalLM):     pass   class GptOssForSequenceClassification(MixtralForSequenceClassification):     pass   cla...

[View in documentation](modular_gpt_oss.py_docs.md)

### `GptOssForTokenClassification`

Occurrences: 2

Context: ...xtralForSequenceClassification):     pass   class GptOssForTokenClassification(MixtralForTokenClassification):     pass   __all_...

[View in documentation](modular_gpt_oss.py_docs.md)

### `GptOssMLP`

Occurrences: 2

Context: ...kernel_forward_from_hub("MegaBlocksMoeMLP") class GptOssMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `GptOssModel`

Occurrences: 2

Context: ...t.normal_(module.bias, mean=0.0, std=std)   class GptOssModel(MixtralModel):     _no_split_modules = ["GptOssDe...

[View in documentation](modular_gpt_oss.py_docs.md)

### `GptOssPreTrainedModel`

Occurrences: 2

Context: ...idden_states         return hidden_states   class GptOssPreTrainedModel(LlamaPreTrainedModel):     _keep_in_fp32_modules ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `GptOssRMSNorm`

Occurrences: 3

Context: ...g   logger = logging.get_logger(__name__)   class GptOssRMSNorm(LlamaRMSNorm):     def forward(self, hidden_state...

[View in documentation](modular_gpt_oss.py_docs.md)

### `GptOssRotaryEmbedding`

Occurrences: 1

Context: ...         return routed_out, router_scores   class GptOssRotaryEmbedding(Qwen2RotaryEmbedding):     @torch.no_grad()     @...

[View in documentation](modular_gpt_oss.py_docs.md)

### `GptOssTopKRouter`

Occurrences: 4

Context: ...tes.sum(dim=0)         return next_states   class GptOssTopKRouter(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modular_gpt_oss.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 2

Context: ...l_inputs from ..llama.modeling_llama import (     LlamaDecoderLayer,     LlamaPreTrainedModel,     LlamaRMSNorm,     ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `LlamaPreTrainedModel`

Occurrences: 2

Context: ...odeling_llama import (     LlamaDecoderLayer,     LlamaPreTrainedModel,     LlamaRMSNorm,     repeat_kv, ) from ..mixtra...

[View in documentation](modular_gpt_oss.py_docs.md)

### `LongTensor`

Occurrences: 7

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.Lon...

[View in documentation](modular_gpt_oss.py_docs.md)

### `MixtralForSequenceClassification`

Occurrences: 2

Context: ...ling_mixtral import (     MixtralForCausalLM,     MixtralForSequenceClassification,     MixtralForTokenClassification,     MixtralMo...

[View in documentation](modular_gpt_oss.py_docs.md)

### `MixtralForTokenClassification`

Occurrences: 2

Context: ...usalLM,     MixtralForSequenceClassification,     MixtralForTokenClassification,     MixtralModel, ) from ..qwen2.modeling_qwen2 ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `MixtralModel`

Occurrences: 2

Context: ...ification,     MixtralForTokenClassification,     MixtralModel, ) from ..qwen2.modeling_qwen2 import Qwen2Attent...

[View in documentation](modular_gpt_oss.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 3

Context: ...causal_mask from ...modeling_outputs import (     MoeModelOutputWithPast, ) from ...modeling_rope_utils import dynamic_rop...

[View in documentation](modular_gpt_oss.py_docs.md)

### `Optional`

Occurrences: 19

Context: ...ollections.abc import Callable from typing import Optional  import torch from torch import nn from torch.nn ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `OutputRecorder`

Occurrences: 2

Context: ...ring,     logging, ) from ...utils.generic import OutputRecorder, check_model_inputs from ..llama.modeling_llama i...

[View in documentation](modular_gpt_oss.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_gpt_oss.py_docs.md)

### `Qwen2Attention`

Occurrences: 2

Context: ...ixtralModel, ) from ..qwen2.modeling_qwen2 import Qwen2Attention, Qwen2RotaryEmbedding from .configuration_gpt_oss...

[View in documentation](modular_gpt_oss.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ...ng_utils import Unpack from ...utils import (     TransformersKwargs,     auto_docstring,     logging, ) from ...utils...

[View in documentation](modular_gpt_oss.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import (     TransformersKwargs,   ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_gpt_oss.py_docs.md)

### `__init__`

Occurrences: 10

Context: ...h Llama   class GptOssExperts(nn.Module):     def __init__(self, config):         super().__init__()        ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `_apply_rotary_emb`

Occurrences: 3

Context: ...    return cos.to(x.dtype), sin.to(x.dtype)   def _apply_rotary_emb(     x: torch.Tensor,     cos: torch.Tensor,     ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...OssAttention,     }      @torch.no_grad()     def _init_weights(self, module):         PreTrainedModel._init_weig...

[View in documentation](modular_gpt_oss.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...return torch.cat((first_, second_), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modular_gpt_oss.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ....num_attention_heads * self.head_dim, bias=config.attention_bias         )         self.k_proj = nn.Linear(       ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...       dropout=0.0 if not self.training else self.attention_dropout,             scaling=self.scaling,             sl...

[View in documentation](modular_gpt_oss.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_gpt_oss.py_docs.md)

### `attention_mask`

Occurrences: 13

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `attention_scaling`

Occurrences: 2

Context: ...   emb = freqs             cos = emb.cos() * self.attention_scaling             sin = emb.sin() * self.attention_scal...

[View in documentation](modular_gpt_oss.py_docs.md)

### `attention_type`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.attention_type = config.layer_types[layer_idx]      def forward(...

[View in documentation](modular_gpt_oss.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...(scores, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modular_gpt_oss.py_docs.md)

### `attn_weights`

Occurrences: 9

Context: ...repeat_kv(value, module.num_key_value_groups)     attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modular_gpt_oss.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...rom ...utils import (     TransformersKwargs,     auto_docstring,     logging, ) from ...utils.generic import Outp...

[View in documentation](modular_gpt_oss.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ... Args:             hidden_states (torch.Tensor): (batch_size, seq_len, hidden_size)             selected_exper...

[View in documentation](modular_gpt_oss.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ...      if past_key_values is not None:             cache_kwargs = {"cache_position": cache_position}             ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `cache_position`

Occurrences: 14

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modular_gpt_oss.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...F  from ... import initialization as init from ...cache_utils import Cache, DynamicCache from ...integrations.h...

[View in documentation](modular_gpt_oss.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modular_gpt_oss.py_docs.md)

### `causal_mask_mapping`

Occurrences: 3

Context: ...ared by e.g. `generate`         if not isinstance(causal_mask_mapping := attention_mask, dict):             mask_kwargs...

[View in documentation](modular_gpt_oss.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...g, ) from ...utils.generic import OutputRecorder, check_model_inputs from ..llama.modeling_llama import (     LlamaDec...

[View in documentation](modular_gpt_oss.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Callable from typing import Optional  impo...

[View in documentation](modular_gpt_oss.py_docs.md)

### `combined_logits`

Occurrences: 6

Context: ...pand(query.shape[0], -1, query.shape[-2], -1)     combined_logits = torch.cat([attn_weights, sinks], dim=-1)      #...

[View in documentation](modular_gpt_oss.py_docs.md)

### `configuration_gpt_oss`

Occurrences: 1

Context: ...import Qwen2Attention, Qwen2RotaryEmbedding from .configuration_gpt_oss import GptOssConfig   logger = logging.get_logger...

[View in documentation](modular_gpt_oss.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...nel_forward_from_hub from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modular_gpt_oss.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 2

Context: ... from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeling_outputs import (     MoeModelOut...

[View in documentation](modular_gpt_oss.py_docs.md)

### `current_state`

Occurrences: 2

Context: ...ch.where(expert_mask[expert_idx])                 current_state = hidden_states[token_idx]                 gate_u...

[View in documentation](modular_gpt_oss.py_docs.md)

### `decoder_layer`

Occurrences: 3

Context: ...ary_emb(hidden_states, position_ids)          for decoder_layer in self.layers:             hidden_states = decod...

[View in documentation](modular_gpt_oss.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modular_gpt_oss.py_docs.md)

### `down_proj`

Occurrences: 4

Context: ...f.num_experts, 2 * self.expert_dim))         self.down_proj = nn.Parameter(torch.empty((self.num_experts, sel...

[View in documentation](modular_gpt_oss.py_docs.md)

### `down_proj_bias`

Occurrences: 4

Context: ...self.expert_dim, self.hidden_size)))         self.down_proj_bias = nn.Parameter(torch.zeros(self.num_experts, self...

[View in documentation](modular_gpt_oss.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: ...putWithPast, ) from ...modeling_rope_utils import dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_gpt_oss.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...mb(k, cos, sin)     return q_embed, k_embed   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ..._embeds is None:             inputs_embeds = self.embed_tokens(input_ids)          if cache_position is None:   ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `expert_dim`

Occurrences: 4

Context: ...elf.hidden_size = config.hidden_size         self.expert_dim = self.intermediate_size         self.gate_up_pro...

[View in documentation](modular_gpt_oss.py_docs.md)

### `expert_hit`

Occurrences: 2

Context: ...       # are hit this time around                 expert_hit = torch.greater(expert_mask.sum(dim=(-1, -2)), 0)...

[View in documentation](modular_gpt_oss.py_docs.md)

### `expert_idx`

Occurrences: 11

Context: ...k.sum(dim=(-1, -2)), 0).nonzero()             for expert_idx in expert_hit[:]:                 # expert_idx on...

[View in documentation](modular_gpt_oss.py_docs.md)

### `expert_mask`

Occurrences: 5

Context: ...            with torch.no_grad():                 expert_mask = torch.nn.functional.one_hot(                   ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `first_half`

Occurrences: 3

Context: ...or,     sin: torch.Tensor, ) -> torch.Tensor:     first_half, second_half = torch.chunk(x, 2, dim=-1)     firs...

[View in documentation](modular_gpt_oss.py_docs.md)

### `forward`

Occurrences: 8

Context: ...e__)   class GptOssRMSNorm(LlamaRMSNorm):     def forward(self, hidden_states):         input_dtype = hidde...

[View in documentation](modular_gpt_oss.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...         causal_mask_mapping = {                 "full_attention": create_causal_mask(**mask_kwargs),             ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `functional`

Occurrences: 4

Context: ...t torch from torch import nn from torch.nn import functional as F  from ... import initialization as init from...

[View in documentation](modular_gpt_oss.py_docs.md)

### `gate_up`

Occurrences: 6

Context: ..._state = hidden_states[token_idx]                 gate_up = current_state @ self.gate_up_proj[expert_idx] +...

[View in documentation](modular_gpt_oss.py_docs.md)

### `gate_up_proj`

Occurrences: 4

Context: ....expert_dim = self.intermediate_size         self.gate_up_proj = nn.Parameter(torch.zeros(self.num_experts, self...

[View in documentation](modular_gpt_oss.py_docs.md)

### `gate_up_proj_bias`

Occurrences: 4

Context: ...f.hidden_size, 2 * self.expert_dim))         self.gate_up_proj_bias = nn.Parameter(torch.zeros(self.num_experts, 2 * ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `gated_output`

Occurrences: 2

Context: ... torch.sigmoid(gate * self.alpha)                 gated_output = (up + 1) * glu                 out = gated_outp...

[View in documentation](modular_gpt_oss.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...on_gpt_oss import GptOssConfig   logger = logging.get_logger(__name__)   class GptOssRMSNorm(LlamaRMSNorm):   ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `head_dim`

Occurrences: 5

Context: ...ig.hidden_size, config.num_attention_heads * self.head_dim, bias=config.attention_bias         )         sel...

[View in documentation](modular_gpt_oss.py_docs.md)

### `hidden_dim`

Occurrences: 3

Context: ...m_experts = config.num_local_experts         self.hidden_dim = config.hidden_size         self.weight = nn.Par...

[View in documentation](modular_gpt_oss.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_gpt_oss.py_docs.md)

### `hidden_size`

Occurrences: 20

Context: ...m_experts = config.num_local_experts         self.hidden_size = config.hidden_size         self.expert_dim = se...

[View in documentation](modular_gpt_oss.py_docs.md)

### `hidden_states`

Occurrences: 61

Context: ...ptOssRMSNorm(LlamaRMSNorm):     def forward(self, hidden_states):         input_dtype = hidden_states.dtype      ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `hub_kernels`

Occurrences: 1

Context: ...s import Cache, DynamicCache from ...integrations.hub_kernels import use_kernel_forward_from_hub from ...maskin...

[View in documentation](modular_gpt_oss.py_docs.md)

### `index_add_`

Occurrences: 1

Context: ...dx, expert_idx, None]                 next_states.index_add_(0, token_idx, weighted_output.to(hidden_states.dt...

[View in documentation](modular_gpt_oss.py_docs.md)

### `initialization`

Occurrences: 1

Context: ... torch.nn import functional as F  from ... import initialization as init from ...cache_utils import Cache, Dynamic...

[View in documentation](modular_gpt_oss.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...t_weights(self, module)         std = self.config.initializer_range         if isinstance(module, GptOssExperts):    ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...m):     def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modular_gpt_oss.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...          "config": self.config,                 "input_embeds": inputs_embeds,                 "attention_mask"...

[View in documentation](modular_gpt_oss.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_gpt_oss.py_docs.md)

### `input_layernorm`

Occurrences: 3

Context: ...        self.mlp = GptOssMLP(config)         self.input_layernorm = GptOssRMSNorm(config.hidden_size, eps=config.rm...

[View in documentation](modular_gpt_oss.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...  ) -> tuple[torch.Tensor, torch.Tensor]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_gpt_oss.py_docs.md)

### `inputs_embeds`

Occurrences: 9

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_gpt_oss.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ... config):         super().__init__()         self.intermediate_size = config.intermediate_size         self.num_exper...

[View in documentation](modular_gpt_oss.py_docs.md)

### `inv_freq`

Occurrences: 1

Context: ..., position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(position_ids.shape[...

[View in documentation](modular_gpt_oss.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modular_gpt_oss.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ...     q_embed = _apply_rotary_emb(q, cos, sin)     k_embed = _apply_rotary_emb(k, cos, sin)     return q_emb...

[View in documentation](modular_gpt_oss.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.k_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modular_gpt_oss.py_docs.md)

### `key_states`

Occurrences: 9

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...       return MoeModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_gpt_oss.py_docs.md)

### `layer_idx`

Occurrences: 8

Context: ...on):     def __init__(self, config: GptOssConfig, layer_idx: int):         super().__init__(config, layer_idx...

[View in documentation](modular_gpt_oss.py_docs.md)

### `layer_types`

Occurrences: 1

Context: ...ms_norm_eps)         self.attention_type = config.layer_types[layer_idx]      def forward(         self,       ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `mask_kwargs`

Occurrences: 3

Context: ...ask_mapping := attention_mask, dict):             mask_kwargs = {                 "config": self.config,       ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ernels import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask, create_sliding_window_...

[View in documentation](modular_gpt_oss.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...t OutputRecorder, check_model_inputs from ..llama.modeling_llama import (     LlamaDecoderLayer,     LlamaPreTrain...

[View in documentation](modular_gpt_oss.py_docs.md)

### `modeling_mixtral`

Occurrences: 1

Context: ...    LlamaRMSNorm,     repeat_kv, ) from ..mixtral.modeling_mixtral import (     MixtralForCausalLM,     MixtralForSe...

[View in documentation](modular_gpt_oss.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...l_mask, create_sliding_window_causal_mask from ...modeling_outputs import (     MoeModelOutputWithPast, ) from ...mo...

[View in documentation](modular_gpt_oss.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...ts import (     MoeModelOutputWithPast, ) from ...modeling_rope_utils import dynamic_rope_update from ...modeling_utils...

[View in documentation](modular_gpt_oss.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ing_rope_utils import dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modular_gpt_oss.py_docs.md)

### `next_states`

Occurrences: 14

Context: ...evice.type == "cpu" or self.training:             next_states = torch.zeros_like(hidden_states, dtype=hidden_st...

[View in documentation](modular_gpt_oss.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...vice=hidden_states.device)             with torch.no_grad():                 expert_mask = torch.nn.functio...

[View in documentation](modular_gpt_oss.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...nn.Linear(             config.hidden_size, config.num_attention_heads * self.head_dim, bias=config.attention_bias      ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...onal.one_hot(                     router_indices, num_classes=num_experts + 1                 )  # masking is a...

[View in documentation](modular_gpt_oss.py_docs.md)

### `num_experts`

Occurrences: 17

Context: ...iate_size = config.intermediate_size         self.num_experts = config.num_local_experts         self.hidden_si...

[View in documentation](modular_gpt_oss.py_docs.md)

### `num_experts_per_tok`

Occurrences: 1

Context: ...   super().__init__()         self.top_k = config.num_experts_per_tok         self.num_experts = config.num_local_exper...

[View in documentation](modular_gpt_oss.py_docs.md)

### `num_key_value_groups`

Occurrences: 2

Context: ...kwargs, ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modular_gpt_oss.py_docs.md)

### `num_key_value_heads`

Occurrences: 2

Context: ...nn.Linear(             config.hidden_size, config.num_key_value_heads * self.head_dim, bias=config.attention_bias      ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `num_local_experts`

Occurrences: 2

Context: ...termediate_size         self.num_experts = config.num_local_experts         self.hidden_size = config.hidden_size    ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `num_tokens`

Occurrences: 1

Context: ...= hidden_states.reshape(-1, self.hidden_size)  # (num_tokens, hidden_size)         num_experts = routing_weigh...

[View in documentation](modular_gpt_oss.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.o_proj = nn.Linear(             config.num_attention_hea...

[View in documentation](modular_gpt_oss.py_docs.md)

### `one_hot`

Occurrences: 1

Context: ...                expert_mask = torch.nn.functional.one_hot(                     router_indices, num_classes=...

[View in documentation](modular_gpt_oss.py_docs.md)

### `past_key_values`

Occurrences: 17

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_gpt_oss.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_gpt_oss.py_docs.md)

### `position_ids`

Occurrences: 16

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modular_gpt_oss.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modular_gpt_oss.py_docs.md)

### `post_attention_layernorm`

Occurrences: 3

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = GptOssRMSNorm(config.hidden_size, eps=config.rm...

[View in documentation](modular_gpt_oss.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import (     Transfor...

[View in documentation](modular_gpt_oss.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = _apply_rotary_emb(q, cos, sin)     k_embed = _a...

[View in documentation](modular_gpt_oss.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ... super().__init__(config, layer_idx)         self.q_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modular_gpt_oss.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_gpt_oss.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ...,     LlamaPreTrainedModel,     LlamaRMSNorm,     repeat_kv, ) from ..mixtral.modeling_mixtral import (     M...

[View in documentation](modular_gpt_oss.py_docs.md)

### `rms_norm_eps`

Occurrences: 2

Context: ...rm = GptOssRMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = GptOssRM...

[View in documentation](modular_gpt_oss.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ... inputs_embeds         position_embeddings = self.rotary_emb(hidden_states, position_ids)          for decoder...

[View in documentation](modular_gpt_oss.py_docs.md)

### `routed_out`

Occurrences: 2

Context: ...uter_indices = self.router(hidden_states)         routed_out = self.experts(hidden_states, router_indices, rou...

[View in documentation](modular_gpt_oss.py_docs.md)

### `router_indices`

Occurrences: 7

Context: ...   def forward(self, hidden_states: torch.Tensor, router_indices=None, routing_weights=None) -> torch.Tensor:     ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `router_logits`

Occurrences: 4

Context: ...idden_states.reshape(-1, self.hidden_dim)         router_logits = F.linear(hidden_states, self.weight, self.bias)...

[View in documentation](modular_gpt_oss.py_docs.md)

### `router_scores`

Occurrences: 5

Context: ...lue, dim=1, dtype=router_top_value.dtype)         router_scores = torch.zeros_like(router_logits).scatter_(1, rou...

[View in documentation](modular_gpt_oss.py_docs.md)

### `router_top_value`

Occurrences: 5

Context: ...ght, self.bias)  # (seq_len, num_experts)         router_top_value, router_indices = torch.topk(router_logits, self....

[View in documentation](modular_gpt_oss.py_docs.md)

### `routing_weights`

Occurrences: 5

Context: ...hidden_states: torch.Tensor, router_indices=None, routing_weights=None) -> torch.Tensor:         """         When t...

[View in documentation](modular_gpt_oss.py_docs.md)

### `s_aux`

Occurrences: 1

Context: ...           position_ids=position_ids,             s_aux=self.sinks,  # diff with Llama             **kwar...

[View in documentation](modular_gpt_oss.py_docs.md)

### `second_half`

Occurrences: 3

Context: ... torch.Tensor, ) -> torch.Tensor:     first_half, second_half = torch.chunk(x, 2, dim=-1)     first_ = first_ha...

[View in documentation](modular_gpt_oss.py_docs.md)

### `selected_experts`

Occurrences: 1

Context: ...): (batch_size, seq_len, hidden_size)             selected_experts (torch.Tensor): (batch_size * token_num, top_k)  ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...elf.hidden_size = config.hidden_size         self.self_attn = GptOssAttention(config=config, layer_idx=layer_...

[View in documentation](modular_gpt_oss.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...       hidden_states (torch.Tensor): (batch_size, seq_len, hidden_size)             selected_experts (torch...

[View in documentation](modular_gpt_oss.py_docs.md)

### `sliding_attention`

Occurrences: 1

Context: ...eate_causal_mask(**mask_kwargs),                 "sliding_attention": create_sliding_window_causal_mask(**mask_kwargs...

[View in documentation](modular_gpt_oss.py_docs.md)

### `sliding_window`

Occurrences: 2

Context: ...ut,             scaling=self.scaling,             sliding_window=self.sliding_window,             position_ids=pos...

[View in documentation](modular_gpt_oss.py_docs.md)

### `token_idx`

Occurrences: 4

Context: ...     with torch.no_grad():                     _, token_idx = torch.where(expert_mask[expert_idx])           ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `token_num`

Occurrences: 2

Context: ...   selected_experts (torch.Tensor): (batch_size * token_num, top_k)             routing_weights (torch.Tensor...

[View in documentation](modular_gpt_oss.py_docs.md)

### `top_k`

Occurrences: 5

Context: ..._experts (torch.Tensor): (batch_size * token_num, top_k)             routing_weights (torch.Tensor): (bat...

[View in documentation](modular_gpt_oss.py_docs.md)

### `torch`

Occurrences: 68

Context: ...port Callable from typing import Optional  import torch from torch import nn from torch.nn import functio...

[View in documentation](modular_gpt_oss.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ... Optional  import torch from torch import nn from torch.nn import functional as F  from ... import initializ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. from collections.abc import Callable from typing import Optional  import torch from torch import n...

[View in documentation](modular_gpt_oss.py_docs.md)

### `unsqueeze_dim`

Occurrences: 3

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     cos = cos.unsqueeze(unsqueeze_dim)     si...

[View in documentation](modular_gpt_oss.py_docs.md)

### `use_cache`

Occurrences: 7

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...amicCache from ...integrations.hub_kernels import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask, ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.v_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modular_gpt_oss.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modular_gpt_oss.py_docs.md)

### `variance_epsilon`

Occurrences: 1

Context: ...tes = hidden_states * torch.rsqrt(variance + self.variance_epsilon)         return (self.weight * hidden_states).to(...

[View in documentation](modular_gpt_oss.py_docs.md)

### `weighted_output`

Occurrences: 2

Context: ...+ self.down_proj_bias[expert_idx]                 weighted_output = out * routing_weights[token_idx, expert_idx, No...

[View in documentation](modular_gpt_oss.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ...or self.training:             next_states = torch.zeros_like(hidden_states, dtype=hidden_states.dtype, device=...

[View in documentation](modular_gpt_oss.py_docs.md)

