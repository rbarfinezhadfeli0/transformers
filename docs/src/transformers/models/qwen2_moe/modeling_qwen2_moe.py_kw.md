# Keywords: modeling_qwen2_moe.py

**File**: `src/transformers/models/qwen2_moe/modeling_qwen2_moe.py`
**Keywords extracted**: 236

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, Qwen2MoeForCausalLM          >>> model = Qwen2Mo...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `Cache`

Occurrences: 5

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...s under the License.  from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `GenericForQuestionAnswering`

Occurrences: 2

Context: ..._causal_mask from ...modeling_layers import (     GenericForQuestionAnswering,     GenericForSequenceClassification,     Generi...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `GenericForSequenceClassification`

Occurrences: 2

Context: ...ers import (     GenericForQuestionAnswering,     GenericForSequenceClassification,     GenericForTokenClassification,     GradientC...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `GenericForTokenClassification`

Occurrences: 2

Context: ...wering,     GenericForSequenceClassification,     GenericForTokenClassification,     GradientCheckpointingLayer, ) from ...modeli...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ification,     GenericForTokenClassification,     GradientCheckpointingLayer, ) from ...modeling_outputs import MoeCausalLMOut...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2024 The Qwen team, Alibaba Group and the HuggingFace Inc. team. All rights reserved. # # This code is ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `LongTensor`

