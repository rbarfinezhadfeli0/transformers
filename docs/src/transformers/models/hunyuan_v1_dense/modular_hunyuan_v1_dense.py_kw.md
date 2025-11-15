# Keywords: modular_hunyuan_v1_dense.py

**File**: `src/transformers/models/hunyuan_v1_dense/modular_hunyuan_v1_dense.py`
**Keywords extracted**: 90

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ROPE_INIT_FUNCTIONS from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...h import nn  from transformers.cache_utils import Cache from transformers.utils import (     logging, )  ...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...uanDenseV1 model."""  from collections.abc import Callable from typing import Optional  import torch from to...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...) 2025 THL A29 Limited, a Tencent company and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `HunYuanDenseV1Attention`

Occurrences: 1

Context: ...diate_size, self.hidden_size, bias=False)   class HunYuanDenseV1Attention(LlamaAttention):     def __init__(self, config: H...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `HunYuanDenseV1Config`

Occurrences: 5

Context: ...rd, ) from .configuration_hunyuan_v1_dense import HunYuanDenseV1Config   logger = logging.get_logger(__name__)   class H...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `HunYuanDenseV1DecoderLayer`

Occurrences: 1

Context: ...         return attn_output, attn_weights   class HunYuanDenseV1DecoderLayer(LlamaDecoderLayer):     def __init__(self, config...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `HunYuanDenseV1ForCausalLM`

Occurrences: 2

Context: ...HunYuanDenseV1Model(LlamaModel):     pass   class HunYuanDenseV1ForCausalLM(LlamaForCausalLM):     pass   class HunYuanDenseV...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `HunYuanDenseV1ForSequenceClassification`

Occurrences: 2

Context: ...V1ForCausalLM(LlamaForCausalLM):     pass   class HunYuanDenseV1ForSequenceClassification(LlamaForSequenceClassification):     pass   __all...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `HunYuanDenseV1MLP`

Occurrences: 1

Context: ...uanDenseV1RMSNorm(LlamaRMSNorm):     pass   class HunYuanDenseV1MLP(LlamaMLP):     def __init__(self, config: HunYuan...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `HunYuanDenseV1Model`

Occurrences: 2

Context: ...        self.original_inv_freq = inv_freq   class HunYuanDenseV1Model(LlamaModel):     pass   class HunYuanDenseV1ForCa...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `HunYuanDenseV1PreTrainedModel`

Occurrences: 2

Context: ...r_idx)         self.layer_idx = layer_idx   class HunYuanDenseV1PreTrainedModel(LlamaPreTrainedModel):     pass   class HunYuanDe...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `HunYuanDenseV1RMSNorm`

Occurrences: 3

Context: ...g   logger = logging.get_logger(__name__)   class HunYuanDenseV1RMSNorm(LlamaRMSNorm):     pass   class HunYuanDenseV1MLP...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `HunYuanDenseV1RotaryEmbedding`

Occurrences: 1

Context: ...inedModel(LlamaPreTrainedModel):     pass   class HunYuanDenseV1RotaryEmbedding(LlamaRotaryEmbedding):     def __init__(self, con...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `Llama`

Occurrences: 1

Context: ...rope_parameters["rope_type"]          # Diff from Llama - DynamicNTKAlphaRotary         if self.rope_type...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ...rsKwargs from ..llama.modeling_llama import (     LlamaAttention,     LlamaDecoderLayer,     LlamaForCausalLM,    ...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 2

Context: ...a.modeling_llama import (     LlamaAttention,     LlamaDecoderLayer,     LlamaForCausalLM,     LlamaForSequenceClassi...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `LlamaForSequenceClassification`

Occurrences: 2

Context: ...     LlamaDecoderLayer,     LlamaForCausalLM,     LlamaForSequenceClassification,     LlamaMLP,     LlamaModel,     LlamaPreTraine...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `LlamaModel`

Occurrences: 2

Context: ...LlamaForSequenceClassification,     LlamaMLP,     LlamaModel,     LlamaPreTrainedModel,     LlamaRMSNorm,     ...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `LlamaPreTrainedModel`

Occurrences: 2

Context: ...Classification,     LlamaMLP,     LlamaModel,     LlamaPreTrainedModel,     LlamaRMSNorm,     LlamaRotaryEmbedding,     ...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 2

Context: ...,     LlamaPreTrainedModel,     LlamaRMSNorm,     LlamaRotaryEmbedding,     apply_rotary_pos_emb,     eager_attention_fo...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[TransformersKwa...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...ollections.abc import Callable from typing import Optional  import torch from torch import nn  from transfor...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch HunYuanDenseV1 model."""  from collections.abc im...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...   logging, )  from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs from ..llama.modeling_llama import (     LlamaAtt...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...TENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKwargs from ..ll...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `__init__`

Occurrences: 8

Context: ...pass   class HunYuanDenseV1MLP(LlamaMLP):     def __init__(self, config: HunYuanDenseV1Config, layer_idx=Non...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...,     LlamaRMSNorm,     LlamaRotaryEmbedding,     apply_rotary_pos_emb,     eager_attention_forward, ) from .configurati...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...       dropout=0.0 if not self.training else self.attention_dropout,             scaling=self.scaling,             **...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...dings: tuple[torch.Tensor, torch.Tensor],         attention_mask: Optional[torch.Tensor],         past_key_values:...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `attention_scaling`

Occurrences: 2

Context: ...device) / self.config.head_dim))             self.attention_scaling = 1.0         else:             rope_init_fn: Cal...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `cache_position`

