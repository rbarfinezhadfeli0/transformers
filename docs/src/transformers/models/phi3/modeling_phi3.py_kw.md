# Keywords: modeling_phi3.py

**File**: `src/transformers/models/phi3/modeling_phi3.py`
**Keywords extracted**: 184

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...rt check_model_inputs  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_phi3.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_phi3.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, Phi3ForCausalLM          >>> model = Phi3ForCaus...

[View in documentation](modeling_phi3.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 4

Context: ...kpointingLayer, ) from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_uti...

[View in documentation](modeling_phi3.py_docs.md)

### `Cache`

Occurrences: 5

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_phi3.py_docs.md)

### `Callable`

Occurrences: 3

Context: ... under the License.   from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_phi3.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_phi3.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 3

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import (     GenericForSe...

[View in documentation](modeling_phi3.py_docs.md)

### `FloatTensor`

Occurrences: 7

Context: ..._act]      def forward(self, hidden_states: torch.FloatTensor) -> torch.FloatTensor:         up_states = self.g...

[View in documentation](modeling_phi3.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_phi3.py_docs.md)

### `GenericForSequenceClassification`

Occurrences: 2

Context: ...entionKwargs from ...modeling_layers import (     GenericForSequenceClassification,     GenericForTokenClassification,     GradientC...

[View in documentation](modeling_phi3.py_docs.md)

### `GenericForTokenClassification`

Occurrences: 2

Context: ...mport (     GenericForSequenceClassification,     GenericForTokenClassification,     GradientCheckpointingLayer, ) from ...modeli...

[View in documentation](modeling_phi3.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ification,     GenericForTokenClassification,     GradientCheckpointingLayer, ) from ...modeling_outputs import BaseModelOutpu...

[View in documentation](modeling_phi3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Microsoft and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_phi3.py_docs.md)

### `LongTensor`

Occurrences: 10

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[FlashAttentionK...

[View in documentation](modeling_phi3.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..._size, self.padding_idx)         self.layers = nn.ModuleList(             [Phi3DecoderLayer(config, layer_idx)...

[View in documentation](modeling_phi3.py_docs.md)

### `Optional`

Occurrences: 33

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn  from t...

[View in documentation](modeling_phi3.py_docs.md)

### `Phi3Attention`

Occurrences: 3

Context: ...ass], dim=-1)     return q_embed, k_embed   class Phi3Attention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_phi3.py_docs.md)

### `Phi3Config`

Occurrences: 7

Context: ... can_return_tuple from .configuration_phi3 import Phi3Config   class Phi3MLP(nn.Module):     def __init__(self...

[View in documentation](modeling_phi3.py_docs.md)

### `Phi3DecoderLayer`

Occurrences: 4

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class Phi3DecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_phi3.py_docs.md)

### `Phi3ForCausalLM`

Occurrences: 4

Context: ...ache else None,         )   @auto_docstring class Phi3ForCausalLM(Phi3PreTrainedModel, GenerationMixin):     _tied_...

[View in documentation](modeling_phi3.py_docs.md)

### `Phi3ForSequenceClassification`

Occurrences: 2

Context: ...gs,         )         return model_inputs   class Phi3ForSequenceClassification(GenericForSequenceClassification, Phi3PreTrainedM...

[View in documentation](modeling_phi3.py_docs.md)

### `Phi3ForTokenClassification`

Occurrences: 2

Context: ...ification, Phi3PreTrainedModel):     pass   class Phi3ForTokenClassification(GenericForTokenClassification, Phi3PreTrainedMode...

[View in documentation](modeling_phi3.py_docs.md)

### `Phi3MLP`

Occurrences: 2

Context: ...rom .configuration_phi3 import Phi3Config   class Phi3MLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_phi3.py_docs.md)

### `Phi3Model`

Occurrences: 3

Context: ... }     _version = "0.0.5"   @auto_docstring class Phi3Model(Phi3PreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_phi3.py_docs.md)

### `Phi3PreTrainedModel`

Occurrences: 6

Context: ...     return hidden_states   @auto_docstring class Phi3PreTrainedModel(PreTrainedModel):     config: Phi3Config     base...

[View in documentation](modeling_phi3.py_docs.md)

### `Phi3RMSNorm`

Occurrences: 5

Context: ...s   @use_kernel_forward_from_hub("RMSNorm") class Phi3RMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_phi3.py_docs.md)

### `Phi3RotaryEmbedding`

