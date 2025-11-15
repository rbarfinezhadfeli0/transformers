# Keywords: modular_jetmoe.py

**File**: `src/transformers/models/jetmoe/modular_jetmoe.py`
**Keywords extracted**: 180

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modular_jetmoe.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modular_jetmoe.py_docs.md)

### `Cache`

Occurrences: 5

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modular_jetmoe.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...rch JetMoe model."""  from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modular_jetmoe.py_docs.md)

### `DataDependentOutputException`

Occurrences: 1

Context: ...with a fake tensor exception at`)         # (and `DataDependentOutputException`)         expert_size = expert_size.tolist()     ...

[View in documentation](modular_jetmoe.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modular_jetmoe.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None...

[View in documentation](modular_jetmoe.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...masking_utils import create_causal_mask f...

[View in documentation](modular_jetmoe.py_docs.md)

### `GenericForSequenceClassification`

Occurrences: 2

Context: ..._causal_mask from ...modeling_layers import (     GenericForSequenceClassification, ) from ...modeling_outputs import MoeCausalLMOut...

[View in documentation](modular_jetmoe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 JetMoe AI and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_jetmoe.py_docs.md)

### `JetMoe`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2024 JetMoe AI and the HuggingFace Inc. team. All rights rese...

[View in documentation](modular_jetmoe.py_docs.md)

### `JetMoeAttention`

Occurrences: 4

Context: ...odule doesn't support call and forward.")   class JetMoeAttention(nn.Module):     """     Multi-headed attention fr...

[View in documentation](modular_jetmoe.py_docs.md)

### `JetMoeConfig`

Occurrences: 7

Context: ...ng_loss_func, ) from .configuration_jetmoe import JetMoeConfig   logger = logging.get_logger(__name__)   class J...

[View in documentation](modular_jetmoe.py_docs.md)

### `JetMoeDecoderLayer`

Occurrences: 4

Context: ... attn_output, attn_weights, router_logits   class JetMoeDecoderLayer(LlamaDecoderLayer):     def __init__(self, config...

[View in documentation](modular_jetmoe.py_docs.md)

### `JetMoeForCausalLM`

Occurrences: 2

Context: ...ast_key_values=past_key_values,         )   class JetMoeForCausalLM(JetMoePreTrainedModel, GenerationMixin):     _tie...

[View in documentation](modular_jetmoe.py_docs.md)

### `JetMoeForSequenceClassification`

Occurrences: 2

