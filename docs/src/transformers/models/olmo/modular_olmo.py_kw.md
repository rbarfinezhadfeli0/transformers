# Keywords: modular_olmo.py

**File**: `src/transformers/models/olmo/modular_olmo.py`
**Keywords extracted**: 93

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...utils import logging from ..llama.modelin...

[View in documentation](modular_olmo.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...ch.nn.functional as F  from ...cache_utils import Cache from ...modeling_rope_utils import dynamic_rope_u...

[View in documentation](modular_olmo.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...s under the License.  from collections.abc import Callable from typing import Optional  import torch import ...

[View in documentation](modular_olmo.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 HuggingFace Inc. team. All rights reserved. # # This code is ...

[View in documentation](modular_olmo.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ..._name__)   class OlmoLayerNorm(nn.Module):     """LayerNorm but with no learnable weight or bias."""      def...

[View in documentation](modular_olmo.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ... logging from ..llama.modeling_llama import (     LlamaAttention,     LlamaDecoderLayer,     LlamaForCausalLM,    ...

[View in documentation](modular_olmo.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 2

Context: ...a.modeling_llama import (     LlamaAttention,     LlamaDecoderLayer,     LlamaForCausalLM,     LlamaMLP,     LlamaMod...

[View in documentation](modular_olmo.py_docs.md)

### `LlamaModel`

Occurrences: 2

Context: ...derLayer,     LlamaForCausalLM,     LlamaMLP,     LlamaModel,     LlamaRotaryEmbedding,     eager_attention_fo...

[View in documentation](modular_olmo.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 3

Context: ...amaForCausalLM,     LlamaMLP,     LlamaModel,     LlamaRotaryEmbedding,     eager_attention_forward,     rotate_half, ) ...

[View in documentation](modular_olmo.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.Lon...

[View in documentation](modular_olmo.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...super().__init__(config)         self.layers = nn.ModuleList(             [OlmoDecoderLayer(config, layer_idx)...

[View in documentation](modular_olmo.py_docs.md)

### `OlmoAttention`

Occurrences: 2

Context: ...rn q_embed.to(q_type), k_embed.to(k_type)   class OlmoAttention(LlamaAttention):     def forward(         self,  ...

[View in documentation](modular_olmo.py_docs.md)

### `OlmoConfig`

Occurrences: 3

Context: ...   rotate_half, ) from .configuration_olmo import OlmoConfig   logger = logging.get_logger(__name__)   class O...

[View in documentation](modular_olmo.py_docs.md)

### `OlmoDecoderLayer`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class OlmoDecoderLayer(LlamaDecoderLayer):     def __init__(self, config...

[View in documentation](modular_olmo.py_docs.md)

### `OlmoForCausalLM`

Occurrences: 2

Context: ....norm = OlmoLayerNorm(config.hidden_size)   class OlmoForCausalLM(LlamaForCausalLM):     pass   __all__ = [     "Ol...

[View in documentation](modular_olmo.py_docs.md)

### `OlmoLayerNorm`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class OlmoLayerNorm(nn.Module):     """LayerNorm but with no learnabl...

[View in documentation](modular_olmo.py_docs.md)

### `OlmoMLP`

Occurrences: 1

Context: ...e-5).to(             orig_dtype         )   class OlmoMLP(LlamaMLP):     def __init__(self, config):       ...

[View in documentation](modular_olmo.py_docs.md)

### `OlmoModel`

Occurrences: 2

Context: ...ntion(config=config, layer_idx=layer_idx)   class OlmoModel(LlamaModel):     def __init__(self, config: OlmoC...

[View in documentation](modular_olmo.py_docs.md)

### `OlmoPreTrainedModel`

Occurrences: 1

Context: ... = [     "OlmoForCausalLM",     "OlmoModel",     "OlmoPreTrainedModel",  # noqa: F822 ] ...

[View in documentation](modular_olmo.py_docs.md)

### `OlmoRotaryEmbedding`

Occurrences: 1

Context: ...ed # as float32 rather than the input type. class OlmoRotaryEmbedding(LlamaRotaryEmbedding):     @torch.no_grad()     @...

[View in documentation](modular_olmo.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...ollections.abc import Callable from typing import Optional  import torch import torch.nn as nn import torch....

[View in documentation](modular_olmo.py_docs.md)

### `__init__`

Occurrences: 8

Context: ...but with no learnable weight or bias."""      def __init__(self, hidden_size: int) -> None:         super()....

[View in documentation](modular_olmo.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...f.attention_scaling         return cos, sin   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modular_olmo.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...       dropout=0.0 if not self.training else self.attention_dropout,             scaling=self.scaling,             **...

[View in documentation](modular_olmo.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_olmo.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...dings: tuple[torch.Tensor, torch.Tensor],         attention_mask: Optional[torch.Tensor],         past_key_values:...

[View in documentation](modular_olmo.py_docs.md)

### `attention_scaling`

Occurrences: 2

Context: ...reqs), dim=-1)             cos = emb.cos() * self.attention_scaling             sin = emb.sin() * self.attention_scal...

[View in documentation](modular_olmo.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_olmo.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_olmo.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modular_olmo.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modular_olmo.py_docs.md)

### `cache_position`

Occurrences: 4

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modular_olmo.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...nn as nn import torch.nn.functional as F  from ...cache_utils import Cache from ...modeling_rope_utils import d...

[View in documentation](modular_olmo.py_docs.md)

### `clip_qkv`

Occurrences: 7

Context: ...elf.v_proj(hidden_states)          if self.config.clip_qkv is not None:             query_states.clamp_(min=...

[View in documentation](modular_olmo.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections.abc import Callable from typing import Optional  impo...

[View in documentation](modular_olmo.py_docs.md)

### `configuration_olmo`

Occurrences: 1

Context: ...eager_attention_forward,     rotate_half, ) from .configuration_olmo import OlmoConfig   logger = logging.get_logger(_...

[View in documentation](modular_olmo.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modular_olmo.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ... self.intermediate_size, bias=False)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modular_olmo.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: ...s import Cache from ...modeling_rope_utils import dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_olmo.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...LP,     LlamaModel,     LlamaRotaryEmbedding,     eager_attention_forward,     rotate_half, ) from .configuration_olmo impo...

[View in documentation](modular_olmo.py_docs.md)

### `forward`

Occurrences: 3

Context: ...  self.normalized_shape = (hidden_size,)      def forward(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modular_olmo.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...g):         super().__init__(config)         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modular_olmo.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...uration_olmo import OlmoConfig   logger = logging.get_logger(__name__)   class OlmoLayerNorm(nn.Module):     "...

[View in documentation](modular_olmo.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...osition_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the shape [ba...

[View in documentation](modular_olmo.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_olmo.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...rnable weight or bias."""      def __init__(self, hidden_size: int) -> None:         super().__init__()        ...

[View in documentation](modular_olmo.py_docs.md)

### `hidden_states`

Occurrences: 8

Context: ...zed_shape = (hidden_size,)      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         orig_dtyp...

[View in documentation](modular_olmo.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ... super().__init__(config, layer_idx)         self.input_layernorm = OlmoLayerNorm(config.hidden_size)         self....

[View in documentation](modular_olmo.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_olmo.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_size, bias=False)         self.up_proj = nn.Linear(sel...

[View in documentation](modular_olmo.py_docs.md)

### `inv_freq`

Occurrences: 1

Context: ..., position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(position_ids.shape[...

[View in documentation](modular_olmo.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modular_olmo.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modular_olmo.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...f.q_proj(hidden_states)         key_states = self.k_proj(hidden_states)         value_states = self.v_proj...

[View in documentation](modular_olmo.py_docs.md)

### `k_type`

Occurrences: 2

Context: ...he Rotary Position Embedding.     """     q_type, k_type = q.dtype, k.dtype     cos = cos.unsqueeze(unsque...

[View in documentation](modular_olmo.py_docs.md)

### `key_states`

Occurrences: 9

Context: ...query_states = self.q_proj(hidden_states)         key_states = self.k_proj(hidden_states)         value_states...

[View in documentation](modular_olmo.py_docs.md)

### `layer_idx`

Occurrences: 7

Context: ..._key_values.update(key_states, value_states, self.layer_idx, cache_kwargs)          attention_interface: Call...

[View in documentation](modular_olmo.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ...orig_dtype = hidden_states.dtype         return F.layer_norm(hidden_states.to(dtype=torch.float32), self.norma...

[View in documentation](modular_olmo.py_docs.md)

### `logging`

Occurrences: 2

Context: ...port ALL_ATTENTION_FUNCTIONS from ...utils import logging from ..llama.modeling_llama import (     LlamaAtt...

[View in documentation](modular_olmo.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...NCTIONS from ...utils import logging from ..llama.modeling_llama import (     LlamaAttention,     LlamaDecoderLaye...

[View in documentation](modular_olmo.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...al as F  from ...cache_utils import Cache from ...modeling_rope_utils import dynamic_rope_update from ...modeling_utils...

[View in documentation](modular_olmo.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ing_rope_utils import dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...utils impo...

[View in documentation](modular_olmo.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...RotaryEmbedding(LlamaRotaryEmbedding):     @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modular_olmo.py_docs.md)

### `normalized_shape`

Occurrences: 2

Context: ... -> None:         super().__init__()         self.normalized_shape = (hidden_size,)      def forward(self, hidden_st...

[View in documentation](modular_olmo.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = OlmoLayerNorm(con...

[View in documentation](modular_olmo.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...hape, -1).contiguous()         attn_output = self.o_proj(attn_output)         return attn_output, attn_wei...

[View in documentation](modular_olmo.py_docs.md)

### `orig_dtype`

Occurrences: 2

Context: ...en_states: torch.Tensor) -> torch.Tensor:         orig_dtype = hidden_states.dtype         return F.layer_norm...

[View in documentation](modular_olmo.py_docs.md)

### `past_key_values`

Occurrences: 3

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modular_olmo.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_olmo.py_docs.md)

### `position_ids`

Occurrences: 12

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modular_olmo.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modular_olmo.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ... = OlmoLayerNorm(config.hidden_size)         self.post_attention_layernorm = OlmoLayerNorm(config.hidden_size)         self....

[View in documentation](modular_olmo.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modular_olmo.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ..., -1, self.head_dim)          query_states = self.q_proj(hidden_states)         key_states = self.k_proj(h...

[View in documentation](modular_olmo.py_docs.md)

### `q_type`

Occurrences: 2

Context: ... using the Rotary Position Embedding.     """     q_type, k_type = q.dtype, k.dtype     cos = cos.unsqueez...

[View in documentation](modular_olmo.py_docs.md)

### `query_states`

Occurrences: 7

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states)         key_states =...

[View in documentation](modular_olmo.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...RotaryEmbedding,     eager_attention_forward,     rotate_half, ) from .configuration_olmo import OlmoConfig   l...

[View in documentation](modular_olmo.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ... = OlmoLayerNorm(config.hidden_size)         self.self_attn = OlmoAttention(config=config, layer_idx=layer_id...

[View in documentation](modular_olmo.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the...

[View in documentation](modular_olmo.py_docs.md)

### `torch`

Occurrences: 23

Context: ...port Callable from typing import Optional  import torch import torch.nn as nn import torch.nn.functional ...

[View in documentation](modular_olmo.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ... from typing import Optional  import torch import torch.nn as nn import torch.nn.functional as F  from ...ca...

[View in documentation](modular_olmo.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...tional  import torch import torch.nn as nn import torch.nn.functional as F  from ...cache_utils import Cache from ...mo...

[View in documentation](modular_olmo.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense.  from collections.abc import Callable from typing import Optional  import torch import torch.nn as ...

[View in documentation](modular_olmo.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modular_olmo.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ... self.intermediate_size, bias=False)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modular_olmo.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...k_proj(hidden_states)         value_states = self.v_proj(hidden_states)          if self.config.clip_qkv i...

[View in documentation](modular_olmo.py_docs.md)

### `value_states`

Occurrences: 7

Context: ...  key_states = self.k_proj(hidden_states)         value_states = self.v_proj(hidden_states)          if self.con...

[View in documentation](modular_olmo.py_docs.md)

