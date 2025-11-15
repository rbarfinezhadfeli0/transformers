# Keywords: modeling_from_uppercase_model.py

**File**: `examples/modular-transformers/modeling_from_uppercase_model.py`
**Keywords extracted**: 57

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... from torch import nn  from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...tCheckpointingLayer from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from .configuration_from_uppercase_model import F...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `FloatTensor`

Occurrences: 3

Context: ...ons: Optional[bool] = False,     ) -> tuple[torch.FloatTensor]:         """         Args:             hidden_st...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `FromUppercaseModelAttention`

Occurrences: 2

Context: ...None     return attn_output, attn_weights   class FromUppercaseModelAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `FromUppercaseModelEncoderLayer`

Occurrences: 1

Context: ...dden_states)         return hidden_states   class FromUppercaseModelEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `FromUppercaseModelMLP`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class FromUppercaseModelMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `FromUppercaseModelTextConfig`

Occurrences: 3

Context: ...S from .configuration_from_uppercase_model import FromUppercaseModelTextConfig, FromUppercaseModelVisionConfig   def eager_atten...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `FromUppercaseModelVisionConfig`

Occurrences: 3

Context: ...ercase_model import FromUppercaseModelTextConfig, FromUppercaseModelVisionConfig   def eager_attention_forward(     module: nn.Mod...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...elAttention(config)         self.layer_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)       ...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `Optional`

Occurrences: 7

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...lf.num_heads != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...rom 'Attention Is All You Need' paper"""      def __init__(self, config: Union[FromUppercaseModelVisionConfi...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...nit__()         self.config = config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...self.head_dim**-0.5         self.dropout = config.attention_dropout         self.is_causal = False          self.k_pr...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...  attention_mask = causal_attention_mask          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `attention_mask`

Occurrences: 14

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `attn_weights`

Occurrences: 15

Context: ...put_attentions: bool = True,     **kwargs, ):     attn_weights = torch.matmul(query, key.transpose(-1, -2)) * sc...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...""Input shape: Batch x Time x Channel"""          batch_size, seq_length, embed_dim = hidden_states.shape     ...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `causal_attention_mask`

Occurrences: 11

Context: ...tion_mask: Optional[torch.Tensor] = None,         causal_attention_mask: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `configuration_from_uppercase_model`

Occurrences: 1

Context: ...deling_utils import ALL_ATTENTION_FUNCTIONS from .configuration_from_uppercase_model import FromUppercaseModelTextConfig, FromUppercas...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...lTextConfig, FromUppercaseModelVisionConfig   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `embed_dim`

Occurrences: 20

Context: ...nit__()         self.config = config         self.embed_dim = config.hidden_size         self.num_heads = con...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...y large negative values.                 `(config.encoder_attention_heads,)`.             output_attentions (`bool`, *optio...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `examples`

Occurrences: 1

Context: ...       This file was automatically generated from examples/modular-transformers/modular_from_uppercase_model...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `forward`

Occurrences: 3

Context: ...n.Linear(self.embed_dim, self.embed_dim)      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `head_dim`

Occurrences: 6

Context: ...m_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_heads         if sel...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn.Linear(config.hidden_size,...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...f.config = config         self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_hea...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `hidden_states`

Occurrences: 31

Context: ...mbed_dim)      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...  self.fc1 = nn.Linear(config.hidden_size, config.intermediate_size)         self.fc2 = nn.Linear(config.intermediate...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `is_causal`

Occurrences: 5

Context: ...f.dropout = config.attention_dropout         self.is_causal = False          self.k_proj = nn.Linear(self.emb...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...pout         self.is_causal = False          self.k_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `layer_norm_eps`

Occurrences: 2

Context: ...r_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)         self.mlp = FromUppercaseModelMLP(config)...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...ort nn  from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from .configuratio...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `modular_from_uppercase_model`

Occurrences: 2

Context: ...ally generated from examples/modular-transformers/modular_from_uppercase_model.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...onfig.hidden_size         self.num_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.nu...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `num_heads`

Occurrences: 6

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...near(self.embed_dim, self.embed_dim)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `output_attentions`

Occurrences: 11

Context: ...    scaling: float,     dropout: float = 0.0,     output_attentions: bool = True,     **kwargs, ):     attn_weights =...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...near(self.embed_dim, self.embed_dim)         self.q_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ... self.embed_dim = config.hidden_size         self.self_attn = FromUppercaseModelAttention(config)         sel...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...oatTensor`): input to the layer of shape `(batch, seq_len, embed_dim)`             attention_mask (`torch.F...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...e: Batch x Time x Channel"""          batch_size, seq_length, embed_dim = hidden_states.shape          queries...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `src_len`

Occurrences: 1

Context: ...mask of size                 `(batch, 1, tgt_len, src_len)` where padding elements are indicated by very la...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `tgt_len`

Occurrences: 1

Context: ...ttention mask of size                 `(batch, 1, tgt_len, src_len)` where padding elements are indicated b...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `torch`

Occurrences: 22

Context: ...llable from typing import Optional, Union  import torch from torch import nn  from ...activations import ...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `typing`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨 from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...near(self.embed_dim, self.embed_dim)         self.v_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_from_uppercase_model.py_docs.md)

