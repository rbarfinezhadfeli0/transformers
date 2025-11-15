# Keywords: modeling_starcoder2.py

**File**: `src/transformers/models/starcoder2/modeling_starcoder2.py`
**Keywords extracted**: 168

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...rt check_model_inputs  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_starcoder2.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, Starcoder2ForCausalLM          >>> model = Starc...

[View in documentation](modeling_starcoder2.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 4

Context: ...kpointingLayer, ) from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_uti...

[View in documentation](modeling_starcoder2.py_docs.md)

### `BigCode`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2024 BigCode and the HuggingFace Inc. team. All rights reserve...

[View in documentation](modeling_starcoder2.py_docs.md)

### `Cache`

Occurrences: 5

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_starcoder2.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...s under the License.  from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_starcoder2.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import (     GenericForSe...

[View in documentation](modeling_starcoder2.py_docs.md)

### `FloatTensor`

Occurrences: 4

Context: ...forward(self, hidden_states: Optional[tuple[torch.FloatTensor]]) -> torch.FloatTensor:         hidden_states = ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...masking_utils import create_causal_mask, ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `GenericForSequenceClassification`

Occurrences: 2

Context: ...entionKwargs from ...modeling_layers import (     GenericForSequenceClassification,     GenericForTokenClassification,     GradientC...

[View in documentation](modeling_starcoder2.py_docs.md)

### `GenericForTokenClassification`

Occurrences: 2

Context: ...mport (     GenericForSequenceClassification,     GenericForTokenClassification,     GradientCheckpointingLayer, ) from ...modeli...

[View in documentation](modeling_starcoder2.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ification,     GenericForTokenClassification,     GradientCheckpointingLayer, ) from ...modeling_outputs import BaseModelOutpu...

[View in documentation](modeling_starcoder2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨 # coding=utf-8 # Copyright 2024 BigCode and the HuggingFace Inc. team. All rights reserved. # # This code is ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...der2MLP(config)         self.input_layernorm = nn.LayerNorm(config.hidden_size, eps=config.norm_epsilon)     ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `LongTensor`

Occurrences: 10

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[FlashAttentionK...

[View in documentation](modeling_starcoder2.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..._size, self.padding_idx)         self.layers = nn.ModuleList(             [Starcoder2DecoderLayer(config, laye...

[View in documentation](modeling_starcoder2.py_docs.md)

### `Optional`

Occurrences: 33

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn  from t...

[View in documentation](modeling_starcoder2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_starcoder2.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_starcoder2.py_docs.md)

### `Starcoder2Attention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class Starcoder2Attention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_starcoder2.py_docs.md)

### `Starcoder2Config`

Occurrences: 8

Context: ...eturn_tuple from .configuration_starcoder2 import Starcoder2Config   class Starcoder2MLP(nn.Module):     def __init_...

[View in documentation](modeling_starcoder2.py_docs.md)

### `Starcoder2DecoderLayer`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class Starcoder2DecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_starcoder2.py_docs.md)

### `Starcoder2ForCausalLM`

Occurrences: 4

Context: ...ache else None,         )   @auto_docstring class Starcoder2ForCausalLM(Starcoder2PreTrainedModel, GenerationMixin):     ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `Starcoder2ForSequenceClassification`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class Starcoder2ForSequenceClassification(GenericForSequenceClassification, Starcoder2PreTr...

[View in documentation](modeling_starcoder2.py_docs.md)

### `Starcoder2ForTokenClassification`

Occurrences: 2

Context: ...ion, Starcoder2PreTrainedModel):     pass   class Starcoder2ForTokenClassification(GenericForTokenClassification, Starcoder2PreTrain...

[View in documentation](modeling_starcoder2.py_docs.md)

### `Starcoder2MLP`

Occurrences: 2

Context: ...ration_starcoder2 import Starcoder2Config   class Starcoder2MLP(nn.Module):     def __init__(self, config: Starco...

[View in documentation](modeling_starcoder2.py_docs.md)

### `Starcoder2Model`

Occurrences: 3

Context: ...e), sin.to(dtype=x.dtype)   @auto_docstring class Starcoder2Model(Starcoder2PreTrainedModel):     def __init__(self...

[View in documentation](modeling_starcoder2.py_docs.md)

### `Starcoder2PreTrainedModel`

Occurrences: 6

Context: ...     return hidden_states   @auto_docstring class Starcoder2PreTrainedModel(PreTrainedModel):     config: Starcoder2Config   ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `Starcoder2RotaryEmbedding`

Occurrences: 2

Context: ... "attentions": Starcoder2Attention,     }   class Starcoder2RotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_starcoder2.py_docs.md)

### `TransformersKwargs`

Occurrences: 5

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from .configura...

[View in documentation](modeling_starcoder2.py_docs.md)

### `Unpack`

Occurrences: 6

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_starcoder2.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_starcoder2.py_docs.md)

### `__init__`

Occurrences: 12

Context: ...2Config   class Starcoder2MLP(nn.Module):     def __init__(self, config: Starcoder2Config):         super()....

[View in documentation](modeling_starcoder2.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_starcoder2.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...  self.scaling = self.head_dim**-0.5         self.attention_dropout = config.attention_dropout         self.is_causal...

[View in documentation](modeling_starcoder2.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_starcoder2.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_starcoder2.py_docs.md)

### `attention_mask`

Occurrences: 15

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_starcoder2.py_docs.md)

### `attn_output`

Occurrences: 12

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_starcoder2.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_starcoder2.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from .configuration_starcoder2 ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...reTrainedModel):     config: Starcoder2Config     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_starcoder2.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_starcoder2.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modeling_starcoder2.py_docs.md)

### `c_fc`

Occurrences: 2

Context: ...      embed_dim = config.hidden_size         self.c_fc = nn.Linear(embed_dim, config.intermediate_size, ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `c_proj`

Occurrences: 2

Context: ...rmediate_size, bias=config.use_bias)         self.c_proj = nn.Linear(config.intermediate_size, embed_dim, ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_starcoder2.py_docs.md)

### `cache_position`

Occurrences: 18

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_starcoder2.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...inputs  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_starcoder2.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple from .configuration_starcoder2 import Starcoder2C...

[View in documentation](modeling_starcoder2.py_docs.md)

### `causal_mask`

Occurrences: 4

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_starcoder2.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...import nn  from transformers.utils.generic import check_model_inputs  from ...activations import ACT2FN from ...cache_...

[View in documentation](modeling_starcoder2.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modeling_starcoder2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_starcoder2.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...embed_tokens.weight"}     _tp_plan = {"lm_head": "colwise_rep"}     _pp_plan = {"lm_head": (["hidden_states"], ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...port GenerationMixin from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modeling_starcoder2.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 2

Context: ... from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_starcoder2.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states, position_ids=position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_starcoder2.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_starcoder2.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `embed_dim`

Occurrences: 3

Context: ...coder2Config):         super().__init__()         embed_dim = config.hidden_size         self.c_fc = nn.Linea...

[View in documentation](modeling_starcoder2.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_starcoder2.py_docs.md)

### `embedding_dropout`

Occurrences: 3

Context: ... self.gradient_checkpointing = False         self.embedding_dropout = config.embedding_dropout          # Initialize ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `forward`

Occurrences: 6

Context: ...sidual_dropout = config.residual_dropout      def forward(self, hidden_states: Optional[tuple[torch.FloatTe...

[View in documentation](modeling_starcoder2.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...usalLM          >>> model = Starcoder2ForCausalLM.from_pretrained("meta-starcoder2/Starcoder2-2-7b-hf")         >>>...

[View in documentation](modeling_starcoder2.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_starcoder2.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...coder2RotaryEmbedding(config=config)         self.gradient_checkpointing = False         self.embedding_dropout = config.e...

[View in documentation](modeling_starcoder2.py_docs.md)

### `head_dim`

Occurrences: 17

Context: ...osition_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the shape [ba...

[View in documentation](modeling_starcoder2.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...config.use_bias)         self.act = ACT2FN[config.hidden_act]         self.residual_dropout = config.residual_...

[View in documentation](modeling_starcoder2.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_starcoder2.py_docs.md)

### `hidden_size`

Occurrences: 14

Context: ...    super().__init__()         embed_dim = config.hidden_size         self.c_fc = nn.Linear(embed_dim, config.i...

[View in documentation](modeling_starcoder2.py_docs.md)

### `hidden_states`

Occurrences: 53

Context: ... = config.residual_dropout      def forward(self, hidden_states: Optional[tuple[torch.FloatTensor]]) -> torch.Flo...

[View in documentation](modeling_starcoder2.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...tion(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_starcoder2.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ...l_inputs()     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_starcoder2.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...    self.mlp = Starcoder2MLP(config)         self.input_layernorm = nn.LayerNorm(config.hidden_size, eps=config.nor...

[View in documentation](modeling_starcoder2.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ....Tensor], Optional[tuple[torch.Tensor]]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_starcoder2.py_docs.md)

### `inputs_embeds`

Occurrences: 12

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_starcoder2.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...e         self.c_fc = nn.Linear(embed_dim, config.intermediate_size, bias=config.use_bias)         self.c_proj = nn.L...

[View in documentation](modeling_starcoder2.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...  class Starcoder2RotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_starcoder2.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_starcoder2.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...n_dropout = config.attention_dropout         self.is_causal = True         self.q_proj = nn.Linear(config.hid...

[View in documentation](modeling_starcoder2.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_starcoder2.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...self.head_dim, bias=config.use_bias)         self.k_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modeling_starcoder2.py_docs.md)

### `key_states`

Occurrences: 9

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_starcoder2.py_docs.md)

### `layer_idx`

Occurrences: 9

Context: ...     def __init__(self, config: Starcoder2Config, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modeling_starcoder2.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}     _tp_pla...

[View in documentation](modeling_starcoder2.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_starcoder2.py_docs.md)

### `mask_function`

Occurrences: 2

Context: ...sition_ids = cache_position.unsqueeze(0)          mask_function = create_causal_mask if self.config.sliding_windo...

[View in documentation](modeling_starcoder2.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_causal_mask, create_sliding_window_...

[View in documentation](modeling_starcoder2.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modeling_starcoder2.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_starcoder2.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_starcoder2.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...l_mask, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_starcoder2.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import (     GenericForSequenceClassification,   ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...cation,     GradientCheckpointingLayer, ) from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modeling_starcoder2.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...delOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_starcoder2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_starcoder2.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...mbed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_starcoder2.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_starcoder2.py_docs.md)

### `norm_epsilon`

Occurrences: 3

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.norm_epsilon)         self.post_attention_layernorm = nn.Layer...

[View in documentation](modeling_starcoder2.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim)     """     batch, num_key_val...

[View in documentation](modeling_starcoder2.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = nn.LayerNorm(conf...

[View in documentation](modeling_starcoder2.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_starcoder2.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_starcoder2.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...self.head_dim, bias=config.use_bias)         self.o_proj = nn.Linear(config.num_attention_heads * self.hea...

[View in documentation](modeling_starcoder2.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_starcoder2.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_starcoder2.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_starcoder2.py_docs.md)

### `past_key_values`

Occurrences: 23

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_starcoder2.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modeling_starcoder2.py_docs.md)

### `position_ids`

Occurrences: 26

Context: ...im=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Pos...

[View in documentation](modeling_starcoder2.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_starcoder2.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.norm_epsilon)         self.post_attention_layernorm = nn.LayerNorm(config.hidden_size, eps=config.nor...

[View in documentation](modeling_starcoder2.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs()     def forward(    ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_starcoder2.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ropout         self.is_causal = True         self.q_proj = nn.Linear(config.hidden_size, config.num_attent...

[View in documentation](modeling_starcoder2.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modeling_starcoder2.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: Starcoder2Config...

[View in documentation](modeling_starcoder2.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_starcoder2.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ..._half(k) * sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_starcoder2.py_docs.md)

### `residual_dropout`

Occurrences: 6

Context: ...self.act = ACT2FN[config.hidden_act]         self.residual_dropout = config.residual_dropout      def forward(self, ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_starcoder2.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_starcoder2.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_starcoder2.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.norm_epsilon)         self.rotary_emb = Starcoder2RotaryEmbedding(config=config)       ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...self.training)         return hidden_states   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_starcoder2.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...elf.hidden_size = config.hidden_size         self.self_attn = Starcoder2Attention(config=config, layer_idx=la...

[View in documentation](modeling_starcoder2.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the...

[View in documentation](modeling_starcoder2.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_starcoder2.py_docs.md)

### `sliding_window`

Occurrences: 3

Context: ...ut,             scaling=self.scaling,             sliding_window=getattr(self.config, "sliding_window", None),  # ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...rcoder2Config     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["Starcoder2Decode...

[View in documentation](modeling_starcoder2.py_docs.md)

### `torch`

Occurrences: 60

Context: ...llable from typing import Optional, Union  import torch from torch import nn  from transformers.utils.gen...

[View in documentation](modeling_starcoder2.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...   This file was automatically generated from src/transformers/models/starcoder2/modular_starcoder2.py. #       ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `transformers.utils.generic`

Occurrences: 1

Context: ...l, Union  import torch from torch import nn  from transformers.utils.generic import check_model_inputs  from ...activations im...

[View in documentation](modeling_starcoder2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense.  from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_starcoder2.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_starcoder2.py_docs.md)

### `use_bias`

Occurrences: 6

Context: ...(embed_dim, config.intermediate_size, bias=config.use_bias)         self.c_proj = nn.Linear(config.intermedi...

[View in documentation](modeling_starcoder2.py_docs.md)

### `use_cache`

Occurrences: 11

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...self.head_dim, bias=config.use_bias)         self.v_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modeling_starcoder2.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_starcoder2.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_starcoder2.py_docs.md)

