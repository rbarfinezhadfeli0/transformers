# Keywords: configuration_nemotron.py

**File**: `src/transformers/models/nemotron/configuration_nemotron.py`
**Keywords extracted**: 50

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 HuggingFace Inc. team. All rights reserved. # Copyright (c) 2...

[View in documentation](configuration_nemotron.py_docs.md)

### `NemotronConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class NemotronConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_nemotron.py_docs.md)

### `NemotronModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`NemotronModel`]. It is used to instantiate an Nemotron     mode...

[View in documentation](configuration_nemotron.py_docs.md)

### `Optional`

Occurrences: 22

Context: ...motron model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_nemotron.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_nemotron.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_nemotron.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...gnore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_nemotron.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...nd keys which will have rotary embedding.         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_nemotron.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_nemotron.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...optional*):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 2):             B...

[View in documentation](configuration_nemotron.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_nemotron.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...             Whether to use a bias in up_proj and down_proj layers in the MLP layers.      ```python     >>> ...

[View in documentation](configuration_nemotron.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 3):             E...

[View in documentation](configuration_nemotron.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class NemotronConfig(PreTrainedConfig...

[View in documentation](configuration_nemotron.py_docs.md)

### `head_dim`

Occurrences: 5

Context: ...tention layer in the Transformer decoder.         head_dim (`int`, *optional*):             Projection weigh...

[View in documentation](configuration_nemotron.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         hidden_act (`str` or `function`, *optional*, defaults to `"r...

[View in documentation](configuration_nemotron.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...ds` passed when calling [`NemotronModel`]         hidden_size (`int`, *optional*, defaults to 6144):           ...

[View in documentation](configuration_nemotron.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.0134):       ...

[View in documentation](configuration_nemotron.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`NemotronModel`]         hi...

[View in documentation](configuration_nemotron.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 24576):          ...

[View in documentation](configuration_nemotron.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*): ...

[View in documentation](configuration_nemotron.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_nemotron.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...onfig     ```"""      model_type = "nemotron"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_nemotron.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class N...

[View in documentation](configuration_nemotron.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_nemotron.py_docs.md)

### `mlp_bias`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         mlp_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_nemotron.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "nemotron"     keys_to_ignore_at_inference = ["...

[View in documentation](configuration_nemotron.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_nemotron.py_docs.md)

### `norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_nemotron.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 48):             ...

[View in documentation](configuration_nemotron.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_nemotron.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...idden_size // num_attention_heads if None         num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](configuration_nemotron.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*):             Padding token id...

[View in documentation](configuration_nemotron.py_docs.md)

### `partial_rotary_factor`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         partial_rotary_factor (`float`, *optional*, defaults to 0.5): Percentag...

[View in documentation](configuration_nemotron.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ... = "nemotron"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_...

[View in documentation](configuration_nemotron.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_nemotron.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_nemotron.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...   self.mlp_bias = mlp_bias         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_nemotron.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_nemotron.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_nemotron.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...o 3):             End of stream token id.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_nemotron.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...rs in the MLP layers.      ```python     >>> from transformers import NemotronModel, NemotronConfig      >>> # I...

[View in documentation](configuration_nemotron.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ....0134):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         nor...

[View in documentation](configuration_nemotron.py_docs.md)

### `typing`

Occurrences: 1

Context: ...License. """Nemotron model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_nemotron.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ...to `False`):             Whether to use a bias in up_proj and down_proj layers in the MLP layers.      ```p...

[View in documentation](configuration_nemotron.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...epsilon used by the normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_nemotron.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 256000):         ...

[View in documentation](configuration_nemotron.py_docs.md)

