# Keywords: modular_glm.py

**File**: `src/transformers/models/glm/modular_glm.py`
**Keywords extracted**: 54

---

## Keyword Index

### `GlmAttention`

Occurrences: 1

Context: ...ass], dim=-1)     return q_embed, k_embed   class GlmAttention(LlamaAttention):     def __init__(self, config: G...

[View in documentation](modular_glm.py_docs.md)

### `GlmConfig`

Occurrences: 3

Context: ...hi3 import Phi3MLP from .configuration_glm import GlmConfig   logger = logging.get_logger(__name__)  _CHECKPO...

[View in documentation](modular_glm.py_docs.md)

### `GlmForCausalLM`

Occurrences: 2

Context: ...head_dim, config.hidden_size, bias=False)   class GlmForCausalLM(LlamaForCausalLM):     pass   class GlmForSequenc...

[View in documentation](modular_glm.py_docs.md)

### `GlmForSequenceClassification`

Occurrences: 2

Context: ...lmForCausalLM(LlamaForCausalLM):     pass   class GlmForSequenceClassification(LlamaForSequenceClassification):     pass   class...

[View in documentation](modular_glm.py_docs.md)

### `GlmForTokenClassification`

Occurrences: 2

Context: ...LlamaForSequenceClassification):     pass   class GlmForTokenClassification(LlamaForTokenClassification):     pass   __all__ ...

[View in documentation](modular_glm.py_docs.md)

### `GlmMLP`

Occurrences: 1

