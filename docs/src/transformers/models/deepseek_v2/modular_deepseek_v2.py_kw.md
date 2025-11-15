# Keywords: modular_deepseek_v2.py

**File**: `src/transformers/models/deepseek_v2/modular_deepseek_v2.py`
**Keywords extracted**: 169

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...utils import logging fro...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...initialization as init from ...cache_utils import Cache from ...modeling_rope_utils import RopeParameters...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...s under the License.  from collections.abc import Callable from typing import Optional  import torch import ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `DeepSeek`

Occurrences: 6

Context: ... [`DeepseekV2Model`]. It is used to instantiate a DeepSeek     model according to the specified arguments, d...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `DeepseekV2Attention`

Occurrences: 2

Context: ...tention_scaling          return freqs_cis   class DeepseekV2Attention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `DeepseekV2Config`

Occurrences: 8

Context: ...s   logger = logging.get_logger(__name__)   class DeepseekV2Config(LlamaConfig):     r"""     This is the configurat...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `DeepseekV2DecoderLayer`

Occurrences: 1

Context: ...         return attn_output, attn_weights   class DeepseekV2DecoderLayer(LlamaDecoderLayer):     def __init__(self, config...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `DeepseekV2Experts`

Occurrences: 2

Context: ...(3).type_as(xk)     return xq_out, xk_out   class DeepseekV2Experts(Qwen2MoeExperts):     def __init__(self, config):...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `DeepseekV2ForCausalLM`

Occurrences: 2

Context: ...ass DeepseekV2Model(LlamaModel):     pass   class DeepseekV2ForCausalLM(LlamaForCausalLM):     pass   class DeepseekV2For...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `DeepseekV2ForSequenceClassification`

Occurrences: 2

Context: ...V2ForCausalLM(LlamaForCausalLM):     pass   class DeepseekV2ForSequenceClassification(LlamaForSequenceClassification):     pass   __all...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `DeepseekV2MLP`

Occurrences: 3

Context: ..._shared_experts             self.shared_experts = DeepseekV2MLP(config=config, intermediate_size=intermediate_siz...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `DeepseekV2Model`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`DeepseekV2Model`]. It is used to instantiate a DeepSeek     model...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `DeepseekV2Moe`

Occurrences: 3

Context: ...elf.num_experts = config.n_routed_experts   class DeepseekV2Moe(nn.Module):     def __init__(self, config: Deepse...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `DeepseekV2PreTrainedModel`

Occurrences: 2

Context: ...fig.hidden_size, eps=config.rms_norm_eps)   class DeepseekV2PreTrainedModel(LlamaPreTrainedModel):     _can_compile_fullgraph...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `DeepseekV2RMSNorm`

Occurrences: 5

Context: ...diate_size is None else intermediate_size   class DeepseekV2RMSNorm(LlamaRMSNorm):     pass   class DeepseekV2RotaryE...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `DeepseekV2RotaryEmbedding`

Occurrences: 1

Context: ...DeepseekV2RMSNorm(LlamaRMSNorm):     pass   class DeepseekV2RotaryEmbedding(LlamaRotaryEmbedding):     @torch.no_grad()     @...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `LlamaConfig`

Occurrences: 2

Context: ...t logging from ..llama.configuration_llama import LlamaConfig from ..llama.modeling_llama import (     LlamaDec...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 2

Context: ...maConfig from ..llama.modeling_llama import (     LlamaDecoderLayer,     LlamaForCausalLM,     LlamaForSequenceClassi...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `LlamaForSequenceClassification`

Occurrences: 2

Context: ...     LlamaDecoderLayer,     LlamaForCausalLM,     LlamaForSequenceClassification,     LlamaMLP,     LlamaModel,     LlamaPreTraine...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `LlamaModel`

Occurrences: 2

Context: ...LlamaForSequenceClassification,     LlamaMLP,     LlamaModel,     LlamaPreTrainedModel,     LlamaRMSNorm,     ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `LlamaPreTrainedModel`

Occurrences: 2

Context: ...Classification,     LlamaMLP,     LlamaModel,     LlamaPreTrainedModel,     LlamaRMSNorm,     LlamaRotaryEmbedding,     ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 2

Context: ...,     LlamaPreTrainedModel,     LlamaRMSNorm,     LlamaRotaryEmbedding,     eager_attention_forward, ) from ..qwen2_moe....

[View in documentation](modular_deepseek_v2.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         position_embeddings: Optional[tu...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `Optional`

Occurrences: 42

Context: ...ollections.abc import Callable from typing import Optional  import torch import torch.nn.functional as F fro...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...-Lite").     Configuration objects inherit from [`PreTrainedConfig`] and can be used to control the model outputs. R...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...utils import logging from ..llama.configu...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `Qwen2MoeExperts`

Occurrences: 2

Context: ...ard, ) from ..qwen2_moe.modeling_qwen2_moe import Qwen2MoeExperts   logger = logging.get_logger(__name__)   class D...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...s import Cache from ...modeling_rope_utils import RopeParameters, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `__init__`

Occurrences: 12

Context: ...gnore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...e_fullgraph = False      @torch.no_grad()     def _init_weights(self, module):         PreTrainedModel._init_weig...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `apply_rotary_emb`

Occurrences: 2

Context: ...pe_head_dim         del self.pretraining_tp   def apply_rotary_emb(     xq: torch.Tensor,     xk: torch.Tensor,     ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `attention_bias`

Occurrences: 5

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...[0, self.qk_head_dim - self.v_head_dim])          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `attention_scaling`

Occurrences: 1

Context: ...entation             freqs_cis = freqs_cis * self.attention_scaling          return freqs_cis   class DeepseekV2Atten...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `attn_output`

Occurrences: 8

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...     >>> print(model.config)     ```     """      base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...e_tokens_to_experts(self, router_logits):         batch_size, seq_len, hidden_dim = router_logits.shape       ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `bos_token_id`

