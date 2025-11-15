# Keywords: modular_ernie4_5_moe.py

**File**: `src/transformers/models/ernie4_5_moe/modular_ernie4_5_moe.py`
**Keywords extracted**: 156

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...masking_utils import create...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...masking_utils import create_causal_mask f...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `Ernie4_5RotaryEmbedding`

Occurrences: 2

Context: ...l_inputs from ..ernie4_5.modeling_ernie4_5 import Ernie4_5RotaryEmbedding, apply_rotary_pos_emb, rotate_half  # noqa: F401 ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoeAttention`

Occurrences: 3

Context: ...         super().__init__(config, device)   class Ernie4_5_MoeAttention(LlamaAttention):     def __init__(self, config: E...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoeConfig`

Occurrences: 5

Context: ...en3MoeMLP from .configuration_ernie4_5_moe import Ernie4_5_MoeConfig   logger = logging.get_logger(__name__)   class E...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoeDecoderLayer`

Occurrences: 4

Context: ...nal_hidden_states.to(hidden_states.dtype)   class Ernie4_5_MoeDecoderLayer(Qwen3MoeDecoderLayer):     def __init__(self, con...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoeExperts`

Occurrences: 2

Context: ... + self.e_score_correction_bias.squeeze()   class Ernie4_5_MoeExperts(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoeForCausalLM`

Occurrences: 2

Context: ...ast_key_values,         )   @auto_docstring class Ernie4_5_MoeForCausalLM(MixtralForCausalLM):     def __init__(self, confi...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoeMLP`

Occurrences: 3

Context: ...nie4_5_MoeRMSNorm(LlamaRMSNorm):     pass   class Ernie4_5_MoeMLP(Qwen3MoeMLP):     def __init__(self, config, inte...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoeModel`

Occurrences: 3

Context: ....e_score_correction_bias)   @auto_docstring class Ernie4_5_MoeModel(Ernie4_5_MoePreTrainedModel):     def __init__(se...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoePreTrainedModel`

Occurrences: 3

Context: ...ize, config.rms_norm_eps)   @auto_docstring class Ernie4_5_MoePreTrainedModel(MixtralPreTrainedModel):     config: Ernie4_5_Moe...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoeRMSNorm`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class Ernie4_5_MoeRMSNorm(LlamaRMSNorm):     pass   class Ernie4_5_MoeMLP(Q...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoeRotaryEmbedding`

Occurrences: 2

Context: ..., self.hidden_size, bias=config.use_bias)   class Ernie4_5_MoeRotaryEmbedding(Ernie4_5RotaryEmbedding):     def __init__(self, ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoeSparseMoeBlock`

Occurrences: 2

Context: ... return routing_weights, selected_experts   class Ernie4_5_MoeSparseMoeBlock(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoeStatics`

Occurrences: 3

Context: ...config.hidden_size, bias=config.use_bias)   class Ernie4_5_MoeStatics(nn.Module):     """     Stores MoE (Mixture of Ex...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoeTopKRouter`

Occurrences: 3

Context: ...type))         return final_hidden_states   class Ernie4_5_MoeTopKRouter(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright (c) 2025 Baidu, Inc. and HuggingFace Inc. team. All Rights Reserved. # # Licensed unde...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ...  # noqa: F401 from ..llama.modeling_llama import LlamaAttention, LlamaRMSNorm from ..mixtral.modeling_mixtral imp...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `LongTensor`

Occurrences: 4

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.T...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `MixtralPreTrainedModel`

Occurrences: 2

Context: ...ling_mixtral import (     MixtralForCausalLM,     MixtralPreTrainedModel, ) from ..qwen3_moe.modeling_qwen3_moe import Qwe...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..._size, self.padding_idx)         self.layers = nn.ModuleList(             [Ernie4_5_MoeDecoderLayer(config, la...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 3

Context: ...reate_causal_mask from ...modeling_outputs import MoeModelOutputWithPast from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `Optional`

Occurrences: 8

Context: ...Torch Ernie 4.5 MoE model."""  from typing import Optional  import torch import torch.nn.functional as F fro...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `OutputRecorder`

Occurrences: 2

Context: ...eturn_tuple, logging from ...utils.generic import OutputRecorder, check_model_inputs from ..ernie4_5.modeling_erni...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ...ModelOutputWithPast from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Ernie 4.5 MoE model."""  from typing import Optio...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `Qwen3MoeDecoderLayer`

Occurrences: 2

Context: ...del, ) from ..qwen3_moe.modeling_qwen3_moe import Qwen3MoeDecoderLayer, Qwen3MoeMLP from .configuration_ernie4_5_moe imp...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `__init__`

Occurrences: 20

Context: ...ass   class Ernie4_5_MoeMLP(Qwen3MoeMLP):     def __init__(self, config, intermediate_size=None):         su...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...ht", "moe_statics"]      @torch.no_grad()     def _init_weights(self, module):         PreTrainedModel._init_weig...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ...     self.use_bias = config.use_bias         self.act_fn = ACT2FN[config.hidden_act]          self.gate_up...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 1

Context: ...modeling_ernie4_5 import Ernie4_5RotaryEmbedding, apply_rotary_pos_emb, rotate_half  # noqa: F401 from ..llama.modeling_...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...super().__init__(config, layer_idx)          self.attention_dropout = 0.0          self.q_proj = nn.Linear(config.hid...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...t_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...en_states: torch.Tensor) -> torch.Tensor:         batch_size, sequence_length, _ = hidden_states.shape        ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `cache_position`

Occurrences: 8

Context: ...        use_cache: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...masking_utils ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic import OutputRecor...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...sition_ids = cache_position.unsqueeze(0)          causal_mask = create_causal_mask(             config=self.con...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ging from ...utils.generic import OutputRecorder, check_model_inputs from ..ernie4_5.modeling_ernie4_5 import Ernie4_5...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ... Cache, DynamicCache from ...masking_utils import create_causal_mask from ...modeling_outputs import MoeModelOutputWit...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `current_hidden_states`

Occurrences: 6

Context: ...te, up = gate_inputs.chunk(2, dim=-1)             current_hidden_states = self.act_fn(gate) * up             current_hidd...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `current_state`

Occurrences: 2

Context: ...e(expert_mask[expert_idx].squeeze(0))             current_state = hidden_states[None, top_x].reshape(-1, hidden_s...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...ary_emb(hidden_states, position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...or) -> tuple[torch.Tensor, torch.Tensor]:         device_type = (             hidden_states.device.type        ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `down_proj`

Occurrences: 3

Context: ...rmediate_size, bias=config.use_bias)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `down_proj_bias`

Occurrences: 4

Context: ...rts, 2 * self.intermediate_dim))             self.down_proj_bias = nn.Parameter(torch.zeros(self.num_experts, self...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `e_score_correction_bias`

Occurrences: 3

Context: ...um_experts = config.moe_num_experts          self.e_score_correction_bias = nn.Parameter(             torch.zeros(num_exper...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `expert_hit`

Occurrences: 2

Context: ...asses=self.num_experts).permute(2, 1, 0)          expert_hit = torch.greater(expert_mask.sum(dim=(-1, -2)), 0)...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `expert_idx`

Occurrences: 8

Context: ..._mask.sum(dim=(-1, -2)), 0).nonzero()         for expert_idx in expert_hit:             expert_idx = int(exper...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `expert_mask`

Occurrences: 3

Context: ...:             return final_hidden_states          expert_mask = torch.nn.functional.one_hot(selected_experts, n...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `final_hidden_states`

Occurrences: 10

Context: ...ghts: torch.Tensor     ) -> torch.Tensor:         final_hidden_states = torch.zeros_like(hidden_states)         if sele...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `forward`

Occurrences: 8

Context: ...          requires_grad=False,         )      def forward(self, hidden_states):         # NOTE: This is a w...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `gate_inputs`

Occurrences: 2

Context: ....reshape(-1, hidden_states.shape[-1])             gate_inputs = F.linear(                 current_state,       ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...__init__(config, intermediate_size)          self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `gate_up_proj`

Occurrences: 2

Context: ....act_fn = ACT2FN[config.hidden_act]          self.gate_up_proj = nn.Parameter(torch.zeros(self.num_experts, 2 * ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `gate_up_proj_bias`

Occurrences: 4

Context: ..._dim))         if self.use_bias:             self.gate_up_proj_bias = nn.Parameter(torch.zeros(self.num_experts, 2 * ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._moe import Ernie4_5_MoeConfig   logger = logging.get_logger(__name__)   class Ernie4_5_MoeRMSNorm(LlamaRMSNor...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ..._5_MoeRotaryEmbedding(config=config)         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...ig.hidden_size, config.num_attention_heads * self.head_dim, bias=config.use_bias)         self.k_proj = nn.L...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...nfig.use_bias         self.act_fn = ACT2FN[config.hidden_act]          self.gate_up_proj = nn.Parameter(torch....

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `hidden_dim`

Occurrences: 7

Context: ...num_experts = config.moe_num_experts         self.hidden_dim = config.hidden_size         self.intermediate_di...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `hidden_size`

Occurrences: 17

Context: ...te_size)          self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_size, bias=config.use_bias)   ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `hidden_states`

Occurrences: 28

Context: ...ires_grad=False,         )      def forward(self, hidden_states):         # NOTE: This is a workaround to enable ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `index_add_`

Occurrences: 1

Context: ...top_x, idx, None]             final_hidden_states.index_add_(0, top_x, current_hidden_states.to(hidden_states....

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...tional as F from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ... self.mlp = Ernie4_5_MoeMLP(config)          self.input_layernorm = Ernie4_5_MoeRMSNorm(config.hidden_size, config....

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `inputs_embeds`

Occurrences: 9

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `intermediate_dim`

Occurrences: 4

Context: ...self.hidden_dim = config.hidden_size         self.intermediate_dim = config.moe_intermediate_size         self.use_b...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...eMLP(Qwen3MoeMLP):     def __init__(self, config, intermediate_size=None):         super().__init__(config, intermedi...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...self.head_dim, bias=config.use_bias)         self.k_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...stral is the output type, we need MoE             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `layer_idx`

Occurrences: 9

Context: ...   def __init__(self, config: Ernie4_5_MoeConfig, layer_idx: int):         super().__init__(config, layer_idx...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `layer_name`

Occurrences: 1

Context: ...r_logits": OutputRecorder(Ernie4_5_MoeTopKRouter, layer_name="mlp.gate", index=0),         "hidden_states": Er...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ... self.vocab_size = config.vocab_size         self.lm_head = nn.Linear(config.hidden_size, config.vocab_size...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ......cache_utils import Cache, DynamicCache from ...masking_utils import create_causal_mask from ...modeling_output...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...y_pos_emb, rotate_half  # noqa: F401 from ..llama.modeling_llama import LlamaAttention, LlamaRMSNorm from ..mixtra...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `modeling_mixtral`

Occurrences: 1

Context: ...mport LlamaAttention, LlamaRMSNorm from ..mixtral.modeling_mixtral import (     MixtralForCausalLM,     MixtralPreTr...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_outputs import MoeModelOutputWithPast from ...modeling_ut...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ing_outputs import MoeModelOutputWithPast from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `moe_intermediate_size`

Occurrences: 2

Context: ...idden_size         self.intermediate_dim = config.moe_intermediate_size         self.use_bias = config.use_bias         s...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `moe_k`

Occurrences: 3

Context: ..._5_MoeStatics(config)         self.top_k = config.moe_k         self.norm_min = config.moe_norm_min      ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `moe_layer_end_index`

Occurrences: 1

Context: ...r_start_index             and layer_idx <= config.moe_layer_end_index         ):             self.mlp = Ernie4_5_MoeSpa...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `moe_layer_interval`

Occurrences: 1

Context: ...       if (             ((layer_idx + 1) % config.moe_layer_interval == 0)             and layer_idx >= config.moe_lay...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `moe_layer_start_index`

Occurrences: 1

Context: ...nterval == 0)             and layer_idx >= config.moe_layer_start_index             and layer_idx <= config.moe_layer_end...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `moe_norm_min`

Occurrences: 1

Context: ...p_k = config.moe_k         self.norm_min = config.moe_norm_min      def forward(self, hidden_states: torch.Tenso...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `moe_num_experts`

Occurrences: 5

Context: ...m_experts_groups = 1         num_experts = config.moe_num_experts          self.e_score_correction_bias = nn.Parame...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `moe_num_shared_experts`

Occurrences: 2

Context: ...     self.shared_experts = None         if config.moe_num_shared_experts > 0:             self.shared_experts = Ernie4_5_M...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `moe_statics`

Occurrences: 3

Context: ...g.hidden_size, dtype=torch.float32))         self.moe_statics = Ernie4_5_MoeStatics(config)         self.top_k ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...rict = ["gate.weight", "moe_statics"]      @torch.no_grad()     def _init_weights(self, module):         Pr...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `norm_min`

Occurrences: 2

Context: ...g)         self.top_k = config.moe_k         self.norm_min = config.moe_norm_min      def forward(self, hidd...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...elf.q_proj = nn.Linear(config.hidden_size, config.num_attention_heads * self.head_dim, bias=config.use_bias)         se...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...k = torch.nn.functional.one_hot(selected_experts, num_classes=self.num_experts).permute(2, 1, 0)          exper...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `num_experts`

Occurrences: 10

Context: ..._init__()          num_experts_groups = 1         num_experts = config.moe_num_experts          self.e_score_co...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `num_experts_groups`

Occurrences: 2

Context: ...elf, config):         super().__init__()          num_experts_groups = 1         num_experts = config.moe_num_experts ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 1

Context: ...num_experts = config.moe_num_experts         self.num_experts_per_tok = config.moe_k          # Initialize weights and ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = Ernie4_5_MoeRMSNo...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `num_key_value_heads`

Occurrences: 2

Context: ...elf.k_proj = nn.Linear(config.hidden_size, config.num_key_value_heads * self.head_dim, bias=config.use_bias)         se...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...self.head_dim, bias=config.use_bias)         self.o_proj = nn.Linear(config.num_attention_heads * self.hea...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `one_hot`

Occurrences: 1

Context: ...states          expert_mask = torch.nn.functional.one_hot(selected_experts, num_classes=self.num_experts).p...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `past_key_values`

Occurrences: 11

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         inputs_embeds: O...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `position_embeddings`

Occurrences: 3

Context: ...gs to be shared across the decoder layers         position_embeddings = self.rotary_emb(hidden_states, position_ids)   ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `position_ids`

Occurrences: 8

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...ig.hidden_size, config.rms_norm_eps)         self.post_attention_layernorm = Ernie4_5_MoeRMSNorm(config.hidden_size, config....

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs()     @auto_docstring ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...       self.attention_dropout = 0.0          self.q_proj = nn.Linear(config.hidden_size, config.num_attent...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...s, num_experts, dtype=torch.float32),             requires_grad=False,         )      def forward(self, hidden_st...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `rms_norm_eps`

Occurrences: 3

Context: ... = Ernie4_5_MoeRMSNorm(config.hidden_size, config.rms_norm_eps)         self.post_attention_layernorm = Ernie4_5...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = Ernie4_5_MoeRotaryEmbedding(config=config)     ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `rotate_half`

Occurrences: 1

Context: ...rt Ernie4_5RotaryEmbedding, apply_rotary_pos_emb, rotate_half  # noqa: F401 from ..llama.modeling_llama import ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 2

Context: ...g.vocab_size, bias=config.use_bias)          self.router_aux_loss_coef = config.router_aux_loss_coef         self.num_ex...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `router_logits`

Occurrences: 4

Context: ...ype, enabled=False):  # Force float32             router_logits = F.linear(hidden_states.float(), self.weight)   ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `routing_weights`

Occurrences: 14

Context: ...es: torch.Tensor, selected_experts: torch.Tensor, routing_weights: torch.Tensor     ) -> torch.Tensor:         fina...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `selected_experts`

Occurrences: 8

Context: ...rward(         self, hidden_states: torch.Tensor, selected_experts: torch.Tensor, routing_weights: torch.Tensor     ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ...lf.hidden_size = config.hidden_size          self.self_attn = Ernie4_5_MoeAttention(config, layer_idx)       ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `sequence_length`

Occurrences: 3

Context: ...orch.Tensor) -> torch.Tensor:         batch_size, sequence_length, _ = hidden_states.shape         hidden_states = ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `shared_experts`

Occurrences: 5

Context: ...perts = Ernie4_5_MoeExperts(config)          self.shared_experts = None         if config.moe_num_shared_experts >...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `shared_output`

Occurrences: 2

Context: ...  if self.shared_experts is not None:             shared_output = self.shared_experts(hidden_states)          rou...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `super_kwargs`

Occurrences: 2

Context: ...tuple     @auto_docstring     def forward(self, **super_kwargs):         r"""         labels (`torch.LongTensor`...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `top_k`

Occurrences: 3

Context: ...tatics = Ernie4_5_MoeStatics(config)         self.top_k = config.moe_k         self.norm_min = config.moe...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `top_x`

Occurrences: 4

Context: ...ert_idx = int(expert_idx.item())             idx, top_x = torch.where(expert_mask[expert_idx].squeeze(0))...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `torch`

Occurrences: 38

Context: ...oE model."""  from typing import Optional  import torch import torch.nn.functional as F from torch import...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `torch.nn.functional`

Occurrences: 2

Context: ... from typing import Optional  import torch import torch.nn.functional as F from torch import nn  from ... import initia...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `typing`

Occurrences: 1

Context: ...License. """PyTorch Ernie 4.5 MoE model."""  from typing import Optional  import torch import torch.nn.fun...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ...rmediate_size, bias=config.use_bias)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `use_bias`

Occurrences: 11

Context: ....hidden_size, self.intermediate_size, bias=config.use_bias)         self.up_proj = nn.Linear(self.hidden_siz...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...beds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...self.head_dim, bias=config.use_bias)         self.v_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...torch.Tensor:         final_hidden_states = torch.zeros_like(hidden_states)         if selected_experts.numel(...

[View in documentation](modular_ernie4_5_moe.py_docs.md)

