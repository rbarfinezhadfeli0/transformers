# Keywords: modular_hunyuan_v1_moe.py

**File**: `src/transformers/models/hunyuan_v1_moe/modular_hunyuan_v1_moe.py`
**Keywords extracted**: 99

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...t (     logging, )  from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...h import nn  from transformers.cache_utils import Cache from transformers.utils import (     logging, )  ...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...nYuanMoEV1 model."""  from collections.abc import Callable from typing import Optional  import torch import ...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...) 2025 THL A29 Limited, a Tencent company and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `HunYuanDenseV1RotaryEmbedding`

Occurrences: 2

Context: ...hunyuan_v1_dense.modeling_hunyuan_v1_dense import HunYuanDenseV1RotaryEmbedding from ..llama.modeling_llama import (     LlamaAtt...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `HunYuanMoEV1Attention`

Occurrences: 2

Context: ...diate_size, self.hidden_size, bias=False)   class HunYuanMoEV1Attention(LlamaAttention):     def __init__(self, config: H...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `HunYuanMoEV1Config`

Occurrences: 6

Context: ...Experts from .configuration_hunyuan_v1_moe import HunYuanMoEV1Config   logger = logging.get_logger(__name__)   class H...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `HunYuanMoEV1DecoderLayer`

Occurrences: 1

Context: ...n final_hidden_states + hidden_states_mlp   class HunYuanMoEV1DecoderLayer(LlamaDecoderLayer):     def __init__(self, config...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `HunYuanMoEV1Experts`

Occurrences: 2

Context: ...f.wg(hidden_states)         return logits   class HunYuanMoEV1Experts(MixtralExperts):     pass   class HunYuanMoEV1Moe...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `HunYuanMoEV1ForCausalLM`

Occurrences: 2

Context: ...s HunYuanMoEV1Model(LlamaModel):     pass   class HunYuanMoEV1ForCausalLM(LlamaForCausalLM):     pass   class HunYuanMoEV1F...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `HunYuanMoEV1ForSequenceClassification`

Occurrences: 2

Context: ...V1ForCausalLM(LlamaForCausalLM):     pass   class HunYuanMoEV1ForSequenceClassification(LlamaForSequenceClassification):     pass   __all...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `HunYuanMoEV1Gate`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class HunYuanMoEV1Gate(nn.Module):     def __init__(self, config: HunYua...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `HunYuanMoEV1MLP`

Occurrences: 2

Context: ...nYuanMoEV1RMSNorm(LlamaRMSNorm):     pass   class HunYuanMoEV1MLP(LlamaMLP):     def __init__(self, config: HunYuan...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `HunYuanMoEV1Model`

Occurrences: 2

Context: ...(HunYuanDenseV1RotaryEmbedding):     pass   class HunYuanMoEV1Model(LlamaModel):     pass   class HunYuanMoEV1ForCaus...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `HunYuanMoEV1Moe`

Occurrences: 2

Context: ...uanMoEV1Experts(MixtralExperts):     pass   class HunYuanMoEV1Moe(nn.Module):     def __init__(self, config: HunYua...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `HunYuanMoEV1PreTrainedModel`

Occurrences: 2

Context: ...m_eps)         self.layer_idx = layer_idx   class HunYuanMoEV1PreTrainedModel(LlamaPreTrainedModel):     _can_compile_fullgraph...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `HunYuanMoEV1RMSNorm`

Occurrences: 5

Context: ...g   logger = logging.get_logger(__name__)   class HunYuanMoEV1RMSNorm(LlamaRMSNorm):     pass   class HunYuanMoEV1MLP(L...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `HunYuanMoEV1RotaryEmbedding`

Occurrences: 1

Context: ...odel):     _can_compile_fullgraph = False   class HunYuanMoEV1RotaryEmbedding(HunYuanDenseV1RotaryEmbedding):     pass   class ...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ...mbedding from ..llama.modeling_llama import (     LlamaAttention,     LlamaDecoderLayer,     LlamaForCausalLM,    ...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 2

Context: ...a.modeling_llama import (     LlamaAttention,     LlamaDecoderLayer,     LlamaForCausalLM,     LlamaForSequenceClassi...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `LlamaForSequenceClassification`

Occurrences: 2

Context: ...     LlamaDecoderLayer,     LlamaForCausalLM,     LlamaForSequenceClassification,     LlamaMLP,     LlamaModel,     LlamaPreTraine...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `LlamaModel`

Occurrences: 2

Context: ...LlamaForSequenceClassification,     LlamaMLP,     LlamaModel,     LlamaPreTrainedModel,     LlamaRMSNorm,     ...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `LlamaPreTrainedModel`

Occurrences: 2

Context: ...Classification,     LlamaMLP,     LlamaModel,     LlamaPreTrainedModel,     LlamaRMSNorm,     apply_rotary_pos_emb,     ...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[TransformersKwa...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `MixtralExperts`

Occurrences: 2

Context: ...forward, ) from ..mixtral.modeling_mixtral import MixtralExperts from .configuration_hunyuan_v1_moe import HunYuan...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...ollections.abc import Callable from typing import Optional  import torch import torch.nn.functional as F fro...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch HunYuanMoEV1 model."""  from collections.abc impo...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs from ..hunyuan_v1_dense.modeling_hunyuan_v1_dense...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...TENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKwargs from ..hu...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `__init__`

