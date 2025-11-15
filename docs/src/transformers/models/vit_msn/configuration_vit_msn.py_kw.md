# Keywords: configuration_vit_msn.py

**File**: `src/transformers/models/vit_msn/configuration_vit_msn.py`
**Keywords extracted**: 29

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...coding=utf-8 # Copyright 2022 Facebook AI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_vit_msn.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_vit_msn.py_docs.md)

### `ViTMSNConfig`

Occurrences: 3

Context: ...g   logger = logging.get_logger(__name__)   class ViTMSNConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_vit_msn.py_docs.md)

### `ViTMSNModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`ViTMSNModel`]. It is used to instantiate an ViT     MSN model...

[View in documentation](configuration_vit_msn.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...g     ```"""      model_type = "vit_msn"      def __init__(         self,         hidden_size=768,         n...

[View in documentation](configuration_vit_msn.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_vit_msn.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...cense. """ViT MSN model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_vit_msn.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_vit_msn.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class ViTMSNConfig(PreTrainedConfig):...

[View in documentation](configuration_vit_msn.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_vit_msn.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_vit_msn.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_vit_msn.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...n used by the layer normalization layers.         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_vit_msn.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_vit_msn.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_vit_msn.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_vit_msn.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class V...

[View in documentation](configuration_vit_msn.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "vit_msn"      def __init__(         self,     ...

[View in documentation](configuration_vit_msn.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_vit_msn.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_vit_msn.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_vit_msn.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_vit_msn.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...            The number of input channels.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_vit_msn.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...values.      Example:      ```python     >>> from transformers import ViTMSNModel, ViTMSNConfig      >>> # Initi...

[View in documentation](configuration_vit_msn.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_vit_msn.py_docs.md)

### `vit_msn`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "vit_msn"      def __init__(         self,         hidden_...

[View in documentation](configuration_vit_msn.py_docs.md)

### `vit_msn_base`

Occurrences: 2

Context: ...ar configuration to that of the ViT     [facebook/vit_msn_base](https://huggingface.co/facebook/vit_msn_base) ar...

[View in documentation](configuration_vit_msn.py_docs.md)

