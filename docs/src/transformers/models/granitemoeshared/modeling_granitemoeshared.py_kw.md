# Keywords: modeling_granitemoeshared.py

**File**: `src/transformers/models/granitemoeshared/modeling_granitemoeshared.py`
**Keywords extracted**: 240

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, GraniteMoeSharedForCausalLM          >>> model =...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `Cache`

Occurrences: 5

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...ns under the License. from collections.abc import Callable from typing import Optional, TypedDict, Union  im...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `DataDependentOutputException`

Occurrences: 1

Context: ...with a fake tensor exception at`)         # (and `DataDependentOutputException`)         expert_size = expert_size.tolist()     ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `FloatTensor`

Occurrences: 5

Context: ...raniteFlashAttentionKwargs],     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import MoeCausalLMOutput...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `GraniteFlashAttentionKwargs`

Occurrences: 2

Context: ...temoeshared import GraniteMoeSharedConfig   class GraniteFlashAttentionKwargs(TypedDict, total=False):     """     Keyword argu...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `GraniteMoeSharedAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class GraniteMoeSharedAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `GraniteMoeSharedConfig`

Occurrences: 10

Context: ...nputs from .configuration_granitemoeshared import GraniteMoeSharedConfig   class GraniteFlashAttentionKwargs(TypedDict, to...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `GraniteMoeSharedDecoderLayer`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class GraniteMoeSharedDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `GraniteMoeSharedForCausalLM`

Occurrences: 4

Context: ...verall_loss * num_experts   @auto_docstring class GraniteMoeSharedForCausalLM(GraniteMoeSharedPreTrainedModel, GenerationMixin)...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `GraniteMoeSharedMLP`

Occurrences: 2

Context: ...ength_k: int     seq_idx: torch.IntTensor   class GraniteMoeSharedMLP(nn.Module):     """     MLP layer for shared expe...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `GraniteMoeSharedMoE`

Occurrences: 2

Context: ...h_index, batch_gates, expert_size, logits   class GraniteMoeSharedMoE(nn.Module):     """     A Sparsely gated mixture ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `GraniteMoeSharedModel`

Occurrences: 3

Context: ...e), sin.to(dtype=x.dtype)   @auto_docstring class GraniteMoeSharedModel(GraniteMoeSharedPreTrainedModel):     def __init_...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `GraniteMoeSharedParallelExperts`

Occurrences: 6

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class GraniteMoeSharedParallelExperts(nn.Module):     def __init__(self, num_experts: i...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `GraniteMoeSharedPreTrainedModel`

Occurrences: 4

Context: ...     return hidden_states   @auto_docstring class GraniteMoeSharedPreTrainedModel(PreTrainedModel):     config: GraniteMoeSharedCon...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `GraniteMoeSharedRMSNorm`

Occurrences: 5

Context: ...s   @use_kernel_forward_from_hub("RMSNorm") class GraniteMoeSharedRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `GraniteMoeSharedRotaryEmbedding`

Occurrences: 2

Context: ...n=0.0, std=self.config.initializer_range)   class GraniteMoeSharedRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `GraniteMoeSharedTopKGating`

Occurrences: 2

