# Keywords: configuration_colqwen2.py

**File**: `src/transformers/models/colqwen2/configuration_colqwen2.py`
**Keywords extracted**: 25

---

## Keyword Index

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...g from ...utils import logging from ..auto import CONFIG_MAPPING   logger = logging.get_logger(__name__)   class C...

[View in documentation](configuration_colqwen2.py_docs.md)

### `ColPali`

Occurrences: 1

Context: ...hitecture following the methodology     from the "ColPali: Efficient Document Retrieval with Vision Languag...

[View in documentation](configuration_colqwen2.py_docs.md)

### `ColQwen2Config`

Occurrences: 4

Context: ...G   logger = logging.get_logger(__name__)   class ColQwen2Config(PreTrainedConfig):     r"""     Configuration cla...

[View in documentation](configuration_colqwen2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](configuration_colqwen2.py_docs.md)

### `KeyError`

Occurrences: 1

Context: ...el_type" not in vlm_config:                 raise KeyError(                     "The `model_type` key is mis...

[View in documentation](configuration_colqwen2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 9

Context: ...ng import Any  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ..auto import C...

[View in documentation](configuration_colqwen2.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...(vlm_config, PreTrainedConfig):             raise TypeError(                 f"Invalid type for `vlm_config`....

[View in documentation](configuration_colqwen2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... Any] = {"vlm_config": PreTrainedConfig}      def __init__(         self,         vlm_config=None,         e...

[View in documentation](configuration_colqwen2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...y import deepcopy from typing import Any  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_colqwen2.py_docs.md)

### `copy`

Occurrences: 2

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](configuration_colqwen2.py_docs.md)

### `deepcopy`

Occurrences: 2

Context: ...limitations under the License.   from copy import deepcopy from typing import Any  from ...configuration_uti...

[View in documentation](configuration_colqwen2.py_docs.md)

### `embedding_dim`

Occurrences: 4

Context: ... Configuration of the VLM backbone model.         embedding_dim (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_colqwen2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...m ..auto import CONFIG_MAPPING   logger = logging.get_logger(__name__)   class ColQwen2Config(PreTrainedConfig...

[View in documentation](configuration_colqwen2.py_docs.md)

### `get_text_config`

Occurrences: 2

Context: ...range         super().__init__(**kwargs)      def get_text_config(self, *args, **kwargs) -> PreTrainedConfig:      ...

[View in documentation](configuration_colqwen2.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...-vector embeddings produced by the model.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_colqwen2.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ..auto import CONFIG_MAPPING   logger = logg...

[View in documentation](configuration_colqwen2.py_docs.md)

### `model_type`

Occurrences: 4

Context: ...ColQwen2ForRetrieval(config)     ```     """      model_type = "colqwen2"     sub_configs: dict[str, Any] = {"...

[View in documentation](configuration_colqwen2.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...     ```     """      model_type = "colqwen2"     sub_configs: dict[str, Any] = {"vlm_config": PreTrainedConfig...

[View in documentation](configuration_colqwen2.py_docs.md)

### `transformers.models.colqwen2`

Occurrences: 1

Context: ...ht matrices.     Example:      ```python     from transformers.models.colqwen2 import ColQwen2Config, ColQwen2ForRetrieval      ...

[View in documentation](configuration_colqwen2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.     Example...

[View in documentation](configuration_colqwen2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...der the License.   from copy import deepcopy from typing import Any  from ...configuration_utils import Pr...

[View in documentation](configuration_colqwen2.py_docs.md)

### `vlm_config`

Occurrences: 21

Context: ...Config`] for more information.      Args:         vlm_config (`PreTrainedConfig`, *optional*):             Con...

[View in documentation](configuration_colqwen2.py_docs.md)

