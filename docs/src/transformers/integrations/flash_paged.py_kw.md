# Keywords: flash_paged.py

**File**: `src/transformers/integrations/flash_paged.py`
**Keywords extracted**: 41

---

## Keyword Index

### `FLASH_ATTN_VARLEN_FUNC`

Occurrences: 3

Context: ...ort flash_attn_varlen_func  # noqa: F401          FLASH_ATTN_VARLEN_FUNC = flash_attn_varlen_func     else:         raise ...

[View in documentation](flash_paged.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...from typing import Optional  import torch  from ..generation.continuous_batch...

[View in documentation](flash_paged.py_docs.md)

### `PagedAttentionCache`

Occurrences: 2

Context: ...rch  from ..generation.continuous_batching import PagedAttentionCache from ..utils import is_flash_attn_2_available   #...

[View in documentation](flash_paged.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ... = flash_attn_varlen_func     else:         raise RuntimeError(             "Flash Attention 2 is not installed....

[View in documentation](flash_paged.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...or,     k: torch.Tensor,     v: torch.Tensor,     attention_mask: Optional[torch.Tensor] = None,     cache: PagedA...

[View in documentation](flash_paged.py_docs.md)

### `attn_output`

Occurrences: 5

Context: ...s.get("s_aux")} if "s_aux" in kwargs else {}      attn_output = flash_attn_varlen_func(         q.transpose(1, ...

[View in documentation](flash_paged.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...able it can be the full v         cu_seq_lens_q: (batch_size + 1,), dtype torch.int32. The cumulative sequence...

[View in documentation](flash_paged.py_docs.md)

### `continuous_batching`

Occurrences: 1

Context: ... import Optional  import torch  from ..generation.continuous_batching import PagedAttentionCache from ..utils import is...

[View in documentation](flash_paged.py_docs.md)

### `cu_seq_lens_k`

Occurrences: 6

Context: ...ttentionCache = None,     cu_seq_lens_q=None,     cu_seq_lens_k=None,     max_seqlen_q=None,     max_seqlen_k=Non...

[View in documentation](flash_paged.py_docs.md)

### `cu_seq_lens_q`

Occurrences: 3

Context: ... None,     cache: PagedAttentionCache = None,     cu_seq_lens_q=None,     cu_seq_lens_k=None,     max_seqlen_q=No...

[View in documentation](flash_paged.py_docs.md)

### `custom_kwargs`

Occurrences: 2

Context: ...sh_attn_varlen_func = FLASH_ATTN_VARLEN_FUNC      custom_kwargs = {"s_aux": kwargs.get("s_aux")} if "s_aux" in kw...

[View in documentation](flash_paged.py_docs.md)

### `dropout_p`

Occurrences: 1

Context: ...Maximum key sequence length in the batch.         dropout_p: float. Dropout probability.         softmax_scal...

[View in documentation](flash_paged.py_docs.md)

### `flash_attn`

Occurrences: 1

Context: ...     if is_flash_attn_2_available():         from flash_attn import flash_attn_varlen_func  # noqa: F401      ...

[View in documentation](flash_paged.py_docs.md)

### `flash_attn_varlen_func`

Occurrences: 9

Context: ...ttn_2_available():         from flash_attn import flash_attn_varlen_func  # noqa: F401          FLASH_ATTN_VARLEN_FUNC = f...

[View in documentation](flash_paged.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ... (module.sliding_window - 1, 0)     layer_type = "full_attention" if sliding_window == (-1, -1) else "sliding_atte...

[View in documentation](flash_paged.py_docs.md)

### `head_dim`

Occurrences: 2

Context: ...hape of k and v from [1, num_kv_heads, seqlen_kv, head_dim] to [-1, num_kv_heads, head_dim]     if cache is ...

[View in documentation](flash_paged.py_docs.md)

### `is_flash_attn_2_available`

Occurrences: 2

Context: ...ng import PagedAttentionCache from ..utils import is_flash_attn_2_available   # For some reason, if we dont assign the functi...

[View in documentation](flash_paged.py_docs.md)

### `key_states`

Occurrences: 1

Context: ...ot None:         k, v = cache.update(             key_states=k,             value_states=v,             layer_...

[View in documentation](flash_paged.py_docs.md)

### `layer_idx`

Occurrences: 2

Context: ...states=k,             value_states=v,             layer_idx=module.layer_idx,             read_index=kwargs["...

[View in documentation](flash_paged.py_docs.md)

### `layer_type`

Occurrences: 3

Context: ...", False) else (module.sliding_window - 1, 0)     layer_type = "full_attention" if sliding_window == (-1, -1) ...

[View in documentation](flash_paged.py_docs.md)

### `max_seqlen_k`

Occurrences: 5

Context: ...   cu_seq_lens_k=None,     max_seqlen_q=None,     max_seqlen_k=None,     implementation=None,     **kwargs, ) ->...

[View in documentation](flash_paged.py_docs.md)

### `max_seqlen_q`

Occurrences: 3

Context: ...  cu_seq_lens_q=None,     cu_seq_lens_k=None,     max_seqlen_q=None,     max_seqlen_k=None,     implementation=N...

[View in documentation](flash_paged.py_docs.md)

### `nheads_k`

Occurrences: 2

Context: ...f query tokens in the batch.         k: (total_k, nheads_k, headdim), where total_k = total number of key to...

[View in documentation](flash_paged.py_docs.md)

### `num_kv_heads`

Occurrences: 2

Context: ...  # .update changes the shape of k and v from [1, num_kv_heads, seqlen_kv, head_dim] to [-1, num_kv_heads, head_...

[View in documentation](flash_paged.py_docs.md)

### `paged_attention_forward`

Occurrences: 1

Context: ..._attn_varlen_func is not available: {msg}")   def paged_attention_forward(     module: torch.nn.Module,     q: torch.Tensor...

[View in documentation](flash_paged.py_docs.md)

### `perf_infer_gpu_one`

Occurrences: 1

Context: ...refer to https://huggingface.co/docs/transformers/perf_infer_gpu_one#flashattention-2 to install it"         ) except ...

[View in documentation](flash_paged.py_docs.md)

### `read_index`

Occurrences: 2

Context: ...          layer_idx=module.layer_idx,             read_index=kwargs["read_index"],             write_index=kwa...

[View in documentation](flash_paged.py_docs.md)

### `s_aux`

Occurrences: 3

Context: ...c = FLASH_ATTN_VARLEN_FUNC      custom_kwargs = {"s_aux": kwargs.get("s_aux")} if "s_aux" in kwargs else ...

[View in documentation](flash_paged.py_docs.md)

### `seqlen_kv`

Occurrences: 1

Context: ...anges the shape of k and v from [1, num_kv_heads, seqlen_kv, head_dim] to [-1, num_kv_heads, head_dim]     if...

[View in documentation](flash_paged.py_docs.md)

### `sliding_attention`

Occurrences: 1

Context: ...ll_attention" if sliding_window == (-1, -1) else "sliding_attention"      # .update changes the shape of k and v from...

[View in documentation](flash_paged.py_docs.md)

### `sliding_window`

Occurrences: 5

Context: ... > 0 activates softcapping attention.     """     sliding_window = (-1, -1) if not getattr(module, "sliding_window...

[View in documentation](flash_paged.py_docs.md)

### `softmax_scale`

Occurrences: 2

Context: ...   dropout_p: float. Dropout probability.         softmax_scale: float. The scaling of QK^T before applying softm...

[View in documentation](flash_paged.py_docs.md)

### `torch`

Occurrences: 11

Context: ...from typing import Optional  import torch  from ..generation.continuous_batching import Pag...

[View in documentation](flash_paged.py_docs.md)

### `total_k`

Occurrences: 4

Context: ... number of query tokens in the batch.         k: (total_k, nheads_k, headdim), where total_k = total number...

[View in documentation](flash_paged.py_docs.md)

### `total_q`

Occurrences: 2

Context: ... for efficient processing.      Args:         q: (total_q, nheads, headdim), where total_q = total number o...

[View in documentation](flash_paged.py_docs.md)

### `typing`

Occurrences: 1

Context: ...from typing import Optional  import torch  from ..generation....

[View in documentation](flash_paged.py_docs.md)

### `value_states`

Occurrences: 1

Context: ...che.update(             key_states=k,             value_states=v,             layer_idx=module.layer_idx,       ...

[View in documentation](flash_paged.py_docs.md)

### `window_size`

Occurrences: 2

Context: ...ask (e.g., for auto-regressive modeling).         window_size: (left, right). If not (-1, -1), implements slidi...

[View in documentation](flash_paged.py_docs.md)

### `write_index`

Occurrences: 2

Context: ...     read_index=kwargs["read_index"],             write_index=kwargs["write_index"],         )      # Retrieve ...

[View in documentation](flash_paged.py_docs.md)

