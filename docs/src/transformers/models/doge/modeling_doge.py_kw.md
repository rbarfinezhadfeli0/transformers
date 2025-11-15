# Keywords: modeling_doge.py

**File**: `src/transformers/models/doge/modeling_doge.py`
**Keywords extracted**: 259

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_doge.py_docs.md)

### `AttentionInterface`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import AttentionInterface, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_doge.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, DogeForCausalLM          >>> model = DogeForCaus...

[View in documentation](modeling_doge.py_docs.md)

### `BlockMask`

Occurrences: 4

Context: ...    from torch.nn.attention.flex_attention import BlockMask   @use_kernel_forward_from_hub("RMSNorm") class D...

[View in documentation](modeling_doge.py_docs.md)

### `Cache`

Occurrences: 5

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_doge.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...License.  import math from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_doge.py_docs.md)

### `DogeAttention`

Occurrences: 4

Context: ...flex_attention"] = flex_attention_forward   class DogeAttention(nn.Module):     def __init__(self, config: DogeCo...

[View in documentation](modeling_doge.py_docs.md)

### `DogeCDMoE`

Occurrences: 3

Context: ...self.up_proj(x))         return down_proj   class DogeCDMoE(nn.Module):     def __init__(self, config: DogeCo...

[View in documentation](modeling_doge.py_docs.md)

### `DogeConfig`

Occurrences: 8

Context: ...heck_model_inputs from .configuration_doge import DogeConfig   if is_torch_flex_attn_available():     from tor...

[View in documentation](modeling_doge.py_docs.md)

### `DogeDecoderLayer`

Occurrences: 5

Context: ...      return hidden_states, router_logits   class DogeDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_doge.py_docs.md)

### `DogeForCausalLM`

Occurrences: 4

Context: ...verall_loss * num_experts   @auto_docstring class DogeForCausalLM(DogePreTrainedModel, GenerationMixin):     _tied_...

[View in documentation](modeling_doge.py_docs.md)

### `DogeForSequenceClassification`

Occurrences: 2

Context: ...r_logits=outputs.router_logits,         )   class DogeForSequenceClassification(GenericForSequenceClassification, DogePreTrainedM...

[View in documentation](modeling_doge.py_docs.md)

### `DogeMLP`

Occurrences: 2

Context: ... 0.0, min_dtype)         return attn_mask   class DogeMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_doge.py_docs.md)

### `DogeModel`

Occurrences: 3

Context: ....post_attention_residual)   @auto_docstring class DogeModel(DogePreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_doge.py_docs.md)

### `DogePreTrainedModel`

Occurrences: 5

Context: ...     return hidden_states   @auto_docstring class DogePreTrainedModel(PreTrainedModel):     config: DogeConfig     base...

[View in documentation](modeling_doge.py_docs.md)

### `DogeRMSNorm`

Occurrences: 7

Context: ...k   @use_kernel_forward_from_hub("RMSNorm") class DogeRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_doge.py_docs.md)

### `DogeRotaryEmbedding`

Occurrences: 2

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class DogeRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_doge.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_doge.py_docs.md)

### `FloatTensor`

Occurrences: 5

Context: ... Unpack[TransformersKwargs],     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modeling_doge.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_doge.py_docs.md)

### `GenericForSequenceClassification`

Occurrences: 2

Context: ...window_causal_mask from ...modeling_layers import GenericForSequenceClassification, GradientCheckpointingLayer from ...modeling_outp...

