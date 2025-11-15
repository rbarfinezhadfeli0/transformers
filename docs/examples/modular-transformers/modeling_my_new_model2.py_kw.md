# Keywords: modeling_my_new_model2.py

**File**: `examples/modular-transformers/modeling_my_new_model2.py`
**Keywords extracted**: 94

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... from torch import nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...modeling...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...tCheckpointingLayer from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...modeling_layers import GenericForSequence...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 from collections.abc import Callable from typing import Optional  import torch from to...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `GenericForSequenceClassification`

Occurrences: 2

Context: ...utils import Cache from ...modeling_layers import GenericForSequenceClassification, GradientCheckpointingLayer from ...modeling_util...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...g_layers import GenericForSequenceClassification, GradientCheckpointingLayer from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[TransformersKwa...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `MyNewModel2Attention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class MyNewModel2Attention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `MyNewModel2Config`

Occurrences: 4

Context: ...ocstring from .configuration_my_new_model2 import MyNewModel2Config   class MyNewModel2RMSNorm(nn.Module):     def __...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `MyNewModel2DecoderLayer`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class MyNewModel2DecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `MyNewModel2ForSequenceClassification`

Occurrences: 1

Context: ...name__:             module.weight.zero_()   class MyNewModel2ForSequenceClassification(GenericForSequenceClassification, MyNewModel2PreT...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `MyNewModel2MLP`

Occurrences: 2

Context: ...uple(self.weight.shape)}, eps={self.eps}"   class MyNewModel2MLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `MyNewModel2PreTrainedModel`

Occurrences: 2

Context: ...     return hidden_states   @auto_docstring class MyNewModel2PreTrainedModel(PreTrainedModel):     config: MyNewModel2Config  ...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `MyNewModel2RMSNorm`

Occurrences: 3

Context: ...on_my_new_model2 import MyNewModel2Config   class MyNewModel2RMSNorm(nn.Module):     def __init__(self, dim: int, eps:...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `Optional`

Occurrences: 12

Context: ...ollections.abc import Callable from typing import Optional  import torch from torch import nn  from ...activ...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring from .configuration_my_new_model2...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `__init__`

Occurrences: 8

Context: ...ig   class MyNewModel2RMSNorm(nn.Module):     def __init__(self, dim: int, eps: float = 1e-6):         super...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...attentions": MyNewModel2Attention,     }      def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `_norm`

Occurrences: 2

Context: ....weight = nn.Parameter(torch.zeros(dim))      def _norm(self, x):         return x * torch.rsqrt(x.pow(2)...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ..._size, self.hidden_size, bias=False)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ....num_attention_heads * self.head_dim, bias=config.attention_bias         )         self.k_proj = nn.Linear(       ...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...  self.scaling = self.head_dim**-0.5         self.attention_dropout = config.attention_dropout         self.is_causal...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `attention_mask`

Occurrences: 8

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring from .configuration_my_new_model2 import MyNewMod...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...eTrainedModel):     config: MyNewModel2Config     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `cache_position`

Occurrences: 7

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ort nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...modeling_layers import Gener...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 from collections.abc import Callable from typing import Optional  impo...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `down_proj`

Occurrences: 4

Context: ... self.intermediate_size, bias=False)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `examples`

Occurrences: 1

Context: ...       This file was automatically generated from examples/modular-transformers/modular_my_new_model2.py. # ...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...loat())         return output.type_as(x)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `forward`

Occurrences: 4

Context: ...ow(2).mean(-1, keepdim=True) + self.eps)      def forward(self, x):         output = self._norm(x.float()) ...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...iate_size = config.intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `head_dim`

Occurrences: 16

Context: ...osition_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the shape [ba...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ..., bias=False)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self, x):         down_proj = s...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `hidden_size`

Occurrences: 14

Context: ...nit__()         self.config = config         self.hidden_size = config.hidden_size         self.intermediate_si...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `hidden_states`

Occurrences: 29

Context: ... sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     "...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...   self.mlp = MyNewModel2MLP(config)         self.input_layernorm = MyNewModel2RMSNorm(config.hidden_size, eps=conf...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...  ) -> tuple[torch.Tensor, torch.Tensor]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...elf.hidden_size = config.hidden_size         self.intermediate_size = config.intermediate_size         self.gate_proj...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...n_dropout = config.attention_dropout         self.is_causal = not getattr(config, "use_bidirectional_attentio...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.k_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `key_states`

Occurrences: 9

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `layer_idx`

Occurrences: 7

Context: ...    def __init__(self, config: MyNewModel2Config, layer_idx: int):         super().__init__()         self.co...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...t ACT2FN from ...cache_utils import Cache from ...modeling_layers import GenericForSequenceClassification, Gradient...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...lassification, GradientCheckpointingLayer from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...mbed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim)     """     batch, num_key_val...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.o_proj = nn.Linear(             config.num_attention_hea...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `past_key_values`

Occurrences: 7

Context: ...tion_mask: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `position_embeddings`

Occurrences: 5

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `position_ids`

Occurrences: 11

Context: ...im=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Pos...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = MyNewModel2RMSNorm(config.hidden_size, eps=conf...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...se_bidirectional_attention", False)          self.q_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ..._half(k) * sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `rms_norm_eps`

Occurrences: 2

Context: ...MyNewModel2RMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = MyNewMod...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...* self.up_proj(x))         return down_proj   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...lf.hidden_size = config.hidden_size          self.self_attn = MyNewModel2Attention(config=config, layer_idx=l...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...wModel2Config     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["MyNewModel2Decod...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `torch`

Occurrences: 35

Context: ...port Callable from typing import Optional  import torch from torch import nn  from ...activations import ...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...(1.0 + self.weight.float())         return output.type_as(x)      def extra_repr(self):         return f"{t...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨 from collections.abc import Callable from typing import Optional  import torch from torch import n...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ... self.intermediate_size, bias=False)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `use_bidirectional_attention`

Occurrences: 1

Context: ...out         self.is_causal = not getattr(config, "use_bidirectional_attention", False)          self.q_proj = nn.Linear(       ...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.v_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_my_new_model2.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_my_new_model2.py_docs.md)