Occurrences: 10

Context: ...  pass   class HunYuanMoEV1MLP(LlamaMLP):     def __init__(self, config: HunYuanMoEV1Config):         super(...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...,     LlamaPreTrainedModel,     LlamaRMSNorm,     apply_rotary_pos_emb,     eager_attention_forward, ) from ..mixtral.mo...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...       dropout=0.0 if not self.training else self.attention_dropout,             scaling=self.scaling,             **...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...dings: tuple[torch.Tensor, torch.Tensor],         attention_mask: Optional[torch.Tensor],         past_key_values:...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...en_states: torch.Tensor) -> torch.Tensor:         batch_size, sequence_length, hidden_dim = hidden_states.shap...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `cache_position`

Occurrences: 4

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...onal as F from torch import nn  from transformers.cache_utils import Cache from transformers.utils import (    ...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... License. """PyTorch HunYuanMoEV1 model."""  from collections.abc import Callable from typing import Optional  impo...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ... self.intermediate_size, bias=False)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...,     LlamaRMSNorm,     apply_rotary_pos_emb,     eager_attention_forward, ) from ..mixtral.modeling_mixtral import Mixtral...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `final_hidden_states`

Occurrences: 2

Context: ...lf.route_tokens_to_experts(router_logits)         final_hidden_states = self.experts(hidden_states, selected_experts, r...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `forward`

Occurrences: 3

Context: ...(self.head_dim, eps=config.rms_norm_eps)      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...g):         super().__init__(config)         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._moe import HunYuanMoEV1Config   logger = logging.get_logger(__name__)   class HunYuanMoEV1RMSNorm(LlamaRMSNor...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `head_dim`

Occurrences: 3

Context: ...  self.query_layernorm = HunYuanMoEV1RMSNorm(self.head_dim, eps=config.rms_norm_eps)         self.key_layern...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `hidden_dim`

Occurrences: 3

Context: ...orch.Tensor:         batch_size, sequence_length, hidden_dim = hidden_states.shape         hidden_states_mlp =...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ..._(config)         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_size, bias=False)         self...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `hidden_states`

Occurrences: 24

Context: ...norm_eps)      def forward(         self,         hidden_states: torch.Tensor,         position_embeddings: tuple...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `hidden_states_mlp`

Occurrences: 2

Context: ..._length, hidden_dim = hidden_states.shape         hidden_states_mlp = self.shared_mlp(hidden_states)         router_l...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...oEV1Moe(config, layer_idx=layer_idx)         self.input_layernorm = HunYuanMoEV1RMSNorm(config.hidden_size, eps=con...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...  ) -> tuple[torch.Tensor, torch.Tensor]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_size, bias=False)         self.up_proj = nn.Linear(sel...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ..._shape).transpose(1, 2)         key_states = self.k_proj(hidden_states).view(hidden_shape).transpose(1, 2)...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `key_layernorm`

Occurrences: 2

