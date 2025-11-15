# Keywords: configuration_gemma3.py

**File**: `src/transformers/models/gemma3/configuration_gemma3.py`
**Keywords extracted**: 90

---

## Keyword Index

### `AutoConfig`

Occurrences: 1

Context: ... the text backbone.         vision_config (`Union[AutoConfig, dict]`,  *optional*):             Custom vision ...

[View in documentation](configuration_gemma3.py_docs.md)

### `Gemma3Config`

Occurrences: 4

Context: ...   )         rope_config_validation(self)   class Gemma3Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_gemma3.py_docs.md)

### `Gemma3ForConditionalGeneration`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`Gemma3ForConditionalGeneration`]. It is used to instantiate an     Gemma3ForCond...

[View in documentation](configuration_gemma3.py_docs.md)

### `Gemma3TextConfig`

Occurrences: 13

Context: ...g   logger = logging.get_logger(__name__)   class Gemma3TextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_gemma3.py_docs.md)

### `Gemma3TextModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`Gemma3TextModel`]. It is used to instantiate an Gemma3Text     mo...

[View in documentation](configuration_gemma3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2025 Google Inc. HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](configuration_gemma3.py_docs.md)

### `PaliGemma`

Occurrences: 1

Context: ...will yield a similar configuration to that of the PaliGemma-2B.      e.g. [google/gemma-3-4b](https://hugging...

[View in documentation](configuration_gemma3.py_docs.md)

### `PreTrainedConfig`

Occurrences: 7

Context: ...tional, Union  from ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_util...

[View in documentation](configuration_gemma3.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...ype_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_gemma3.py_docs.md)

### `SiglipVisionConfig`

Occurrences: 8

Context: ...from ...utils import logging from ..siglip import SiglipVisionConfig   logger = logging.get_logger(__name__)   class G...

[View in documentation](configuration_gemma3.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_gemma3.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...         Whether to tie weight embeddings         attention_bias (`bool`, defaults to `False`, *optional*, default...

[View in documentation](configuration_gemma3.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_gemma3.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_gemma3.py_docs.md)

### `attn_logit_softcapping`

Occurrences: 4

Context: ... applying tanh softcapping on the logits.         attn_logit_softcapping (`float`, *optional*):             Scaling factor...

[View in documentation](configuration_gemma3.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ....config     ```"""      model_type = "gemma3"     attribute_map = {         "image_token_id": "image_token_index"...

[View in documentation](configuration_gemma3.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_gemma3.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](configuration_gemma3.py_docs.md)

### `boi_token_id`

Occurrences: 1

Context: ...  "image_token_id": "image_token_index",         "boi_token_id": "boi_token_index",         "eoi_token_id": "eoi...

[View in documentation](configuration_gemma3.py_docs.md)

### `boi_token_index`

Occurrences: 5

Context: ...The number of tokens per image embedding.         boi_token_index (`int`, *optional*, defaults to 255999):         ...

[View in documentation](configuration_gemma3.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...o 1):             End of stream token id.         bos_token_id (`int`, *optional*, defaults to 2):             B...

[View in documentation](configuration_gemma3.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... from typing import Any, Optional, Union  from ...configuration_utils import PreTrainedConfig, layer_type_validation fr...

[View in documentation](configuration_gemma3.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ....*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {    ...

[View in documentation](configuration_gemma3.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_gemma3.py_docs.md)

### `eoi_token_id`

Occurrences: 1

Context: ...      "boi_token_id": "boi_token_index",         "eoi_token_id": "eoi_token_index",     }     sub_configs = {   ...

[View in documentation](configuration_gemma3.py_docs.md)

### `eoi_token_index`

Occurrences: 5

Context: ...age token index to wrap the image prompt.         eoi_token_index (`int`, *optional*, defaults to 256000):         ...

[View in documentation](configuration_gemma3.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...ults to 0):             Padding token id.         eos_token_id (`int`, *optional*, defaults to 1):             E...

[View in documentation](configuration_gemma3.py_docs.md)

### `final_logit_softcapping`

Occurrences: 4

Context: ...        Attention pattern for each layer.         final_logit_softcapping (`float`, *optional*):             Scaling factor...

[View in documentation](configuration_gemma3.py_docs.md)

### `full_attention`

Occurrences: 5

Context: ... {"sliding_attention": {"rope_type": "default"}, "full_attention": rope_scaling}             elif "full_attention"...

[View in documentation](configuration_gemma3.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...lf_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "col...

[View in documentation](configuration_gemma3.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 4

Context: ...n (`str` or `function`, *optional*, defaults to `"gelu_pytorch_tanh"`):             The non-linear activation functio...

[View in documentation](configuration_gemma3.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...glip import SiglipVisionConfig   logger = logging.get_logger(__name__)   class Gemma3TextConfig(PreTrainedConf...

[View in documentation](configuration_gemma3.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         head_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_gemma3.py_docs.md)

### `hidden_activation`

Occurrences: 4

Context: ...            The attention head dimension.         hidden_activation (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_gemma3.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...` passed when calling [`Gemma3TextModel`]         hidden_size (`int`, *optional*, defaults to 2304):           ...

[View in documentation](configuration_gemma3.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_gemma3.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ...el_type = "gemma3"     attribute_map = {         "image_token_id": "image_token_index",         "boi_token_id": "b...

[View in documentation](configuration_gemma3.py_docs.md)

### `image_token_index`

Occurrences: 5

Context: ...age token index to wrap the image prompt.         image_token_index (`int`, *optional*, defaults to 262144):         ...

[View in documentation](configuration_gemma3.py_docs.md)

### `initializer_range`

Occurrences: 8

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_gemma3.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](configuration_gemma3.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_gemma3.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Gemma3TextModel`]         ...

[View in documentation](configuration_gemma3.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 9216):           ...

[View in documentation](configuration_gemma3.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, d...

[View in documentation](configuration_gemma3.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](configuration_gemma3.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 4):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_gemma3.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...  ```     """      model_type = "gemma3_text"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = { ...

[View in documentation](configuration_gemma3.py_docs.md)

### `layer_type_validation`

Occurrences: 2

Context: ...m ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_gemma3.py_docs.md)

### `layer_types`

Occurrences: 7

Context: .... This is the size of the sliding window.         layer_types (`list`, *optional*):             Attention patte...

[View in documentation](configuration_gemma3.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging from ..siglip import SiglipVisionConfig   logger ...

[View in documentation](configuration_gemma3.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion of the `"gelu"` activation function.         max_position_embeddings (`int`, *optional*, defaults to 131072):         ...

[View in documentation](configuration_gemma3.py_docs.md)

### `mm_tokens_per_image`

Occurrences: 4

Context: ...            Custom vision config or dict.         mm_tokens_per_image (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_gemma3.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...configuration = model.config     ```     """      model_type = "gemma3_text"     keys_to_ignore_at_inference =...

[View in documentation](configuration_gemma3.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...t PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_gemma3.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_gemma3.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 26):             ...

[View in documentation](configuration_gemma3.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_gemma3.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "c...

[View in documentation](configuration_gemma3.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, defaults to 0):             P...

[View in documentation](configuration_gemma3.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ..."gemma3_text"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.se...

[View in documentation](configuration_gemma3.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](configuration_gemma3.py_docs.md)

### `query_pre_attn_scalar`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         query_pre_attn_scalar (`float`, *optional*, defaults to 256):          ...

[View in documentation](configuration_gemma3.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_gemma3.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_gemma3.py_docs.md)

### `rope_local_base_freq`

Occurrences: 3

Context: ... getattr(self, "rope_theta", 1_000_000.0)         rope_local_base_freq = getattr(self, "rope_local_base_freq", 10000.0) ...

[View in documentation](configuration_gemma3.py_docs.md)

### `rope_parameters`

Occurrences: 10

Context: ...tanh softcapping on the attention scores.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_gemma3.py_docs.md)

### `rope_scaling`

Occurrences: 6

Context: ....layer_types = layer_types          # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_gemma3.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_gemma3.py_docs.md)

### `rope_type`

Occurrences: 1

Context: ...        rope_parameters = {"sliding_attention": {"rope_type": "default"}, "full_attention": rope_scaling}    ...

[View in documentation](configuration_gemma3.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...es"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](configuration_gemma3.py_docs.md)

### `sliding_attention`

Occurrences: 3

Context: ...ters is None:                 rope_parameters = {"sliding_attention": {"rope_type": "default"}, "full_attention": rop...

[View in documentation](configuration_gemma3.py_docs.md)

### `sliding_window`

Occurrences: 6

Context: ...aling factor used on the attention scores         sliding_window (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_gemma3.py_docs.md)

### `sliding_window_pattern`

Occurrences: 1

Context: ...       self._sliding_window_pattern = kwargs.get("sliding_window_pattern", 6)          if self.layer_types is None:       ...

[View in documentation](configuration_gemma3.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging from ..siglip import...

[View in documentation](configuration_gemma3.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...     "eoi_token_id": "eoi_token_index",     }     sub_configs = {         "text_config": Gemma3TextConfig,     ...

[View in documentation](configuration_gemma3.py_docs.md)

### `text_config`

Occurrences: 13

Context: ...Config`] for more information.      Args:         text_config (`Union[Gemma3TextConfig, dict]`, *optional*):   ...

[View in documentation](configuration_gemma3.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...            Beginning of stream token id.         tie_word_embeddings (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_gemma3.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...   This file was automatically generated from src/transformers/models/gemma3/modular_gemma3.py. #               ...

[View in documentation](configuration_gemma3.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_gemma3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Any, Optional, Union  from ...configuratio...

[View in documentation](configuration_gemma3.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ....mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "r...

[View in documentation](configuration_gemma3.py_docs.md)

### `use_bidirectional_attention`

Occurrences: 5

Context: ...   with longer `max_position_embeddings`.         use_bidirectional_attention (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_gemma3.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_gemma3.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](configuration_gemma3.py_docs.md)

### `vision_config`

Occurrences: 13

Context: ...  The config object of the text backbone.         vision_config (`Union[AutoConfig, dict]`,  *optional*):        ...

[View in documentation](configuration_gemma3.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 262208):         ...

[View in documentation](configuration_gemma3.py_docs.md)