Occurrences: 4

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ort torch from torch import nn  from transformers.cache_utils import Cache from transformers.utils import (    ...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...icense. """PyTorch HunYuanDenseV1 model."""  from collections.abc import Callable from typing import Optional  impo...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 1

Context: ...  else:             rope_init_fn: Callable = self.compute_default_rope_parameters             if self.rope_type != "default":      ...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ... self.intermediate_size, bias=False)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...amaRotaryEmbedding,     apply_rotary_pos_emb,     eager_attention_forward, ) from .configuration_hunyuan_v1_dense import Hu...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `forward`

Occurrences: 1

Context: ...(self.head_dim, eps=config.rms_norm_eps)      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...)         self.layer_idx = layer_idx         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...se import HunYuanDenseV1Config   logger = logging.get_logger(__name__)   class HunYuanDenseV1RMSNorm(LlamaRMSN...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `head_dim`

Occurrences: 7

Context: ...self.query_layernorm = HunYuanDenseV1RMSNorm(self.head_dim, eps=config.rms_norm_eps)         self.key_layern...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ...layer_idx         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_size, bias=False)         self...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `hidden_states`

Occurrences: 5

Context: ...norm_eps)      def forward(         self,         hidden_states: torch.Tensor,         position_embeddings: tuple...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...  ) -> tuple[torch.Tensor, torch.Tensor]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_size, bias=False)         self.up_proj = nn.Linear(sel...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `inv_freq`

Occurrences: 5

Context: ...lf.config.head_dim - 2)             )             inv_freq = 1.0 / (base ** (torch.arange(0, self.dim, 2).fl...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `is_shared_mlp`

Occurrences: 1

Context: ...lf, config: HunYuanDenseV1Config, layer_idx=None, is_shared_mlp=False):         super().__init__(config)         ...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ..._shape).transpose(1, 2)         key_states = self.k_proj(hidden_states).view(hidden_shape).transpose(1, 2)...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `key_layernorm`

Occurrences: 2

Context: ...f.head_dim, eps=config.rms_norm_eps)         self.key_layernorm = HunYuanDenseV1RMSNorm(self.head_dim, eps=config...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `key_states`

Occurrences: 8

Context: ...tates).view(hidden_shape).transpose(1, 2)         key_states = self.k_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `layer_idx`

Occurrences: 10

Context: ... def __init__(self, config: HunYuanDenseV1Config, layer_idx=None, is_shared_mlp=False):         super().__ini...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...=None):         nn.Module.__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...m ...utils import TransformersKwargs from ..llama.modeling_llama import (     LlamaAttention,     LlamaDecoderLaye...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...ansformers.utils import (     logging, )  from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS from ...modeling_utils...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ing_rope_utils import ROPE_INIT_FUNCTIONS from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...hape, -1).contiguous()         attn_output = self.o_proj(attn_output)         return attn_output, attn_wei...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq   class HunYuanDenseV1Model(LlamaModel...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `past_key_values`

Occurrences: 3

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ..., -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).transpose(1, 2)...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `query_layernorm`

Occurrences: 2

Context: ... super().__init__(config, layer_idx)         self.query_layernorm = HunYuanDenseV1RMSNorm(self.head_dim, eps=config...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...= rope_init_fn(self.config, device)          self.register_buffer("inv_freq", inv_freq, persistent=False)         s...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `rms_norm_eps`

Occurrences: 2

Context: ...= HunYuanDenseV1RMSNorm(self.head_dim, eps=config.rms_norm_eps)         self.key_layernorm = HunYuanDenseV1RMSNo...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ...attention_scaling = 1.0         else:             rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `rope_parameters`

Occurrences: 4

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]          # Diff from Llama - Dynamic...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...m             base = self.config.rope_parameters["rope_theta"] * self.config.rope_parameters["alpha"] ** (    ...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `rope_type`

Occurrences: 5

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `torch`

Occurrences: 10

Context: ...port Callable from typing import Optional  import torch from torch import nn  from transformers.cache_uti...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `transformers.cache_utils`

Occurrences: 1

Context: ...Optional  import torch from torch import nn  from transformers.cache_utils import Cache from transformers.utils import (    ...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...  from transformers.cache_utils import Cache from transformers.utils import (     logging, )  from ...modeling_rope_ut...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `typing`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from typing import Optional  import torch from torch import n...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ... self.intermediate_size, bias=False)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...hape).transpose(1, 2)         value_states = self.v_proj(hidden_states).view(hidden_shape).transpose(1, 2)...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_states = self.v_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_hunyuan_v1_dense.py_docs.md)