Context: ...f.head_dim, eps=config.rms_norm_eps)         self.key_layernorm = HunYuanMoEV1RMSNorm(self.head_dim, eps=config.r...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `key_states`

Occurrences: 8

Context: ...tates).view(hidden_shape).transpose(1, 2)         key_states = self.k_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `layer_idx`

Occurrences: 22

Context: ...   def __init__(self, config: HunYuanMoEV1Config, layer_idx: int):         super().__init__(config, layer_idx...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...import HunYuanDenseV1RotaryEmbedding from ..llama.modeling_llama import (     LlamaAttention,     LlamaDecoderLaye...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `modeling_mixtral`

Occurrences: 1

Context: ...mb,     eager_attention_forward, ) from ..mixtral.modeling_mixtral import MixtralExperts from .configuration_hunyuan...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ansformers.utils import (     logging, )  from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `moe_topk`

Occurrences: 3

Context: ...um_experts[layer_idx]         self.top_k = config.moe_topk if isinstance(config.moe_topk, int) else config.m...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `num_experts`

Occurrences: 9

Context: ...config         self.layer_idx = layer_idx         num_experts = config.num_experts if isinstance(config.num_exp...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...hape, -1).contiguous()         attn_output = self.o_proj(attn_output)         return attn_output, attn_wei...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `past_key_values`

Occurrences: 3

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = HunYuanMoEV1RMSNorm(config.hidden_size, eps=con...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ..., -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).transpose(1, 2)...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `query_layernorm`

Occurrences: 2

Context: ... super().__init__(config, layer_idx)         self.query_layernorm = HunYuanMoEV1RMSNorm(self.head_dim, eps=config.r...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...m = HunYuanMoEV1RMSNorm(self.head_dim, eps=config.rms_norm_eps)         self.key_layernorm = HunYuanMoEV1RMSNorm...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `route_tokens_to_experts`

Occurrences: 2

Context: ...elf.shared_mlp = HunYuanMoEV1MLP(config)      def route_tokens_to_experts(self, hidden_states):         routing_weights = F...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `router_logits`

Occurrences: 2

Context: ...ates_mlp = self.shared_mlp(hidden_states)         router_logits = self.gate(hidden_states)         hidden_states ...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `routing_weights`

Occurrences: 11

Context: ...e_tokens_to_experts(self, hidden_states):         routing_weights = F.softmax(hidden_states, dim=1, dtype=torch.flo...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `selected_experts`

Occurrences: 6

Context: ...im=1, dtype=torch.float)         routing_weights, selected_experts = torch.topk(routing_weights, self.top_k, dim=-1)...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ...elf.hidden_size = config.hidden_size         self.self_attn = HunYuanMoEV1Attention(config=config, layer_idx=...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...   def forward(self, hidden_states):         bsz, seq_len, hidden_size = hidden_states.shape         hidden...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...orch.Tensor) -> torch.Tensor:         batch_size, sequence_length, hidden_dim = hidden_states.shape         hidden_...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `shared_mlp`

Occurrences: 2

Context: ...xperts = HunYuanMoEV1Experts(config)         self.shared_mlp = HunYuanMoEV1MLP(config)      def route_tokens_t...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `top_k`

Occurrences: 2

Context: ...) else config.num_experts[layer_idx]         self.top_k = config.moe_topk if isinstance(config.moe_topk, ...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `torch`

Occurrences: 18

Context: ...port Callable from typing import Optional  import torch import torch.nn.functional as F from torch import...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ... from typing import Optional  import torch import torch.nn.functional as F from torch import nn  from transformers.cach...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `transformers.cache_utils`

Occurrences: 1

Context: ...rch.nn.functional as F from torch import nn  from transformers.cache_utils import Cache from transformers.utils import (    ...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...  from transformers.cache_utils import Cache from transformers.utils import (     logging, )  from ...modeling_utils i...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `typing`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from typing import Optional  import torch import torch.nn.fun...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ... self.intermediate_size, bias=False)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...hape).transpose(1, 2)         value_states = self.v_proj(hidden_states).view(hidden_shape).transpose(1, 2)...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_states = self.v_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...-1, keepdim=True)         routing_weights = torch.zeros_like(hidden_states, dtype=torch.float32).scatter_(    ...

[View in documentation](modular_hunyuan_v1_moe.py_docs.md)

