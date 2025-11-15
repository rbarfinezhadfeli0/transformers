# Keywords: sdpa_paged.py

**File**: `src/transformers/integrations/sdpa_paged.py`
**Keywords extracted**: 29

---

## Keyword Index

### `Optional`

Occurrences: 4

Context: ...from typing import Optional  import torch  from ..generation.continuous_batch...

[View in documentation](sdpa_paged.py_docs.md)

### `PagedAttentionCache`

Occurrences: 2

Context: ...rom ..generation.continuous_batching.cache import PagedAttentionCache   def repeat_kv(hidden_states: torch.Tensor, n_re...

[View in documentation](sdpa_paged.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     dropout: float = 0.0...

[View in documentation](sdpa_paged.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ...       query,         key,         value,         attn_mask=causal_mask,         dropout_p=dropout,         s...

[View in documentation](sdpa_paged.py_docs.md)

### `attn_output`

Occurrences: 4

Context: ...y.contiguous()     value = value.contiguous()     attn_output = torch.nn.functional.scaled_dot_product_attentio...

[View in documentation](sdpa_paged.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...t the right causal mask for the current layer     causal_mask = attention_mask      # Run the actual attention ...

[View in documentation](sdpa_paged.py_docs.md)

### `continuous_batching`

Occurrences: 1

Context: ... import Optional  import torch  from ..generation.continuous_batching.cache import PagedAttentionCache   def repeat_kv(...

[View in documentation](sdpa_paged.py_docs.md)

### `dropout_p`

Occurrences: 1

Context: ...    value,         attn_mask=causal_mask,         dropout_p=dropout,         scale=scaling,         # Packed ...

[View in documentation](sdpa_paged.py_docs.md)

### `head_dim`

Occurrences: 7

Context: ... go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim...

[View in documentation](sdpa_paged.py_docs.md)

### `hidden_states`

Occurrences: 6

Context: ....cache import PagedAttentionCache   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     "...

[View in documentation](sdpa_paged.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...or input, so that it can never be causal.         is_causal=False,     )     attn_output = attn_output.transp...

[View in documentation](sdpa_paged.py_docs.md)

### `key_states`

Occurrences: 1

Context: ...m]         key, value = cache.update(             key_states=key,             value_states=value,             ...

[View in documentation](sdpa_paged.py_docs.md)

### `layer_idx`

Occurrences: 2

Context: ...=key,             value_states=value,             layer_idx=module.layer_idx,             read_index=kwargs["...

[View in documentation](sdpa_paged.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...ache   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](sdpa_paged.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim)     """     batch, num_key_val...

[View in documentation](sdpa_paged.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ... group of key-value heads     if hasattr(module, "num_key_value_groups"):         key = repeat_kv(key, module.num_key_va...

[View in documentation](sdpa_paged.py_docs.md)

### `num_key_value_heads`

Occurrences: 4

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](sdpa_paged.py_docs.md)

### `num_kv_heads`

Occurrences: 2

Context: ...     # This changes the shape of k and v from [1, num_kv_heads, seqlen_kv, head_dim] to [-1, num_kv_heads, head_...

[View in documentation](sdpa_paged.py_docs.md)

### `read_index`

Occurrences: 2

Context: ...          layer_idx=module.layer_idx,             read_index=kwargs["read_index"],             write_index=kwa...

[View in documentation](sdpa_paged.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](sdpa_paged.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ...s_batching.cache import PagedAttentionCache   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](sdpa_paged.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...ontiguous()     attn_output = torch.nn.functional.scaled_dot_product_attention(         query,         key,         value,      ...

[View in documentation](sdpa_paged.py_docs.md)

### `sdpa_attention_paged_forward`

Occurrences: 1

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def sdpa_attention_paged_forward(     module: torch.nn.Module,     query: torch.Te...

[View in documentation](sdpa_paged.py_docs.md)

### `seqlen_kv`

Occurrences: 1

Context: ...anges the shape of k and v from [1, num_kv_heads, seqlen_kv, head_dim] to [-1, num_kv_heads, head_dim]       ...

[View in documentation](sdpa_paged.py_docs.md)

### `torch`

Occurrences: 11

Context: ...from typing import Optional  import torch  from ..generation.continuous_batching.cache impo...

[View in documentation](sdpa_paged.py_docs.md)

### `typing`

Occurrences: 1

Context: ...from typing import Optional  import torch  from ..generation....

[View in documentation](sdpa_paged.py_docs.md)

### `value_states`

Occurrences: 1

Context: ...e.update(             key_states=key,             value_states=value,             layer_idx=module.layer_idx,   ...

[View in documentation](sdpa_paged.py_docs.md)

### `write_index`

Occurrences: 2

Context: ...     read_index=kwargs["read_index"],             write_index=kwargs["write_index"],         )         key = ke...

[View in documentation](sdpa_paged.py_docs.md)