Occurrences: 2

Context: ...         return self.down_proj(up_states)   class Phi3RotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_phi3.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_phi3.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_phi3.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_phi3.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from .configura...

[View in documentation](modeling_phi3.py_docs.md)

### `Unpack`

Occurrences: 6

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_phi3.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_phi3.py_docs.md)

### `__init__`

Occurrences: 14

Context: ...rt Phi3Config   class Phi3MLP(nn.Module):     def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_phi3.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...ize, config.hidden_size, bias=False)         self.activation_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_phi3.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...ous()      return attn_output, attn_weights   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_phi3.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...  self.scaling = self.head_dim**-0.5         self.attention_dropout = config.attention_dropout         self.is_causal...

[View in documentation](modeling_phi3.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ... = int(head_dim * partial_rotary_factor)          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_phi3.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_phi3.py_docs.md)

### `attention_mask`

Occurrences: 18

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_phi3.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_phi3.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_phi3.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_phi3.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from .configuration_phi3 import...

[View in documentation](modeling_phi3.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel(PreTrainedModel):     config: Phi3Config     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_phi3.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_phi3.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modeling_phi3.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_phi3.py_docs.md)

### `cache_position`

Occurrences: 22

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_phi3.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...inputs  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_phi3.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple from .configuration_phi3 import Phi3Config   clas...

[View in documentation](modeling_phi3.py_docs.md)

### `causal_mask`

Occurrences: 4

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_phi3.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...import nn  from transformers.utils.generic import check_model_inputs  from ...activations import ACT2FN from ...cache_...

