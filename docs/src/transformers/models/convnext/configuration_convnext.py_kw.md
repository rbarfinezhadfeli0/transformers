# Keywords: configuration_convnext.py

**File**: `src/transformers/models/convnext/configuration_convnext.py`
**Keywords extracted**: 32

---

## Keyword Index

### `BackboneConfigMixin`

Occurrences: 2

Context: ...mport logging from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   log...

[View in documentation](configuration_convnext.py_docs.md)

### `ConvNext`

Occurrences: 1

Context: ...xtConfig, ConvNextModel      >>> # Initializing a ConvNext convnext-tiny-224 style configuration     >>> con...

[View in documentation](configuration_convnext.py_docs.md)

### `ConvNextConfig`

Occurrences: 4

Context: ...s   logger = logging.get_logger(__name__)   class ConvNextConfig(BackboneConfigMixin, PreTrainedConfig):     r""" ...

[View in documentation](configuration_convnext.py_docs.md)

### `ConvNextModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`ConvNextModel`]. It is used to instantiate an     ConvNeXT mode...

[View in documentation](configuration_convnext.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...f-8 # Copyright 2022 Meta Platforms, Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_convnext.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ...utils.backbo...

[View in documentation](configuration_convnext.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...     ```"""      model_type = "convnext"      def __init__(         self,         num_channels=3,         pa...

[View in documentation](configuration_convnext.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...Config from ...utils import logging from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_fe...

[View in documentation](configuration_convnext.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ense. """ConvNeXT model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_convnext.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ...   The initial value for the layer scale.         drop_path_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_convnext.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`, `"relu"`,             `"selu"` and `"gelu_new"` are supported.         initializer_range (`floa...

[View in documentation](configuration_convnext.py_docs.md)

### `get_aligned_output_features_output_indices`

Occurrences: 2

Context: ....utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   logger = logging.get_logger(__name__)   class C...

[View in documentation](configuration_convnext.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...output_features_output_indices   logger = logging.get_logger(__name__)   class ConvNextConfig(BackboneConfigMi...

[View in documentation](configuration_convnext.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ... Depth (number of blocks) for each stage.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_convnext.py_docs.md)

### `hidden_sizes`

Occurrences: 5

Context: ...       The number of stages in the model.         hidden_sizes (`list[int]`, *optional*, defaults to [96, 192, 3...

[View in documentation](configuration_convnext.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...t_value=1e-6,         drop_path_rate=0.0,         image_size=224,         out_features=None,         out_indic...

[View in documentation](configuration_convnext.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_convnext.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_convnext.py_docs.md)

### `layer_scale_init_value`

Occurrences: 4

Context: ...n used by the layer normalization layers.         layer_scale_init_value (`float`, *optional*, defaults to 1e-6):         ...

[View in documentation](configuration_convnext.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ...utils.backbone_utils import BackboneConfi...

[View in documentation](configuration_convnext.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "convnext"      def __init__(         self,    ...

[View in documentation](configuration_convnext.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...Config`] for more information.      Args:         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_convnext.py_docs.md)

### `num_stages`

Occurrences: 4

Context: ...size to use in the patch embedding layer.         num_stages (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_convnext.py_docs.md)

### `out_features`

Occurrences: 6

Context: ...      The drop rate for stochastic depth.         out_features (`list[str]`, *optional*):             If used as...

[View in documentation](configuration_convnext.py_docs.md)

### `out_indices`

Occurrences: 6

Context: ... on how many stages the model has). If unset and `out_indices` is set, will default to the             correspo...

[View in documentation](configuration_convnext.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...            The number of input channels.         patch_size (`int`, *optional*, defaults to 4):             P...

[View in documentation](configuration_convnext.py_docs.md)

### `stage_names`

Occurrences: 5

Context: ... in the             same order as defined in the `stage_names` attribute.         out_indices (`list[int]`, *op...

[View in documentation](configuration_convnext.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...tribute.      Example:     ```python     >>> from transformers import ConvNextConfig, ConvNextModel      >>> # I...

[View in documentation](configuration_convnext.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_convnext.py_docs.md)

