# Keywords: configuration_lfm2_vl.py

**File**: `src/transformers/models/lfm2_vl/configuration_lfm2_vl.py`
**Keywords extracted**: 22

---

## Keyword Index

### `AutoConfig`

Occurrences: 5

Context: ...import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class L...

[View in documentation](configuration_lfm2_vl.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 5

Context: ...g from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_lfm2_vl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_lfm2_vl.py_docs.md)

### `Lfm2VlConfig`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class Lfm2VlConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_lfm2_vl.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...-VL model."""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ..auto import C...

[View in documentation](configuration_lfm2_vl.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch LFM2-VL model."""  from ...configuration_utils im...

[View in documentation](configuration_lfm2_vl.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...AutoConfig, "vision_config": AutoConfig}      def __init__(         self,         vision_config=None,       ...

[View in documentation](configuration_lfm2_vl.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...he License. """PyTorch LFM2-VL model."""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_lfm2_vl.py_docs.md)

### `downsample_factor`

Occurrences: 5

Context: ... to use bias in the multimodal projector.         downsample_factor (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_lfm2_vl.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class Lfm2VlConfig(PreTrainedConfig):...

[View in documentation](configuration_lfm2_vl.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...bject or dictionary of the text backbone.         image_token_id (`int`, *optional*, defaults to 396):            ...

[View in documentation](configuration_lfm2_vl.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   l...

[View in documentation](configuration_lfm2_vl.py_docs.md)

### `model_type`

Occurrences: 7

Context: ...actor factor of the vision backbone.     """      model_type = "lfm2_vl"     sub_configs = {"text_config": Aut...

[View in documentation](configuration_lfm2_vl.py_docs.md)

### `projector_bias`

Occurrences: 4

Context: ... hidden size of the multimodal projector.         projector_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_lfm2_vl.py_docs.md)

### `projector_hidden_act`

Occurrences: 4

Context: ...e token index to encode the image prompt.         projector_hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_lfm2_vl.py_docs.md)

### `projector_hidden_size`

Occurrences: 4

Context: ...unction used by the multimodal projector.         projector_hidden_size (`int`, *optional*, defaults to 2560):           ...

[View in documentation](configuration_lfm2_vl.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...backbone.     """      model_type = "lfm2_vl"     sub_configs = {"text_config": AutoConfig, "vision_config": Au...

[View in documentation](configuration_lfm2_vl.py_docs.md)

### `text_config`

Occurrences: 13

Context: ...ect or dictionary of the vision backbone.         text_config (`AutoConfig | dict`, *optional*, defaults to `Lf...

[View in documentation](configuration_lfm2_vl.py_docs.md)

### `vision_config`

Occurrences: 13

Context: ...Config`] for more information.      Args:         vision_config (`AutoConfig | dict`,  *optional*, defaults to `S...

[View in documentation](configuration_lfm2_vl.py_docs.md)

