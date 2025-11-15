# Keywords: modeling_granite.py

**File**: `src/transformers/models/granite/modeling_granite.py`
**Keywords extracted**: 184

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... from torch import nn  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_granite.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_granite.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, GraniteForCausalLM          >>> model = GraniteF...

[View in documentation](modeling_granite.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 4

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_uti...

[View in documentation](modeling_granite.py_docs.md)

### `Cache`

Occurrences: 6

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_granite.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...ns under the License. from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_granite.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_granite.py_docs.md)

### `FloatTensor`

Occurrences: 9

Context: ...]] = None,         **kwargs,     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modeling_granite.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_granite.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_granite.py_docs.md)

### `GraniteAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class GraniteAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_granite.py_docs.md)

### `GraniteConfig`

Occurrences: 7

Context: ...k_model_inputs from .configuration_granite import GraniteConfig   logger = logging.get_logger(__name__)   def rot...

[View in documentation](modeling_granite.py_docs.md)

### `GraniteDecoderLayer`

Occurrences: 4

Context: ...self.up_proj(x))         return down_proj   class GraniteDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_granite.py_docs.md)

### `GraniteForCausalLM`

Occurrences: 4

Context: ...all_self_attns,         )   @auto_docstring class GraniteForCausalLM(GranitePreTrainedModel, GenerationMixin):     _ti...

[View in documentation](modeling_granite.py_docs.md)

### `GraniteMLP`

Occurrences: 2

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class GraniteMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_granite.py_docs.md)

### `GraniteModel`

Occurrences: 3

Context: ...e), sin.to(dtype=x.dtype)   @auto_docstring class GraniteModel(GranitePreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_granite.py_docs.md)

### `GranitePreTrainedModel`

Occurrences: 4

Context: ...)          return outputs   @auto_docstring class GranitePreTrainedModel(PreTrainedModel):     config: GraniteConfig     b...

[View in documentation](modeling_granite.py_docs.md)

### `GraniteRMSNorm`

Occurrences: 5

Context: ...s   @use_kernel_forward_from_hub("RMSNorm") class GraniteRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_granite.py_docs.md)

### `GraniteRotaryEmbedding`

Occurrences: 2

Context: ...    "attentions": GraniteAttention,     }   class GraniteRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_granite.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2024 IBM and the HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modeling_granite.py_docs.md)

### `LongTensor`

