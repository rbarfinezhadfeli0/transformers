# Keywords: configuration_swiftformer.py

**File**: `src/transformers/models/swiftformer/configuration_swiftformer.py`
**Keywords extracted**: 31

---

## Keyword Index

### `ConvEncoder`

Occurrences: 1

Context: ...efaults to 0.0):             Dropout rate for the ConvEncoder component of SwiftFormer.         use_layer_scale...

[View in documentation](configuration_swiftformer.py_docs.md)

### `DropPath`

Occurrences: 1

Context: ... Rate at which to increase dropout probability in DropPath.         drop_mlp_rate (`float`, *optional*, defa...

[View in documentation](configuration_swiftformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 MBZUAI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_swiftformer.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_swiftformer.py_docs.md)

### `SwiftFormer`

Occurrences: 6

Context: ...rmissions and # limitations under the License. """SwiftFormer model configuration"""  from ...configuration_uti...

[View in documentation](configuration_swiftformer.py_docs.md)

### `SwiftFormerConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class SwiftFormerConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_swiftformer.py_docs.md)

### `SwiftFormerModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`SwiftFormerModel`]. It is used to instantiate an     SwiftFormer m...

[View in documentation](configuration_swiftformer.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...  ```"""      model_type = "swiftformer"      def __init__(         self,         image_size=224,         nu...

[View in documentation](configuration_swiftformer.py_docs.md)

### `batch_norm_eps`

Occurrences: 4

Context: ...ich outputs from token mixers are scaled.         batch_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_swiftformer.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...e. """SwiftFormer model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_swiftformer.py_docs.md)

### `down_pad`

Occurrences: 4

Context: ...nvolution kernels in downsampling layers.         down_pad (`int`, *optional*, defaults to 1):             P...

[View in documentation](configuration_swiftformer.py_docs.md)

### `down_patch_size`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         down_patch_size (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_swiftformer.py_docs.md)

### `down_stride`

Occurrences: 4

Context: ...e size of patches in downsampling layers.         down_stride (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_swiftformer.py_docs.md)

### `drop_conv_encoder_rate`

Occurrences: 4

Context: ...ate for the MLP component of SwiftFormer.         drop_conv_encoder_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_swiftformer.py_docs.md)

### `drop_mlp_rate`

Occurrences: 4

Context: ...increase dropout probability in DropPath.         drop_mlp_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_swiftformer.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ...          Padding in downsampling layers.         drop_path_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_swiftformer.py_docs.md)

### `embed_dims`

Occurrences: 4

Context: ... 6, 4]`):             Depth of each stage         embed_dims (`list[int]`, *optional*, defaults to `[48, 56, 1...

[View in documentation](configuration_swiftformer.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...tion (string). `"gelu"`, `"relu"`, `"selu"` and `"gelu_new"` are supported.         down_patch_size (`int`, ...

[View in documentation](configuration_swiftformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class SwiftFormerConfig(PreTrainedCon...

[View in documentation](configuration_swiftformer.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ... to downsample inputs between two stages.         hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_swiftformer.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_swiftformer.py_docs.md)

### `layer_scale_init_value`

Occurrences: 4

Context: ...ether to scale outputs from token mixers.         layer_scale_init_value (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_swiftformer.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class S...

[View in documentation](configuration_swiftformer.py_docs.md)

### `mlp_ratio`

Occurrences: 4

Context: ...    The embedding dimension at each stage         mlp_ratio (`int`, *optional*, defaults to 4):             R...

[View in documentation](configuration_swiftformer.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "swiftformer"      def __init__(         self, ...

[View in documentation](configuration_swiftformer.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...      The size (resolution) of each image         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_swiftformer.py_docs.md)

### `token`

Occurrences: 2

Context: ...True`):             Whether to scale outputs from token mixers.         layer_scale_init_value (`float`, ...

[View in documentation](configuration_swiftformer.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ayers.       Example:      ```python     >>> from transformers import SwiftFormerConfig, SwiftFormerModel      >...

[View in documentation](configuration_swiftformer.py_docs.md)

### `use_layer_scale`

Occurrences: 4

Context: ...the ConvEncoder component of SwiftFormer.         use_layer_scale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_swiftformer.py_docs.md)

