# Keywords: modular_olmo3.py

**File**: `src/transformers/models/olmo3/modular_olmo3.py`
**Keywords extracted**: 128

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ..gem...

[View in documentation](modular_olmo3.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...indow_causal_mask from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_rope_utils import RopeParameters...

[View in documentation](modular_olmo3.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...rt TransformersKwargs  from ...cache_utils import Cache, DynamicCache from ...configuration_utils import ...

[View in documentation](modular_olmo3.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...s under the License.  from collections.abc import Callable from typing import Optional  import torch import ...

[View in documentation](modular_olmo3.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...sformersKwargs  from ...cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_olmo3.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         cache_position: Optional[torch.L...

[View in documentation](modular_olmo3.py_docs.md)

### `Gemma2RotaryEmbedding`

Occurrences: 2

Context: ...mport Unpack from ..gemma2.modeling_gemma2 import Gemma2RotaryEmbedding from ..olmo2.modeling_olmo2 import (     Olmo2Att...

[View in documentation](modular_olmo3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 the HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modular_olmo3.py_docs.md)

### `LongTensor`

Occurrences: 4

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[TransformersKwa...

[View in documentation](modular_olmo3.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...eps=config.rms_norm_eps)         self.layers = nn.ModuleList(             [Olmo3DecoderLayer(config, layer_idx...

[View in documentation](modular_olmo3.py_docs.md)

### `Olmo3Attention`

Occurrences: 1

Context: ...ow attention is used for 3 out of 4 layers. class Olmo3Attention(Olmo2Attention):     def __init__(self, config: O...

[View in documentation](modular_olmo3.py_docs.md)

### `Olmo3Config`

Occurrences: 6

Context: ...y_pos_emb,     eager_attention_forward, )   class Olmo3Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_olmo3.py_docs.md)

### `Olmo3DecoderLayer`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class Olmo3DecoderLayer(Olmo2DecoderLayer):     pass   class Olmo3RotaryE...

[View in documentation](modular_olmo3.py_docs.md)

### `Olmo3ForCausalLM`

Occurrences: 2

Context: ...ast_key_values=past_key_values,         )   class Olmo3ForCausalLM(Olmo2ForCausalLM):     pass   __all__ = [     "Ol...

[View in documentation](modular_olmo3.py_docs.md)

### `Olmo3Model`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`Olmo3Model`]. It is used to instantiate an OLMo3     model a...

[View in documentation](modular_olmo3.py_docs.md)

### `Olmo3PreTrainedModel`

Occurrences: 2

Context: ...mbedding(Gemma2RotaryEmbedding):     pass   class Olmo3PreTrainedModel(Olmo2PreTrainedModel):     pass   # The OLMo 3 mo...

[View in documentation](modular_olmo3.py_docs.md)

### `Olmo3RMSNorm`

Occurrences: 2

Context: ...eta)         rope_config_validation(self)   class Olmo3RMSNorm(Olmo2RMSNorm):     pass   # Olmo3 attention is id...

[View in documentation](modular_olmo3.py_docs.md)

### `Olmo3RotaryEmbedding`

Occurrences: 2

Context: ...DecoderLayer(Olmo2DecoderLayer):     pass   class Olmo3RotaryEmbedding(Gemma2RotaryEmbedding):     pass   class Olmo3Pre...

[View in documentation](modular_olmo3.py_docs.md)

### `Optional`

Occurrences: 32

Context: ...ollections.abc import Callable from typing import Optional  import torch import torch.nn as nn  from transfo...

[View in documentation](modular_olmo3.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ..., DynamicCache from ...configuration_utils import PreTrainedConfig, layer_type_validation from ...masking_utils impo...

[View in documentation](modular_olmo3.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...OutputWithPast from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](modular_olmo3.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ....nn as nn  from transformers.utils.generic import TransformersKwargs  from ...cache_utils import Cache, DynamicCache f...

[View in documentation](modular_olmo3.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...TENTION_FUNCTIONS from ...processing_utils import Unpack from ..gemma2.modeling_gemma2 import Gemma2Rotary...

[View in documentation](modular_olmo3.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_olmo3.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](modular_olmo3.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...,     Olmo2PreTrainedModel,     Olmo2RMSNorm,     apply_rotary_pos_emb,     eager_attention_forward, )   class Olmo3Conf...

[View in documentation](modular_olmo3.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, defaults to `False`, *optional*, default...

[View in documentation](modular_olmo3.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_olmo3.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_olmo3.py_docs.md)

### `attention_mask`

Occurrences: 8

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](modular_olmo3.py_docs.md)

### `attention_type`

Occurrences: 3

Context: ...ssert config.layer_types is not None         self.attention_type = config.layer_types[layer_idx]         self.slid...

[View in documentation](modular_olmo3.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_olmo3.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_olmo3.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](modular_olmo3.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](modular_olmo3.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...ults to 1):             Padding token id.         bos_token_id (`int`, *optional*):             Beginning of str...

[View in documentation](modular_olmo3.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modular_olmo3.py_docs.md)

### `cache_position`

Occurrences: 12

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_olmo3.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ....utils.generic import TransformersKwargs  from ...cache_utils import Cache, DynamicCache from ...configuration_...

[View in documentation](modular_olmo3.py_docs.md)

### `causal_mask_mapping`

Occurrences: 3

Context: ...ared by e.g. `generate`         if not isinstance(causal_mask_mapping := attention_mask, dict):             # Prepare m...

[View in documentation](modular_olmo3.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections.abc import Callable from typing import Optional  impo...

[View in documentation](modular_olmo3.py_docs.md)

### `colwise_rep`

Occurrences: 3

Context: ...tp_plan = {         "layers.*.self_attn.q_proj": "colwise_rep",  # we need to replicate here due to the added n...

[View in documentation](modular_olmo3.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ......cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConfig, layer_type_validation fr...

[View in documentation](modular_olmo3.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...ayer_type_validation from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modular_olmo3.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 2

Context: ... from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modular_olmo3.py_docs.md)

### `decoder_layer`

Occurrences: 3

Context: ...ary_emb(hidden_states, position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modular_olmo3.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ....*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {    ...

[View in documentation](modular_olmo3.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...,     Olmo2RMSNorm,     apply_rotary_pos_emb,     eager_attention_forward, )   class Olmo3Config(PreTrainedConfig):     r""...

[View in documentation](modular_olmo3.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](modular_olmo3.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 50279):          ...

[View in documentation](modular_olmo3.py_docs.md)

### `forward`

Occurrences: 2

Context: ...on_type == "sliding_attention" else None      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modular_olmo3.py_docs.md)

### `full_attention`

Occurrences: 2

Context: ...    "sliding_attention" if (i + 1) % 4 != 0 else "full_attention" for i in range(self.num_hidden_layers)          ...

[View in documentation](modular_olmo3.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...o the added norm on q and k         "layers.*.mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "col...

[View in documentation](modular_olmo3.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_olmo3.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ...1]         hidden_shape = (*input_shape, -1, self.head_dim)          query_states = self.q_norm(self.q_proj(...

[View in documentation](modular_olmo3.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](modular_olmo3.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_olmo3.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...s_ids` passed when calling [`Olmo3Model`]         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](modular_olmo3.py_docs.md)

### `hidden_states`

Occurrences: 16

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](modular_olmo3.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_olmo3.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...          "config": self.config,                 "input_embeds": inputs_embeds,                 "attention_mask"...

[View in documentation](modular_olmo3.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](modular_olmo3.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_olmo3.py_docs.md)

### `inputs_embeds`

Occurrences: 10

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](modular_olmo3.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Olmo3Model`]         hidde...

[View in documentation](modular_olmo3.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 11008):          ...

[View in documentation](modular_olmo3.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, d...

[View in documentation](modular_olmo3.py_docs.md)

### `k_norm`

Occurrences: 1

Context: ....q_proj(hidden_states))         key_states = self.k_norm(self.k_proj(hidden_states))         value_states ...

[View in documentation](modular_olmo3.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...added norm on q and k         "layers.*.self_attn.k_proj": "colwise_rep",  # we need to replicate here due...

[View in documentation](modular_olmo3.py_docs.md)

### `key_states`

Occurrences: 8

Context: ...= self.q_norm(self.q_proj(hidden_states))         key_states = self.k_norm(self.k_proj(hidden_states))        ...

[View in documentation](modular_olmo3.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](modular_olmo3.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...fig     ```     """      model_type = "olmo3"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = { ...

[View in documentation](modular_olmo3.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_olmo3.py_docs.md)

### `layer_idx`

Occurrences: 7

Context: ...ion):     def __init__(self, config: Olmo3Config, layer_idx: int):         super().__init__(config, layer_idx...

[View in documentation](modular_olmo3.py_docs.md)

### `layer_type_validation`

Occurrences: 2

Context: ...m ...configuration_utils import PreTrainedConfig, layer_type_validation from ...masking_utils import create_causal_mask, ...

[View in documentation](modular_olmo3.py_docs.md)

### `layer_types`

Occurrences: 9

Context: ...ding window for sliding window attention.         layer_types (`list`, *optional*):             Attention patte...

[View in documentation](modular_olmo3.py_docs.md)

### `mask_kwargs`

Occurrences: 3

Context: ...             # Prepare mask arguments             mask_kwargs = {                 "config": self.config,       ...

[View in documentation](modular_olmo3.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...t PreTrainedConfig, layer_type_validation from ...masking_utils import create_causal_mask, create_sliding_window_...

[View in documentation](modular_olmo3.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 2048):           ...

[View in documentation](modular_olmo3.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...configuration = model.config     ```     """      model_type = "olmo3"     keys_to_ignore_at_inference = ["pas...

[View in documentation](modular_olmo3.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...l_mask, create_sliding_window_causal_mask from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_r...

[View in documentation](modular_olmo3.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...ng_outputs import BaseModelOutputWithPast from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](modular_olmo3.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...onfig_validation, standardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing...

[View in documentation](modular_olmo3.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_olmo3.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_olmo3.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](modular_olmo3.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...added norm on q and k         "layers.*.self_attn.o_proj": "rowwise_rep",  # we need to replicate here due...

[View in documentation](modular_olmo3.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, defaults to 1):             P...

[View in documentation](modular_olmo3.py_docs.md)

### `past_key_values`

Occurrences: 15

Context: ...ype = "olmo3"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.se...

[View in documentation](modular_olmo3.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_olmo3.py_docs.md)

### `position_embeddings`

Occurrences: 5

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_olmo3.py_docs.md)

### `position_ids`

Occurrences: 8

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_olmo3.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ..gemma2.modeling_gemma2 impor...

[View in documentation](modular_olmo3.py_docs.md)

### `q_norm`

Occurrences: 1

Context: ..., -1, self.head_dim)          query_states = self.q_norm(self.q_proj(hidden_states))         key_states = ...

[View in documentation](modular_olmo3.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise_rep",  # we need to replicate here due...

[View in documentation](modular_olmo3.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_norm(self.q_proj(hidden_states))        ...

[View in documentation](modular_olmo3.py_docs.md)

### `rms_norm_eps`

Occurrences: 5

Context: ...ut ratio for the attention probabilities.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](modular_olmo3.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...modeling_utils i...

[View in documentation](modular_olmo3.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](modular_olmo3.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...rms_norm_eps = rms_norm_eps         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](modular_olmo3.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](modular_olmo3.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...config.num_hidden_layers)]         )         self.rotary_emb = Olmo3RotaryEmbedding(config=config)      def fo...

[View in documentation](modular_olmo3.py_docs.md)

### `rowwise_rep`

Occurrences: 1

Context: ... on q and k         "layers.*.self_attn.o_proj": "rowwise_rep",  # we need to replicate here due to the added n...

[View in documentation](modular_olmo3.py_docs.md)

### `self_attn`

Occurrences: 5

Context: ...es"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise_rep",  # we need to replicate h...

[View in documentation](modular_olmo3.py_docs.md)

### `sliding_attention`

Occurrences: 3

Context: ...            self.layer_types = [                 "sliding_attention" if (i + 1) % 4 != 0 else "full_attention" for i ...

[View in documentation](modular_olmo3.py_docs.md)

### `sliding_window`

Occurrences: 8

Context: ...lon used by the rms normalization layers.         sliding_window (`int`, *optional*, defaults to 4096):           ...

[View in documentation](modular_olmo3.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_olmo3.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...279):             End of stream token id.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_olmo3.py_docs.md)

### `torch`

Occurrences: 17

Context: ...port Callable from typing import Optional  import torch import torch.nn as nn  from transformers.utils.ge...

[View in documentation](modular_olmo3.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ... from typing import Optional  import torch import torch.nn as nn  from transformers.utils.generic import Tra...

[View in documentation](modular_olmo3.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ptional  import torch import torch.nn as nn  from transformers.utils.generic import TransformersKwargs  from ......

[View in documentation](modular_olmo3.py_docs.md)

### `transformers.utils.generic`

Occurrences: 1

Context: ...ptional  import torch import torch.nn as nn  from transformers.utils.generic import TransformersKwargs  from ...cache_utils im...

[View in documentation](modular_olmo3.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         use...

[View in documentation](modular_olmo3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense.  from collections.abc import Callable from typing import Optional  import torch import torch.nn as ...

[View in documentation](modular_olmo3.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ....mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "r...

[View in documentation](modular_olmo3.py_docs.md)

### `use_cache`

Occurrences: 6

Context: ...zer for initializing all weight matrices.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_olmo3.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...added norm on q and k         "layers.*.self_attn.v_proj": "colwise_rep",  # we need to replicate here due...

[View in documentation](modular_olmo3.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...= self.k_norm(self.k_proj(hidden_states))         value_states = self.v_proj(hidden_states)          query_state...

[View in documentation](modular_olmo3.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 50304):          ...

[View in documentation](modular_olmo3.py_docs.md)

