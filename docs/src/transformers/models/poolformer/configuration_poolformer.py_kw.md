# Keywords: configuration_poolformer.py

**File**: `src/transformers/models/poolformer/configuration_poolformer.py`
**Keywords extracted**: 25

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...coding=utf-8 # Copyright 2022 Sea AI Labs and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_poolformer.py_docs.md)

### `PoolFormer`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """PoolFormer model configuration"""  from ...configuration_uti...

[View in documentation](configuration_poolformer.py_docs.md)

### `PoolFormerConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class PoolFormerConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_poolformer.py_docs.md)

### `PoolFormerModel`

Occurrences: 3

Context: ...nfiguration class to store the configuration of [`PoolFormerModel`]. It is used to instantiate a     PoolFormer mod...

[View in documentation](configuration_poolformer.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_poolformer.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...`     """      model_type = "poolformer"      def __init__(         self,         num_channels=3,         pa...

[View in documentation](configuration_poolformer.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...se. """PoolFormer model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_poolformer.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ...            The number of encoder blocks.         drop_path_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_poolformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class PoolFormerConfig(PreTrainedConf...

[View in documentation](configuration_poolformer.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ... The dropout rate for the dropout layers.         hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_poolformer.py_docs.md)

### `hidden_sizes`

Occurrences: 4

Context: ...         The depth of each encoder block.         hidden_sizes (`list`, *optional*, defaults to `[64, 128, 320, ...

[View in documentation](configuration_poolformer.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...   The initial value for the layer scale.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_poolformer.py_docs.md)

### `layer_scale_init_value`

Occurrences: 4

Context: ...:             Whether to use layer scale.         layer_scale_init_value (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_poolformer.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class P...

[View in documentation](configuration_poolformer.py_docs.md)

### `mlp_ratio`

Occurrences: 4

Context: ...          The size of the pooling window.         mlp_ratio (`float`, *optional*, defaults to 4.0):          ...

[View in documentation](configuration_poolformer.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...configuration = model.config     ```     """      model_type = "poolformer"      def __init__(         self,  ...

[View in documentation](configuration_poolformer.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_poolformer.py_docs.md)

### `num_encoder_blocks`

Occurrences: 4

Context: ...f the input patch for each encoder block.         num_encoder_blocks (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_poolformer.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...he number of channels in the input image.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_poolformer.py_docs.md)

### `patch_sizes`

Occurrences: 4

Context: ...  The hidden sizes of each encoder block.         patch_sizes (`list`, *optional*, defaults to `[7, 3, 3, 3]`):...

[View in documentation](configuration_poolformer.py_docs.md)

### `pool_size`

Occurrences: 4

Context: ...           The stride of the input patch.         pool_size (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_poolformer.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...eights.      Example:      ```python     >>> from transformers import PoolFormerConfig, PoolFormerModel      >>>...

[View in documentation](configuration_poolformer.py_docs.md)

### `use_layer_scale`

Occurrences: 4

Context: ...ctivation function for the hidden layers.         use_layer_scale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_poolformer.py_docs.md)

