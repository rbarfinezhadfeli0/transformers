# Keywords: modeling_glm4_moe.py

**File**: `src/transformers/models/glm4_moe/modeling_glm4_moe.py`
**Keywords extracted**: 223

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, Glm4MoeForCausalLM          >>> model = Glm4MoeF...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 4

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_uti...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `Cache`

Occurrences: 5

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...s under the License.  from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_glm4_moe.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         cache_position: Optional[torch.L...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `Glm4MoeAttention`

Occurrences: 3

Context: ...ass], dim=-1)     return q_embed, k_embed   class Glm4MoeAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `Glm4MoeConfig`

Occurrences: 8

Context: ..._model_inputs from .configuration_glm4_moe import Glm4MoeConfig   class Glm4MoeRotaryEmbedding(nn.Module):     in...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `Glm4MoeDecoderLayer`

Occurrences: 4

Context: ...s(residuals)         return hidden_states   class Glm4MoeDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `Glm4MoeForCausalLM`

Occurrences: 4

Context: ...ast_key_values,         )   @auto_docstring class Glm4MoeForCausalLM(Glm4MoePreTrainedModel, GenerationMixin):     _ti...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `Glm4MoeMLP`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class Glm4MoeMLP(nn.Module):     def __init__(self, config, interm...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `Glm4MoeMoE`

Occurrences: 2

Context: ...ype))          return final_hidden_states   class Glm4MoeMoE(nn.Module):     """     A mixed expert module con...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `Glm4MoeModel`

Occurrences: 3

Context: ...config.initializer_range)   @auto_docstring class Glm4MoeModel(Glm4MoePreTrainedModel):     _keys_to_ignore_on_l...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `Glm4MoeNaiveMoe`

Occurrences: 2

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class Glm4MoeNaiveMoe(nn.Module):     """Collection of expert weights s...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `Glm4MoePreTrainedModel`

Occurrences: 4

Context: ...     return hidden_states   @auto_docstring class Glm4MoePreTrainedModel(PreTrainedModel):     config: Glm4MoeConfig     b...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `Glm4MoeRMSNorm`

Occurrences: 7

Context: ...   if self.use_qk_norm:             self.q_norm = Glm4MoeRMSNorm(self.head_dim, eps=config.rms_norm_eps)          ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `Glm4MoeRotaryEmbedding`

Occurrences: 2

Context: ...nfiguration_glm4_moe import Glm4MoeConfig   class Glm4MoeRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `Glm4MoeTopkRouter`

Occurrences: 3

Context: ...self.up_proj(x))         return down_proj   class Glm4MoeTopkRouter(nn.Module):     def __init__(self, config: Glm4Mo...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...=utf-8 # Copyright 2025 The ZhipuAI Inc. team and HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `Llama`

Occurrences: 1

Context: ...)          if self.use_qk_norm:  # main diff from Llama             query_states = self.q_norm(query_stat...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `LongTensor`

Occurrences: 10

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[FlashAttentionK...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..._size, self.padding_idx)         self.layers = nn.ModuleList(             [Glm4MoeDecoderLayer(config, layer_i...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `Optional`

Occurrences: 31

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch import torch.nn.functional a...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `TransformersKwargs`

Occurrences: 5

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.g...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `Unpack`

Occurrences: 6

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `__init__`

Occurrences: 20

Context: ...sor  # fix linting for `register_buffer`      def __init__(self, config: Glm4MoeConfig, device=None):       ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...MoeAttention,     }      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `act_fn`

Occurrences: 4

Context: ..._size, self.hidden_size, bias=False)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `attention_bias`

Occurrences: 3

Context: ....num_attention_heads * self.head_dim, bias=config.attention_bias         )         self.k_proj = nn.Linear(       ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ..._parameters = config.rope_parameters         self.attention_dropout = config.attention_dropout         self.is_causal...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ... = int(head_dim * partial_rotary_factor)          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `attention_mask`

Occurrences: 15

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import ch...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...l(PreTrainedModel):     config: Glm4MoeConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ...ition_ids needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `cache_position`

Occurrences: 17

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import check_model_inputs f...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `causal_mask`

Occurrences: 4

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ng, can_return_tuple from ...utils.generic import check_model_inputs from .configuration_glm4_moe import Glm4MoeConfig...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...embed_tokens.weight"}     _tp_plan = {"lm_head": "colwise_rep"}     _pp_plan = {"lm_head": (["hidden_states"], ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...nel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `current_hidden_states`

Occurrences: 6

Context: ...up_proj[expert_idx]).chunk(2, dim=-1)             current_hidden_states = self.act_fn(gate) * up             current_hidd...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `current_state`

Occurrences: 2

Context: ... torch.where(expert_mask[expert_idx])             current_state = hidden_states[token_idx]             gate, up =...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states, position_ids=position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `down_proj`

Occurrences: 6

Context: ... self.intermediate_size, bias=False)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `e_score_correction_bias`

