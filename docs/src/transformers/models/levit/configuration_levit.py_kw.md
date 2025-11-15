# Keywords: configuration_levit.py

**File**: `src/transformers/models/levit/configuration_levit.py`
**Keywords extracted**: 27

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...f-8 # Copyright 2022 Meta Platforms, Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_levit.py_docs.md)

### `LevitConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class LevitConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_levit.py_docs.md)

### `LevitModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`LevitModel`]. It is used to instantiate a LeViT     model ac...

[View in documentation](configuration_levit.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_levit.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...fig     ```"""      model_type = "levit"      def __init__(         self,         image_size=224,         nu...

[View in documentation](configuration_levit.py_docs.md)

### `attention_ratio`

Occurrences: 3

Context: ...path_rate=0,         mlp_ratio=[2, 2, 2],         attention_ratio=[2, 2, 2],         initializer_range=0.02,       ...

[View in documentation](configuration_levit.py_docs.md)

### `attention_ratios`

Occurrences: 1

Context: ...x FFNs in the             encoder blocks.         attention_ratios (`list[int]`, *optional*, defaults to `[2, 2, 2]`...

[View in documentation](configuration_levit.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...License. """LeViT model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_levit.py_docs.md)

### `down_ops`

Occurrences: 1

Context: ...nitializer_range = initializer_range         self.down_ops = [             ["Subsample", key_dim[0], hidden_...

[View in documentation](configuration_levit.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ...ize of key in each of the encoder blocks.         drop_path_rate (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_levit.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class LevitConfig(PreTrainedConfig): ...

[View in documentation](configuration_levit.py_docs.md)

### `hidden_sizes`

Occurrences: 6

Context: ...           The patch size for embeddings.         hidden_sizes (`list[int]`, *optional*, defaults to `[128, 256,...

[View in documentation](configuration_levit.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_levit.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...d to input dimension of attention layers.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_levit.py_docs.md)

### `kernel_size`

Occurrences: 4

Context: ...   Number of channels in the input image.         kernel_size (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_levit.py_docs.md)

### `key_dim`

Occurrences: 8

Context: ...e number of layers in each encoder block.         key_dim (`list[int]`, *optional*, defaults to `[16, 16, 1...

[View in documentation](configuration_levit.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class L...

[View in documentation](configuration_levit.py_docs.md)

### `mlp_ratio`

Occurrences: 3

Context: ...m=[16, 16, 16],         drop_path_rate=0,         mlp_ratio=[2, 2, 2],         attention_ratio=[2, 2, 2],    ...

[View in documentation](configuration_levit.py_docs.md)

### `mlp_ratios`

Occurrences: 1

Context: ...in the blocks of the Transformer encoder.         mlp_ratios (`list[int]`, *optional*, defaults to `[2, 2, 2]`...

[View in documentation](configuration_levit.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "levit"      def __init__(         self,       ...

[View in documentation](configuration_levit.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ... Dimension of each of the encoder blocks.         num_attention_heads (`list[int]`, *optional*, defaults to `[4, 8, 12]...

[View in documentation](configuration_levit.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...             The size of the input image.         num_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_levit.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...al convolution layers of patch embedding.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_levit.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...trices.      Example:      ```python     >>> from transformers import LevitConfig, LevitModel      >>> # Initial...

[View in documentation](configuration_levit.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.      Exampl...

[View in documentation](configuration_levit.py_docs.md)

