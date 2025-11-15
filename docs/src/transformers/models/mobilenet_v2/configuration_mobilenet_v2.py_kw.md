# Keywords: configuration_mobilenet_v2.py

**File**: `src/transformers/models/mobilenet_v2/configuration_mobilenet_v2.py`
**Keywords extracted**: 29

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_mobilenet_v2.py_docs.md)

### `MobileNetV2Config`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class MobileNetV2Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_mobilenet_v2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_mobilenet_v2.py_docs.md)

### `TensorFlow`

Occurrences: 1

Context: ..., defaults to `True`):             Whether to use TensorFlow padding rules on the convolution layers.         ...

[View in documentation](configuration_mobilenet_v2.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...      if depth_multiplier <= 0:             raise ValueError("depth_multiplier must be greater than zero.")   ...

[View in documentation](configuration_mobilenet_v2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... ```"""      model_type = "mobilenet_v2"      def __init__(         self,         num_channels=3,         im...

[View in documentation](configuration_mobilenet_v2.py_docs.md)

### `classifier_dropout_prob`

Occurrences: 4

Context: ... padding rules on the convolution layers.         classifier_dropout_prob (`float`, *optional*, defaults to 0.8):          ...

[View in documentation](configuration_mobilenet_v2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...e. """MobileNetV2 model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_mobilenet_v2.py_docs.md)

### `depth_divisible_by`

Occurrences: 4

Context: ...lso called "alpha" or "width multiplier".         depth_divisible_by (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_mobilenet_v2.py_docs.md)

### `depth_multiplier`

Occurrences: 7

Context: ...     The size (resolution) of each image.         depth_multiplier (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_mobilenet_v2.py_docs.md)

### `expand_ratio`

Occurrences: 4

Context: ...rs will have at least this many channels.         expand_ratio (`float`, *optional*, defaults to 6.0):          ...

[View in documentation](configuration_mobilenet_v2.py_docs.md)

### `finegrained_output`

Occurrences: 4

Context: ...sion layer for the first expansion block.         finegrained_output (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_mobilenet_v2.py_docs.md)

### `first_layer_is_expansion`

Occurrences: 4

Context: ...     or 16x smaller than the input image.         first_layer_is_expansion (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_mobilenet_v2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class MobileNetV2Config(PreTrainedCon...

[View in documentation](configuration_mobilenet_v2.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...       `depth_multiplier` is less than 1.         hidden_act (`str` or `function`, *optional*, defaults to `"r...

[View in documentation](configuration_mobilenet_v2.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...            The number of input channels.         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_mobilenet_v2.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...e dropout ratio for attached classifiers.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_mobilenet_v2.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 0.001):        ...

[View in documentation](configuration_mobilenet_v2.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class M...

[View in documentation](configuration_mobilenet_v2.py_docs.md)

### `min_depth`

Occurrences: 4

Context: ...will always be a multiple of this number.         min_depth (`int`, *optional*, defaults to 8):             A...

[View in documentation](configuration_mobilenet_v2.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "mobilenet_v2"      def __init__(         self,...

[View in documentation](configuration_mobilenet_v2.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...Config`] for more information.      Args:         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_mobilenet_v2.py_docs.md)

### `output_stride`

Occurrences: 5

Context: ... is input channels times expansion ratio.         output_stride (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_mobilenet_v2.py_docs.md)

### `semantic_loss_ignore_index`

Occurrences: 4

Context: ...n used by the layer normalization layers.         semantic_loss_ignore_index (`int`, *optional*, defaults to 255):            ...

[View in documentation](configuration_mobilenet_v2.py_docs.md)

### `tf_padding`

Occurrences: 4

Context: ...ansformer encoder and convolution layers.         tf_padding (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_mobilenet_v2.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... model.      Example:      ```python     >>> from transformers import MobileNetV2Config, MobileNetV2Model      >...

[View in documentation](configuration_mobilenet_v2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_mobilenet_v2.py_docs.md)

