# Keywords: modular_cohere2.py

**File**: `src/transformers/models/cohere2/modular_cohere2.py`
**Keywords extracted**: 151

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dize_rope_params, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_cohere2.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...shAttentionKwargs from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_rope_utils import (     RopePara...

[View in documentation](modular_cohere2.py_docs.md)

### `Cache`

Occurrences: 4

Context: ...import torch.nn as nn  from ...cache_utils import Cache, DynamicCache from ...configuration_utils import ...

[View in documentation](modular_cohere2.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...ns under the License. from collections.abc import Callable from typing import Optional  import torch import ...

[View in documentation](modular_cohere2.py_docs.md)

### `Cohere2Attention`

Occurrences: 1

Context: ...here2LayerNorm(CohereLayerNorm):     pass   class Cohere2Attention(CohereAttention):     """Multi-headed attention f...

[View in documentation](modular_cohere2.py_docs.md)

### `Cohere2Config`

Occurrences: 8

Context: ...l   logger = logging.get_logger(__name__)   class Cohere2Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_cohere2.py_docs.md)

### `Cohere2DecoderLayer`

Occurrences: 1

Context: ...         return attn_output, attn_weights   class Cohere2DecoderLayer(CohereDecoderLayer):     def __init__(self, confi...

[View in documentation](modular_cohere2.py_docs.md)

### `Cohere2ForCausalLM`

Occurrences: 2

Context: ...ast_key_values=past_key_values,         )   class Cohere2ForCausalLM(CohereForCausalLM):     pass   __all__ = ["Cohere...

[View in documentation](modular_cohere2.py_docs.md)

### `Cohere2LayerNorm`

Occurrences: 2

Context: ....to(dtype=x.dtype), sin.to(dtype=x.dtype)   class Cohere2LayerNorm(CohereLayerNorm):     pass   class Cohere2Attenti...

[View in documentation](modular_cohere2.py_docs.md)

### `Cohere2Model`

Occurrences: 4

Context: ....      ```python     >>> from transformers import Cohere2Model, Cohere2Config      >>> # Initializing a Cohere N...

[View in documentation](modular_cohere2.py_docs.md)

### `Cohere2PreTrainedModel`

Occurrences: 2

Context: ...n_states_mlp         return hidden_states   class Cohere2PreTrainedModel(CoherePreTrainedModel):     config: Cohere2Config...

[View in documentation](modular_cohere2.py_docs.md)

### `Cohere2RotaryEmbedding`

Occurrences: 1

Context: ...eta)         rope_config_validation(self)   class Cohere2RotaryEmbedding(CohereRotaryEmbedding):     @torch.no_grad()     ...

[View in documentation](modular_cohere2.py_docs.md)

### `CohereAttention`

Occurrences: 2

Context: ...ogging from ..cohere.modeling_cohere import (     CohereAttention,     CohereDecoderLayer,     CohereForCausalLM,  ...

[View in documentation](modular_cohere2.py_docs.md)

### `CohereDecoderLayer`

Occurrences: 2

Context: ...modeling_cohere import (     CohereAttention,     CohereDecoderLayer,     CohereForCausalLM,     CohereLayerNorm,     ...

[View in documentation](modular_cohere2.py_docs.md)

### `CohereLayerNorm`

Occurrences: 2

Context: ...   CohereDecoderLayer,     CohereForCausalLM,     CohereLayerNorm,     CoherePreTrainedModel,     CohereRotaryEmbed...

[View in documentation](modular_cohere2.py_docs.md)

### `CohereModel`

Occurrences: 2

Context: ...iguration class to store the configuration of a [`CohereModel`]. It is used to instantiate an Cohere     model ...

[View in documentation](modular_cohere2.py_docs.md)

### `CoherePreTrainedModel`

Occurrences: 2

Context: ...,     CohereForCausalLM,     CohereLayerNorm,     CoherePreTrainedModel,     CohereRotaryEmbedding,     apply_rotary_pos_...

[View in documentation](modular_cohere2.py_docs.md)

### `CohereRotaryEmbedding`

Occurrences: 2

Context: ...  CohereLayerNorm,     CoherePreTrainedModel,     CohereRotaryEmbedding,     apply_rotary_pos_emb,     eager_attention_fo...

[View in documentation](modular_cohere2.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...torch.nn as nn  from ...cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_cohere2.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 3

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modular_cohere2.py_docs.md)

### `FloatTensor`

Occurrences: 4

Context: ...npack[FlashAttentionKwargs],     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modular_cohere2.py_docs.md)

### `Gemma2Model`

Occurrences: 2

Context: ...n_forward, ) from ..gemma2.modeling_gemma2 import Gemma2Model   logger = logging.get_logger(__name__)   class C...

[View in documentation](modular_cohere2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Cohere Inc. HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modular_cohere2.py_docs.md)

### `Llama`

Occurrences: 1

Context: ....repeat_interleave(freqs, 2, dim=-1)  # diff from Llama: we interleave() instead of cat()             cos...

[View in documentation](modular_cohere2.py_docs.md)

### `LongTensor`

Occurrences: 5

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[FlashAttentionK...

[View in documentation](modular_cohere2.py_docs.md)

### `Optional`

Occurrences: 41

Context: ...ollections.abc import Callable from typing import Optional  import torch import torch.nn as nn  from ...cach...

[View in documentation](modular_cohere2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ..., DynamicCache from ...configuration_utils import PreTrainedConfig, layer_type_validation from ...masking_utils impo...

[View in documentation](modular_cohere2.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...WithPast from ...modeling_rope_utils import (     RopeParameters,     dynamic_rope_update,     rope_config_validat...

[View in documentation](modular_cohere2.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, logging from ..cohere.modeling_cohere import (  ...

[View in documentation](modular_cohere2.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ...TENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKwargs, logging ...

[View in documentation](modular_cohere2.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_cohere2.py_docs.md)

### `__init__`

Occurrences: 8

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](modular_cohere2.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...rePreTrainedModel,     CohereRotaryEmbedding,     apply_rotary_pos_emb,     eager_attention_forward, ) from ..gemma2.mod...

[View in documentation](modular_cohere2.py_docs.md)

### `attention_bias`

Occurrences: 8

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, defaults to `False`, *optional*, default...

[View in documentation](modular_cohere2.py_docs.md)

### `attention_dropout`

Occurrences: 7

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_cohere2.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_cohere2.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](modular_cohere2.py_docs.md)

### `attention_scaling`

Occurrences: 2

Context: ...stead of cat()             cos = emb.cos() * self.attention_scaling             sin = emb.sin() * self.attention_scal...

[View in documentation](modular_cohere2.py_docs.md)

### `attention_type`

Occurrences: 2

Context: ... super().__init__(config, layer_idx)         self.attention_type = config.layer_types[layer_idx]      def forward(...

[View in documentation](modular_cohere2.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_cohere2.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_cohere2.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](modular_cohere2.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](modular_cohere2.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...ults to 0):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 5):             B...

[View in documentation](modular_cohere2.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ...      if past_key_values is not None:             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modular_cohere2.py_docs.md)

### `cache_position`

Occurrences: 14

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_cohere2.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...onal  import torch import torch.nn as nn  from ...cache_utils import Cache, DynamicCache from ...configuration_...

[View in documentation](modular_cohere2.py_docs.md)

### `causal_mask_mapping`

Occurrences: 3

Context: ..._position.unsqueeze(0)          if not isinstance(causal_mask_mapping := attention_mask, dict):             mask_kwargs...

[View in documentation](modular_cohere2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Callable from typing import Optional  impo...

[View in documentation](modular_cohere2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ......cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConfig, layer_type_validation fr...

[View in documentation](modular_cohere2.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...ayer_type_validation from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modular_cohere2.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 2

Context: ... from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_cohere2.py_docs.md)

### `decoder_layer`

Occurrences: 3

Context: ...ary_emb(hidden_states, position_ids)          for decoder_layer in self.layers:             hidden_states = decod...

[View in documentation](modular_cohere2.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modular_cohere2.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ....*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {    ...

[View in documentation](modular_cohere2.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: ...eling_rope_utils import (     RopeParameters,     dynamic_rope_update,     rope_config_validation,     standardize_rope...

[View in documentation](modular_cohere2.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...ereRotaryEmbedding,     apply_rotary_pos_emb,     eager_attention_forward, ) from ..gemma2.modeling_gemma2 import Gemma2Mod...

[View in documentation](modular_cohere2.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](modular_cohere2.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 255001):         ...

[View in documentation](modular_cohere2.py_docs.md)

### `forward`

Occurrences: 5

Context: ... in the config so it can be used in the attention forward functions         self.head_dim = hidden_size // ...

[View in documentation](modular_cohere2.py_docs.md)

### `full_attention`

Occurrences: 2

Context: ...ool((i + 1) % self._sliding_window_pattern) else "full_attention"                 for i in range(self.num_hidden_l...

[View in documentation](modular_cohere2.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...lf_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "col...

[View in documentation](modular_cohere2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ling_gemma2 import Gemma2Model   logger = logging.get_logger(__name__)   class Cohere2Config(PreTrainedConfig)...

[View in documentation](modular_cohere2.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_cohere2.py_docs.md)

### `head_dim`

Occurrences: 10

Context: ...ling or rope_parameters         # Need to specify head_dim in the config so it can be used in the attention ...

[View in documentation](modular_cohere2.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](modular_cohere2.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_cohere2.py_docs.md)

### `hidden_size`

Occurrences: 12

Context: ..._ids` passed when calling [`CohereModel`]         hidden_size (`int`, *optional*, defaults to 8192):           ...

[View in documentation](modular_cohere2.py_docs.md)

### `hidden_states`

Occurrences: 25

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](modular_cohere2.py_docs.md)

### `hidden_states_attention`

Occurrences: 2

Context: ...tes = self.input_layernorm(hidden_states)         hidden_states_attention, _ = self.self_attn(             hidden_states=hi...

[View in documentation](modular_cohere2.py_docs.md)

### `hidden_states_mlp`

Occurrences: 2

Context: ...osition,             **kwargs,         )          hidden_states_mlp = self.mlp(hidden_states)         hidden_states =...

[View in documentation](modular_cohere2.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_cohere2.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...          "config": self.config,                 "input_embeds": inputs_embeds,                 "attention_mask"...

[View in documentation](modular_cohere2.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](modular_cohere2.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...dual = hidden_states         hidden_states = self.input_layernorm(hidden_states)         hidden_states_attention, _...

[View in documentation](modular_cohere2.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ....Tensor], Optional[tuple[torch.Tensor]]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_cohere2.py_docs.md)

### `inputs_embeds`

Occurrences: 10

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](modular_cohere2.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`CohereModel`]         hidd...

[View in documentation](modular_cohere2.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 22528):          ...

[View in documentation](modular_cohere2.py_docs.md)

### `inv_freq`

Occurrences: 1

Context: ..., position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(position_ids.shape[...

[View in documentation](modular_cohere2.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modular_cohere2.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...n_dropout = config.attention_dropout         self.is_causal = True         layer_type = config.layer_types[la...

[View in documentation](modular_cohere2.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, d...

[View in documentation](modular_cohere2.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](modular_cohere2.py_docs.md)

### `key_states`

Occurrences: 6

Context: ...tates).view(hidden_shape).transpose(1, 2)         key_states = self.k_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_cohere2.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](modular_cohere2.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...P     ```     """      model_type = "cohere2"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = { ...

[View in documentation](modular_cohere2.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_cohere2.py_docs.md)

### `layer_idx`

Occurrences: 8

Context: ...""      def __init__(self, config: Cohere2Config, layer_idx: Optional[int] = None):         nn.Module.__init_...

[View in documentation](modular_cohere2.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](modular_cohere2.py_docs.md)

### `layer_type`

Occurrences: 2

Context: ...ion_dropout         self.is_causal = True         layer_type = config.layer_types[layer_idx] if hasattr(config...

[View in documentation](modular_cohere2.py_docs.md)

### `layer_type_validation`

Occurrences: 2

Context: ...m ...configuration_utils import PreTrainedConfig, layer_type_validation from ...masking_utils import create_causal_mask, ...

[View in documentation](modular_cohere2.py_docs.md)

### `layer_types`

Occurrences: 10

Context: ... of the sliding window attention context.         layer_types (`list`, *optional*):             Attention patte...

[View in documentation](modular_cohere2.py_docs.md)

### `logit_scale`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         logit_scale (`float`, *optional*, defaults to 0.0625):       ...

[View in documentation](modular_cohere2.py_docs.md)

### `mask_kwargs`

Occurrences: 3

Context: ...ask_mapping := attention_mask, dict):             mask_kwargs = {                 "config": self.config,       ...

[View in documentation](modular_cohere2.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...t PreTrainedConfig, layer_type_validation from ...masking_utils import create_causal_mask, create_sliding_window_...

[View in documentation](modular_cohere2.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 8192):           ...

[View in documentation](modular_cohere2.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...odel.config # doctest: +SKIP     ```     """      model_type = "cohere2"     keys_to_ignore_at_inference = ["p...

[View in documentation](modular_cohere2.py_docs.md)

### `modeling_cohere`

Occurrences: 1

Context: ... import TransformersKwargs, logging from ..cohere.modeling_cohere import (     CohereAttention,     CohereDecoderLa...

[View in documentation](modular_cohere2.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...l_mask, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outp...

[View in documentation](modular_cohere2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_r...

[View in documentation](modular_cohere2.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...ng_outputs import BaseModelOutputWithPast from ...modeling_rope_utils import (     RopeParameters,     dynamic_rope_upd...

[View in documentation](modular_cohere2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...alidation,     standardize_rope_params, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing...

[View in documentation](modular_cohere2.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...otaryEmbedding(CohereRotaryEmbedding):     @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modular_cohere2.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 64):             ...

[View in documentation](modular_cohere2.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...The scaling factor for the output logits.         num_hidden_layers (`int`, *optional*, defaults to 40):             ...

[View in documentation](modular_cohere2.py_docs.md)

### `num_key_value_groups`

Occurrences: 1

Context: ..._size // config.num_attention_heads)         self.num_key_value_groups = config.num_attention_heads // config.num_key_va...

[View in documentation](modular_cohere2.py_docs.md)

### `num_key_value_heads`

Occurrences: 11

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](modular_cohere2.py_docs.md)

### `o_proj`

Occurrences: 3

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "c...

[View in documentation](modular_cohere2.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, defaults to 0):             P...

[View in documentation](modular_cohere2.py_docs.md)

### `past_key_values`

Occurrences: 18

Context: ...e = "cohere2"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.se...

[View in documentation](modular_cohere2.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_cohere2.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_cohere2.py_docs.md)

### `position_ids`

Occurrences: 11

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modular_cohere2.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...at().expand(position_ids.shape[0], -1, 1)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modular_cohere2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_cohere2.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](modular_cohere2.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_cohere2.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ....float()).transpose(1, 2)             emb = torch.repeat_interleave(freqs, 2, dim=-1)  # diff from Llama: we interlea...

[View in documentation](modular_cohere2.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...     RopeParameters,     dynamic_rope_update,     rope_config_validation,     standardize_rope_params, ) from ...modeling_...

[View in documentation](modular_cohere2.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](modular_cohere2.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...f.layer_types = layer_types         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](modular_cohere2.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](modular_cohere2.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ... inputs_embeds         position_embeddings = self.rotary_emb(hidden_states, position_ids)          for decoder...

[View in documentation](modular_cohere2.py_docs.md)

### `self_attn`

Occurrences: 5

Context: ...es"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](modular_cohere2.py_docs.md)

### `sliding_attention`

Occurrences: 3

Context: ...            self.layer_types = [                 "sliding_attention" if bool((i + 1) % self._sliding_window_pattern) ...

[View in documentation](modular_cohere2.py_docs.md)

### `sliding_window`

Occurrences: 9

Context: ...ut ratio for the attention probabilities.         sliding_window (`int`, *optional*, defaults to 4096):           ...

[View in documentation](modular_cohere2.py_docs.md)

### `sliding_window_pattern`

Occurrences: 2

Context: ...       self._sliding_window_pattern = kwargs.get("sliding_window_pattern", 4)          if self.layer_types is None:       ...

[View in documentation](modular_cohere2.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...amic_rope_update,     rope_config_validation,     standardize_rope_params, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modular_cohere2.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...001):             End of stream token id.         tie_word_embeddings (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_cohere2.py_docs.md)

### `torch`

Occurrences: 27

Context: ...port Callable from typing import Optional  import torch import torch.nn as nn  from ...cache_utils import...

[View in documentation](modular_cohere2.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ... from typing import Optional  import torch import torch.nn as nn  from ...cache_utils import Cache, DynamicC...

[View in documentation](modular_cohere2.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ttern for each layer.      ```python     >>> from transformers import Cohere2Model, Cohere2Config      >>> # Ini...

[View in documentation](modular_cohere2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](modular_cohere2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. from collections.abc import Callable from typing import Optional  import torch import torch.nn as ...

[View in documentation](modular_cohere2.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ....mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "r...

[View in documentation](modular_cohere2.py_docs.md)

### `use_cache`

Occurrences: 11

Context: ... epsilon used by the layer normalization.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_cohere2.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](modular_cohere2.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_states = self.v_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_cohere2.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...AI/c4ai-command-r-v01) model.       Args:         vocab_size (`int`, *optional*, defaults to 256000):         ...

[View in documentation](modular_cohere2.py_docs.md)