Occurrences: 11

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[TransformersKwa...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..._size, self.padding_idx)         self.layers = nn.ModuleList(             [Qwen2MoeDecoderLayer(config, layer_...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `MoeCausalLMOutputWithPast`

Occurrences: 3

Context: ...kpointingLayer, ) from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_uti...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 4

Context: ...odeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNC...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `Optional`

Occurrences: 33

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch import torch.nn.functional a...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `OutputRecorder`

Occurrences: 2

Context: ...ng, can_return_tuple from ...utils.generic import OutputRecorder, check_model_inputs from .configuration_qwen2_moe...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `Qwen2MoeAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class Qwen2MoeAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `Qwen2MoeConfig`

Occurrences: 7

Context: ...model_inputs from .configuration_qwen2_moe import Qwen2MoeConfig   @use_kernel_forward_from_hub("RMSNorm") class Q...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `Qwen2MoeDecoderLayer`

Occurrences: 4

Context: ... hidden_dim)         return expert_output   class Qwen2MoeDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `Qwen2MoeExperts`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class Qwen2MoeExperts(nn.Module):     """Collection of expert weights s...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `Qwen2MoeForCausalLM`

Occurrences: 4

Context: ...verall_loss * num_experts   @auto_docstring class Qwen2MoeForCausalLM(Qwen2MoePreTrainedModel, GenerationMixin):     _t...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `Qwen2MoeForQuestionAnswering`

Occurrences: 2

Context: ...sification, Qwen2MoePreTrainedModel): ...   class Qwen2MoeForQuestionAnswering(GenericForQuestionAnswering, Qwen2MoePreTrainedMo...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `Qwen2MoeForSequenceClassification`

Occurrences: 2

Context: ...r_logits=outputs.router_logits,         )   class Qwen2MoeForSequenceClassification(GenericForSequenceClassification, Qwen2MoePreTrai...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `Qwen2MoeForTokenClassification`

Occurrences: 2

Context: ...sification, Qwen2MoePreTrainedModel): ...   class Qwen2MoeForTokenClassification(GenericForTokenClassification, Qwen2MoePreTrained...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `Qwen2MoeMLP`

Occurrences: 3

Context: ....to(dtype=x.dtype), sin.to(dtype=x.dtype)   class Qwen2MoeMLP(nn.Module):     def __init__(self, config, interm...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `Qwen2MoeModel`

Occurrences: 3

Context: ...eight, mean=0.0, std=std)   @auto_docstring class Qwen2MoeModel(Qwen2MoePreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `Qwen2MoePreTrainedModel`

Occurrences: 7

Context: ...     return hidden_states   @auto_docstring class Qwen2MoePreTrainedModel(PreTrainedModel):     config: Qwen2MoeConfig     ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `Qwen2MoeRMSNorm`

Occurrences: 5

Context: ...g   @use_kernel_forward_from_hub("RMSNorm") class Qwen2MoeRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `Qwen2MoeRotaryEmbedding`

Occurrences: 2

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class Qwen2MoeRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `Qwen2MoeSparseMoeBlock`

Occurrences: 2

Context: ...     return router_scores, router_indices   class Qwen2MoeSparseMoeBlock(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `Qwen2MoeTopKRouter`

Occurrences: 4

Context: ...ype))          return final_hidden_states   class Qwen2MoeTopKRouter(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `TransformersKwargs`

Occurrences: 6

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.g...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `Unpack`

Occurrences: 6

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `__init__`

Occurrences: 20

Context: ...SNorm") class Qwen2MoeRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """        ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...MoeAttention,     }      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `act_fn`

Occurrences: 4

Context: ..._size, self.hidden_size, bias=False)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...  self.scaling = self.head_dim**-0.5         self.attention_dropout = config.attention_dropout         self.is_causal...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `attention_mask`

Occurrences: 24

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import Ou...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `aux_loss`

Occurrences: 5

Context: ...gits, labels, self.vocab_size, **kwargs)          aux_loss = None         if output_router_logits:          ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...(PreTrainedModel):     config: Qwen2MoeConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `cache_position`

Occurrences: 18

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import OutputRecorder, chec...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `causal_mask_mapping`

Occurrences: 3

Context: ...ared by e.g. `generate`         if not isinstance(causal_mask_mapping := attention_mask, dict):             # Prepare m...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...uple from ...utils.generic import OutputRecorder, check_model_inputs from .configuration_qwen2_moe import Qwen2MoeConf...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...embed_tokens.weight"}     _tp_plan = {"lm_head": "colwise_rep"}     _pp_plan = {"lm_head": (["hidden_states"], ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `compute_device`

Occurrences: 4

Context: ...0      if isinstance(gate_logits, tuple):         compute_device = gate_logits[0].device         concatenated_gate...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `concatenated_gate_logits`

Occurrences: 3

Context: ...   compute_device = gate_logits[0].device         concatenated_gate_logits = torch.cat([layer_gate.to(compute_device) for la...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...nel_forward_from_hub from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 2

Context: ... from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeling_layers import (     GenericForQu...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `current_hidden_states`

Occurrences: 6

Context: ...up_proj[expert_idx]).chunk(2, dim=-1)             current_hidden_states = self.act_fn(gate) * up             current_hidd...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `current_state`

Occurrences: 2

Context: ... torch.where(expert_mask[expert_idx])             current_state = hidden_states[token_idx]             gate, up =...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelOutputWithPast = self.m...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...        )          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelOutputWithPas...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ..._emb(hidden_states, position_ids)          for i, decoder_layer in enumerate(self.layers[: self.config.num_hidden...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `decoder_sparse_step`

Occurrences: 1

Context: ...nfig.num_experts > 0 and (layer_idx + 1) % config.decoder_sparse_step == 0         ):             self.mlp = Qwen2MoeSp...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `down_proj`

Occurrences: 7

Context: ... self.intermediate_size, bias=False)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `expert_attention_mask`

Occurrences: 3

Context: ...s as 0 with the same shape of expert_mask         expert_attention_mask = (             attention_mask[None, :, :, None, ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `expert_hit`

Occurrences: 2

Context: ...t_mask = expert_mask.permute(2, 1, 0)             expert_hit = torch.greater(expert_mask.sum(dim=(-1, -2)), 0)...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `expert_idx`

Occurrences: 8

Context: ...mask.sum(dim=(-1, -2)), 0).nonzero()          for expert_idx in expert_hit:             expert_idx = expert_id...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `expert_mask`

Occurrences: 9

Context: ...hape[1]         with torch.no_grad():             expert_mask = torch.nn.functional.one_hot(top_k_index, num_cl...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `expert_output`

Occurrences: 5

Context: ...perts = self.gate(hidden_states_reshaped)         expert_output = self.experts(hidden_states_reshaped, selected_e...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `final_hidden_states`

Occurrences: 4

Context: ...hts: torch.Tensor,     ) -> torch.Tensor:         final_hidden_states = torch.zeros_like(hidden_states)         num_exp...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `forward`

Occurrences: 11

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidde...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...CausalLM          >>> model = Qwen2MoeForCausalLM.from_pretrained("mistralai/Qwen2Moe-8x7B-v0.1")         >>> token...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...         causal_mask_mapping = {                 "full_attention": create_causal_mask(**mask_kwargs),             ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `gate_logits`

Occurrences: 7

Context: ...ne,         )   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch.Tensor], None], ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ..._size is None else intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `gate_up_proj`

Occurrences: 3

Context: ...e_dim = config.moe_intermediate_size         self.gate_up_proj = nn.Parameter(torch.empty(self.num_experts, 2 * ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...en2MoeRotaryEmbedding(config=config)         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `head_dim`

Occurrences: 17

Context: ...ters["rope_theta"]         dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_atten...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ..., bias=False)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self, x):         down_proj = s...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `hidden_dim`

Occurrences: 9

Context: ...elf.num_experts = config.num_experts         self.hidden_dim = config.hidden_size         self.intermediate_di...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `hidden_size`

Occurrences: 23

Context: ...wen2MoeRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """         Qwen2MoeRMSNorm i...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `hidden_states`

Occurrences: 59

Context: ...elf.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype      ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `hidden_states_reshaped`

Occurrences: 5

Context: ..._length, hidden_dim = hidden_states.shape         hidden_states_reshaped = hidden_states.view(-1, hidden_dim)         shar...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `index_add_`

Occurrences: 1

Context: ...expert_idx, None]             final_hidden_states.index_add_(0, token_idx, current_hidden_states.to(final_hidd...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...tional as F from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...)._init_weights(module)         std = self.config.initializer_range         if isinstance(module, Qwen2MoeExperts):  ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...          "config": self.config,                 "input_embeds": inputs_embeds,                 "attention_mask"...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...diate_size=config.intermediate_size)         self.input_layernorm = Qwen2MoeRMSNorm(config.hidden_size, eps=config....

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...  ) -> tuple[torch.Tensor, torch.Tensor]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `inputs_embeds`

Occurrences: 12

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `intermediate_dim`

Occurrences: 3

Context: ...self.hidden_dim = config.hidden_size         self.intermediate_dim = config.moe_intermediate_size         self.gate_...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `intermediate_size`

Occurrences: 11

Context: ...MoeMLP(nn.Module):     def __init__(self, config, intermediate_size=None):         super().__init__()         self.co...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ..."   class Qwen2MoeRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...n_dropout = config.attention_dropout         self.is_causal = True          self.q_proj = nn.Linear(config.hi...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...self.head_dim, bias=config.qkv_bias)         self.k_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `key_states`

Occurrences: 9

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...       return MoeModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `layer_gate`

Occurrences: 2

Context: ...ice         concatenated_gate_logits = torch.cat([layer_gate.to(compute_device) for layer_gate in gate_logits]...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `layer_idx`

Occurrences: 11

Context: ..."      def __init__(self, config: Qwen2MoeConfig, layer_idx: int):         super().__init__()         self.co...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelO...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `layer_types`

Occurrences: 2

Context: ...g.hidden_size, bias=False)         if self.config.layer_types[layer_idx] == "sliding_attention":             se...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}     _tp_pla...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `load_balancing_loss_func`

Occurrences: 2

Context: ...ey_values if use_cache else None,         )   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits, labels, self.vocab_size, **kwargs)       ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `mask_kwargs`

Occurrences: 3

Context: ...             # Prepare mask arguments             mask_kwargs = {                 "config": self.config,       ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask, create_sliding_window_...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `mlp_only_layers`

Occurrences: 1

Context: ...g, layer_idx)         if (layer_idx not in config.mlp_only_layers) and (             config.num_experts > 0 and (la...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...l_mask, create_sliding_window_causal_mask from ...modeling_layers import (     GenericForQuestionAnswering,     Gen...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...cation,     GradientCheckpointingLayer, ) from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputW...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...lLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `moe_intermediate_size`

Occurrences: 1

Context: ...idden_size         self.intermediate_dim = config.moe_intermediate_size         self.gate_up_proj = nn.Parameter(torch.em...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...mbed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `norm_topk_prob`

Occurrences: 3

Context: ...elf.num_experts = config.num_experts         self.norm_topk_prob = config.norm_topk_prob         self.hidden_dim =...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...t_mask = torch.nn.functional.one_hot(top_k_index, num_classes=num_experts + 1)             expert_mask = expert...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `num_experts`

Occurrences: 24

Context: ... config):         super().__init__()         self.num_experts = config.num_experts         self.hidden_dim = co...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 4

Context: ...   super().__init__()         self.top_k = config.num_experts_per_tok         self.num_experts = config.num_experts    ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = Qwen2MoeRMSNorm(c...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...self.head_dim, bias=config.qkv_bias)         self.o_proj = nn.Linear(config.num_attention_heads * self.hea...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `one_hot`

Occurrences: 2

Context: ...():             expert_mask = torch.nn.functional.one_hot(top_k_index, num_classes=num_experts + 1)        ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `output_router_logits`

Occurrences: 8

Context: ...        use_cache: Optional[bool] = None,         output_router_logits: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `overall_loss`

Occurrences: 2

Context: ...r_per_expert_attention_mask, dim=0         )      overall_loss = torch.sum(tokens_per_expert * router_prob_per_e...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `past_key_values`

Occurrences: 23

Context: ...tion_mask: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `position_ids`

Occurrences: 25

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = Qwen2MoeRMSNorm(config.hidden_size, eps=config....

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs()     @auto_docstring ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...opout         self.is_causal = True          self.q_proj = nn.Linear(config.hidden_size, config.num_attent...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `qkv_bias`

Occurrences: 3

Context: ....num_attention_heads * self.head_dim, bias=config.qkv_bias)         self.k_proj = nn.Linear(config.hidden_si...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: Qwen2MoeConfig, ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ..._half(k) * sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `rms_norm_eps`

Occurrences: 3

Context: ... = Qwen2MoeRMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = Qwen2Moe...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = Qwen2MoeRotaryEmbedding(config=config)         ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...* self.up_proj(x))         return down_proj   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 3

Context: ...size, config.vocab_size, bias=False)         self.router_aux_loss_coef = config.router_aux_loss_coef         self.num_ex...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `router_indices`

Occurrences: 3

Context: ...pe=torch.float, dim=-1)         router_top_value, router_indices = torch.topk(router_logits, self.top_k, dim=-1)  ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `router_logits`

Occurrences: 10

Context: ...idden_states.reshape(-1, self.hidden_dim)         router_logits = F.linear(hidden_states, self.weight)  # (seq_le...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `router_per_expert_attention_mask`

Occurrences: 3

Context: ... with the same shape of tokens_per_expert         router_per_expert_attention_mask = (             attention_mask[None, :, :, None] ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `router_prob_per_expert`

Occurrences: 3

Context: ...e probability of routing to these experts         router_prob_per_expert = torch.mean(routing_weights, dim=0)     else:   ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `router_scores`

Occurrences: 2

Context: ... router_top_value.to(router_logits.dtype)         router_scores = torch.zeros_like(router_logits).scatter_(1, rou...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `router_top_value`

Occurrences: 6

Context: ...router_logits, dtype=torch.float, dim=-1)         router_top_value, router_indices = torch.topk(router_logits, self....

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `routing_weights`

Occurrences: 6

Context: ...elf.shared_expert(hidden_states_reshaped)         routing_weights, selected_experts = self.gate(hidden_states_resha...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `selected_experts`

Occurrences: 4

Context: ...(hidden_states_reshaped)         routing_weights, selected_experts = self.gate(hidden_states_reshaped)         exper...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...dx: int):         super().__init__()         self.self_attn = Qwen2MoeAttention(config, layer_idx)         if...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `seq_len`

Occurrences: 7

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `sequence_length`

Occurrences: 9

Context: ...[torch.Tensor, torch.Tensor]:         batch_size, sequence_length, hidden_dim = hidden_states.shape         hidden_...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `shared_expert`

Occurrences: 2

Context: ...lf.experts = Qwen2MoeExperts(config)         self.shared_expert = Qwen2MoeMLP(config, intermediate_size=config.sh...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `shared_expert_gate`

Occurrences: 2

Context: ...fig.shared_expert_intermediate_size)         self.shared_expert_gate = torch.nn.Linear(config.hidden_size, 1, bias=Fal...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `shared_expert_intermediate_size`

Occurrences: 1

Context: ...rt = Qwen2MoeMLP(config, intermediate_size=config.shared_expert_intermediate_size)         self.shared_expert_gate = torch.nn.Linea...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `shared_expert_output`

Occurrences: 4

Context: ...aped = hidden_states.view(-1, hidden_dim)         shared_expert_output = self.shared_expert(hidden_states_reshaped)     ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `sliding_attention`

Occurrences: 2

Context: ...        if self.config.layer_types[layer_idx] == "sliding_attention":             self.sliding_window = config.slidin...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `sliding_window`

Occurrences: 2

Context: ...yer_idx] == "sliding_attention":             self.sliding_window = config.sliding_window      def forward(        ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...wen2MoeConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["Qwen2MoeDecoderL...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `token_idx`

Occurrences: 4

Context: ..._experts:                 continue             _, token_idx = torch.where(expert_mask[expert_idx])           ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `tokens_per_expert`

Occurrences: 4

Context: ...rcentage of tokens routed to each experts         tokens_per_expert = torch.mean(expert_mask.float(), dim=0)         ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `top_k`

Occurrences: 8

Context: ... config):         super().__init__()         self.top_k = config.num_experts_per_tok         self.num_exp...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `top_k_index`

Occurrences: 2

Context: ...elf,         hidden_states: torch.Tensor,         top_k_index: torch.Tensor,         top_k_weights: torch.Tenso...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `top_k_weights`

Occurrences: 3

Context: ...ensor,         top_k_index: torch.Tensor,         top_k_weights: torch.Tensor,     ) -> torch.Tensor:         fin...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `torch`

Occurrences: 101

Context: ...llable from typing import Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `torch.nn.functional`

Occurrences: 5

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F from torch import nn  from ... import initia...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...   This file was automatically generated from src/transformers/models/qwen2_moe/modular_qwen2_moe.py. #         ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense.  from collections.abc import Callable from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ... self.intermediate_size, bias=False)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `use_cache`

Occurrences: 11

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...mport GenerationMixin from ...integrations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask, ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...self.head_dim, bias=config.qkv_bias)         self.v_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_qwen2_moe.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ...torch.Tensor:         final_hidden_states = torch.zeros_like(hidden_states)         num_experts = top_k_weight...

[View in documentation](modeling_qwen2_moe.py_docs.md)

