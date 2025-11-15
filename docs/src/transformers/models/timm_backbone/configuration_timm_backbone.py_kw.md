# Keywords: configuration_timm_backbone.py

**File**: `src/transformers/models/timm_backbone/configuration_timm_backbone.py`
**Keywords extracted**: 19

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_timm_backbone.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...one models"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_timm_backbone.py_docs.md)

### `SyncBatchNorm`

Occurrences: 1

Context: ...se`):             Converts all `BatchNorm2d` and `SyncBatchNorm` layers of provided module into `FrozenBatchNorm2...

[View in documentation](configuration_timm_backbone.py_docs.md)

### `TimmBackbone`

Occurrences: 3

Context: ... to store the configuration for a timm backbone [`TimmBackbone`].      It is used to instantiate a timm backbone...

[View in documentation](configuration_timm_backbone.py_docs.md)

### `TimmBackboneConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class TimmBackboneConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_timm_backbone.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   """      model_type = "timm_backbone"      def __init__(         self,         backbone=None,         num...

[View in documentation](configuration_timm_backbone.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... """Configuration for Backbone models"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_timm_backbone.py_docs.md)

### `features_only`

Occurrences: 4

Context: ...            The number of input channels.         features_only (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_timm_backbone.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class TimmBackboneConfig(PreTrainedCo...

[View in documentation](configuration_timm_backbone.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class T...

[View in documentation](configuration_timm_backbone.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...configuration = model.config     ```     """      model_type = "timm_backbone"      def __init__(         self...

[View in documentation](configuration_timm_backbone.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...             The timm checkpoint to load.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_timm_backbone.py_docs.md)

### `out_indices`

Occurrences: 5

Context: ...    Whether to use a pretrained backbone.         out_indices (`list[int]`, *optional*):             If used as...

[View in documentation](configuration_timm_backbone.py_docs.md)

### `timm_backbone`

Occurrences: 1

Context: ...= model.config     ```     """      model_type = "timm_backbone"      def __init__(         self,         backbon...

[View in documentation](configuration_timm_backbone.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...Norm2d`.      Example:     ```python     >>> from transformers import TimmBackboneConfig, TimmBackbone      >>> ...

[View in documentation](configuration_timm_backbone.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 4

Context: ...put only the features or also the logits.         use_pretrained_backbone (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_timm_backbone.py_docs.md)

### `use_timm_backbone`

Occurrences: 1

Context: ...d_backbone = use_pretrained_backbone         self.use_timm_backbone = True         self.out_indices = out_indices if ...

[View in documentation](configuration_timm_backbone.py_docs.md)