[View in documentation](modeling_doge.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...g_layers import GenericForSequenceClassification, GradientCheckpointingLayer from ...modeling_outputs import MoeCausalLMOutput...

[View in documentation](modeling_doge.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... coding=utf-8 # Copyright 2025 Jingze Shi and the HuggingFace Inc. team. All rights reserved. # # The Doge fami...

[View in documentation](modeling_doge.py_docs.md)

### `LongTensor`

Occurrences: 12

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.Lon...

[View in documentation](modeling_doge.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..._size, self.padding_idx)         self.layers = nn.ModuleList(             [DogeDecoderLayer(config, layer_idx)...

[View in documentation](modeling_doge.py_docs.md)

### `MoeCausalLMOutputWithPast`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_uti...

[View in documentation](modeling_doge.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 4

Context: ...odeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNC...

[View in documentation](modeling_doge.py_docs.md)

### `Optional`

Occurrences: 42

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch import torch.nn.functional a...

[View in documentation](modeling_doge.py_docs.md)

### `OutputRecorder`

Occurrences: 2

Context: ..._flex_attn_available from ...utils.generic import OutputRecorder, check_model_inputs from .configuration_doge impo...

[View in documentation](modeling_doge.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_doge.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...from ...modeling_utils import AttentionInterface, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_doge.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...    scale=scaling,         # Last time checked on PyTorch == 2.5.1: Flex Attention always computes the lse ...

[View in documentation](modeling_doge.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_doge.py_docs.md)

### `SmallDoge`

Occurrences: 3

Context: ...oge family of small language models is trained by SmallDoge Team. # # Licensed under the Apache License, Vers...

[View in documentation](modeling_doge.py_docs.md)

### `TransformersKwargs`

Occurrences: 5

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torch_flex_...

[View in documentation](modeling_doge.py_docs.md)

### `Unpack`

Occurrences: 5

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_doge.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_doge.py_docs.md)

### `__init__`

Occurrences: 16

Context: ...("RMSNorm") class DogeRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """        ...

[View in documentation](modeling_doge.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...ogeAttention,     }      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_doge.py_docs.md)

### `act_fn`

Occurrences: 5

Context: ...f.hidden_size, bias=config.mlp_bias)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_doge.py_docs.md)

### `active_mask`

Occurrences: 4

Context: ...tn_mask.shape[-1] > keep_window_size:             active_mask = torch.zeros_like(attn_mask, dtype=dtype, device...

[View in documentation](modeling_doge.py_docs.md)

### `all_expert_indices`

Occurrences: 13

Context: ...pe     compute_device = gate_logits[0].device     all_expert_indices = []     all_routing_weights = []      for layer_...

[View in documentation](modeling_doge.py_docs.md)

### `all_indices`

Occurrences: 10

Context: ..._x.unsqueeze(-1) + scores_y.unsqueeze(-2)         all_indices = indices_x.unsqueeze(-1) * self.num_keys + indic...

[View in documentation](modeling_doge.py_docs.md)

### `all_routing_weights`

Occurrences: 6

Context: ..._logits[0].device     all_expert_indices = []     all_routing_weights = []      for layer_gate_logits in gate_logits:  ...

[View in documentation](modeling_doge.py_docs.md)

### `all_scores`

Occurrences: 11

Context: ...router_logits.topk(self.num_keys, dim=-1)         all_scores = scores_x.unsqueeze(-1) + scores_y.unsqueeze(-2)...

[View in documentation](modeling_doge.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_doge.py_docs.md)

### `attention_bias`

Occurrences: 5

Context: ....num_attention_heads * self.head_dim, bias=config.attention_bias         )         self.k_proj = nn.Linear(       ...

[View in documentation](modeling_doge.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...  self.scaling = self.head_dim**-0.5         self.attention_dropout = config.attention_dropout         self.keep_wind...

[View in documentation](modeling_doge.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_doge.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...kv(attn_mask, self.num_key_value_groups)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_doge.py_docs.md)

### `attention_mask`

Occurrences: 39

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_doge.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_doge.py_docs.md)

### `attention_weights`

Occurrences: 4

Context: ...x][kv_idx]         return score      attn_output, attention_weights = compile_friendly_flex_attention(         query,...

[View in documentation](modeling_doge.py_docs.md)

### `attn_mask`

Occurrences: 16

Context: ... F.softplus(dt_states)).transpose(-1, -2)         attn_mask = self.prepare_dynamic_mask(             hidden_s...

[View in documentation](modeling_doge.py_docs.md)

### `attn_output`

Occurrences: 14

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_doge.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_doge.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torch_flex_attn_available f...

[View in documentation](modeling_doge.py_docs.md)

### `aux_loss`

Occurrences: 5

Context: ...gits, labels, self.vocab_size, **kwargs)          aux_loss = None         if output_router_logits:          ...

[View in documentation](modeling_doge.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel(PreTrainedModel):     config: DogeConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_doge.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_doge.py_docs.md)

### `batch_idx`

Occurrences: 2

Context: ... :, :, : key.shape[-2]]      def score_mod(score, batch_idx, head_idx, q_idx, kv_idx):         if softcap is ...

[View in documentation](modeling_doge.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modeling_doge.py_docs.md)

### `block_mask`

Occurrences: 4

Context: ...args, ) -> tuple[torch.Tensor, torch.Tensor]:     block_mask = None     causal_mask = None     if isinstance(a...

[View in documentation](modeling_doge.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_doge.py_docs.md)

### `cache_position`

Occurrences: 18

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_doge.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_doge.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torch_flex_attn_available from ...utils.gener...

[View in documentation](modeling_doge.py_docs.md)

### `causal_mask`

Occurrences: 11

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_doge.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...able from ...utils.generic import OutputRecorder, check_model_inputs from .configuration_doge import DogeConfig   if i...

[View in documentation](modeling_doge.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modeling_doge.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... limitations under the License.  import math from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_doge.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...embed_tokens.weight"}     _tp_plan = {"lm_head": "colwise_rep"}     _pp_plan = {"lm_head": (["hidden_states"], ...

[View in documentation](modeling_doge.py_docs.md)

### `compile_friendly_flex_attention`

Occurrences: 2

Context: ...om_hub from ...integrations.flex_attention import compile_friendly_flex_attention from ...masking_utils import create_causal_mask, ...

[View in documentation](modeling_doge.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_doge.py_docs.md)

### `compute_device`

Occurrences: 8

Context: ...n 0      compute_dtype = gate_logits[0].dtype     compute_device = gate_logits[0].device     all_expert_indices = ...

[View in documentation](modeling_doge.py_docs.md)

### `compute_dtype`

Occurrences: 5

Context: ...stance(gate_logits, tuple):         return 0      compute_dtype = gate_logits[0].dtype     compute_device = gate_...

[View in documentation](modeling_doge.py_docs.md)

### `configuration_doge`

Occurrences: 1

Context: ...c import OutputRecorder, check_model_inputs from .configuration_doge import DogeConfig   if is_torch_flex_attn_availab...

[View in documentation](modeling_doge.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...endly_flex_attention from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modeling_doge.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 2

Context: ... from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeling_layers import GenericForSequence...

[View in documentation](modeling_doge.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelOutputWithPast = self.m...

[View in documentation](modeling_doge.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...        )          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modeling_doge.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelOutputWithPas...

[View in documentation](modeling_doge.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states, position_ids=position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modeling_doge.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_doge.py_docs.md)

### `doge_flex_attention`

Occurrences: 1

Context: ...S = AttentionInterface() ALL_ATTENTION_FUNCTIONS["doge_flex_attention"] = flex_attention_forward   class DogeAttention(...

[View in documentation](modeling_doge.py_docs.md)

### `down_embed`

Occurrences: 4

Context: ...ias=False)          # routed experts         self.down_embed = nn.Embedding(self.num_experts, self.hidden_size...

[View in documentation](modeling_doge.py_docs.md)

### `down_proj`

Occurrences: 6

Context: ...rmediate_size, bias=config.mlp_bias)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_doge.py_docs.md)

### `dt_proj`

Occurrences: 2

Context: ...h.zeros(config.num_key_value_heads))         self.dt_proj = nn.Linear(             config.num_key_value_hea...

[View in documentation](modeling_doge.py_docs.md)

### `dt_states`

Occurrences: 10

Context: ... calculate dynamic mask from value_states         dt_states = self.dt_proj(             value_states.transpos...

[View in documentation](modeling_doge.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import AttentionInterface,...

[View in documentation](modeling_doge.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_doge.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_doge.py_docs.md)

### `enable_gqa`

Occurrences: 1

Context: ...score_mod,         block_mask=block_mask,         enable_gqa=True,         scale=scaling,         # Last time ...

[View in documentation](modeling_doge.py_docs.md)

### `expert_attention_mask`

Occurrences: 3

Context: ...s as 0 with the same shape of expert_mask         expert_attention_mask = (             attention_mask[None, :, :, None] ...

[View in documentation](modeling_doge.py_docs.md)

### `expert_indices`

Occurrences: 2

Context: ..._indices = all_scores.topk(top_k, dim=-1)         expert_indices = all_indices.gather(-1, position_indices)       ...

[View in documentation](modeling_doge.py_docs.md)

### `expert_mask`

Occurrences: 1

Context: ...ks all padding tokens as 0 with the same shape of expert_mask         expert_attention_mask = (             att...

[View in documentation](modeling_doge.py_docs.md)

### `experts_states`

Occurrences: 2

Context: ...act_fn(experts_weights) * routing_weights         experts_states = torch.matmul(experts_weights.view(bsz * seq_len...

[View in documentation](modeling_doge.py_docs.md)

### `experts_weights`

Occurrences: 4

Context: ...        up_embed = self.up_embed(indices)         experts_weights = torch.matmul(down_embed, hidden_states.view(bsz...

[View in documentation](modeling_doge.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_doge.py_docs.md)

### `flex_attention`

Occurrences: 2

Context: ... use_kernel_forward_from_hub from ...integrations.flex_attention import compile_friendly_flex_attention from ...ma...

[View in documentation](modeling_doge.py_docs.md)

### `flex_attention_forward`

Occurrences: 2

Context: ...ous()      return attn_output, attn_weights   def flex_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_doge.py_docs.md)

### `forward`

Occurrences: 9

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidde...

[View in documentation](modeling_doge.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...eForCausalLM          >>> model = DogeForCausalLM.from_pretrained("SmallDoge/Doge-320M")         >>> tokenizer = Au...

[View in documentation](modeling_doge.py_docs.md)

### `gate_logits`

Occurrences: 8

Context: ...es,         )   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch.Tensor], None], ...

[View in documentation](modeling_doge.py_docs.md)

### `gate_proj`

Occurrences: 4

Context: ...iate_size = config.intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_doge.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_doge.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_doge.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...= DogeRotaryEmbedding(config=config)         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_doge.py_docs.md)

### `head_dim`

Occurrences: 20

Context: ...ters["rope_theta"]         dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_atten...

[View in documentation](modeling_doge.py_docs.md)

### `head_idx`

Occurrences: 2

Context: ...y.shape[-2]]      def score_mod(score, batch_idx, head_idx, q_idx, kv_idx):         if softcap is not None: ...

[View in documentation](modeling_doge.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...fig.mlp_bias)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self, x):         down_proj = s...

[View in documentation](modeling_doge.py_docs.md)

### `hidden_dropout`

Occurrences: 4

Context: ... = None):         super().__init__()         self.hidden_dropout = config.hidden_dropout          self.input_layer...

[View in documentation](modeling_doge.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_doge.py_docs.md)

### `hidden_size`

Occurrences: 28

Context: ...ss DogeRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """         DogeRMSNorm is eq...

[View in documentation](modeling_doge.py_docs.md)

### `hidden_states`

Occurrences: 72

Context: ...elf.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype      ...

[View in documentation](modeling_doge.py_docs.md)

### `indices_x`

Occurrences: 4

Context: ...est routing logits         (scores_x, scores_y), (indices_x, indices_y) = router_logits.topk(self.num_keys, d...

[View in documentation](modeling_doge.py_docs.md)

### `indices_y`

Occurrences: 4

Context: ... logits         (scores_x, scores_y), (indices_x, indices_y) = router_logits.topk(self.num_keys, dim=-1)     ...

[View in documentation](modeling_doge.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...tional as F from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_doge.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_doge.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...tion(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_doge.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_doge.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...den_dropout = config.hidden_dropout          self.input_layernorm = DogeRMSNorm(config.hidden_size, eps=config.rms_...

[View in documentation](modeling_doge.py_docs.md)

### `input_residual`

Occurrences: 4

Context: ...(config=config, layer_idx=layer_idx)         self.input_residual = nn.Parameter(torch.ones(config.hidden_size))   ...

[View in documentation](modeling_doge.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ....Tensor], Optional[tuple[torch.Tensor]]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_doge.py_docs.md)

### `inputs_embeds`

Occurrences: 12

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_doge.py_docs.md)

### `intermediate_size`

Occurrences: 10

Context: ...elf.hidden_size = config.hidden_size         self.intermediate_size = config.intermediate_size         self.gate_proj...

[View in documentation](modeling_doge.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...lon}"   class DogeRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_doge.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_doge.py_docs.md)

### `is_moe`

Occurrences: 1

Context: ...         self.mlp = DogeMLP(config) if not config.is_moe else DogeCDMoE(config)         self.post_attentio...

[View in documentation](modeling_doge.py_docs.md)

### `is_torch_flex_attn_available`

Occurrences: 2

Context: ...sformersKwargs, auto_docstring, can_return_tuple, is_torch_flex_attn_available from ...utils.generic import OutputRecorder, chec...

[View in documentation](modeling_doge.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_doge.py_docs.md)

### `k_norm`

Occurrences: 2

Context: ...f.head_dim, eps=config.rms_norm_eps)         self.k_norm = DogeRMSNorm(self.head_dim, eps=config.rms_norm_...

[View in documentation](modeling_doge.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.k_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_doge.py_docs.md)

### `keep_window_size`

Occurrences: 8

Context: ...n_dropout = config.attention_dropout         self.keep_window_size = config.keep_window_size          self.q_proj = ...

[View in documentation](modeling_doge.py_docs.md)

### `key_len`

Occurrences: 1

Context: ...1         )  # [batch_size, num_heads, query_len, key_len]         if attention_mask is not None and not is...

[View in documentation](modeling_doge.py_docs.md)

### `key_sequence_length`

Occurrences: 2

Context: ...or`): dt_states of shape `(batch_size, num_heads, key_sequence_length)`.             keep_window_size (`int`): The wind...

[View in documentation](modeling_doge.py_docs.md)

### `key_states`

Occurrences: 9

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_doge.py_docs.md)

### `kv_idx`

Occurrences: 2

Context: ... def score_mod(score, batch_idx, head_idx, q_idx, kv_idx):         if softcap is not None:             sco...

[View in documentation](modeling_doge.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...stral is the output type, we need MoE             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_doge.py_docs.md)

### `layer_gate_logits`

Occurrences: 4

Context: ...ndices = []     all_routing_weights = []      for layer_gate_logits in gate_logits:         layer_gate_logits = layer...

[View in documentation](modeling_doge.py_docs.md)

### `layer_idx`

Occurrences: 9

Context: ...dule):     def __init__(self, config: DogeConfig, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modeling_doge.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelO...

[View in documentation](modeling_doge.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}     _tp_pla...

[View in documentation](modeling_doge.py_docs.md)

### `load_balancing_loss_func`

Occurrences: 2

Context: ... past_key_values=past_key_values,         )   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch...

[View in documentation](modeling_doge.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         output_rou...

[View in documentation](modeling_doge.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits, labels, self.vocab_size, **kwargs)       ...

[View in documentation](modeling_doge.py_docs.md)

### `mask_function`

Occurrences: 2

Context: ...sition_ids = cache_position.unsqueeze(0)          mask_function = create_causal_mask if self.config.sliding_windo...

[View in documentation](modeling_doge.py_docs.md)

### `masked_fill`

Occurrences: 2

Context: ...              )             attn_mask = attn_mask.masked_fill(attention_mask[:, :, :, : attn_mask.shape[-1]] !=...

[View in documentation](modeling_doge.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...on import compile_friendly_flex_attention from ...masking_utils import create_causal_mask, create_sliding_window_...

[View in documentation](modeling_doge.py_docs.md)

### `math`

Occurrences: 5

Context: ...ions and # limitations under the License.  import math from collections.abc import Callable from typing ...

[View in documentation](modeling_doge.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modeling_doge.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_doge.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_doge.py_docs.md)

### `min_dtype`

Occurrences: 4

Context: ...ength, key_sequence_length)`.         """         min_dtype = torch.finfo(hidden_states.dtype).min         dt...

[View in documentation](modeling_doge.py_docs.md)

### `mlp_bias`

Occurrences: 6

Context: ....hidden_size, self.intermediate_size, bias=config.mlp_bias)         self.up_proj = nn.Linear(self.hidden_siz...

[View in documentation](modeling_doge.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...l_mask, create_sliding_window_causal_mask from ...modeling_layers import GenericForSequenceClassification, Gradient...

[View in documentation](modeling_doge.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...lassification, GradientCheckpointingLayer from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputW...

[View in documentation](modeling_doge.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...lLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_doge.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import AttentionInterface, PreTrainedModel from ....

[View in documentation](modeling_doge.py_docs.md)

### `modular_doge`

Occurrences: 2

Context: ...cally generated from src/transformers/models/doge/modular_doge.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_doge.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...mbed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_doge.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_doge.py_docs.md)

### `norm_topk_prob`

Occurrences: 3

Context: ...f.top_k = config.num_experts_per_tok         self.norm_topk_prob = config.norm_topk_prob          # shared expert ...

[View in documentation](modeling_doge.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this...

[View in documentation](modeling_doge.py_docs.md)

### `num_experts`

Occurrences: 16

Context: ....act_fn = ACT2FN[config.hidden_act]          self.num_experts = config.num_experts         self.num_keys = math...

[View in documentation](modeling_doge.py_docs.md)

### `num_experts_per_tok`

Occurrences: 4

Context: ...rt(self.num_experts))         self.top_k = config.num_experts_per_tok         self.norm_topk_prob = config.norm_topk_pr...

[View in documentation](modeling_doge.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...`torch.Tensor`): dt_states of shape `(batch_size, num_heads, key_sequence_length)`.             keep_window_s...

[View in documentation](modeling_doge.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = DogeRMSNorm(confi...

[View in documentation](modeling_doge.py_docs.md)

### `num_key_value_groups`

Occurrences: 4

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_doge.py_docs.md)

### `num_key_value_heads`

Occurrences: 10

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_doge.py_docs.md)

### `num_keys`

Occurrences: 9

Context: ...elf.num_experts = config.num_experts         self.num_keys = math.floor(math.sqrt(self.num_experts))        ...

[View in documentation](modeling_doge.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.o_proj = nn.Linear(             config.num_attention_hea...

[View in documentation](modeling_doge.py_docs.md)

### `ones_like`

Occurrences: 2

Context: ...dtype, device=compute_device)         pad = torch.ones_like(all_expert_indices, dtype=compute_dtype, device=c...

[View in documentation](modeling_doge.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_doge.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_doge.py_docs.md)

### `output_router_logits`

Occurrences: 6

Context: ...ts_to_keep: Union[int, torch.Tensor] = 0,         output_router_logits: Optional[bool] = None,         **kwargs: Unpack[...

[View in documentation](modeling_doge.py_docs.md)

### `overall_loss`

Occurrences: 2

Context: ...r_per_expert_attention_mask, dim=0         )      overall_loss = torch.sum(tokens_per_expert * router_prob_per_e...

[View in documentation](modeling_doge.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_doge.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_doge.py_docs.md)

### `past_key_values`

Occurrences: 23

Context: ...tion_mask: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_doge.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_doge.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modeling_doge.py_docs.md)

### `position_ids`

Occurrences: 27

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_doge.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_doge.py_docs.md)

### `position_indices`

Occurrences: 4

Context: ...view(*all_indices.shape[:-2], -1)         scores, position_indices = all_scores.topk(self.top_k, dim=-1)         ind...

[View in documentation](modeling_doge.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...ter(torch.ones(config.hidden_size))          self.post_attention_layernorm = DogeRMSNorm(config.hidden_size, eps=config.rms_...

[View in documentation](modeling_doge.py_docs.md)

### `post_attention_residual`

Occurrences: 4

Context: ...config.is_moe else DogeCDMoE(config)         self.post_attention_residual = nn.Parameter(torch.ones(config.hidden_size))   ...

[View in documentation](modeling_doge.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs()     @auto_docstring ...

[View in documentation](modeling_doge.py_docs.md)

### `prepare_dynamic_mask`

Occurrences: 2

Context: ...ates)).transpose(-1, -2)         attn_mask = self.prepare_dynamic_mask(             hidden_states=hidden_states,        ...

[View in documentation](modeling_doge.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...mport AttentionInterface, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_doge.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_doge.py_docs.md)

### `q_idx`

Occurrences: 2

Context: ...]]      def score_mod(score, batch_idx, head_idx, q_idx, kv_idx):         if softcap is not None:        ...

[View in documentation](modeling_doge.py_docs.md)

### `q_norm`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.q_norm = DogeRMSNorm(self.head_dim, eps=config.rms_norm_...

[View in documentation](modeling_doge.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ndow_size = config.keep_window_size          self.q_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_doge.py_docs.md)

### `query_len`

Occurrences: 1

Context: ...shape[1], -1         )  # [batch_size, num_heads, query_len, key_len]         if attention_mask is not None a...

[View in documentation](modeling_doge.py_docs.md)

### `query_sequence_length`

Occurrences: 1

Context: ...ional*): attention mask of shape `(batch_size, 1, query_sequence_length, key_sequence_length)`.         """         min_d...

[View in documentation](modeling_doge.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_norm(self.q_proj(hidden_states).view(hid...

[View in documentation](modeling_doge.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: DogeConfig, devi...

[View in documentation](modeling_doge.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_doge.py_docs.md)

### `repeat_kv`

Occurrences: 4

Context: ..._half(k) * sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_doge.py_docs.md)

### `return_lse`

Occurrences: 1

Context: ...o additional computations are introduced.         return_lse=True,     )     # lse is returned in float32     ...

[View in documentation](modeling_doge.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_doge.py_docs.md)

### `rms_norm_eps`

Occurrences: 5

Context: ...lf.q_norm = DogeRMSNorm(self.head_dim, eps=config.rms_norm_eps)         self.k_norm = DogeRMSNorm(self.head_dim,...

[View in documentation](modeling_doge.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_doge.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_doge.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_doge.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_doge.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = DogeRotaryEmbedding(config=config)         self...

[View in documentation](modeling_doge.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...os.to(dtype=x.dtype), sin.to(dtype=x.dtype)   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_doge.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 3

Context: ...size, config.vocab_size, bias=False)         self.router_aux_loss_coef = config.router_aux_loss_coef         self.num_ex...

[View in documentation](modeling_doge.py_docs.md)

### `router_gate`

Occurrences: 3

Context: ... # router gate for retrieval experts         self.router_gate = nn.Linear(self.hidden_size, self.num_keys * 2, ...

[View in documentation](modeling_doge.py_docs.md)

### `router_logits`

Occurrences: 7

Context: ...    # get routing logits with router gate         router_logits = self.router_gate(hidden_states).view(2, bsz * s...

[View in documentation](modeling_doge.py_docs.md)

### `router_per_expert_attention_mask`

Occurrences: 3

Context: ... with the same shape of tokens_per_expert         router_per_expert_attention_mask = (             attention_mask[None, :, :, None] ...

[View in documentation](modeling_doge.py_docs.md)

### `router_prob_per_expert`

Occurrences: 3

Context: ...e probability of routing to these experts         router_prob_per_expert = torch.mean(all_routing_weights, dim=0)     else...

[View in documentation](modeling_doge.py_docs.md)

### `routing_weights`

Occurrences: 6

Context: ... all_indices.gather(-1, position_indices)         routing_weights = F.softmax(scores, dim=-1)         if self.norm_...

[View in documentation](modeling_doge.py_docs.md)

### `scatter_add_`

Occurrences: 2

Context: ...ce)         tokens_per_expert = tokens_per_expert.scatter_add_(0, all_expert_indices, pad) / all_expert_indices....

[View in documentation](modeling_doge.py_docs.md)

### `score_mod`

Occurrences: 3

Context: ... = causal_mask[:, :, :, : key.shape[-2]]      def score_mod(score, batch_idx, head_idx, q_idx, kv_idx):      ...

[View in documentation](modeling_doge.py_docs.md)

### `scores_x`

Occurrences: 4

Context: ... experts with the highest routing logits         (scores_x, scores_y), (indices_x, indices_y) = router_logit...

[View in documentation](modeling_doge.py_docs.md)

### `scores_y`

Occurrences: 4

Context: ...ith the highest routing logits         (scores_x, scores_y), (indices_x, indices_y) = router_logits.topk(sel...

[View in documentation](modeling_doge.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.self_attn = DogeAttention(config=config, layer_idx=layer_id...

[View in documentation](modeling_doge.py_docs.md)

### `self_attn_weights`

Occurrences: 1

Context: ...t_layernorm(hidden_states)         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_doge.py_docs.md)

### `seq_len`

Occurrences: 11

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modeling_doge.py_docs.md)

### `sequence_length`

Occurrences: 6

Context: ...ers tensors of             shape [2, batch_size * sequence_length, num_keys].         num_experts:             Numb...

[View in documentation](modeling_doge.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_doge.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_doge.py_docs.md)

### `sliding_window`

Occurrences: 1

Context: ...mask_function = create_causal_mask if self.config.sliding_window is None else create_sliding_window_causal_mask   ...

[View in documentation](modeling_doge.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...g: DogeConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["DogeDecoderLayer...

[View in documentation](modeling_doge.py_docs.md)

### `tokens_per_expert`

Occurrences: 8

Context: ...ert_indices = all_expert_indices.view(-1)         tokens_per_expert = torch.zeros(num_experts, dtype=compute_dtype, d...

[View in documentation](modeling_doge.py_docs.md)

### `top_k`

Occurrences: 6

Context: ...h.floor(math.sqrt(self.num_experts))         self.top_k = config.num_experts_per_tok         self.norm_to...

[View in documentation](modeling_doge.py_docs.md)

### `topk_indices`

Occurrences: 2

Context: ...dtype=dtype, device=attn_mask.device)             topk_indices = torch.topk(attn_mask, keep_window_size, dim=-1,...

[View in documentation](modeling_doge.py_docs.md)

### `torch`

Occurrences: 111

Context: ...llable from typing import Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_doge.py_docs.md)

### `torch.nn.attention.flex_attention`

Occurrences: 1

Context: ...fig   if is_torch_flex_attn_available():     from torch.nn.attention.flex_attention import BlockMask   @use_kernel_forward_from_hub("...

[View in documentation](modeling_doge.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F from torch import nn  from ... import initia...

[View in documentation](modeling_doge.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...   This file was automatically generated from src/transformers/models/doge/modular_doge.py. #               Do N...

[View in documentation](modeling_doge.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_doge.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_doge.py_docs.md)

### `up_embed`

Occurrences: 4

Context: ...(self.num_experts, self.hidden_size)         self.up_embed = nn.Embedding(self.num_experts, self.hidden_size...

[View in documentation](modeling_doge.py_docs.md)

### `up_proj`

Occurrences: 4

Context: ...rmediate_size, bias=config.mlp_bias)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_doge.py_docs.md)

### `use_cache`

Occurrences: 10

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_doge.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...mport GenerationMixin from ...integrations import use_kernel_forward_from_hub from ...integrations.flex_attention import compil...

[View in documentation](modeling_doge.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.v_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_doge.py_docs.md)

### `value_states`

Occurrences: 10

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_doge.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_doge.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_doge.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...keep_window_size:             active_mask = torch.zeros_like(attn_mask, dtype=dtype, device=attn_mask.device) ...

[View in documentation](modeling_doge.py_docs.md)

