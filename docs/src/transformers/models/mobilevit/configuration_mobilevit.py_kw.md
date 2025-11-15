# Keywords: configuration_mobilevit.py

**File**: `src/transformers/models/mobilevit/configuration_mobilevit.py`
**Keywords extracted**: 33

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_mobilevit.py_docs.md)

### `MobileViTConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class MobileViTConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_mobilevit.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_mobilevit.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...    ```"""      model_type = "mobilevit"      def __init__(         self,         num_channels=3,         im...

[View in documentation](configuration_mobilevit.py_docs.md)

### `aspp_dropout_prob`

Occurrences: 4

Context: ...the ASPP layer for semantic segmentation.         aspp_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_mobilevit.py_docs.md)

### `aspp_out_channels`

Occurrences: 4

Context: ...d a bias to the queries, keys and values.         aspp_out_channels (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_mobilevit.py_docs.md)

### `atrous_rates`

Occurrences: 4

Context: ...the ASPP layer for semantic segmentation.         atrous_rates (`list[int]`, *optional*, defaults to `[6, 12, 18...

[View in documentation](configuration_mobilevit.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...nected layers in the Transformer encoder.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_mobilevit.py_docs.md)

### `classifier_dropout_prob`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         classifier_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_mobilevit.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...nse. """MobileViT model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_mobilevit.py_docs.md)

### `conv_kernel_size`

Occurrences: 4

Context: ...ansformer encoder and convolution layers.         conv_kernel_size (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_mobilevit.py_docs.md)

### `expand_ratio`

Occurrences: 4

Context: ...P to the number of channels in the input.         expand_ratio (`float`, *optional*, defaults to 4.0):          ...

[View in documentation](configuration_mobilevit.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class MobileViTConfig(PreTrainedConfi...

[View in documentation](configuration_mobilevit.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ansion factor for the MobileNetv2 layers.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_mobilevit.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...put to the resolution of the input image.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_mobilevit.py_docs.md)

### `hidden_sizes`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         hidden_sizes (`list[int]`, *optional*, defaults to `[144, 192,...

[View in documentation](configuration_mobilevit.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...            The number of input channels.         image_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_mobilevit.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...e dropout ratio for attached classifiers.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_mobilevit.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_mobilevit.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class M...

[View in documentation](configuration_mobilevit.py_docs.md)

### `mlp_ratio`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         mlp_ratio (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](configuration_mobilevit.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "mobilevit"      def __init__(         self,   ...

[View in documentation](configuration_mobilevit.py_docs.md)

### `neck_hidden_sizes`

Occurrences: 4

Context: ...f the Transformer encoders at each stage.         neck_hidden_sizes (`list[int]`, *optional*, defaults to `[16, 32, 6...

[View in documentation](configuration_mobilevit.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...els for the feature maps of the backbone.         num_attention_heads (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_mobilevit.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...Config`] for more information.      Args:         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_mobilevit.py_docs.md)

### `output_stride`

Occurrences: 4

Context: ...volutional kernel in the MobileViT layer.         output_stride (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_mobilevit.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_mobilevit.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...n used by the layer normalization layers.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_mobilevit.py_docs.md)

### `semantic_loss_ignore_index`

Occurrences: 4

Context: ...the ASPP layer for semantic segmentation.         semantic_loss_ignore_index (`int`, *optional*, defaults to 255):            ...

[View in documentation](configuration_mobilevit.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... model.      Example:      ```python     >>> from transformers import MobileViTConfig, MobileViTModel      >>> #...

[View in documentation](configuration_mobilevit.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_mobilevit.py_docs.md)

