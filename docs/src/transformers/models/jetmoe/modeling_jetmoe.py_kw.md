# Keywords: modeling_jetmoe.py

**File**: `src/transformers/models/jetmoe/modeling_jetmoe.py`
**Keywords extracted**: 219

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_jetmoe.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `Cache`

Occurrences: 5

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_jetmoe.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...s under the License.  from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `DataDependentOutputException`

Occurrences: 1

Context: ...with a fake tensor exception at`)         # (and `DataDependentOutputException`)         expert_size = expert_size.tolist()     ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_jetmoe.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None...

[View in documentation](modeling_jetmoe.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_jetmoe.py_docs.md)

### `GenericForSequenceClassification`

Occurrences: 2

Context: ...create_causal_mask from ...modeling_layers import GenericForSequenceClassification, GradientCheckpointingLayer from ...modeling_outp...

[View in documentation](modeling_jetmoe.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...g_layers import GenericForSequenceClassification, GradientCheckpointingLayer from ...modeling_outputs import MoeCausalLMOutput...

[View in documentation](modeling_jetmoe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 JetMoe AI and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_jetmoe.py_docs.md)

### `JetMoe`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2024 JetMoe AI and the HuggingFace Inc. team. All rights rese...

[View in documentation](modeling_jetmoe.py_docs.md)

### `JetMoeAttention`

Occurrences: 4

Context: ...s()      return attn_output, attn_weights   class JetMoeAttention(nn.Module):     """     Multi-headed attention fr...

[View in documentation](modeling_jetmoe.py_docs.md)

### `JetMoeConfig`

Occurrences: 9

Context: ...ck_model_inputs from .configuration_jetmoe import JetMoeConfig   logger = logging.get_logger(__name__)   @use_ke...

[View in documentation](modeling_jetmoe.py_docs.md)

### `JetMoeDecoderLayer`

Occurrences: 4

Context: ... attn_output, attn_weights, router_logits   class JetMoeDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_jetmoe.py_docs.md)

### `JetMoeForCausalLM`

Occurrences: 2

Context: ...0))     return overall_loss * num_experts   class JetMoeForCausalLM(JetMoePreTrainedModel, GenerationMixin):     _tie...

[View in documentation](modeling_jetmoe.py_docs.md)

### `JetMoeForSequenceClassification`

Occurrences: 2

Context: ...r_logits=outputs.router_logits,         )   class JetMoeForSequenceClassification(GenericForSequenceClassification, JetMoePreTraine...

[View in documentation](modeling_jetmoe.py_docs.md)

### `JetMoeMoA`

Occurrences: 3

Context: ...t + self.bias         return layer_output   class JetMoeMoA(nn.Module):     """     A Sparsely gated mixture ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `JetMoeMoE`

Occurrences: 3

Context: ...h_index, batch_gates, expert_size, logits   class JetMoeMoE(nn.Module):     """     A Sparsely gated mixture ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `JetMoeModel`

Occurrences: 3

Context: ... init.zeros_(module.bias)   @auto_docstring class JetMoeModel(JetMoePreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_jetmoe.py_docs.md)

### `JetMoeParallelExperts`

Occurrences: 8

Context: ....to(dtype=x.dtype), sin.to(dtype=x.dtype)   class JetMoeParallelExperts(nn.Module):     def __init__(self, num_experts: i...

[View in documentation](modeling_jetmoe.py_docs.md)

### `JetMoePreTrainedModel`

Occurrences: 5

Context: ...     return hidden_states   @auto_docstring class JetMoePreTrainedModel(PreTrainedModel):     config: JetMoeConfig     ba...

[View in documentation](modeling_jetmoe.py_docs.md)

### `JetMoeRMSNorm`

Occurrences: 5

Context: ...)   @use_kernel_forward_from_hub("RMSNorm") class JetMoeRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_jetmoe.py_docs.md)

### `JetMoeRotaryEmbedding`

Occurrences: 2

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class JetMoeRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_jetmoe.py_docs.md)

### `JetMoeTopKGating`

Occurrences: 3

Context: ...utput_list, dim=0)         return results   class JetMoeTopKGating(nn.Module):     def __init__(self, input_size: in...

[View in documentation](modeling_jetmoe.py_docs.md)

### `LongTensor`

Occurrences: 11

Context: ...None,         position_embeddings: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache]...

[View in documentation](modeling_jetmoe.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..._size, self.padding_idx)         self.layers = nn.ModuleList(             [JetMoeDecoderLayer(config, layer_id...

[View in documentation](modeling_jetmoe.py_docs.md)

### `MoeCausalLMOutputWithPast`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_uti...

[View in documentation](modeling_jetmoe.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 4

Context: ...odeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNC...

[View in documentation](modeling_jetmoe.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...    def forward(self, layer_input):         raise NotImplementedError("This module doesn't support call and forward.") ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `Optional`

Occurrences: 37

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_jetmoe.py_docs.md)

### `OutputRecorder`

Occurrences: 3

Context: ...eturn_tuple, logging from ...utils.generic import OutputRecorder, check_model_inputs from .configuration_jetmoe im...

[View in documentation](modeling_jetmoe.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_jetmoe.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_jetmoe.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modeling_jetmoe.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_jetmoe.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_jetmoe.py_docs.md)

### `__init__`

Occurrences: 20

Context: ...RMSNorm") class JetMoeRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """        ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...on, index=1),     }      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights....

[View in documentation](modeling_jetmoe.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...iate_size         self.activation = ACT2FN[config.activation_function]         self.bias = torch.nn.Parameter(torch.emp...

[View in documentation](modeling_jetmoe.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_jetmoe.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...f.top_k = config.num_experts_per_tok         self.attention_dropout = config.attention_dropout         self.kv_projec...

[View in documentation](modeling_jetmoe.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_jetmoe.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_jetmoe.py_docs.md)

### `attention_mask`

Occurrences: 23

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_jetmoe.py_docs.md)

### `attn_output`

Occurrences: 12

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_jetmoe.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_jetmoe.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `aux_loss`

Occurrences: 5

Context: ...                 **kwargs,             )          aux_loss = None         if output_router_logits:          ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `aux_loss_coef`

Occurrences: 3

Context: ... self.vocab_size = config.vocab_size         self.aux_loss_coef = config.aux_loss_coef         self.lm_head = nn....

[View in documentation](modeling_jetmoe.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...el(PreTrainedModel):     config: JetMoeConfig     base_model_prefix = "transformer"     supports_gradient_checkpointi...

[View in documentation](modeling_jetmoe.py_docs.md)

### `batch_gates`

Occurrences: 8

Context: ...k_gates.flatten()  # [num_tokens * top_k]         batch_gates = top_k_gates[index_sorted_experts]  # [num_token...

[View in documentation](modeling_jetmoe.py_docs.md)

### `batch_index`

Occurrences: 10

Context: ...k_experts.sort(0)  # [num_tokens * top_k]         batch_index = index_sorted_experts.div(self.top_k, rounding_m...

[View in documentation](modeling_jetmoe.py_docs.md)

### `batch_size`

Occurrences: 10

Context: ...   logits = self.layer(hidden_states).float()  # [batch_size x seq_len, num_experts]         top_k_logits, top...

[View in documentation](modeling_jetmoe.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_jetmoe.py_docs.md)

### `cache_position`

Occurrences: 18

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_jetmoe.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_jetmoe.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic import OutputRecor...

[View in documentation](modeling_jetmoe.py_docs.md)

### `causal_mask`

Occurrences: 4

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_jetmoe.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ging from ...utils.generic import OutputRecorder, check_model_inputs from .configuration_jetmoe import JetMoeConfig   ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `chunked_hidden_states`

Occurrences: 3

Context: ....input_linear(expert_inputs, expert_size)         chunked_hidden_states = hidden_states.chunk(2, dim=-1)         hidden_s...

[View in documentation](modeling_jetmoe.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_jetmoe.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `compute_device`

Occurrences: 4

Context: ...0      if isinstance(gate_logits, tuple):         compute_device = gate_logits[0].device         concatenated_gate...

[View in documentation](modeling_jetmoe.py_docs.md)

### `concatenated_gate_logits`

Occurrences: 3

Context: ...   compute_device = gate_logits[0].device         concatenated_gate_logits = torch.cat([layer_gate.to(compute_device) for la...

[View in documentation](modeling_jetmoe.py_docs.md)

### `configuration_jetmoe`

Occurrences: 1

Context: ...c import OutputRecorder, check_model_inputs from .configuration_jetmoe import JetMoeConfig   logger = logging.get_logger...

[View in documentation](modeling_jetmoe.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...nel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_layers import GenericForSequence...

[View in documentation](modeling_jetmoe.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...ary_emb(hidden_states, position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_jetmoe.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_jetmoe.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `emb_size`

Occurrences: 7

Context: ...  Router logits.         """         bsz, length, emb_size = layer_input.size()         layer_input = layer_...

[View in documentation](modeling_jetmoe.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_jetmoe.py_docs.md)

### `expert_attention_mask`

Occurrences: 3

Context: ...s as 0 with the same shape of expert_mask         expert_attention_mask = (             attention_mask[None, :, :, None, ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `expert_inputs`

Occurrences: 6

Context: ...router_logits = self.router(layer_input)          expert_inputs = layer_input[batch_index]         hidden_states ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `expert_mask`

Occurrences: 4

Context: ...= torch.topk(routing_weights, top_k, dim=-1)      expert_mask = torch.nn.functional.one_hot(selected_experts, n...

[View in documentation](modeling_jetmoe.py_docs.md)

### `expert_outputs`

Occurrences: 16

Context: ...den_states[0]) * chunked_hidden_states[1]         expert_outputs = self.output_linear(hidden_states, expert_size) ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `expert_size`

Occurrences: 15

Context: ...size = output_size      def forward(self, inputs, expert_size):         """         Forward pass of the JetMoeP...

[View in documentation](modeling_jetmoe.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_jetmoe.py_docs.md)

### `forward`

Occurrences: 13

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidde...

[View in documentation](modeling_jetmoe.py_docs.md)

### `functional`

Occurrences: 5

Context: ...t torch from torch import nn from torch.nn import functional as F  from ... import initialization as init from...

[View in documentation](modeling_jetmoe.py_docs.md)

### `fused_moe`

Occurrences: 2

Context: ...project/vllm/blob/main/vllm/model_executor/layers/fused_moe/fused_moe.py)         used in vllm.          Args...

[View in documentation](modeling_jetmoe.py_docs.md)

### `gate_logits`

Occurrences: 7

Context: ...es,         )   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch.Tensor], None], ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ion_jetmoe import JetMoeConfig   logger = logging.get_logger(__name__)   @use_kernel_forward_from_hub("RMSNorm...

[View in documentation](modeling_jetmoe.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...JetMoeRotaryEmbedding(config=config)         self.gradient_checkpointing = False         self._attn_implementation = confi...

[View in documentation](modeling_jetmoe.py_docs.md)

### `head_dim`

Occurrences: 12

Context: ...ters["rope_theta"]         dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_atten...

[View in documentation](modeling_jetmoe.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_jetmoe.py_docs.md)

### `hidden_size`

Occurrences: 26

Context: ... JetMoeRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """         JetMoeRMSNorm is ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `hidden_states`

Occurrences: 54

Context: ...elf.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype      ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `index_add`

Occurrences: 3

Context: ...pert_outputs.device)         layer_output = zeros.index_add(0, batch_index, expert_outputs)         layer_out...

[View in documentation](modeling_jetmoe.py_docs.md)

### `index_sorted_experts`

Occurrences: 9

Context: ...ices.flatten()  # [num_tokens * top_k]         _, index_sorted_experts = top_k_experts.sort(0)  # [num_tokens * top_k]  ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `initialization`

Occurrences: 2

Context: ... torch.nn import functional as F  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_jetmoe.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)         elif isinstance(module, JetMoeMoA | JetM...

[View in documentation](modeling_jetmoe.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_jetmoe.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_jetmoe.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_jetmoe.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...        self.mlp = JetMoeMoE(config)         self.input_layernorm = JetMoeRMSNorm(config.hidden_size)         self....

[View in documentation](modeling_jetmoe.py_docs.md)

### `input_linear`

Occurrences: 4

Context: ...ameter(torch.empty(self.input_size))         self.input_linear = JetMoeParallelExperts(config.num_local_experts,...

[View in documentation](modeling_jetmoe.py_docs.md)

### `input_list`

Occurrences: 2

Context: ...       Tensor: Output tensor.         """         input_list = inputs.split(expert_size, dim=0)         output...

[View in documentation](modeling_jetmoe.py_docs.md)

### `input_shape`

Occurrences: 4

Context: ....Tensor], Optional[tuple[torch.Tensor]]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_jetmoe.py_docs.md)

### `input_size`

Occurrences: 27

Context: ...Module):     def __init__(self, num_experts: int, input_size: int, output_size: int) -> None:         """     ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `inputs_embeds`

Occurrences: 12

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_jetmoe.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...fig.hidden_size         self.hidden_size = config.intermediate_size         self.activation = ACT2FN[config.activatio...

[View in documentation](modeling_jetmoe.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...n}"   class JetMoeRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_jetmoe.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_jetmoe.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...g         self.layer_idx = layer_idx         self.is_causal = True         if layer_idx is None:             ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_jetmoe.py_docs.md)

### `key_states`

Occurrences: 13

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `kv_channels`

Occurrences: 3

Context: ...fig.hidden_size         self.hidden_size = config.kv_channels * config.num_key_value_heads         self.top_k =...

[View in documentation](modeling_jetmoe.py_docs.md)

### `kv_proj`

Occurrences: 2

Context: ...   self.experts = JetMoeMoA(config)          self.kv_proj = torch.nn.Linear(config.hidden_size, self.kv_pro...

[View in documentation](modeling_jetmoe.py_docs.md)

### `kv_projection_size`

Occurrences: 2

Context: ...n_dropout = config.attention_dropout         self.kv_projection_size = config.kv_channels * config.num_key_value_heads...

[View in documentation](modeling_jetmoe.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...stral is the output type, we need MoE             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_jetmoe.py_docs.md)

### `layer_gate`

Occurrences: 2

Context: ...ice         concatenated_gate_logits = torch.cat([layer_gate.to(compute_device) for layer_gate in gate_logits]...

[View in documentation](modeling_jetmoe.py_docs.md)

### `layer_idx`

Occurrences: 12

Context: ..."""      def __init__(self, config: JetMoeConfig, layer_idx: Optional[int] = None):         """         Initi...

[View in documentation](modeling_jetmoe.py_docs.md)

### `layer_input`

Occurrences: 19

Context: ...experts_per_tok,         )      def forward(self, layer_input):         """         Forward pass of the mixture...

[View in documentation](modeling_jetmoe.py_docs.md)

### `layer_name`

Occurrences: 1

Context: ...       "router_logits": OutputRecorder(nn.Linear, layer_name="gate", index=1),         "hidden_states": JetMoe...

[View in documentation](modeling_jetmoe.py_docs.md)

### `layer_output`

Occurrences: 16

Context: ...puts.dtype, device=expert_outputs.device)         layer_output = zeros.index_add(0, batch_index, expert_outputs)...

[View in documentation](modeling_jetmoe.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}      def __...

[View in documentation](modeling_jetmoe.py_docs.md)

### `load_balancing_loss_func`

Occurrences: 2

Context: ... past_key_values=past_key_values,         )   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch...

[View in documentation](modeling_jetmoe.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         output_rou...

[View in documentation](modeling_jetmoe.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits,                 labels, ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_layers...

[View in documentation](modeling_jetmoe.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_jetmoe.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_jetmoe.py_docs.md)

### `model_executor`

Occurrences: 1

Context: ...tps://github.com/vllm-project/vllm/blob/main/vllm/model_executor/layers/fused_moe/fused_moe.py)         used in vl...

[View in documentation](modeling_jetmoe.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_layers import GenericForSequenceClassification, Gradient...

[View in documentation](modeling_jetmoe.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...lassification, GradientCheckpointingLayer from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputW...

[View in documentation](modeling_jetmoe.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...lLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_jetmoe.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_jetmoe.py_docs.md)

### `modular_jetmoe`

Occurrences: 2

Context: ...lly generated from src/transformers/models/jetmoe/modular_jetmoe.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_jetmoe.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...mbed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_jetmoe.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_jetmoe.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this...

[View in documentation](modeling_jetmoe.py_docs.md)

### `num_experts`

Occurrences: 33

Context: ...arallelExperts(nn.Module):     def __init__(self, num_experts: int, input_size: int, output_size: int) -> None:...

[View in documentation](modeling_jetmoe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 4

Context: ...onfig.num_local_experts,             top_k=config.num_experts_per_tok,         )      def forward(self, layer_input):  ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...e_heads = config.num_key_value_heads         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_jetmoe.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = JetMoeRMSNorm(con...

[View in documentation](modeling_jetmoe.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_jetmoe.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...   self.hidden_size = config.kv_channels * config.num_key_value_heads         self.top_k = config.num_experts_per_tok  ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `num_local_experts`

Occurrences: 4

Context: ... self.input_linear = JetMoeParallelExperts(config.num_local_experts, self.input_size, self.hidden_size * 2)         s...

[View in documentation](modeling_jetmoe.py_docs.md)

### `num_tokens`

Occurrences: 9

Context: ...op_k_indices = logits.topk(self.top_k, dim=1)  # [num_tokens, top_k]         top_k_gates = torch.softmax(top_k...

[View in documentation](modeling_jetmoe.py_docs.md)

### `one_hot`

Occurrences: 1

Context: ...k, dim=-1)      expert_mask = torch.nn.functional.one_hot(selected_experts, num_experts)      if attention_...

[View in documentation](modeling_jetmoe.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_jetmoe.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_jetmoe.py_docs.md)

### `other`

Occurrences: 1

Context: ...implementation]          # This is different from other models where we repeat k/v heads         # instea...

[View in documentation](modeling_jetmoe.py_docs.md)

### `output_linear`

Occurrences: 4

Context: ...lf.input_size, self.hidden_size * 2)         self.output_linear = JetMoeParallelExperts(config.num_local_experts,...

[View in documentation](modeling_jetmoe.py_docs.md)

### `output_list`

Occurrences: 3

Context: ...t_list = inputs.split(expert_size, dim=0)         output_list = []         for i in range(self.num_experts):   ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `output_router_logits`

Occurrences: 2

Context: ...ts_to_keep: Union[int, torch.Tensor] = 0,         output_router_logits: Optional[bool] = False,         **kwargs,     ) ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `output_size`

Occurrences: 6

Context: ...__init__(self, num_experts: int, input_size: int, output_size: int) -> None:         """         Initialize the...

[View in documentation](modeling_jetmoe.py_docs.md)

### `overall_loss`

Occurrences: 2

Context: ...r_per_expert_attention_mask, dim=0         )      overall_loss = torch.sum(tokens_per_expert * router_prob_per_e...

[View in documentation](modeling_jetmoe.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_jetmoe.py_docs.md)

### `past_key_values`

Occurrences: 23

Context: ...dings: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_jetmoe.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_embeddings: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_jetmoe.py_docs.md)

### `position_ids`

Occurrences: 25

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_jetmoe.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_jetmoe.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ... = JetMoeRMSNorm(config.hidden_size)         self.post_attention_layernorm = JetMoeRMSNorm(config.hidden_size)         self....

[View in documentation](modeling_jetmoe.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs()     @auto_docstring ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_jetmoe.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states, router_logits, topo_info = self.experts.map(hidd...

[View in documentation](modeling_jetmoe.py_docs.md)

### `reduce`

Occurrences: 2

Context: ...n layer_output, router_logits, topo_info      def reduce(self, layer_input, topo_info):         """       ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: JetMoeConfig, de...

[View in documentation](modeling_jetmoe.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_jetmoe.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ..._half(k) * sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_jetmoe.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...rm = JetMoeRMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.rotary_emb = JetMoeRotaryEmbedding(...

[View in documentation](modeling_jetmoe.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_jetmoe.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_jetmoe.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = JetMoeRotaryEmbedding(config=config)         se...

[View in documentation](modeling_jetmoe.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ... module doesn't support call and forward.")   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_jetmoe.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...atch_index = index_sorted_experts.div(self.top_k, rounding_mode="trunc")  # [num_tokens * top_k]          # gathe...

[View in documentation](modeling_jetmoe.py_docs.md)

### `router_logits`

Occurrences: 9

Context: ...        _, batch_index, batch_gates, expert_size, router_logits = self.router(layer_input)          expert_inputs...

[View in documentation](modeling_jetmoe.py_docs.md)

### `router_per_expert_attention_mask`

Occurrences: 3

Context: ... with the same shape of tokens_per_expert         router_per_expert_attention_mask = (             attention_mask[None, :, :, None] ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `router_prob_per_expert`

Occurrences: 3

Context: ...e probability of routing to these experts         router_prob_per_expert = torch.mean(routing_weights, dim=0)     else:   ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `routing_weights`

Occurrences: 4

Context: ...vice) for layer_gate in gate_logits], dim=0)      routing_weights = torch.nn.functional.softmax(concatenated_gate_l...

[View in documentation](modeling_jetmoe.py_docs.md)

### `selected_experts`

Occurrences: 2

Context: ...softmax(concatenated_gate_logits, dim=-1)      _, selected_experts = torch.topk(routing_weights, top_k, dim=-1)     ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `self_attention`

Occurrences: 2

Context: ... = JetMoeRMSNorm(config.hidden_size)         self.self_attention = JetMoeAttention(config, layer_idx)      def for...

[View in documentation](modeling_jetmoe.py_docs.md)

### `seq_len`

Occurrences: 6

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modeling_jetmoe.py_docs.md)

### `sequence_length`

Occurrences: 6

Context: ...layers tensors of             shape [batch_size X sequence_length, num_experts].         num_experts:             N...

[View in documentation](modeling_jetmoe.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_jetmoe.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...eConfig     base_model_prefix = "transformer"     supports_gradient_checkpointing = False     _no_split_modules = ["JetMoeDecoderLa...

[View in documentation](modeling_jetmoe.py_docs.md)

### `tie_word_embeddings`

Occurrences: 2

Context: ...size, config.vocab_size, bias=False)         self.tie_word_embeddings = config.tie_word_embeddings          # Initializ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `tokens_per_expert`

Occurrences: 4

Context: ...rcentage of tokens routed to each experts         tokens_per_expert = torch.mean(expert_mask.float(), dim=0)         ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `top_k`

Occurrences: 34

Context: ...__init__(self, input_size: int, num_experts: int, top_k: int):         """         Initialize the top-k g...

[View in documentation](modeling_jetmoe.py_docs.md)

### `top_k_experts`

Occurrences: 2

Context: ...put tokens according to expert assignment         top_k_experts = top_k_indices.flatten()  # [num_tokens * top_k]...

[View in documentation](modeling_jetmoe.py_docs.md)

### `top_k_gates`

Occurrences: 7

Context: ...self.top_k, dim=1)  # [num_tokens, top_k]         top_k_gates = torch.softmax(top_k_logits, dim=1).type_as(hidd...

[View in documentation](modeling_jetmoe.py_docs.md)

### `top_k_indices`

Occurrences: 3

Context: ...ize x seq_len, num_experts]         top_k_logits, top_k_indices = logits.topk(self.top_k, dim=1)  # [num_tokens, ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `top_k_logits`

Occurrences: 2

Context: ...()  # [batch_size x seq_len, num_experts]         top_k_logits, top_k_indices = logits.topk(self.top_k, dim=1)  ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `topo_info`

Occurrences: 6

Context: ... router_logits = self.router(layer_input)         topo_info = (index_sorted_experts, batch_index, batch_gates...

[View in documentation](modeling_jetmoe.py_docs.md)

### `torch`

Occurrences: 94

Context: ...llable from typing import Optional, Union  import torch from torch import nn from torch.nn import functio...

[View in documentation](modeling_jetmoe.py_docs.md)

### `torch.nn`

Occurrences: 6

Context: ...al, Union  import torch from torch import nn from torch.nn import functional as F  from ... import initializ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `type_as`

Occurrences: 1

Context: ... top_k_gates = torch.softmax(top_k_logits, dim=1).type_as(hidden_states)  # [num_tokens, top_k]          # ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense.  from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_jetmoe.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_jetmoe.py_docs.md)

### `use_cache`

Occurrences: 10

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...mport GenerationMixin from ...integrations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_jetmoe.py_docs.md)

### `value_states`

Occurrences: 10

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_jetmoe.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...         if layer_idx is None:             logger.warning_once(                 f"Instantiating {self.__class__....

[View in documentation](modeling_jetmoe.py_docs.md)

