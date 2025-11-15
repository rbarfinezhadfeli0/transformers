# Keywords: configuration_persimmon.py

**File**: `src/transformers/models/persimmon/configuration_persimmon.py`
**Keywords extracted**: 45

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 Adept AI and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_persimmon.py_docs.md)

### `Optional`

Occurrences: 20

Context: ...simmon model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_persimmon.py_docs.md)

### `PersimmonConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class PersimmonConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_persimmon.py_docs.md)

### `PersimmonModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`PersimmonModel`]. It is used to instantiate an     Persimmon mod...

[View in documentation](configuration_persimmon.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_persimmon.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_persimmon.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...gnore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_persimmon.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...er applying the MLP to the hidden states.         attention_dropout (`float`, *optional*, default to 0.0):           ...

[View in documentation](configuration_persimmon.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...      pad_token_id: Optional[int] = None,         bos_token_id: Optional[int] = 1,         eos_token_id: Optiona...

[View in documentation](configuration_persimmon.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_persimmon.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...         bos_token_id: Optional[int] = 1,         eos_token_id: Optional[int] = 2,         **kwargs,     ):     ...

[View in documentation](configuration_persimmon.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class PersimmonConfig(PreTrainedConfi...

[View in documentation](configuration_persimmon.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"r...

[View in documentation](configuration_persimmon.py_docs.md)

### `hidden_dropout`

Occurrences: 4

Context: ...d Keys after projecting the hidden states         hidden_dropout (`float`, *optional*, default to 0.0):           ...

[View in documentation](configuration_persimmon.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...s` passed when calling [`PersimmonModel`]         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_persimmon.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_persimmon.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`PersimmonModel`]         h...

[View in documentation](configuration_persimmon.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 16384):          ...

[View in documentation](configuration_persimmon.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         tie_word_embeddings(`bool`, *optio...

[View in documentation](configuration_persimmon.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...ig()     ```"""      model_type = "persimmon"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_persimmon.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-5):         ...

[View in documentation](configuration_persimmon.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class P...

[View in documentation](configuration_persimmon.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 16384):          ...

[View in documentation](configuration_persimmon.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...configuration = PersimmonConfig()     ```"""      model_type = "persimmon"     keys_to_ignore_at_inference = [...

[View in documentation](configuration_persimmon.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_persimmon.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_persimmon.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 36):             ...

[View in documentation](configuration_persimmon.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...ial_rotary_factor: Optional[float] = 0.5,         pad_token_id: Optional[int] = None,         bos_token_id: Opti...

[View in documentation](configuration_persimmon.py_docs.md)

### `partial_rotary_factor`

Occurrences: 4

Context: ...tio after computing the attention scores.         partial_rotary_factor (`float`, *optional*, default to 0.5):           ...

[View in documentation](configuration_persimmon.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...= "persimmon"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_...

[View in documentation](configuration_persimmon.py_docs.md)

### `qk_layernorm`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         qk_layernorm (`bool`, *optional*, default to `True`):         ...

[View in documentation](configuration_persimmon.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_persimmon.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_persimmon.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...tor = partial_rotary_factor         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_persimmon.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_persimmon.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_persimmon.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         tie_word_embeddings(`bool`, *optional*, defaults to `False`):        ...

[View in documentation](configuration_persimmon.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ng.          Example:      ```python     >>> from transformers import PersimmonModel, PersimmonConfig      >>> #...

[View in documentation](configuration_persimmon.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_persimmon.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. """Persimmon model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_persimmon.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_persimmon.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 262144):         ...

[View in documentation](configuration_persimmon.py_docs.md)

