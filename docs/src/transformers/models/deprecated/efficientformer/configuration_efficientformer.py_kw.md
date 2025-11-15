# Keywords: configuration_efficientformer.py

**File**: `src/transformers/models/deprecated/efficientformer/configuration_efficientformer.py`
**Keywords extracted**: 40

---

## Keyword Index

### `DropPath`

Occurrences: 1

Context: ... Rate at which to increase dropout probability in DropPath.         num_meta3d_blocks (`int`, *optional*, de...

[View in documentation](configuration_efficientformer.py_docs.md)

### `EfficientFormer`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """EfficientFormer model configuration"""  from ....configuration_ut...

[View in documentation](configuration_efficientformer.py_docs.md)

### `EfficientFormerConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class EfficientFormerConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_efficientformer.py_docs.md)

### `EfficientFormerModel`

Occurrences: 4

Context: ...guration class to store the configuration of an [`EfficientFormerModel`]. It is used to     instantiate an EfficientForm...

[View in documentation](configuration_efficientformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_efficientformer.py_docs.md)

### `MetaBlock`

Occurrences: 1

Context: ...ttention heads for each attention layer in the 3D MetaBlock.         mlp_expansion_ratio (`int`, *optional*, ...

[View in documentation](configuration_efficientformer.py_docs.md)

### `MetaBlocks`

Occurrences: 1

Context: ...al*, defaults to 1):             The number of 3D MetaBlocks in the last stage.         distillation (`bool`, ...

[View in documentation](configuration_efficientformer.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...iguration"""  from ....configuration_utils import PreTrainedConfig from ....utils import logging   logger = logging....

[View in documentation](configuration_efficientformer.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...`"""      model_type = "efficientformer"      def __init__(         self,         depths: list[int] = [3, 2,...

[View in documentation](configuration_efficientformer.py_docs.md)

### `attention_ratio`

Occurrences: 4

Context: ...     The size of the key in meta3D block.         attention_ratio (`int`, *optional*, defaults to 4):             R...

[View in documentation](configuration_efficientformer.py_docs.md)

### `batch_norm_eps`

Occurrences: 3

Context: ...t = 1e-12,         image_size: int = 224,         batch_norm_eps: float = 1e-05,         **kwargs,     ) -> None: ...

[View in documentation](configuration_efficientformer.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ..."EfficientFormer model configuration"""  from ....configuration_utils import PreTrainedConfig from ....utils import log...

[View in documentation](configuration_efficientformer.py_docs.md)

### `downsample_pad`

Occurrences: 4

Context: ...nvolution kernels in downsampling layers.         downsample_pad (`int`, *optional*, defaults to 1):             P...

[View in documentation](configuration_efficientformer.py_docs.md)

### `downsample_patch_size`

Occurrences: 4

Context: ...           Kernel size of pooling layers.         downsample_patch_size (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_efficientformer.py_docs.md)

### `downsample_stride`

Occurrences: 4

Context: ...e size of patches in downsampling layers.         downsample_stride (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_efficientformer.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ...          Padding in downsampling layers.         drop_path_rate (`int`, *optional*, defaults to 0):             R...

[View in documentation](configuration_efficientformer.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         initializer_range (`floa...

[View in documentation](configuration_efficientformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... from ....utils import logging   logger = logging.get_logger(__name__)   class EfficientFormerConfig(PreTraine...

[View in documentation](configuration_efficientformer.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ich outputs from token mixers are scaled.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_efficientformer.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...n MLP to the dimensionality of its input.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_efficientformer.py_docs.md)

### `hidden_sizes`

Occurrences: 4

Context: ... 6, 4]`)             Depth of each stage.         hidden_sizes (`List(int)`, *optional*, defaults to `[48, 96, 2...

[View in documentation](configuration_efficientformer.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...n used by the layer normalization layers.         image_size (`int`, *optional*, defaults to `224`):          ...

[View in documentation](configuration_efficientformer.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_efficientformer.py_docs.md)

### `key_dim`

Occurrences: 4

Context: ...      Number of channels in Meta3D layers         key_dim (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_efficientformer.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_efficientformer.py_docs.md)

### `layer_scale_init_value`

Occurrences: 4

Context: ...ether to scale outputs from token mixers.         layer_scale_init_value (`float`, *optional*, defaults to 1e-5):         ...

[View in documentation](configuration_efficientformer.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ils import PreTrainedConfig from ....utils import logging   logger = logging.get_logger(__name__)   class E...

[View in documentation](configuration_efficientformer.py_docs.md)

### `mlp_expansion_ratio`

Occurrences: 4

Context: ...each attention layer in the 3D MetaBlock.         mlp_expansion_ratio (`int`, *optional*, defaults to 4):             R...

[View in documentation](configuration_efficientformer.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "efficientformer"      def __init__(         se...

[View in documentation](configuration_efficientformer.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_efficientformer.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_efficientformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...ults to 7)             Size of each patch         num_hidden_layers (`int`, *optional*, defaults to 5):             N...

[View in documentation](configuration_efficientformer.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...ted layers in the embeddings and encoder.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_efficientformer.py_docs.md)

### `pool_size`

Occurrences: 4

Context: ...            The number of input channels.         pool_size (`int`, *optional*, defaults to 3):             K...

[View in documentation](configuration_efficientformer.py_docs.md)

### `token`

Occurrences: 2

Context: ...True`):             Whether to scale outputs from token mixers.         layer_scale_init_value (`float`, ...

[View in documentation](configuration_efficientformer.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... image.      Example:      ```python     >>> from transformers import EfficientFormerConfig, EfficientFormerMode...

[View in documentation](configuration_efficientformer.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_efficientformer.py_docs.md)

### `use_layer_scale`

Occurrences: 4

Context: ...      Whether to add a distillation head.         use_layer_scale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_efficientformer.py_docs.md)

