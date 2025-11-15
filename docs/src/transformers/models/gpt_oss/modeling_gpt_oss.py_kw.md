# Keywords: modeling_gpt_oss.py

**File**: `src/transformers/models/gpt_oss/modeling_gpt_oss.py`
**Keywords extracted**: 235

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, GptOssForCausalLM          >>> model = GptOssFor...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `Cache`

Occurrences: 5

Context: ...initialization as init from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...ns under the License. from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...ization as init from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_gpt_oss.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...integrations.hub_kernels import use_kerne...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `GenericForSequenceClassification`

Occurrences: 2

Context: ..._causal_mask from ...modeling_layers import (     GenericForSequenceClassification,     GenericForTokenClassification,     GradientC...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `GenericForTokenClassification`

Occurrences: 2

Context: ...mport (     GenericForSequenceClassification,     GenericForTokenClassification,     GradientCheckpointingLayer, ) from ...modeli...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `GptOss`

Occurrences: 2

Context: ...el = GptOssForCausalLM.from_pretrained("mistralai/GptOss-8x7B-v0.1")         >>> tokenizer = AutoTokenizer...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `GptOssAttention`

Occurrences: 4

Context: ...us()     return attn_output, attn_weights   class GptOssAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `GptOssConfig`

Occurrences: 7

Context: ...k_model_inputs from .configuration_gpt_oss import GptOssConfig   @use_kernel_forward_from_hub("RMSNorm") class G...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `GptOssDecoderLayer`

Occurrences: 5

Context: ...         return attn_output, attn_weights   class GptOssDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `GptOssExperts`

Occurrences: 3

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class GptOssExperts(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `GptOssForCausalLM`

Occurrences: 4

Context: ...verall_loss * num_experts   @auto_docstring class GptOssForCausalLM(GptOssPreTrainedModel, GenerationMixin):     _tie...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `GptOssForSequenceClassification`

Occurrences: 2

Context: ...r_logits=outputs.router_logits,         )   class GptOssForSequenceClassification(GenericForSequenceClassification, GptOssPreTraine...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `GptOssForTokenClassification`

Occurrences: 2

Context: ...ication, GptOssPreTrainedModel):     pass   class GptOssForTokenClassification(GenericForTokenClassification, GptOssPreTrainedMo...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `GptOssMLP`

Occurrences: 2

Context: ...kernel_forward_from_hub("MegaBlocksMoeMLP") class GptOssMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `GptOssModel`

Occurrences: 3

Context: ....bias, mean=0.0, std=std)   @auto_docstring class GptOssModel(GptOssPreTrainedModel):     _no_split_modules = [...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `GptOssPreTrainedModel`

Occurrences: 6

Context: ...     return hidden_states   @auto_docstring class GptOssPreTrainedModel(PreTrainedModel):     config: GptOssConfig     ba...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `GptOssRMSNorm`

Occurrences: 5

Context: ...g   @use_kernel_forward_from_hub("RMSNorm") class GptOssRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `GptOssRotaryEmbedding`

Occurrences: 2

Context: ...         return routed_out, router_scores   class GptOssRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `GptOssTopKRouter`

Occurrences: 4

Context: ...tes.sum(dim=0)         return next_states   class GptOssTopKRouter(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ification,     GenericForTokenClassification,     GradientCheckpointingLayer, ) from ...modeling_outputs import MoeCausalLMOut...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `LongTensor`

Occurrences: 12

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.Lon...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..._size, self.padding_idx)         self.layers = nn.ModuleList(             [GptOssDecoderLayer(config, layer_id...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `MoeCausalLMOutputWithPast`

Occurrences: 3

Context: ...kpointingLayer, ) from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_uti...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 4

Context: ...odeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNC...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `Optional`

Occurrences: 33

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `OutputRecorder`

Occurrences: 2

Context: ...ng, can_return_tuple from ...utils.generic import OutputRecorder, check_model_inputs from .configuration_gpt_oss i...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `TransformersKwargs`

Occurrences: 5

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.g...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `Unpack`

Occurrences: 5

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `__init__`

Occurrences: 18

Context: ...RMSNorm") class GptOssRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """        ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `_apply_rotary_emb`

Occurrences: 3

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def _apply_rotary_emb(     x: torch.Tensor,     cos: torch.Tensor,     ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...x_attention = False      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...return torch.cat((first_, second_), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ....num_attention_heads * self.head_dim, bias=config.attention_bias         )         self.k_proj = nn.Linear(       ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...  self.scaling = self.head_dim**-0.5         self.attention_dropout = config.attention_dropout         self.is_causal...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `attention_mask`

Occurrences: 24

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `attention_type`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.attention_type = config.layer_types[layer_idx]      def forward(...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...(scores, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `attn_weights`

Occurrences: 9

Context: ...repeat_kv(value, module.num_key_value_groups)     attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import Ou...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `aux_loss`

Occurrences: 5

Context: ...gits, labels, self.vocab_size, **kwargs)          aux_loss = None         if output_router_logits:          ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...el(PreTrainedModel):     config: GptOssConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `batch_size`

Occurrences: 14

Context: ... Args:             hidden_states (torch.Tensor): (batch_size, seq_len, hidden_size)             selected_exper...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ...      if past_key_values is not None:             cache_kwargs = {"cache_position": cache_position}             ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `cache_position`

Occurrences: 17

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...F  from ... import initialization as init from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import OutputRecorder, chec...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `causal_mask_mapping`

Occurrences: 3

Context: ...ared by e.g. `generate`         if not isinstance(causal_mask_mapping := attention_mask, dict):             mask_kwargs...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...uple from ...utils.generic import OutputRecorder, check_model_inputs from .configuration_gpt_oss import GptOssConfig  ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...embed_tokens.weight"}     _tp_plan = {"lm_head": "colwise_rep"}     _pp_plan = {"lm_head": (["hidden_states"], ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `combined_logits`

Occurrences: 6

Context: ...pand(query.shape[0], -1, query.shape[-2], -1)     combined_logits = torch.cat([attn_weights, sinks], dim=-1)      #...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `compute_device`

Occurrences: 4

Context: ...0      if isinstance(gate_logits, tuple):         compute_device = gate_logits[0].device         concatenated_gate...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `concatenated_gate_logits`

Occurrences: 3

Context: ...   compute_device = gate_logits[0].device         concatenated_gate_logits = torch.cat([layer_gate.to(compute_device) for la...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `configuration_gpt_oss`

Occurrences: 1

Context: ...c import OutputRecorder, check_model_inputs from .configuration_gpt_oss import GptOssConfig   @use_kernel_forward_from_hu...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...nel_forward_from_hub from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 2

Context: ... from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeling_layers import (     GenericForSe...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `current_state`

Occurrences: 2

Context: ...ch.where(expert_mask[expert_idx])                 current_state = hidden_states[token_idx]                 gate_u...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelOutputWithPast = self.m...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...        )          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelOutputWithPas...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `decoder_layer`

Occurrences: 3

Context: ...ary_emb(hidden_states, position_ids)          for decoder_layer in self.layers:             hidden_states = decod...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `down_proj`

Occurrences: 4

Context: ...f.num_experts, 2 * self.expert_dim))         self.down_proj = nn.Parameter(torch.empty((self.num_experts, sel...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `down_proj_bias`

Occurrences: 4

Context: ...self.expert_dim, self.hidden_size)))         self.down_proj_bias = nn.Parameter(torch.zeros(self.num_experts, self...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...mb(k, cos, sin)     return q_embed, k_embed   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `expert_attention_mask`

Occurrences: 3

Context: ...s as 0 with the same shape of expert_mask         expert_attention_mask = (             attention_mask[None, :, :, None, ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `expert_dim`

Occurrences: 4

Context: ...elf.hidden_size = config.hidden_size         self.expert_dim = self.intermediate_size         self.gate_up_pro...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `expert_hit`

Occurrences: 2

Context: ...       # are hit this time around                 expert_hit = torch.greater(expert_mask.sum(dim=(-1, -2)), 0)...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `expert_idx`

Occurrences: 11

Context: ...k.sum(dim=(-1, -2)), 0).nonzero()             for expert_idx in expert_hit[:]:                 # expert_idx on...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `expert_mask`

Occurrences: 9

Context: ...            with torch.no_grad():                 expert_mask = torch.nn.functional.one_hot(                   ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ....to(input_dtype)  # main diff with Llama      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `first_half`

Occurrences: 3

Context: ...or,     sin: torch.Tensor, ) -> torch.Tensor:     first_half, second_half = torch.chunk(x, 2, dim=-1)     firs...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `forward`

Occurrences: 10

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidde...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...orCausalLM          >>> model = GptOssForCausalLM.from_pretrained("mistralai/GptOss-8x7B-v0.1")         >>> tokeniz...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...         causal_mask_mapping = {                 "full_attention": create_causal_mask(**mask_kwargs),             ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `functional`

Occurrences: 6

Context: ...t torch from torch import nn from torch.nn import functional as F  from ... import initialization as init from...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `gate_logits`

Occurrences: 7

Context: ...es,         )   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch.Tensor], None], ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `gate_up`

Occurrences: 6

Context: ..._state = hidden_states[token_idx]                 gate_up = current_state @ self.gate_up_proj[expert_idx] +...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `gate_up_proj`

Occurrences: 4

Context: ....expert_dim = self.intermediate_size         self.gate_up_proj = nn.Parameter(torch.zeros(self.num_experts, self...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `gate_up_proj_bias`

Occurrences: 4

Context: ...f.hidden_size, 2 * self.expert_dim))         self.gate_up_proj_bias = nn.Parameter(torch.zeros(self.num_experts, 2 * ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `gated_output`

Occurrences: 2

Context: ... torch.sigmoid(gate * self.alpha)                 gated_output = (up + 1) * glu                 out = gated_outp...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `gpt_oss`

Occurrences: 1

Context: ...omatically generated from src/transformers/models/gpt_oss/modular_gpt_oss.py. #               Do NOT edit t...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...GptOssRotaryEmbedding(config=config)         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `head_dim`

Occurrences: 14

Context: ...ters["rope_theta"]         dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_atten...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `hidden_dim`

Occurrences: 3

Context: ...m_experts = config.num_local_experts         self.hidden_dim = config.hidden_size         self.weight = nn.Par...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `hidden_size`

Occurrences: 27

Context: ... GptOssRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """         GptOssRMSNorm is ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `hidden_states`

Occurrences: 72

Context: ...elf.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype      ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `hub_kernels`

Occurrences: 1

Context: ...ation import GenerationMixin from ...integrations.hub_kernels import use_kernel_forward_from_hub from ...maskin...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `index_add_`

Occurrences: 1

Context: ...dx, expert_idx, None]                 next_states.index_add_(0, token_idx, weighted_output.to(hidden_states.dt...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `initialization`

Occurrences: 2

Context: ... torch.nn import functional as F  from ... import initialization as init from ...cache_utils import Cache, Dynamic...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...)._init_weights(module)         std = self.config.initializer_range         if isinstance(module, GptOssExperts):    ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...          "config": self.config,                 "input_embeds": inputs_embeds,                 "attention_mask"...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `input_layernorm`

Occurrences: 3

Context: ...        self.mlp = GptOssMLP(config)         self.input_layernorm = GptOssRMSNorm(config.hidden_size, eps=config.rm...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...  ) -> tuple[torch.Tensor, torch.Tensor]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `inputs_embeds`

Occurrences: 12

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ... config):         super().__init__()         self.intermediate_size = config.intermediate_size         self.num_exper...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...res   class GptOssRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...n_dropout = config.attention_dropout         self.is_causal = True         self.q_proj = nn.Linear(          ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ...     q_embed = _apply_rotary_emb(q, cos, sin)     k_embed = _apply_rotary_emb(k, cos, sin)     return q_emb...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.k_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `key_states`

Occurrences: 9

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...       return MoeModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `layer_gate`

Occurrences: 2

Context: ...ice         concatenated_gate_logits = torch.cat([layer_gate.to(compute_device) for layer_gate in gate_logits]...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `layer_idx`

Occurrences: 11

Context: ..."""      def __init__(self, config: GptOssConfig, layer_idx: int):         super().__init__()         self.la...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelO...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `layer_type`

Occurrences: 2

Context: ...dx: int):         super().__init__()         self.layer_type = config.layer_types[layer_idx] if hasattr(config...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `layer_types`

Occurrences: 3

Context: ...per().__init__()         self.layer_type = config.layer_types[layer_idx] if hasattr(config, "layer_types") else...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}     _tp_pla...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `load_balancing_loss_func`

Occurrences: 2

Context: ... past_key_values=past_key_values,         )   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits, labels, self.vocab_size, **kwargs)       ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `mask_kwargs`

Occurrences: 3

Context: ...ask_mapping := attention_mask, dict):             mask_kwargs = {                 "config": self.config,       ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ernels import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask, create_sliding_window_...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...l_mask, create_sliding_window_causal_mask from ...modeling_layers import (     GenericForSequenceClassification,   ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...cation,     GradientCheckpointingLayer, ) from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputW...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...lLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `modular_gpt_oss`

Occurrences: 2

Context: ...ly generated from src/transformers/models/gpt_oss/modular_gpt_oss.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...ype)   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `next_states`

Occurrences: 14

Context: ...evice.type == "cpu" or self.training:             next_states = torch.zeros_like(hidden_states, dtype=hidden_st...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...vice=hidden_states.device)             with torch.no_grad():                 expert_mask = torch.nn.functio...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...onal.one_hot(                     router_indices, num_classes=num_experts + 1                 )  # masking is a...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `num_experts`

Occurrences: 28

Context: ...iate_size = config.intermediate_size         self.num_experts = config.num_local_experts         self.hidden_si...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `num_experts_per_tok`

Occurrences: 4

Context: ...   super().__init__()         self.top_k = config.num_experts_per_tok         self.num_experts = config.num_local_exper...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = GptOssRMSNorm(con...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...kwargs, ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `num_local_experts`

Occurrences: 3

Context: ...termediate_size         self.num_experts = config.num_local_experts         self.hidden_size = config.hidden_size    ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `num_tokens`

Occurrences: 1

Context: ...= hidden_states.reshape(-1, self.hidden_size)  # (num_tokens, hidden_size)         num_experts = routing_weigh...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.o_proj = nn.Linear(             config.num_attention_hea...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `one_hot`

Occurrences: 2

Context: ...                expert_mask = torch.nn.functional.one_hot(                     router_indices, num_classes=...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `output_router_logits`

Occurrences: 8

Context: ...        use_cache: Optional[bool] = None,         output_router_logits: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `overall_loss`

Occurrences: 2

Context: ...r_per_expert_attention_mask, dim=0         )      overall_loss = torch.sum(tokens_per_expert * router_prob_per_e...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `past_key_values`

Occurrences: 23

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `position_ids`

Occurrences: 19

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `post_attention_layernorm`

Occurrences: 3

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = GptOssRMSNorm(config.hidden_size, eps=config.rm...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs()     @auto_docstring ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = _apply_rotary_emb(q, cos, sin)     k_embed = _a...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ropout         self.is_causal = True         self.q_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: GptOssConfig, de...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ...    return cos.to(x.dtype), sin.to(x.dtype)   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `rms_norm_eps`

Occurrences: 3

Context: ...rm = GptOssRMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = GptOssRM...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = GptOssRotaryEmbedding(config=config)         se...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `routed_out`

Occurrences: 2

Context: ...uter_indices = self.router(hidden_states)         routed_out = self.experts(hidden_states, router_indices, rou...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 3

Context: ...size, config.vocab_size, bias=False)         self.router_aux_loss_coef = config.router_aux_loss_coef         self.num_ex...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `router_indices`

Occurrences: 7

Context: ...   def forward(self, hidden_states: torch.Tensor, router_indices=None, routing_weights=None) -> torch.Tensor:     ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `router_logits`

Occurrences: 7

Context: ...idden_states.reshape(-1, self.hidden_dim)         router_logits = F.linear(hidden_states, self.weight, self.bias)...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `router_per_expert_attention_mask`

Occurrences: 3

Context: ... with the same shape of tokens_per_expert         router_per_expert_attention_mask = (             attention_mask[None, :, :, None] ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `router_prob_per_expert`

Occurrences: 3

Context: ...e probability of routing to these experts         router_prob_per_expert = torch.mean(routing_weights, dim=0)     else:   ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `router_scores`

Occurrences: 5

Context: ...lue, dim=1, dtype=router_top_value.dtype)         router_scores = torch.zeros_like(router_logits).scatter_(1, rou...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `router_top_value`

Occurrences: 5

Context: ...ght, self.bias)  # (seq_len, num_experts)         router_top_value, router_indices = torch.topk(router_logits, self....

[View in documentation](modeling_gpt_oss.py_docs.md)

### `routing_weights`

Occurrences: 9

Context: ...hidden_states: torch.Tensor, router_indices=None, routing_weights=None) -> torch.Tensor:         """         When t...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `s_aux`

Occurrences: 1

Context: ...           position_ids=position_ids,             s_aux=self.sinks,  # diff with Llama             **kwar...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `second_half`

Occurrences: 3

Context: ... torch.Tensor, ) -> torch.Tensor:     first_half, second_half = torch.chunk(x, 2, dim=-1)     first_ = first_ha...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `selected_experts`

Occurrences: 3

Context: ...): (batch_size, seq_len, hidden_size)             selected_experts (torch.Tensor): (batch_size * token_num, top_k)  ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...elf.hidden_size = config.hidden_size         self.self_attn = GptOssAttention(config=config, layer_idx=layer_...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...       hidden_states (torch.Tensor): (batch_size, seq_len, hidden_size)             selected_experts (torch...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `sequence_length`

Occurrences: 7

Context: ...layers tensors of             shape [batch_size X sequence_length, num_experts].         num_experts:             N...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `sliding_attention`

Occurrences: 2

Context: ...ow = config.sliding_window if self.layer_type == "sliding_attention" else None         self.sinks = nn.Parameter(torc...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `sliding_window`

Occurrences: 4

Context: ...bias=config.attention_bias         )         self.sliding_window = config.sliding_window if self.layer_type == "sl...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ... GptOssConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["GptOssDecoderLay...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `token_idx`

Occurrences: 4

Context: ...     with torch.no_grad():                     _, token_idx = torch.where(expert_mask[expert_idx])           ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `token_num`

Occurrences: 2

Context: ...   selected_experts (torch.Tensor): (batch_size * token_num, top_k)             routing_weights (torch.Tensor...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `tokens_per_expert`

Occurrences: 4

Context: ...rcentage of tokens routed to each experts         tokens_per_expert = torch.mean(expert_mask.float(), dim=0)         ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `top_k`

Occurrences: 10

Context: ..._experts (torch.Tensor): (batch_size * token_num, top_k)             routing_weights (torch.Tensor): (bat...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `torch`

Occurrences: 104

Context: ...llable from typing import Optional, Union  import torch from torch import nn from torch.nn import functio...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `torch.nn`

Occurrences: 5

Context: ...al, Union  import torch from torch import nn from torch.nn import functional as F  from ... import initializ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...   This file was automatically generated from src/transformers/models/gpt_oss/modular_gpt_oss.py. #             ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `unsqueeze_dim`

Occurrences: 3

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     cos = cos.unsqueeze(unsqueeze_dim)     si...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `use_cache`

Occurrences: 10

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 3

Context: ...tionMixin from ...integrations.hub_kernels import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask, ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.v_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `weighted_output`

Occurrences: 2

Context: ...+ self.down_proj_bias[expert_idx]                 weighted_output = out * routing_weights[token_idx, expert_idx, No...

[View in documentation](modeling_gpt_oss.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ...or self.training:             next_states = torch.zeros_like(hidden_states, dtype=hidden_states.dtype, device=...

[View in documentation](modeling_gpt_oss.py_docs.md)

