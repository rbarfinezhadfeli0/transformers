# Keywords: configuration_timesfm.py

**File**: `src/transformers/models/timesfm/configuration_timesfm.py`
**Keywords extracted**: 31

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Google LLC and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](configuration_timesfm.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_timesfm.py_docs.md)

### `TimesFmConfig`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class TimesFmConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_timesfm.py_docs.md)

### `TimesFmModelForPrediction`

Occurrences: 1

Context: ...iguration class to store the configuration of a [`TimesFmModelForPrediction`] or a [`TFTimesFmModel`]. It is used to     inst...

[View in documentation](configuration_timesfm.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ence = []     is_encoder_decoder = False      def __init__(         self,         patch_length: int = 32,   ...

[View in documentation](configuration_timesfm.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...   The value used to pad the predictions.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_timesfm.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...cense. """TimesFM model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_timesfm.py_docs.md)

### `context_length`

Occurrences: 4

Context: ...ength of one patch in the input sequence.         context_length (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_timesfm.py_docs.md)

### `freq_size`

Occurrences: 4

Context: ...    The length of the prediction horizon.         freq_size (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_timesfm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class TimesFmConfig(PreTrainedConfig)...

[View in documentation](configuration_timesfm.py_docs.md)

### `head_dim`

Occurrences: 5

Context: ...    Dimension of the MLP representations.         head_dim (`int`, *optional*, defaults to 80):             ...

[View in documentation](configuration_timesfm.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...            Number of Transformer layers.         hidden_size (`int`, *optional*, defaults to 1280):           ...

[View in documentation](configuration_timesfm.py_docs.md)

### `horizon_length`

Occurrences: 4

Context: ...         The length of the input context.         horizon_length (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_timesfm.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...    Whether to add positional embeddings.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_timesfm.py_docs.md)

### `inner_dim`

Occurrences: 1

Context: ...query, value projections per attention head. The `inner_dim` of the projection layer will             be defi...

[View in documentation](configuration_timesfm.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...dden layers in the feed-forward networks.         intermediate_size (`int`, *optional*, defaults to 1280):           ...

[View in documentation](configuration_timesfm.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ...timesfm"     keys_to_ignore_at_inference = []     is_encoder_decoder = False      def __init__(         self,         ...

[View in documentation](configuration_timesfm.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...d signal.     """      model_type = "timesfm"     keys_to_ignore_at_inference = []     is_encoder_decoder = False      def __in...

[View in documentation](configuration_timesfm.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class T...

[View in documentation](configuration_timesfm.py_docs.md)

### `max_timescale`

Occurrences: 4

Context: ...iodicity of             the added signal.         max_timescale (`int`, *optional*, defaults to 10000):          ...

[View in documentation](configuration_timesfm.py_docs.md)

### `min_timescale`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         min_timescale (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_timesfm.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...ncy of the             added signal.     """      model_type = "timesfm"     keys_to_ignore_at_inference = [] ...

[View in documentation](configuration_timesfm.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ... projection layer will             be defined as `num_attention_heads * head_dim`.         num_attention_heads (`int`, ...

[View in documentation](configuration_timesfm.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...      The number of frequency embeddings.         num_hidden_layers (`int`, *optional*, defaults to 50):             ...

[View in documentation](configuration_timesfm.py_docs.md)

### `pad_val`

Occurrences: 4

Context: ...`):             The quantiles to predict.         pad_val (`float`, *optional*, defaults to 1123581321.0): ...

[View in documentation](configuration_timesfm.py_docs.md)

### `patch_length`

Occurrences: 4

Context: ...g`] for more information.      Arguments:         patch_length (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_timesfm.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...     The tolerance for the quantile loss.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_timesfm.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         min...

[View in documentation](configuration_timesfm.py_docs.md)

### `use_positional_embedding`

Occurrences: 4

Context: ...out probability for the attention scores.         use_positional_embedding (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_timesfm.py_docs.md)