Context: ...utput_list, dim=0)         return results   class GraniteMoeSharedTopKGating(nn.Module):     def __init__(self, input_size: in...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2024 IBM and the HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `IntTensor`

Occurrences: 2

Context: ...nce length for key state.         seq_idx (`torch.IntTensor):             Index of each packed sequence.     ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `LongTensor`

Occurrences: 15

Context: ...s.      Attributes:         cu_seq_lens_q (`torch.LongTensor`)             Gets cumulative sequence length for...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..._size, self.padding_idx)         self.layers = nn.ModuleList(             [GraniteMoeSharedDecoderLayer(config...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `MoeCausalLMOutputWithPast`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_uti...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 3

Context: ...odeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNC...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `Optional`

Occurrences: 34

Context: ...ollections.abc import Callable from typing import Optional, TypedDict, Union  import torch from torch import...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring from ...utils.generic import can_...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `TypedDict`

Occurrences: 2

Context: ....abc import Callable from typing import Optional, TypedDict, Union  import torch from torch import nn from to...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `Unpack`

Occurrences: 5

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `__init__`

Occurrences: 20

Context: ...ject with model hyperparameters.     """      def __init__(self, config: GraniteMoeSharedConfig):         su...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...redAttention,     }      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ....num_attention_heads * self.head_dim, bias=config.attention_bias         )         self.k_proj = nn.Linear(       ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...n_multiplier  # Only diff with llama         self.attention_dropout = config.attention_dropout         self.is_causal...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `attention_mask`

Occurrences: 23

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `attention_multiplier`

Occurrences: 1

Context: ...num_key_value_heads         self.scaling = config.attention_multiplier  # Only diff with llama         self.attention_dr...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring from ...utils.generic import can_return_tuple, ch...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `aux_loss`

Occurrences: 5

Context: ...                 **kwargs,             )          aux_loss = None         if output_router_logits:          ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...nedModel):     config: GraniteMoeSharedConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `batch_gates`

Occurrences: 4

Context: ...k_gates.flatten()  # [num_tokens * top_k]         batch_gates = top_k_gates[index_sorted_experts]  # [num_token...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `batch_index`

Occurrences: 5

Context: ...k_experts.sort(0)  # [num_tokens * top_k]         batch_index = index_sorted_experts.div(self.top_k, rounding_m...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...   logits = self.layer(hidden_states).float()  # [batch_size x seq_len, num_experts]         top_k_logits, top...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `block_sparse_moe`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.block_sparse_moe = GraniteMoeSharedMoE(config)         self.residu...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `cache_position`

Occurrences: 18

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...args, auto_docstring from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_granitemo...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `causal_mask`

Occurrences: 4

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ng from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_granitemoeshared import Grani...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `chunked_hidden_states`

Occurrences: 6

Context: ...states = self.input_linear(hidden_states)         chunked_hidden_states = hidden_states.chunk(2, dim=-1)         hidden_s...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Callable from typing import Optional, Type...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...embed_tokens.weight"}     _tp_plan = {"lm_head": "colwise_rep"}     _pp_plan = {"lm_head": (["hidden_states"], ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `compute_device`

Occurrences: 4

Context: ...0      if isinstance(gate_logits, tuple):         compute_device = gate_logits[0].device         concatenated_gate...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `concatenated_gate_logits`

Occurrences: 3

Context: ...   compute_device = gate_logits[0].device         concatenated_gate_logits = torch.cat([layer_gate.to(compute_device) for la...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `configuration_granitemoeshared`

Occurrences: 1

Context: ...import can_return_tuple, check_model_inputs from .configuration_granitemoeshared import GraniteMoeSharedConfig   class GraniteFlas...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...nel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `cu_seq_lens_k`

Occurrences: 2

Context: ...mulative sequence length for query state.         cu_seq_lens_k (`torch.LongTensor`)             Gets cumulative ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `cu_seq_lens_q`

Occurrences: 2

Context: ...h.compile` graph breaks.      Attributes:         cu_seq_lens_q (`torch.LongTensor`)             Gets cumulative ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model(             input_...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...         )         # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model(         ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...ary_emb(hidden_states, position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `emb_size`

Occurrences: 2

Context: ... forward(self, layer_input):         bsz, length, emb_size = layer_input.size()         layer_input = layer_...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `embedding_multiplier`

Occurrences: 3

Context: ... self.gradient_checkpointing = False         self.embedding_multiplier = config.embedding_multiplier          # Initiali...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `expert_attention_mask`

Occurrences: 3

Context: ...s as 0 with the same shape of expert_mask         expert_attention_mask = (             attention_mask[None, :, :, None, ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `expert_inputs`

Occurrences: 2

Context: ...xpert_size, _ = self.router(layer_input)          expert_inputs = layer_input[batch_index]         hidden_states ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `expert_mask`

Occurrences: 4

Context: ...= torch.topk(routing_weights, top_k, dim=-1)      expert_mask = torch.nn.functional.one_hot(selected_experts, n...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `expert_outputs`

Occurrences: 6

Context: ...den_states[0]) * chunked_hidden_states[1]         expert_outputs = self.output_linear(hidden_states, expert_size) ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `expert_size`

Occurrences: 10

Context: ...size = output_size      def forward(self, inputs, expert_size):         """         Forward pass of the Granite...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `forward`

Occurrences: 11

Context: ...idden_size, self.input_size, bias=False)      def forward(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...          >>> model = GraniteMoeSharedForCausalLM.from_pretrained("ibm/PowerMoE-3b")         >>> tokenizer = AutoTo...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `functional`

Occurrences: 5

Context: ...t torch from torch import nn from torch.nn import functional as F  from ... import initialization as init from...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `fused_moe`

Occurrences: 2

Context: ...project/vllm/blob/main/vllm/model_executor/layers/fused_moe/fused_moe.py)         used in vllm.          Args...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `gate_logits`

Occurrences: 7

Context: ...es,         )   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch.Tensor], None], ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...SharedRotaryEmbedding(config=config)         self.gradient_checkpointing = False         self.embedding_multiplier = confi...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `head_dim`

Occurrences: 16

Context: ...osition_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the shape [ba...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...iate_size         self.activation = ACT2FN[config.hidden_act]         self.input_linear = nn.Linear(self.input...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `hidden_size`

Occurrences: 23

Context: ...er().__init__()          self.input_size = config.hidden_size         self.hidden_size = config.shared_intermed...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `hidden_states`

Occurrences: 66

Context: ...lf.input_size, bias=False)      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `index_add`

Occurrences: 1

Context: ...pert_outputs.device)         layer_output = zeros.index_add(0, batch_index, expert_outputs)         layer_out...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `index_sorted_experts`

Occurrences: 4

Context: ...ices.flatten()  # [num_tokens * top_k]         _, index_sorted_experts = top_k_experts.sort(0)  # [num_tokens * top_k]  ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `initialization`

Occurrences: 2

Context: ... torch.nn import functional as F  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)   class GraniteMoeSharedRotaryEmbedding(nn.Modul...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...IDING             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...(config=config, layer_idx=layer_idx)         self.input_layernorm = GraniteMoeSharedRMSNorm(config.hidden_size, eps...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `input_linear`

Occurrences: 4

Context: ...tivation = ACT2FN[config.hidden_act]         self.input_linear = nn.Linear(self.input_size, self.hidden_size * 2...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `input_list`

Occurrences: 2

Context: ...       Tensor: Output tensor.         """         input_list = inputs.split(expert_size, dim=0)         output...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...  ) -> tuple[torch.Tensor, torch.Tensor]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `input_size`

Occurrences: 21

Context: ...Config):         super().__init__()          self.input_size = config.hidden_size         self.hidden_size = c...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `inputs_embeds`

Occurrences: 14

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...fig.hidden_size         self.hidden_size = config.intermediate_size         self.activation = ACT2FN[config.hidden_ac...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...s GraniteMoeSharedRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...n_dropout = config.attention_dropout         self.is_causal = True          self.q_proj = nn.Linear(         ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.k_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `key_states`

Occurrences: 9

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...stral is the output type, we need MoE             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `layer_gate`

Occurrences: 2

Context: ...ice         concatenated_gate_logits = torch.cat([layer_gate.to(compute_device) for layer_gate in gate_logits]...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `layer_idx`

Occurrences: 9

Context: ...ef __init__(self, config: GraniteMoeSharedConfig, layer_idx: int):         super().__init__()         self.co...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `layer_input`

Occurrences: 6

Context: ...experts_per_tok,         )      def forward(self, layer_input):         bsz, length, emb_size = layer_input.siz...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...puts.dtype, device=expert_outputs.device)         layer_output = zeros.index_add(0, batch_index, expert_outputs)...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.mod...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}     _tp_pla...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `load_balancing_loss_func`

Occurrences: 2

Context: ... past_key_values=past_key_values,         )   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `logits_scaling`

Occurrences: 3

Context: ...per_tok = config.num_experts_per_tok         self.logits_scaling = config.logits_scaling          # Initialize wei...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...     # Flatten the tokens             loss = self.loss_function(                 logits,                 labels, ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `mamba_ssm`

Occurrences: 1

Context: ... for advanced Flash Attention, causal-conv1d, and mamba_ssm kernel usage.     Use cases include padding-free ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_layers...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `max_length_k`

Occurrences: 2

Context: ... Maximum sequence length for query state.         max_length_k (`int`):             Maximum sequence length for ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `max_length_q`

Occurrences: 2

Context: ...cumulative sequence length for key state.         max_length_q (`int`):             Maximum sequence length for ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `model_executor`

Occurrences: 1

Context: ...tps://github.com/vllm-project/vllm/blob/main/vllm/model_executor/layers/fused_moe/fused_moe.py)         used in vl...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputW...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...lLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `modular_granitemoeshared`

Occurrences: 2

Context: ...ted from src/transformers/models/granitemoeshared/modular_granitemoeshared.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `moe_hidden_states`

Occurrences: 3

Context: ...f.post_attention_layernorm(hidden_states)         moe_hidden_states = self.block_sparse_moe(hidden_states)          i...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...mbed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...ns": GraniteMoeSharedAttention,     }      @torch.no_grad()     def _init_weights(self, module):         su...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim)     """     batch, num_key_val...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `num_experts`

Occurrences: 29

Context: ...arallelExperts(nn.Module):     def __init__(self, num_experts: int, input_size: int, output_size: int) -> None:...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `num_experts_per_tok`

Occurrences: 4

Context: ...onfig.num_local_experts,             top_k=config.num_experts_per_tok,         )      def forward(self, layer_input):  ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = GraniteMoeSharedR...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `num_local_experts`

