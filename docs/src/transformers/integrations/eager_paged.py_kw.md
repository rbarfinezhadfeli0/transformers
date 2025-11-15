# Keywords: eager_paged.py

**File**: `src/transformers/integrations/eager_paged.py`
**Keywords extracted**: 32

---

## Keyword Index

### `Optional`

Occurrences: 3

Context: ...from typing import Optional  import torch from torch import nn  from ..genera...

[View in documentation](eager_paged.py_docs.md)

### `PagedAttentionCache`

Occurrences: 2

Context: ...rom ..generation.continuous_batching.cache import PagedAttentionCache   def repeat_kv(hidden_states: torch.Tensor, n_re...

[View in documentation](eager_paged.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],  # shape [seqlen_q, seql...

[View in documentation](eager_paged.py_docs.md)

### `attn_output`

Occurrences: 4

Context: ...dim=-1, dtype=torch.float32).to(query.dtype)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](eager_paged.py_docs.md)

### `attn_weights`

Occurrences: 16

Context: ...  else:         causal_mask = attention_mask      attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](eager_paged.py_docs.md)

### `causal_mask`

Occurrences: 4

Context: ...g_window is None else "sliding_attention"         causal_mask = attention_mask[layer_type]     else:         ca...

[View in documentation](eager_paged.py_docs.md)

### `continuous_batching`

Occurrences: 1

Context: ...ort torch from torch import nn  from ..generation.continuous_batching.cache import PagedAttentionCache   def repeat_kv(...

[View in documentation](eager_paged.py_docs.md)

### `eager_paged_attention_forward`

Occurrences: 1

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_paged_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](eager_paged.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...odule, "sliding_window", 1)         layer_type = "full_attention" if sliding_window == 1 or sliding_window is None...

[View in documentation](eager_paged.py_docs.md)

### `head_dim`

Occurrences: 7

Context: ... go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim...

[View in documentation](eager_paged.py_docs.md)

### `hidden_states`

Occurrences: 6

Context: ....cache import PagedAttentionCache   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     "...

[View in documentation](eager_paged.py_docs.md)

### `key_states`

Occurrences: 1

Context: ...m]         key, value = cache.update(             key_states=key,             value_states=value,             ...

[View in documentation](eager_paged.py_docs.md)

### `layer_idx`

Occurrences: 2

Context: ...=key,             value_states=value,             layer_idx=module.layer_idx,             read_index=kwargs["...

[View in documentation](eager_paged.py_docs.md)

### `layer_type`

Occurrences: 2

Context: ...ow = getattr(module, "sliding_window", 1)         layer_type = "full_attention" if sliding_window == 1 or slid...

[View in documentation](eager_paged.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...ache   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](eager_paged.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim)     """     batch, num_key_val...

[View in documentation](eager_paged.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ... group of key-value heads     if hasattr(module, "num_key_value_groups"):         key = repeat_kv(key, module.num_key_va...

[View in documentation](eager_paged.py_docs.md)

### `num_key_value_heads`

Occurrences: 4

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](eager_paged.py_docs.md)

### `num_kv_heads`

Occurrences: 2

Context: ...     # This changes the shape of k and v from [1, num_kv_heads, seqlen_kv, head_dim] to [-1, num_kv_heads, head_...

[View in documentation](eager_paged.py_docs.md)

### `read_index`

Occurrences: 2

Context: ...          layer_idx=module.layer_idx,             read_index=kwargs["read_index"],             write_index=kwa...

[View in documentation](eager_paged.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](eager_paged.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ...s_batching.cache import PagedAttentionCache   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](eager_paged.py_docs.md)

### `seqlen_k`

Occurrences: 1

Context: ...mask: Optional[torch.Tensor],  # shape [seqlen_q, seqlen_k]     scaling: float,     **kwargs, ):     # Add K...

[View in documentation](eager_paged.py_docs.md)

### `seqlen_kv`

Occurrences: 1

Context: ...anges the shape of k and v from [1, num_kv_heads, seqlen_kv, head_dim] to [-1, num_kv_heads, head_dim]       ...

[View in documentation](eager_paged.py_docs.md)

### `seqlen_q`

Occurrences: 1

Context: ...attention_mask: Optional[torch.Tensor],  # shape [seqlen_q, seqlen_k]     scaling: float,     **kwargs, ):  ...

[View in documentation](eager_paged.py_docs.md)

### `sliding_attention`

Occurrences: 1

Context: ...iding_window == 1 or sliding_window is None else "sliding_attention"         causal_mask = attention_mask[layer_type]...

[View in documentation](eager_paged.py_docs.md)

### `sliding_window`

Occurrences: 4

Context: ...     if isinstance(attention_mask, dict):         sliding_window = getattr(module, "sliding_window", 1)         la...

[View in documentation](eager_paged.py_docs.md)

### `torch`

Occurrences: 14

Context: ...from typing import Optional  import torch from torch import nn  from ..generation.continuou...

[View in documentation](eager_paged.py_docs.md)

### `typing`

Occurrences: 1

Context: ...from typing import Optional  import torch from torch import n...

[View in documentation](eager_paged.py_docs.md)

### `value_states`

Occurrences: 1

Context: ...e.update(             key_states=key,             value_states=value,             layer_idx=module.layer_idx,   ...

[View in documentation](eager_paged.py_docs.md)

### `write_index`

Occurrences: 2

Context: ...     read_index=kwargs["read_index"],             write_index=kwargs["write_index"],         )         key = ke...

[View in documentation](eager_paged.py_docs.md)