Occurrences: 2

Context: ...optional*):             Padding token ID.         bos_token_id (`int`, *optional*, defaults to 1):             B...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"cache_position": cache_position}             ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `cache_position`

Occurrences: 4

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...n  from ... import initialization as init from ...cache_utils import Cache from ...modeling_rope_utils import R...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections.abc import Callable from typing import Optional  impo...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `compressed_kv`

Occurrences: 2

Context: ...ead_dim, self.qk_rope_head_dim], dim=-1)          compressed_kv = self.kv_a_proj_with_mqa(hidden_states)         ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `configuration_llama`

Occurrences: 1

Context: ...edModel from ...utils import logging from ..llama.configuration_llama import LlamaConfig from ..llama.modeling_llama im...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...p.gate_up_proj": "colwise",         "layers.*.mlp.down_proj": "rowwise",     }      model_type = "deepseek_v2...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...,     LlamaRMSNorm,     LlamaRotaryEmbedding,     eager_attention_forward, ) from ..qwen2_moe.modeling_qwen2_moe import Qwe...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...          Beginning-of-sequence token ID.         eos_token_id (`int`, *optional*, defaults to 2):             E...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `first_k_dense_replace`

Occurrences: 5

Context: ...her to use a bias term in the MLP layers.         first_k_dense_replace (`int`, *optional*, defaults to 0):             N...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `forward`

Occurrences: 3