Occurrences: 4

Context: ...aniteMoeSharedParallelExperts(             config.num_local_experts, self.input_size, self.hidden_size * 2         ) ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `num_tokens`

Occurrences: 9

Context: ...op_k_indices = logits.topk(self.top_k, dim=1)  # [num_tokens, top_k]         top_k_gates = torch.softmax(top_k...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.o_proj = nn.Linear(             config.num_attention_hea...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `one_hot`

Occurrences: 1

Context: ...k, dim=-1)      expert_mask = torch.nn.functional.one_hot(selected_experts, num_experts)      if attention_...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `output_attentions`

Occurrences: 3

Context: ... past_key_values: Optional[Cache] = None,         output_attentions: Optional[bool] = False,         use_cache: Optio...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `output_linear`

Occurrences: 4

Context: ...e, self.hidden_size * 2, bias=False)         self.output_linear = nn.Linear(self.hidden_size, self.input_size, bi...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `output_list`

Occurrences: 3

Context: ...t_list = inputs.split(expert_size, dim=0)         output_list = []         for i in range(self.num_experts):   ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `output_router_logits`

Occurrences: 6

Context: ...abels: Optional[torch.LongTensor] = None,         output_router_logits: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `output_size`

Occurrences: 6

Context: ...__init__(self, num_experts: int, input_size: int, output_size: int) -> None:         """         Initialize the...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `overall_loss`

Occurrences: 2

Context: ...r_per_expert_attention_mask, dim=0         )      overall_loss = torch.sum(tokens_per_expert * router_prob_per_e...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `past_key_values`

Occurrences: 23

Context: ...tion_mask: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `position_ids`

Occurrences: 25

Context: ...im=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Pos...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = GraniteMoeSharedRMSNorm(config.hidden_size, eps...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs()     @auto_docstring ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...opout         self.is_causal = True          self.q_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: GraniteMoeShared...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ..._half(k) * sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `residual_multiplier`

Occurrences: 4

Context: ...se_moe = GraniteMoeSharedMoE(config)         self.residual_multiplier = config.residual_multiplier  # Only diff with mi...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `rms_norm_eps`

Occurrences: 3

Context: ...teMoeSharedRMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = GraniteM...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = GraniteMoeSharedRotaryEmbedding(config=config) ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...elf.input_size)         return layer_output   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...atch_index = index_sorted_experts.div(self.top_k, rounding_mode="trunc")  # [num_tokens * top_k]          # gathe...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 3

Context: ...size, config.vocab_size, bias=False)         self.router_aux_loss_coef = config.router_aux_loss_coef         self.num_ex...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `router_logits`

Occurrences: 3

Context: ...load_balancing_loss_func(                 outputs.router_logits,                 self.num_experts,               ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `router_per_expert_attention_mask`

Occurrences: 3

Context: ... with the same shape of tokens_per_expert         router_per_expert_attention_mask = (             attention_mask[None, :, :, None] ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `router_prob_per_expert`

Occurrences: 3

Context: ...e probability of routing to these experts         router_prob_per_expert = torch.mean(routing_weights, dim=0)     else:   ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `routing_weights`

Occurrences: 4

Context: ...vice) for layer_gate in gate_logits], dim=0)      routing_weights = torch.nn.functional.softmax(concatenated_gate_l...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `selected_experts`

Occurrences: 2

Context: ...softmax(concatenated_gate_logits, dim=-1)      _, selected_experts = torch.topk(routing_weights, top_k, dim=-1)     ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...elf.hidden_size = config.hidden_size         self.self_attn = GraniteMoeSharedAttention(config=config, layer_...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `seq_idx`

Occurrences: 2

Context: ...   Maximum sequence length for key state.         seq_idx (`torch.IntTensor):             Index of each pac...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `seq_len`

Occurrences: 6

Context: ...elf.layer(hidden_states).float()  # [batch_size x seq_len, num_experts]         top_k_logits, top_k_indices...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `sequence_length`

Occurrences: 7

Context: ...layers tensors of             shape [batch_size X sequence_length, num_experts].         num_experts:             N...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `shared_intermediate_size`

Occurrences: 2

Context: ...fig.hidden_size         self.hidden_size = config.shared_intermediate_size         self.activation = ACT2FN[config.hidden_ac...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `shared_mlp`

Occurrences: 3

Context: ...ultiplier  # Only diff with mixtral!         self.shared_mlp = None if config.shared_intermediate_size == 0 el...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...hidden_states = outputs.last_hidden_state         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...eSharedConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["GraniteMoeShared...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `tokens_per_expert`

Occurrences: 4

Context: ...rcentage of tokens routed to each experts         tokens_per_expert = torch.mean(expert_mask.float(), dim=0)         ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `top_k`

Occurrences: 20

Context: ...__init__(self, input_size: int, num_experts: int, top_k: int):         """         Initialize the top-k g...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `top_k_experts`

Occurrences: 2

Context: ...put tokens according to expert assignment         top_k_experts = top_k_indices.flatten()  # [num_tokens * top_k]...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `top_k_gates`

Occurrences: 7

Context: ...self.top_k, dim=1)  # [num_tokens, top_k]         top_k_gates = torch.softmax(top_k_logits, dim=1).type_as(hidd...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `top_k_indices`

Occurrences: 3

Context: ...ize x seq_len, num_experts]         top_k_logits, top_k_indices = logits.topk(self.top_k, dim=1)  # [num_tokens, ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `top_k_logits`

Occurrences: 2

Context: ...()  # [batch_size x seq_len, num_experts]         top_k_logits, top_k_indices = logits.topk(self.top_k, dim=1)  ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `torch`

Occurrences: 99

Context: ... typing import Optional, TypedDict, Union  import torch from torch import nn from torch.nn import functio...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ...ct, Union  import torch from torch import nn from torch.nn import functional as F  from ... import initializ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...   This file was automatically generated from src/transformers/models/granitemoeshared/modular_granitemoeshared....

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `type_as`

Occurrences: 1

Context: ... top_k_gates = torch.softmax(top_k_logits, dim=1).type_as(hidden_states)  # [num_tokens, top_k]          # ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. from collections.abc import Callable from typing import Optional, TypedDict, Union  import torch f...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `use_cache`

Occurrences: 7

Context: ...utput_attentions: Optional[bool] = False,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...mport GenerationMixin from ...integrations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.v_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_granitemoeshared.py_docs.md)

