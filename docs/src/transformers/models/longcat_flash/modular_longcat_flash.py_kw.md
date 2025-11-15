# Keywords: modular_longcat_flash.py

**File**: `src/transformers/models/longcat_flash/modular_longcat_flash.py`
**Keywords extracted**: 173

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modular_longcat_flash.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modular_longcat_flash.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 2

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_longcat_flash.py_docs.md)

### `Cache`

Occurrences: 4

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...masking_utils import create...

[View in documentation](modular_longcat_flash.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...s under the License.  from collections.abc import Callable from typing import Optional  import torch import ...

[View in documentation](modular_longcat_flash.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...masking_utils import create_causal_mask f...

[View in documentation](modular_longcat_flash.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 3

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modular_longcat_flash.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         cache_position: Optional[torch.L...

[View in documentation](modular_longcat_flash.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modular_longcat_flash.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Meituan and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_longcat_flash.py_docs.md)

### `LongCat`

Occurrences: 1

Context: ...derLayer(GradientCheckpointingLayer):     """     LongCat decoder layer with dual-sublayer + shortcut MoE a...

[View in documentation](modular_longcat_flash.py_docs.md)

### `LongTensor`

Occurrences: 6

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[FlashAttentionK...

[View in documentation](modular_longcat_flash.py_docs.md)

### `LongcatFlashConfig`

Occurrences: 2

Context: ...rward, ) from .configuration_longcat_flash import LongcatFlashConfig   logger = logging.get_logger(__name__)   class L...

[View in documentation](modular_longcat_flash.py_docs.md)

### `LongcatFlashDecoderLayer`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class LongcatFlashDecoderLayer(GradientCheckpointingLayer):     """     LongCat ...

[View in documentation](modular_longcat_flash.py_docs.md)

### `LongcatFlashExperts`

Occurrences: 3

Context: ...hts.to(router_logits.dtype), topk_indices   class LongcatFlashExperts(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_longcat_flash.py_docs.md)

### `LongcatFlashForCausalLM`

Occurrences: 2

Context: ...e,             attentions=None,         )   class LongcatFlashForCausalLM(DeepseekV3ForCausalLM):     _keys_to_ignore_on_lo...

[View in documentation](modular_longcat_flash.py_docs.md)

### `LongcatFlashMLA`

Occurrences: 3

Context: ...*orig_shape)         return hidden_states   class LongcatFlashMLA(DeepseekV3Attention):     def __init__(self, conf...

[View in documentation](modular_longcat_flash.py_docs.md)

### `LongcatFlashMLP`

Occurrences: 2

Context: ...ig key ffn_hidden_size -> intermediate_size class LongcatFlashMLP(DeepseekV3MLP):     def __init__(self, config, hi...

[View in documentation](modular_longcat_flash.py_docs.md)

### `LongcatFlashMoE`

Occurrences: 2

Context: ...rt_ffn_hidden_size -> moe_intermediate_size class LongcatFlashMoE(nn.Module):     """     A mixed expert module con...

[View in documentation](modular_longcat_flash.py_docs.md)

### `LongcatFlashModel`

Occurrences: 3

Context: ...n=0.0, std=self.config.initializer_range)   class LongcatFlashModel(DeepseekV3Model):     _keys_to_ignore_on_load_une...

[View in documentation](modular_longcat_flash.py_docs.md)

### `LongcatFlashPreTrainedModel`

Occurrences: 2

Context: ...     return hidden_states   @auto_docstring class LongcatFlashPreTrainedModel(PreTrainedModel):     config: LongcatFlashConfig ...

[View in documentation](modular_longcat_flash.py_docs.md)

### `LongcatFlashRMSNorm`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class LongcatFlashRMSNorm(DeepseekV3RMSNorm):     pass   class LongcatFlash...

[View in documentation](modular_longcat_flash.py_docs.md)

### `LongcatFlashRotaryEmbedding`

Occurrences: 2

Context: ...FlashRMSNorm(DeepseekV3RMSNorm):     pass   class LongcatFlashRotaryEmbedding(DeepseekV3RotaryEmbedding):     pass   # TODO rem...

[View in documentation](modular_longcat_flash.py_docs.md)

### `LongcatFlashTopkRouter`

Occurrences: 3

Context: ... config key moe_topk -> num_experts_per_tok class LongcatFlashTopkRouter(DeepseekV3TopkRouter):     def __init__(self, con...

[View in documentation](modular_longcat_flash.py_docs.md)

### `ModuleList`

Occurrences: 5

Context: ...gcatFlashMoE(config)          self.self_attn = nn.ModuleList([LongcatFlashMLA(config=config, layer_idx=layer_i...

[View in documentation](modular_longcat_flash.py_docs.md)

### `Optional`

Occurrences: 19

Context: ...ollections.abc import Callable from typing import Optional  import torch import torch.nn.functional as F fro...

[View in documentation](modular_longcat_flash.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_longcat_flash.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ..deepseek_v3.model...

[View in documentation](modular_longcat_flash.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_longcat_flash.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_longcat_flash.py_docs.md)

### `__init__`

Occurrences: 16

Context: ...ize class LongcatFlashMLP(DeepseekV3MLP):     def __init__(self, config, hidden_size=None, intermediate_size...

[View in documentation](modular_longcat_flash.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...gcatFlashMLA,     }      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modular_longcat_flash.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ...outed_experts + self.zero_expert_num         self.act_fn = ACT2FN[config.hidden_act]          if self.num_...

[View in documentation](modular_longcat_flash.py_docs.md)

### `apply_rotary_pos_emb_interleave`

Occurrences: 2

Context: ...kV3RotaryEmbedding,     DeepseekV3TopkRouter,     apply_rotary_pos_emb_interleave,     eager_attention_forward, ) from .configurati...

[View in documentation](modular_longcat_flash.py_docs.md)

### `as_tuple`

Occurrences: 1

Context: ...greater(expert_mask.sum(dim=(-1, -2)), 0).nonzero(as_tuple=False)         for expert_idx_tensor in expert_hi...

[View in documentation](modular_longcat_flash.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...       dropout=0.0 if not self.training else self.attention_dropout,             scaling=self.scaling,             **...

[View in documentation](modular_longcat_flash.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...[0, self.qk_head_dim - self.v_head_dim])          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_longcat_flash.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...dings: tuple[torch.Tensor, torch.Tensor],         attention_mask: Optional[torch.Tensor],         past_key_values:...

[View in documentation](modular_longcat_flash.py_docs.md)

### `attn_output`

Occurrences: 8

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_longcat_flash.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_longcat_flash.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ..deepseek_v3.modeling_deepseek_v3 ...

[View in documentation](modular_longcat_flash.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...TrainedModel):     config: LongcatFlashConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modular_longcat_flash.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ....Tensor], Optional[tuple[torch.Tensor]]]:         batch_size, seq_length = hidden_states.shape[:-1]         qu...

[View in documentation](modular_longcat_flash.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modular_longcat_flash.py_docs.md)

### `cache_position`

Occurrences: 17

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_longcat_flash.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...masking_utils ...

[View in documentation](modular_longcat_flash.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...sition_ids = cache_position.unsqueeze(0)          causal_mask = create_causal_mask(             config=self.con...

[View in documentation](modular_longcat_flash.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections.abc import Callable from typing import Optional  impo...

[View in documentation](modular_longcat_flash.py_docs.md)

### `compressed_kv`

Occurrences: 2

Context: ...ead_dim, self.qk_rope_head_dim], dim=-1)          compressed_kv = self.kv_a_proj_with_mqa(hidden_states)         ...

[View in documentation](modular_longcat_flash.py_docs.md)

### `configuration_longcat_flash`

Occurrences: 1

Context: ..._interleave,     eager_attention_forward, ) from .configuration_longcat_flash import LongcatFlashConfig   logger = logging.get_...

[View in documentation](modular_longcat_flash.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ... Cache, DynamicCache from ...masking_utils import create_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_longcat_flash.py_docs.md)

### `current_hidden_states`

Occurrences: 7

Context: ...rts or self.gate_up_proj is None:                 current_hidden_states = current_state             else:                ...

[View in documentation](modular_longcat_flash.py_docs.md)

### `current_state`

Occurrences: 3

Context: ...umel() == 0:                 continue             current_state = hidden_states[token_idx]              if expert...

[View in documentation](modular_longcat_flash.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...ary_emb(hidden_states, position_ids)          for decoder_layer in self.layers[: self.config.num_layers]:        ...

[View in documentation](modular_longcat_flash.py_docs.md)

### `down_proj`

Occurrences: 4

Context: ... self.hidden_size)             )             self.down_proj = nn.Parameter(                 torch.empty(self....

[View in documentation](modular_longcat_flash.py_docs.md)

### `e_score_correction_bias`

Occurrences: 2

Context: ...uted_scaling_factor         self.register_buffer("e_score_correction_bias", torch.zeros(self.n_routed_experts))         sel...

[View in documentation](modular_longcat_flash.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...kRouter,     apply_rotary_pos_emb_interleave,     eager_attention_forward, ) from .configuration_longcat_flash import Longc...

[View in documentation](modular_longcat_flash.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...e:             inputs_embeds: torch.Tensor = self.embed_tokens(input_ids)          if use_cache and past_key_val...

[View in documentation](modular_longcat_flash.py_docs.md)

### `expert_ffn_hidden_size`

Occurrences: 3

Context: ..._init__()         self.intermediate_size = config.expert_ffn_hidden_size         self.hidden_size = config.hidden_size    ...

[View in documentation](modular_longcat_flash.py_docs.md)

### `expert_hit`

Occurrences: 2

Context: ...ses=self.total_experts).permute(2, 1, 0)          expert_hit = torch.greater(expert_mask.sum(dim=(-1, -2)), 0)...

[View in documentation](modular_longcat_flash.py_docs.md)

### `expert_idx`

Occurrences: 5

Context: ... for expert_idx_tensor in expert_hit:             expert_idx = int(expert_idx_tensor.item())             selec...

[View in documentation](modular_longcat_flash.py_docs.md)

### `expert_idx_tensor`

Occurrences: 2

Context: ...(-1, -2)), 0).nonzero(as_tuple=False)         for expert_idx_tensor in expert_hit:             expert_idx = int(exper...

[View in documentation](modular_longcat_flash.py_docs.md)

### `expert_mask`

Occurrences: 3

Context: ...:             return final_hidden_states          expert_mask = torch.nn.functional.one_hot(top_k_index, num_cl...

[View in documentation](modular_longcat_flash.py_docs.md)

### `ffn_hidden_size`

Occurrences: 2

Context: ...aryEmbedding):     pass   # TODO remap config key ffn_hidden_size -> intermediate_size class LongcatFlashMLP(Deepse...

[View in documentation](modular_longcat_flash.py_docs.md)

### `final_hidden_states`

Occurrences: 4

Context: ...dden_states, top_k_index, top_k_weights):         final_hidden_states = torch.zeros_like(hidden_states)         if top_...

[View in documentation](modular_longcat_flash.py_docs.md)

### `forward`

Occurrences: 6

Context: ...ed=False)[1]         return topk_indices      def forward(self, hidden_states):         hidden_states = hid...

[View in documentation](modular_longcat_flash.py_docs.md)

### `gate_up_proj`

Occurrences: 5

Context: ... if self.num_routed_experts > 0:             self.gate_up_proj = nn.Parameter(                 torch.empty(self....

[View in documentation](modular_longcat_flash.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...lash import LongcatFlashConfig   logger = logging.get_logger(__name__)   class LongcatFlashRMSNorm(DeepseekV3R...

[View in documentation](modular_longcat_flash.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_longcat_flash.py_docs.md)

### `get_topk_indices`

Occurrences: 2

Context: ...s=self.router_bias)      @torch.no_grad()     def get_topk_indices(self, scores):         scores_for_choice = scores...

[View in documentation](modular_longcat_flash.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...tFlashRotaryEmbedding(config=config)         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modular_longcat_flash.py_docs.md)

### `head_dim`

Occurrences: 3

Context: ...cache (to avoid a checkpoint change)         self.head_dim = config.head_dim  # For CI happiness (we didn't ...

[View in documentation](modular_longcat_flash.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...ro_expert_num         self.act_fn = ACT2FN[config.hidden_act]          if self.num_routed_experts > 0:        ...

[View in documentation](modular_longcat_flash.py_docs.md)

### `hidden_size`

Occurrences: 18

Context: ...LP(DeepseekV3MLP):     def __init__(self, config, hidden_size=None, intermediate_size=None):         super().__...

[View in documentation](modular_longcat_flash.py_docs.md)

### `hidden_states`

Occurrences: 63

Context: ...       return topk_indices      def forward(self, hidden_states):         hidden_states = hidden_states.view(-1, ...

[View in documentation](modular_longcat_flash.py_docs.md)

### `index_add_`

Occurrences: 1

Context: ...ection_idx, None]             final_hidden_states.index_add_(0, token_idx, current_hidden_states.to(hidden_sta...

[View in documentation](modular_longcat_flash.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...tional as F from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modular_longcat_flash.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ...dule.classifier.weight, mean=0.0, std=self.config.initializer_range)         if isinstance(module, LongcatFlashExpert...

[View in documentation](modular_longcat_flash.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modular_longcat_flash.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...st_init()      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_longcat_flash.py_docs.md)

### `input_layernorm`

Occurrences: 3

Context: ...atFlashMLP(config) for _ in [0, 1]])         self.input_layernorm = nn.ModuleList(             [LongcatFlashRMSNorm...

[View in documentation](modular_longcat_flash.py_docs.md)

### `inputs_embeds`

Occurrences: 9

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         cach...

[View in documentation](modular_longcat_flash.py_docs.md)

### `intermediate_size`

Occurrences: 9

Context: ...pass   # TODO remap config key ffn_hidden_size -> intermediate_size class LongcatFlashMLP(DeepseekV3MLP):     def __i...

[View in documentation](modular_longcat_flash.py_docs.md)

### `k_pass`

Occurrences: 11

Context: ... = self.kv_a_proj_with_mqa(hidden_states)         k_pass, k_rot = torch.split(compressed_kv, [self.kv_lora...

[View in documentation](modular_longcat_flash.py_docs.md)

### `k_rot`

Occurrences: 8

Context: ...kv_a_proj_with_mqa(hidden_states)         k_pass, k_rot = torch.split(compressed_kv, [self.kv_lora_rank, ...

[View in documentation](modular_longcat_flash.py_docs.md)

### `key_shape`

Occurrences: 2

Context: ...h_size, seq_length, -1, self.qk_head_dim)         key_shape = (batch_size, seq_length, -1, self.qk_nope_head_...

[View in documentation](modular_longcat_flash.py_docs.md)

### `key_states`

Occurrences: 4

Context: ...ates = torch.cat((q_pass, q_rot), dim=-1)         key_states = torch.cat((k_pass, k_rot), dim=-1)          if ...

[View in documentation](modular_longcat_flash.py_docs.md)

### `kv_a_layernorm`

Occurrences: 1

Context: ....qk_rope_head_dim], dim=-1)         k_pass = self.kv_a_layernorm(k_pass)          # apply LoRA scaling         q_p...

[View in documentation](modular_longcat_flash.py_docs.md)

### `kv_a_proj_with_mqa`

Occurrences: 1

Context: ..._head_dim], dim=-1)          compressed_kv = self.kv_a_proj_with_mqa(hidden_states)         k_pass, k_rot = torch.spli...

[View in documentation](modular_longcat_flash.py_docs.md)

### `kv_b_proj`

Occurrences: 1

Context: ...s * self.mla_scale_kv_lora          k_pass = self.kv_b_proj(k_pass).view(key_shape).transpose(1, 2)         k...

[View in documentation](modular_longcat_flash.py_docs.md)

### `kv_lora_rank`

Occurrences: 2

Context: ...lf.mla_scale_kv_lora = (config.hidden_size / self.kv_lora_rank) ** 0.5      def forward(         self,         h...

[View in documentation](modular_longcat_flash.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_longcat_flash.py_docs.md)

### `layer_idx`

Occurrences: 12

Context: ...pseekV3Attention):     def __init__(self, config, layer_idx: int):         super().__init__(config, layer_idx...

[View in documentation](modular_longcat_flash.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ......cache_utils import Cache, DynamicCache from ...masking_utils import create_causal_mask from ...modeling_flash_...

[View in documentation](modular_longcat_flash.py_docs.md)

### `mla_scale_kv_lora`

Occurrences: 2

Context: ...dden_size / self.q_lora_rank) ** 0.5         self.mla_scale_kv_lora = (config.hidden_size / self.kv_lora_rank) ** 0.5...

[View in documentation](modular_longcat_flash.py_docs.md)

### `mla_scale_q_lora`

Occurrences: 3

Context: ...super().__init__(config, layer_idx)          self.mla_scale_q_lora = (config.hidden_size / self.q_lora_rank) ** 0.5 ...

[View in documentation](modular_longcat_flash.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modular_longcat_flash.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modular_longcat_flash.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_u...

[View in documentation](modular_longcat_flash.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ng_outputs import BaseModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modular_longcat_flash.py_docs.md)

### `moe_intermediate_size`

Occurrences: 1

Context: ...es   # remap config key expert_ffn_hidden_size -> moe_intermediate_size class LongcatFlashMoE(nn.Module):     """     A m...

[View in documentation](modular_longcat_flash.py_docs.md)

### `moe_topk`

Occurrences: 2

Context: ... else intermediate_size   # TODO remap config key moe_topk -> num_experts_per_tok class LongcatFlashTopkRout...

[View in documentation](modular_longcat_flash.py_docs.md)

### `n_group`

Occurrences: 1

Context: ...        super().__init__(config)         del self.n_group         del self.topk_group         del self.weig...

[View in documentation](modular_longcat_flash.py_docs.md)

### `n_routed_experts`

Occurrences: 6

Context: ...        self.top_k = config.moe_topk         self.n_routed_experts = config.n_routed_experts + (config.zero_expert_n...

[View in documentation](modular_longcat_flash.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...outed_experts, bias=self.router_bias)      @torch.no_grad()     def get_topk_indices(self, scores):        ...

[View in documentation](modular_longcat_flash.py_docs.md)

### `norm_topk_prob`

Occurrences: 1

Context: ...pk_group         del self.weight         del self.norm_topk_prob          self.top_k = config.moe_topk         sel...

[View in documentation](modular_longcat_flash.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...t_mask = torch.nn.functional.one_hot(top_k_index, num_classes=self.total_experts).permute(2, 1, 0)          exp...

[View in documentation](modular_longcat_flash.py_docs.md)

### `num_experts_per_tok`

Occurrences: 1

Context: ...ediate_size   # TODO remap config key moe_topk -> num_experts_per_tok class LongcatFlashTopkRouter(DeepseekV3TopkRouter...

[View in documentation](modular_longcat_flash.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...ad_dim is not directly used)          self.config.num_hidden_layers = 2 * config.num_layers         self.norm = Longc...

[View in documentation](modular_longcat_flash.py_docs.md)

### `num_layers`

Occurrences: 3

Context: ...(config, layer_idx) for layer_idx in range(config.num_layers)]         )         # Each layer above has 2 subl...

[View in documentation](modular_longcat_flash.py_docs.md)

### `num_routed_experts`

Occurrences: 5

Context: ...elf.hidden_size = config.hidden_size         self.num_routed_experts = config.n_routed_experts         self.zero_exper...

[View in documentation](modular_longcat_flash.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...ngth, -1).contiguous()         attn_output = self.o_proj(attn_output)         return attn_output, attn_wei...

[View in documentation](modular_longcat_flash.py_docs.md)

### `one_hot`

Occurrences: 1

Context: ...states          expert_mask = torch.nn.functional.one_hot(top_k_index, num_classes=self.total_experts).perm...

[View in documentation](modular_longcat_flash.py_docs.md)

### `orig_shape`

Occurrences: 2

Context: ...g)      def forward(self, hidden_states):         orig_shape = hidden_states.shape         topk_weights, topk_...

[View in documentation](modular_longcat_flash.py_docs.md)

### `past_key_values`

Occurrences: 20

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modular_longcat_flash.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_longcat_flash.py_docs.md)

### `position_embeddings`

Occurrences: 10

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_longcat_flash.py_docs.md)

### `position_ids`

Occurrences: 13

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_longcat_flash.py_docs.md)

