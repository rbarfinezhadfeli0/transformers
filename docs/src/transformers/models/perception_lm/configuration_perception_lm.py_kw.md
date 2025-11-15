# Keywords: configuration_perception_lm.py

**File**: `src/transformers/models/perception_lm/configuration_perception_lm.py`
**Keywords extracted**: 27

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...import logging from ..auto import CONFIG_MAPPING, AutoConfig from ..timm_wrapper.configuration_timm_wrapper im...

[View in documentation](configuration_perception_lm.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...g from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig from ..timm_wrapper.configuration_tim...

[View in documentation](configuration_perception_lm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...f-8 # Copyright 2025 Meta Platforms, Inc. and the HuggingFace Inc. team. All rights reserved. # Licensed under ...

[View in documentation](configuration_perception_lm.py_docs.md)

### `LlamaConfig`

Occurrences: 1

Context: ...reTrainedConfig, dict]`, *optional*, defaults to `LlamaConfig()`):             The config object or dictionary ...

[View in documentation](configuration_perception_lm.py_docs.md)

### `PerceptionLMConfig`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class PerceptionLMConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_perception_lm.py_docs.md)

### `PreTrainedConfig`

Occurrences: 5

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ..auto import C...

[View in documentation](configuration_perception_lm.py_docs.md)

### `TimmWrapperConfig`

Occurrences: 7

Context: ... ..timm_wrapper.configuration_timm_wrapper import TimmWrapperConfig   logger = logging.get_logger(__name__)   class P...

[View in documentation](configuration_perception_lm.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...fig, "vision_config": TimmWrapperConfig}      def __init__(         self,         vision_config=None,       ...

[View in documentation](configuration_perception_lm.py_docs.md)

### `configuration_timm_wrapper`

Occurrences: 1

Context: ...rt CONFIG_MAPPING, AutoConfig from ..timm_wrapper.configuration_timm_wrapper import TimmWrapperConfig   logger = logging.get_l...

[View in documentation](configuration_perception_lm.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: .... """PerceptionLM model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_perception_lm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...apper import TimmWrapperConfig   logger = logging.get_logger(__name__)   class PerceptionLMConfig(PreTrainedCo...

[View in documentation](configuration_perception_lm.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...g ratio used in the multimodal projector.         image_token_id (`int`, *optional*, defaults to 128002):         ...

[View in documentation](configuration_perception_lm.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig fro...

[View in documentation](configuration_perception_lm.py_docs.md)

### `model_type`

Occurrences: 4

Context: ...en index to encode the video prompt.     """      model_type = "perception_lm"     sub_configs = {"text_config...

[View in documentation](configuration_perception_lm.py_docs.md)

### `perception_lm`

Occurrences: 1

Context: ...code the video prompt.     """      model_type = "perception_lm"     sub_configs = {"text_config": AutoConfig, "v...

[View in documentation](configuration_perception_lm.py_docs.md)

### `projector_pooling_ratio`

Occurrences: 4

Context: ...e CLS token embedding from vision output.         projector_pooling_ratio (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_perception_lm.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...pt.     """      model_type = "perception_lm"     sub_configs = {"text_config": AutoConfig, "vision_config": Ti...

[View in documentation](configuration_perception_lm.py_docs.md)

### `text_config`

Occurrences: 13

Context: ...ect or dictionary of the vision backbone.         text_config (`Union[PreTrainedConfig, dict]`, *optional*, def...

[View in documentation](configuration_perception_lm.py_docs.md)

### `timm_wrapper`

Occurrences: 1

Context: ...m ..auto import CONFIG_MAPPING, AutoConfig from ..timm_wrapper.configuration_timm_wrapper import TimmWrapperConf...

[View in documentation](configuration_perception_lm.py_docs.md)

### `video_token_id`

Occurrences: 4

Context: ...e token index to encode the image prompt.         video_token_id (`int`, *optional*, defaults to 128003):         ...

[View in documentation](configuration_perception_lm.py_docs.md)

### `vision`

Occurrences: 3

Context: ...           The config object or dictionary of the vision backbone.         text_config (`Union[PreTrainedC...

[View in documentation](configuration_perception_lm.py_docs.md)

### `vision_config`

Occurrences: 11

Context: ...Config`] for more information.      Args:         vision_config (`Union[TimmWrapperConfig, dict]`, *optional*, de...

[View in documentation](configuration_perception_lm.py_docs.md)

### `vision_use_cls_token`

Occurrences: 4

Context: ...bject or dictionary of the text backbone.         vision_use_cls_token (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_perception_lm.py_docs.md)

