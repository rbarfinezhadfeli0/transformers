# Keywords: configuration_swin2sr.py

**File**: `src/transformers/models/swin2sr/configuration_swin2sr.py`
**Keywords extracted**: 36

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_swin2sr.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_swin2sr.py_docs.md)

### `Swin2SRConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class Swin2SRConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_swin2sr.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..."num_hidden_layers": "num_layers",     }      def __init__(         self,         image_size=64,         pat...

[View in documentation](configuration_swin2sr.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...ted layers in the embeddings and encoder.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_swin2sr.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...onfig     ```"""      model_type = "swin2sr"      attribute_map = {         "hidden_size": "embed_dim",         "...

[View in documentation](configuration_swin2sr.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...in2SR Transformer model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_swin2sr.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         drop_path_rate (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_swin2sr.py_docs.md)

### `embed_dim`

Occurrences: 5

Context: ...ot set, it will be set to `num_channels`.         embed_dim (`int`, *optional*, defaults to 180):            ...

[View in documentation](configuration_swin2sr.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`, `"relu"`,             `"selu"` and `"gelu_new"` are supported.         use_absolute_embeddings ...

[View in documentation](configuration_swin2sr.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class Swin2SRConfig(PreTrainedConfig)...

[View in documentation](configuration_swin2sr.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ... 0.1):             Stochastic depth rate.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_swin2sr.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...be added to the queries, keys and values.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_swin2sr.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ..._type = "swin2sr"      attribute_map = {         "hidden_size": "embed_dim",         "num_attention_heads": "nu...

[View in documentation](configuration_swin2sr.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         image_size (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_swin2sr.py_docs.md)

### `img_range`

Occurrences: 4

Context: ...d compress artifact             reduction         img_range (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_swin2sr.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ition embeddings to the patch embeddings.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_swin2sr.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_swin2sr.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class S...

[View in documentation](configuration_swin2sr.py_docs.md)

### `mlp_ratio`

Occurrences: 4

Context: ...aults to 8):             Size of windows.         mlp_ratio (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](configuration_swin2sr.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "swin2sr"      attribute_map = {         "hidde...

[View in documentation](configuration_swin2sr.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ... = {         "hidden_size": "embed_dim",         "num_attention_heads": "num_heads",         "num_hidden_layers": "num_...

[View in documentation](configuration_swin2sr.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...     The size (resolution) of each patch.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_swin2sr.py_docs.md)

### `num_channels_out`

Occurrences: 5

Context: ...            The number of input channels.         num_channels_out (`int`, *optional*, defaults to `num_channels`): ...

[View in documentation](configuration_swin2sr.py_docs.md)

### `num_heads`

Occurrences: 5

Context: ...of each layer in the Transformer encoder.         num_heads (`list(int)`, *optional*, defaults to `[6, 6, 6, ...

[View in documentation](configuration_swin2sr.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...     "num_attention_heads": "num_heads",         "num_hidden_layers": "num_layers",     }      def __init__(         ...

[View in documentation](configuration_swin2sr.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...eads": "num_heads",         "num_hidden_layers": "num_layers",     }      def __init__(         self,         ...

[View in documentation](configuration_swin2sr.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_swin2sr.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...mensionality to embedding dimensionality.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_swin2sr.py_docs.md)

### `resi_connection`

Occurrences: 4

Context: ...e range of the values of the input image.         resi_connection (`str`, *optional*, defaults to `"1conv"`):      ...

[View in documentation](configuration_swin2sr.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...'/None.      Example:      ```python     >>> from transformers import Swin2SRConfig, Swin2SRModel      >>> # Ini...

[View in documentation](configuration_swin2sr.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_swin2sr.py_docs.md)

### `use_absolute_embeddings`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         use_absolute_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_swin2sr.py_docs.md)

### `window_size`

Occurrences: 4

Context: ...in each layer of the Transformer encoder.         window_size (`int`, *optional*, defaults to 8):             S...

[View in documentation](configuration_swin2sr.py_docs.md)