Occurrences: 11

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[TransformersKwa...

[View in documentation](modeling_granite.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..._size, self.padding_idx)         self.layers = nn.ModuleList(             [GraniteDecoderLayer(config, layer_i...

[View in documentation](modeling_granite.py_docs.md)

### `Optional`

Occurrences: 37

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_granite.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_granite.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_granite.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_granite.py_docs.md)

### `TransformersKwargs`

Occurrences: 5

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modeling_granite.py_docs.md)

### `Unpack`

Occurrences: 5

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_granite.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_granite.py_docs.md)

### `__init__`

Occurrences: 14

Context: ...rom 'Attention Is All You Need' paper"""      def __init__(self, config: GraniteConfig, layer_idx: Optional[...

[View in documentation](modeling_granite.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ...f.hidden_size, bias=config.mlp_bias)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_granite.py_docs.md)

### `all_hidden_states`

Occurrences: 4

Context: ...s=position_ids)          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_granite.py_docs.md)

### `all_self_attns`

Occurrences: 3

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None          for ...

[View in documentation](modeling_granite.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_granite.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ....num_attention_heads * self.head_dim, bias=config.attention_bias         )         self.k_proj = nn.Linear(       ...

[View in documentation](modeling_granite.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...caling = config.attention_multiplier         self.attention_dropout = config.attention_dropout         self.is_causal...

[View in documentation](modeling_granite.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_granite.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_granite.py_docs.md)

### `attention_mask`

Occurrences: 16

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_granite.py_docs.md)

### `attention_multiplier`

Occurrences: 1

Context: ...num_key_value_heads         self.scaling = config.attention_multiplier         self.attention_dropout = config.attention...

[View in documentation](modeling_granite.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_granite.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_granite.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_granite.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic ...

[View in documentation](modeling_granite.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...l(PreTrainedModel):     config: GraniteConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_granite.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_granite.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modeling_granite.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_granite.py_docs.md)

### `cache_position`

Occurrences: 19

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_granite.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ort nn  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_granite.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic import check_model...

[View in documentation](modeling_granite.py_docs.md)

### `causal_mask`

Occurrences: 4

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_granite.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...eturn_tuple, logging from ...utils.generic import check_model_inputs from .configuration_granite import GraniteConfig ...

[View in documentation](modeling_granite.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modeling_granite.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_granite.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...embed_tokens.weight"}     _tp_plan = {"lm_head": "colwise_rep"}     _pp_plan = {"lm_head": (["hidden_states"], ...

[View in documentation](modeling_granite.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_granite.py_docs.md)

### `configuration_granite`

Occurrences: 1

Context: ... ...utils.generic import check_model_inputs from .configuration_granite import GraniteConfig   logger = logging.get_logge...

[View in documentation](modeling_granite.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...nel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_granite.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModelOutputWithPast = self....

[View in documentation](modeling_granite.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...        )          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modeling_granite.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModelOutputWithPa...

[View in documentation](modeling_granite.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ... = () if output_attentions else None          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modeling_granite.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_granite.py_docs.md)

### `down_proj`

Occurrences: 4

Context: ...rmediate_size, bias=config.mlp_bias)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_granite.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_granite.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_granite.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...`): input to the layer of shape `(batch, seq_len, embed_dim)`             attention_mask (`torch.FloatTensor`...

[View in documentation](modeling_granite.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_granite.py_docs.md)

### `embedding_multiplier`

Occurrences: 3

Context: ... self.gradient_checkpointing = False         self.embedding_multiplier = config.embedding_multiplier          # Initiali...

[View in documentation](modeling_granite.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_granite.py_docs.md)

### `forward`

Occurrences: 7

Context: ...ze, bias=config.attention_bias         )      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modeling_granite.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...rCausalLM          >>> model = GraniteForCausalLM.from_pretrained("meta-granite/Granite-2-7b-hf")         >>> token...

[View in documentation](modeling_granite.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...iate_size = config.intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_granite.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_granite.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...n_granite import GraniteConfig   logger = logging.get_logger(__name__)   def rotate_half(x):     """Rotates ha...

[View in documentation](modeling_granite.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_granite.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...raniteRotaryEmbedding(config=config)         self.gradient_checkpointing = False         self.embedding_multiplier = confi...

[View in documentation](modeling_granite.py_docs.md)

### `head_dim`

Occurrences: 18

Context: ...osition_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the shape [ba...

[View in documentation](modeling_granite.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...fig.mlp_bias)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self, x):         down_proj = s...

[View in documentation](modeling_granite.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_granite.py_docs.md)

### `hidden_size`

Occurrences: 20

Context: ...elf.head_dim = getattr(config, "head_dim", config.hidden_size // config.num_attention_heads)         self.num_k...

[View in documentation](modeling_granite.py_docs.md)

### `hidden_states`

Occurrences: 53

Context: ... sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     "...

[View in documentation](modeling_granite.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_granite.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_granite.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_granite.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...       self.mlp = GraniteMLP(config)         self.input_layernorm = GraniteRMSNorm(config.hidden_size, eps=config.r...

[View in documentation](modeling_granite.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...  ) -> tuple[torch.Tensor, torch.Tensor]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_granite.py_docs.md)

### `inputs_embeds`

Occurrences: 14

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_granite.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...elf.hidden_size = config.hidden_size         self.intermediate_size = config.intermediate_size         self.gate_proj...

[View in documentation](modeling_granite.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ... }   class GraniteRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_granite.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_granite.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...n_dropout = config.attention_dropout         self.is_causal = True          self.q_proj = nn.Linear(         ...

[View in documentation](modeling_granite.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_granite.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.k_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_granite.py_docs.md)

### `key_sequence_length`

Occurrences: 1

Context: ...h_size, 1,                 query_sequence_length, key_sequence_length)` if default attention is used.             outpu...

[View in documentation](modeling_granite.py_docs.md)

### `key_states`

Occurrences: 9

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_granite.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_granite.py_docs.md)

### `layer_idx`

Occurrences: 9

Context: ...""      def __init__(self, config: GraniteConfig, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modeling_granite.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...ll_hidden_states += (hidden_states,)              layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modeling_granite.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModel...

[View in documentation](modeling_granite.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}     _tp_pla...

[View in documentation](modeling_granite.py_docs.md)

### `logits_scaling`

Occurrences: 1

Context: ...ndices, :])         logits = logits / self.config.logits_scaling  # main diff with Llama          loss = None     ...

[View in documentation](modeling_granite.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_granite.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_granite.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_layers...

[View in documentation](modeling_granite.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modeling_granite.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_granite.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_granite.py_docs.md)

### `mlp_bias`

Occurrences: 3

Context: ....hidden_size, self.intermediate_size, bias=config.mlp_bias)         self.up_proj = nn.Linear(self.hidden_siz...

[View in documentation](modeling_granite.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_granite.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modeling_granite.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...delOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_granite.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_granite.py_docs.md)

### `modular_granite`

Occurrences: 2

Context: ...ly generated from src/transformers/models/granite/modular_granite.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_granite.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...mbed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_granite.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_granite.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim)     """     batch, num_key_val...

[View in documentation](modeling_granite.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = GraniteRMSNorm(co...

[View in documentation](modeling_granite.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_granite.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_granite.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.o_proj = nn.Linear(             config.num_attention_hea...

[View in documentation](modeling_granite.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_granite.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_granite.py_docs.md)

### `output_attentions`

Occurrences: 21

Context: ... past_key_values: Optional[Cache] = None,         output_attentions: Optional[bool] = False,         use_cache: Optio...

[View in documentation](modeling_granite.py_docs.md)

### `output_hidden_states`

Occurrences: 15

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_granite.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_granite.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_granite.py_docs.md)

### `past_key_values`

Occurrences: 26

Context: ...tion_mask: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_granite.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_granite.py_docs.md)

### `position_embeddings`

Occurrences: 9

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modeling_granite.py_docs.md)

### `position_ids`

Occurrences: 26

Context: ...im=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Pos...

[View in documentation](modeling_granite.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_granite.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = GraniteRMSNorm(config.hidden_size, eps=config.r...

[View in documentation](modeling_granite.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs()     @auto_docstring ...

[View in documentation](modeling_granite.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_granite.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_granite.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...opout         self.is_causal = True          self.q_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_granite.py_docs.md)

### `query_sequence_length`

Occurrences: 1

Context: ...ntion is used or `(batch_size, 1,                 query_sequence_length, key_sequence_length)` if default attention is us...

[View in documentation](modeling_granite.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modeling_granite.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: GraniteConfig, d...

[View in documentation](modeling_granite.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_granite.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ..._half(k) * sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_granite.py_docs.md)

### `residual_multiplier`

Occurrences: 4

Context: ...idden_size, eps=config.rms_norm_eps)         self.residual_multiplier = config.residual_multiplier      def forward(   ...

[View in documentation](modeling_granite.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_granite.py_docs.md)

### `rms_norm_eps`

Occurrences: 3

Context: ...m = GraniteRMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = GraniteR...

[View in documentation](modeling_granite.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_granite.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_granite.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_granite.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_granite.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = GraniteRotaryEmbedding(config=config)         s...

[View in documentation](modeling_granite.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...fig   logger = logging.get_logger(__name__)   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_granite.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...elf.hidden_size = config.hidden_size         self.self_attn = GraniteAttention(config=config, layer_idx=layer...

[View in documentation](modeling_granite.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_granite.py_docs.md)

### `seq_len`

Occurrences: 7

Context: ...and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the...

[View in documentation](modeling_granite.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...             attention mask of size `(batch_size, sequence_length)` if flash attention is used or `(batch_size, 1, ...

[View in documentation](modeling_granite.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_granite.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_granite.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...GraniteConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["GraniteDecoderLa...

[View in documentation](modeling_granite.py_docs.md)

### `torch`

Occurrences: 67

Context: ...llable from typing import Optional, Union  import torch from torch import nn  from ...activations import ...

[View in documentation](modeling_granite.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...   This file was automatically generated from src/transformers/models/granite/modular_granite.py. #             ...

[View in documentation](modeling_granite.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_granite.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_granite.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...rmediate_size, bias=config.mlp_bias)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_granite.py_docs.md)

### `use_cache`

Occurrences: 20

Context: ...utput_attentions: Optional[bool] = False,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_granite.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...mport GenerationMixin from ...integrations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_granite.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.v_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_granite.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_granite.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_granite.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_granite.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...d self.training and use_cache:             logger.warning_once(                 "`use_cache=True` is incompatibl...

[View in documentation](modeling_granite.py_docs.md)