Context: ...r_logits=outputs.router_logits,         )   class JetMoeForSequenceClassification(GenericForSequenceClassification, JetMoePreTraine...

[View in documentation](modular_jetmoe.py_docs.md)

### `JetMoeMoA`

Occurrences: 3

Context: ...t + self.bias         return layer_output   class JetMoeMoA(nn.Module):     """     A Sparsely gated mixture ...

[View in documentation](modular_jetmoe.py_docs.md)

### `JetMoeMoE`

Occurrences: 3

Context: ...h_index, batch_gates, expert_size, logits   class JetMoeMoE(nn.Module):     """     A Sparsely gated mixture ...

[View in documentation](modular_jetmoe.py_docs.md)

### `JetMoeModel`

Occurrences: 3

Context: ... init.zeros_(module.bias)   @auto_docstring class JetMoeModel(MixtralModel):     def __init__(self, config: Jet...

[View in documentation](modular_jetmoe.py_docs.md)

### `JetMoeParallelExperts`

Occurrences: 8

Context: ...bedding(MixtralRotaryEmbedding):     pass   class JetMoeParallelExperts(nn.Module):     def __init__(self, num_experts: i...

[View in documentation](modular_jetmoe.py_docs.md)

### `JetMoePreTrainedModel`

Occurrences: 4

Context: ...     return hidden_states   @auto_docstring class JetMoePreTrainedModel(MixtralPreTrainedModel):     _can_record_outputs ...

[View in documentation](modular_jetmoe.py_docs.md)

### `JetMoeRMSNorm`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class JetMoeRMSNorm(MixtralRMSNorm):     pass   class JetMoeRotaryEmb...

[View in documentation](modular_jetmoe.py_docs.md)

### `JetMoeRotaryEmbedding`

Occurrences: 1

Context: ...s JetMoeRMSNorm(MixtralRMSNorm):     pass   class JetMoeRotaryEmbedding(MixtralRotaryEmbedding):     pass   class JetMoeP...

[View in documentation](modular_jetmoe.py_docs.md)

### `JetMoeTopKGating`

Occurrences: 3

Context: ...utput_list, dim=0)         return results   class JetMoeTopKGating(nn.Module):     def __init__(self, input_size: in...

[View in documentation](modular_jetmoe.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 2

Context: ...k_model_inputs from ..llama.modeling_llama import LlamaDecoderLayer from ..mixtral.modeling_mixtral import (     Mixt...

[View in documentation](modular_jetmoe.py_docs.md)

### `LongTensor`

Occurrences: 11

Context: ...None,         position_embeddings: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache]...

[View in documentation](modular_jetmoe.py_docs.md)

### `MixtralModel`

Occurrences: 2

Context: ...ayer from ..mixtral.modeling_mixtral import (     MixtralModel,     MixtralPreTrainedModel,     MixtralRMSNorm, ...

[View in documentation](modular_jetmoe.py_docs.md)

### `MixtralPreTrainedModel`

Occurrences: 2

Context: ...l.modeling_mixtral import (     MixtralModel,     MixtralPreTrainedModel,     MixtralRMSNorm,     MixtralRotaryEmbedding, ...

[View in documentation](modular_jetmoe.py_docs.md)

### `MixtralRotaryEmbedding`

Occurrences: 2

Context: ...  MixtralPreTrainedModel,     MixtralRMSNorm,     MixtralRotaryEmbedding,     apply_rotary_pos_emb,     eager_attention_fo...

[View in documentation](modular_jetmoe.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..._size, self.padding_idx)         self.layers = nn.ModuleList(             [JetMoeDecoderLayer(config, layer_id...

[View in documentation](modular_jetmoe.py_docs.md)

### `MoeCausalLMOutputWithPast`

Occurrences: 3

Context: ...Classification, ) from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_utils im...

[View in documentation](modular_jetmoe.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 4

Context: ...odeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_jetmoe.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...    def forward(self, layer_input):         raise NotImplementedError("This module doesn't support call and forward.") ...

[View in documentation](modular_jetmoe.py_docs.md)

### `Optional`

Occurrences: 31

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch import torch.utils.checkpoin...

[View in documentation](modular_jetmoe.py_docs.md)

### `OutputRecorder`

Occurrences: 3

Context: ...eturn_tuple, logging from ...utils.generic import OutputRecorder, check_model_inputs from ..llama.modeling_llama i...

[View in documentation](modular_jetmoe.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_jetmoe.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch JetMoe model."""  from collections.abc import Cal...

[View in documentation](modular_jetmoe.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modular_jetmoe.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_jetmoe.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_jetmoe.py_docs.md)

### `__init__`

Occurrences: 16

Context: ...  class JetMoeParallelExperts(nn.Module):     def __init__(self, num_experts: int, input_size: int, output_s...

[View in documentation](modular_jetmoe.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...upports_sdpa = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights....

[View in documentation](modular_jetmoe.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...iate_size         self.activation = ACT2FN[config.activation_function]         self.bias = torch.nn.Parameter(torch.emp...

[View in documentation](modular_jetmoe.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...  MixtralRMSNorm,     MixtralRotaryEmbedding,     apply_rotary_pos_emb,     eager_attention_forward,     load_balancing_...

[View in documentation](modular_jetmoe.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...f.top_k = config.num_experts_per_tok         self.attention_dropout = config.attention_dropout         self.kv_projec...

[View in documentation](modular_jetmoe.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_jetmoe.py_docs.md)

### `attention_mask`

Occurrences: 13

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_jetmoe.py_docs.md)

### `attn_output`

Occurrences: 8

Context: ...value_states.repeat(1, self.top_k, 1, 1)          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_jetmoe.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...repeat(1, self.top_k, 1, 1)          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_jetmoe.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic ...

[View in documentation](modular_jetmoe.py_docs.md)

### `aux_loss`

Occurrences: 5

Context: ...                 **kwargs,             )          aux_loss = None         if output_router_logits:          ...

[View in documentation](modular_jetmoe.py_docs.md)

### `aux_loss_coef`

Occurrences: 3

Context: ... self.vocab_size = config.vocab_size         self.aux_loss_coef = config.aux_loss_coef         self.lm_head = nn....

[View in documentation](modular_jetmoe.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...ion, index=1),     }     config: JetMoeConfig     base_model_prefix = "transformer"     supports_gradient_checkpointi...

[View in documentation](modular_jetmoe.py_docs.md)

### `batch_gates`

Occurrences: 8

Context: ...k_gates.flatten()  # [num_tokens * top_k]         batch_gates = top_k_gates[index_sorted_experts]  # [num_token...

[View in documentation](modular_jetmoe.py_docs.md)

### `batch_index`

Occurrences: 10

Context: ...k_experts.sort(0)  # [num_tokens * top_k]         batch_index = index_sorted_experts.div(self.top_k, rounding_m...

[View in documentation](modular_jetmoe.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...   logits = self.layer(hidden_states).float()  # [batch_size x seq_len, num_experts]         top_k_logits, top...

[View in documentation](modular_jetmoe.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modular_jetmoe.py_docs.md)

### `cache_position`

Occurrences: 18

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_jetmoe.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modular_jetmoe.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic import OutputRecor...

[View in documentation](modular_jetmoe.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...sition_ids = cache_position.unsqueeze(0)          causal_mask = create_causal_mask(             config=self.con...

[View in documentation](modular_jetmoe.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ging from ...utils.generic import OutputRecorder, check_model_inputs from ..llama.modeling_llama import LlamaDecoderLa...

[View in documentation](modular_jetmoe.py_docs.md)

### `chunked_hidden_states`

Occurrences: 3

Context: ....input_linear(expert_inputs, expert_size)         chunked_hidden_states = hidden_states.chunk(2, dim=-1)         hidden_s...

[View in documentation](modular_jetmoe.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...er the License. """PyTorch JetMoe model."""  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modular_jetmoe.py_docs.md)

### `configuration_jetmoe`

Occurrences: 1

Context: ...on_forward,     load_balancing_loss_func, ) from .configuration_jetmoe import JetMoeConfig   logger = logging.get_logger...

[View in documentation](modular_jetmoe.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...port GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_layers import (     GenericForSe...

[View in documentation](modular_jetmoe.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...ary_emb(hidden_states, position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modular_jetmoe.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...ralRotaryEmbedding,     apply_rotary_pos_emb,     eager_attention_forward,     load_balancing_loss_func, ) from .configurat...

[View in documentation](modular_jetmoe.py_docs.md)

### `emb_size`

Occurrences: 7

Context: ...  Router logits.         """         bsz, length, emb_size = layer_input.size()         layer_input = layer_...

[View in documentation](modular_jetmoe.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modular_jetmoe.py_docs.md)

### `expert_inputs`

Occurrences: 6

Context: ...router_logits = self.router(layer_input)          expert_inputs = layer_input[batch_index]         hidden_states ...

[View in documentation](modular_jetmoe.py_docs.md)

### `expert_outputs`

Occurrences: 16

Context: ...den_states[0]) * chunked_hidden_states[1]         expert_outputs = self.output_linear(hidden_states, expert_size) ...

[View in documentation](modular_jetmoe.py_docs.md)

### `expert_size`

Occurrences: 15

Context: ...size = output_size      def forward(self, inputs, expert_size):         """         Forward pass of the JetMoeP...

[View in documentation](modular_jetmoe.py_docs.md)

### `forward`

Occurrences: 10

Context: ...e         self.output_size = output_size      def forward(self, inputs, expert_size):         """         F...

[View in documentation](modular_jetmoe.py_docs.md)

### `functional`

Occurrences: 1

Context: ...ckpoint from torch import nn from torch.nn import functional as F  from ... import initialization as init from...

[View in documentation](modular_jetmoe.py_docs.md)

### `fused_moe`

Occurrences: 2

Context: ...project/vllm/blob/main/vllm/model_executor/layers/fused_moe/fused_moe.py)         used in vllm.          Args...

[View in documentation](modular_jetmoe.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ion_jetmoe import JetMoeConfig   logger = logging.get_logger(__name__)   class JetMoeRMSNorm(MixtralRMSNorm): ...

[View in documentation](modular_jetmoe.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_jetmoe.py_docs.md)

### `head_dim`

Occurrences: 3

Context: ...m_heads = config.num_attention_heads         self.head_dim = config.kv_channels         self.scaling = self....

[View in documentation](modular_jetmoe.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_jetmoe.py_docs.md)

### `hidden_size`

Occurrences: 21

Context: ...er().__init__()          self.input_size = config.hidden_size         self.hidden_size = config.intermediate_si...

[View in documentation](modular_jetmoe.py_docs.md)

### `hidden_states`

Occurrences: 40

Context: ..., num_experts, bias=False)      def forward(self, hidden_states):         # compute the top_k routing decision   ...

[View in documentation](modular_jetmoe.py_docs.md)

### `index_add`

Occurrences: 3

Context: ...pert_outputs.device)         layer_output = zeros.index_add(0, batch_index, expert_outputs)         layer_out...

[View in documentation](modular_jetmoe.py_docs.md)

### `index_sorted_experts`

Occurrences: 9

Context: ...ices.flatten()  # [num_tokens * top_k]         _, index_sorted_experts = top_k_experts.sort(0)  # [num_tokens * top_k]  ...

[View in documentation](modular_jetmoe.py_docs.md)

### `initialization`

Occurrences: 1

Context: ... torch.nn import functional as F  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modular_jetmoe.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)         elif isinstance(module, JetMoeMoA | JetM...

[View in documentation](modular_jetmoe.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modular_jetmoe.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_jetmoe.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ... super().__init__(config, layer_idx)         self.input_layernorm = JetMoeRMSNorm(config.hidden_size)         self....

[View in documentation](modular_jetmoe.py_docs.md)

### `input_linear`

Occurrences: 4

Context: ...ameter(torch.empty(self.input_size))         self.input_linear = JetMoeParallelExperts(config.num_local_experts,...

[View in documentation](modular_jetmoe.py_docs.md)

### `input_list`

Occurrences: 2

Context: ...       Tensor: Output tensor.         """         input_list = inputs.split(expert_size, dim=0)         output...

[View in documentation](modular_jetmoe.py_docs.md)

### `input_shape`

Occurrences: 4

Context: ....Tensor], Optional[tuple[torch.Tensor]]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_jetmoe.py_docs.md)

### `input_size`

Occurrences: 27

Context: ...Module):     def __init__(self, num_experts: int, input_size: int, output_size: int) -> None:         """     ...

[View in documentation](modular_jetmoe.py_docs.md)

### `inputs_embeds`

Occurrences: 12

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_jetmoe.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...fig.hidden_size         self.hidden_size = config.intermediate_size         self.activation = ACT2FN[config.activatio...

[View in documentation](modular_jetmoe.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...g         self.layer_idx = layer_idx         self.is_causal = True         if layer_idx is None:             ...

[View in documentation](modular_jetmoe.py_docs.md)

### `key_states`

Occurrences: 10

Context: ...po_info = self.experts.map(hidden_states)         key_states, value_states = self.kv_proj(hidden_states).chunk...

[View in documentation](modular_jetmoe.py_docs.md)

### `kv_channels`

Occurrences: 3

Context: ...fig.hidden_size         self.hidden_size = config.kv_channels * config.num_key_value_heads         self.top_k =...

[View in documentation](modular_jetmoe.py_docs.md)

### `kv_proj`

Occurrences: 2

Context: ...   self.experts = JetMoeMoA(config)          self.kv_proj = torch.nn.Linear(config.hidden_size, self.kv_pro...

[View in documentation](modular_jetmoe.py_docs.md)

### `kv_projection_size`

Occurrences: 2

Context: ...n_dropout = config.attention_dropout         self.kv_projection_size = config.kv_channels * config.num_key_value_heads...

[View in documentation](modular_jetmoe.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...stral is the output type, we need MoE             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_jetmoe.py_docs.md)

### `layer_idx`

Occurrences: 13

Context: ..."""      def __init__(self, config: JetMoeConfig, layer_idx: Optional[int] = None):         """         Initi...

[View in documentation](modular_jetmoe.py_docs.md)

### `layer_input`

Occurrences: 19

Context: ...experts_per_tok,         )      def forward(self, layer_input):         """         Forward pass of the mixture...

[View in documentation](modular_jetmoe.py_docs.md)

### `layer_name`

Occurrences: 1

Context: ...       "router_logits": OutputRecorder(nn.Linear, layer_name="gate", index=1),         "hidden_states": JetMoe...

[View in documentation](modular_jetmoe.py_docs.md)

### `layer_output`

Occurrences: 16

Context: ...puts.dtype, device=expert_outputs.device)         layer_output = zeros.index_add(0, batch_index, expert_outputs)...

[View in documentation](modular_jetmoe.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}      def __...

[View in documentation](modular_jetmoe.py_docs.md)

### `load_balancing_loss_func`

Occurrences: 2

Context: ..._rotary_pos_emb,     eager_attention_forward,     load_balancing_loss_func, ) from .configuration_jetmoe import JetMoeConfig...

[View in documentation](modular_jetmoe.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         output_rou...

[View in documentation](modular_jetmoe.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits,                 labels, ...

[View in documentation](modular_jetmoe.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_layers...

[View in documentation](modular_jetmoe.py_docs.md)

### `model_executor`

Occurrences: 1

Context: ...tps://github.com/vllm-project/vllm/blob/main/vllm/model_executor/layers/fused_moe/fused_moe.py)         used in vl...

[View in documentation](modular_jetmoe.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_layers import (     GenericForSequenceClassification, ) ...

[View in documentation](modular_jetmoe.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...t OutputRecorder, check_model_inputs from ..llama.modeling_llama import LlamaDecoderLayer from ..mixtral.modeling_...

[View in documentation](modular_jetmoe.py_docs.md)

### `modeling_mixtral`

Occurrences: 1

Context: ...ing_llama import LlamaDecoderLayer from ..mixtral.modeling_mixtral import (     MixtralModel,     MixtralPreTrainedM...

[View in documentation](modular_jetmoe.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...(     GenericForSequenceClassification, ) from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputW...

[View in documentation](modular_jetmoe.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...lLMOutputWithPast, MoeModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modular_jetmoe.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...attn = True     _supports_sdpa = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modular_jetmoe.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...m_key_value_heads         self.num_heads = config.num_attention_heads         self.head_dim = config.kv_channels       ...

[View in documentation](modular_jetmoe.py_docs.md)

### `num_experts`

Occurrences: 24

Context: ...arallelExperts(nn.Module):     def __init__(self, num_experts: int, input_size: int, output_size: int) -> None:...

[View in documentation](modular_jetmoe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 4

Context: ...onfig.num_local_experts,             top_k=config.num_experts_per_tok,         )      def forward(self, layer_input):  ...

[View in documentation](modular_jetmoe.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...e_heads = config.num_key_value_heads         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modular_jetmoe.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self._attn_implementation = c...

[View in documentation](modular_jetmoe.py_docs.md)

### `num_key_value_groups`

Occurrences: 1

Context: ...creating this class."             )          self.num_key_value_groups = 1  # We ignore this by setting it to 1 as we ha...

[View in documentation](modular_jetmoe.py_docs.md)

### `num_key_value_heads`

Occurrences: 4

Context: ...   self.hidden_size = config.kv_channels * config.num_key_value_heads         self.top_k = config.num_experts_per_tok  ...

[View in documentation](modular_jetmoe.py_docs.md)

### `num_local_experts`

Occurrences: 4

Context: ... self.input_linear = JetMoeParallelExperts(config.num_local_experts, self.input_size, self.hidden_size * 2)         s...

[View in documentation](modular_jetmoe.py_docs.md)

### `num_tokens`

Occurrences: 9

Context: ...op_k_indices = logits.topk(self.top_k, dim=1)  # [num_tokens, top_k]         top_k_gates = torch.softmax(top_k...

[View in documentation](modular_jetmoe.py_docs.md)

### `other`

Occurrences: 1

Context: ...implementation]          # This is different from other models where we repeat k/v heads         # instea...

[View in documentation](modular_jetmoe.py_docs.md)

### `output_linear`

Occurrences: 4

Context: ...lf.input_size, self.hidden_size * 2)         self.output_linear = JetMoeParallelExperts(config.num_local_experts,...

[View in documentation](modular_jetmoe.py_docs.md)

### `output_list`

Occurrences: 3

Context: ...t_list = inputs.split(expert_size, dim=0)         output_list = []         for i in range(self.num_experts):   ...

[View in documentation](modular_jetmoe.py_docs.md)

### `output_router_logits`

Occurrences: 2

Context: ...ts_to_keep: Union[int, torch.Tensor] = 0,         output_router_logits: Optional[bool] = False,         **kwargs,     ) ...

[View in documentation](modular_jetmoe.py_docs.md)

### `output_size`

Occurrences: 6

Context: ...__init__(self, num_experts: int, input_size: int, output_size: int) -> None:         """         Initialize the...

[View in documentation](modular_jetmoe.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modular_jetmoe.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modular_jetmoe.py_docs.md)

### `past_key_values`

Occurrences: 23

Context: ...dings: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modular_jetmoe.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_jetmoe.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_embeddings: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_jetmoe.py_docs.md)

### `position_ids`

Occurrences: 14

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_jetmoe.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...= JetMoeAttention(config, layer_idx)         self.post_attention_layernorm = JetMoeRMSNorm(config.hidden_size)         self....

[View in documentation](modular_jetmoe.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      @can_return_tuple     @auto_docstring     ...

[View in documentation](modular_jetmoe.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_jetmoe.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states, router_logits, topo_info = self.experts.map(hidd...

[View in documentation](modular_jetmoe.py_docs.md)

### `reduce`

Occurrences: 2

Context: ...n layer_output, router_logits, topo_info      def reduce(self, layer_input, topo_info):         """       ...

[View in documentation](modular_jetmoe.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...rm = JetMoeRMSNorm(config.hidden_size, eps=config.rms_norm_eps)      @check_model_inputs()     @auto_docstring  ...

[View in documentation](modular_jetmoe.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ...decoder layers         position_embeddings = self.rotary_emb(hidden_states, position_ids)          for decoder...

[View in documentation](modular_jetmoe.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...atch_index = index_sorted_experts.div(self.top_k, rounding_mode="trunc")  # [num_tokens * top_k]          # gathe...

[View in documentation](modular_jetmoe.py_docs.md)

### `router_logits`

Occurrences: 9

Context: ...        _, batch_index, batch_gates, expert_size, router_logits = self.router(layer_input)          expert_inputs...

[View in documentation](modular_jetmoe.py_docs.md)

### `self_attention`

Occurrences: 2

Context: ... = JetMoeRMSNorm(config.hidden_size)         self.self_attention = JetMoeAttention(config, layer_idx)         self...

[View in documentation](modular_jetmoe.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ...    self.mlp = JetMoeMoE(config)         del self.self_attn      def forward(         self,         hidden_st...

[View in documentation](modular_jetmoe.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...elf.layer(hidden_states).float()  # [batch_size x seq_len, num_experts]         top_k_logits, top_k_indices...

[View in documentation](modular_jetmoe.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_jetmoe.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...eConfig     base_model_prefix = "transformer"     supports_gradient_checkpointing = False     _no_split_modules = ["JetMoeDecoderLa...

[View in documentation](modular_jetmoe.py_docs.md)

### `tie_word_embeddings`

Occurrences: 2

Context: ...size, config.vocab_size, bias=False)         self.tie_word_embeddings = config.tie_word_embeddings          # Initializ...

[View in documentation](modular_jetmoe.py_docs.md)

### `top_k`

Occurrences: 29

Context: ...__init__(self, input_size: int, num_experts: int, top_k: int):         """         Initialize the top-k g...

[View in documentation](modular_jetmoe.py_docs.md)

### `top_k_experts`

Occurrences: 2

Context: ...put tokens according to expert assignment         top_k_experts = top_k_indices.flatten()  # [num_tokens * top_k]...

[View in documentation](modular_jetmoe.py_docs.md)

### `top_k_gates`

Occurrences: 7

Context: ...self.top_k, dim=1)  # [num_tokens, top_k]         top_k_gates = torch.softmax(top_k_logits, dim=1).type_as(hidd...

[View in documentation](modular_jetmoe.py_docs.md)

### `top_k_indices`

Occurrences: 3

Context: ...ize x seq_len, num_experts]         top_k_logits, top_k_indices = logits.topk(self.top_k, dim=1)  # [num_tokens, ...

[View in documentation](modular_jetmoe.py_docs.md)

### `top_k_logits`

Occurrences: 2

Context: ...()  # [batch_size x seq_len, num_experts]         top_k_logits, top_k_indices = logits.topk(self.top_k, dim=1)  ...

[View in documentation](modular_jetmoe.py_docs.md)

### `topo_info`

Occurrences: 6

Context: ... router_logits = self.router(layer_input)         topo_info = (index_sorted_experts, batch_index, batch_gates...

[View in documentation](modular_jetmoe.py_docs.md)

### `torch`

Occurrences: 46

Context: ...llable from typing import Optional, Union  import torch import torch.utils.checkpoint from torch import n...

[View in documentation](modular_jetmoe.py_docs.md)

### `torch.nn`

Occurrences: 4

Context: ... torch.utils.checkpoint from torch import nn from torch.nn import functional as F  from ... import initializ...

[View in documentation](modular_jetmoe.py_docs.md)

### `torch.utils.checkpoint`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.utils.checkpoint from torch import nn from torch.nn import functio...

[View in documentation](modular_jetmoe.py_docs.md)

### `type_as`

Occurrences: 1

Context: ... top_k_gates = torch.softmax(top_k_logits, dim=1).type_as(hidden_states)  # [num_tokens, top_k]          # ...

[View in documentation](modular_jetmoe.py_docs.md)

### `typing`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from typing import Optional, Union  import torch import torch...

[View in documentation](modular_jetmoe.py_docs.md)

### `use_cache`

Occurrences: 10

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modular_jetmoe.py_docs.md)

### `value_states`

Occurrences: 8

Context: ...lf.experts.map(hidden_states)         key_states, value_states = self.kv_proj(hidden_states).chunk(2, dim=-1)   ...

[View in documentation](modular_jetmoe.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modular_jetmoe.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...         if layer_idx is None:             logger.warning_once(                 f"Instantiating {self.__class__....

[View in documentation](modular_jetmoe.py_docs.md)

