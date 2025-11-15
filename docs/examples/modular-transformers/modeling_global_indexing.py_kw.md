# Keywords: modeling_global_indexing.py

**File**: `examples/modular-transformers/modeling_global_indexing.py`
**Keywords extracted**: 67

---

## Keyword Index

### `AttentionInterface`

Occurrences: 2

Context: ...mport nn  from transformers.modeling_utils import AttentionInterface  from ...cache_utils import Cache from ...process...

[View in documentation](modeling_global_indexing.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...rt AttentionInterface  from ...cache_utils import Cache from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_global_indexing.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 from collections.abc import Callable from typing import Optional  import torch from to...

[View in documentation](modeling_global_indexing.py_docs.md)

### `GlobalIndexingAttention`

Occurrences: 1

Context: ...FUNCTIONS["flex_attention"] = custom_flex   class GlobalIndexingAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_global_indexing.py_docs.md)

### `GlobalIndexingConfig`

Occurrences: 2

Context: ...Kwargs from .configuration_global_indexing import GlobalIndexingConfig   def rotate_half(x):     """Rotates half the hid...

[View in documentation](modeling_global_indexing.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[TransformersKwa...

[View in documentation](modeling_global_indexing.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...ollections.abc import Callable from typing import Optional  import torch from torch import nn  from transfor...

[View in documentation](modeling_global_indexing.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs from .configuration_global_indexing import Global...

[View in documentation](modeling_global_indexing.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...tils import Cache from ...processing_utils import Unpack from ...utils import TransformersKwargs from .con...

[View in documentation](modeling_global_indexing.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...rom 'Attention Is All You Need' paper"""      def __init__(self, config: GlobalIndexingConfig, layer_idx: in...

[View in documentation](modeling_global_indexing.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_global_indexing.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ....num_attention_heads * self.head_dim, bias=config.attention_bias         )         self.k_proj = nn.Linear(       ...

[View in documentation](modeling_global_indexing.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...  self.scaling = self.head_dim**-0.5         self.attention_dropout = config.attention_dropout         self.is_causal...

[View in documentation](modeling_global_indexing.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_global_indexing.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_global_indexing.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_global_indexing.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_global_indexing.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modeling_global_indexing.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_global_indexing.py_docs.md)

### `cache_position`

Occurrences: 4

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_global_indexing.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...modeling_utils import AttentionInterface  from ...cache_utils import Cache from ...processing_utils import Unpa...

[View in documentation](modeling_global_indexing.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_global_indexing.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 from collections.abc import Callable from typing import Optional  impo...

[View in documentation](modeling_global_indexing.py_docs.md)

### `configuration_global_indexing`

Occurrences: 1

Context: ...ack from ...utils import TransformersKwargs from .configuration_global_indexing import GlobalIndexingConfig   def rotate_half(x):...

[View in documentation](modeling_global_indexing.py_docs.md)

### `custom_flex`

Occurrences: 2

Context: ...ous()      return attn_output, attn_weights   def custom_flex(x, **kwargs):     """Dummy function."""     retur...

[View in documentation](modeling_global_indexing.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_global_indexing.py_docs.md)

### `examples`

Occurrences: 1

Context: ...       This file was automatically generated from examples/modular-transformers/modular_global_indexing.py. ...

[View in documentation](modeling_global_indexing.py_docs.md)

### `flex_attention`

Occurrences: 1

Context: ...d be exported correctly! ALL_ATTENTION_FUNCTIONS["flex_attention"] = custom_flex   class GlobalIndexingAttention(n...

[View in documentation](modeling_global_indexing.py_docs.md)

### `forward`

Occurrences: 1

Context: ...ze, bias=config.attention_bias         )      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modeling_global_indexing.py_docs.md)

### `head_dim`

Occurrences: 16

Context: ...osition_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the shape [ba...

[View in documentation](modeling_global_indexing.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_global_indexing.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...elf.head_dim = getattr(config, "head_dim", config.hidden_size // config.num_attention_heads)         self.num_k...

[View in documentation](modeling_global_indexing.py_docs.md)

### `hidden_states`

Occurrences: 11

Context: ... sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     "...

[View in documentation](modeling_global_indexing.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...  ) -> tuple[torch.Tensor, torch.Tensor]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_global_indexing.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...n_dropout = config.attention_dropout         self.is_causal = True          self.q_proj = nn.Linear(         ...

[View in documentation](modeling_global_indexing.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_global_indexing.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.k_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_global_indexing.py_docs.md)

### `key_states`

Occurrences: 9

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_global_indexing.py_docs.md)

### `layer_idx`

Occurrences: 4

Context: ... def __init__(self, config: GlobalIndexingConfig, layer_idx: int):         super().__init__()         self.co...

[View in documentation](modeling_global_indexing.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ort torch from torch import nn  from transformers.modeling_utils import AttentionInterface  from ...cache_utils im...

[View in documentation](modeling_global_indexing.py_docs.md)

### `modular_global_indexing`

Occurrences: 2

Context: ...ally generated from examples/modular-transformers/modular_global_indexing.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_global_indexing.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...mbed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_global_indexing.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim)     """     batch, num_key_val...

[View in documentation](modeling_global_indexing.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_global_indexing.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_global_indexing.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.o_proj = nn.Linear(             config.num_attention_hea...

[View in documentation](modeling_global_indexing.py_docs.md)

### `past_key_values`

Occurrences: 3

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_global_indexing.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modeling_global_indexing.py_docs.md)

### `position_ids`

Occurrences: 8

Context: ...im=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Pos...

[View in documentation](modeling_global_indexing.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...terface  from ...cache_utils import Cache from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_global_indexing.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_global_indexing.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...opout         self.is_causal = True          self.q_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_global_indexing.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modeling_global_indexing.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_global_indexing.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ..._half(k) * sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_global_indexing.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...global_indexing import GlobalIndexingConfig   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_global_indexing.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the...

[View in documentation](modeling_global_indexing.py_docs.md)

### `torch`

Occurrences: 26

Context: ...port Callable from typing import Optional  import torch from torch import nn  from transformers.modeling_...

[View in documentation](modeling_global_indexing.py_docs.md)

### `transformers.modeling_utils`

Occurrences: 1

Context: ...Optional  import torch from torch import nn  from transformers.modeling_utils import AttentionInterface  from ...cache_utils im...

[View in documentation](modeling_global_indexing.py_docs.md)

### `typing`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨 from collections.abc import Callable from typing import Optional  import torch from torch import n...

[View in documentation](modeling_global_indexing.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_global_indexing.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.v_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_global_indexing.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_global_indexing.py_docs.md)

