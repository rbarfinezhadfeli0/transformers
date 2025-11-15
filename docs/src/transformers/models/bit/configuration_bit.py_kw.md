# Keywords: configuration_bit.py

**File**: `src/transformers/models/bit/configuration_bit.py`
**Keywords extracted**: 35

---

## Keyword Index

### `BackboneConfigMixin`

Occurrences: 2

Context: ...mport logging from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   log...

[View in documentation](configuration_bit.py_docs.md)

### `BitConfig`

Occurrences: 4

Context: ...s   logger = logging.get_logger(__name__)   class BitConfig(BackboneConfigMixin, PreTrainedConfig):     r""" ...

[View in documentation](configuration_bit.py_docs.md)

### `BitGroupNormActivation`

Occurrences: 1

Context: ...o 32):             Number of groups used for the `BitGroupNormActivation` layers.         drop_path_rate (`float`, *option...

[View in documentation](configuration_bit.py_docs.md)

### `BitModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`BitModel`]. It is used to instantiate an BiT     model acc...

[View in documentation](configuration_bit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_bit.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ...utils.backbo...

[View in documentation](configuration_bit.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...r_type not in self.layer_types:             raise ValueError(f"layer_type={layer_type} is not one of {','.join...

[View in documentation](configuration_bit.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   supported_padding = ["SAME", "VALID"]      def __init__(         self,         num_channels=3,         em...

[View in documentation](configuration_bit.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...Config from ...utils import logging from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_fe...

[View in documentation](configuration_bit.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...e License. """BiT model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_bit.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ... for the `BitGroupNormActivation` layers.         drop_path_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_bit.py_docs.md)

### `embedding_dynamic_padding`

Occurrences: 4

Context: ... drop path rate for the stochastic depth.         embedding_dynamic_padding (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_bit.py_docs.md)

### `embedding_size`

Occurrences: 4

Context: ...            The number of input channels.         embedding_size (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_bit.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...ck. If string, `"gelu"`, `"relu"`, `"selu"` and `"gelu_new"`             are supported.         global_paddi...

[View in documentation](configuration_bit.py_docs.md)

### `get_aligned_output_features_output_indices`

Occurrences: 2

Context: ....utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   logger = logging.get_logger(__name__)   class B...

[View in documentation](configuration_bit.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...output_features_output_indices   logger = logging.get_logger(__name__)   class BitConfig(BackboneConfigMixin, ...

[View in documentation](configuration_bit.py_docs.md)

### `global_padding`

Occurrences: 9

Context: ...d `"gelu_new"`             are supported.         global_padding (`str`, *optional*):             Padding strategy...

[View in documentation](configuration_bit.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ther `"preactivation"` or `"bottleneck"`.         hidden_act (`str`, *optional*, defaults to `"relu"`):       ...

[View in documentation](configuration_bit.py_docs.md)

### `hidden_sizes`

Occurrences: 4

Context: ...ty (hidden size) for the embedding layer.         hidden_sizes (`list[int]`, *optional*, defaults to `[256, 512,...

[View in documentation](configuration_bit.py_docs.md)

### `layer_type`

Occurrences: 7

Context: ... Depth (number of layers) for each stage.         layer_type (`str`, *optional*, defaults to `"preactivation"`...

[View in documentation](configuration_bit.py_docs.md)

### `layer_types`

Occurrences: 3

Context: ...onfig     ```     """      model_type = "bit"     layer_types = ["preactivation", "bottleneck"]     supported_p...

[View in documentation](configuration_bit.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ...utils.backbone_utils import BackboneConfi...

[View in documentation](configuration_bit.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...configuration = model.config     ```     """      model_type = "bit"     layer_types = ["preactivation", "bott...

[View in documentation](configuration_bit.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...Config`] for more information.      Args:         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_bit.py_docs.md)

### `num_groups`

Occurrences: 4

Context: ...be either `"valid"`, `"same"`, or `None`.         num_groups (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_bit.py_docs.md)

### `out_features`

Occurrences: 6

Context: ...          The width factor for the model.         out_features (`list[str]`, *optional*):             If used as...

[View in documentation](configuration_bit.py_docs.md)

### `out_indices`

Occurrences: 6

Context: ... on how many stages the model has). If unset and `out_indices` is set, will default to the             correspo...

[View in documentation](configuration_bit.py_docs.md)

### `output_stride`

Occurrences: 4

Context: ... dynamic padding for the embedding layer.         output_stride (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_bit.py_docs.md)

### `stage_names`

Occurrences: 5

Context: ... in the             same order as defined in the `stage_names` attribute.         out_indices (`list[int]`, *op...

[View in documentation](configuration_bit.py_docs.md)

### `supported_padding`

Occurrences: 2

Context: ...layer_types = ["preactivation", "bottleneck"]     supported_padding = ["SAME", "VALID"]      def __init__(         se...

[View in documentation](configuration_bit.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...tribute.      Example:     ```python     >>> from transformers import BitConfig, BitModel      >>> # Initializin...

[View in documentation](configuration_bit.py_docs.md)

### `width_factor`

Occurrences: 4

Context: ...          The output stride of the model.         width_factor (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_bit.py_docs.md)

