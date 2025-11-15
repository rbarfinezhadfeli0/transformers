# Keywords: configuration_mobilevitv2.py

**File**: `src/transformers/models/mobilevitv2/configuration_mobilevitv2.py`
**Keywords extracted**: 32

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_mobilevitv2.py_docs.md)

### `MobileViTV2Config`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class MobileViTV2Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_mobilevitv2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_mobilevitv2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...  ```"""      model_type = "mobilevitv2"      def __init__(         self,         num_channels=3,         im...

[View in documentation](configuration_mobilevitv2.py_docs.md)

### `aspp_dropout_prob`

Occurrences: 4

Context: ...the ASPP layer for semantic segmentation.         aspp_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_mobilevitv2.py_docs.md)

### `aspp_out_channels`

Occurrences: 4

Context: ...n used by the layer normalization layers.         aspp_out_channels (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_mobilevitv2.py_docs.md)

### `atrous_rates`

Occurrences: 4

Context: ...the ASPP layer for semantic segmentation.         atrous_rates (`list[int]`, *optional*, defaults to `[6, 12, 18...

[View in documentation](configuration_mobilevitv2.py_docs.md)

### `attn_dropout`

Occurrences: 4

Context: ...      The FFN multiplier for MobileViTV2.         attn_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_mobilevitv2.py_docs.md)

### `base_attn_unit_dims`

Occurrences: 4

Context: ...attention blocks in each MobileViTV2Layer         base_attn_unit_dims (`list[int]`, *optional*, defaults to `[128, 192,...

[View in documentation](configuration_mobilevitv2.py_docs.md)

### `classifier_dropout_prob`

Occurrences: 4

Context: ...put to the resolution of the input image.         classifier_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_mobilevitv2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...e. """MobileViTV2 model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_mobilevitv2.py_docs.md)

### `conv_kernel_size`

Occurrences: 4

Context: ...ansformer encoder and convolution layers.         conv_kernel_size (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_mobilevitv2.py_docs.md)

### `expand_ratio`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         expand_ratio (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](configuration_mobilevitv2.py_docs.md)

### `ffn_dropout`

Occurrences: 4

Context: ...      The dropout in the attention layer.         ffn_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_mobilevitv2.py_docs.md)

### `ffn_multiplier`

Occurrences: 4

Context: ...    The width multiplier for MobileViTV2.         ffn_multiplier (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_mobilevitv2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class MobileViTV2Config(PreTrainedCon...

[View in documentation](configuration_mobilevitv2.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ansion factor for the MobileNetv2 layers.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_mobilevitv2.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...            The number of input channels.         image_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_mobilevitv2.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...e dropout ratio for attached classifiers.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_mobilevitv2.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_mobilevitv2.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class M...

[View in documentation](configuration_mobilevitv2.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "mobilevitv2"      def __init__(         self, ...

[View in documentation](configuration_mobilevitv2.py_docs.md)

### `n_attn_blocks`

Occurrences: 4

Context: ...ction of the semantic segmentation model.         n_attn_blocks (`list[int]`, *optional*, defaults to `[2, 4, 3]`...

[View in documentation](configuration_mobilevitv2.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...Config`] for more information.      Args:         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_mobilevitv2.py_docs.md)

### `output_stride`

Occurrences: 4

Context: ...lutional kernel in the MobileViTV2 layer.         output_stride (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_mobilevitv2.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_mobilevitv2.py_docs.md)

### `semantic_loss_ignore_index`

Occurrences: 4

Context: ...the ASPP layer for semantic segmentation.         semantic_loss_ignore_index (`int`, *optional*, defaults to 255):            ...

[View in documentation](configuration_mobilevitv2.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...layers.      Example:      ```python     >>> from transformers import MobileViTV2Config, MobileViTV2Model      >...

[View in documentation](configuration_mobilevitv2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_mobilevitv2.py_docs.md)

### `width_multiplier`

Occurrences: 4

Context: ...attention blocks in each MobileViTV2Layer         width_multiplier (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_mobilevitv2.py_docs.md)

