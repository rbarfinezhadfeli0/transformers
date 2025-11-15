# Keywords: modeling_deepseek_v2.py

**File**: `src/transformers/models/deepseek_v2/modeling_deepseek_v2.py`
**Keywords extracted**: 233

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, DeepseekV2ForCausalLM          >>> model = Deeps...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 4

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_uti...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `Cache`

Occurrences: 5

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...s under the License.  from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `DeepseekV2Attention`

Occurrences: 3

Context: ...(3).type_as(xk)     return xq_out, xk_out   class DeepseekV2Attention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `DeepseekV2Config`

Occurrences: 9

Context: ...del_inputs from .configuration_deepseek_v2 import DeepseekV2Config   class DeepseekV2Experts(nn.Module):     """Coll...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `DeepseekV2DecoderLayer`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class DeepseekV2DecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `DeepseekV2Experts`

Occurrences: 2

Context: ...ation_deepseek_v2 import DeepseekV2Config   class DeepseekV2Experts(nn.Module):     """Collection of expert weights s...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `DeepseekV2ForCausalLM`

Occurrences: 4

Context: ...ast_key_values,         )   @auto_docstring class DeepseekV2ForCausalLM(DeepseekV2PreTrainedModel, GenerationMixin):     ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `DeepseekV2ForSequenceClassification`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class DeepseekV2ForSequenceClassification(GenericForSequenceClassification, DeepseekV2PreTr...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `DeepseekV2MLP`

Occurrences: 3

Context: ..._shared_experts             self.shared_experts = DeepseekV2MLP(config=config, intermediate_size=intermediate_siz...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `DeepseekV2Model`

Occurrences: 3

Context: ...config.initializer_range)   @auto_docstring class DeepseekV2Model(DeepseekV2PreTrainedModel):     def __init__(self...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `DeepseekV2Moe`

Occurrences: 3

Context: ...ype))          return final_hidden_states   class DeepseekV2Moe(nn.Module):     def __init__(self, config: Deepse...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `DeepseekV2PreTrainedModel`

Occurrences: 5

Context: ...     return hidden_states   @auto_docstring class DeepseekV2PreTrainedModel(PreTrainedModel):     config: DeepseekV2Config   ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `DeepseekV2RMSNorm`

Occurrences: 7

Context: ...j   @use_kernel_forward_from_hub("RMSNorm") class DeepseekV2RMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `DeepseekV2RotaryEmbedding`

Occurrences: 2

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class DeepseekV2RotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         cache_position: Optional[torch.L...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `GenericForSequenceClassification`

Occurrences: 2

Context: ...create_causal_mask from ...modeling_layers import GenericForSequenceClassification, GradientCheckpointingLayer from ...modeling_outp...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...g_layers import GenericForSequenceClassification, GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2025 HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `LongTensor`

Occurrences: 10

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         position_embeddings: Optional[tu...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..._size, self.padding_idx)         self.layers = nn.ModuleList(             [DeepseekV2DecoderLayer(config, laye...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `Optional`

Occurrences: 34

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch import torch.nn.functional a...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `TransformersKwargs`

Occurrences: 5

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.g...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `Unpack`

Occurrences: 5

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `__init__`

Occurrences: 18

Context: ... expert weights stored as 3D tensors."""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...kV2Attention,     }      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `act_fn`

Occurrences: 4

Context: ....hidden_dim, self.intermediate_dim))         self.act_fn = ACT2FN[config.hidden_act]      def forward(    ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `apply_rotary_emb`

Occurrences: 2

Context: ...ous()      return attn_output, attn_weights   def apply_rotary_emb(     xq: torch.Tensor,     xk: torch.Tensor,     ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `attention_bias`

Occurrences: 3

Context: ...self.hidden_size, config.q_lora_rank, bias=config.attention_bias)             self.q_a_layernorm = DeepseekV2RMSNo...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...g         self.layer_idx = layer_idx         self.attention_dropout = config.attention_dropout         self.hidden_si...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...[0, self.qk_head_dim - self.v_head_dim])          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `attention_mask`

Occurrences: 15

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `attention_scaling`

Occurrences: 2

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `attn_output`

Occurrences: 12

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import ch...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...reTrainedModel):     config: DeepseekV2Config     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...e_tokens_to_experts(self, router_logits):         batch_size, seq_len, hidden_dim = router_logits.shape       ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"cache_position": cache_position}             ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `cache_position`

Occurrences: 18

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import check_model_inputs f...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `causal_mask`

Occurrences: 4

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ng, can_return_tuple from ...utils.generic import check_model_inputs from .configuration_deepseek_v2 import DeepseekV2...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...embed_tokens.weight"}     _tp_plan = {"lm_head": "colwise_rep"}     _pp_plan = {"lm_head": (["hidden_states"], ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `compressed_kv`

Occurrences: 2

Context: ...ead_dim, self.qk_rope_head_dim], dim=-1)          compressed_kv = self.kv_a_proj_with_mqa(hidden_states)         ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...nel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_layers import GenericForSequence...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `current_hidden_states`

Occurrences: 6

Context: ...up_proj[expert_idx]).chunk(2, dim=-1)             current_hidden_states = self.act_fn(gate) * up             current_hidd...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `current_state`

Occurrences: 2

Context: ... torch.where(expert_mask[expert_idx])             current_state = hidden_states[token_idx]             gate, up =...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states, position_ids=position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `down_proj`

Occurrences: 6

Context: ....intermediate_dim, self.hidden_dim))         self.down_proj = nn.Parameter(torch.empty(self.num_experts, self...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `expert_hit`

Occurrences: 2

Context: ...t_mask = expert_mask.permute(2, 1, 0)             expert_hit = torch.greater(expert_mask.sum(dim=(-1, -2)), 0)...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `expert_idx`

Occurrences: 8

Context: ...mask.sum(dim=(-1, -2)), 0).nonzero()          for expert_idx in expert_hit:             expert_idx = expert_id...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `expert_mask`

Occurrences: 5

Context: ...hape[1]         with torch.no_grad():             expert_mask = torch.nn.functional.one_hot(top_k_index, num_cl...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `final_hidden_states`

Occurrences: 4

Context: ...hts: torch.Tensor,     ) -> torch.Tensor:         final_hidden_states = torch.zeros_like(hidden_states)         num_exp...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `first_k_dense_replace`

Occurrences: 1

Context: ...lp = DeepseekV2Moe(config) if layer_idx >= config.first_k_dense_replace else DeepseekV2MLP(config)          self.input_la...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `forward`

Occurrences: 9

Context: ... self.act_fn = ACT2FN[config.hidden_act]      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `freqs_cis`

Occurrences: 9

Context: ...osition_ids_expanded).transpose(1, 2)             freqs_cis = torch.polar(torch.ones_like(freqs), freqs)  # C...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...usalLM          >>> model = DeepseekV2ForCausalLM.from_pretrained("meta-deepseek_v2/DeepseekV2-2-7b-hf")         >>...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ..._size is None else intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `gate_up_proj`

Occurrences: 2

Context: ...e_dim = config.moe_intermediate_size         self.gate_up_proj = nn.Parameter(torch.empty(self.num_experts, 2 * ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...seekV2RotaryEmbedding(config=config)         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `group_idx`

Occurrences: 2

Context: ...elf.num_group, -1).max(dim=-1).values             group_idx = torch.topk(group_scores, k=self.topk_group, dim...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `group_limited_greedy`

Occurrences: 1

Context: ..., sorted=False)         elif self.topk_method == "group_limited_greedy":             group_scores = router_logits.view(b...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `group_mask`

Occurrences: 3

Context: ....topk_group, dim=-1, sorted=False)[1]             group_mask = torch.zeros_like(group_scores)             grou...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `group_scores`

Occurrences: 3

Context: ...opk_method == "group_limited_greedy":             group_scores = router_logits.view(batch_size * seq_len, self.n...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ...ters["rope_theta"]         dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_atten...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...mediate_dim))         self.act_fn = ACT2FN[config.hidden_act]      def forward(         self,         hidden_s...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `hidden_dim`

Occurrences: 5

Context: ...um_experts = config.n_routed_experts         self.hidden_dim = config.hidden_size         self.intermediate_di...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `hidden_size`

Occurrences: 26

Context: ...n_routed_experts         self.hidden_dim = config.hidden_size         self.intermediate_dim = config.moe_interm...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `hidden_states`

Occurrences: 64

Context: ...dden_act]      def forward(         self,         hidden_states: torch.Tensor,         top_k_index: torch.Tensor,...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `index_add_`

Occurrences: 1

Context: ...expert_idx, None]             final_hidden_states.index_add_(0, token_idx, current_hidden_states.to(final_hidd...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...tional as F from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...al_(module.gate.weight, mean=0.0, std=self.config.initializer_range)   @auto_docstring class DeepseekV2Model(Deepseek...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ..._replace else DeepseekV2MLP(config)          self.input_layernorm = DeepseekV2RMSNorm(config.hidden_size, eps=confi...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `inputs_embeds`

Occurrences: 12

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         cach...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `intermediate_dim`

Occurrences: 3

Context: ...self.hidden_dim = config.hidden_size         self.intermediate_dim = config.moe_intermediate_size         self.gate_...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `intermediate_size`

Occurrences: 11

Context: ... config.n_shared_experts is not None:             intermediate_size = config.moe_intermediate_size * config.n_shared_...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...  class DeepseekV2RotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...heads // config.num_key_value_heads          self.is_causal = True          if self.q_lora_rank is None:     ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `k_nope`

Occurrences: 7

Context: ... = self.kv_a_proj_with_mqa(hidden_states)         k_nope, k_pe = torch.split(compressed_kv, [self.kv_lora_...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `k_pe`

Occurrences: 8

Context: ...kv_a_proj_with_mqa(hidden_states)         k_nope, k_pe = torch.split(compressed_kv, [self.kv_lora_rank, ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `key_shape`

Occurrences: 2

Context: ...h_size, seq_length, -1, self.qk_head_dim)         key_shape = (batch_size, seq_length, -1, self.qk_nope_head_...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `key_states`

Occurrences: 7

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `kv_a_layernorm`

Occurrences: 2

Context: ...ias=config.attention_bias,         )         self.kv_a_layernorm = DeepseekV2RMSNorm(config.kv_lora_rank)         ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `kv_a_proj_with_mqa`

Occurrences: 2

Context: ...ads * self.qk_head_dim, bias=False)          self.kv_a_proj_with_mqa = nn.Linear(             self.hidden_size,       ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `kv_b_proj`

Occurrences: 2

Context: ...epseekV2RMSNorm(config.kv_lora_rank)         self.kv_b_proj = nn.Linear(             config.kv_lora_rank,    ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `kv_lora_rank`

Occurrences: 6

Context: ...e_head_dim = config.qk_rope_head_dim         self.kv_lora_rank = config.kv_lora_rank         self.v_head_dim = c...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `layer_idx`

Occurrences: 10

Context: ...     def __init__(self, config: DeepseekV2Config, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}     _tp_pla...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...         )             tmp_scores = router_logits.masked_fill(~score_mask.bool(), 0.0)             topk_weight,...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_layers...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `mlp_bias`

Occurrences: 3

Context: ....hidden_size, self.intermediate_size, bias=config.mlp_bias)         self.up_proj = nn.Linear(self.hidden_siz...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_layers import GenericForSequenceClassification, Gradient...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...lassification, GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...delOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `moe_intermediate_size`

Occurrences: 2

Context: ...idden_size         self.intermediate_dim = config.moe_intermediate_size         self.gate_up_proj = nn.Parameter(torch.em...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `n_group`

Occurrences: 1

Context: ...onfig.topk_method         self.num_group = config.n_group         self.top_k = config.num_experts_per_tok  ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ..._cis   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `n_routed_experts`

Occurrences: 2

Context: ...er().__init__()         self.num_experts = config.n_routed_experts         self.hidden_dim = config.hidden_size     ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `n_shared_experts`

Occurrences: 2

Context: ...g.n_routed_experts, bias=False)         if config.n_shared_experts is not None:             intermediate_size = conf...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...perts = top_k_weights.shape[1]         with torch.no_grad():             expert_mask = torch.nn.functional....

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...t_mask = torch.nn.functional.one_hot(top_k_index, num_classes=num_experts + 1)             expert_mask = expert...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `num_experts`

Occurrences: 7

Context: ... config):         super().__init__()         self.num_experts = config.n_routed_experts         self.hidden_dim...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `num_experts_per_tok`

Occurrences: 1

Context: ...roup = config.n_group         self.top_k = config.num_experts_per_tok         self.topk_group = config.topk_group      ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `num_group`

Occurrences: 4

Context: ...elf.topk_method = config.topk_method         self.num_group = config.n_group         self.top_k = config.num_...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `num_heads`

Occurrences: 5

Context: ...elf.hidden_size = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = DeepseekV2RMSNorm...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `num_key_value_heads`

Occurrences: 5

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...,             bias=False,         )          self.o_proj = nn.Linear(             self.num_heads * self.v_...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `one_hot`

Occurrences: 1

Context: ...():             expert_mask = torch.nn.functional.one_hot(top_k_index, num_classes=num_experts + 1)        ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...e(1, 2)             freqs_cis = torch.polar(torch.ones_like(freqs), freqs)  # Convert to complex representati...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `orig_shape`

Occurrences: 2

Context: ...Tensor:         residuals = hidden_states         orig_shape = hidden_states.shape         router_logits = nn....

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `past_key_values`

Occurrences: 23

Context: ...tion_mask: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...ition: Optional[torch.LongTensor] = None,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `position_ids`

Occurrences: 19

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...at().expand(position_ids.shape[0], -1, 1)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = DeepseekV2RMSNorm(config.hidden_size, eps=confi...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs()     @auto_docstring ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `q_a_layernorm`

Occurrences: 2

Context: ...ank, bias=config.attention_bias)             self.q_a_layernorm = DeepseekV2RMSNorm(config.q_lora_rank)          ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `q_a_proj`

Occurrences: 2

Context: ...d_dim, bias=False)         else:             self.q_a_proj = nn.Linear(self.hidden_size, config.q_lora_rank,...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `q_b_proj`

Occurrences: 2

Context: ...eekV2RMSNorm(config.q_lora_rank)             self.q_b_proj = nn.Linear(config.q_lora_rank, self.num_heads * ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `q_lora_rank`

Occurrences: 7

Context: ...gs = config.max_position_embeddings          self.q_lora_rank = config.q_lora_rank         self.qk_rope_head_di...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `q_nope`

Occurrences: 2

Context: ...  q = q.view(query_shape).transpose(1, 2)         q_nope, q_pe = torch.split(q, [self.qk_nope_head_dim, se...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `q_pe`

Occurrences: 5

Context: ...view(query_shape).transpose(1, 2)         q_nope, q_pe = torch.split(q, [self.qk_nope_head_dim, self.qk_...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...    if self.q_lora_rank is None:             self.q_proj = nn.Linear(self.hidden_size, self.num_heads * se...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `qk_head_dim`

Occurrences: 9

Context: ...e_head_dim = config.qk_nope_head_dim         self.qk_head_dim = config.qk_nope_head_dim + config.qk_rope_head_d...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `qk_nope_head_dim`

Occurrences: 6

Context: ... self.v_head_dim = config.v_head_dim         self.qk_nope_head_dim = config.qk_nope_head_dim         self.qk_head_di...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `qk_rope_head_dim`

Occurrences: 8

Context: ...elf.q_lora_rank = config.q_lora_rank         self.qk_rope_head_dim = config.qk_rope_head_dim         self.kv_lora_ra...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `query_shape`

Occurrences: 2

Context: ...ze, seq_length = hidden_states.shape[:-1]         query_shape = (batch_size, seq_length, -1, self.qk_head_dim) ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `query_states`

Occurrences: 2

Context: ..._pe = k_pe.expand(*k_nope.shape[:-1], -1)         query_states = torch.cat((q_nope, q_pe), dim=-1)         key_s...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: DeepseekV2Config...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ...attention_scaling          return freqs_cis   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `rms_norm_eps`

Occurrences: 3

Context: ... DeepseekV2RMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = Deepseek...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = DeepseekV2RotaryEmbedding(config=config)       ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `route_tokens_to_experts`

Occurrences: 2

Context: ...     self.topk_group = config.topk_group      def route_tokens_to_experts(self, router_logits):         batch_size, seq_len...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `routed_scaling_factor`

Occurrences: 3

Context: ...intermediate_size=intermediate_size)         self.routed_scaling_factor = config.routed_scaling_factor         self.topk_...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `router_logits`

Occurrences: 12

Context: ...topk_group      def route_tokens_to_experts(self, router_logits):         batch_size, seq_len, hidden_dim = route...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `score_mask`

Occurrences: 2

Context: ... group_mask.scatter_(1, group_idx, 1)             score_mask = (                 group_mask.unsqueeze(-1)     ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...lf.hidden_size = config.hidden_size          self.self_attn = DeepseekV2Attention(config=config, layer_idx=la...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `seq_len`

Occurrences: 7

Context: ...experts(self, router_logits):         batch_size, seq_len, hidden_dim = router_logits.shape         router_...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...tional[tuple[torch.Tensor]]]:         batch_size, seq_length = hidden_states.shape[:-1]         query_shape = ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `shared_experts`

Occurrences: 2

Context: ...e_size * config.n_shared_experts             self.shared_experts = DeepseekV2MLP(config=config, intermediate_size=...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...pseekV2Config     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["DeepseekV2Decode...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `tmp_scores`

Occurrences: 2

Context: ...tch_size * seq_len, -1)             )             tmp_scores = router_logits.masked_fill(~score_mask.bool(), 0...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `token_idx`

Occurrences: 4

Context: ..._experts:                 continue             _, token_idx = torch.where(expert_mask[expert_idx])           ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `top_k`

Occurrences: 3

Context: ...     self.num_group = config.n_group         self.top_k = config.num_experts_per_tok         self.topk_gr...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `top_k_index`

Occurrences: 2

Context: ...elf,         hidden_states: torch.Tensor,         top_k_index: torch.Tensor,         top_k_weights: torch.Tenso...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `top_k_weights`

Occurrences: 3

Context: ...ensor,         top_k_index: torch.Tensor,         top_k_weights: torch.Tensor,     ) -> torch.Tensor:         fin...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `topk_group`

Occurrences: 3

Context: ...f.top_k = config.num_experts_per_tok         self.topk_group = config.topk_group      def route_tokens_to_expe...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `topk_idx`

Occurrences: 4

Context: ...topk_method == "greedy":             topk_weight, topk_idx = torch.topk(router_logits, k=self.top_k, dim=-1,...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `topk_indices`

Occurrences: 2

Context: ...2), self.gate.weight.type(torch.float32))         topk_indices, topk_weights = self.route_tokens_to_experts(rout...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `topk_method`

Occurrences: 4

Context: ...actor = config.routed_scaling_factor         self.topk_method = config.topk_method         self.num_group = con...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `topk_weight`

Occurrences: 7

Context: ...     if self.topk_method == "greedy":             topk_weight, topk_idx = torch.topk(router_logits, k=self.top_...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `topk_weights`

Occurrences: 2

Context: ...weight.type(torch.float32))         topk_indices, topk_weights = self.route_tokens_to_experts(router_logits)    ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `torch`

Occurrences: 95

Context: ...llable from typing import Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `torch.nn.functional`

Occurrences: 2

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F from torch import nn  from ... import initia...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...   This file was automatically generated from src/transformers/models/deepseek_v2/modular_deepseek_v2.py. #     ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `type_as`

Occurrences: 2

Context: ... = torch.view_as_real(xq_ * freqs_cis).flatten(3).type_as(xq)     xk_out = torch.view_as_real(xk_ * freqs_c...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense.  from collections.abc import Callable from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...rmediate_size, bias=config.mlp_bias)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `use_cache`

Occurrences: 8

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...mport GenerationMixin from ...integrations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `v_head_dim`

Occurrences: 10

Context: ...f.kv_lora_rank = config.kv_lora_rank         self.v_head_dim = config.v_head_dim         self.qk_nope_head_dim...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `value_states`

Occurrences: 8

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `view_as_complex`

Occurrences: 2

Context: ...uple[torch.Tensor, torch.Tensor]:     xq_ = torch.view_as_complex(xq.float().reshape(*xq.shape[:-1], -1, 2))     xk...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `view_as_real`

Occurrences: 2

Context: ...s.unsqueeze(1).to(xq_.device)      xq_out = torch.view_as_real(xq_ * freqs_cis).flatten(3).type_as(xq)     xk_ou...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `xk_out`

Occurrences: 2

Context: ..._real(xq_ * freqs_cis).flatten(3).type_as(xq)     xk_out = torch.view_as_real(xk_ * freqs_cis).flatten(3)....

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `xq_out`

Occurrences: 2

Context: ..._cis = freqs_cis.unsqueeze(1).to(xq_.device)      xq_out = torch.view_as_real(xq_ * freqs_cis).flatten(3)....

[View in documentation](modeling_deepseek_v2.py_docs.md)

### `zeros_like`

Occurrences: 3

Context: ...torch.Tensor:         final_hidden_states = torch.zeros_like(hidden_states)         num_experts = top_k_weight...

[View in documentation](modeling_deepseek_v2.py_docs.md)

