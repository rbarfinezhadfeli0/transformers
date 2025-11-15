# Keywords: configuration_deit.py

**File**: `src/transformers/models/deit/configuration_deit.py`
**Keywords extracted**: 29

---

## Keyword Index

### `DeiTConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class DeiTConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_deit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...opyright 2021 Facebook AI Research (FAIR) and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_deit.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_deit.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...nfig     ```"""      model_type = "deit"      def __init__(         self,         hidden_size=768,         n...

[View in documentation](configuration_deit.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_deit.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... License. """DeiT model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_deit.py_docs.md)

### `encoder_stride`

Occurrences: 4

Context: ...d a bias to the queries, keys and values.         encoder_stride (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_deit.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_deit.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class DeiTConfig(PreTrainedConfig):  ...

[View in documentation](configuration_deit.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_deit.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_deit.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...onfig`] for more information.       Args:         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_deit.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...n used by the layer normalization layers.         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_deit.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_deit.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_deit.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_deit.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class D...

[View in documentation](configuration_deit.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "deit"      def __init__(         self,        ...

[View in documentation](configuration_deit.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_deit.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_deit.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_deit.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_deit.py_docs.md)

### `pooler_act`

Occurrences: 4

Context: ...ayer. If None, defaults to `hidden_size`.         pooler_act (`str`, *optional*, defaults to `"tanh"`):       ...

[View in documentation](configuration_deit.py_docs.md)

### `pooler_output_size`

Occurrences: 5

Context: ...e decoder head for masked image modeling.         pooler_output_size (`int`, *optional*):            Dimensionality of...

[View in documentation](configuration_deit.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...            The number of input channels.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_deit.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...pooler.      Example:      ```python     >>> from transformers import DeiTConfig, DeiTModel      >>> # Initializ...

[View in documentation](configuration_deit.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_deit.py_docs.md)

