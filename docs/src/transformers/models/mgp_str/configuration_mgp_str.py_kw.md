# Keywords: configuration_mgp_str.py

**File**: `src/transformers/models/mgp_str/configuration_mgp_str.py`
**Keywords extracted**: 31

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_mgp_str.py_docs.md)

### `MgpstrConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class MgpstrConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_mgp_str.py_docs.md)

### `MgpstrForSceneTextRecognition`

Occurrences: 2

Context: ...on     >>> from transformers import MgpstrConfig, MgpstrForSceneTextRecognition      >>> # Initializing a Mgpstr mgp-str-base sty...

[View in documentation](configuration_mgp_str.py_docs.md)

### `MgpstrModel`

Occurrences: 1

Context: ...guration class to store the configuration of an [`MgpstrModel`]. It is used to instantiate an     MGP-STR model...

[View in documentation](configuration_mgp_str.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_mgp_str.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...g     ```"""      model_type = "mgp-str"      def __init__(         self,         image_size=[32, 128],     ...

[View in documentation](configuration_mgp_str.py_docs.md)

### `attn_drop_rate`

Occurrences: 4

Context: ...nected layers in the embeddings, encoder.         attn_drop_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_mgp_str.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...cense. """MGP-STR model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_mgp_str.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         drop_path_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_mgp_str.py_docs.md)

### `drop_rate`

Occurrences: 4

Context: ...n used by the layer normalization layers.         drop_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_mgp_str.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class MgpstrConfig(PreTrainedConfig):...

[View in documentation](configuration_mgp_str.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...he number of classes for wordpiece head .         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_mgp_str.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         image_size (`list[int]`, *optional*, defaults to `[32, 128]`...

[View in documentation](configuration_mgp_str.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...del should returns A^3 module attentions.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_mgp_str.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...llation token and head as in DeiT models.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_mgp_str.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class M...

[View in documentation](configuration_mgp_str.py_docs.md)

### `max_token_length`

Occurrences: 4

Context: ...            The number of input channels.         max_token_length (`int`, *optional*, defaults to 27):             ...

[View in documentation](configuration_mgp_str.py_docs.md)

### `mlp_ratio`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         mlp_ratio (`float`, *optional*, defaults to 4.0):          ...

[View in documentation](configuration_mgp_str.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "mgp-str"      def __init__(         self,     ...

[View in documentation](configuration_mgp_str.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_mgp_str.py_docs.md)

### `num_bpe_labels`

Occurrences: 4

Context: ...he number of classes for character head .         num_bpe_labels (`int`, *optional*, defaults to 50257):          ...

[View in documentation](configuration_mgp_str.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_mgp_str.py_docs.md)

### `num_character_labels`

Occurrences: 4

Context: ...         The max number of output tokens.         num_character_labels (`int`, *optional*, defaults to 38):             ...

[View in documentation](configuration_mgp_str.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...68):             The embedding dimension.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_mgp_str.py_docs.md)

### `num_wordpiece_labels`

Occurrences: 4

Context: ...     The number of classes for bpe head .         num_wordpiece_labels (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_mgp_str.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_mgp_str.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...ratio of mlp hidden dim to embedding dim.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_mgp_str.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...trices.      Example:      ```python     >>> from transformers import MgpstrConfig, MgpstrForSceneTextRecognitio...

[View in documentation](configuration_mgp_str.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.      Exampl...

[View in documentation](configuration_mgp_str.py_docs.md)

