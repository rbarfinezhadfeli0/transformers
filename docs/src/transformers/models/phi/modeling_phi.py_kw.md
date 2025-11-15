# Keywords: modeling_phi.py

**File**: `src/transformers/models/phi/modeling_phi.py`
**Keywords extracted**: 183

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...import torch.nn as nn  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_phi.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_phi.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, PhiForCausalLM          >>> model = PhiForCausal...

[View in documentation](modeling_phi.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 4

Context: ...kpointingLayer, ) from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_uti...

[View in documentation](modeling_phi.py_docs.md)

### `Cache`

Occurrences: 5

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_phi.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_phi.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_phi.py_docs.md)

### `FloatTensor`

Occurrences: 5

Context: ...]] = None,         **kwargs,     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modeling_phi.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_phi.py_docs.md)

### `GenericForSequenceClassification`

Occurrences: 2

Context: ..._causal_mask from ...modeling_layers import (     GenericForSequenceClassification,     GenericForTokenClassification,     GradientC...

[View in documentation](modeling_phi.py_docs.md)

### `GenericForTokenClassification`

Occurrences: 2

Context: ...mport (     GenericForSequenceClassification,     GenericForTokenClassification,     GradientCheckpointingLayer, ) from ...modeli...

[View in documentation](modeling_phi.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ification,     GenericForTokenClassification,     GradientCheckpointingLayer, ) from ...modeling_outputs import BaseModelOutpu...

[View in documentation](modeling_phi.py_docs.md)

### `LayerNorm`

Occurrences: 4

Context: ...f.qk_layernorm:             self.q_layernorm = nn.LayerNorm(                 config.hidden_size // config.num...

[View in documentation](modeling_phi.py_docs.md)

### `LongTensor`

Occurrences: 11

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.Lon...

[View in documentation](modeling_phi.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..._size, self.padding_idx)         self.layers = nn.ModuleList(             [PhiDecoderLayer(config, layer_idx) ...

[View in documentation](modeling_phi.py_docs.md)

### `Optional`

Occurrences: 35

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch import torch.nn as nn  from ...

[View in documentation](modeling_phi.py_docs.md)

### `PhiAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class PhiAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_phi.py_docs.md)

### `PhiConfig`

Occurrences: 7

Context: ...check_model_inputs from .configuration_phi import PhiConfig   logger = logging.get_logger(__name__)   class P...

[View in documentation](modeling_phi.py_docs.md)

### `PhiDecoderLayer`

Occurrences: 4

Context: ...dden_states)         return hidden_states   class PhiDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_phi.py_docs.md)

### `PhiForCausalLM`

Occurrences: 4

Context: ...all_self_attns,         )   @auto_docstring class PhiForCausalLM(PhiPreTrainedModel, GenerationMixin):     _tied_w...

[View in documentation](modeling_phi.py_docs.md)

### `PhiForSequenceClassification`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class PhiForSequenceClassification(GenericForSequenceClassification, PhiPreTrainedMo...

[View in documentation](modeling_phi.py_docs.md)

### `PhiForTokenClassification`

Occurrences: 2

Context: ...sification, PhiPreTrainedModel):     pass   class PhiForTokenClassification(GenericForTokenClassification, PhiPreTrainedModel...

[View in documentation](modeling_phi.py_docs.md)

### `PhiMLP`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class PhiMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_phi.py_docs.md)

### `PhiModel`

Occurrences: 3

Context: ...ons": PhiAttention,     }   @auto_docstring class PhiModel(PhiPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_phi.py_docs.md)

### `PhiPreTrainedModel`

Occurrences: 6

Context: ...)          return outputs   @auto_docstring class PhiPreTrainedModel(PreTrainedModel):     config: PhiConfig     base_...

[View in documentation](modeling_phi.py_docs.md)

### `PhiRotaryEmbedding`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class PhiRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_phi.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_phi.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_phi.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_phi.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modeling_phi.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_phi.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_phi.py_docs.md)

### `__init__`

Occurrences: 12

