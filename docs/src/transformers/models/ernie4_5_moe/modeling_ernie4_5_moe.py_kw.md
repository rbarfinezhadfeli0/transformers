# Keywords: modeling_ernie4_5_moe.py

**File**: `src/transformers/models/ernie4_5_moe/modeling_ernie4_5_moe.py`
**Keywords extracted**: 219

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `Cache`

Occurrences: 5

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...s under the License.  from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoeAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class Ernie4_5_MoeAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoeConfig`

Occurrences: 6

Context: ...el_inputs from .configuration_ernie4_5_moe import Ernie4_5_MoeConfig   @use_kernel_forward_from_hub("RMSNorm") class E...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoeDecoderLayer`

Occurrences: 4

Context: ...nal_hidden_states.to(hidden_states.dtype)   class Ernie4_5_MoeDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoeExperts`

Occurrences: 2

Context: ... + self.e_score_correction_bias.squeeze()   class Ernie4_5_MoeExperts(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoeForCausalLM`

Occurrences: 2

Context: ...verall_loss * num_experts   @auto_docstring class Ernie4_5_MoeForCausalLM(Ernie4_5_MoePreTrainedModel, GenerationMixin):   ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoeMLP`

Occurrences: 3

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class Ernie4_5_MoeMLP(nn.Module):     def __init__(self, config, interm...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoeModel`

Occurrences: 3

