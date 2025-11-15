# Keywords: configuration_vivit.py

**File**: `src/transformers/models/vivit/configuration_vivit.py`
**Keywords extracted**: 29

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_vivit.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_vivit.py_docs.md)

### `VivitConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class VivitConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_vivit.py_docs.md)

### `VivitModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`VivitModel`]. It is used to instantiate a ViViT     model ac...

[View in documentation](configuration_vivit.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...fig     ```"""      model_type = "vivit"      def __init__(         self,         image_size=224,         nu...

[View in documentation](configuration_vivit.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_vivit.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...License. """ViViT model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_vivit.py_docs.md)

### `gelu_fast`

Occurrences: 3

Context: ...t (`str` or `function`, *optional*, defaults to `"gelu_fast"`):             The non-linear activation functio...

[View in documentation](configuration_vivit.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...          `"relu"`, `"selu"`, `"gelu_fast"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_vivit.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class VivitConfig(PreTrainedConfig): ...

[View in documentation](configuration_vivit.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_vivit.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...lu_fast"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_vivit.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...            The number of input channels.         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_vivit.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_vivit.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_vivit.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_vivit.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_vivit.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class V...

[View in documentation](configuration_vivit.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "vivit"      def __init__(         self,       ...

[View in documentation](configuration_vivit.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_vivit.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...   The size (resolution) of each tubelet.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_vivit.py_docs.md)

### `num_frames`

Occurrences: 4

Context: ...     The size (resolution) of each image.         num_frames (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_vivit.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_vivit.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...n used by the layer normalization layers.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_vivit.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...values.      Example:      ```python     >>> from transformers import VivitConfig, VivitModel      >>> # Initial...

[View in documentation](configuration_vivit.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_vivit.py_docs.md)

### `tubelet_size`

Occurrences: 4

Context: ...      The number of frames in each video.         tubelet_size (`list[int]`, *optional*, defaults to `[2, 16, 16...

[View in documentation](configuration_vivit.py_docs.md)

