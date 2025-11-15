# Keywords: configuration_stablelm.py

**File**: `src/transformers/models/stablelm/configuration_stablelm.py`
**Keywords extracted**: 48

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...oding=utf-8 # Copyright 2024 Stability AI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_stablelm.py_docs.md)

### `Optional`

Occurrences: 22

Context: ...ableLM model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_stablelm.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_stablelm.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_stablelm.py_docs.md)

### `StableLmConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class StableLmConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_stablelm.py_docs.md)

### `StableLmModel`

Occurrences: 3

Context: ...guration class to store the configuration of a [`~StableLmModel`].     It is used to instantiate an StableLM mode...

[View in documentation](configuration_stablelm.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...gnore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_stablelm.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...er applying the MLP to the hidden states.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_stablelm.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...nd keys which will have rotary embedding.         bos_token_id (int, *optional*, defaults to 0):             The...

[View in documentation](configuration_stablelm.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_stablelm.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ... id of the `BOS` token in the vocabulary.         eos_token_id (int, *optional*, defaults to 0):             The...

[View in documentation](configuration_stablelm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class StableLmConfig(PreTrainedConfig...

[View in documentation](configuration_stablelm.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_stablelm.py_docs.md)

### `hidden_dropout`

Occurrences: 4

Context: ...ning             speedup at large scales.         hidden_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_stablelm.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         hidden_size (`int`, *optional*, defaults to 2560):           ...

[View in documentation](configuration_stablelm.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_stablelm.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that             can be represented by the `inputs_ids` passed when calling [`StableLmModel`].         i...

[View in documentation](configuration_stablelm.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...s` passed when calling [`StableLmModel`].         intermediate_size (`int`, *optional*, defaults to 6912):           ...

[View in documentation](configuration_stablelm.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...not used by all models). Only relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *opti...

[View in documentation](configuration_stablelm.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...efaults to 32):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_stablelm.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...fig()     ```"""      model_type = "stablelm"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_stablelm.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...alizing              all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_stablelm.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class S...

[View in documentation](configuration_stablelm.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...activation function (function or string).         max_position_embeddings (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_stablelm.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... configuration = StableLmConfig()     ```"""      model_type = "stablelm"     keys_to_ignore_at_inference = ["...

[View in documentation](configuration_stablelm.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_stablelm.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_stablelm.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...hidden layers in the Transformer decoder.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_stablelm.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...tention layer in the Transformer encoder.         num_key_value_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_stablelm.py_docs.md)

### `partial_rotary_factor`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         partial_rotary_factor (`float`, *optional*, defaults to 0.25):         ...

[View in documentation](configuration_stablelm.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ... = "stablelm"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_...

[View in documentation](configuration_stablelm.py_docs.md)

### `qk_layernorm`

Occurrences: 4

Context: ...the model should use bias for qkv layers.         qk_layernorm (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_stablelm.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_stablelm.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...nd output word embeddings should be tied.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_stablelm.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...tor = partial_rotary_factor         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_stablelm.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_stablelm.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_stablelm.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...nly relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_stablelm.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...bulary.      Example:      ```python     >>> from transformers import StableLmModel, StableLmConfig      >>> # I...

[View in documentation](configuration_stablelm.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing              all weight matrices...

[View in documentation](configuration_stablelm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...License. """StableLM model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_stablelm.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...epsilon used by the normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_stablelm.py_docs.md)

### `use_parallel_residual`

Occurrences: 4

Context: ... Keys after projecting the hidden states.         use_parallel_residual (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_stablelm.py_docs.md)

### `use_qkv_bias`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         use_qkv_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_stablelm.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...g`]     for more information.       Args:         vocab_size (`int`, *optional*, defaults to 50304):          ...

[View in documentation](configuration_stablelm.py_docs.md)