Context: ...)  _CHECKPOINT_FOR_DOC = "THUDM/glm-4-9b"   class GlmMLP(Phi3MLP):     pass   class GlmRotaryEmbedding(Lla...

[View in documentation](modular_glm.py_docs.md)

### `GlmModel`

Occurrences: 1

Context: ... = [     "GlmPreTrainedModel",  # noqa: F822     "GlmModel",  # noqa: F822     "GlmForCausalLM",     "GlmFor...

[View in documentation](modular_glm.py_docs.md)

### `GlmPreTrainedModel`

Occurrences: 1

Context: ...TokenClassification):     pass   __all__ = [     "GlmPreTrainedModel",  # noqa: F822     "GlmModel",  # noqa: F822    ...

[View in documentation](modular_glm.py_docs.md)

### `GlmRotaryEmbedding`

Occurrences: 1

Context: ...m-4-9b"   class GlmMLP(Phi3MLP):     pass   class GlmRotaryEmbedding(LlamaRotaryEmbedding):     @staticmethod     def ...

[View in documentation](modular_glm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2024 The GLM & ZhipuAI team and HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modular_glm.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ... logging from ..llama.modeling_llama import (     LlamaAttention,     LlamaForCausalLM,     LlamaForSequenceClassi...

[View in documentation](modular_glm.py_docs.md)

### `LlamaForSequenceClassification`

Occurrences: 2

Context: ...t (     LlamaAttention,     LlamaForCausalLM,     LlamaForSequenceClassification,     LlamaForTokenClassification,     LlamaRotary...

[View in documentation](modular_glm.py_docs.md)

### `LlamaForTokenClassification`

Occurrences: 2

Context: ...CausalLM,     LlamaForSequenceClassification,     LlamaForTokenClassification,     LlamaRotaryEmbedding, ) from ..phi3.modeling...

[View in documentation](modular_glm.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 2

Context: ...ssification,     LlamaForTokenClassification,     LlamaRotaryEmbedding, ) from ..phi3.modeling_phi3 import Phi3MLP from ...

[View in documentation](modular_glm.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...limitations under the License. from typing import Optional  import torch import torch.nn as nn  from ...util...

[View in documentation](modular_glm.py_docs.md)

### `Phi3MLP`

Occurrences: 2

Context: ...taryEmbedding, ) from ..phi3.modeling_phi3 import Phi3MLP from .configuration_glm import GlmConfig   logger...

[View in documentation](modular_glm.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modular_glm.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...bed   class GlmAttention(LlamaAttention):     def __init__(self, config: GlmConfig, layer_idx: Optional[int]...

[View in documentation](modular_glm.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 1

Context: ... torch.stack((-x2, x1), dim=-1).flatten(-2)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modular_glm.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ... = int(head_dim * partial_rotary_factor)          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modular_glm.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modular_glm.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 1

Context: ...(LlamaRotaryEmbedding):     @staticmethod     def compute_default_rope_parameters(         config: Optional[GlmConfig] = None,     ...

[View in documentation](modular_glm.py_docs.md)

### `configuration_glm`

Occurrences: 1

Context: ... ) from ..phi3.modeling_phi3 import Phi3MLP from .configuration_glm import GlmConfig   logger = logging.get_logger(__...

[View in documentation](modular_glm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...iguration_glm import GlmConfig   logger = logging.get_logger(__name__)  _CHECKPOINT_FOR_DOC = "THUDM/glm-4-9b"...

[View in documentation](modular_glm.py_docs.md)

### `head_dim`

Occurrences: 7

Context: ...ttr(config, "partial_rotary_factor", 1.0)         head_dim = getattr(config, "head_dim", None) or config.hid...

[View in documentation](modular_glm.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_attention_heads         dim = int(h...

[View in documentation](modular_glm.py_docs.md)

### `inv_freq`

Occurrences: 2

Context: ...        # Compute the inverse frequencies         inv_freq = 1.0 / (             base ** (torch.arange(0, di...

[View in documentation](modular_glm.py_docs.md)

### `k_embed`

Occurrences: 4

Context: ... = (q_rot * cos) + (rotate_half(q_rot) * sin)     k_embed = (k_rot * cos) + (rotate_half(k_rot) * sin)     ...

[View in documentation](modular_glm.py_docs.md)

### `k_pass`

Occurrences: 2

Context: ......, :rotary_dim], q[..., rotary_dim:]     k_rot, k_pass = k[..., :rotary_dim], k[..., rotary_dim:]      #...

[View in documentation](modular_glm.py_docs.md)

### `k_rot`

Occurrences: 3

Context: ...ss = q[..., :rotary_dim], q[..., rotary_dim:]     k_rot, k_pass = k[..., :rotary_dim], k[..., rotary_dim:...

[View in documentation](modular_glm.py_docs.md)

### `layer_idx`

Occurrences: 2

Context: ...ntion):     def __init__(self, config: GlmConfig, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modular_glm.py_docs.md)

### `logging`

Occurrences: 2

Context: ...torch import torch.nn as nn  from ...utils import logging from ..llama.modeling_llama import (     LlamaAtt...

[View in documentation](modular_glm.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ... as nn  from ...utils import logging from ..llama.modeling_llama import (     LlamaAttention,     LlamaForCausalLM...

[View in documentation](modular_glm.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads         dim = int(head_dim * partial_rotary_facto...

[View in documentation](modular_glm.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ... super().__init__(config, layer_idx)         self.o_proj = nn.Linear(config.num_attention_heads * self.hea...

[View in documentation](modular_glm.py_docs.md)

### `partial_rotary_factor`

Occurrences: 3

Context: ...se = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config, "partial_rotary_factor", 1.0)  ...

[View in documentation](modular_glm.py_docs.md)

### `position_ids`

Occurrences: 8

Context: ...en(-2)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Pos...

[View in documentation](modular_glm.py_docs.md)

### `q_embed`

Occurrences: 4

Context: ...y embeddings on the first half or full tensor     q_embed = (q_rot * cos) + (rotate_half(q_rot) * sin)     ...

[View in documentation](modular_glm.py_docs.md)

### `q_pass`

Occurrences: 2

Context: ...enation     rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotary_dim], q[..., rotary_dim:]     k_...

[View in documentation](modular_glm.py_docs.md)

### `q_rot`

Occurrences: 3

Context: ... concatenation     rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotary_dim], q[..., rotary_dim:...

[View in documentation](modular_glm.py_docs.md)

### `repeat_interleave`

Occurrences: 2

Context: ...al shape     cos = cos[..., : cos.shape[-1] // 2].repeat_interleave(2, dim=-1)     sin = sin[..., : sin.shape[-1] // ...

[View in documentation](modular_glm.py_docs.md)

### `rope_parameters`

Occurrences: 1

Context: ... type of RoPE).         """         base = config.rope_parameters["rope_theta"]         partial_rotary_factor = get...

[View in documentation](modular_glm.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config,...

[View in documentation](modular_glm.py_docs.md)

### `rotary_dim`

Occurrences: 5

Context: ...p half or full tensor for later concatenation     rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotar...

[View in documentation](modular_glm.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...)         return inv_freq, attention_factor   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modular_glm.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modular_glm.py_docs.md)

### `torch`

Occurrences: 18

Context: ... the License. from typing import Optional  import torch import torch.nn as nn  from ...utils import loggi...

[View in documentation](modular_glm.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ... from typing import Optional  import torch import torch.nn as nn  from ...utils import logging from ..llama....

[View in documentation](modular_glm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional  import torch import torch.nn as ...

[View in documentation](modular_glm.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modular_glm.py_docs.md)

