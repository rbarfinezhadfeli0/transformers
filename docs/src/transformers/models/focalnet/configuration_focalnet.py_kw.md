# Keywords: configuration_focalnet.py

**File**: `src/transformers/models/focalnet/configuration_focalnet.py`
**Keywords extracted**: 42

---

## Keyword Index

### `BackboneConfigMixin`

Occurrences: 2

Context: ...mport logging from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   log...

[View in documentation](configuration_focalnet.py_docs.md)

### `FocalNet`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """FocalNet model configuration"""  from ...configuration_uti...

[View in documentation](configuration_focalnet.py_docs.md)

### `FocalNetConfig`

Occurrences: 4

Context: ...s   logger = logging.get_logger(__name__)   class FocalNetConfig(BackboneConfigMixin, PreTrainedConfig):     r""" ...

[View in documentation](configuration_focalnet.py_docs.md)

### `FocalNetModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`FocalNetModel`]. It is used to instantiate a     FocalNet model...

[View in documentation](configuration_focalnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_focalnet.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ...utils.backbo...

[View in documentation](configuration_focalnet.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...     ```"""      model_type = "focalnet"      def __init__(         self,         image_size=224,         pa...

[View in documentation](configuration_focalnet.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...Config from ...utils import logging from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_fe...

[View in documentation](configuration_focalnet.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ense. """FocalNet model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_focalnet.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ...ted layers in the embeddings and encoder.         drop_path_rate (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_focalnet.py_docs.md)

### `embed_dim`

Occurrences: 4

Context: ...            The number of input channels.         embed_dim (`int`, *optional*, defaults to 96):             ...

[View in documentation](configuration_focalnet.py_docs.md)

### `encoder_stride`

Occurrences: 4

Context: ...n used by the layer normalization layers.         encoder_stride (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_focalnet.py_docs.md)

### `focal_levels`

Occurrences: 4

Context: ... of layers) of each stage in the encoder.         focal_levels (`list(int)`, *optional*, defaults to `[2, 2, 2, ...

[View in documentation](configuration_focalnet.py_docs.md)

### `focal_windows`

Occurrences: 4

Context: ... of the respective stages in the encoder.         focal_windows (`list(int)`, *optional*, defaults to `[3, 3, 3, ...

[View in documentation](configuration_focalnet.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`, `"relu"`,             `"selu"` and `"gelu_new"` are supported.         mlp_ratio (`float`, *opt...

[View in documentation](configuration_focalnet.py_docs.md)

### `get_aligned_output_features_output_indices`

Occurrences: 2

Context: ....utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   logger = logging.get_logger(__name__)   class F...

[View in documentation](configuration_focalnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...output_features_output_indices   logger = logging.get_logger(__name__)   class FocalNetConfig(BackboneConfigMi...

[View in documentation](configuration_focalnet.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ... of the respective stages in the encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_focalnet.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...mensionality to embedding dimensionality.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_focalnet.py_docs.md)

### `hidden_sizes`

Occurrences: 4

Context: ...erformance, but it's not used by default.         hidden_sizes (`list[int]`, *optional*, defaults to `[192, 384,...

[View in documentation](configuration_focalnet.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_focalnet.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...      Whether to normalize the modulator.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_focalnet.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_focalnet.py_docs.md)

### `layerscale_value`

Occurrences: 4

Context: ...hether to use layer scale in the encoder.         layerscale_value (`float`, *optional*, defaults to 0.0001):       ...

[View in documentation](configuration_focalnet.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ...utils.backbone_utils import BackboneConfi...

[View in documentation](configuration_focalnet.py_docs.md)

### `mlp_ratio`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         mlp_ratio (`float`, *optional*, defaults to 4.0):          ...

[View in documentation](configuration_focalnet.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "focalnet"      def __init__(         self,    ...

[View in documentation](configuration_focalnet.py_docs.md)

### `normalize_modulator`

Occurrences: 4

Context: ...er normalization in the modulation layer.         normalize_modulator (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_focalnet.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...n) of each patch in the embeddings layer.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_focalnet.py_docs.md)

### `out_features`

Occurrences: 6

Context: ...e decoder head for masked image modeling.         out_features (`list[str]`, *optional*):             If used as...

[View in documentation](configuration_focalnet.py_docs.md)

### `out_indices`

Occurrences: 6

Context: ... on how many stages the model has). If unset and `out_indices` is set, will default to the             correspo...

[View in documentation](configuration_focalnet.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_focalnet.py_docs.md)

### `stage_names`

Occurrences: 5

Context: ... in the             same order as defined in the `stage_names` attribute.         out_indices (`list[int]`, *op...

[View in documentation](configuration_focalnet.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ribute.      Example:      ```python     >>> from transformers import FocalNetConfig, FocalNetModel      >>> # I...

[View in documentation](configuration_focalnet.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_focalnet.py_docs.md)

### `use_conv_embed`

Occurrences: 4

Context: ...       Dimensionality of patch embedding.         use_conv_embed (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_focalnet.py_docs.md)

### `use_layerscale`

Occurrences: 4

Context: ... 0.1):             Stochastic depth rate.         use_layerscale (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_focalnet.py_docs.md)

### `use_post_layernorm`

Occurrences: 4

Context: ...    The initial value of the layer scale.         use_post_layernorm (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_focalnet.py_docs.md)

### `use_post_layernorm_in_modulation`

Occurrences: 4

Context: ... post layer normalization in the encoder.         use_post_layernorm_in_modulation (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_focalnet.py_docs.md)

