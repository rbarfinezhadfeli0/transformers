# Keywords: configuration_phi.py

**File**: `src/transformers/models/phi/configuration_phi.py`
**Keywords extracted**: 62

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 Microsoft and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_phi.py_docs.md)

### `Optional`

Occurrences: 21

Context: ..."""Phi model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_phi.py_docs.md)

### `PhiConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class PhiConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_phi.py_docs.md)

### `PhiModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`PhiModel`]. It is used to instantiate an Phi     model acc...

[View in documentation](configuration_phi.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_phi.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_phi.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_phi.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...    The dropout ratio for the embeddings.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_phi.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "final_layernorm":...

[View in documentation](configuration_phi.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...         "layers.*.mlp.fc2": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_phi.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](configuration_phi.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ... Keys after projecting the hidden states.         bos_token_id (`int`, *optional*, defaults to 1):             D...

[View in documentation](configuration_phi.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_phi.py_docs.md)

### `embd_pdrop`

Occurrences: 4

Context: ...     Dropout probability for mlp outputs.         embd_pdrop (`int`, *optional*, defaults to 0.0):            ...

[View in documentation](configuration_phi.py_docs.md)

### `embed_dropout`

Occurrences: 1

Context: ...ns": (["input_ids"], ["inputs_embeds"]),         "embed_dropout": (["inputs_embeds"], ["inputs_embeds"]),        ...

[View in documentation](configuration_phi.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "em...

[View in documentation](configuration_phi.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ... Denotes beginning of sequences token id.         eos_token_id (`int`, *optional*, defaults to 2):             D...

[View in documentation](configuration_phi.py_docs.md)

### `final_layernorm`

Occurrences: 1

Context: ..., "attention_mask"], ["hidden_states"]),         "final_layernorm": (["hidden_states"], ["hidden_states"]),     }  ...

[View in documentation](configuration_phi.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...e configuration     >>> configuration = PhiConfig.from_pretrained("microsoft/phi-1")      >>> # Initializing a mode...

[View in documentation](configuration_phi.py_docs.md)

### `gelu_new`

Occurrences: 2

Context: ...t (`str` or `function`, *optional*, defaults to `"gelu_new"`):             The non-linear activation functio...

[View in documentation](configuration_phi.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class PhiConfig(PreTrainedConfig):   ...

[View in documentation](configuration_phi.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...tio after computing the attention scores.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_phi.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...ts_ids` passed when calling [`PhiModel`].         hidden_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_phi.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...mbeds"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_phi.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...5 supports up to 2048             tokens.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_phi.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "embed_dropout": (...

[View in documentation](configuration_phi.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "embed_dropout": (["inputs_embeds"], ...

[View in documentation](configuration_phi.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`PhiModel`].         hidden...

[View in documentation](configuration_phi.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 8192):           ...

[View in documentation](configuration_phi.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`. Whether to tie weight embeddings or not.  ...

[View in documentation](configuration_phi.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](configuration_phi.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_phi.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...del.config     ```"""      model_type = "phi"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = { ...

[View in documentation](configuration_phi.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_phi.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class P...

[View in documentation](configuration_phi.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_phi.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "phi"     keys_to_ignore_at_inference = ["past_...

[View in documentation](configuration_phi.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_phi.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_phi.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_phi.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](configuration_phi.py_docs.md)

### `partial_rotary_factor`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         partial_rotary_factor (`float`, *optional*, defaults to 0.5):          ...

[View in documentation](configuration_phi.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ..._type = "phi"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.se...

[View in documentation](configuration_phi.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](configuration_phi.py_docs.md)

### `qk_layernorm`

Occurrences: 4

Context: ...nd keys which will have rotary embedding.         qk_layernorm (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_phi.py_docs.md)

### `resid_pdrop`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         resid_pdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_phi.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_phi.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_phi.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...qk_layernorm = qk_layernorm         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_phi.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_phi.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...es"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](configuration_phi.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_phi.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ... Whether to tie weight embeddings or not.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_phi.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ken id.      Example:      ```python     >>> from transformers import PhiModel, PhiConfig      >>> # Initializin...

[View in documentation](configuration_phi.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_phi.py_docs.md)

### `typing`

Occurrences: 1

Context: ...the License.  """Phi model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_phi.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_phi.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.dense": ...

[View in documentation](configuration_phi.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 51200):          ...

[View in documentation](configuration_phi.py_docs.md)

