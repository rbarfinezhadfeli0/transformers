# Keywords: configuration_upernet.py

**File**: `src/transformers/models/upernet/configuration_upernet.py`
**Keywords extracted**: 44

---

## Keyword Index

### `AutoBackbone`

Occurrences: 1

Context: ...*):             Keyword arguments to be passed to AutoBackbone when loading from a checkpoint             e.g. `...

[View in documentation](configuration_upernet.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ... ..auto.configuration_auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class U...

[View in documentation](configuration_upernet.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...g_arguments from ..auto.configuration_auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_upernet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_upernet.py_docs.md)

### `PreTrainedConfig`

Occurrences: 5

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ...utils.backbo...

[View in documentation](configuration_upernet.py_docs.md)

### `ResNet`

Occurrences: 1

Context: ...`None`. Initializing the config with the default `ResNet` backbone.")             backbone_config = CONFIG...

[View in documentation](configuration_upernet.py_docs.md)

### `ResNetConfig`

Occurrences: 1

Context: ...rainedConfig` or `dict`, *optional*, defaults to `ResNetConfig()`):             The configuration of the backbon...

[View in documentation](configuration_upernet.py_docs.md)

### `UperNet`

Occurrences: 3

Context: ...rmissions and # limitations under the License. """UperNet model configuration"""  from ...configuration_uti...

[View in documentation](configuration_upernet.py_docs.md)

### `UperNetConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class UperNetConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_upernet.py_docs.md)

### `UperNetForSemanticSegmentation`

Occurrences: 3

Context: ...guration class to store the configuration of an [`UperNetForSemanticSegmentation`]. It is used to     instantiate an UperNet model...

[View in documentation](configuration_upernet.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...onfigs = {"backbone_config": AutoConfig}      def __init__(         self,         backbone_config=None,     ...

[View in documentation](configuration_upernet.py_docs.md)

### `auxiliary_channels`

Occurrences: 4

Context: ...cross-entropy loss of the auxiliary head.         auxiliary_channels (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_upernet.py_docs.md)

### `auxiliary_concat_input`

Occurrences: 4

Context: ...onal layers to use in the auxiliary head.         auxiliary_concat_input (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_upernet.py_docs.md)

### `auxiliary_in_channels`

Occurrences: 3

Context: ...=True,         auxiliary_loss_weight=0.4,         auxiliary_in_channels=None,         auxiliary_channels=256,         aux...

[View in documentation](configuration_upernet.py_docs.md)

### `auxiliary_loss_weight`

Occurrences: 4

Context: ...to use an auxiliary head during training.         auxiliary_loss_weight (`float`, *optional*, defaults to 0.4):          ...

[View in documentation](configuration_upernet.py_docs.md)

### `auxiliary_num_convs`

Occurrences: 4

Context: ...of channels to use in the auxiliary head.         auxiliary_num_convs (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_upernet.py_docs.md)

### `backbone_config`

Occurrences: 16

Context: ...Config`] for more information.      Args:         backbone_config (`PreTrainedConfig` or `dict`, *optional*, defaul...

[View in documentation](configuration_upernet.py_docs.md)

### `backbone_kwargs`

Occurrences: 6

Context: ...rom the transformers             library.         backbone_kwargs (`dict`, *optional*):             Keyword argumen...

[View in documentation](configuration_upernet.py_docs.md)

### `backbone_model_type`

Occurrences: 2

Context: ...if isinstance(backbone_config, dict):             backbone_model_type = backbone_config.get("model_type")             c...

[View in documentation](configuration_upernet.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...Config from ...utils import logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..au...

[View in documentation](configuration_upernet.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...e = backbone_config.get("model_type")             config_class = CONFIG_MAPPING[backbone_model_type]            ...

[View in documentation](configuration_upernet.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...port verify_backbone_config_arguments from ..auto.configuration_auto import CONFIG_MAPPING, AutoConfig   logger = logg...

[View in documentation](configuration_upernet.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...cense. """UperNet model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_upernet.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ..._type]             backbone_config = config_class.from_dict(backbone_config)          verify_backbone_config_...

[View in documentation](configuration_upernet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class UperNetConfig(PreTrainedConfig)...

[View in documentation](configuration_upernet.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...be specified if `backbone_config` is set.         hidden_size (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_upernet.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...hidden units in the convolutional layers.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_upernet.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ...utils.backbone_utils import verify_backbo...

[View in documentation](configuration_upernet.py_docs.md)

### `loss_ignore_index`

Occurrences: 4

Context: ...he input before the classification layer.         loss_ignore_index (`int`, *optional*, defaults to 255):            ...

[View in documentation](configuration_upernet.py_docs.md)

### `model_type`

Occurrences: 2

Context: ... >>> configuration = model.config     ```"""      model_type = "upernet"     sub_configs = {"backbone_config":...

[View in documentation](configuration_upernet.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...       backbone_config = CONFIG_MAPPING["resnet"](out_features=["stage1", "stage2", "stage3", "stage4"])        ...

[View in documentation](configuration_upernet.py_docs.md)

### `out_indices`

Occurrences: 1

Context: ...hen loading from a checkpoint             e.g. `{'out_indices': (0, 1, 2, 3)}`. Cannot be specified if `backbon...

[View in documentation](configuration_upernet.py_docs.md)

### `pool_scales`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         pool_scales (`tuple[int]`, *optional*, defaults to `[1, 2, 3,...

[View in documentation](configuration_upernet.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...config     ```"""      model_type = "upernet"     sub_configs = {"backbone_config": AutoConfig}      def __init...

[View in documentation](configuration_upernet.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...corresponding pretrained weights from the timm or transformers library. If `use_pretrained_backbone`            ...

[View in documentation](configuration_upernet.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         poo...

[View in documentation](configuration_upernet.py_docs.md)

### `use_auxiliary_head`

Occurrences: 4

Context: ...d Module applied on the last feature map.         use_auxiliary_head (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_upernet.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 8

Context: ...bone to use when `backbone_config` is `None`. If `use_pretrained_backbone` is `True`, this             will load the corres...

[View in documentation](configuration_upernet.py_docs.md)

### `use_timm_backbone`

Occurrences: 6

Context: ... use pretrained weights for the backbone.         use_timm_backbone (`bool`, *optional*, `False`):             Whethe...

[View in documentation](configuration_upernet.py_docs.md)

### `verify_backbone_config_arguments`

Occurrences: 2

Context: ...mport logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..auto.configuration_auto import CONFIG_MAPP...

[View in documentation](configuration_upernet.py_docs.md)

