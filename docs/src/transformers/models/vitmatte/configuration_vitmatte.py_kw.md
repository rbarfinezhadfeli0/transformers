# Keywords: configuration_vitmatte.py

**File**: `src/transformers/models/vitmatte/configuration_vitmatte.py`
**Keywords extracted**: 42

---

## Keyword Index

### `AutoBackbone`

Occurrences: 1

Context: ...*):             Keyword arguments to be passed to AutoBackbone when loading from a checkpoint             e.g. `...

[View in documentation](configuration_vitmatte.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ... ..auto.configuration_auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class V...

[View in documentation](configuration_vitmatte.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...g_arguments from ..auto.configuration_auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_vitmatte.py_docs.md)

### `ConvStream`

Occurrences: 1

Context: ...6, 192]`):             The output channels of the ConvStream module.         fusion_hidden_sizes (`list[int]`,...

[View in documentation](configuration_vitmatte.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_vitmatte.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...tMatte model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_vitmatte.py_docs.md)

### `PreTrainedConfig`

Occurrences: 6

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ...utils.backbo...

[View in documentation](configuration_vitmatte.py_docs.md)

### `VitDet`

Occurrences: 1

Context: ...`None`. Initializing the config with the default `VitDet` backbone.")             backbone_config = CONFIG...

[View in documentation](configuration_vitmatte.py_docs.md)

### `VitDetConfig`

Occurrences: 1

Context: ...rainedConfig` or `dict`, *optional*, defaults to `VitDetConfig()`):             The configuration of the backbon...

[View in documentation](configuration_vitmatte.py_docs.md)

### `VitMatte`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """VitMatte model configuration"""  from typing import Option...

[View in documentation](configuration_vitmatte.py_docs.md)

### `VitMatteConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class VitMatteConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_vitmatte.py_docs.md)

### `VitMatteForImageMatting`

Occurrences: 3

Context: ...nfiguration class to store the configuration of [`VitMatteForImageMatting`]. It is used to     instantiate a ViTMatte model...

[View in documentation](configuration_vitmatte.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...onfigs = {"backbone_config": AutoConfig}      def __init__(         self,         backbone_config: Optional[...

[View in documentation](configuration_vitmatte.py_docs.md)

### `backbone_config`

Occurrences: 16

Context: ...Config`] for more information.      Args:         backbone_config (`PreTrainedConfig` or `dict`, *optional*, defaul...

[View in documentation](configuration_vitmatte.py_docs.md)

### `backbone_kwargs`

Occurrences: 6

Context: ...rom the transformers             library.         backbone_kwargs (`dict`, *optional*):             Keyword argumen...

[View in documentation](configuration_vitmatte.py_docs.md)

### `backbone_model_type`

Occurrences: 2

Context: ...if isinstance(backbone_config, dict):             backbone_model_type = backbone_config.get("model_type")             c...

[View in documentation](configuration_vitmatte.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...Config from ...utils import logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..au...

[View in documentation](configuration_vitmatte.py_docs.md)

### `batch_norm_eps`

Occurrences: 4

Context: ... number of input channels of the decoder.         batch_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_vitmatte.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...e = backbone_config.get("model_type")             config_class = CONFIG_MAPPING[backbone_model_type]            ...

[View in documentation](configuration_vitmatte.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...port verify_backbone_config_arguments from ..auto.configuration_auto import CONFIG_MAPPING, AutoConfig   logger = logg...

[View in documentation](configuration_vitmatte.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_vitmatte.py_docs.md)

### `convstream_hidden_sizes`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         convstream_hidden_sizes (`list[int]`, *optional*, defaults to `[48, 96, 1...

[View in documentation](configuration_vitmatte.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ..._type]             backbone_config = config_class.from_dict(backbone_config)          verify_backbone_config_...

[View in documentation](configuration_vitmatte.py_docs.md)

### `fusion_hidden_sizes`

Occurrences: 4

Context: ...output channels of the ConvStream module.         fusion_hidden_sizes (`list[int]`, *optional*, defaults to `[256, 128,...

[View in documentation](configuration_vitmatte.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class VitMatteConfig(PreTrainedConfig...

[View in documentation](configuration_vitmatte.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...be specified if `backbone_config` is set.         hidden_size (`int`, *optional*, defaults to 384):            ...

[View in documentation](configuration_vitmatte.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...he epsilon used by the batch norm layers.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_vitmatte.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ...utils.backbone_utils import verify_backbo...

[View in documentation](configuration_vitmatte.py_docs.md)

### `model_type`

Occurrences: 2

Context: ... >>> configuration = model.config     ```"""      model_type = "vitmatte"     sub_configs = {"backbone_config"...

[View in documentation](configuration_vitmatte.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...       backbone_config = CONFIG_MAPPING["vitdet"](out_features=["stage4"])         elif isinstance(backbone_conf...

[View in documentation](configuration_vitmatte.py_docs.md)

### `out_indices`

Occurrences: 1

Context: ...hen loading from a checkpoint             e.g. `{'out_indices': (0, 1, 2, 3)}`. Cannot be specified if `backbon...

[View in documentation](configuration_vitmatte.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...onfig     ```"""      model_type = "vitmatte"     sub_configs = {"backbone_config": AutoConfig}      def __init...

[View in documentation](configuration_vitmatte.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...corresponding pretrained weights from the timm or transformers library. If `use_pretrained_backbone`            ...

[View in documentation](configuration_vitmatte.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         con...

[View in documentation](configuration_vitmatte.py_docs.md)

### `typing`

Occurrences: 1

Context: ...License. """VitMatte model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_vitmatte.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 8

Context: ...bone to use when `backbone_config` is `None`. If `use_pretrained_backbone` is `True`, this             will load the corres...

[View in documentation](configuration_vitmatte.py_docs.md)

### `use_timm_backbone`

Occurrences: 6

Context: ... use pretrained weights for the backbone.         use_timm_backbone (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_vitmatte.py_docs.md)

### `verify_backbone_config_arguments`

Occurrences: 2

Context: ...mport logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..auto.configuration_auto import CONFIG_MAPP...

[View in documentation](configuration_vitmatte.py_docs.md)

