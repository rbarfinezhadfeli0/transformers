# Keywords: configuration_efficientnet.py

**File**: `src/transformers/models/efficientnet/configuration_efficientnet.py`
**Keywords extracted**: 36

---

## Keyword Index

### `EfficientNet`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """EfficientNet model configuration"""  from ...configuration_uti...

[View in documentation](configuration_efficientnet.py_docs.md)

### `EfficientNetConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class EfficientNetConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_efficientnet.py_docs.md)

### `EfficientNetModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`EfficientNetModel`]. It is used to instantiate an     EfficientNet ...

[View in documentation](configuration_efficientnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...-8 # Copyright 2023 Google Research, Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_efficientnet.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_efficientnet.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... ```"""      model_type = "efficientnet"      def __init__(         self,         num_channels: int = 3,    ...

[View in documentation](configuration_efficientnet.py_docs.md)

### `batch_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         batch_norm_eps (`float`, *optional*, defaults to 1e-3):         ...

[View in documentation](configuration_efficientnet.py_docs.md)

### `batch_norm_momentum`

Occurrences: 4

Context: ...n used by the batch normalization layers.         batch_norm_momentum (`float`, *optional*, defaults to 0.99):         ...

[View in documentation](configuration_efficientnet.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: .... """EfficientNet model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_efficientnet.py_docs.md)

### `depth_coefficient`

Occurrences: 4

Context: ...fficient for network width at each stage.         depth_coefficient (`float`, *optional*, defaults to 3.1):          ...

[View in documentation](configuration_efficientnet.py_docs.md)

### `depth_divisor`

Occurrences: 4

Context: ...fficient for network depth at each stage.         depth_divisor `int`, *optional*, defaults to 8):             A ...

[View in documentation](configuration_efficientnet.py_docs.md)

### `depthwise_padding`

Occurrences: 4

Context: ...d in each block for convolutional layers.         depthwise_padding (`list[int]`, *optional*, defaults to `[]`):     ...

[View in documentation](configuration_efficientnet.py_docs.md)

### `drop_connect_rate`

Occurrences: 4

Context: ...be applied before final classifier layer.         drop_connect_rate (`float`, *optional*, defaults to 0.2):          ...

[View in documentation](configuration_efficientnet.py_docs.md)

### `dropout_rate`

Occurrences: 4

Context: ...m used by the batch normalization layers.         dropout_rate (`float`, *optional*, defaults to 0.5):          ...

[View in documentation](configuration_efficientnet.py_docs.md)

### `expand_ratios`

Occurrences: 4

Context: ...umber of times each block is to repeated.         expand_ratios (`list[int]`, *optional*, defaults to `[1, 6, 6, ...

[View in documentation](configuration_efficientnet.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...tring, `"gelu"`, `"relu"`,             `"selu", `"gelu_new"`, `"silu"` and `"mish"` are supported.         h...

[View in documentation](configuration_efficientnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class EfficientNetConfig(PreTrainedCo...

[View in documentation](configuration_efficientnet.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...25):             Squeeze expansion ratio.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_efficientnet.py_docs.md)

### `hidden_dim`

Occurrences: 4

Context: ...w"`, `"silu"` and `"mish"` are supported.         hidden_dim (`int`, *optional*, defaults to 1280):           ...

[View in documentation](configuration_efficientnet.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...            The number of input channels.         image_size (`int`, *optional*, defaults to 600):            ...

[View in documentation](configuration_efficientnet.py_docs.md)

### `in_channels`

Occurrences: 4

Context: ...of kernel sizes to be used in each block.         in_channels (`list[int]`, *optional*, defaults to `[32, 16, 2...

[View in documentation](configuration_efficientnet.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...tions are [`"mean"`,             `"max"`]         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_efficientnet.py_docs.md)

### `kernel_sizes`

Occurrences: 4

Context: ... 8):             A unit of network width.         kernel_sizes (`list[int]`, *optional*, defaults to `[3, 3, 5, ...

[View in documentation](configuration_efficientnet.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class E...

[View in documentation](configuration_efficientnet.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "efficientnet"      def __init__(         self,...

[View in documentation](configuration_efficientnet.py_docs.md)

### `num_block_repeats`

Occurrences: 5

Context: ...d in each block for convolutional layers.         num_block_repeats (`list[int]`, *optional*, defaults to `[1, 2, 2, ...

[View in documentation](configuration_efficientnet.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...Config`] for more information.      Args:         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_efficientnet.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...rop_connect_rate = drop_connect_rate         self.num_hidden_layers = sum(num_block_repeats) * 4   __all__ = ["Effici...

[View in documentation](configuration_efficientnet.py_docs.md)

### `out_channels`

Occurrences: 4

Context: ...d in each block for convolutional layers.         out_channels (`list[int]`, *optional*, defaults to `[16, 24, 4...

[View in documentation](configuration_efficientnet.py_docs.md)

### `pooling_type`

Occurrences: 4

Context: ...the layer before the classification head.         pooling_type (`str` or `function`, *optional*, defaults to `"m...

[View in documentation](configuration_efficientnet.py_docs.md)

### `squeeze_expansion_ratio`

Occurrences: 4

Context: ...ist of scaling coefficient of each block.         squeeze_expansion_ratio (`float`, *optional*, defaults to 0.25):         ...

[View in documentation](configuration_efficientnet.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ections.      Example:     ```python     >>> from transformers import EfficientNetConfig, EfficientNetModel     ...

[View in documentation](configuration_efficientnet.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         bat...

[View in documentation](configuration_efficientnet.py_docs.md)

### `width_coefficient`

Occurrences: 4

Context: ...o 600):             The input image size.         width_coefficient (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](configuration_efficientnet.py_docs.md)

