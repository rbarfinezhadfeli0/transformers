# Keywords: modeling_hunyuan_v1_dense.py

**File**: `src/transformers/models/hunyuan_v1_dense/modeling_hunyuan_v1_dense.py`
**Keywords extracted**: 168

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...he_utils import Cache  from ...activations import ACT2FN from ...cache_utils import DynamicCache from ...g...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, HunYuanDenseV1ForCausalLM          >>> model = H...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 4

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_uti...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `Cache`

Occurrences: 5

Context: ...h import nn  from transformers.cache_utils import Cache  from ...activations import ACT2FN from ...cache_...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...s under the License.  from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...ivations import ACT2FN from ...cache_utils import DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         cache_position: Optional[torch.L...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ils import DynamicCache from ...generation import GenerationMixin from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `GenericForSequenceClassification`

Occurrences: 2

Context: ...create_causal_mask from ...modeling_layers import GenericForSequenceClassification, GradientCheckpointingLayer from ...modeling_outp...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...g_layers import GenericForSequenceClassification, GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...) 2025 THL A29 Limited, a Tencent company and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `HunYuanDenseV1Attention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class HunYuanDenseV1Attention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `HunYuanDenseV1Config`

Occurrences: 8

Context: ...nputs from .configuration_hunyuan_v1_dense import HunYuanDenseV1Config   @use_kernel_forward_from_hub("RMSNorm") class H...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `HunYuanDenseV1DecoderLayer`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class HunYuanDenseV1DecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `HunYuanDenseV1ForCausalLM`

Occurrences: 4

Context: ...ast_key_values,         )   @auto_docstring class HunYuanDenseV1ForCausalLM(HunYuanDenseV1PreTrainedModel, GenerationMixin): ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `HunYuanDenseV1ForSequenceClassification`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class HunYuanDenseV1ForSequenceClassification(GenericForSequenceClassification, HunYuanDenseV1P...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `HunYuanDenseV1MLP`

Occurrences: 2

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class HunYuanDenseV1MLP(nn.Module):     def __init__(self, config: HunYua...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `HunYuanDenseV1Model`

Occurrences: 3

Context: ...e), sin.to(dtype=x.dtype)   @auto_docstring class HunYuanDenseV1Model(HunYuanDenseV1PreTrainedModel):     def __init__(...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `HunYuanDenseV1PreTrainedModel`

Occurrences: 5

Context: ...     return hidden_states   @auto_docstring class HunYuanDenseV1PreTrainedModel(PreTrainedModel):     config: HunYuanDenseV1Confi...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `HunYuanDenseV1RMSNorm`

Occurrences: 7

Context: ...g   @use_kernel_forward_from_hub("RMSNorm") class HunYuanDenseV1RMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `HunYuanDenseV1RotaryEmbedding`

Occurrences: 2

Context: ...tentions": HunYuanDenseV1Attention,     }   class HunYuanDenseV1RotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `Llama`

Occurrences: 1

Context: ...rope_parameters["rope_type"]          # Diff from Llama - DynamicNTKAlphaRotary         if self.rope_type...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `LongTensor`

Occurrences: 10

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[TransformersKwa...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..._size, self.padding_idx)         self.layers = nn.ModuleList(             [HunYuanDenseV1DecoderLayer(config, ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `Optional`

Occurrences: 29

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn  from t...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `TransformersKwargs`

Occurrences: 6

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.g...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `Unpack`

Occurrences: 6

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `__init__`

Occurrences: 14

Context: ...) class HunYuanDenseV1RMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """        ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ..._size, self.hidden_size, bias=False)         self.act_fn = ACT2FN[config.hidden_act]         self.layer_id...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ....num_attention_heads * self.head_dim, bias=config.attention_bias         )         self.k_proj = nn.Linear(       ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...  self.scaling = self.head_dim**-0.5         self.attention_dropout = config.attention_dropout         self.is_causal...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `attention_mask`

Occurrences: 15

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `attention_scaling`

Occurrences: 4

Context: ...device) / self.config.head_dim))             self.attention_scaling = 1.0         else:             rope_init_fn: Cal...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import ch...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...ainedModel):     config: HunYuanDenseV1Config     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `cache_position`

Occurrences: 18

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `cache_utils`

Occurrences: 2

Context: ...ort torch from torch import nn  from transformers.cache_utils import Cache  from ...activations import ACT2FN f...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import check_model_inputs f...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `causal_mask`

Occurrences: 4

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ng, can_return_tuple from ...utils.generic import check_model_inputs from .configuration_hunyuan_v1_dense import HunYu...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...embed_tokens.weight"}     _tp_plan = {"lm_head": "colwise_rep"}     _pp_plan = {"lm_head": (["hidden_states"], ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...  else:             rope_init_fn: Callable = self.compute_default_rope_parameters             if self.rope_type != "default":      ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...nel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_layers import GenericForSequence...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states, position_ids=position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `down_proj`

Occurrences: 4

Context: ... self.intermediate_size, bias=False)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `forward`

Occurrences: 7

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidde...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...LM          >>> model = HunYuanDenseV1ForCausalLM.from_pretrained("meta-hunyuan_v1_dense/HunYuanDenseV1-2-7b-hf")  ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...iate_size = config.intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...enseV1RotaryEmbedding(config=config)         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `head_dim`

Occurrences: 23

Context: ...osition_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the shape [ba...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ..., bias=False)         self.act_fn = ACT2FN[config.hidden_act]         self.layer_idx = layer_idx      def forw...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `hidden_size`

Occurrences: 20

Context: ...DenseV1RMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """         HunYuanDenseV1RMS...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `hidden_states`

Occurrences: 49

Context: ...elf.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype      ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...self.mlp = HunYuanDenseV1MLP(config)         self.input_layernorm = HunYuanDenseV1RMSNorm(config.hidden_size, eps=c...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...  ) -> tuple[torch.Tensor, torch.Tensor]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `inputs_embeds`

Occurrences: 12

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         cach...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...elf.hidden_size = config.hidden_size         self.intermediate_size = config.intermediate_size         self.gate_proj...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `inv_freq`

Occurrences: 9

Context: ...ass HunYuanDenseV1RotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...n_dropout = config.attention_dropout         self.is_causal = True          self.q_proj = nn.Linear(         ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `is_shared_mlp`

Occurrences: 1

Context: ...lf, config: HunYuanDenseV1Config, layer_idx=None, is_shared_mlp=False):         super().__init__()         self.c...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.k_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `key_layernorm`

Occurrences: 2

Context: ...f.head_dim, eps=config.rms_norm_eps)         self.key_layernorm = HunYuanDenseV1RMSNorm(self.head_dim, eps=config...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `key_states`

Occurrences: 11

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `layer_idx`

Occurrences: 14

Context: ... def __init__(self, config: HunYuanDenseV1Config, layer_idx=None, is_shared_mlp=False):         super().__ini...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}     _tp_pla...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_layers...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_layers import GenericForSequenceClassification, Gradient...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...lassification, GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...delOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...mbed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim)     """     batch, num_key_val...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = HunYuanDenseV1RMS...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.o_proj = nn.Linear(             config.num_attention_hea...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `past_key_values`

Occurrences: 23

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `position_ids`

Occurrences: 26

Context: ...im=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Pos...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = HunYuanDenseV1RMSNorm(config.hidden_size, eps=c...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs()     @auto_docstring ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...opout         self.is_causal = True          self.q_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `query_layernorm`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.query_layernorm = HunYuanDenseV1RMSNorm(self.head_dim, eps=config...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: HunYuanDenseV1Co...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ..._half(k) * sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `rms_norm_eps`

Occurrences: 5

Context: ...= HunYuanDenseV1RMSNorm(self.head_dim, eps=config.rms_norm_eps)         self.key_layernorm = HunYuanDenseV1RMSNo...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ...attention_scaling = 1.0         else:             rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]          # Diff from Llama - Dynamic...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `rope_theta`

Occurrences: 2

Context: ...m             base = self.config.rope_parameters["rope_theta"] * self.config.rope_parameters["alpha"] ** (    ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `rope_type`

Occurrences: 5

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = HunYuanDenseV1RotaryEmbedding(config=config)   ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...* self.up_proj(x))         return down_proj   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...lf.hidden_size = config.hidden_size          self.self_attn = HunYuanDenseV1Attention(config=config, layer_id...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...DenseV1Config     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["HunYuanDenseV1De...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `torch`

Occurrences: 63

Context: ...llable from typing import Optional, Union  import torch from torch import nn  from transformers.cache_uti...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...   This file was automatically generated from src/transformers/models/hunyuan_v1_dense/modular_hunyuan_v1_dense....

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `transformers.cache_utils`

Occurrences: 1

Context: ...l, Union  import torch from torch import nn  from transformers.cache_utils import Cache  from ...activations import ACT2FN f...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense.  from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ... self.intermediate_size, bias=False)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `use_cache`

Occurrences: 8

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...mport GenerationMixin from ...integrations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.v_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_hunyuan_v1_dense.py_docs.md)

