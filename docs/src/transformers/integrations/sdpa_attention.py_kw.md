# Keywords: sdpa_attention.py

**File**: `src/transformers/integrations/sdpa_attention.py`
**Keywords extracted**: 36

---

## Keyword Index

### `FlashAttentionScore`

Occurrences: 4

Context: ...he Ascend NPU's SDPA interface cannot utilize the FlashAttentionScore operator，     # and falls back to small-operator ...

[View in documentation](sdpa_attention.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...from typing import Optional  import torch  from ..utils import is_torch_npu_a...

[View in documentation](sdpa_attention.py_docs.md)

### `SymBool`

Occurrences: 1

Context: ...h     #   `argument 'is_causal' must be bool, not SymBool`.     is_causal = query.shape[2] > 1 and attentio...

[View in documentation](sdpa_attention.py_docs.md)

### `accept_dev`

Occurrences: 2

Context: ...equal_than_2_5 = is_torch_greater_or_equal("2.5", accept_dev=True) _is_torch_greater_or_equal_than_2_8 = is_to...

[View in documentation](sdpa_attention.py_docs.md)

### `attention_mask`

Occurrences: 14

Context: ...ds * n_rep, slen, head_dim)   def use_gqa_in_sdpa(attention_mask: Optional[torch.Tensor], key: torch.Tensor) -> bo...

[View in documentation](sdpa_attention.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ...       query,         key,         value,         attn_mask=attention_mask,         dropout_p=dropout,       ...

[View in documentation](sdpa_attention.py_docs.md)

### `attn_output`

Occurrences: 4

Context: ..._not(attention_mask.bool()).to(query.device)      attn_output = torch.nn.functional.scaled_dot_product_attentio...

[View in documentation](sdpa_attention.py_docs.md)

### `dropout_p`

Occurrences: 1

Context: ... value,         attn_mask=attention_mask,         dropout_p=dropout,         scale=scaling,         is_causal...

[View in documentation](sdpa_attention.py_docs.md)

### `enable_gqa`

Occurrences: 1

Context: ...groups)         else:             sdpa_kwargs = {"enable_gqa": True}      # Instead of relying on the value se...

[View in documentation](sdpa_attention.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...port is_torch_greater_or_equal   logger = logging.get_logger(__name__)   _is_torch_greater_or_equal_than_2_5 =...

[View in documentation](sdpa_attention.py_docs.md)

### `head_dim`

Occurrences: 5

Context: ... go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim...

[View in documentation](sdpa_attention.py_docs.md)

### `hidden_states`

Occurrences: 6

Context: ...ilable = is_torch_npu_available()   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     "...

[View in documentation](sdpa_attention.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...ble, is_torch_xpu_available, logging from ..utils.import_utils import is_torch_greater_or_equal   logger = loggi...

[View in documentation](sdpa_attention.py_docs.md)

### `is_causal`

Occurrences: 17

Context: ...t = 0.0,     scaling: Optional[float] = None,     is_causal: Optional[bool] = None,     **kwargs, ) -> tuple[...

[View in documentation](sdpa_attention.py_docs.md)

### `is_torch_greater_or_equal`

Occurrences: 3

Context: ...ailable, logging from ..utils.import_utils import is_torch_greater_or_equal   logger = logging.get_logger(__name__)   _is_tor...

[View in documentation](sdpa_attention.py_docs.md)

### `is_torch_npu_available`

Occurrences: 2

Context: ...mport Optional  import torch  from ..utils import is_torch_npu_available, is_torch_xpu_available, logging from ..utils.imp...

[View in documentation](sdpa_attention.py_docs.md)

### `is_torch_xpu_available`

Occurrences: 2

Context: ...orch  from ..utils import is_torch_npu_available, is_torch_xpu_available, logging from ..utils.import_utils import is_torc...

[View in documentation](sdpa_attention.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ... kernel that only accepts bools.     if torch.jit.is_tracing() and isinstance(is_causal, torch.Tensor):       ...

[View in documentation](sdpa_attention.py_docs.md)

### `logical_not`

Occurrences: 1

Context: ...e performance.             attention_mask = torch.logical_not(attention_mask.bool()).to(query.device)      attn...

[View in documentation](sdpa_attention.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...le()   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](sdpa_attention.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim)     """     batch, num_key_val...

[View in documentation](sdpa_attention.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...   )     sdpa_kwargs = {}     if hasattr(module, "num_key_value_groups"):         if not use_gqa_in_sdpa(attention_mask,...

[View in documentation](sdpa_attention.py_docs.md)

### `num_key_value_heads`

Occurrences: 4

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](sdpa_attention.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ... -> tuple[torch.Tensor, None]:     if kwargs.get("output_attentions", False):         logger.warning_once(           ...

[View in documentation](sdpa_attention.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](sdpa_attention.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ...ch_npu_available = is_torch_npu_available()   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](sdpa_attention.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...ry.device)      attn_output = torch.nn.functional.scaled_dot_product_attention(         query,         key,         value,      ...

[View in documentation](sdpa_attention.py_docs.md)

### `sdpa_attention_forward`

Occurrences: 1

Context: ...r_equal_than_2_5 and attention_mask is None   def sdpa_attention_forward(     module: torch.nn.Module,     query: torch.Te...

[View in documentation](sdpa_attention.py_docs.md)

### `sdpa_kwargs`

Occurrences: 3

Context: ...if you want any of these features."         )     sdpa_kwargs = {}     if hasattr(module, "num_key_value_groups...

[View in documentation](sdpa_attention.py_docs.md)

### `torch`

Occurrences: 20

Context: ...from typing import Optional  import torch  from ..utils import is_torch_npu_available, is_t...

[View in documentation](sdpa_attention.py_docs.md)

### `typing`

Occurrences: 1

Context: ...from typing import Optional  import torch  from ..utils impor...

[View in documentation](sdpa_attention.py_docs.md)

### `use_gqa_in_sdpa`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def use_gqa_in_sdpa(attention_mask: Optional[torch.Tensor], key: torc...

[View in documentation](sdpa_attention.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...s.get("output_attentions", False):         logger.warning_once(             "`sdpa` attention does not support `...

[View in documentation](sdpa_attention.py_docs.md)

