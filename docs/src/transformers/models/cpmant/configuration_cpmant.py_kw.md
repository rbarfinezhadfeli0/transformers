# Keywords: configuration_cpmant.py

**File**: `src/transformers/models/cpmant/configuration_cpmant.py`
**Keywords extracted**: 27

---

## Keyword Index

### `CpmAntConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class CpmAntConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_cpmant.py_docs.md)

### `CpmAntModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`CpmAntModel`]. It is used to instantiate an     CPMAnt model ...

[View in documentation](configuration_cpmant.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...g=utf-8 # Copyright 2022 The OpenBMB Team and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_cpmant.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_cpmant.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ig     ```"""      model_type = "cpmant"      def __init__(         self,         vocab_size: int = 30720,  ...

[View in documentation](configuration_cpmant.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...icense. """CPMAnt model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_cpmant.py_docs.md)

### `dim_ff`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         dim_ff (`int`, *optional*, defaults to 10240):          ...

[View in documentation](configuration_cpmant.py_docs.md)

### `dim_head`

Occurrences: 4

Context: ...tention heads in the Transformer encoder.         dim_head (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_cpmant.py_docs.md)

### `dropout_p`

Occurrences: 4

Context: ...ber of layers of the Transformer encoder.         dropout_p (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_cpmant.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class CpmAntConfig(PreTrainedConfig):...

[View in documentation](configuration_cpmant.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...put` passed when calling [`CpmAntModel`].         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_cpmant.py_docs.md)

### `init_std`

Occurrences: 5

Context: ...n used by the layer normalization layers.         init_std (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_cpmant.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class C...

[View in documentation](configuration_cpmant.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "cpmant"      def __init__(         self,      ...

[View in documentation](configuration_cpmant.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...         Dimension of the encoder layers.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_cpmant.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         num_hidden_layers (`int`, *optional*, defaults to 48):             ...

[View in documentation](configuration_cpmant.py_docs.md)

### `position_bias`

Occurrences: 1

Context: ...nal*, defaults to 512):             The number of position_bias buckets.         position_bias_max_distance (`int...

[View in documentation](configuration_cpmant.py_docs.md)

### `position_bias_max_distance`

Occurrences: 4

Context: ...     The number of position_bias buckets.         position_bias_max_distance (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_cpmant.py_docs.md)

### `position_bias_num_buckets`

Occurrences: 4

Context: ...nected layers in the embeddings, encoder.         position_bias_num_buckets (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_cpmant.py_docs.md)

### `prompt_length`

Occurrences: 4

Context: ...s to 32):             The type of prompt.         prompt_length (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_cpmant.py_docs.md)

### `prompt_types`

Occurrences: 4

Context: ...nitialize parameters with std = init_std.         prompt_types (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_cpmant.py_docs.md)

### `segment_types`

Occurrences: 4

Context: ...to 32):             The length of prompt.         segment_types (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_cpmant.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... cache.      Example:      ```python     >>> from transformers import CpmAntModel, CpmAntConfig      >>> # Initi...

[View in documentation](configuration_cpmant.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ... to 32):             The type of segment.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_cpmant.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 30720):          ...

[View in documentation](configuration_cpmant.py_docs.md)

