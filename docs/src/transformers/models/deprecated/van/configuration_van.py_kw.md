# Keywords: configuration_van.py

**File**: `src/transformers/models/deprecated/van/configuration_van.py`
**Keywords extracted**: 25

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_van.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...iguration"""  from ....configuration_utils import PreTrainedConfig from ....utils import logging   logger = logging....

[View in documentation](configuration_van.py_docs.md)

### `VanConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class VanConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_van.py_docs.md)

### `VanModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`VanModel`]. It is used to instantiate a VAN model     acco...

[View in documentation](configuration_van.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...onfig     ```"""      model_type = "van"      def __init__(         self,         image_size=224,         nu...

[View in documentation](configuration_van.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... License. """VAN model configuration"""  from ....configuration_utils import PreTrainedConfig from ....utils import log...

[View in documentation](configuration_van.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ...     The initial value for layer scaling.         drop_path_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_van.py_docs.md)

### `dropout_rate`

Occurrences: 4

Context: ...dropout probability for stochastic depth.         dropout_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_van.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`, `"relu"`,             `"selu"` and `"gelu_new"` are supported.         initializer_range (`floa...

[View in documentation](configuration_van.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... from ....utils import logging   logger = logging.get_logger(__name__)   class VanConfig(PreTrainedConfig):   ...

[View in documentation](configuration_van.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ansion ratio for mlp layer at each stage.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_van.py_docs.md)

### `hidden_sizes`

Occurrences: 4

Context: ... embedding layer to downsample the input.         hidden_sizes (`list[int]`, *optional*, defaults to `[64, 128, ...

[View in documentation](configuration_van.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_van.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_van.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_van.py_docs.md)

### `layer_scale_init_value`

Occurrences: 4

Context: ...n used by the layer normalization layers.         layer_scale_init_value (`float`, *optional*, defaults to 0.01):         ...

[View in documentation](configuration_van.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ils import PreTrainedConfig from ....utils import logging   logger = logging.get_logger(__name__)   class V...

[View in documentation](configuration_van.py_docs.md)

### `mlp_ratios`

Occurrences: 4

Context: ... Depth (number of layers) for each stage.         mlp_ratios (`list[int]`, *optional*, defaults to `[8, 8, 4, ...

[View in documentation](configuration_van.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "van"      def __init__(         self,         ...

[View in documentation](configuration_van.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...     The size (resolution) of each image.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_van.py_docs.md)

### `patch_sizes`

Occurrences: 4

Context: ...            The number of input channels.         patch_sizes (`list[int]`, *optional*, defaults to `[7, 3, 3, ...

[View in documentation](configuration_van.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...dropout.      Example:     ```python     >>> from transformers import VanModel, VanConfig      >>> # Initializin...

[View in documentation](configuration_van.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_van.py_docs.md)