### `post_attention_layernorm`

Occurrences: 3

Context: ...norm_eps) for _ in [0, 1]]         )         self.post_attention_layernorm = nn.ModuleList(             [LongcatFlashRMSNorm...

[View in documentation](modular_longcat_flash.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      def forward(         self,         input_i...

[View in documentation](modular_longcat_flash.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_longcat_flash.py_docs.md)

### `q_a_layernorm`

Occurrences: 1

Context: ...ies as well         q_states = self.q_b_proj(self.q_a_layernorm(self.q_a_proj(hidden_states)))         q_states =...

[View in documentation](modular_longcat_flash.py_docs.md)

### `q_a_proj`

Occurrences: 1

Context: ... q_states = self.q_b_proj(self.q_a_layernorm(self.q_a_proj(hidden_states)))         q_states = q_states.view...

[View in documentation](modular_longcat_flash.py_docs.md)

### `q_b_proj`

Occurrences: 1

Context: ... lora for queries as well         q_states = self.q_b_proj(self.q_a_layernorm(self.q_a_proj(hidden_states)))...

[View in documentation](modular_longcat_flash.py_docs.md)

### `q_lora_rank`

Occurrences: 1

Context: ...elf.mla_scale_q_lora = (config.hidden_size / self.q_lora_rank) ** 0.5         self.mla_scale_kv_lora = (config....

[View in documentation](modular_longcat_flash.py_docs.md)

### `q_pass`

Occurrences: 4

Context: ..._states.view(query_shape).transpose(1, 2)         q_pass, q_rot = torch.split(q_states, [self.qk_nope_head...

[View in documentation](modular_longcat_flash.py_docs.md)

### `q_rot`

Occurrences: 6

Context: ...view(query_shape).transpose(1, 2)         q_pass, q_rot = torch.split(q_states, [self.qk_nope_head_dim, s...

[View in documentation](modular_longcat_flash.py_docs.md)

### `q_states`

Occurrences: 4

Context: ...# we always do a lora for queries as well         q_states = self.q_b_proj(self.q_a_layernorm(self.q_a_proj(...

[View in documentation](modular_longcat_flash.py_docs.md)

### `qk_head_dim`

Occurrences: 4

Context: ...  query_shape = (batch_size, seq_length, -1, self.qk_head_dim)         key_shape = (batch_size, seq_length, -1,...

[View in documentation](modular_longcat_flash.py_docs.md)

### `qk_nope_head_dim`

Occurrences: 3

Context: ...    key_shape = (batch_size, seq_length, -1, self.qk_nope_head_dim + self.v_head_dim)         # we always do a lora ...

[View in documentation](modular_longcat_flash.py_docs.md)

### `qk_rope_head_dim`

Occurrences: 3

Context: ...orch.split(q_states, [self.qk_nope_head_dim, self.qk_rope_head_dim], dim=-1)          compressed_kv = self.kv_a_proj...

[View in documentation](modular_longcat_flash.py_docs.md)

### `query_shape`

Occurrences: 2

Context: ...ze, seq_length = hidden_states.shape[:-1]         query_shape = (batch_size, seq_length, -1, self.qk_head_dim) ...

[View in documentation](modular_longcat_flash.py_docs.md)

### `query_states`

Occurrences: 2

Context: ...t = k_rot.expand(*k_pass.shape[:-1], -1)          query_states = torch.cat((q_pass, q_rot), dim=-1)         key_...

[View in documentation](modular_longcat_flash.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...actor = config.routed_scaling_factor         self.register_buffer("e_score_correction_bias", torch.zeros(self.n_rou...

[View in documentation](modular_longcat_flash.py_docs.md)

### `register_parameter`

Occurrences: 2

Context: ...ize)             )         else:             self.register_parameter("gate_up_proj", None)             self.register_p...

[View in documentation](modular_longcat_flash.py_docs.md)

### `rms_norm_eps`

Occurrences: 3

Context: ...ongcatFlashRMSNorm(config.hidden_size, eps=config.rms_norm_eps) for _ in [0, 1]]         )         self.post_att...

[View in documentation](modular_longcat_flash.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = LongcatFlashRotaryEmbedding(config=config)     ...

[View in documentation](modular_longcat_flash.py_docs.md)

### `routed_scaling_factor`

Occurrences: 3

Context: ...erts + (config.zero_expert_num or 0)         self.routed_scaling_factor = config.routed_scaling_factor         self.regis...

[View in documentation](modular_longcat_flash.py_docs.md)

### `router_bias`

Occurrences: 3

Context: ... torch.zeros(self.n_routed_experts))         self.router_bias = getattr(config, "router_bias", False)         s...

[View in documentation](modular_longcat_flash.py_docs.md)

### `router_logits`

Occurrences: 3

Context: ..._states.view(-1, self.config.hidden_size)         router_logits = F.linear(hidden_states.type(torch.float32), sel...

[View in documentation](modular_longcat_flash.py_docs.md)

### `scores_for_choice`

Occurrences: 2

Context: ...)     def get_topk_indices(self, scores):         scores_for_choice = scores.view(-1, self.n_routed_experts) + self.e...

[View in documentation](modular_longcat_flash.py_docs.md)

### `selection_idx`

Occurrences: 2

Context: ...t_idx = int(expert_idx_tensor.item())             selection_idx, token_idx = torch.where(expert_mask[expert_idx]....

[View in documentation](modular_longcat_flash.py_docs.md)

### `self_attn`

Occurrences: 3

Context: ... self.mlp = LongcatFlashMoE(config)          self.self_attn = nn.ModuleList([LongcatFlashMLA(config=config, l...

[View in documentation](modular_longcat_flash.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...tional[tuple[torch.Tensor]]]:         batch_size, seq_length = hidden_states.shape[:-1]         query_shape = ...

[View in documentation](modular_longcat_flash.py_docs.md)

### `shortcut_mlp_output`

Occurrences: 2

Context: ...st_attention_layernorm[0](hidden_states)          shortcut_mlp_output = self.mlp(hidden_states)         hidden_states =...

[View in documentation](modular_longcat_flash.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...atFlashConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["LongcatFlashDeco...

[View in documentation](modular_longcat_flash.py_docs.md)

### `token_idx`

Occurrences: 5

Context: ...ert_idx_tensor.item())             selection_idx, token_idx = torch.where(expert_mask[expert_idx].squeeze(0))...

[View in documentation](modular_longcat_flash.py_docs.md)

### `top_k`

Occurrences: 2

Context: ...ght         del self.norm_topk_prob          self.top_k = config.moe_topk         self.n_routed_experts =...

[View in documentation](modular_longcat_flash.py_docs.md)

### `top_k_index`

Occurrences: 3

Context: ...roj", None)      def forward(self, hidden_states, top_k_index, top_k_weights):         final_hidden_states = to...

[View in documentation](modular_longcat_flash.py_docs.md)

### `top_k_weights`

Occurrences: 2

Context: ...    def forward(self, hidden_states, top_k_index, top_k_weights):         final_hidden_states = torch.zeros_like(...

[View in documentation](modular_longcat_flash.py_docs.md)

### `topk_group`

Occurrences: 1

Context: ...config)         del self.n_group         del self.topk_group         del self.weight         del self.norm_top...

[View in documentation](modular_longcat_flash.py_docs.md)

### `topk_indices`

Occurrences: 7

Context: ...self.e_score_correction_bias.unsqueeze(0)         topk_indices = torch.topk(scores_for_choice, k=self.top_k, dim...

[View in documentation](modular_longcat_flash.py_docs.md)

### `topk_weights`

Occurrences: 6

Context: ...k_indices = self.get_topk_indices(scores)         topk_weights = scores.gather(1, topk_indices)         topk_wei...

[View in documentation](modular_longcat_flash.py_docs.md)

### `torch`

Occurrences: 43

Context: ...port Callable from typing import Optional  import torch import torch.nn.functional as F from torch import...

[View in documentation](modular_longcat_flash.py_docs.md)

### `torch.nn.functional`

Occurrences: 2

Context: ... from typing import Optional  import torch import torch.nn.functional as F from torch import nn  from ... import initia...

[View in documentation](modular_longcat_flash.py_docs.md)

### `total_experts`

Occurrences: 3

Context: ...rt_num = config.zero_expert_num or 0         self.total_experts = self.num_routed_experts + self.zero_expert_num ...

[View in documentation](modular_longcat_flash.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense.  from collections.abc import Callable from typing import Optional  import torch import torch.nn.fun...

[View in documentation](modular_longcat_flash.py_docs.md)

### `use_cache`

Occurrences: 7

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modular_longcat_flash.py_docs.md)

### `v_head_dim`

Occurrences: 6

Context: ...ize, seq_length, -1, self.qk_nope_head_dim + self.v_head_dim)         # we always do a lora for queries as wel...

[View in documentation](modular_longcat_flash.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...).view(key_shape).transpose(1, 2)         k_pass, value_states = torch.split(k_pass, [self.qk_nope_head_dim, sel...

[View in documentation](modular_longcat_flash.py_docs.md)

### `zero_expert_num`

Occurrences: 4

Context: ...outed_experts = config.n_routed_experts + (config.zero_expert_num or 0)         self.routed_scaling_factor = config...

[View in documentation](modular_longcat_flash.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...p_k_weights):         final_hidden_states = torch.zeros_like(hidden_states)         if top_k_index.numel() == ...

[View in documentation](modular_longcat_flash.py_docs.md)

