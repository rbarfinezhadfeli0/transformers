# Keywords: modular_ernie4_5.py

**File**: `src/transformers/models/ernie4_5/modular_ernie4_5.py`
**Keywords extracted**: 61

---

## Keyword Index

### `Ernie4_5Attention`

Occurrences: 1

Context: ..., self.hidden_size, bias=config.use_bias)   class Ernie4_5Attention(LlamaAttention):     def __init__(self, config: E...

[View in documentation](modular_ernie4_5.py_docs.md)

### `Ernie4_5Config`

Occurrences: 3

Context: ...taryEmbedding from .configuration_ernie4_5 import Ernie4_5Config   class Ernie4_5RotaryEmbedding(OlmoRotaryEmbeddi...

[View in documentation](modular_ernie4_5.py_docs.md)

### `Ernie4_5ForCausalLM`

Occurrences: 2

Context: ...config.hidden_size, bias=config.use_bias)   class Ernie4_5ForCausalLM(LlamaForCausalLM):     @can_return_tuple     @aut...

[View in documentation](modular_ernie4_5.py_docs.md)

### `Ernie4_5MLP`

Occurrences: 1

Context: ...iginal_dtype), k_embed.to(original_dtype)   class Ernie4_5MLP(LlamaMLP):     def __init__(self, config: Ernie4_...

[View in documentation](modular_ernie4_5.py_docs.md)

### `Ernie4_5RotaryEmbedding`

Occurrences: 1

Context: ...figuration_ernie4_5 import Ernie4_5Config   class Ernie4_5RotaryEmbedding(OlmoRotaryEmbedding):     @torch.no_grad()     @d...

[View in documentation](modular_ernie4_5.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright (c) 2025 Baidu, Inc. and HuggingFace Inc. team. All Rights Reserved. # # Licensed unde...

[View in documentation](modular_ernie4_5.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ...ate_half from ..llama.modeling_llama import (     LlamaAttention,     LlamaForCausalLM,     LlamaMLP, ) from ..olm...

[View in documentation](modular_ernie4_5.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...uper_kwargs):         r"""         labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optio...

[View in documentation](modular_ernie4_5.py_docs.md)

### `OlmoRotaryEmbedding`

Occurrences: 2

Context: ...     LlamaMLP, ) from ..olmo.modeling_olmo import OlmoRotaryEmbedding from .configuration_ernie4_5 import Ernie4_5Confi...

[View in documentation](modular_ernie4_5.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Ernie 4.5 model"""  import torch from torch impor...

[View in documentation](modular_ernie4_5.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...nal_dtype)   class Ernie4_5MLP(LlamaMLP):     def __init__(self, config: Ernie4_5Config):         super().__...

[View in documentation](modular_ernie4_5.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 1

Context: ...t in full precision         return cos, sin   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modular_ernie4_5.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...super().__init__(config, layer_idx)          self.attention_dropout = 0.0          self.q_proj = nn.Linear(config.hid...

[View in documentation](modular_ernie4_5.py_docs.md)

### `attention_scaling`

Occurrences: 2

Context: ...reqs), dim=-1)             cos = emb.cos() * self.attention_scaling             sin = emb.sin() * self.attention_scal...

[View in documentation](modular_ernie4_5.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...s import dynamic_rope_update from ...utils import auto_docstring, can_return_tuple from ..glm.modeling_glm import ...

[View in documentation](modular_ernie4_5.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modular_ernie4_5.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ..._rope_update from ...utils import auto_docstring, can_return_tuple from ..glm.modeling_glm import rotate_half from ....

[View in documentation](modular_ernie4_5.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modular_ernie4_5.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...rmediate_size, bias=config.use_bias)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modular_ernie4_5.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: ...rch import nn  from ...modeling_rope_utils import dynamic_rope_update from ...utils import auto_docstring, can_return_t...

[View in documentation](modular_ernie4_5.py_docs.md)

### `forward`

Occurrences: 3

Context: ...h advanced RoPE types (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded...

[View in documentation](modular_ernie4_5.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...):         super().__init__(config)          self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modular_ernie4_5.py_docs.md)

### `head_dim`

Occurrences: 7

Context: ...osition_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the shape [ba...

[View in documentation](modular_ernie4_5.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...(config)          self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_size, bias=config.use_bias)   ...

[View in documentation](modular_ernie4_5.py_docs.md)

### `input_ids`

Occurrences: 1

Context: .....,             config.vocab_size]` or -100 (see `input_ids` docstring). Tokens with indices set to `-100` ar...

[View in documentation](modular_ernie4_5.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_size, bias=config.use_bias)         self.up_proj = nn....

[View in documentation](modular_ernie4_5.py_docs.md)

### `inv_freq`

Occurrences: 1

Context: ..., position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(position_ids.shape[...

[View in documentation](modular_ernie4_5.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modular_ernie4_5.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ...oat() * cos) + (rotate_half(q).float() * sin)     k_embed = (k.float() * cos) + (rotate_half(k).float() * s...

[View in documentation](modular_ernie4_5.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...self.head_dim, bias=config.use_bias)         self.k_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modular_ernie4_5.py_docs.md)

### `layer_idx`

Occurrences: 2

Context: ...):     def __init__(self, config: Ernie4_5Config, layer_idx: int):         super().__init__(config, layer_idx...

[View in documentation](modular_ernie4_5.py_docs.md)

### `modeling_glm`

Occurrences: 1

Context: ...mport auto_docstring, can_return_tuple from ..glm.modeling_glm import rotate_half from ..llama.modeling_llama im...

[View in documentation](modular_ernie4_5.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ....glm.modeling_glm import rotate_half from ..llama.modeling_llama import (     LlamaAttention,     LlamaForCausalLM...

[View in documentation](modular_ernie4_5.py_docs.md)

### `modeling_olmo`

Occurrences: 1

Context: ...    LlamaForCausalLM,     LlamaMLP, ) from ..olmo.modeling_olmo import OlmoRotaryEmbedding from .configuration_er...

[View in documentation](modular_ernie4_5.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...el"""  import torch from torch import nn  from ...modeling_rope_utils import dynamic_rope_update from ...utils import a...

[View in documentation](modular_ernie4_5.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...5RotaryEmbedding(OlmoRotaryEmbedding):     @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modular_ernie4_5.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...elf.q_proj = nn.Linear(config.hidden_size, config.num_attention_heads * self.head_dim, bias=config.use_bias)         se...

[View in documentation](modular_ernie4_5.py_docs.md)

### `num_key_value_heads`

Occurrences: 2

Context: ...elf.k_proj = nn.Linear(config.hidden_size, config.num_key_value_heads * self.head_dim, bias=config.use_bias)         se...

[View in documentation](modular_ernie4_5.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...self.head_dim, bias=config.use_bias)         self.o_proj = nn.Linear(config.num_attention_heads * self.hea...

[View in documentation](modular_ernie4_5.py_docs.md)

### `original_dtype`

Occurrences: 3

Context: ...rope style (with full dim) and full precision     original_dtype = q.dtype      cos = cos.unsqueeze(unsqueeze_dim)...

[View in documentation](modular_ernie4_5.py_docs.md)

### `position_ids`

Occurrences: 11

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modular_ernie4_5.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modular_ernie4_5.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...shape[-1] // 2].repeat_interleave(2, dim=-1)      q_embed = (q.float() * cos) + (rotate_half(q).float() * s...

[View in documentation](modular_ernie4_5.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...       self.attention_dropout = 0.0          self.q_proj = nn.Linear(config.hidden_size, config.num_attent...

[View in documentation](modular_ernie4_5.py_docs.md)

### `repeat_interleave`

Occurrences: 2

Context: ...al shape     cos = cos[..., : cos.shape[-1] // 2].repeat_interleave(2, dim=-1)     sin = sin[..., : sin.shape[-1] // ...

[View in documentation](modular_ernie4_5.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ..., can_return_tuple from ..glm.modeling_glm import rotate_half from ..llama.modeling_llama import (     LlamaAtt...

[View in documentation](modular_ernie4_5.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the...

[View in documentation](modular_ernie4_5.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_ernie4_5.py_docs.md)

### `super_kwargs`

Occurrences: 2

Context: ...tuple     @auto_docstring     def forward(self, **super_kwargs):         r"""         labels (`torch.LongTensor`...

[View in documentation](modular_ernie4_5.py_docs.md)

### `torch`

Occurrences: 12

Context: ...he License. """PyTorch Ernie 4.5 model"""  import torch from torch import nn  from ...modeling_rope_utils...

[View in documentation](modular_ernie4_5.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modular_ernie4_5.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ...rmediate_size, bias=config.use_bias)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modular_ernie4_5.py_docs.md)

### `use_bias`

Occurrences: 7

Context: ....hidden_size, self.intermediate_size, bias=config.use_bias)         self.up_proj = nn.Linear(self.hidden_siz...

[View in documentation](modular_ernie4_5.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...self.head_dim, bias=config.use_bias)         self.v_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modular_ernie4_5.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ... should either be in `[0, ...,             config.vocab_size]` or -100 (see `input_ids` docstring). Tokens wit...

[View in documentation](modular_ernie4_5.py_docs.md)

