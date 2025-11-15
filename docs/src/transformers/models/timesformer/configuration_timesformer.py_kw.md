# Keywords: configuration_timesformer.py

**File**: `src/transformers/models/timesformer/configuration_timesformer.py`
**Keywords extracted**: 34

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_timesformer.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_timesformer.py_docs.md)

### `TimeSformer`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """TimeSformer model configuration"""  from ...configuration_uti...

[View in documentation](configuration_timesformer.py_docs.md)

### `TimesformerConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class TimesformerConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_timesformer.py_docs.md)

### `TimesformerModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`TimesformerModel`]. It is used to instantiate a     TimeSformer mo...

[View in documentation](configuration_timesformer.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...  ```"""      model_type = "timesformer"      def __init__(         self,         image_size=224,         pa...

[View in documentation](configuration_timesformer.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_timesformer.py_docs.md)

### `attention_type`

Occurrences: 4

Context: ...d a bias to the queries, keys and values.         attention_type (`str`, *optional*, defaults to `"divided_space_t...

[View in documentation](configuration_timesformer.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...e. """TimeSformer model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_timesformer.py_docs.md)

### `divided_space_time`

Occurrences: 3

Context: ... attention_type (`str`, *optional*, defaults to `"divided_space_time"`):             The attention type to use. Must b...

[View in documentation](configuration_timesformer.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ..."`, `"space_only"`, `"joint_space_time"`.         drop_path_rate (`float`, *optional*, defaults to 0):            ...

[View in documentation](configuration_timesformer.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_timesformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class TimesformerConfig(PreTrainedCon...

[View in documentation](configuration_timesformer.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_timesformer.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_timesformer.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...      The number of frames in each video.         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_timesformer.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_timesformer.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_timesformer.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_timesformer.py_docs.md)

### `joint_space_time`

Occurrences: 1

Context: ... one of `"divided_space_time"`, `"space_only"`, `"joint_space_time"`.         drop_path_rate (`float`, *optional*, d...

[View in documentation](configuration_timesformer.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_timesformer.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class T...

[View in documentation](configuration_timesformer.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "timesformer"      def __init__(         self, ...

[View in documentation](configuration_timesformer.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_timesformer.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_timesformer.py_docs.md)

### `num_frames`

Occurrences: 4

Context: ...            The number of input channels.         num_frames (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_timesformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_timesformer.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_timesformer.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...n used by the layer normalization layers.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_timesformer.py_docs.md)

### `space_only`

Occurrences: 1

Context: ... to use. Must be one of `"divided_space_time"`, `"space_only"`, `"joint_space_time"`.         drop_path_rate (...

[View in documentation](configuration_timesformer.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... depth.      Example:      ```python     >>> from transformers import TimesformerConfig, TimesformerModel      >...

[View in documentation](configuration_timesformer.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_timesformer.py_docs.md)