Context: ...sor  # fix linting for `register_buffer`      def __init__(self, config: PhiConfig, device=None):         su...

[View in documentation](modeling_phi.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...nit__()         self.config = config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn...

[View in documentation](modeling_phi.py_docs.md)

### `all_hidden_states`

Occurrences: 4

Context: ...s=position_ids)          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_phi.py_docs.md)

### `all_self_attns`

Occurrences: 3

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None          for ...

[View in documentation](modeling_phi.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_phi.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...  self.scaling = self.head_dim**-0.5         self.attention_dropout = config.attention_dropout         self.is_causal...

[View in documentation](modeling_phi.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ... = int(head_dim * partial_rotary_factor)          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_phi.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_phi.py_docs.md)

### `attention_mask`

Occurrences: 15

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_phi.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_phi.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_phi.py_docs.md)

### `attn_outputs`

Occurrences: 4

Context: ...(hidden_states)          # Self Attention         attn_outputs, self_attn_weights = self.self_attn(             ...

[View in documentation](modeling_phi.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_phi.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic ...

[View in documentation](modeling_phi.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...Model(PreTrainedModel):     config: PhiConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_phi.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_phi.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modeling_phi.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_phi.py_docs.md)

### `cache_position`

Occurrences: 18

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_phi.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ... as nn  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_phi.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic import check_model...

[View in documentation](modeling_phi.py_docs.md)

### `causal_mask`

Occurrences: 4

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_phi.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...eturn_tuple, logging from ...utils.generic import check_model_inputs from .configuration_phi import PhiConfig   logger...

[View in documentation](modeling_phi.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modeling_phi.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_phi.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...embed_tokens.weight"}     _tp_plan = {"lm_head": "colwise_rep"}     _pp_plan = {"lm_head": (["hidden_states"], ...

[View in documentation](modeling_phi.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_phi.py_docs.md)

### `configuration_phi`

Occurrences: 1

Context: ... ...utils.generic import check_model_inputs from .configuration_phi import PhiConfig   logger = logging.get_logger(__...

[View in documentation](modeling_phi.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...port GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_layers import (     GenericForSe...

[View in documentation](modeling_phi.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ... = () if output_attentions else None          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modeling_phi.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_phi.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_phi.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_phi.py_docs.md)

### `elementwise_affine`

Occurrences: 2

Context: ...g.num_attention_heads, eps=config.layer_norm_eps, elementwise_affine=True             )             self.k_layernorm =...

[View in documentation](modeling_phi.py_docs.md)

### `embd_pdrop`

Occurrences: 1

Context: ...se         self.embed_dropout = nn.Dropout(config.embd_pdrop)         self.final_layernorm = nn.LayerNorm(conf...

[View in documentation](modeling_phi.py_docs.md)

### `embed_dropout`

Occurrences: 2

Context: ... self.gradient_checkpointing = False         self.embed_dropout = nn.Dropout(config.embd_pdrop)         self.fina...

[View in documentation](modeling_phi.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_phi.py_docs.md)

### `feed_forward_hidden_states`

Occurrences: 2

Context: ...tputs = self.resid_dropout(attn_outputs)          feed_forward_hidden_states = self.resid_dropout(self.mlp(hidden_states))    ...

[View in documentation](modeling_phi.py_docs.md)

### `final_layernorm`

Occurrences: 2

Context: ...pout = nn.Dropout(config.embd_pdrop)         self.final_layernorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_phi.py_docs.md)

### `forward`

Occurrences: 6

Context: ...h advanced RoPE types (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded...

[View in documentation](modeling_phi.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...hiForCausalLM          >>> model = PhiForCausalLM.from_pretrained("meta-phi/Phi-2-7b-hf")         >>> tokenizer = A...

[View in documentation](modeling_phi.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_phi.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...iguration_phi import PhiConfig   logger = logging.get_logger(__name__)   class PhiRotaryEmbedding(nn.Module): ...

[View in documentation](modeling_phi.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_phi.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ... = PhiRotaryEmbedding(config=config)         self.gradient_checkpointing = False         self.embed_dropout = nn.Dropout(c...

[View in documentation](modeling_phi.py_docs.md)

### `head_dim`

Occurrences: 22

Context: ...ttr(config, "partial_rotary_factor", 1.0)         head_dim = getattr(config, "head_dim", None) or config.hid...

[View in documentation](modeling_phi.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn.Linear(config.hidden_size,...

[View in documentation](modeling_phi.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_phi.py_docs.md)

### `hidden_size`

Occurrences: 14

Context: ...dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_attention_heads         dim = int(h...

[View in documentation](modeling_phi.py_docs.md)

### `hidden_states`

Occurrences: 44

Context: ... sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     "...

[View in documentation](modeling_phi.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_phi.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_phi.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...x)         self.mlp = PhiMLP(config)         self.input_layernorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_phi.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_phi.py_docs.md)

### `inputs_embeds`

Occurrences: 14

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_phi.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...  self.fc1 = nn.Linear(config.hidden_size, config.intermediate_size)         self.fc2 = nn.Linear(config.intermediate...

[View in documentation](modeling_phi.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...ame__)   class PhiRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_phi.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_phi.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...n_dropout = config.attention_dropout         self.is_causal = True         self.q_proj = nn.Linear(config.hid...

[View in documentation](modeling_phi.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_phi.py_docs.md)

### `k_layernorm`

Occurrences: 2

Context: ...ntwise_affine=True             )             self.k_layernorm = nn.LayerNorm(                 config.hidden_siz...

[View in documentation](modeling_phi.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...on_heads * self.head_dim, bias=True)         self.k_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modeling_phi.py_docs.md)

### `key_pass`

Occurrences: 2

Context: ... self.rotary_ndims :],         )         key_rot, key_pass = (             key_states[..., : self.rotary_ndi...

[View in documentation](modeling_phi.py_docs.md)

### `key_rot`

Occurrences: 4

Context: ...ates[..., self.rotary_ndims :],         )         key_rot, key_pass = (             key_states[..., : self....

[View in documentation](modeling_phi.py_docs.md)

### `key_states`

Occurrences: 12

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_phi.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_phi.py_docs.md)

### `layer_idx`

Occurrences: 9

Context: ...per"""      def __init__(self, config: PhiConfig, layer_idx: int):         super().__init__()         self.co...

[View in documentation](modeling_phi.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...en_size // config.num_attention_heads, eps=config.layer_norm_eps, elementwise_affine=True             )           ...

[View in documentation](modeling_phi.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...ll_hidden_states += (hidden_states,)              layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modeling_phi.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}     _tp_pla...

[View in documentation](modeling_phi.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_phi.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_phi.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_layers...

[View in documentation](modeling_phi.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modeling_phi.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_phi.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_phi.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_layers import (     GenericForSequenceClassification,   ...

[View in documentation](modeling_phi.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...cation,     GradientCheckpointingLayer, ) from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modeling_phi.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...delOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_phi.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_phi.py_docs.md)

### `modular_phi`

Occurrences: 2

Context: ...ically generated from src/transformers/models/phi/modular_phi.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_phi.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...mbed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_phi.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_phi.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads         dim = int(head_dim * partial_rotary_facto...

[View in documentation](modeling_phi.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ... :],         )         # [batch_size, seq_length, num_heads, head_dim // config.partial_rotary_factor]       ...

[View in documentation](modeling_phi.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.rotary_emb = PhiRotaryEm...

[View in documentation](modeling_phi.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_phi.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_phi.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_phi.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_phi.py_docs.md)

### `output_attentions`

Occurrences: 13

Context: ... past_key_values: Optional[Cache] = None,         output_attentions: Optional[bool] = False,         use_cache: Optio...

[View in documentation](modeling_phi.py_docs.md)

### `output_hidden_states`

Occurrences: 8

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_phi.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_phi.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_phi.py_docs.md)

### `partial_rotary_factor`

Occurrences: 5

Context: ...se = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config, "partial_rotary_factor", 1.0)  ...

[View in documentation](modeling_phi.py_docs.md)

### `past_key_values`

Occurrences: 23

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_phi.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_phi.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modeling_phi.py_docs.md)

### `position_ids`

Occurrences: 27

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_phi.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_phi.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs()     @auto_docstring ...

[View in documentation](modeling_phi.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_phi.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_phi.py_docs.md)

### `q_layernorm`

Occurrences: 2

Context: ...rm         if self.qk_layernorm:             self.q_layernorm = nn.LayerNorm(                 config.hidden_siz...

[View in documentation](modeling_phi.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ropout         self.is_causal = True         self.q_proj = nn.Linear(config.hidden_size, config.num_attent...

[View in documentation](modeling_phi.py_docs.md)

### `qk_layernorm`

Occurrences: 4

Context: ..._dim * config.partial_rotary_factor)         self.qk_layernorm = config.qk_layernorm         if self.qk_layernor...

[View in documentation](modeling_phi.py_docs.md)

### `query_pass`

Occurrences: 2

Context: ...    # Partial rotary embedding         query_rot, query_pass = (             query_states[..., : self.rotary_n...

[View in documentation](modeling_phi.py_docs.md)

### `query_rot`

Occurrences: 4

Context: ...ddings         # Partial rotary embedding         query_rot, query_pass = (             query_states[..., : s...

[View in documentation](modeling_phi.py_docs.md)

### `query_states`

Occurrences: 7

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modeling_phi.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: PhiConfig, devic...

[View in documentation](modeling_phi.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_phi.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ..._half(k) * sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_phi.py_docs.md)

### `resid_dropout`

Occurrences: 3

Context: ...den_size, eps=config.layer_norm_eps)         self.resid_dropout = nn.Dropout(config.resid_pdrop)      def forward...

[View in documentation](modeling_phi.py_docs.md)

### `resid_pdrop`

Occurrences: 1

Context: ...s)         self.resid_dropout = nn.Dropout(config.resid_pdrop)      def forward(         self,         hidden_s...

[View in documentation](modeling_phi.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_phi.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_phi.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_phi.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config,...

[View in documentation](modeling_phi.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_phi.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...config.num_hidden_layers)]         )         self.rotary_emb = PhiRotaryEmbedding(config=config)         self....

[View in documentation](modeling_phi.py_docs.md)

### `rotary_ndims`

Occurrences: 5

Context: ..._dim, config.hidden_size, bias=True)         self.rotary_ndims = int(self.head_dim * config.partial_rotary_facto...

[View in documentation](modeling_phi.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...os.to(dtype=x.dtype), sin.to(dtype=x.dtype)   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_phi.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...dx: int):         super().__init__()         self.self_attn = PhiAttention(config, layer_idx=layer_idx)      ...

[View in documentation](modeling_phi.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...)          # Self Attention         attn_outputs, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_phi.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modeling_phi.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ...rotary_ndims :],         )         # [batch_size, seq_length, num_heads, head_dim // config.partial_rotary_fac...

[View in documentation](modeling_phi.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_phi.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_phi.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...ig: PhiConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["PhiDecoderLayer"...

[View in documentation](modeling_phi.py_docs.md)

### `torch`

Occurrences: 64

Context: ...llable from typing import Optional, Union  import torch import torch.nn as nn  from ...activations import...

[View in documentation](modeling_phi.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn as nn  from ...activations import ACT2FN from ......

[View in documentation](modeling_phi.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...   This file was automatically generated from src/transformers/models/phi/modular_phi.py. #               Do NOT...

[View in documentation](modeling_phi.py_docs.md)

### `typing`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨 from collections.abc import Callable from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_phi.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_phi.py_docs.md)

### `use_cache`

Occurrences: 19

Context: ...utput_attentions: Optional[bool] = False,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_phi.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ue_heads * self.head_dim, bias=True)         self.v_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modeling_phi.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_phi.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_phi.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...d self.training and use_cache:             logger.warning_once(                 "`use_cache=True` is incompatibl...

[View in documentation](modeling_phi.py_docs.md)

