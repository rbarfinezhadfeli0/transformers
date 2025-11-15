# Keywords: configuration_mamba2.py

**File**: `src/transformers/models/mamba2/configuration_mamba2.py`
**Keywords extracted**: 45

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](configuration_mamba2.py_docs.md)

### `Mamba2Config`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class Mamba2Config(PreTrainedConfig):     """     This is the config...

[View in documentation](configuration_mamba2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...  import math  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_mamba2.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...and) != (num_heads * head_dim):             raise ValueError(                 "Inconsistent configuration: hid...

[View in documentation](configuration_mamba2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ig     ```"""      model_type = "mamba2"      def __init__(         self,         num_heads=128,         hea...

[View in documentation](configuration_mamba2.py_docs.md)

### `bos_token_id`

Occurrences: 6

Context: ...ults to 1):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_mamba2.py_docs.md)

### `chunk_size`

Occurrences: 4

Context: ...          Whether to use RMS norm or not.         chunk_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_mamba2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... """MAMBA2 configuration"""  import math  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_mamba2.py_docs.md)

### `conv_kernel`

Occurrences: 4

Context: ... used to determine the intermediate size.         conv_kernel (`int`, *optional*, defaults to 4): Size of the c...

[View in documentation](configuration_mamba2.py_docs.md)

### `dt_proj`

Occurrences: 3

Context: ...):             Minimum `time_step` used to bound `dt_proj.bias`.         time_step_max (`float`, *optional*...

[View in documentation](configuration_mamba2.py_docs.md)

### `eos_token_id`

Occurrences: 6

Context: ...ning of sentence token in the vocabulary.         eos_token_id (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_mamba2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class Mamba2Config(PreTrainedConfig):...

[View in documentation](configuration_mamba2.py_docs.md)

### `head_dim`

Occurrences: 7

Context: ...ds for the evolution matrices of mamba 2.         head_dim (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_mamba2.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...the convolution layer of the mixer block.         hidden_act (`str`, *optional*, defaults to `"silu"`):       ...

[View in documentation](configuration_mamba2.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...ids` passed when calling [`Mamba2Model`].         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_mamba2.py_docs.md)

### `in_proj`

Occurrences: 1

Context: ...se`):             Whether or not to use bias in ["in_proj", "out_proj"] of the mixer block         use_conv...

[View in documentation](configuration_mamba2.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...tion (function or string) in the decoder.         initializer_range (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_mamba2.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Mamba2Model`].         hid...

[View in documentation](configuration_mamba2.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 4

Context: ...    Number of hidden layers in the model.         layer_norm_epsilon (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_mamba2.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class M...

[View in documentation](configuration_mamba2.py_docs.md)

### `math`

Occurrences: 3

Context: ...r the License. """MAMBA2 configuration"""  import math  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_mamba2.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "mamba2"      def __init__(         self,      ...

[View in documentation](configuration_mamba2.py_docs.md)

### `n_groups`

Occurrences: 4

Context: ...ts to 4): Size of the convolution kernel.         n_groups (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_mamba2.py_docs.md)

### `num_heads`

Occurrences: 7

Context: ...onfig`] for more information.       Args:         num_heads (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_mamba2.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...o 128): shape of the state space latents.         num_hidden_layers (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_mamba2.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...       Whether or not to use bias in ["in_proj", "out_proj"] of the mixer block         use_conv_bias (`bool...

[View in documentation](configuration_mamba2.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...to use in the layer normalization layers.         pad_token_id (`int`, *optional*, defaults to 1):             P...

[View in documentation](configuration_mamba2.py_docs.md)

### `rescale_prenorm_residual`

Occurrences: 4

Context: ...      Accepted range of time step values.         rescale_prenorm_residual (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_mamba2.py_docs.md)

### `rms_norm`

Occurrences: 4

Context: ... Whether or not the cache should be used.         rms_norm (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_mamba2.py_docs.md)

### `state_size`

Occurrences: 6

Context: ...lity of the embeddings and hidden states.         state_size (`int`, *optional*, defaults to 128): shape of th...

[View in documentation](configuration_mamba2.py_docs.md)

### `tie_word_embeddings`

Occurrences: 6

Context: ...e chunks that will comprise the sequence.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_mamba2.py_docs.md)

### `time_step`

Occurrences: 2

Context: ...tional*, defaults to 0.001):             Minimum `time_step` used to bound `dt_proj.bias`.         time_step_...

[View in documentation](configuration_mamba2.py_docs.md)

### `time_step_floor`

Occurrences: 4

Context: ...`time_step` used to bound `dt_proj.bias`.         time_step_floor (`float`, *optional*, defaults to 0.0001):       ...

[View in documentation](configuration_mamba2.py_docs.md)

### `time_step_limit`

Occurrences: 4

Context: ... the `dt_proj.bias` layer initialization.         time_step_limit (`tuple`, *optional*, defaults to `(0.0, inf)`): ...

[View in documentation](configuration_mamba2.py_docs.md)

### `time_step_max`

Occurrences: 4

Context: ...`time_step` used to bound `dt_proj.bias`.         time_step_max (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_mamba2.py_docs.md)

### `time_step_min`

Occurrences: 4

Context: ...ult to `math.ceil(self.hidden_size / 16)`         time_step_min (`float`, *optional*, defaults to 0.001):        ...

[View in documentation](configuration_mamba2.py_docs.md)

### `time_step_rank`

Occurrences: 5

Context: ...the same `dtype` as the rest of the model         time_step_rank (`Union[int,str]`, *optional*, defaults to `"auto...

[View in documentation](configuration_mamba2.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...r not.       Example:      ```python     >>> from transformers import Mamba2Config, Mamba2Model      >>> # Initi...

[View in documentation](configuration_mamba2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ...o 0.1):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         res...

[View in documentation](configuration_mamba2.py_docs.md)

### `use_bias`

Occurrences: 4

Context: ...ps for the evolution matrices of mamba 2.         use_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_mamba2.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...ale `out_proj` weights when initializing.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_mamba2.py_docs.md)

### `use_conv_bias`

Occurrences: 4

Context: ..."in_proj", "out_proj"] of the mixer block         use_conv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_mamba2.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ... 64):             Dimension of each head.         vocab_size (`int`, *optional*, defaults to 32768):          ...

[View in documentation](configuration_mamba2.py_docs.md)