Occurrences: 2

Context: ...nfig.hidden_size)))         self.register_buffer("e_score_correction_bias", torch.zeros((self.n_routed_experts), dtype=torc...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `expert_hit`

Occurrences: 2

Context: ...t_mask = expert_mask.permute(2, 1, 0)             expert_hit = torch.greater(expert_mask.sum(dim=(-1, -2)), 0)...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `expert_idx`

Occurrences: 8

Context: ...mask.sum(dim=(-1, -2)), 0).nonzero()          for expert_idx in expert_hit:             expert_idx = expert_id...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `expert_mask`

Occurrences: 5

Context: ...hape[1]         with torch.no_grad():             expert_mask = torch.nn.functional.one_hot(top_k_index, num_cl...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `final_hidden_states`

Occurrences: 4

Context: ...hts: torch.Tensor,     ) -> torch.Tensor:         final_hidden_states = torch.zeros_like(hidden_states)         num_exp...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `first_k_dense_replace`

Occurrences: 1

Context: ...er_idx=layer_idx)          if layer_idx >= config.first_k_dense_replace:             self.mlp = Glm4MoeMoE(config)       ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `forward`

Occurrences: 10

Context: ...h advanced RoPE types (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...rCausalLM          >>> model = Glm4MoeForCausalLM.from_pretrained("meta-glm4_moe/Glm4Moe-2-7b-hf")         >>> toke...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ..._size is None else intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `gate_up_proj`

Occurrences: 2

Context: ...diate_dim = config.intermediate_size         self.gate_up_proj = nn.Parameter(torch.empty(self.num_experts, 2 * ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...lm4MoeRotaryEmbedding(config=config)         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `group_idx`

Occurrences: 2

Context: ...-1)[0]             .sum(dim=-1)         )         group_idx = torch.topk(group_scores, k=self.topk_group, dim...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `group_mask`

Occurrences: 3

Context: ...self.topk_group, dim=-1, sorted=False)[1]         group_mask = torch.zeros_like(group_scores)         group_ma...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `group_scores`

Occurrences: 3

Context: ...ogits + self.gate.e_score_correction_bias         group_scores = (             router_logits_for_choice.view(-1,...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `head_dim`

Occurrences: 21

Context: ...ttr(config, "partial_rotary_factor", 1.0)         head_dim = getattr(config, "head_dim", None) or config.hid...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ..., bias=False)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self, x):         down_proj = s...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `hidden_dim`

Occurrences: 3

Context: ...m_experts = config.num_local_experts         self.hidden_dim = config.hidden_size         self.intermediate_di...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `hidden_size`

Occurrences: 23

Context: ...dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_attention_heads         dim = int(h...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `hidden_states`

Occurrences: 68

Context: ...e=x.dtype), sin.to(dtype=x.dtype)   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     "...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `index_add_`

Occurrences: 1

Context: ...expert_idx, None]             final_hidden_states.index_add_(0, token_idx, current_hidden_states.to(final_hidd...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...tional as F from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_glm4_moe.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)   @auto_docstring class Glm4MoeModel(Glm4MoePreT...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...      self.mlp = Glm4MoeMLP(config)          self.input_layernorm = Glm4MoeRMSNorm(config.hidden_size, eps=config.r...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `inputs_embeds`

Occurrences: 12

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         cach...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `intermediate_dim`

Occurrences: 3

Context: ...self.hidden_dim = config.hidden_size         self.intermediate_dim = config.intermediate_size         self.gate_up_p...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `intermediate_size`

Occurrences: 10

Context: ...MoeMLP(nn.Module):     def __init__(self, config, intermediate_size=None):         super().__init__()         self.co...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...ig   class Glm4MoeRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...n_dropout = config.attention_dropout         self.is_causal = True          self.q_proj = nn.Linear(         ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `k_embed`

Occurrences: 4

Context: ... = (q_rot * cos) + (rotate_half(q_rot) * sin)     k_embed = (k_rot * cos) + (rotate_half(k_rot) * sin)     ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `k_norm`

Occurrences: 2

Context: ...ad_dim, eps=config.rms_norm_eps)             self.k_norm = Glm4MoeRMSNorm(self.head_dim, eps=config.rms_no...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `k_pass`

Occurrences: 2

Context: ......, :rotary_dim], q[..., rotary_dim:]     k_rot, k_pass = k[..., :rotary_dim], k[..., rotary_dim:]      #...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.k_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `k_rot`

Occurrences: 3

Context: ...ss = q[..., :rotary_dim], q[..., rotary_dim:]     k_rot, k_pass = k[..., :rotary_dim], k[..., rotary_dim:...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `key_states`

Occurrences: 13

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `layer_idx`

Occurrences: 10

Context: ...""      def __init__(self, config: Glm4MoeConfig, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}     _tp_pla...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...     scores_for_choice = router_logits_for_choice.masked_fill(~score_mask.bool(), 0.0)         topk_indices = t...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_flash_...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...delOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `moe_intermediate_size`

Occurrences: 1

Context: ...          config=config, intermediate_size=config.moe_intermediate_size * config.n_shared_experts         )         self....

[View in documentation](modeling_glm4_moe.py_docs.md)

### `n_group`

Occurrences: 8

Context: ...actor = config.routed_scaling_factor         self.n_group = config.n_group         self.topk_group = config...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...ype)   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `n_routed_experts`

Occurrences: 9

Context: ...f.top_k = config.num_experts_per_tok         self.n_routed_experts = config.n_routed_experts         self.routed_sca...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `n_shared_experts`

Occurrences: 1

Context: ...ediate_size=config.moe_intermediate_size * config.n_shared_experts         )         self.n_routed_experts = config....

[View in documentation](modeling_glm4_moe.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `norm_topk_prob`

Occurrences: 5

Context: ... self.topk_group = config.topk_group         self.norm_topk_prob = config.norm_topk_prob          self.weight = nn...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads         dim = int(head_dim * partial_rotary_facto...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...t_mask = torch.nn.functional.one_hot(top_k_index, num_classes=num_experts + 1)             expert_mask = expert...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `num_experts`

Occurrences: 6

Context: ... config):         super().__init__()         self.num_experts = config.num_local_experts         self.hidden_di...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 2

Context: ... self.config = config         self.top_k = config.num_experts_per_tok         self.n_routed_experts = config.n_routed_e...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = Glm4MoeRMSNorm(co...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `num_local_experts`

Occurrences: 1

Context: ...er().__init__()         self.num_experts = config.num_local_experts         self.hidden_dim = config.hidden_size     ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.o_proj = nn.Linear(config.num_attention_heads * self.hea...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `one_hot`

Occurrences: 1

Context: ...():             expert_mask = torch.nn.functional.one_hot(top_k_index, num_classes=num_experts + 1)        ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `orig_shape`

Occurrences: 2

Context: ...tates):         residuals = hidden_states         orig_shape = hidden_states.shape         router_logits = sel...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `partial_rotary_factor`

Occurrences: 3

Context: ...se = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config, "partial_rotary_factor", 1.0)  ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `past_key_values`

Occurrences: 23

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `position_ids`

Occurrences: 27

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = Glm4MoeRMSNorm(config.hidden_size, eps=config.r...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs()     @auto_docstring ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `q_embed`

Occurrences: 4

Context: ...y embeddings on the first half or full tensor     q_embed = (q_rot * cos) + (rotate_half(q_rot) * sin)     ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `q_norm`

Occurrences: 2

Context: ...orm         if self.use_qk_norm:             self.q_norm = Glm4MoeRMSNorm(self.head_dim, eps=config.rms_no...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `q_pass`

Occurrences: 2

Context: ...enation     rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotary_dim], q[..., rotary_dim:]     k_...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...opout         self.is_causal = True          self.q_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `q_rot`

Occurrences: 3

Context: ... concatenation     rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotary_dim], q[..., rotary_dim:...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `query_states`

Occurrences: 8

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape)  ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `register_buffer`

Occurrences: 3

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: Glm4MoeConfig, d...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ...os.to(dtype=x.dtype), sin.to(dtype=x.dtype)   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `rms_norm_eps`

Occurrences: 5

Context: ...q_norm = Glm4MoeRMSNorm(self.head_dim, eps=config.rms_norm_eps)             self.k_norm = Glm4MoeRMSNorm(self.he...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `rope_parameters`

Occurrences: 4

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config,...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `rotary_dim`

Occurrences: 5

Context: ...p half or full tensor for later concatenation     rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotar...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = Glm4MoeRotaryEmbedding(config=config)         s...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...ous()      return attn_output, attn_weights   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `route_tokens_to_experts`

Occurrences: 2

Context: ... self.top_k = config.num_experts_per_tok      def route_tokens_to_experts(self, router_logits):         router_logits = rou...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `routed_scaling_factor`

Occurrences: 5

Context: ...ed_experts = config.n_routed_experts         self.routed_scaling_factor = config.routed_scaling_factor         self.n_gro...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `router_logits`

Occurrences: 9

Context: ..._states.view(-1, self.config.hidden_size)         router_logits = F.linear(hidden_states.type(torch.float32), sel...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `router_logits_for_choice`

Occurrences: 3

Context: ...  router_logits = router_logits.sigmoid()         router_logits_for_choice = router_logits + self.gate.e_score_correction_bi...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `score_mask`

Occurrences: 2

Context: ...     group_mask.scatter_(1, group_idx, 1)         score_mask = (             group_mask.unsqueeze(-1)         ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `scores_for_choice`

Occurrences: 2

Context: ...hape(-1, self.n_routed_experts)         )         scores_for_choice = router_logits_for_choice.masked_fill(~score_mas...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...lf.hidden_size = config.hidden_size          self.self_attn = Glm4MoeAttention(config=config, layer_idx=layer...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `shared_experts`

Occurrences: 2

Context: ...elf.gate = Glm4MoeTopkRouter(config)         self.shared_experts = Glm4MoeMLP(             config=config, intermed...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...Glm4MoeConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["Glm4MoeDecoderLa...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `token_idx`

Occurrences: 4

Context: ..._experts:                 continue             _, token_idx = torch.where(expert_mask[expert_idx])           ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `top_k`

Occurrences: 3

Context: ...nit__()         self.config = config         self.top_k = config.num_experts_per_tok         self.n_route...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `top_k_index`

Occurrences: 2

Context: ...elf,         hidden_states: torch.Tensor,         top_k_index: torch.Tensor,         top_k_weights: torch.Tenso...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `top_k_weights`

Occurrences: 3

Context: ...ensor,         top_k_index: torch.Tensor,         top_k_weights: torch.Tensor,     ) -> torch.Tensor:         fin...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `topk_group`

Occurrences: 5

Context: ...       self.n_group = config.n_group         self.topk_group = config.topk_group         self.norm_topk_prob =...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `topk_indices`

Occurrences: 5

Context: ...oice.masked_fill(~score_mask.bool(), 0.0)         topk_indices = torch.topk(scores_for_choice, k=self.top_k, dim...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `topk_weights`

Occurrences: 8

Context: ...e, k=self.top_k, dim=-1, sorted=False)[1]         topk_weights = router_logits.gather(1, topk_indices)         i...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `torch`

Occurrences: 85

Context: ...llable from typing import Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `torch.nn.functional`

Occurrences: 2

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F from torch import nn  from ... import initia...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...   This file was automatically generated from src/transformers/models/glm4_moe/modular_glm4_moe.py. #           ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense.  from collections.abc import Callable from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ... self.intermediate_size, bias=False)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `use_cache`

Occurrences: 8

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...mport GenerationMixin from ...integrations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `use_qk_norm`

Occurrences: 4

Context: ...dim, config.hidden_size, bias=False)         self.use_qk_norm = config.use_qk_norm         if self.use_qk_norm:...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.v_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `value_states`

Occurrences: 8

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_glm4_moe.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ...torch.Tensor:         final_hidden_states = torch.zeros_like(hidden_states)         num_experts = top_k_weight...

[View in documentation](modeling_glm4_moe.py_docs.md)

