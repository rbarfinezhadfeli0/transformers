# Keywords: modular_helium.py

**File**: `src/transformers/models/helium/modular_helium.py`
**Keywords extracted**: 62

---

## Keyword Index

### `GemmaForCausalLM`

Occurrences: 2

Context: ...import logging from ..gemma.modeling_gemma import GemmaForCausalLM, GemmaForSequenceClassification, GemmaForTokenCla...

[View in documentation](modular_helium.py_docs.md)

### `GemmaForSequenceClassification`

Occurrences: 2

Context: ...m ..gemma.modeling_gemma import GemmaForCausalLM, GemmaForSequenceClassification, GemmaForTokenClassification from ..granite.model...

[View in documentation](modular_helium.py_docs.md)

### `GemmaForTokenClassification`

Occurrences: 2

Context: ...GemmaForCausalLM, GemmaForSequenceClassification, GemmaForTokenClassification from ..granite.modeling_granite import GraniteAtt...

[View in documentation](modular_helium.py_docs.md)

### `GraniteAttention`

Occurrences: 2

Context: ...sification from ..granite.modeling_granite import GraniteAttention from ..llama.modeling_llama import LlamaDecoderLa...

[View in documentation](modular_helium.py_docs.md)

### `HeliumAttention`

Occurrences: 1

