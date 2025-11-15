# Keywords: modular_deepseek_v3.py

**File**: `src/transformers/models/deepseek_v3/modular_deepseek_v3.py`
**Keywords extracted**: 154

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...TokenClassification from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...initialization as init from ...cache_utils import Cache from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...import math from collections.abc import Callable from typing import Optional  import torch import ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `DeepseekV3Attention`

Occurrences: 2

Context: ...s(residuals)         return hidden_states   class DeepseekV3Attention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `DeepseekV3Config`

Occurrences: 3

Context: ...wen2MoeMLP from .configuration_deepseek_v3 import DeepseekV3Config   logger = logging.get_logger(__name__)   class D...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `DeepseekV3DecoderLayer`

Occurrences: 1

Context: ...         return attn_output, attn_weights   class DeepseekV3DecoderLayer(LlamaDecoderLayer):     def __init__(self, config...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `DeepseekV3ForCausalLM`

Occurrences: 2

Context: ...oad_unexpected = [r"model\.layers\.61.*"]   class DeepseekV3ForCausalLM(LlamaForCausalLM):     pass   class DeepseekV3For...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `DeepseekV3ForSequenceClassification`

Occurrences: 2

Context: ...V3ForCausalLM(LlamaForCausalLM):     pass   class DeepseekV3ForSequenceClassification(GenericForSequenceClassification, DeepseekV3PreTr...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `DeepseekV3ForTokenClassification`

Occurrences: 2

Context: ...ion, DeepseekV3PreTrainedModel):     pass   class DeepseekV3ForTokenClassification(GenericForTokenClassification, DeepseekV3PreTrain...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `DeepseekV3MLP`

Occurrences: 3

Context: ...Embedding(LlamaRotaryEmbedding):     pass   class DeepseekV3MLP(Qwen2MoeMLP):     pass   def apply_rotary_pos_emb...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `DeepseekV3MoE`

Occurrences: 2

Context: ...lf.num_experts = config.num_local_experts   class DeepseekV3MoE(nn.Module):     """     A mixed expert module con...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `DeepseekV3Model`

Occurrences: 2

Context: ...n=0.0, std=self.config.initializer_range)   class DeepseekV3Model(LlamaModel):     _keys_to_ignore_on_load_unexpect...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `DeepseekV3NaiveMoe`

Occurrences: 2

Context: ...ch.float32))         return router_logits   class DeepseekV3NaiveMoe(MixtralExperts):     def __init__(self, config): ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `DeepseekV3PreTrainedModel`

Occurrences: 4

Context: ...fig.hidden_size, eps=config.rms_norm_eps)   class DeepseekV3PreTrainedModel(LlamaPreTrainedModel):     _can_compile_fullgraph...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `DeepseekV3RMSNorm`

Occurrences: 5

Context: ...g   logger = logging.get_logger(__name__)   class DeepseekV3RMSNorm(LlamaRMSNorm):     pass   class DeepseekV3RotaryE...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `DeepseekV3RotaryEmbedding`

Occurrences: 1

Context: ...DeepseekV3RMSNorm(LlamaRMSNorm):     pass   class DeepseekV3RotaryEmbedding(LlamaRotaryEmbedding):     pass   class DeepseekV...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `DeepseekV3TopkRouter`

Occurrences: 3

Context: ...turn 0.1 * mscale * math.log(scale) + 1.0   class DeepseekV3TopkRouter(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...che from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GenericForSequence...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `GenericForSequenceClassification`

Occurrences: 2

Context: ...ashAttentionKwargs from ...modeling_layers import GenericForSequenceClassification, GenericForTokenClassification from ...modeling_u...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `GenericForTokenClassification`

Occurrences: 2

Context: ...g_layers import GenericForSequenceClassification, GenericForTokenClassification from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 2

Context: ... logging from ..llama.modeling_llama import (     LlamaDecoderLayer,     LlamaForCausalLM,     LlamaModel,     LlamaP...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `LlamaModel`

Occurrences: 2

Context: ...     LlamaDecoderLayer,     LlamaForCausalLM,     LlamaModel,     LlamaPreTrainedModel,     LlamaRMSNorm,     ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `LlamaPreTrainedModel`

Occurrences: 2

Context: ...rLayer,     LlamaForCausalLM,     LlamaModel,     LlamaPreTrainedModel,     LlamaRMSNorm,     LlamaRotaryEmbedding,     ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 2

Context: ...,     LlamaPreTrainedModel,     LlamaRMSNorm,     LlamaRotaryEmbedding,     apply_rotary_pos_emb,     eager_attention_fo...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[FlashAttentionK...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `MixtralExperts`

Occurrences: 2

Context: ...te_half, ) from ..mixtral.modeling_mixtral import MixtralExperts from ..qwen2_moe.modeling_qwen2_moe import Qwen2M...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...ollections.abc import Callable from typing import Optional  import torch import torch.nn.functional as F fro...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `Qwen2MoeMLP`

Occurrences: 2

Context: ...xperts from ..qwen2_moe.modeling_qwen2_moe import Qwen2MoeMLP from .configuration_deepseek_v3 import DeepseekV3...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import logging from ..llama.modelin...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `__init__`

Occurrences: 10

Context: ...   class DeepseekV3TopkRouter(nn.Module):     def __init__(self, config):         super().__init__()        ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...e_fullgraph = False      @torch.no_grad()     def _init_weights(self, module):         PreTrainedModel._init_weig...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...,     LlamaRMSNorm,     LlamaRotaryEmbedding,     apply_rotary_pos_emb,     eager_attention_forward,     rotate_half, ) ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `apply_rotary_pos_emb_interleave`

Occurrences: 2

Context: ... class DeepseekV3MLP(Qwen2MoeMLP):     pass   def apply_rotary_pos_emb_interleave(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `attention_bias`

Occurrences: 3

Context: ...nfig.hidden_size, config.q_lora_rank, bias=config.attention_bias)             self.q_a_layernorm = DeepseekV3RMSNo...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ..._heads // config.num_key_value_heads         self.attention_dropout = config.attention_dropout         self.num_heads...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...[0, self.qk_head_dim - self.v_head_dim])          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...dings: tuple[torch.Tensor, torch.Tensor],         attention_mask: Optional[torch.Tensor],         past_key_values:...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `attn_output`

Occurrences: 8

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `cache_position`

Occurrences: 4

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...n  from ... import initialization as init from ...cache_utils import Cache from ...modeling_flash_attention_uti...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...import math from collections.abc import Callable from typing import Optional  impo...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `compressed_kv`

Occurrences: 2

Context: ...ead_dim, self.qk_rope_head_dim], dim=-1)          compressed_kv = self.kv_a_proj_with_mqa(hidden_states)         ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `e_score_correction_bias`

Occurrences: 2

Context: ...nfig.hidden_size)))         self.register_buffer("e_score_correction_bias", torch.zeros(self.n_routed_experts))      def fo...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...amaRotaryEmbedding,     apply_rotary_pos_emb,     eager_attention_forward,     rotate_half, ) from ..mixtral.modeling_mixtr...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `first_k_dense_replace`

Occurrences: 1

Context: ...er_idx=layer_idx)          if layer_idx >= config.first_k_dense_replace:             self.mlp = DeepseekV3MoE(config)    ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `forward`

Occurrences: 3

Context: ...as", torch.zeros(self.n_routed_experts))      def forward(self, hidden_states):         hidden_states = hid...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...eek_v3 import DeepseekV3Config   logger = logging.get_logger(__name__)   class DeepseekV3RMSNorm(LlamaRMSNorm)...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `group_idx`

Occurrences: 2

Context: ...-1)[0]             .sum(dim=-1)         )         group_idx = torch.topk(group_scores, k=self.topk_group, dim...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `group_mask`

Occurrences: 3

Context: ...self.topk_group, dim=-1, sorted=False)[1]         group_mask = torch.zeros_like(group_scores)         group_ma...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `group_scores`

Occurrences: 3

Context: ...ogits + self.gate.e_score_correction_bias         group_scores = (             router_logits_for_choice.view(-1,...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `head_dim`

Occurrences: 3

Context: ...osition_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the shape [ba...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ...ameter(torch.empty((self.n_routed_experts, config.hidden_size)))         self.register_buffer("e_score_correcti...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `hidden_states`

Occurrences: 21

Context: ...os(self.n_routed_experts))      def forward(self, hidden_states):         hidden_states = hidden_states.view(-1, ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...tional as F from torch import nn  from ... import initialization as init from ...cache_utils import Cache from ......

[View in documentation](modular_deepseek_v3.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)   class DeepseekV3Model(LlamaModel):     _keys_t...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...   self.mlp = DeepseekV3MLP(config)          self.input_layernorm = DeepseekV3RMSNorm(config.hidden_size, eps=confi...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...perts = DeepseekV3MLP(             config=config, intermediate_size=config.moe_intermediate_size * config.n_shared_ex...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...lf.qk_head_dim = config.qk_head_dim          self.is_causal = True         if self.q_lora_rank is None:      ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `k_pass`

Occurrences: 7

Context: ... = self.kv_a_proj_with_mqa(hidden_states)         k_pass, k_rot = torch.split(compressed_kv, [self.kv_lora...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `k_rot`

Occurrences: 10

Context: ...kv_a_proj_with_mqa(hidden_states)         k_pass, k_rot = torch.split(compressed_kv, [self.kv_lora_rank, ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `key_shape`

Occurrences: 2

Context: ...h_size, seq_length, -1, self.qk_head_dim)         key_shape = (batch_size, seq_length, -1, self.qk_nope_head_...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `key_states`

Occurrences: 4

Context: ...ates = torch.cat((q_pass, q_rot), dim=-1)         key_states = torch.cat((k_pass, k_rot), dim=-1)          if ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `kv_a_layernorm`

Occurrences: 2

Context: ...ias=config.attention_bias,         )         self.kv_a_layernorm = DeepseekV3RMSNorm(self.kv_lora_rank)         se...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `kv_a_proj_with_mqa`

Occurrences: 2

Context: ...ads * self.qk_head_dim, bias=False)          self.kv_a_proj_with_mqa = nn.Linear(             config.hidden_size,     ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `kv_b_proj`

Occurrences: 2

Context: ...DeepseekV3RMSNorm(self.kv_lora_rank)         self.kv_b_proj = nn.Linear(             self.kv_lora_rank,      ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `kv_lora_rank`

Occurrences: 6

Context: ...e_head_dim = config.qk_rope_head_dim         self.kv_lora_rank = config.kv_lora_rank         self.v_head_dim = c...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `layer_idx`

Occurrences: 8

Context: ...     def __init__(self, config: DeepseekV3Config, layer_idx: int):         super().__init__()         self.co...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import logging from ..llama.modeling_llama import (     LlamaDec...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...     scores_for_choice = router_logits_for_choice.masked_fill(~score_mask.bool(), 0.0)         topk_indices = t...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `math`

Occurrences: 2

Context: ...import math from collections.abc import Callable from typing ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ... as init from ...cache_utils import Cache from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GenericForSequenceClassification, GenericF...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ... Unpack from ...utils import logging from ..llama.modeling_llama import (     LlamaDecoderLayer,     LlamaForCausa...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `modeling_mixtral`

Occurrences: 1

Context: ...ention_forward,     rotate_half, ) from ..mixtral.modeling_mixtral import MixtralExperts from ..qwen2_moe.modeling_q...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...sification, GenericForTokenClassification from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `moe_intermediate_size`

Occurrences: 1

Context: ...          config=config, intermediate_size=config.moe_intermediate_size * config.n_shared_experts         )         self....

[View in documentation](modular_deepseek_v3.py_docs.md)

### `mscale_all_dim`

Occurrences: 4

Context: ..."rope_type", "default") != "default":             mscale_all_dim = self.config.rope_parameters.get("mscale_all_dim...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `n_group`

Occurrences: 6

Context: ...ed_experts = config.n_routed_experts         self.n_group = config.n_group         self.topk_group = config...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `n_routed_experts`

Occurrences: 9

Context: ...nit__()         self.config = config         self.n_routed_experts = config.n_routed_experts          self.weight = ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `n_shared_experts`

Occurrences: 1

Context: ...ediate_size=config.moe_intermediate_size * config.n_shared_experts         )         self.n_routed_experts = config....

[View in documentation](modular_deepseek_v3.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...):     _can_compile_fullgraph = False      @torch.no_grad()     def _init_weights(self, module):         Pr...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `norm_topk_prob`

Occurrences: 3

Context: ... self.topk_group = config.topk_group         self.norm_topk_prob = config.norm_topk_prob         self.routed_scali...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...er_idx         self.num_key_value_groups = config.num_attention_heads // config.num_key_value_heads         self.attent...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `num_experts`

Occurrences: 1

Context: ...g):         super().__init__(config)         self.num_experts = config.num_local_experts   class DeepseekV3MoE(...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `num_experts_per_tok`

Occurrences: 1

Context: ...routed_scaling_factor         self.top_k = config.num_experts_per_tok      def route_tokens_to_experts(self, router_log...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `num_heads`

Occurrences: 5

Context: ...n_dropout = config.attention_dropout         self.num_heads = config.num_attention_heads          self.q_lora...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `num_key_value_groups`

Occurrences: 1

Context: ...g         self.layer_idx = layer_idx         self.num_key_value_groups = config.num_attention_heads // config.num_key_va...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...lue_groups = config.num_attention_heads // config.num_key_value_heads         self.attention_dropout = config.attention...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `num_local_experts`

Occurrences: 1

Context: ..._init__(config)         self.num_experts = config.num_local_experts   class DeepseekV3MoE(nn.Module):     """     A m...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...,             bias=False,         )          self.o_proj = nn.Linear(             self.num_heads * self.v_...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `orig_shape`

Occurrences: 2

Context: ...tates):         residuals = hidden_states         orig_shape = hidden_states.shape         router_logits = sel...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `past_key_values`

Occurrences: 3

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `position_ids`

Occurrences: 8

Context: ...f apply_rotary_pos_emb_interleave(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     r"""     TODO let's j...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = DeepseekV3RMSNorm(config.hidden_size, eps=confi...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import logging from ....

[View in documentation](modular_deepseek_v3.py_docs.md)

### `q_a_layernorm`

Occurrences: 2

Context: ...ank, bias=config.attention_bias)             self.q_a_layernorm = DeepseekV3RMSNorm(config.q_lora_rank)          ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `q_a_proj`

Occurrences: 2

Context: ...d_dim, bias=False)         else:             self.q_a_proj = nn.Linear(config.hidden_size, config.q_lora_ran...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `q_b_proj`

Occurrences: 2

Context: ...eekV3RMSNorm(config.q_lora_rank)             self.q_b_proj = nn.Linear(config.q_lora_rank, self.num_heads * ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...// 2, 2).transpose(4, 3).reshape(b, h, s, d)      q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `q_lora_rank`

Occurrences: 7

Context: ..._heads = config.num_attention_heads          self.q_lora_rank = config.q_lora_rank         self.qk_rope_head_di...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `q_pass`

Occurrences: 2

Context: ..._states.view(query_shape).transpose(1, 2)         q_pass, q_rot = torch.split(q_states, [self.qk_nope_head...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...    if self.q_lora_rank is None:             self.q_proj = nn.Linear(config.hidden_size, self.num_heads * ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `q_rot`

Occurrences: 6

Context: ...view(query_shape).transpose(1, 2)         q_pass, q_rot = torch.split(q_states, [self.qk_nope_head_dim, s...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `q_states`

Occurrences: 5

Context: ...         if self.q_lora_rank is None:             q_states = self.q_proj(hidden_states)         else:       ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `qk_head_dim`

Occurrences: 9

Context: ...e_head_dim = config.qk_nope_head_dim         self.qk_head_dim = config.qk_head_dim          self.is_causal = Tr...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `qk_nope_head_dim`

Occurrences: 6

Context: ... self.v_head_dim = config.v_head_dim         self.qk_nope_head_dim = config.qk_nope_head_dim         self.qk_head_di...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `qk_rope_head_dim`

Occurrences: 6

Context: ...elf.q_lora_rank = config.q_lora_rank         self.qk_rope_head_dim = config.qk_rope_head_dim         self.kv_lora_ra...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `query_shape`

Occurrences: 2

Context: ...ze, seq_length = hidden_states.shape[:-1]         query_shape = (batch_size, seq_length, -1, self.qk_head_dim) ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `query_states`

Occurrences: 2

Context: ...t = k_rot.expand(*k_pass.shape[:-1], -1)          query_states = torch.cat((q_pass, q_rot), dim=-1)         key_...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...outed_experts, config.hidden_size)))         self.register_buffer("e_score_correction_bias", torch.zeros(self.n_rou...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `rms_norm_eps`

Occurrences: 2

Context: ... DeepseekV3RMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = Deepseek...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `rope_interleave`

Occurrences: 1

Context: ... sin = position_embeddings         if self.config.rope_interleave:  # support using interleaved weights for efficie...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `rope_parameters`

Occurrences: 3

Context: ...self.qk_head_dim ** (-0.5)         if self.config.rope_parameters.get("rope_type", "default") != "default":        ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `rope_type`

Occurrences: 1

Context: ...-0.5)         if self.config.rope_parameters.get("rope_type", "default") != "default":             mscale_all...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ..._rotary_pos_emb,     eager_attention_forward,     rotate_half, ) from ..mixtral.modeling_mixtral import Mixtral...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `route_tokens_to_experts`

Occurrences: 2

Context: ... self.top_k = config.num_experts_per_tok      def route_tokens_to_experts(self, router_logits):         router_logits = rou...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `routed_scaling_factor`

Occurrences: 3

Context: ...rm_topk_prob = config.norm_topk_prob         self.routed_scaling_factor = config.routed_scaling_factor         self.top_k...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `router_logits`

Occurrences: 9

Context: ..._states.view(-1, self.config.hidden_size)         router_logits = F.linear(hidden_states.type(torch.float32), sel...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `router_logits_for_choice`

Occurrences: 3

Context: ...  router_logits = router_logits.sigmoid()         router_logits_for_choice = router_logits + self.gate.e_score_correction_bi...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `scaling_factor`

Occurrences: 2

Context: ...e_parameters.get("mscale_all_dim", 0)             scaling_factor = self.config.rope_parameters["factor"]          ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `score_mask`

Occurrences: 2

Context: ...     group_mask.scatter_(1, group_idx, 1)         score_mask = (             group_mask.unsqueeze(-1)         ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `scores_for_choice`

Occurrences: 2

Context: ...hape(-1, self.n_routed_experts)         )         scores_for_choice = router_logits_for_choice.masked_fill(~score_mas...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ...lf.hidden_size = config.hidden_size          self.self_attn = DeepseekV3Attention(config=config, layer_idx=la...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...tional[tuple[torch.Tensor]]]:         batch_size, seq_length = hidden_states.shape[:-1]         query_shape = ...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `shared_experts`

Occurrences: 2

Context: ....gate = DeepseekV3TopkRouter(config)         self.shared_experts = DeepseekV3MLP(             config=config, inter...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `top_k`

Occurrences: 2

Context: ...actor = config.routed_scaling_factor         self.top_k = config.num_experts_per_tok      def route_token...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `topk_group`

Occurrences: 3

Context: ...       self.n_group = config.n_group         self.topk_group = config.topk_group         self.norm_topk_prob =...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `topk_indices`

Occurrences: 5

Context: ...oice.masked_fill(~score_mask.bool(), 0.0)         topk_indices = torch.topk(scores_for_choice, k=self.top_k, dim...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `topk_weights`

Occurrences: 8

Context: ...e, k=self.top_k, dim=-1, sorted=False)[1]         topk_weights = router_logits.gather(1, topk_indices)         i...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `torch`

Occurrences: 30

Context: ...port Callable from typing import Optional  import torch import torch.nn.functional as F from torch import...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ... from typing import Optional  import torch import torch.nn.functional as F from torch import nn  from ... import initia...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from typing import Optional  import torch import torch.nn.fun...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...emb_interleave(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     r"""     TODO let's just use the original...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `v_head_dim`

Occurrences: 10

Context: ...f.kv_lora_rank = config.kv_lora_rank         self.v_head_dim = config.v_head_dim         self.qk_nope_head_dim...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...).view(key_shape).transpose(1, 2)         k_pass, value_states = torch.split(k_pass, [self.qk_nope_head_dim, sel...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `yarn_get_mscale`

Occurrences: 2

Context: ..._half(k) * sin)     return q_embed, k_embed   def yarn_get_mscale(scale=1, mscale=1):     if scale <= 1:         re...

[View in documentation](modular_deepseek_v3.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...m=-1, sorted=False)[1]         group_mask = torch.zeros_like(group_scores)         group_mask.scatter_(1, grou...

[View in documentation](modular_deepseek_v3.py_docs.md)