Context: ....e_score_correction_bias)   @auto_docstring class Ernie4_5_MoeModel(Ernie4_5_MoePreTrainedModel):     def __init__(se...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoePreTrainedModel`

Occurrences: 4

Context: ...     return hidden_states   @auto_docstring class Ernie4_5_MoePreTrainedModel(PreTrainedModel):     config: Ernie4_5_MoeConfig ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoeRMSNorm`

Occurrences: 5

Context: ...g   @use_kernel_forward_from_hub("RMSNorm") class Ernie4_5_MoeRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoeRotaryEmbedding`

Occurrences: 2

Context: ...self.up_proj(x))         return down_proj   class Ernie4_5_MoeRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoeSparseMoeBlock`

Occurrences: 2

Context: ... return routing_weights, selected_experts   class Ernie4_5_MoeSparseMoeBlock(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoeStatics`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class Ernie4_5_MoeStatics(nn.Module):     """     Stores MoE (Mixture of Ex...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoeTopKRouter`

Occurrences: 3

Context: ...type))         return final_hidden_states   class Ernie4_5_MoeTopKRouter(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import MoeCausalLMOutput...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # Copyright (c) 2025 Baidu, Inc. and HuggingFace Inc. team. All Rights Reserved. # # Licensed unde...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `LongTensor`

Occurrences: 11

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[TransformersKwa...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..._size, self.padding_idx)         self.layers = nn.ModuleList(             [Ernie4_5_MoeDecoderLayer(config, la...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `MoeCausalLMOutputWithPast`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_uti...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 4

Context: ...odeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNC...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `Optional`

Occurrences: 33

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch import torch.nn.functional a...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `OutputRecorder`

Occurrences: 2

Context: ...ng, can_return_tuple from ...utils.generic import OutputRecorder, check_model_inputs from .configuration_ernie4_5_...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `TransformersKwargs`

Occurrences: 6

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.g...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `Unpack`

Occurrences: 6

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `__init__`

Occurrences: 22

Context: ...m") class Ernie4_5_MoeRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """        ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...ht", "moe_statics"]      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `act_fn`

Occurrences: 4

Context: ...f.hidden_size, bias=config.use_bias)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... torch.stack((-x2, x1), dim=-1).flatten(-2)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ... self.scaling = self.head_dim**-0.5          self.attention_dropout = 0.0         self.is_causal = True          self...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `attention_mask`

Occurrences: 23

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import Ou...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `aux_loss`

Occurrences: 5

Context: ...gits, labels, self.vocab_size, **kwargs)          aux_loss = None         if output_router_logits:          ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...TrainedModel):     config: Ernie4_5_MoeConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `cache_position`

Occurrences: 18

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import OutputRecorder, chec...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `causal_mask`

Occurrences: 4

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...uple from ...utils.generic import OutputRecorder, check_model_inputs from .configuration_ernie4_5_moe import Ernie4_5_...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...embed_tokens.weight"}     _tp_plan = {"lm_head": "colwise_rep"}     _pp_plan = {"lm_head": (["hidden_states"], ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `compute_device`

Occurrences: 4

Context: ...0      if isinstance(gate_logits, tuple):         compute_device = gate_logits[0].device         concatenated_gate...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `concatenated_gate_logits`

Occurrences: 3

Context: ...   compute_device = gate_logits[0].device         concatenated_gate_logits = torch.cat([layer_gate.to(compute_device) for la...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...nel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `current_hidden_states`

Occurrences: 6

Context: ...te, up = gate_inputs.chunk(2, dim=-1)             current_hidden_states = self.act_fn(gate) * up             current_hidd...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `current_state`

Occurrences: 2

Context: ...e(expert_mask[expert_idx].squeeze(0))             current_state = hidden_states[None, top_x].reshape(-1, hidden_s...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelOutputWithPast = self.m...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...        )          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelOutputWithPas...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...ary_emb(hidden_states, position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `device_type`

Occurrences: 6

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `down_proj`

Occurrences: 6

Context: ...rmediate_size, bias=config.use_bias)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `down_proj_bias`

Occurrences: 4

Context: ...rts, 2 * self.intermediate_dim))             self.down_proj_bias = nn.Parameter(torch.zeros(self.num_experts, self...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `e_score_correction_bias`

Occurrences: 3

Context: ...um_experts = config.moe_num_experts          self.e_score_correction_bias = nn.Parameter(             torch.zeros(num_exper...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `expert_attention_mask`

Occurrences: 3

Context: ...s as 0 with the same shape of expert_mask         expert_attention_mask = (             attention_mask[None, :, :, None, ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `expert_hit`

Occurrences: 2

Context: ...asses=self.num_experts).permute(2, 1, 0)          expert_hit = torch.greater(expert_mask.sum(dim=(-1, -2)), 0)...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `expert_idx`

Occurrences: 8

Context: ..._mask.sum(dim=(-1, -2)), 0).nonzero()         for expert_idx in expert_hit:             expert_idx = int(exper...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `expert_mask`

Occurrences: 7

Context: ...:             return final_hidden_states          expert_mask = torch.nn.functional.one_hot(selected_experts, n...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `final_hidden_states`

Occurrences: 10

Context: ...ghts: torch.Tensor     ) -> torch.Tensor:         final_hidden_states = torch.zeros_like(hidden_states)         if sele...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `forward`

Occurrences: 13

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidde...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `gate_inputs`

Occurrences: 2

Context: ....reshape(-1, hidden_states.shape[-1])             gate_inputs = F.linear(                 current_state,       ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `gate_logits`

Occurrences: 7

Context: ...es,         )   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch.Tensor], None], ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...size is None else intermediate_size          self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `gate_up_proj`

Occurrences: 2

Context: ....act_fn = ACT2FN[config.hidden_act]          self.gate_up_proj = nn.Parameter(torch.zeros(self.num_experts, 2 * ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `gate_up_proj_bias`

Occurrences: 4

Context: ..._dim))         if self.use_bias:             self.gate_up_proj_bias = nn.Parameter(torch.zeros(self.num_experts, 2 * ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ..._5_MoeRotaryEmbedding(config=config)         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `head_dim`

Occurrences: 17

Context: ...ters["rope_theta"]         dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_atten...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...fig.use_bias)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self, x):         down_proj = s...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `hidden_dim`

Occurrences: 7

Context: ...num_experts = config.moe_num_experts         self.hidden_dim = config.hidden_size         self.intermediate_di...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `hidden_size`

Occurrences: 23

Context: ...4_5_MoeRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """         Ernie4_5_MoeRMSNo...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `hidden_states`

Occurrences: 69

Context: ...elf.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype      ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `index_add_`

Occurrences: 1

Context: ...top_x, idx, None]             final_hidden_states.index_add_(0, top_x, current_hidden_states.to(hidden_states....

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...tional as F from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ... self.mlp = Ernie4_5_MoeMLP(config)          self.input_layernorm = Ernie4_5_MoeRMSNorm(config.hidden_size, config....

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...  ) -> tuple[torch.Tensor, torch.Tensor]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `inputs_embeds`

Occurrences: 12

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `intermediate_dim`

Occurrences: 4

Context: ...self.hidden_dim = config.hidden_size         self.intermediate_dim = config.moe_intermediate_size         self.use_b...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ...MoeMLP(nn.Module):     def __init__(self, config, intermediate_size=None):         super().__init__()         self.co...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...class Ernie4_5_MoeRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...        self.attention_dropout = 0.0         self.is_causal = True          self.q_proj = nn.Linear(config.hi...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ...oat() * cos) + (rotate_half(q).float() * sin)     k_embed = (k.float() * cos) + (rotate_half(k).float() * s...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...self.head_dim, bias=config.use_bias)         self.k_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `key_states`

Occurrences: 9

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...stral is the output type, we need MoE             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `layer_gate`

Occurrences: 2

Context: ...ice         concatenated_gate_logits = torch.cat([layer_gate.to(compute_device) for layer_gate in gate_logits]...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `layer_idx`

Occurrences: 11

Context: ...   def __init__(self, config: Ernie4_5_MoeConfig, layer_idx: int):         super().__init__()         self.co...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `layer_name`

Occurrences: 1

Context: ...r_logits": OutputRecorder(Ernie4_5_MoeTopKRouter, layer_name="mlp.gate", index=0),         "hidden_states": Er...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelO...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}     _tp_pla...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `load_balancing_loss_func`

Occurrences: 2

Context: ... past_key_values=past_key_values,         )   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits, labels, self.vocab_size, **kwargs)       ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_layers...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputW...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...lLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `moe_intermediate_size`

Occurrences: 2

Context: ...idden_size         self.intermediate_dim = config.moe_intermediate_size         self.use_bias = config.use_bias         s...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `moe_k`

Occurrences: 3

Context: ..._5_MoeStatics(config)         self.top_k = config.moe_k         self.norm_min = config.moe_norm_min      ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `moe_layer_end_index`

Occurrences: 1

Context: ...r_start_index             and layer_idx <= config.moe_layer_end_index         ):             self.mlp = Ernie4_5_MoeSpa...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `moe_layer_interval`

Occurrences: 1

Context: ...       if (             ((layer_idx + 1) % config.moe_layer_interval == 0)             and layer_idx >= config.moe_lay...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `moe_layer_start_index`

Occurrences: 1

Context: ...nterval == 0)             and layer_idx >= config.moe_layer_start_index             and layer_idx <= config.moe_layer_end...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `moe_norm_min`

Occurrences: 1

Context: ...p_k = config.moe_k         self.norm_min = config.moe_norm_min      def forward(self, hidden_states: torch.Tenso...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `moe_num_experts`

Occurrences: 5

Context: ...m_experts_groups = 1         num_experts = config.moe_num_experts          self.e_score_correction_bias = nn.Parame...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `moe_num_shared_experts`

Occurrences: 2

Context: ...     self.shared_experts = None         if config.moe_num_shared_experts > 0:             self.shared_experts = Ernie4_5_M...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `moe_statics`

Occurrences: 3

Context: ...g.hidden_size, dtype=torch.float32))         self.moe_statics = Ernie4_5_MoeStatics(config)         self.top_k ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...ype)   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `norm_min`

Occurrences: 2

Context: ...g)         self.top_k = config.moe_k         self.norm_min = config.moe_norm_min      def forward(self, hidd...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...k = torch.nn.functional.one_hot(selected_experts, num_classes=self.num_experts).permute(2, 1, 0)          exper...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `num_experts`

Occurrences: 20

Context: ..._init__()          num_experts_groups = 1         num_experts = config.moe_num_experts          self.e_score_co...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `num_experts_groups`

Occurrences: 2

Context: ...elf, config):         super().__init__()          num_experts_groups = 1         num_experts = config.moe_num_experts ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 2

Context: ...num_experts = config.moe_num_experts         self.num_experts_per_tok = config.moe_k          # Initialize weights and ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = Ernie4_5_MoeRMSNo...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...self.head_dim, bias=config.use_bias)         self.o_proj = nn.Linear(config.num_attention_heads * self.hea...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `one_hot`

Occurrences: 2

Context: ...states          expert_mask = torch.nn.functional.one_hot(selected_experts, num_classes=self.num_experts).p...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `original_dtype`

Occurrences: 3

Context: ...rope style (with full dim) and full precision     original_dtype = q.dtype      cos = cos.unsqueeze(unsqueeze_dim)...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `output_router_logits`

Occurrences: 8

Context: ...        use_cache: Optional[bool] = None,         output_router_logits: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `overall_loss`

Occurrences: 2

Context: ...r_per_expert_attention_mask, dim=0         )      overall_loss = torch.sum(tokens_per_expert * router_prob_per_e...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `past_key_values`

Occurrences: 23

Context: ...tion_mask: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `position_ids`

Occurrences: 25

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...ig.hidden_size, config.rms_norm_eps)         self.post_attention_layernorm = Ernie4_5_MoeRMSNorm(config.hidden_size, config....

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs()     @auto_docstring ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...shape[-1] // 2].repeat_interleave(2, dim=-1)      q_embed = (q.float() * cos) + (rotate_half(q).float() * s...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...= 0.0         self.is_causal = True          self.q_proj = nn.Linear(config.hidden_size, config.num_attent...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: Ernie4_5_MoeConf...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `repeat_interleave`

Occurrences: 3

Context: ...al shape     cos = cos[..., : cos.shape[-1] // 2].repeat_interleave(2, dim=-1)     sin = sin[..., : sin.shape[-1] // ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ...original_dtype), k_embed.to(original_dtype)   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...s, num_experts, dtype=torch.float32),             requires_grad=False,         )      def forward(self, hidden_st...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `rms_norm_eps`

Occurrences: 3

Context: ... = Ernie4_5_MoeRMSNorm(config.hidden_size, config.rms_norm_eps)         self.post_attention_layernorm = Ernie4_5...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = Ernie4_5_MoeRotaryEmbedding(config=config)     ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...t in full precision         return cos, sin   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 3

Context: ...g.vocab_size, bias=config.use_bias)          self.router_aux_loss_coef = config.router_aux_loss_coef         self.num_ex...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `router_logits`

Occurrences: 7

Context: ...ype, enabled=False):  # Force float32             router_logits = F.linear(hidden_states.float(), self.weight)   ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `router_per_expert_attention_mask`

Occurrences: 3

Context: ... with the same shape of tokens_per_expert         router_per_expert_attention_mask = (             attention_mask[None, :, :, None] ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `router_prob_per_expert`

Occurrences: 3

Context: ...e probability of routing to these experts         router_prob_per_expert = torch.mean(routing_weights, dim=0)     else:   ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `routing_weights`

Occurrences: 18

Context: ...es: torch.Tensor, selected_experts: torch.Tensor, routing_weights: torch.Tensor     ) -> torch.Tensor:         fina...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `selected_experts`

Occurrences: 10

Context: ...rward(         self, hidden_states: torch.Tensor, selected_experts: torch.Tensor, routing_weights: torch.Tensor     ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...lf.hidden_size = config.hidden_size          self.self_attn = Ernie4_5_MoeAttention(config, layer_idx)       ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `sequence_length`

Occurrences: 9

Context: ...orch.Tensor) -> torch.Tensor:         batch_size, sequence_length, _ = hidden_states.shape         hidden_states = ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `shared_experts`

Occurrences: 5

Context: ...perts = Ernie4_5_MoeExperts(config)          self.shared_experts = None         if config.moe_num_shared_experts >...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `shared_output`

Occurrences: 2

Context: ...  if self.shared_experts is not None:             shared_output = self.shared_experts(hidden_states)          rou...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...4_5_MoeConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["Ernie4_5_MoeDeco...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `tokens_per_expert`

Occurrences: 4

Context: ...rcentage of tokens routed to each experts         tokens_per_expert = torch.mean(expert_mask.float(), dim=0)         ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `top_k`

Occurrences: 8

Context: ...tatics = Ernie4_5_MoeStatics(config)         self.top_k = config.moe_k         self.norm_min = config.moe...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `top_x`

Occurrences: 4

Context: ...ert_idx = int(expert_idx.item())             idx, top_x = torch.where(expert_mask[expert_idx].squeeze(0))...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `torch`

Occurrences: 108

Context: ...llable from typing import Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `torch.nn.functional`

Occurrences: 4

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F from torch import nn  from ... import initia...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense.  from collections.abc import Callable from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...rmediate_size, bias=config.use_bias)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `use_bias`

Occurrences: 11

Context: ....hidden_size, self.intermediate_size, bias=config.use_bias)         self.up_proj = nn.Linear(self.hidden_siz...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `use_cache`

Occurrences: 10

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...mport GenerationMixin from ...integrations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...self.head_dim, bias=config.use_bias)         self.v_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...torch.Tensor:         final_hidden_states = torch.zeros_like(hidden_states)         if selected_experts.numel(...

[View in documentation](modeling_ernie4_5_moe.py_docs.md)