Context: ...lf(k) * sin)      return q_embed, k_embed   class HeliumAttention(GraniteAttention):     def __init__(self, config:...

[View in documentation](modular_helium.py_docs.md)

### `HeliumConfig`

Occurrences: 4

Context: ...RotaryEmbedding from .configuration_helium import HeliumConfig   logger = logging.get_logger(__name__)   class H...

[View in documentation](modular_helium.py_docs.md)

### `HeliumDecoderLayer`

Occurrences: 2

Context: ...lf.scaling = 1 / math.sqrt(self.head_dim)   class HeliumDecoderLayer(LlamaDecoderLayer):     def __init__(self, config...

[View in documentation](modular_helium.py_docs.md)

### `HeliumForCausalLM`

Occurrences: 2

Context: ...final processing         self.post_init()   class HeliumForCausalLM(GemmaForCausalLM):     pass   class HeliumForSequ...

[View in documentation](modular_helium.py_docs.md)

### `HeliumForSequenceClassification`

Occurrences: 2

Context: ...umForCausalLM(GemmaForCausalLM):     pass   class HeliumForSequenceClassification(GemmaForSequenceClassification):     pass   class...

[View in documentation](modular_helium.py_docs.md)

### `HeliumForTokenClassification`

Occurrences: 2

Context: ...GemmaForSequenceClassification):     pass   class HeliumForTokenClassification(GemmaForTokenClassification):     pass   __all__ ...

[View in documentation](modular_helium.py_docs.md)

### `HeliumMLP`

Occurrences: 2

Context: ...Embedding(LlamaRotaryEmbedding):     pass   class HeliumMLP(LlamaMLP):     pass   def rotate_half(x):     """...

[View in documentation](modular_helium.py_docs.md)

### `HeliumModel`

Occurrences: 2

Context: ...inedModel(LlamaPreTrainedModel):     pass   class HeliumModel(HeliumPreTrainedModel, LlamaModel):     def __ini...

[View in documentation](modular_helium.py_docs.md)

### `HeliumPreTrainedModel`

Occurrences: 3

Context: ...fig.hidden_size, eps=config.rms_norm_eps)   class HeliumPreTrainedModel(LlamaPreTrainedModel):     pass   class HeliumMod...

[View in documentation](modular_helium.py_docs.md)

### `HeliumRMSNorm`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class HeliumRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modular_helium.py_docs.md)

### `HeliumRotaryEmbedding`

Occurrences: 1

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class HeliumRotaryEmbedding(LlamaRotaryEmbedding):     pass   class HeliumMLP...

[View in documentation](modular_helium.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The Kyutai and HuggingFace Inc. teams. All rights reserved. # # # Licensed u...

[View in documentation](modular_helium.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 2

Context: ...aniteAttention from ..llama.modeling_llama import LlamaDecoderLayer, LlamaMLP, LlamaModel, LlamaPreTrainedModel, Llam...

[View in documentation](modular_helium.py_docs.md)

### `LlamaModel`

Occurrences: 2

Context: ...odeling_llama import LlamaDecoderLayer, LlamaMLP, LlamaModel, LlamaPreTrainedModel, LlamaRotaryEmbedding from ...

[View in documentation](modular_helium.py_docs.md)

### `LlamaPreTrainedModel`

Occurrences: 2

Context: ...a import LlamaDecoderLayer, LlamaMLP, LlamaModel, LlamaPreTrainedModel, LlamaRotaryEmbedding from .configuration_helium ...

[View in documentation](modular_helium.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 2

Context: ...ayer, LlamaMLP, LlamaModel, LlamaPreTrainedModel, LlamaRotaryEmbedding from .configuration_helium import HeliumConfig   ...

[View in documentation](modular_helium.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...super().__init__(config)         self.layers = nn.ModuleList(             [HeliumDecoderLayer(config, layer_id...

[View in documentation](modular_helium.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...under the License. import math from typing import Optional  import torch import torch.nn as nn  from ...util...

[View in documentation](modular_helium.py_docs.md)

### `__init__`

Occurrences: 8

Context: ...name__)   class HeliumRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         super().__i...

[View in documentation](modular_helium.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 1

Context: ... torch.stack((-x2, x1), dim=-1).flatten(-2)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modular_helium.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modular_helium.py_docs.md)

### `configuration_helium`

Occurrences: 1

Context: ... LlamaPreTrainedModel, LlamaRotaryEmbedding from .configuration_helium import HeliumConfig   logger = logging.get_logger...

[View in documentation](modular_helium.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...loat32) * hidden_states).to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modular_helium.py_docs.md)

### `forward`

Occurrences: 1

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidde...

[View in documentation](modular_helium.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ion_helium import HeliumConfig   logger = logging.get_logger(__name__)   class HeliumRMSNorm(nn.Module):     d...

[View in documentation](modular_helium.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...idden_size, eps=config.rms_norm_eps)         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modular_helium.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...osition_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the shape [ba...

[View in documentation](modular_helium.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ... HeliumRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         super().__init__()         se...

[View in documentation](modular_helium.py_docs.md)

### `hidden_states`

Occurrences: 8

Context: ...elf.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype      ...

[View in documentation](modular_helium.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modular_helium.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...        self.mlp = HeliumMLP(config)         self.input_layernorm = HeliumRMSNorm(config.hidden_size, eps=config.rm...

[View in documentation](modular_helium.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)      return ...

[View in documentation](modular_helium.py_docs.md)

### `layer_idx`

Occurrences: 6

Context: ...on):     def __init__(self, config: HeliumConfig, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modular_helium.py_docs.md)

### `logging`

Occurrences: 2

Context: ...torch import torch.nn as nn  from ...utils import logging from ..gemma.modeling_gemma import GemmaForCausal...

[View in documentation](modular_helium.py_docs.md)

### `math`

Occurrences: 2

Context: ...sions and # limitations under the License. import math from typing import Optional  import torch import ...

[View in documentation](modular_helium.py_docs.md)

### `modeling_gemma`

Occurrences: 1

Context: ... as nn  from ...utils import logging from ..gemma.modeling_gemma import GemmaForCausalLM, GemmaForSequenceClassifi...

[View in documentation](modular_helium.py_docs.md)

### `modeling_granite`

Occurrences: 1

Context: ...ation, GemmaForTokenClassification from ..granite.modeling_granite import GraniteAttention from ..llama.modeling_lla...

[View in documentation](modular_helium.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...ling_granite import GraniteAttention from ..llama.modeling_llama import LlamaDecoderLayer, LlamaMLP, LlamaModel, L...

[View in documentation](modular_helium.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = HeliumRMSNorm(con...

[View in documentation](modular_helium.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ... super().__init__(config, layer_idx)         self.o_proj = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modular_helium.py_docs.md)

### `position_ids`

Occurrences: 8

Context: ...en(-2)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Pos...

[View in documentation](modular_helium.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = HeliumRMSNorm(config.hidden_size, eps=config.rm...

[View in documentation](modular_helium.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()   class HeliumForCausalLM(GemmaForCausalLM):   ...

[View in documentation](modular_helium.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...shape[-1] // 2].repeat_interleave(2, dim=-1)      q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modular_helium.py_docs.md)

### `repeat_interleave`

Occurrences: 2

Context: ...al shape     cos = cos[..., : cos.shape[-1] // 2].repeat_interleave(2, dim=-1)     sin = sin[..., : sin.shape[-1] // ...

[View in documentation](modular_helium.py_docs.md)

### `rms_norm_eps`

Occurrences: 3

Context: ...rm = HeliumRMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = HeliumRM...

[View in documentation](modular_helium.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ... pass   class HeliumMLP(LlamaMLP):     pass   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modular_helium.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the...

[View in documentation](modular_helium.py_docs.md)

### `torch`

Occurrences: 13

Context: .... import math from typing import Optional  import torch import torch.nn as nn  from ...utils import loggi...

[View in documentation](modular_helium.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ... from typing import Optional  import torch import torch.nn as nn  from ...utils import logging from ..gemma....

[View in documentation](modular_helium.py_docs.md)

### `typing`

Occurrences: 1

Context: ...# limitations under the License. import math from typing import Optional  import torch import torch.nn as ...

[View in documentation](modular_helium.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modular_helium.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modular_helium.py_docs.md)

