# Keywords: configuration_phi3.py

**File**: `src/transformers/models/phi3/configuration_phi3.py`
**Keywords extracted**: 74

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Microsoft and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_phi3.py_docs.md)

### `Optional`

Occurrences: 23

Context: ..."Phi-3 model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_phi3.py_docs.md)

### `Phi3Config`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class Phi3Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_phi3.py_docs.md)

### `Phi3Model`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`Phi3Model`]. It is used to instantiate a Phi-3     model ac...

[View in documentation](configuration_phi3.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_phi3.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_phi3.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...ce(self.rope_parameters, dict):             raise ValueError(f"`rope_parameters` must be a dictionary but got ...

[View in documentation](configuration_phi3.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_phi3.py_docs.md)

### `_rope_parameters_adjustment`

Occurrences: 2

Context: ...        rope_config_validation(self)         self._rope_parameters_adjustment()         self._rope_parameters_validation()     ...

[View in documentation](configuration_phi3.py_docs.md)

### `_rope_parameters_validation`

Occurrences: 2

Context: ...  self._rope_parameters_adjustment()         self._rope_parameters_validation()         self.sliding_window = sliding_window   ...

[View in documentation](configuration_phi3.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...    The dropout ratio for the embeddings.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_phi3.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_phi3.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...icate here due to the `chunk` operation     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_phi3.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.self_attn.qkv_proj": "colwi...

[View in documentation](configuration_phi3.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...y embedding. Must be between 0.0 and 1.0.         bos_token_id (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_phi3.py_docs.md)

### `colwise_rep`

Occurrences: 2

Context: ..._plan = {         "layers.*.self_attn.qkv_proj": "colwise_rep",  # we need to replicate here due to the slicing...

[View in documentation](configuration_phi3.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_phi3.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...ue to the `chunk` operation         "layers.*.mlp.down_proj": "rowwise_rep",  # we need to replicate here due...

[View in documentation](configuration_phi3.py_docs.md)

### `embd_pdrop`

Occurrences: 4

Context: ...     Dropout probability for mlp outputs.         embd_pdrop (`int`, *optional*, defaults to 0.0):            ...

[View in documentation](configuration_phi3.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...eration     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_phi3.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ... id of the "beginning-of-sequence" token.         eos_token_id (`int`, *optional*, defaults to 32000):          ...

[View in documentation](configuration_phi3.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ... configuration     >>> configuration = Phi3Config.from_pretrained("microsoft/Phi-3-mini-4k-instruct")      >>> # In...

[View in documentation](configuration_phi3.py_docs.md)

### `gate_up_proj`

Occurrences: 1

Context: ...e due to the slicing of qkv         "layers.*.mlp.gate_up_proj": "colwise_rep",  # we need to replicate here due...

[View in documentation](configuration_phi3.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class Phi3Config(PreTrainedConfig):  ...

[View in documentation](configuration_phi3.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...tio after computing the attention scores.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_phi3.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...s_ids` passed when calling [`Phi3Model`].         hidden_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_phi3.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_phi3.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... RoPE embeddings when using long scaling.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_phi3.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](configuration_phi3.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_phi3.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Phi3Model`].         hidde...

[View in documentation](configuration_phi3.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 8192):           ...

[View in documentation](configuration_phi3.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`. Whether to tie weight embeddings or not.  ...

[View in documentation](configuration_phi3.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_phi3.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...el.config     ```"""      model_type = "phi3"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = { ...

[View in documentation](configuration_phi3.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class P...

[View in documentation](configuration_phi3.py_docs.md)

### `long_factor`

Occurrences: 3

Context: ...arameters_long_factor = self.rope_parameters.get("long_factor", None)         rotary_ndims = int(self.hidden_si...

[View in documentation](configuration_phi3.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_phi3.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "phi3"     keys_to_ignore_at_inference = ["past...

[View in documentation](configuration_phi3.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_phi3.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_phi3.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_phi3.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](configuration_phi3.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...to the slicing of qkv         "layers.*.self_attn.o_proj": "rowwise_rep",  # we need to replicate here due...

[View in documentation](configuration_phi3.py_docs.md)

### `original_max_position_embeddings`

Occurrences: 4

Context: ... that this model might ever be used with.         original_max_position_embeddings (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_phi3.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...   The id of the "end-of-sequence" token.         pad_token_id (`int`, *optional*, defaults to 32000):          ...

[View in documentation](configuration_phi3.py_docs.md)

### `partial_rotary_factor`

Occurrences: 5

Context: ...   with longer `max_position_embeddings`.         partial_rotary_factor (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_phi3.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...type = "phi3"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.se...

[View in documentation](configuration_phi3.py_docs.md)

### `qkv_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.qkv_proj": "colwise_rep",  # we need to replicate here due...

[View in documentation](configuration_phi3.py_docs.md)

### `resid_pdrop`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         resid_pdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_phi3.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_phi3.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_phi3.py_docs.md)

### `rope_parameters`

Occurrences: 20

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_phi3.py_docs.md)

### `rope_parameters_long_factor`

Occurrences: 7

Context: ...rope_parameters.get("short_factor", None)         rope_parameters_long_factor = self.rope_parameters.get("long_factor", None)  ...

[View in documentation](configuration_phi3.py_docs.md)

### `rope_parameters_short_factor`

Occurrences: 7

Context: ...lf.rope_parameters.get("rope_type", None)         rope_parameters_short_factor = self.rope_parameters.get("short_factor", None) ...

[View in documentation](configuration_phi3.py_docs.md)

### `rope_parameters_type`

Occurrences: 6

Context: ...n for backward compatibility.         """         rope_parameters_type = self.rope_parameters.get("rope_type", None)    ...

[View in documentation](configuration_phi3.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...tor = partial_rotary_factor         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_phi3.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_phi3.py_docs.md)

### `rope_type`

Occurrences: 3

Context: ... rope_parameters_type = self.rope_parameters.get("rope_type", None)          # For backward compatibility if ...

[View in documentation](configuration_phi3.py_docs.md)

### `rotary_ndims`

Occurrences: 5

Context: ....rope_parameters.get("long_factor", None)         rotary_ndims = int(self.hidden_size // self.num_attention_head...

[View in documentation](configuration_phi3.py_docs.md)

### `rowwise_rep`

Occurrences: 2

Context: ...cing of qkv         "layers.*.self_attn.o_proj": "rowwise_rep",  # we need to replicate here due to the slicing...

[View in documentation](configuration_phi3.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...es"]     base_model_tp_plan = {         "layers.*.self_attn.qkv_proj": "colwise_rep",  # we need to replicate...

[View in documentation](configuration_phi3.py_docs.md)

### `short_factor`

Occurrences: 3

Context: ...rameters_short_factor = self.rope_parameters.get("short_factor", None)         rope_parameters_long_factor = sel...

[View in documentation](configuration_phi3.py_docs.md)

### `sliding_window`

Occurrences: 4

Context: ...             The id of the padding token.         sliding_window (`int`, *optional*):             Sliding window a...

[View in documentation](configuration_phi3.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_phi3.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ... Whether to tie weight embeddings or not.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_phi3.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...pplied.      Example:      ```python     >>> from transformers import Phi3Model, Phi3Config      >>> # Initializ...

[View in documentation](configuration_phi3.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_phi3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...e License.  """Phi-3 model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_phi3.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...  The epsilon value used for the RMSNorm.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_phi3.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 32064):          ...

[View in documentation](configuration_phi3.py_docs.md)