Context: ...ht)         return topk_idx, topk_weight      def forward(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `freqs_cis`

Occurrences: 9

Context: ...(     xq: torch.Tensor,     xk: torch.Tensor,     freqs_cis: torch.Tensor, ) -> tuple[torch.Tensor, torch.Ten...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `gate_up_proj`

Occurrences: 1

Context: ...lf_attn.o_proj": "rowwise",         "layers.*.mlp.gate_up_proj": "colwise",         "layers.*.mlp.down_proj": "r...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...en2_moe import Qwen2MoeExperts   logger = logging.get_logger(__name__)   class DeepseekV2Config(LlamaConfig): ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `group_idx`

Occurrences: 2

Context: ...elf.num_group, -1).max(dim=-1).values             group_idx = torch.topk(group_scores, k=self.topk_group, dim...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `group_limited_greedy`

Occurrences: 1

Context: ..., sorted=False)         elif self.topk_method == "group_limited_greedy":             group_scores = router_logits.view(b...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `group_mask`

Occurrences: 3

Context: ....topk_group, dim=-1, sorted=False)[1]             group_mask = torch.zeros_like(group_scores)             grou...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `group_scores`

Occurrences: 3

Context: ...opk_method == "group_limited_greedy":             group_scores = router_logits.view(batch_size * seq_len, self.n...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `head_dim`

Occurrences: 3

Context: ...         super().__init__(**kwargs)          self.head_dim = qk_rope_head_dim         del self.pretraining_t...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ... Attention (MQA). Otherwise, GQA is used.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `hidden_dim`

Occurrences: 2

Context: ...elf, router_logits):         batch_size, seq_len, hidden_dim = router_logits.shape         router_logits = rou...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `hidden_size`

Occurrences: 16

Context: ... passed when calling [`DeepseekV2Model`].         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `hidden_states`

Occurrences: 17

Context: ...turn topk_idx, topk_weight      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         residuals...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...tional as F from torch import nn  from ... import initialization as init from ...cache_utils import Cache from ......

[View in documentation](modular_deepseek_v2.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `input_ids` passed when calling [`DeepseekV2Model`].        ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ..._replace else DeepseekV2MLP(config)          self.input_layernorm = DeepseekV2RMSNorm(config.hidden_size, eps=confi...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `intermediate_size`

Occurrences: 10

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 11008):          ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `inv_freq`

Occurrences: 1

Context: ..., position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(position_ids.shape[...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...heads // config.num_key_value_heads          self.is_causal = True          if self.q_lora_rank is None:     ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `k_nope`

Occurrences: 7

Context: ... = self.kv_a_proj_with_mqa(hidden_states)         k_nope, k_pe = torch.split(compressed_kv, [self.kv_lora_...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `k_pe`

Occurrences: 8

Context: ...kv_a_proj_with_mqa(hidden_states)         k_nope, k_pe = torch.split(compressed_kv, [self.kv_lora_rank, ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `key_shape`

Occurrences: 2

Context: ...h_size, seq_length, -1, self.qk_head_dim)         key_shape = (batch_size, seq_length, -1, self.qk_nope_head_...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `key_states`

Occurrences: 4

Context: ...tates = torch.cat((q_nope, q_pe), dim=-1)         key_states = torch.cat((k_nope, k_pe), dim=-1)          if p...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...wwise",     }      model_type = "deepseek_v2"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `kv_a_layernorm`

Occurrences: 2

Context: ...ias=config.attention_bias,         )         self.kv_a_layernorm = DeepseekV2RMSNorm(config.kv_lora_rank)         ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `kv_a_proj_with_mqa`

Occurrences: 2

Context: ...ads * self.qk_head_dim, bias=False)          self.kv_a_proj_with_mqa = nn.Linear(             self.hidden_size,       ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `kv_b_proj`

Occurrences: 3

Context: ...q_b_proj": "colwise",         "layers.*.self_attn.kv_b_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `kv_lora_rank`

Occurrences: 10

Context: ...ow layers before switching to MoE layers.         kv_lora_rank (`int`, *optional*, defaults to 512):            ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `layer_idx`

Occurrences: 9

Context: ...     def __init__(self, config: DeepseekV2Config, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `logging`

Occurrences: 2

Context: ...N_FUNCTIONS, PreTrainedModel from ...utils import logging from ..llama.configuration_llama import LlamaConf...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...         )             tmp_scores = router_logits.masked_fill(~score_mask.bool(), 0.0)             topk_weight,...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 2048):           ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `mlp_bias`

Occurrences: 2

Context: ...probability applied to attention weights.         mlp_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...  "layers.*.mlp.down_proj": "rowwise",     }      model_type = "deepseek_v2"     keys_to_ignore_at_inference =...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...nfiguration_llama import LlamaConfig from ..llama.modeling_llama import (     LlamaDecoderLayer,     LlamaForCausa...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ... as init from ...cache_utils import Cache from ...modeling_rope_utils import RopeParameters, dynamic_rope_update from ....

[View in documentation](modular_deepseek_v2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...mport RopeParameters, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `moe_intermediate_size`

Occurrences: 5

Context: ...the model behaves as a dense Transformer.         moe_intermediate_size (`int`, *optional*, defaults to 1407):           ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `n_group`

Occurrences: 5

Context: ...head while maintaining model performance.         n_group (`int`, *optional*):             Number of groups...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `n_routed_experts`

Occurrences: 6

Context: ...     Number of groups for routed experts.         n_routed_experts (`int`, *optional*, defaults to 64):             ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `n_shared_experts`

Occurrences: 6

Context: ...d experts (None indicates a dense model).         n_shared_experts (`int`, *optional*, defaults to 2):             N...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...RotaryEmbedding(LlamaRotaryEmbedding):     @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `num_experts`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.num_experts = config.n_routed_experts   class DeepseekV2Moe(n...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `num_experts_per_tok`

Occurrences: 5

Context: ...alue projections in the attention layers.         num_experts_per_tok (`int`, *optional*):             The number of ex...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `num_group`

Occurrences: 4

Context: ...elf.topk_method = config.topk_method         self.num_group = config.n_group         self.top_k = config.num_...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `num_heads`

Occurrences: 5

Context: ...elf.hidden_size = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `num_key_value_groups`

Occurrences: 1

Context: ...e_head_dim + config.qk_rope_head_dim         self.num_key_value_groups = config.num_attention_heads // config.num_key_va...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `num_key_value_heads`

Occurrences: 5

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*):             The number of ke...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `o_proj`

Occurrences: 3

Context: ...v_b_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate_up_proj":...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...e(1, 2)             freqs_cis = torch.polar(torch.ones_like(freqs), freqs)  # Convert to complex representati...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `orig_shape`

Occurrences: 2

Context: ...Tensor:         residuals = hidden_states         orig_shape = hidden_states.shape         router_logits = nn....

[View in documentation](modular_deepseek_v2.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...ions (useful for inference optimization).         pad_token_id (`int`, *optional*):             Padding token ID...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `past_key_values`

Occurrences: 4

Context: ..."deepseek_v2"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...ition: Optional[torch.LongTensor] = None,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `position_ids`

Occurrences: 4

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...at().expand(position_ids.shape[0], -1, 1)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = DeepseekV2RMSNorm(config.hidden_size, eps=confi...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `pretraining_tp`

Occurrences: 1

Context: ...self.head_dim = qk_rope_head_dim         del self.pretraining_tp   def apply_rotary_emb(     xq: torch.Tensor,    ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `q_a_layernorm`

Occurrences: 2

Context: ...ank, bias=config.attention_bias)             self.q_a_layernorm = DeepseekV2RMSNorm(config.q_lora_rank)          ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `q_a_proj`

Occurrences: 3

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.q_a_proj": "colwise",         "layers.*.self_attn.q_b_proj...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `q_b_proj`

Occurrences: 3

Context: ...q_a_proj": "colwise",         "layers.*.self_attn.q_b_proj": "colwise",         "layers.*.self_attn.kv_b_pro...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `q_lora_rank`

Occurrences: 11

Context: ... decomposition for key-value projections.         q_lora_rank (`int`, *optional*, defaults to 1536):           ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `q_nope`

Occurrences: 2

Context: ...  q = q.view(query_shape).transpose(1, 2)         q_nope, q_pe = torch.split(q, [self.qk_nope_head_dim, se...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `q_pe`

Occurrences: 5

Context: ...view(query_shape).transpose(1, 2)         q_nope, q_pe = torch.split(q, [self.qk_nope_head_dim, self.qk_...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.q_a_proj...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `qk_head_dim`

Occurrences: 9

Context: ...e_head_dim = config.qk_nope_head_dim         self.qk_head_dim = config.qk_nope_head_dim + config.qk_rope_head_d...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `qk_nope_head_dim`

Occurrences: 10

Context: ...d experts (None indicates a dense model).         qk_nope_head_dim (`int`, *optional*, defaults to 128):            ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `qk_rope_head_dim`

Occurrences: 13

Context: ...NOPE (Neural Operator Position Encoding).         qk_rope_head_dim (`int`, *optional*, defaults to 64):             ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `query_shape`

Occurrences: 2

Context: ...ze, seq_length = hidden_states.shape[:-1]         query_shape = (batch_size, seq_length, -1, self.qk_head_dim) ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `query_states`

Occurrences: 2

Context: ..._pe = k_pe.expand(*k_nope.shape[:-1], -1)         query_states = torch.cat((q_nope, q_pe), dim=-1)         key_s...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ether to tie input and output embeddings.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `route_tokens_to_experts`

Occurrences: 2

Context: ...     self.topk_group = config.topk_group      def route_tokens_to_experts(self, router_logits):         batch_size, seq_len...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `routed_scaling_factor`

Occurrences: 7

Context: ...nsion for QK projections when using RoPE.         routed_scaling_factor (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `router_logits`

Occurrences: 12

Context: ...topk_group      def route_tokens_to_experts(self, router_logits):         batch_size, seq_len, hidden_dim = route...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `score_mask`

Occurrences: 2

Context: ... group_mask.scatter_(1, group_idx, 1)             score_mask = (                 group_mask.unsqueeze(-1)     ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `self_attn`

Occurrences: 6

Context: ..."""      base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.q...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...xk.shape[:-1], -1, 2))      # Broadcast to [1, 1, seq_len, dim // 2]     freqs_cis = freqs_cis.unsqueeze(1)...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...tional[tuple[torch.Tensor]]]:         batch_size, seq_length = hidden_states.shape[:-1]         query_shape = ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `shared_experts`

Occurrences: 2

Context: ...e_size * config.n_shared_experts             self.shared_experts = DeepseekV2MLP(config=config, intermediate_size=...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `tie_word_embeddings`

Occurrences: 2

Context: ...2):             End-of-sequence token ID.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `tmp_scores`

Occurrences: 2

Context: ...tch_size * seq_len, -1)             )             tmp_scores = router_logits.masked_fill(~score_mask.bool(), 0...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `top_k`

Occurrences: 3

Context: ...     self.num_group = config.n_group         self.top_k = config.num_experts_per_tok         self.topk_gr...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `topk_group`

Occurrences: 7

Context: ... factor for routed experts in MoE models.         topk_group (`int`, *optional*):             Number of select...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `topk_idx`

Occurrences: 4

Context: ...topk_method == "greedy":             topk_weight, topk_idx = torch.topk(router_logits, k=self.top_k, dim=-1,...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `topk_indices`

Occurrences: 2

Context: ...2), self.gate.weight.type(torch.float32))         topk_indices, topk_weights = self.route_tokens_to_experts(rout...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `topk_method`

Occurrences: 8

Context: ...ed groups per token for expert selection.         topk_method (`str`, *optional*, defaults to `"greedy"`):     ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `topk_weight`

Occurrences: 7

Context: ...     if self.topk_method == "greedy":             topk_weight, topk_idx = torch.topk(router_logits, k=self.top_...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `topk_weights`

Occurrences: 2

Context: ...weight.type(torch.float32))         topk_indices, topk_weights = self.route_tokens_to_experts(router_logits)    ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `torch`

Occurrences: 41

Context: ...port Callable from typing import Optional  import torch import torch.nn.functional as F from torch import...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ... from typing import Optional  import torch import torch.nn.functional as F from torch import nn  from ... import initia...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...rts) representations.      ```python     >>> from transformers import DeepseekV2Model, DeepseekV2Config     >>> ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `type_as`

Occurrences: 2

Context: ... = torch.view_as_real(xq_ * freqs_cis).flatten(3).type_as(xq)     xk_out = torch.view_as_real(xk_ * freqs_c...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense.  from collections.abc import Callable from typing import Optional  import torch import torch.nn.fun...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...lue used by the RMS normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `v_head_dim`

Occurrences: 14

Context: ...p-k experts in the routed gate mechanism.         v_head_dim (`int`, *optional*, defaults to 128):            ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...).view(key_shape).transpose(1, 2)         k_nope, value_states = torch.split(k_nope, [self.qk_nope_head_dim, sel...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `view_as_complex`

Occurrences: 2

Context: ...uple[torch.Tensor, torch.Tensor]:     xq_ = torch.view_as_complex(xq.float().reshape(*xq.shape[:-1], -1, 2))     xk...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `view_as_real`

Occurrences: 2

Context: ...s.unsqueeze(1).to(xq_.device)      xq_out = torch.view_as_real(xq_ * freqs_cis).flatten(3).type_as(xq)     xk_ou...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 32000):          ...

[View in documentation](modular_deepseek_v2.py_docs.md)

### `xk_out`

Occurrences: 2

Context: ..._real(xq_ * freqs_cis).flatten(3).type_as(xq)     xk_out = torch.view_as_real(xk_ * freqs_cis).flatten(3)....

[View in documentation](modular_deepseek_v2.py_docs.md)

### `xq_out`

Occurrences: 2

Context: ..._cis = freqs_cis.unsqueeze(1).to(xq_.device)      xq_out = torch.view_as_real(xq_ * freqs_cis).flatten(3)....

[View in documentation](modular_deepseek_v2.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ..., sorted=False)[1]             group_mask = torch.zeros_like(group_scores)             group_mask.scatter_(1, ...

[View in documentation](modular_deepseek_v2.py_docs.md)

