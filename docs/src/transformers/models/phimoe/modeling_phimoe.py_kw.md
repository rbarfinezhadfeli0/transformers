# Keywords: modeling_phimoe.py

**File**: `src/transformers/models/phimoe/modeling_phimoe.py`
**Keywords extracted**: 252

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_phimoe.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_phimoe.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, PhimoeForCausalLM          >>> model = PhimoeFor...

[View in documentation](modeling_phimoe.py_docs.md)

### `Cache`

Occurrences: 5

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_phimoe.py_docs.md)

### `Callable`

Occurrences: 3

Context: ... under the License.   from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_phimoe.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_phimoe.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None...

[View in documentation](modeling_phimoe.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_phimoe.py_docs.md)

### `GenericForSequenceClassification`

Occurrences: 2

Context: ...window_causal_mask from ...modeling_layers import GenericForSequenceClassification, GradientCheckpointingLayer from ...modeling_outp...

[View in documentation](modeling_phimoe.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...g_layers import GenericForSequenceClassification, GradientCheckpointingLayer from ...modeling_outputs import MoeCausalLMOutput...

[View in documentation](modeling_phimoe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Microsoft and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_phimoe.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ..._hidden_layers)]         )         self.norm = nn.LayerNorm(config.hidden_size, eps=config.rms_norm_eps, elem...

[View in documentation](modeling_phimoe.py_docs.md)

### `LongTensor`

Occurrences: 11

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[TransformersKwa...

[View in documentation](modeling_phimoe.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..._size, self.padding_idx)         self.layers = nn.ModuleList(             [PhimoeDecoderLayer(config, layer_id...

[View in documentation](modeling_phimoe.py_docs.md)

### `MoeCausalLMOutputWithPast`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_uti...

[View in documentation](modeling_phimoe.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 4

Context: ...odeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNC...

[View in documentation](modeling_phimoe.py_docs.md)

### `Optional`

Occurrences: 32

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_phimoe.py_docs.md)

### `OutputRecorder`

Occurrences: 2

Context: ...ng, can_return_tuple from ...utils.generic import OutputRecorder, check_model_inputs from .configuration_phimoe im...

[View in documentation](modeling_phimoe.py_docs.md)

### `PhimoeAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class PhimoeAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_phimoe.py_docs.md)

### `PhimoeConfig`

Occurrences: 9

Context: ...ck_model_inputs from .configuration_phimoe import PhimoeConfig   class PhimoeRotaryEmbedding(nn.Module):     inv...

[View in documentation](modeling_phimoe.py_docs.md)

### `PhimoeDecoderLayer`

Occurrences: 4

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class PhimoeDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_phimoe.py_docs.md)

### `PhimoeExperts`

Occurrences: 3

Context: ...        None,             None,         )   class PhimoeExperts(nn.Module):     """Collection of expert weights s...

[View in documentation](modeling_phimoe.py_docs.md)

### `PhimoeForCausalLM`

Occurrences: 4

Context: ...verall_loss * num_experts   @auto_docstring class PhimoeForCausalLM(PhimoePreTrainedModel, GenerationMixin):     _tie...

[View in documentation](modeling_phimoe.py_docs.md)

### `PhimoeForSequenceClassification`

Occurrences: 2

Context: ...gs,         )         return model_inputs   class PhimoeForSequenceClassification(GenericForSequenceClassification, PhimoePreTraine...

[View in documentation](modeling_phimoe.py_docs.md)

### `PhimoeModel`

Occurrences: 3

Context: ...eight, mean=0.0, std=std)   @auto_docstring class PhimoeModel(PhimoePreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_phimoe.py_docs.md)

### `PhimoeMultiplier`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class PhimoeMultiplier(torch.autograd.Function):     @staticmethod     d...

[View in documentation](modeling_phimoe.py_docs.md)

### `PhimoePreTrainedModel`

Occurrences: 5

Context: ...     return hidden_states   @auto_docstring class PhimoePreTrainedModel(PreTrainedModel):     config: PhimoeConfig     ba...

[View in documentation](modeling_phimoe.py_docs.md)

### `PhimoeRMSNorm`

Occurrences: 4

Context: ...)   @use_kernel_forward_from_hub("RMSNorm") class PhimoeRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_phimoe.py_docs.md)

### `PhimoeRotaryEmbedding`

Occurrences: 2

Context: ....configuration_phimoe import PhimoeConfig   class PhimoeRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_phimoe.py_docs.md)

### `PhimoeSparseMoeBlock`

Occurrences: 2

Context: ... return routing_weights, selected_experts   class PhimoeSparseMoeBlock(nn.Module):     """     This implementation is   ...

[View in documentation](modeling_phimoe.py_docs.md)

### `PhimoeTopKRouter`

Occurrences: 4

Context: ...ltiplier,         selected_experts,     )   class PhimoeTopKRouter(nn.Linear):     def __init__(self, config: Phimoe...

[View in documentation](modeling_phimoe.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_phimoe.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_phimoe.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_phimoe.py_docs.md)

### `TransformersKwargs`

Occurrences: 6

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.g...

[View in documentation](modeling_phimoe.py_docs.md)

### `Unpack`

Occurrences: 6

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_phimoe.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...     if layer_type is not None:             raise ValueError(                 f"{self.__class__.__name__} does...

[View in documentation](modeling_phimoe.py_docs.md)

### `__init__`

Occurrences: 18

Context: ...sor  # fix linting for `register_buffer`      def __init__(self, config: PhimoeConfig, device=None):        ...

[View in documentation](modeling_phimoe.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...moeAttention,     }      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_phimoe.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ....hidden_dim, self.intermediate_dim))         self.act_fn = ACT2FN[config.hidden_act]      def forward(    ...

[View in documentation](modeling_phimoe.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_phimoe.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ....num_attention_heads * self.head_dim, bias=config.attention_bias         )         self.k_proj = nn.Linear(       ...

[View in documentation](modeling_phimoe.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...  self.scaling = self.head_dim**-0.5         self.attention_dropout = config.attention_dropout         self.is_causal...

[View in documentation](modeling_phimoe.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_phimoe.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_phimoe.py_docs.md)

### `attention_mask`

Occurrences: 26

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_phimoe.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = self.rope_init_fn(self.config, device)         ...

[View in documentation](modeling_phimoe.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_phimoe.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_phimoe.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import Ou...

[View in documentation](modeling_phimoe.py_docs.md)

### `aux_loss`

Occurrences: 5

Context: ...gits, labels, self.vocab_size, **kwargs)          aux_loss = None         if output_router_logits:          ...

[View in documentation](modeling_phimoe.py_docs.md)

### `backward`

Occurrences: 2

Context: ...      ctx: Context object to save information for backward computation.             scores (torch.Tensor): I...

[View in documentation](modeling_phimoe.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...el(PreTrainedModel):     config: PhimoeConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_phimoe.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_phimoe.py_docs.md)

### `batch_size`

Occurrences: 13

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modeling_phimoe.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_phimoe.py_docs.md)

### `cache_position`

Occurrences: 22

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_phimoe.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_phimoe.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import OutputRecorder, chec...

[View in documentation](modeling_phimoe.py_docs.md)

### `causal_mask`

Occurrences: 4

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_phimoe.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...uple from ...utils.generic import OutputRecorder, check_model_inputs from .configuration_phimoe import PhimoeConfig   ...

[View in documentation](modeling_phimoe.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modeling_phimoe.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...sions and # limitations under the License.   from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_phimoe.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...embed_tokens.weight"}     _tp_plan = {"lm_head": "colwise_rep"}     _pp_plan = {"lm_head": (["hidden_states"], ...

[View in documentation](modeling_phimoe.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...type"]         self.rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_phimoe.py_docs.md)

### `compute_device`

Occurrences: 4

Context: ...0      if isinstance(gate_logits, tuple):         compute_device = gate_logits[0].device         concatenated_gate...

[View in documentation](modeling_phimoe.py_docs.md)

### `concatenated_gate_logits`

Occurrences: 3

Context: ...   compute_device = gate_logits[0].device         concatenated_gate_logits = torch.cat([layer_gate.to(compute_device) for la...

[View in documentation](modeling_phimoe.py_docs.md)

### `configuration_phimoe`

Occurrences: 1

Context: ...c import OutputRecorder, check_model_inputs from .configuration_phimoe import PhimoeConfig   class PhimoeRotaryEmbedding...

[View in documentation](modeling_phimoe.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...nel_forward_from_hub from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modeling_phimoe.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 2

Context: ... from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeling_layers import GenericForSequence...

[View in documentation](modeling_phimoe.py_docs.md)

### `current_hidden_states`

Occurrences: 6

Context: ...up_proj[expert_idx]).chunk(2, dim=-1)             current_hidden_states = self.act_fn(gate) * up             current_hidd...

[View in documentation](modeling_phimoe.py_docs.md)

### `current_state`

Occurrences: 2

Context: ... torch.where(expert_mask[expert_idx])             current_state = hidden_states[token_idx]             gate, up =...

[View in documentation](modeling_phimoe.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelOutputWithPast = self.m...

[View in documentation](modeling_phimoe.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...        )          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modeling_phimoe.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelOutputWithPas...

[View in documentation](modeling_phimoe.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states, position_ids=position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modeling_phimoe.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_phimoe.py_docs.md)

### `down_proj`

Occurrences: 3

Context: ....intermediate_dim, self.hidden_dim))         self.down_proj = nn.Parameter(torch.empty(self.num_experts, self...

[View in documentation](modeling_phimoe.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_phimoe.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_phimoe.py_docs.md)

### `elementwise_affine`

Occurrences: 1

Context: ...Norm(config.hidden_size, eps=config.rms_norm_eps, elementwise_affine=True)         self.rotary_emb = PhimoeRotaryEmbed...

[View in documentation](modeling_phimoe.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_phimoe.py_docs.md)

### `empty_like`

Occurrences: 4

Context: ...             masked_gates                 - torch.empty_like(masked_gates, memory_format=torch.legacy_contiguo...

[View in documentation](modeling_phimoe.py_docs.md)

### `expert_attention_mask`

Occurrences: 3

Context: ...s as 0 with the same shape of expert_mask         expert_attention_mask = (             attention_mask[None, :, :, None, ...

[View in documentation](modeling_phimoe.py_docs.md)

### `expert_hit`

Occurrences: 2

Context: ...t_mask = expert_mask.permute(2, 1, 0)             expert_hit = torch.greater(expert_mask.sum(dim=(-1, -2)), 0)...

[View in documentation](modeling_phimoe.py_docs.md)

### `expert_idx`

Occurrences: 8

Context: ...mask.sum(dim=(-1, -2)), 0).nonzero()          for expert_idx in expert_hit:             expert_idx = expert_id...

[View in documentation](modeling_phimoe.py_docs.md)

### `expert_mask`

Occurrences: 9

Context: ...hape[1]         with torch.no_grad():             expert_mask = torch.nn.functional.one_hot(top_k_index, num_cl...

[View in documentation](modeling_phimoe.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_phimoe.py_docs.md)

### `ffn_dim`

Occurrences: 1

Context: ...self.hidden_dim = config.hidden_size         self.ffn_dim = config.intermediate_size         self.num_exper...

[View in documentation](modeling_phimoe.py_docs.md)

### `final_hidden_states`

Occurrences: 6

Context: ...hts: torch.Tensor,     ) -> torch.Tensor:         final_hidden_states = torch.zeros_like(hidden_states)         num_exp...

[View in documentation](modeling_phimoe.py_docs.md)

### `forward`

Occurrences: 14

Context: ...h advanced RoPE types (e.g. dynamic rope)     def forward(self, x, position_ids=None, layer_type=None):    ...

[View in documentation](modeling_phimoe.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...orCausalLM          >>> model = PhimoeForCausalLM.from_pretrained("mistralai/Phimoe-8x7B-v0.1")         >>> tokeniz...

[View in documentation](modeling_phimoe.py_docs.md)

### `gate_logits`

Occurrences: 7

Context: ...es,         )   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch.Tensor], None], ...

[View in documentation](modeling_phimoe.py_docs.md)

### `gate_up_proj`

Occurrences: 3

Context: ...diate_dim = config.intermediate_size         self.gate_up_proj = nn.Parameter(torch.empty(self.num_experts, 2 * ...

[View in documentation](modeling_phimoe.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_phimoe.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_phimoe.py_docs.md)

### `grad_at_output`

Occurrences: 6

Context: ...aticmethod     def backward(         ctx,         grad_at_output: torch.Tensor,     ):         """         Backwar...

[View in documentation](modeling_phimoe.py_docs.md)

### `grad_at_scores_expanded`

Occurrences: 3

Context: ..._at_output = grad_at_output * multiplier          grad_at_scores_expanded = masked_gates * grad_at_output.mul(-1)         g...

[View in documentation](modeling_phimoe.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...PhimoeRotaryEmbedding(config=config)         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_phimoe.py_docs.md)

### `head_dim`

Occurrences: 17

Context: ...ters["rope_theta"]         dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_atten...

[View in documentation](modeling_phimoe.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...mediate_dim))         self.act_fn = ACT2FN[config.hidden_act]      def forward(         self,         hidden_s...

[View in documentation](modeling_phimoe.py_docs.md)

### `hidden_dim`

Occurrences: 8

Context: ...m_experts = config.num_local_experts         self.hidden_dim = config.hidden_size         self.intermediate_di...

[View in documentation](modeling_phimoe.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_phimoe.py_docs.md)

### `hidden_size`

Occurrences: 18

Context: ...dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_attention_heads          attention_...

[View in documentation](modeling_phimoe.py_docs.md)

### `hidden_states`

Occurrences: 65

Context: ... sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     "...

[View in documentation](modeling_phimoe.py_docs.md)

### `index_add_`

Occurrences: 1

Context: ...expert_idx, None]             final_hidden_states.index_add_(0, token_idx, current_hidden_states.to(final_hidd...

[View in documentation](modeling_phimoe.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_phimoe.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...)._init_weights(module)         std = self.config.initializer_range         if isinstance(module, PhimoeExperts):    ...

[View in documentation](modeling_phimoe.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_phimoe.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...tion(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_phimoe.py_docs.md)

### `input_ids`

Occurrences: 13

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_phimoe.py_docs.md)

### `input_jitter_noise`

Occurrences: 10

Context: ...r_noise = config.router_jitter_noise         self.input_jitter_noise = config.input_jitter_noise      def forward(self...

[View in documentation](modeling_phimoe.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...f.mlp = PhimoeSparseMoeBlock(config)         self.input_layernorm = PhimoeRMSNorm(config.hidden_size, eps=config.rm...

[View in documentation](modeling_phimoe.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...  ) -> tuple[torch.Tensor, torch.Tensor]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_phimoe.py_docs.md)

### `inputs_embeds`

Occurrences: 15

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_phimoe.py_docs.md)

### `intermediate_dim`

Occurrences: 3

Context: ...self.hidden_dim = config.hidden_size         self.intermediate_dim = config.intermediate_size         self.gate_up_p...

[View in documentation](modeling_phimoe.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...idden_size         self.intermediate_dim = config.intermediate_size         self.gate_up_proj = nn.Parameter(torch.em...

[View in documentation](modeling_phimoe.py_docs.md)

### `inv_freq`

Occurrences: 9

Context: ...fig   class PhimoeRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_phimoe.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...ion_scaling if mscale is None else mscale         inv_freq_expanded = inv_freq[None, :, None].float().expand(position...

[View in documentation](modeling_phimoe.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...n_dropout = config.attention_dropout         self.is_causal = True          self.q_proj = nn.Linear(         ...

[View in documentation](modeling_phimoe.py_docs.md)

### `jitter_eps`

Occurrences: 5

Context: ...urn final_hidden_states   def sparsemixer(scores, jitter_eps, training, top_k=2):     """     Sparse mixer fun...

[View in documentation](modeling_phimoe.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_phimoe.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.k_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_phimoe.py_docs.md)

### `key_states`

Occurrences: 9

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_phimoe.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...stral is the output type, we need MoE             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_phimoe.py_docs.md)

### `layer_gate`

Occurrences: 2

Context: ...ice         concatenated_gate_logits = torch.cat([layer_gate.to(compute_device) for layer_gate in gate_logits]...

[View in documentation](modeling_phimoe.py_docs.md)

### `layer_idx`

Occurrences: 8

Context: ..."""      def __init__(self, config: PhimoeConfig, layer_idx: int):         super().__init__()         self.co...

[View in documentation](modeling_phimoe.py_docs.md)

### `layer_name`

Occurrences: 1

Context: ..."router_logits": OutputRecorder(PhimoeTopKRouter, layer_name="mlp.router", index=0),         "hidden_states": ...

[View in documentation](modeling_phimoe.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelO...

[View in documentation](modeling_phimoe.py_docs.md)

### `layer_type`

Occurrences: 4

Context: ...rope)     def forward(self, x, position_ids=None, layer_type=None):         if layer_type is not None:        ...

[View in documentation](modeling_phimoe.py_docs.md)

### `legacy_contiguous_format`

Occurrences: 2

Context: ...orch.empty_like(masked_gates, memory_format=torch.legacy_contiguous_format).exponential_().log()             )             ....

[View in documentation](modeling_phimoe.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}     _tp_pla...

[View in documentation](modeling_phimoe.py_docs.md)

### `lm_head_bias`

Occurrences: 1

Context: ....hidden_size, config.vocab_size, bias=self.config.lm_head_bias)         self.router_aux_loss_coef = config.route...

[View in documentation](modeling_phimoe.py_docs.md)

### `load_balancing_loss_func`

Occurrences: 2

Context: ... past_key_values=past_key_values,         )   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch...

[View in documentation](modeling_phimoe.py_docs.md)

### `logical_or`

Occurrences: 2

Context: ...im=-1, keepdim=True)         mask_for_one = torch.logical_or(             selected_experts == max_ind,        ...

[View in documentation](modeling_phimoe.py_docs.md)

### `logits_to_keep`

Occurrences: 7

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_phimoe.py_docs.md)

### `long_mscale`

Occurrences: 1

Context: ..._len:             mscale = (                 self.long_mscale                 if seq_len > self.config.rope_par...

[View in documentation](modeling_phimoe.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits, labels, self.vocab_size, **kwargs)       ...

[View in documentation](modeling_phimoe.py_docs.md)

### `mask_for_one`

Occurrences: 7

Context: ...nsor,         masked_gates: torch.Tensor,         mask_for_one: torch.Tensor,     ):         """         Forward...

[View in documentation](modeling_phimoe.py_docs.md)

### `mask_function`

Occurrences: 2

Context: ...sition_ids = cache_position.unsqueeze(0)          mask_function = create_causal_mask if self.config.sliding_windo...

[View in documentation](modeling_phimoe.py_docs.md)

### `mask_logits_threshold`

Occurrences: 10

Context: ...ad():         # Compute mask for sparsity         mask_logits_threshold, max_ind = scores.max(dim=-1, keepdim=True)      ...

[View in documentation](modeling_phimoe.py_docs.md)

### `masked_fill`

Occurrences: 2

Context: ..._eps)      # Apply mask     masked_gates = scores.masked_fill(mask_logits_threshold, float("-inf"))     if trai...

[View in documentation](modeling_phimoe.py_docs.md)

### `masked_gates`

Occurrences: 14

Context: ...,         selected_experts: torch.Tensor,         masked_gates: torch.Tensor,         mask_for_one: torch.Tensor...

[View in documentation](modeling_phimoe.py_docs.md)

### `masked_scores`

Occurrences: 3

Context: ...= multiplier_o      # Masked out first expert     masked_scores = torch.scatter(         scores,         -1,     ...

[View in documentation](modeling_phimoe.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask, create_sliding_window_...

[View in documentation](modeling_phimoe.py_docs.md)

### `max_ind`

Occurrences: 8

Context: ... mask for sparsity         mask_logits_threshold, max_ind = scores.max(dim=-1, keepdim=True)         factor...

[View in documentation](modeling_phimoe.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modeling_phimoe.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_phimoe.py_docs.md)

### `max_scores`

Occurrences: 4

Context: ...training:         # Compute midpoint mask         max_scores, max_ind = masked_gates.max(dim=-1, keepdim=True)...

[View in documentation](modeling_phimoe.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_phimoe.py_docs.md)

### `memory_format`

Occurrences: 2

Context: ...                 - torch.empty_like(masked_gates, memory_format=torch.legacy_contiguous_format).exponential_().lo...

[View in documentation](modeling_phimoe.py_docs.md)

### `model_inputs`

Occurrences: 2

Context: ...:                 past_key_values = None          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_phimoe.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...l_mask, create_sliding_window_causal_mask from ...modeling_layers import GenericForSequenceClassification, Gradient...

[View in documentation](modeling_phimoe.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...lassification, GradientCheckpointingLayer from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputW...

[View in documentation](modeling_phimoe.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...lLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_phimoe.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_phimoe.py_docs.md)

### `modular_phimoe`

Occurrences: 2

Context: ...lly generated from src/transformers/models/phimoe/modular_phimoe.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_phimoe.py_docs.md)

### `multiplier_o`

Occurrences: 3

Context: ...d_gates = torch.softmax(masked_gates, dim=-1)     multiplier_o = masked_gates.gather(dim=-1, index=selected_expe...

[View in documentation](modeling_phimoe.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...mbed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_phimoe.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_phimoe.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this...

[View in documentation](modeling_phimoe.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...t_mask = torch.nn.functional.one_hot(top_k_index, num_classes=num_experts + 1)             expert_mask = expert...

[View in documentation](modeling_phimoe.py_docs.md)

### `num_experts`

Occurrences: 18

Context: ...eConfig):         super().__init__()         self.num_experts = config.num_local_experts         self.hidden_di...

[View in documentation](modeling_phimoe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 4

Context: ...fig.num_local_experts         self.top_k = config.num_experts_per_tok         self.router = PhimoeTopKRouter(config)   ...

[View in documentation](modeling_phimoe.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = nn.LayerNorm(conf...

[View in documentation](modeling_phimoe.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_phimoe.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_phimoe.py_docs.md)

### `num_local_experts`

Occurrences: 4

Context: ...er().__init__()         self.num_experts = config.num_local_experts         self.hidden_dim = config.hidden_size     ...

[View in documentation](modeling_phimoe.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.o_proj = nn.Linear(             config.num_attention_hea...

[View in documentation](modeling_phimoe.py_docs.md)

### `one_hot`

Occurrences: 2

Context: ...():             expert_mask = torch.nn.functional.one_hot(top_k_index, num_classes=num_experts + 1)        ...

[View in documentation](modeling_phimoe.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_phimoe.py_docs.md)

### `original_max_position_embeddings`

Occurrences: 4

Context: ...        if seq_len > self.config.rope_parameters["original_max_position_embeddings"]                 else self.short_mscale         ...

[View in documentation](modeling_phimoe.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_phimoe.py_docs.md)

### `output_router_logits`

Occurrences: 8

Context: ...        use_cache: Optional[bool] = None,         output_router_logits: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_phimoe.py_docs.md)

### `overall_loss`

Occurrences: 2

Context: ...r_per_expert_attention_mask, dim=0         )      overall_loss = torch.sum(tokens_per_expert * router_prob_per_e...

[View in documentation](modeling_phimoe.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_phimoe.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_phimoe.py_docs.md)

### `past_key_values`

Occurrences: 28

Context: ...tion_mask: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_phimoe.py_docs.md)

### `past_length`

Occurrences: 2

Context: ...ax_position_embeddings + 1         ):             past_length = cache_position[0]             if past_length <=...

[View in documentation](modeling_phimoe.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_phimoe.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modeling_phimoe.py_docs.md)

### `position_ids`

Occurrences: 30

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids=None, layer_type=None):         if layer_type is ...

[View in documentation](modeling_phimoe.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_phimoe.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = PhimoeRMSNorm(config.hidden_size, eps=config.rm...

[View in documentation](modeling_phimoe.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs()     @auto_docstring ...

[View in documentation](modeling_phimoe.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 3

Context: ...formers.models.phi3.modeling_phi3.Phi3ForCausalLM.prepare_inputs_for_generation     def prepare_inputs_for_generation(         se...

[View in documentation](modeling_phimoe.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_phimoe.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_phimoe.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...opout         self.is_causal = True          self.q_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_phimoe.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modeling_phimoe.py_docs.md)

### `rand_like`

Occurrences: 2

Context: ...   selected_experts == max_ind,             torch.rand_like(max_scores) > 0.75,  # Heun's third-order method ...

[View in documentation](modeling_phimoe.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: PhimoeConfig, de...

[View in documentation](modeling_phimoe.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_phimoe.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ..._half(k) * sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_phimoe.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_phimoe.py_docs.md)

### `rms_norm_eps`

Occurrences: 3

Context: ...rm = PhimoeRMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = PhimoeRM...

[View in documentation](modeling_phimoe.py_docs.md)

### `rope_init_fn`

Occurrences: 4

Context: ....config.rope_parameters["rope_type"]         self.rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_phimoe.py_docs.md)

### `rope_parameters`

Occurrences: 4

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         self.rope_init_fn: Callable ...

[View in documentation](modeling_phimoe.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_phimoe.py_docs.md)

### `rope_type`

Occurrences: 5

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_phimoe.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...s_norm_eps, elementwise_affine=True)         self.rotary_emb = PhimoeRotaryEmbedding(config=config)         se...

[View in documentation](modeling_phimoe.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...    return cos.to(x.dtype), sin.to(x.dtype)   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_phimoe.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 3

Context: ...size, bias=self.config.lm_head_bias)         self.router_aux_loss_coef = config.router_aux_loss_coef         self.num_ex...

[View in documentation](modeling_phimoe.py_docs.md)

### `router_jitter_noise`

Occurrences: 3

Context: ...onfig.num_local_experts, bias=False)         self.router_jitter_noise = config.router_jitter_noise         self.input_j...

[View in documentation](modeling_phimoe.py_docs.md)

### `router_logits`

Occurrences: 7

Context: ...0 + self.input_jitter_noise             )         router_logits = super().forward(hidden_states)         routing_...

[View in documentation](modeling_phimoe.py_docs.md)

### `router_per_expert_attention_mask`

Occurrences: 3

Context: ... with the same shape of tokens_per_expert         router_per_expert_attention_mask = (             attention_mask[None, :, :, None] ...

[View in documentation](modeling_phimoe.py_docs.md)

### `router_prob_per_expert`

Occurrences: 3

Context: ...e probability of routing to these experts         router_prob_per_expert = torch.mean(routing_weights, dim=0)     else:   ...

[View in documentation](modeling_phimoe.py_docs.md)

### `routing_weights`

Occurrences: 10

Context: ...r_logits = super().forward(hidden_states)         routing_weights, selected_experts = sparsemixer(             rout...

[View in documentation](modeling_phimoe.py_docs.md)

### `save_for_backward`

Occurrences: 1

Context: ...sult of the forward pass.         """         ctx.save_for_backward(multiplier, selected_experts, masked_gates)      ...

[View in documentation](modeling_phimoe.py_docs.md)

### `saved_tensors`

Occurrences: 1

Context: ... multiplier, selected_experts, masked_gates = ctx.saved_tensors          grad_at_output = grad_at_output * multip...

[View in documentation](modeling_phimoe.py_docs.md)

### `scatter_add_`

Occurrences: 1

Context: ...at_output.mul(-1)         grad_at_scores_expanded.scatter_add_(             dim=-1,             index=selected_e...

[View in documentation](modeling_phimoe.py_docs.md)

### `selected_experts`

Occurrences: 21

Context: ...Tensor,         multiplier: torch.Tensor,         selected_experts: torch.Tensor,         masked_gates: torch.Tensor...

[View in documentation](modeling_phimoe.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...lf.hidden_size = config.hidden_size          self.self_attn = PhimoeAttention(config, layer_idx)          sel...

[View in documentation](modeling_phimoe.py_docs.md)

### `seq_len`

Occurrences: 9

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modeling_phimoe.py_docs.md)

### `sequence_length`

Occurrences: 10

Context: ...orch.Tensor) -> torch.Tensor:         batch_size, sequence_length, hidden_dim = hidden_states.shape         if self...

[View in documentation](modeling_phimoe.py_docs.md)

### `short_mscale`

Occurrences: 1

Context: ...x_position_embeddings"]                 else self.short_mscale             )         inv_freq, attention_scaling...

[View in documentation](modeling_phimoe.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_phimoe.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_phimoe.py_docs.md)

### `sliding_window`

Occurrences: 1

Context: ...mask_function = create_causal_mask if self.config.sliding_window is None else create_sliding_window_causal_mask   ...

[View in documentation](modeling_phimoe.py_docs.md)

### `sparsemixer`

Occurrences: 2

Context: ...dtype))          return final_hidden_states   def sparsemixer(scores, jitter_eps, training, top_k=2):     """  ...

[View in documentation](modeling_phimoe.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ... PhimoeConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["PhimoeDecoderLay...

[View in documentation](modeling_phimoe.py_docs.md)

### `token_idx`

Occurrences: 4

Context: ..._experts:                 continue             _, token_idx = torch.where(expert_mask[expert_idx])           ...

[View in documentation](modeling_phimoe.py_docs.md)

### `tokens_per_expert`

Occurrences: 4

Context: ...rcentage of tokens routed to each experts         tokens_per_expert = torch.mean(expert_mask.float(), dim=0)         ...

[View in documentation](modeling_phimoe.py_docs.md)

### `top_k`

Occurrences: 8

Context: ...s   def sparsemixer(scores, jitter_eps, training, top_k=2):     """     Sparse mixer function to select t...

[View in documentation](modeling_phimoe.py_docs.md)

### `top_k_index`

Occurrences: 2

Context: ...elf,         hidden_states: torch.Tensor,         top_k_index: torch.Tensor,         top_k_weights: torch.Tenso...

[View in documentation](modeling_phimoe.py_docs.md)

### `top_k_weights`

Occurrences: 3

Context: ...ensor,         top_k_index: torch.Tensor,         top_k_weights: torch.Tensor,     ) -> torch.Tensor:         fin...

[View in documentation](modeling_phimoe.py_docs.md)

### `torch`

Occurrences: 135

Context: ...llable from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_phimoe.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...   This file was automatically generated from src/transformers/models/phimoe/modular_phimoe.py. #               ...

[View in documentation](modeling_phimoe.py_docs.md)

### `transformers.models.phi3.modeling_phi3.Phi3ForCausalLM.prepare_inputs_for_generation`

Occurrences: 1

Context: ...tputs.router_logits,         )      # Copied from transformers.models.phi3.modeling_phi3.Phi3ForCausalLM.prepare_inputs_for_generation     def prepare_inputs_for_generation(         se...

[View in documentation](modeling_phimoe.py_docs.md)

### `type_as`

Occurrences: 2

Context: ...e = torch.add(0.3333, mask_for_one, alpha=0.6667).type_as(masked_gates)          multiplier = PhimoeMultipl...

[View in documentation](modeling_phimoe.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ense.   from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_phimoe.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_phimoe.py_docs.md)

### `use_cache`

Occurrences: 10

Context: ...beds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_phimoe.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...mport GenerationMixin from ...integrations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask, ...

[View in documentation](modeling_phimoe.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.v_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_phimoe.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_phimoe.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_phimoe.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_phimoe.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ...torch.Tensor:         final_hidden_states = torch.zeros_like(hidden_states)         num_experts = top_k_weight...

[View in documentation](modeling_phimoe.py_docs.md)

