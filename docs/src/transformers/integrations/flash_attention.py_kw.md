# Keywords: flash_attention.py

**File**: `src/transformers/integrations/flash_attention.py`
**Keywords extracted**: 30

---

## Keyword Index

### `FlashAttention`

Occurrences: 1

Context: ...has shape  with a zero dimension.\n"             "FlashAttention does not support inputs with dim=0.\n"           ...

[View in documentation](flash_attention.py_docs.md)

### `LayerNorms`

Occurrences: 1

Context: ... & inference so it is recommended to not cast the LayerNorms     # in fp32. (usually our RMSNorm modules handl...

[View in documentation](flash_attention.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...from typing import Optional  import torch  from ..modeling_flash_attention_ut...

[View in documentation](flash_attention.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...y(dim == 0 for dim in query.shape):         raise ValueError(             "Tensor query has shape  with a zero...

[View in documentation](flash_attention.py_docs.md)

### `_flash_attention_forward`

Occurrences: 2

Context: ...rch  from ..modeling_flash_attention_utils import _flash_attention_forward, flash_attn_supports_top_left_mask from ..utils i...

[View in documentation](flash_attention.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     dropout: float = 0.0...

[View in documentation](flash_attention.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ..._mask,         target_dtype=target_dtype,         attn_implementation=module.config._attn_implementation,         layer...

[View in documentation](flash_attention.py_docs.md)

### `attn_output`

Occurrences: 2

Context: ... is_causal is not None else module.is_causal      attn_output = _flash_attention_forward(         query,       ...

[View in documentation](flash_attention.py_docs.md)

### `flash_attention_forward`

Occurrences: 1

Context: ...ch.nn.Linear)).weight.dtype     return None   def flash_attention_forward(     module: torch.nn.Module,     query: torch.Te...

[View in documentation](flash_attention.py_docs.md)

### `flash_attn_supports_top_left_mask`

Occurrences: 2

Context: ..._attention_utils import _flash_attention_forward, flash_attn_supports_top_left_mask from ..utils import logging   logger = logging.ge...

[View in documentation](flash_attention.py_docs.md)

### `get_autocast_gpu_dtype`

Occurrences: 1

Context: ...h.is_autocast_enabled():             return torch.get_autocast_gpu_dtype()         # Handle the case where the model is qu...

[View in documentation](flash_attention.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...sk from ..utils import logging   logger = logging.get_logger(__name__)  _use_top_left_mask = flash_attn_suppor...

[View in documentation](flash_attention.py_docs.md)

### `get_target_dtype`

Occurrences: 2

Context: ..._mask = flash_attn_supports_top_left_mask()   def get_target_dtype(query: torch.Tensor, module: torch.nn.Module) -> ...

[View in documentation](flash_attention.py_docs.md)

### `is_autocast_enabled`

Occurrences: 1

Context: ...if query.dtype == torch.float32:         if torch.is_autocast_enabled():             return torch.get_autocast_gpu_dtyp...

[View in documentation](flash_attention.py_docs.md)

### `is_causal`

Occurrences: 8

Context: ... = None,     softcap: Optional[float] = None,     is_causal: Optional[bool] = None,     **kwargs, ) -> tuple[...

[View in documentation](flash_attention.py_docs.md)

### `layer_idx`

Occurrences: 3

Context: ...ation=module.config._attn_implementation,         layer_idx=module.layer_idx if hasattr(module, "layer_idx") ...

[View in documentation](flash_attention.py_docs.md)

### `logging`

Occurrences: 2

Context: ...h_attn_supports_top_left_mask from ..utils import logging   logger = logging.get_logger(__name__)  _use_top...

[View in documentation](flash_attention.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...from typing import Optional  import torch  from ..modeling_flash_attention_utils import _flash_attention_forward, flash_attn_suppo...

[View in documentation](flash_attention.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ... -> tuple[torch.Tensor, None]:     if kwargs.get("output_attentions", False):         logger.warning_once(           ...

[View in documentation](flash_attention.py_docs.md)

### `query_length`

Occurrences: 1

Context: ...y,         value,         attention_mask,         query_length=seq_len,         is_causal=is_causal,         dro...

[View in documentation](flash_attention.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...        )      # This is before the transpose     seq_len = query.shape[2]      if any(dim == 0 for dim in ...

[View in documentation](flash_attention.py_docs.md)

### `sliding_window`

Occurrences: 3

Context: ...t = 0.0,     scaling: Optional[float] = None,     sliding_window: Optional[int] = None,     softcap: Optional[floa...

[View in documentation](flash_attention.py_docs.md)

### `softmax_scale`

Occurrences: 1

Context: ...ausal=is_causal,         dropout=dropout,         softmax_scale=scaling,         sliding_window=sliding_window,  ...

[View in documentation](flash_attention.py_docs.md)

### `target_dtype`

Occurrences: 3

Context: ...ally our RMSNorm modules handle it correctly)     target_dtype = get_target_dtype(query, module)      # Instead ...

[View in documentation](flash_attention.py_docs.md)

### `torch`

Occurrences: 14

Context: ...from typing import Optional  import torch  from ..modeling_flash_attention_utils import _fl...

[View in documentation](flash_attention.py_docs.md)

### `typing`

Occurrences: 1

Context: ...from typing import Optional  import torch  from ..modeling_fl...

[View in documentation](flash_attention.py_docs.md)

### `use_top_left_mask`

Occurrences: 1

Context: ...=sliding_window,         softcap=softcap,         use_top_left_mask=_use_top_left_mask,         target_dtype=target_d...

[View in documentation](flash_attention.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...s.get("output_attentions", False):         logger.warning_once(             "`flash_attention_2` does not suppor...

[View in documentation](flash_attention.py_docs.md)

