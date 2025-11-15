# Keywords: configuration_yolos.py

**File**: `src/transformers/models/yolos/configuration_yolos.py`
**Keywords extracted**: 36

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_yolos.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_yolos.py_docs.md)

### `YolosConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class YolosConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_yolos.py_docs.md)

### `YolosModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`YolosModel`]. It is used to instantiate a YOLOS     model ac...

[View in documentation](configuration_yolos.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...fig     ```"""      model_type = "yolos"      def __init__(         self,         hidden_size=768,         n...

[View in documentation](configuration_yolos.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_yolos.py_docs.md)

### `auxiliary_loss`

Occurrences: 4

Context: ... to use the mid-layer position encodings.         auxiliary_loss (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_yolos.py_docs.md)

### `bbox_cost`

Occurrences: 4

Context: ...ion error in the Hungarian matching cost.         bbox_cost (`float`, *optional*, defaults to 5):            ...

[View in documentation](configuration_yolos.py_docs.md)

### `bbox_loss_coefficient`

Occurrences: 4

Context: ...nding box in the Hungarian matching cost.         bbox_loss_coefficient (`float`, *optional*, defaults to 5):            ...

[View in documentation](configuration_yolos.py_docs.md)

### `class_cost`

Occurrences: 4

Context: ...ss at each decoder layer) are to be used.         class_cost (`float`, *optional*, defaults to 1):            ...

[View in documentation](configuration_yolos.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...License. """YOLOS model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_yolos.py_docs.md)

### `eos_coefficient`

Occurrences: 4

Context: ...ed IoU loss in the object detection loss.         eos_coefficient (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_yolos.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_yolos.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class YolosConfig(PreTrainedConfig): ...

[View in documentation](configuration_yolos.py_docs.md)

### `giou_cost`

Occurrences: 4

Context: ...ordinates in the Hungarian matching cost.         giou_cost (`float`, *optional*, defaults to 2):            ...

[View in documentation](configuration_yolos.py_docs.md)

### `giou_loss_coefficient`

Occurrences: 4

Context: ...ng box loss in the object detection loss.         giou_loss_coefficient (`float`, *optional*, defaults to 2):            ...

[View in documentation](configuration_yolos.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_yolos.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_yolos.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_yolos.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...n used by the layer normalization layers.         image_size (`list[int]`, *optional*, defaults to `[512, 864]...

[View in documentation](configuration_yolos.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_yolos.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_yolos.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_yolos.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class Y...

[View in documentation](configuration_yolos.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "yolos"      def __init__(         self,       ...

[View in documentation](configuration_yolos.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_yolos.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_yolos.py_docs.md)

### `num_detection_tokens`

Occurrences: 4

Context: ...d a bias to the queries, keys and values.         num_detection_tokens (`int`, *optional*, defaults to 100):            ...

[View in documentation](configuration_yolos.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_yolos.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_yolos.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...            The number of input channels.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_yolos.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...n loss.      Example:      ```python     >>> from transformers import YolosConfig, YolosModel      >>> # Initial...

[View in documentation](configuration_yolos.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_yolos.py_docs.md)

### `use_mid_position_embeddings`

Occurrences: 4

Context: ...          The number of detection tokens.         use_mid_position_embeddings (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_yolos.py_docs.md)

