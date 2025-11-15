# Keywords: configuration_seggpt.py

**File**: `src/transformers/models/seggpt/configuration_seggpt.py`
**Keywords extracted**: 35

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_seggpt.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_seggpt.py_docs.md)

### `SegGpt`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """SegGpt model configuration"""  from ...configuration_uti...

[View in documentation](configuration_seggpt.py_docs.md)

### `SegGptConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class SegGptConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_seggpt.py_docs.md)

### `SegGptLoss`

Occurrences: 1

Context: ...s to 0.01):             Regularization factor for SegGptLoss (smooth-l1 loss).      Example:      ```python   ...

[View in documentation](configuration_seggpt.py_docs.md)

### `SegGptModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`SegGptModel`]. It is used to instantiate a SegGPT     model a...

[View in documentation](configuration_seggpt.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...rmediate_hidden_state_indices):             raise ValueError(                 f"Merge index must be less than ...

[View in documentation](configuration_seggpt.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ig     ```"""      model_type = "seggpt"      def __init__(         self,         hidden_size=1024,         ...

[View in documentation](configuration_seggpt.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...icense. """SegGpt model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_seggpt.py_docs.md)

### `decoder_hidden_size`

Occurrences: 4

Context: ...size of the absolute position embeddings.         decoder_hidden_size (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_seggpt.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ...efaults to             `hidden_size` * 4.         drop_path_rate (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_seggpt.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_seggpt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class SegGptConfig(PreTrainedConfig):...

[View in documentation](configuration_seggpt.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_seggpt.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_seggpt.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_seggpt.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...n used by the layer normalization layers.         image_size (`list[int]`, *optional*, defaults to `[896, 448]...

[View in documentation](configuration_seggpt.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_seggpt.py_docs.md)

### `intermediate_hidden_state_indices`

Occurrences: 6

Context: ...he encoder layer to merge the embeddings.         intermediate_hidden_state_indices (`list[int]`, *optional*, defaults to `[5, 11, 17...

[View in documentation](configuration_seggpt.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_seggpt.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class S...

[View in documentation](configuration_seggpt.py_docs.md)

### `merge_index`

Occurrences: 6

Context: ...ition embeddings in the attention layers.         merge_index (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_seggpt.py_docs.md)

### `mlp_dim`

Occurrences: 5

Context: ...d a bias to the queries, keys and values.         mlp_dim (`int`, *optional*):             The dimensionali...

[View in documentation](configuration_seggpt.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "seggpt"      def __init__(         self,      ...

[View in documentation](configuration_seggpt.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_seggpt.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_seggpt.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_seggpt.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_seggpt.py_docs.md)

### `pretrain_image_size`

Occurrences: 4

Context: ...he drop path rate for the dropout layers.         pretrain_image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_seggpt.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...            The number of input channels.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_seggpt.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... loss).      Example:      ```python     >>> from transformers import SegGptConfig, SegGptModel      >>> # Initi...

[View in documentation](configuration_seggpt.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_seggpt.py_docs.md)

### `use_relative_position_embeddings`

Occurrences: 4

Context: ...64):             Hidden size for decoder.         use_relative_position_embeddings (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_seggpt.py_docs.md)

