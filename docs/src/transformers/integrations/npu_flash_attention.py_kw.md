# Keywords: npu_flash_attention.py

**File**: `src/transformers/integrations/npu_flash_attention.py`
**Keywords extracted**: 27

---

## Keyword Index

### `ValueError`

Occurrences: 1

Context: ..., DOWN_RIGHT_ALIGNED_CAUSAL_MASK_MODE]:     raise ValueError(         "Environment variable `NPU_FA2_SPARSE_MO...

[View in documentation](npu_flash_attention.py_docs.md)

### `actual_seq_kvlen`

Occurrences: 2

Context: ...eqlens_q[1:].cpu().numpy().tolist()),             actual_seq_kvlen=tuple(cu_seqlens_k[1:].cpu().numpy().tolist()),  ...

[View in documentation](npu_flash_attention.py_docs.md)

### `actual_seq_qlen`

Occurrences: 2

Context: ...prob,             input_layout="TND",             actual_seq_qlen=tuple(cu_seqlens_q[1:].cpu().numpy().tolist()),  ...

[View in documentation](npu_flash_attention.py_docs.md)

### `atten_mask`

Occurrences: 3

Context: ...rob,             scale=softmax_scale,             atten_mask=attn_mask_npu,             sparse_mode=SPARSE_MOD...

[View in documentation](npu_flash_attention.py_docs.md)

### `attn_mask_npu`

Occurrences: 4

Context: ...p_prob, scale=softmax_scale)[0]     else:         attn_mask_npu = get_attn_mask_npu(q.device)         head_num = ...

[View in documentation](npu_flash_attention.py_docs.md)

### `cu_seqlens_k`

Occurrences: 3

Context: ..._func(     q,     k,     v,     cu_seqlens_q,     cu_seqlens_k,     max_seqlen_q=None,  # defined for aligning p...

[View in documentation](npu_flash_attention.py_docs.md)

### `cu_seqlens_q`

Occurrences: 3

Context: ..._flash_attn_varlen_func(     q,     k,     v,     cu_seqlens_q,     cu_seqlens_k,     max_seqlen_q=None,  # defi...

[View in documentation](npu_flash_attention.py_docs.md)

### `dropout_p`

Occurrences: 4

Context: ...def npu_flash_attn_func(     q,     k,     v,     dropout_p=0.0,     softmax_scale=None,     causal=False,   ...

[View in documentation](npu_flash_attention.py_docs.md)

### `get_attn_mask_npu`

Occurrences: 3

Context: ...sal mask)."     )  ATTN_MASK_NPU_CACHE = {}   def get_attn_mask_npu(device):     """Get or create attention mask for ...

[View in documentation](npu_flash_attention.py_docs.md)

### `head_num`

Occurrences: 8

Context: ...ath.sqrt(q.shape[-1])      if not causal:         head_num = q.shape[2]         output = npu_fusion_attentio...

[View in documentation](npu_flash_attention.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...import math import os  import torch  from ..utils.import_utils import is_torch_npu_available   if is_torch_npu_a...

[View in documentation](npu_flash_attention.py_docs.md)

### `input_layout`

Occurrences: 2

Context: ...ale,             keep_prob=keep_prob,             input_layout="TND",             actual_seq_qlen=tuple(cu_seqle...

[View in documentation](npu_flash_attention.py_docs.md)

### `is_npu_fa2_top_left_aligned_causal_mask`

Occurrences: 1

Context: ...ol()     return ATTN_MASK_NPU_CACHE[device]   def is_npu_fa2_top_left_aligned_causal_mask():     return SPARSE_MODE == TOP_LEFT_ALIGNED_CAU...

[View in documentation](npu_flash_attention.py_docs.md)

### `is_torch_npu_available`

Occurrences: 3

Context: ...s  import torch  from ..utils.import_utils import is_torch_npu_available   if is_torch_npu_available():     from torch_npu...

[View in documentation](npu_flash_attention.py_docs.md)

### `keep_prob`

Occurrences: 10

Context: ...cale=None,     causal=False,     **kwargs, ):     keep_prob = 1.0 - dropout_p      if softmax_scale is None: ...

[View in documentation](npu_flash_attention.py_docs.md)

### `math`

Occurrences: 3

Context: ...ions and # limitations under the License.  import math import os  import torch  from ..utils.import_util...

[View in documentation](npu_flash_attention.py_docs.md)

### `max_seqlen_k`

Occurrences: 1

Context: ...r with corresponding function in `flash-attn`     max_seqlen_k=None,  # defined for aligning params order with c...

[View in documentation](npu_flash_attention.py_docs.md)

### `max_seqlen_q`

Occurrences: 1

Context: ...k,     v,     cu_seqlens_q,     cu_seqlens_k,     max_seqlen_q=None,  # defined for aligning params order with c...

[View in documentation](npu_flash_attention.py_docs.md)

### `npu_flash_attn_func`

Occurrences: 1

Context: ...MODE if is_torch_npu_available() else False   def npu_flash_attn_func(     q,     k,     v,     dropout_p=0.0,     soft...

[View in documentation](npu_flash_attention.py_docs.md)

### `npu_flash_attn_varlen_func`

Occurrences: 1

Context: ...PARSE_MODE,         )[0]      return output   def npu_flash_attn_varlen_func(     q,     k,     v,     cu_seqlens_q,     cu_se...

[View in documentation](npu_flash_attention.py_docs.md)

### `npu_fusion_attention`

Occurrences: 5

Context: ..._torch_npu_available():     from torch_npu import npu_fusion_attention   # FlashAttention2 is supported on Ascend NPU wi...

[View in documentation](npu_flash_attention.py_docs.md)

### `padding_mask`

Occurrences: 1

Context: ...      head_num,             pse=None,             padding_mask=None,             atten_mask=attn_mask_npu,      ...

[View in documentation](npu_flash_attention.py_docs.md)

### `softmax_scale`

Occurrences: 10

Context: ...func(     q,     k,     v,     dropout_p=0.0,     softmax_scale=None,     causal=False,     **kwargs, ):     keep...

[View in documentation](npu_flash_attention.py_docs.md)

### `sparse_mode`

Occurrences: 2

Context: ...            atten_mask=attn_mask_npu,             sparse_mode=SPARSE_MODE,         )[0]      return output   de...

[View in documentation](npu_flash_attention.py_docs.md)

### `torch`

Occurrences: 3

Context: ...under the License.  import math import os  import torch  from ..utils.import_utils import is_torch_npu_av...

[View in documentation](npu_flash_attention.py_docs.md)

### `torch_npu`

Occurrences: 1

Context: ...available   if is_torch_npu_available():     from torch_npu import npu_fusion_attention   # FlashAttention2 i...

[View in documentation](npu_flash_attention.py_docs.md)

