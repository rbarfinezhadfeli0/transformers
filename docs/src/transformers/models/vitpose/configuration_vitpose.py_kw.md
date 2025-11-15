# Keywords: configuration_vitpose.py

**File**: `src/transformers/models/vitpose/configuration_vitpose.py`
**Keywords extracted**: 41

---

## Keyword Index

### `AutoBackbone`

Occurrences: 1

Context: ...*):             Keyword arguments to be passed to AutoBackbone when loading from a checkpoint             e.g. `...

[View in documentation](configuration_vitpose.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ... ..auto.configuration_auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class V...

[View in documentation](configuration_vitpose.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...g_arguments from ..auto.configuration_auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_vitpose.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_vitpose.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...itPose model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_vitpose.py_docs.md)

### `PreTrainedConfig`

Occurrences: 6

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ...utils.backbo...

[View in documentation](configuration_vitpose.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...)         if use_timm_backbone:             raise ValueError("use_timm_backbone set `True` is not supported at...

[View in documentation](configuration_vitpose.py_docs.md)

### `VitPose`

Occurrences: 6

Context: ...rmissions and # limitations under the License. """VitPose model configuration"""  from typing import Option...

[View in documentation](configuration_vitpose.py_docs.md)

### `VitPoseBackboneConfig`

Occurrences: 1

Context: ...rainedConfig` or `dict`, *optional*, defaults to `VitPoseBackboneConfig()`):             The configuration of the backbon...

[View in documentation](configuration_vitpose.py_docs.md)

### `VitPoseClassicDecoder`

Occurrences: 1

Context: ...om the backbone into heatmaps. Otherwise it uses `VitPoseClassicDecoder`.       Example:      ```python     >>> from tran...

[View in documentation](configuration_vitpose.py_docs.md)

### `VitPoseConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class VitPoseConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_vitpose.py_docs.md)

### `VitPoseForPoseEstimation`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`VitPoseForPoseEstimation`]. It is used to instantiate a     VitPose model ...

[View in documentation](configuration_vitpose.py_docs.md)

### `VitPoseSimpleDecoder`

Occurrences: 1

Context: ...efaults to `True`):             Whether to use a `VitPoseSimpleDecoder` to decode the feature maps from the backbone int...

[View in documentation](configuration_vitpose.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...onfigs = {"backbone_config": AutoConfig}      def __init__(         self,         backbone_config: Optional[...

[View in documentation](configuration_vitpose.py_docs.md)

### `backbone_config`

Occurrences: 17

Context: ...Config`] for more information.      Args:         backbone_config (`PreTrainedConfig` or `dict`, *optional*, defaul...

[View in documentation](configuration_vitpose.py_docs.md)

### `backbone_kwargs`

Occurrences: 6

Context: ...rom the transformers             library.         backbone_kwargs (`dict`, *optional*):             Keyword argumen...

[View in documentation](configuration_vitpose.py_docs.md)

### `backbone_model_type`

Occurrences: 2

Context: ...if isinstance(backbone_config, dict):             backbone_model_type = backbone_config.get("model_type")             c...

[View in documentation](configuration_vitpose.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...Config from ...utils import logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..au...

[View in documentation](configuration_vitpose.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...e = backbone_config.get("model_type")             config_class = CONFIG_MAPPING[backbone_model_type]            ...

[View in documentation](configuration_vitpose.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...port verify_backbone_config_arguments from ..auto.configuration_auto import CONFIG_MAPPING, AutoConfig   logger = logg...

[View in documentation](configuration_vitpose.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_vitpose.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ..._type]             backbone_config = config_class.from_dict(backbone_config)          verify_backbone_config_...

[View in documentation](configuration_vitpose.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class VitPoseConfig(PreTrainedConfig)...

[View in documentation](configuration_vitpose.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...be specified if `backbone_config` is set.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_vitpose.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ...utils.backbone_utils import verify_backbo...

[View in documentation](configuration_vitpose.py_docs.md)

### `model_type`

Occurrences: 3

Context: ...nly `backbone_config` with `vitpose_backbone` as `model_type` is supported.         backbone (`str`, *optional...

[View in documentation](configuration_vitpose.py_docs.md)

### `out_indices`

Occurrences: 2

Context: ...hen loading from a checkpoint             e.g. `{'out_indices': (0, 1, 2, 3)}`. Cannot be specified if `backbon...

[View in documentation](configuration_vitpose.py_docs.md)

### `scale_factor`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         scale_factor (`int`, *optional*, defaults to 4):             F...

[View in documentation](configuration_vitpose.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...config     ```"""      model_type = "vitpose"     sub_configs = {"backbone_config": AutoConfig}      def __init...

[View in documentation](configuration_vitpose.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...corresponding pretrained weights from the timm or transformers library. If `use_pretrained_backbone`            ...

[View in documentation](configuration_vitpose.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         sca...

[View in documentation](configuration_vitpose.py_docs.md)

### `typing`

Occurrences: 1

Context: ... License. """VitPose model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_vitpose.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 10

Context: ...bone to use when `backbone_config` is `None`. If `use_pretrained_backbone` is `True`, this             will load the corres...

[View in documentation](configuration_vitpose.py_docs.md)

### `use_simple_decoder`

Occurrences: 4

Context: ...eature maps coming from the ViT backbone.         use_simple_decoder (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_vitpose.py_docs.md)

### `use_timm_backbone`

Occurrences: 8

Context: ... use pretrained weights for the backbone.         use_timm_backbone (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_vitpose.py_docs.md)

### `verify_backbone_config_arguments`

Occurrences: 2

Context: ...mport logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..auto.configuration_auto import CONFIG_MAPP...

[View in documentation](configuration_vitpose.py_docs.md)

### `vitpose_backbone`

Occurrences: 2

Context: ...ne model. Currently, only `backbone_config` with `vitpose_backbone` as `model_type` is supported.         backbone (...

[View in documentation](configuration_vitpose.py_docs.md)

