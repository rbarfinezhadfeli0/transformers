# Keywords: configuration_univnet.py

**File**: `src/transformers/models/univnet/configuration_univnet.py`
**Keywords extracted**: 29

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](configuration_univnet.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_univnet.py_docs.md)

### `UnivNet`

Occurrences: 8

Context: ...[`UnivNetModel`]. It is used to instantiate a     UnivNet vocoder model according to the specified argument...

[View in documentation](configuration_univnet.py_docs.md)

### `UnivNetConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class UnivNetConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_univnet.py_docs.md)

### `UnivNetFeatureExtractor`

Occurrences: 2

Context: ...se_sequence.shape[1]` and the value used in the [`UnivNetFeatureExtractor`] class.         model_hidden_channels (`int`, *o...

[View in documentation](configuration_univnet.py_docs.md)

### `UnivNetModel`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """UnivNetModel model configuration"""  from ...configuration_uti...

[View in documentation](configuration_univnet.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... len(resblock_dilation_sizes)):             raise ValueError(                 "`resblock_kernel_sizes`, `resbl...

[View in documentation](configuration_univnet.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... ```     """      model_type = "univnet"      def __init__(         self,         model_in_channels=64,     ...

[View in documentation](configuration_univnet.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: .... """UnivNetModel model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_univnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class UnivNetConfig(PreTrainedConfig)...

[View in documentation](configuration_univnet.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...al block in the kernel predictor network.         initializer_range (`float`, *optional*, defaults to 0.01):         ...

[View in documentation](configuration_univnet.py_docs.md)

### `kernel_predictor_conv_size`

Occurrences: 4

Context: ...al block in the kernel predictor network.         kernel_predictor_conv_size (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_univnet.py_docs.md)

### `kernel_predictor_dropout`

Occurrences: 4

Context: ...al layer in the kernel predictor network.         kernel_predictor_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_univnet.py_docs.md)

### `kernel_predictor_hidden_channels`

Occurrences: 4

Context: ...on layer in the UnivNet residual network.         kernel_predictor_hidden_channels (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_univnet.py_docs.md)

### `kernel_predictor_num_blocks`

Occurrences: 4

Context: ...of convolutional layers per resnet block.         kernel_predictor_num_blocks (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_univnet.py_docs.md)

### `leaky_relu_slope`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         leaky_relu_slope (`float`, *optional*, defaults to 0.2):          ...

[View in documentation](configuration_univnet.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class U...

[View in documentation](configuration_univnet.py_docs.md)

### `model_hidden_channels`

Occurrences: 4

Context: ...in the [`UnivNetFeatureExtractor`] class.         model_hidden_channels (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_univnet.py_docs.md)

### `model_in_channels`

Occurrences: 4

Context: ...Config`] for more information.      Args:         model_in_channels (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_univnet.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...configuration = model.config     ```     """      model_type = "univnet"      def __init__(         self,     ...

[View in documentation](configuration_univnet.py_docs.md)

### `noise_sequence`

Occurrences: 1

Context: ...l network. This should correspond to             `noise_sequence.shape[1]` and the value used in the [`UnivNetFeat...

[View in documentation](configuration_univnet.py_docs.md)

### `num_mel_bins`

Occurrences: 4

Context: ...al block in the UnivNet residual network.         num_mel_bins (`int`, *optional*, defaults to 100):            ...

[View in documentation](configuration_univnet.py_docs.md)

### `resblock_dilation_sizes`

Occurrences: 10

Context: ... that of             `resblock_stride_sizes` and `resblock_dilation_sizes`.         resblock_stride_sizes (`tuple[int]` or ...

[View in documentation](configuration_univnet.py_docs.md)

### `resblock_kernel_sizes`

Occurrences: 9

Context: ...in the [`UnivNetFeatureExtractor`] class.         resblock_kernel_sizes (`tuple[int]` or `list[int]`, *optional*, default...

[View in documentation](configuration_univnet.py_docs.md)

### `resblock_stride_sizes`

Occurrences: 9

Context: ...snet blocks and should match that of             `resblock_stride_sizes` and `resblock_dilation_sizes`.         resblock_...

[View in documentation](configuration_univnet.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...vation.      Example:      ```python     >>> from transformers import UnivNetModel, UnivNetConfig      >>> # Ini...

[View in documentation](configuration_univnet.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.01):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lea...

[View in documentation](configuration_univnet.py_docs.md)

