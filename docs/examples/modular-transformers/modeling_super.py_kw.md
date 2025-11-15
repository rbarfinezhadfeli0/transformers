# Keywords: modeling_super.py

**File**: `examples/modular-transformers/modeling_super.py`
**Keywords extracted**: 135

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...ausalLMOutputWithPast  from ...activations import ACT2FN from ...cache_utils import Cache from ...integrat...

[View in documentation](modeling_super.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_super.py_docs.md)

### `Cache`

Occurrences: 4

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_super.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_super.py_docs.md)

### `CausalLMOutputWithPast`

Occurrences: 2

Context: ...ort nn  from transformers.modeling_outputs import CausalLMOutputWithPast  from ...activations import ACT2FN from ...cache_...

[View in documentation](modeling_super.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None...

[View in documentation](modeling_super.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...l_forward_from_hub from ...modeling_layers import GradientCheckpointingLayer from ...modeling_rope_utils import ROPE_INIT_FUNC...

[View in documentation](modeling_super.py_docs.md)

### `LongTensor`

Occurrences: 6

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[TransformersKwa...

[View in documentation](modeling_super.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..._size, self.padding_idx)         self.layers = nn.ModuleList(             [SuperDecoderLayer(config, layer_idx...

[View in documentation](modeling_super.py_docs.md)

### `Optional`

Occurrences: 20

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn  from t...

[View in documentation](modeling_super.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_super.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...kpointingLayer from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_super.py_docs.md)

### `SuperAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class SuperAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_super.py_docs.md)

### `SuperConfig`

Occurrences: 6

Context: ...eck_model_inputs from .configuration_super import SuperConfig   @use_kernel_forward_from_hub("RMSNorm") class S...

[View in documentation](modeling_super.py_docs.md)

### `SuperDecoderLayer`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class SuperDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_super.py_docs.md)

### `SuperMLP`

Occurrences: 2

Context: ....to(dtype=x.dtype), sin.to(dtype=x.dtype)   class SuperMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_super.py_docs.md)

### `SuperModel`

Occurrences: 1

Context: ...s": SuperAttention,     }   @auto_docstring class SuperModel(SuperPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_super.py_docs.md)

### `SuperPreTrainedModel`

Occurrences: 2

Context: ...     return hidden_states   @auto_docstring class SuperPreTrainedModel(PreTrainedModel):     config: SuperConfig     bas...

[View in documentation](modeling_super.py_docs.md)

### `SuperRMSNorm`

Occurrences: 5

Context: ...g   @use_kernel_forward_from_hub("RMSNorm") class SuperRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_super.py_docs.md)

### `SuperRotaryEmbedding`

Occurrences: 2

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class SuperRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_super.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring from ...utils.generic import chec...

[View in documentation](modeling_super.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_super.py_docs.md)

### `__init__`

Occurrences: 12

Context: ..."RMSNorm") class SuperRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """        ...

[View in documentation](modeling_super.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ...f.hidden_size, bias=config.mlp_bias)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_super.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_super.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ....num_attention_heads * self.head_dim, bias=config.attention_bias         )         self.k_proj = nn.Linear(       ...

[View in documentation](modeling_super.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...  self.scaling = self.head_dim**-0.5         self.attention_dropout = config.attention_dropout         self.is_causal...

[View in documentation](modeling_super.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_super.py_docs.md)

### `attention_mask`

Occurrences: 10

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_super.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ...FUNCTIONS[self.rope_type]          inv_freq, self.attention_scaling = self.rope_init_fn(self.config, device)         ...

[View in documentation](modeling_super.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_super.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_super.py_docs.md)

### `auto_docstring`

Occurrences: 4

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring from ...utils.generic import check_model_inputs f...

[View in documentation](modeling_super.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del(PreTrainedModel):     config: SuperConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_super.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modeling_super.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_super.py_docs.md)

### `cache_position`

Occurrences: 9

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_super.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...thPast  from ...activations import ACT2FN from ...cache_utils import Cache from ...integrations import use_kern...

[View in documentation](modeling_super.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_super.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...args, auto_docstring from ...utils.generic import check_model_inputs from .configuration_super import SuperConfig   @u...

[View in documentation](modeling_super.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_super.py_docs.md)

### `configuration_super`

Occurrences: 1

Context: ... ...utils.generic import check_model_inputs from .configuration_super import SuperConfig   @use_kernel_forward_from_hub...

[View in documentation](modeling_super.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_super.py_docs.md)

### `down_proj`

Occurrences: 4

Context: ...rmediate_size, bias=config.mlp_bias)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_super.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_super.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_super.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_super.py_docs.md)

### `examples`

Occurrences: 1

Context: ...       This file was automatically generated from examples/modular-transformers/modular_super.py. #         ...

[View in documentation](modeling_super.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_super.py_docs.md)

### `forward`

Occurrences: 7

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidde...

[View in documentation](modeling_super.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...iate_size = config.intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_super.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ... SuperRotaryEmbedding(config=config)         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_super.py_docs.md)

### `head_dim`

Occurrences: 16

Context: ...osition_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the shape [ba...

[View in documentation](modeling_super.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...fig.mlp_bias)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self, x):         down_proj = s...

[View in documentation](modeling_super.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_super.py_docs.md)

### `hidden_size`

Occurrences: 18

Context: ...s SuperRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """         SuperRMSNorm is e...

[View in documentation](modeling_super.py_docs.md)

### `hidden_states`

Occurrences: 37

Context: ...elf.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype      ...

[View in documentation](modeling_super.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_super.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ..._docstring     def forward(         self,         input_ids: torch.LongTensor = None,         attention_mask:...

[View in documentation](modeling_super.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...         self.mlp = SuperMLP(config)         self.input_layernorm = SuperRMSNorm(config.hidden_size, eps=config.rms...

[View in documentation](modeling_super.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...  ) -> tuple[torch.Tensor, torch.Tensor]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_super.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_super.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...elf.hidden_size = config.hidden_size         self.intermediate_size = config.intermediate_size         self.gate_proj...

[View in documentation](modeling_super.py_docs.md)

### `inv_freq`

Occurrences: 6

Context: ...on}"   class SuperRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_super.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_super.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...n_dropout = config.attention_dropout         self.is_causal = True          self.q_proj = nn.Linear(         ...

[View in documentation](modeling_super.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_super.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.k_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_super.py_docs.md)

### `key_states`

Occurrences: 9

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_super.py_docs.md)

### `layer_idx`

Occurrences: 9

Context: ...r"""      def __init__(self, config: SuperConfig, layer_idx: int):         super().__init__()         self.co...

[View in documentation](modeling_super.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...default"         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_super.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...          self.rope_type = "default"         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_super.py_docs.md)

### `mlp_bias`

Occurrences: 3

Context: ....hidden_size, self.intermediate_size, bias=config.mlp_bias)         self.up_proj = nn.Linear(self.hidden_siz...

[View in documentation](modeling_super.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_super.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...ort torch from torch import nn  from transformers.modeling_outputs import CausalLMOutputWithPast  from ...activation...

[View in documentation](modeling_super.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_super.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_super.py_docs.md)

### `modular_super`

Occurrences: 2

Context: ...ally generated from examples/modular-transformers/modular_super.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_super.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...mbed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_super.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...elf.original_inv_freq = self.inv_freq      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_super.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim)     """     batch, num_key_val...

[View in documentation](modeling_super.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = SuperRMSNorm(conf...

[View in documentation](modeling_super.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_super.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_super.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.o_proj = nn.Linear(             config.num_attention_hea...

[View in documentation](modeling_super.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = self.inv_freq      @torch.no_grad()     @dynami...

[View in documentation](modeling_super.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_super.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modeling_super.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_super.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_super.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_super.py_docs.md)

### `past_key_values`

Occurrences: 9

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_super.py_docs.md)

### `position_embeddings`

Occurrences: 5

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modeling_super.py_docs.md)

### `position_ids`

Occurrences: 16

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_super.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_super.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = SuperRMSNorm(config.hidden_size, eps=config.rms...

[View in documentation](modeling_super.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs()     @auto_docstring ...

[View in documentation](modeling_super.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_super.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_super.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...opout         self.is_causal = True          self.q_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_super.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modeling_super.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: SuperConfig, dev...

[View in documentation](modeling_super.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_super.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ..._half(k) * sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_super.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_super.py_docs.md)

### `rms_norm_eps`

Occurrences: 3

Context: ...orm = SuperRMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = SuperRMS...

[View in documentation](modeling_super.py_docs.md)

### `rope_init_fn`

Occurrences: 2

Context: ...ddings          self.config = config         self.rope_init_fn = ROPE_INIT_FUNCTIONS[self.rope_type]          in...

[View in documentation](modeling_super.py_docs.md)

### `rope_parameters`

Occurrences: 4

Context: ...was originally "type"         if hasattr(config, "rope_parameters") and isinstance(config.rope_parameters, dict):  ...

[View in documentation](modeling_super.py_docs.md)

### `rope_type`

Occurrences: 5

Context: ...=None):         super().__init__()         # BC: "rope_type" was originally "type"         if hasattr(config,...

[View in documentation](modeling_super.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = SuperRotaryEmbedding(config=config)         sel...

[View in documentation](modeling_super.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...* self.up_proj(x))         return down_proj   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_super.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...lf.hidden_size = config.hidden_size          self.self_attn = SuperAttention(config=config, layer_idx=layer_i...

[View in documentation](modeling_super.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the...

[View in documentation](modeling_super.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...: SuperConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["SuperDecoderLaye...

[View in documentation](modeling_super.py_docs.md)

### `torch`

Occurrences: 45

Context: ...llable from typing import Optional, Union  import torch from torch import nn  from transformers.modeling_...

[View in documentation](modeling_super.py_docs.md)

### `transformers.modeling_outputs`

Occurrences: 1

Context: ...l, Union  import torch from torch import nn  from transformers.modeling_outputs import CausalLMOutputWithPast  from ...activation...

[View in documentation](modeling_super.py_docs.md)

### `typing`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨 from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_super.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_super.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...rmediate_size, bias=config.mlp_bias)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_super.py_docs.md)

### `use_cache`

Occurrences: 5

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_super.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...he_utils import Cache from ...integrations import use_kernel_forward_from_hub from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_super.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.v_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_super.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_super.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_super.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_super.py_docs.md)