[View in documentation](modeling_phi3.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modeling_phi3.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...sions and # limitations under the License.   from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_phi3.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...embed_tokens.weight"}     _tp_plan = {"lm_head": "colwise_rep"}     _pp_plan = {"lm_head": (["hidden_states"], ...

[View in documentation](modeling_phi3.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_phi3.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...nel_forward_from_hub from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modeling_phi3.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 2

Context: ... from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_phi3.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states, position_ids=position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modeling_phi3.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_phi3.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...onfig.intermediate_size, bias=False)         self.down_proj = nn.Linear(config.intermediate_size, config.hidd...

[View in documentation](modeling_phi3.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_phi3.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_phi3.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_phi3.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_phi3.py_docs.md)

### `forward`

Occurrences: 7

Context: ...ctivation_fn = ACT2FN[config.hidden_act]      def forward(self, hidden_states: torch.FloatTensor) -> torch....

[View in documentation](modeling_phi3.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...3ForCausalLM          >>> model = Phi3ForCausalLM.from_pretrained("meta-phi3/Phi3-2-7b-hf")         >>> tokenizer =...

[View in documentation](modeling_phi3.py_docs.md)

### `gate_up_proj`

Occurrences: 2

Context: ...it__()          self.config = config         self.gate_up_proj = nn.Linear(config.hidden_size, 2 * config.interm...

[View in documentation](modeling_phi3.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_phi3.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_phi3.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...= Phi3RotaryEmbedding(config=config)         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_phi3.py_docs.md)

### `head_dim`

Occurrences: 21

Context: ...ttr(config, "partial_rotary_factor", 1.0)         head_dim = getattr(config, "head_dim", None) or config.hid...

[View in documentation](modeling_phi3.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...False)         self.activation_fn = ACT2FN[config.hidden_act]      def forward(self, hidden_states: torch.Floa...

[View in documentation](modeling_phi3.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          qkv ...

[View in documentation](modeling_phi3.py_docs.md)

### `hidden_size`

Occurrences: 15

Context: ...nfig         self.gate_up_proj = nn.Linear(config.hidden_size, 2 * config.intermediate_size, bias=False)       ...

[View in documentation](modeling_phi3.py_docs.md)

### `hidden_states`

Occurrences: 49

Context: ... ACT2FN[config.hidden_act]      def forward(self, hidden_states: torch.FloatTensor) -> torch.FloatTensor:        ...

[View in documentation](modeling_phi3.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_phi3.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...tion(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_phi3.py_docs.md)

### `input_ids`

Occurrences: 12

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_phi3.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...)         self.mlp = Phi3MLP(config)         self.input_layernorm = Phi3RMSNorm(config.hidden_size, eps=config.rms_...

[View in documentation](modeling_phi3.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ....Tensor], Optional[tuple[torch.Tensor]]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_phi3.py_docs.md)

### `inputs_embeds`

Occurrences: 15

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_phi3.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...p_proj = nn.Linear(config.hidden_size, 2 * config.intermediate_size, bias=False)         self.down_proj = nn.Linear(c...

[View in documentation](modeling_phi3.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...ates)   class Phi3RotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_phi3.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_phi3.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...n_dropout = config.attention_dropout         self.is_causal = True          op_size = config.num_attention_he...

[View in documentation](modeling_phi3.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... (rotate_half(q_rot) * sin), q_pass], dim=-1)     k_embed = torch.cat([(k_rot * cos) + (rotate_half(k_rot) ...

[View in documentation](modeling_phi3.py_docs.md)

### `k_pass`

Occurrences: 2

Context: ......, :rotary_dim], q[..., rotary_dim:]     k_rot, k_pass = k[..., :rotary_dim], k[..., rotary_dim:]      q...

[View in documentation](modeling_phi3.py_docs.md)

### `k_rot`

Occurrences: 3

Context: ...ss = q[..., :rotary_dim], q[..., rotary_dim:]     k_rot, k_pass = k[..., :rotary_dim], k[..., rotary_dim:...

[View in documentation](modeling_phi3.py_docs.md)

### `key_states`

Occurrences: 11

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_phi3.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_phi3.py_docs.md)

### `layer_idx`

Occurrences: 9

Context: ...er"""      def __init__(self, config: Phi3Config, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modeling_phi3.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}     _tp_pla...

[View in documentation](modeling_phi3.py_docs.md)

### `logits_to_keep`

Occurrences: 7

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_phi3.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_phi3.py_docs.md)

### `mask_function`

Occurrences: 2

Context: ...sition_ids = cache_position.unsqueeze(0)          mask_function = create_causal_mask if self.config.sliding_windo...

[View in documentation](modeling_phi3.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask, create_sliding_window_...

[View in documentation](modeling_phi3.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modeling_phi3.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_phi3.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_phi3.py_docs.md)

### `model_inputs`

Occurrences: 2

Context: ...:                 past_key_values = None          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_phi3.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...l_mask, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_phi3.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import (     GenericForSequenceClassification,   ...

[View in documentation](modeling_phi3.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...cation,     GradientCheckpointingLayer, ) from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modeling_phi3.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...delOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_phi3.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_phi3.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...=-1)   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_phi3.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_phi3.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads         dim = int(head_dim * partial_rotary_facto...

[View in documentation](modeling_phi3.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = Phi3RMSNorm(confi...

[View in documentation](modeling_phi3.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_phi3.py_docs.md)

### `num_key_value_heads`

Occurrences: 10

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_phi3.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...num_key_value_heads * self.head_dim)         self.o_proj = nn.Linear(config.num_attention_heads * self.hea...

[View in documentation](modeling_phi3.py_docs.md)

### `op_size`

Occurrences: 2

Context: ...on_dropout         self.is_causal = True          op_size = config.num_attention_heads * self.head_dim + 2 ...

[View in documentation](modeling_phi3.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_phi3.py_docs.md)

### `original_max_position_embeddings`

Occurrences: 3

Context: ..._key_values             and hasattr(self.config, "original_max_position_embeddings")             and input_ids.shape[1] >= self.conf...

[View in documentation](modeling_phi3.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_phi3.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_phi3.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_phi3.py_docs.md)

### `partial_rotary_factor`

Occurrences: 3

Context: ...se = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config, "partial_rotary_factor", 1.0)  ...

[View in documentation](modeling_phi3.py_docs.md)

### `past_key_values`

Occurrences: 28

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_phi3.py_docs.md)

### `past_length`

Occurrences: 2

Context: ...ax_position_embeddings + 1         ):             past_length = cache_position[0]             if past_length <=...

[View in documentation](modeling_phi3.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_phi3.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modeling_phi3.py_docs.md)

### `position_ids`

Occurrences: 29

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_phi3.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_phi3.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = Phi3RMSNorm(config.hidden_size, eps=config.rms_...

[View in documentation](modeling_phi3.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs()     @auto_docstring ...

[View in documentation](modeling_phi3.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...attentions=outputs.attentions,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_phi3.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_phi3.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...s = k[..., :rotary_dim], k[..., rotary_dim:]      q_embed = torch.cat([(q_rot * cos) + (rotate_half(q_rot) ...

[View in documentation](modeling_phi3.py_docs.md)

### `q_pass`

Occurrences: 2

Context: ...e_dim)      rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotary_dim], q[..., rotary_dim:]     k_...

[View in documentation](modeling_phi3.py_docs.md)

### `q_rot`

Occurrences: 3

Context: ...nsqueeze_dim)      rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotary_dim], q[..., rotary_dim:...

[View in documentation](modeling_phi3.py_docs.md)

### `qkv_proj`

Occurrences: 2

Context: ...dim, config.hidden_size, bias=False)         self.qkv_proj = nn.Linear(config.hidden_size, op_size, bias=Fal...

[View in documentation](modeling_phi3.py_docs.md)

### `query_pos`

Occurrences: 5

Context: ...       qkv = self.qkv_proj(hidden_states)         query_pos = self.config.num_attention_heads * self.head_dim...

[View in documentation](modeling_phi3.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...onfig.num_attention_heads * self.head_dim         query_states = qkv[..., :query_pos]         key_states = qkv[....

[View in documentation](modeling_phi3.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: Phi3Config, devi...

[View in documentation](modeling_phi3.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_phi3.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_phi3.py_docs.md)

### `resid_attn_dropout`

Occurrences: 2

Context: ...rm_eps)         self.config = config         self.resid_attn_dropout = nn.Dropout(config.resid_pdrop)         self.res...

[View in documentation](modeling_phi3.py_docs.md)

### `resid_mlp_dropout`

Occurrences: 2

Context: ...out = nn.Dropout(config.resid_pdrop)         self.resid_mlp_dropout = nn.Dropout(config.resid_pdrop)      def forward...

[View in documentation](modeling_phi3.py_docs.md)

### `resid_pdrop`

Occurrences: 2

Context: ...      self.resid_attn_dropout = nn.Dropout(config.resid_pdrop)         self.resid_mlp_dropout = nn.Dropout(conf...

[View in documentation](modeling_phi3.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_phi3.py_docs.md)

### `rms_norm_eps`

Occurrences: 3

Context: ...norm = Phi3RMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = Phi3RMSN...

[View in documentation](modeling_phi3.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_phi3.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_phi3.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config,...

[View in documentation](modeling_phi3.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_phi3.py_docs.md)

### `rotary_dim`

Occurrences: 5

Context: ..._dim)     sin = sin.unsqueeze(unsqueeze_dim)      rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotar...

[View in documentation](modeling_phi3.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = Phi3RotaryEmbedding(config=config)         self...

[View in documentation](modeling_phi3.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...os.to(dtype=x.dtype), sin.to(dtype=x.dtype)   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_phi3.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...elf.hidden_size = config.hidden_size         self.self_attn = Phi3Attention(config=config, layer_idx=layer_id...

[View in documentation](modeling_phi3.py_docs.md)

### `self_attn_weights`

Occurrences: 1

Context: ..._layernorm(hidden_states)          hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_phi3.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modeling_phi3.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_phi3.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_phi3.py_docs.md)

### `sliding_window`

Occurrences: 3

Context: ...ut,             scaling=self.scaling,             sliding_window=getattr(self.config, "sliding_window", None),    ...

[View in documentation](modeling_phi3.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...g: Phi3Config     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["Phi3DecoderLayer...

[View in documentation](modeling_phi3.py_docs.md)

### `torch`

Occurrences: 67

Context: ...llable from typing import Optional, Union  import torch from torch import nn  from transformers.utils.gen...

[View in documentation](modeling_phi3.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...   This file was automatically generated from src/transformers/models/phi3/modular_phi3.py. #               Do N...

[View in documentation](modeling_phi3.py_docs.md)

### `transformers.utils.generic`

Occurrences: 1

Context: ...l, Union  import torch from torch import nn  from transformers.utils.generic import check_model_inputs  from ...activations im...

[View in documentation](modeling_phi3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ense.   from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_phi3.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_phi3.py_docs.md)

### `up_states`

Occurrences: 6

Context: ... torch.FloatTensor) -> torch.FloatTensor:         up_states = self.gate_up_proj(hidden_states)          gate,...

[View in documentation](modeling_phi3.py_docs.md)

### `use_cache`

Occurrences: 14

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_phi3.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...mport GenerationMixin from ...integrations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask, ...

[View in documentation](modeling_phi3.py_docs.md)

### `value_states`

Occurrences: 8

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_phi3.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_phi3.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_phi3.py_docs.md)

