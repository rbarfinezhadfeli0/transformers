# Keywords: configuration_bitnet.py

**File**: `src/transformers/models/bitnet/configuration_bitnet.py`
**Keywords extracted**: 46

---

## Keyword Index

### `BitNet`

Occurrences: 7

Context: ...# coding=utf-8 # Copyright 2025 The BitNet Team and The HuggingFace Inc. team. All rights re...

[View in documentation](configuration_bitnet.py_docs.md)

### `BitNetConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class BitNetConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_bitnet.py_docs.md)

### `BitNetModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`BitNetModel`]. It is used to instantiate an BitNet     model ...

[View in documentation](configuration_bitnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ng=utf-8 # Copyright 2025 The BitNet Team and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_bitnet.py_docs.md)

### `Optional`

Occurrences: 19

Context: ...BitNet model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_bitnet.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_bitnet.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_bitnet.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...gnore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_bitnet.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...         Whether to tie weight embeddings         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_bitnet.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_bitnet.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...optional*):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 128000):         ...

[View in documentation](configuration_bitnet.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_bitnet.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 128001):         ...

[View in documentation](configuration_bitnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class BitNetConfig(PreTrainedConfig):...

[View in documentation](configuration_bitnet.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         hidden_act (`str` or `function`, *optional*, defaults to `"r...

[View in documentation](configuration_bitnet.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ..._ids` passed when calling [`BitNetModel`]         hidden_size (`int`, *optional*, defaults to 2560):           ...

[View in documentation](configuration_bitnet.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_bitnet.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`BitNetModel`]         hidd...

[View in documentation](configuration_bitnet.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 6912):           ...

[View in documentation](configuration_bitnet.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*): ...

[View in documentation](configuration_bitnet.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 5):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_bitnet.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ....config     ```"""      model_type = "bitnet"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_bitnet.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class B...

[View in documentation](configuration_bitnet.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_bitnet.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "bitnet"     keys_to_ignore_at_inference = ["pa...

[View in documentation](configuration_bitnet.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_bitnet.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 20):             ...

[View in documentation](configuration_bitnet.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 30):             ...

[View in documentation](configuration_bitnet.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*, defaults to 5):             T...

[View in documentation](configuration_bitnet.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*):             Padding token id...

[View in documentation](configuration_bitnet.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...pe = "bitnet"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_...

[View in documentation](configuration_bitnet.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_bitnet.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_bitnet.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...ut ratio for the attention probabilities.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_bitnet.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...dropout = attention_dropout         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_bitnet.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_bitnet.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_bitnet.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...001):             End of stream token id.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_bitnet.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...position_embeddings`.      ```python     >>> from transformers import BitNetModel, BitNetConfig      >>> # Initi...

[View in documentation](configuration_bitnet.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_bitnet.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and """BitNet model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_bitnet.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_bitnet.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 128256):         ...

[View in documentation](configuration_bitnet.py_docs.md)

