# Keywords: configuration_colpali.py

**File**: `src/transformers/models/colpali/configuration_colpali.py`
**Keywords extracted**: 27

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...eTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.getLogger(__name__)   class Co...

[View in documentation](configuration_colpali.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 5

Context: ..._utils import PreTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.getLogger(__name__...

[View in documentation](configuration_colpali.py_docs.md)

### `ColPali`

Occurrences: 3

Context: ...rmissions and # limitations under the License. """ColPali model configuration"""  import logging from copy ...

[View in documentation](configuration_colpali.py_docs.md)

### `ColPaliConfig`

Occurrences: 4

Context: ...ig   logger = logging.getLogger(__name__)   class ColPaliConfig(PreTrainedConfig):     r"""     Configuration cla...

[View in documentation](configuration_colpali.py_docs.md)

### `ColPaliForRetrieval`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`ColPaliForRetrieval`]. It is used to instantiate an instance     of `...

[View in documentation](configuration_colpali.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](configuration_colpali.py_docs.md)

### `KeyError`

Occurrences: 1

Context: ...el_type" not in vlm_config:                 raise KeyError(                     "The `model_type` key is mis...

[View in documentation](configuration_colpali.py_docs.md)

### `PaliGemma`

Occurrences: 2

Context: ... where the VLM backbone is set to the     default PaliGemma configuration, i.e the one from [vidore/colpali-v...

[View in documentation](configuration_colpali.py_docs.md)

### `PaliGemmaConfig`

Occurrences: 1

Context: ...g` is `None`. Initializing `vlm_config` with the `PaliGemmaConfig` with default values."             )         elif...

[View in documentation](configuration_colpali.py_docs.md)

### `PreTrainedConfig`

Occurrences: 9

Context: ...port deepcopy  from ...configuration_utils import PreTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   l...

[View in documentation](configuration_colpali.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...(vlm_config, PreTrainedConfig):             raise TypeError(                 f"Invalid type for `vlm_config`....

[View in documentation](configuration_colpali.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...pe"] not in CONFIG_MAPPING:                 raise ValueError(                     f"The model type `{vlm_confi...

[View in documentation](configuration_colpali.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...rainedConfig, "text_config": AutoConfig}      def __init__(         self,         vlm_config=None,         t...

[View in documentation](configuration_colpali.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...import logging from copy import deepcopy  from ...configuration_utils import PreTrainedConfig from ..auto import CONFIG...

[View in documentation](configuration_colpali.py_docs.md)

### `constructor`

Occurrences: 1

Context: ... the corresponding VLM configuration to the class constructor.      Configuration objects inherit from [`PreTra...

[View in documentation](configuration_colpali.py_docs.md)

### `copy`

Occurrences: 2

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](configuration_colpali.py_docs.md)

### `deepcopy`

Occurrences: 2

Context: ...configuration"""  import logging from copy import deepcopy  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_colpali.py_docs.md)

### `embedding_dim`

Occurrences: 4

Context: ...ttribute of the `vlm_config` if provided.         embedding_dim (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_colpali.py_docs.md)

### `logging`

Occurrences: 2

Context: ...icense. """ColPali model configuration"""  import logging from copy import deepcopy  from ...configuration_...

[View in documentation](configuration_colpali.py_docs.md)

### `model_type`

Occurrences: 9

Context: ... ColPaliForRetrieval(config)     ```     """      model_type = "colpali"     sub_configs = {"vlm_config": PreT...

[View in documentation](configuration_colpali.py_docs.md)

### `name`

Occurrences: 2

Context: ...1.2).      Note that contrarily to what the class name suggests (actually the name refers to the ColPali...

[View in documentation](configuration_colpali.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...)     ```     """      model_type = "colpali"     sub_configs = {"vlm_config": PreTrainedConfig, "text_config":...

[View in documentation](configuration_colpali.py_docs.md)

### `text_config`

Occurrences: 14

Context: ... Configuration of the VLM backbone model.         text_config (`PreTrainedConfig`, *optional*):             Con...

[View in documentation](configuration_colpali.py_docs.md)

### `transformers.models.colpali`

Occurrences: 1

Context: ... the model.      Example:      ```python     from transformers.models.colpali import ColPaliConfig, ColPaliForRetrieval      co...

[View in documentation](configuration_colpali.py_docs.md)

### `vlm_config`

Occurrences: 24

Context: ...Config`] for more information.      Args:         vlm_config (`PreTrainedConfig`, *optional*):             Con...

[View in documentation](configuration_colpali.py_docs.md)

