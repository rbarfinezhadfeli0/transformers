# Keywords: configuration_superglue.py

**File**: `src/transformers/models/superglue/configuration_superglue.py`
**Keywords extracted**: 36

---

## Keyword Index

### `AutoConfig`

Occurrences: 3

Context: ...import logging from ..auto import CONFIG_MAPPING, AutoConfig   if TYPE_CHECKING:     from ..superpoint import ...

[View in documentation](configuration_superglue.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...g from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   if TYPE_CHECKING:     from ..superp...

[View in documentation](configuration_superglue.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](configuration_superglue.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...ING, Optional  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ..auto import C...

[View in documentation](configuration_superglue.py_docs.md)

### `SuperGlue`

Occurrences: 3

Context: ...SuperGlueModel`]. It is used to instantiate a     SuperGlue model according to the specified arguments, defin...

[View in documentation](configuration_superglue.py_docs.md)

### `SuperGlueConfig`

Occurrences: 4

Context: ...ig  logger = logging.get_logger(__name__)   class SuperGlueConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_superglue.py_docs.md)

### `SuperGlueModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`SuperGlueModel`]. It is used to instantiate a     SuperGlue mode...

[View in documentation](configuration_superglue.py_docs.md)

### `SuperPointConfig`

Occurrences: 3

Context: ...   if TYPE_CHECKING:     from ..superpoint import SuperPointConfig  logger = logging.get_logger(__name__)   class Su...

[View in documentation](configuration_superglue.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...limitations under the License. from typing import TYPE_CHECKING, Optional  from ...configuration_utils import Pre...

[View in documentation](configuration_superglue.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...type in self.gnn_layers_types):             raise ValueError("All gnn_layers_types must be either 'self' or 'c...

[View in documentation](configuration_superglue.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...{"keypoint_detector_config": AutoConfig}      def __init__(         self,         keypoint_detector_config: ...

[View in documentation](configuration_superglue.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...nitializer_range = initializer_range         self.attention_probs_dropout_prob = 0         self.is_decoder = False          supe...

[View in documentation](configuration_superglue.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...om typing import TYPE_CHECKING, Optional  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_superglue.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...erpoint import SuperPointConfig  logger = logging.get_logger(__name__)   class SuperGlueConfig(PreTrainedConfi...

[View in documentation](configuration_superglue.py_docs.md)

### `gnn_layers_types`

Occurrences: 10

Context: ...The sizes of the keypoint encoder layers.         gnn_layers_types (`list[str]`, *optional*, defaults to `['self', '...

[View in documentation](configuration_superglue.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...t or dictionary of the keypoint detector.         hidden_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_superglue.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...0.0):             The matching threshold.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_superglue.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...elf.attention_probs_dropout_prob = 0         self.is_decoder = False          super().__init__(**kwargs)   __a...

[View in documentation](configuration_superglue.py_docs.md)

### `keypoint_detector_config`

Occurrences: 13

Context: ...Config`] for more information.      Args:         keypoint_detector_config (`Union[AutoConfig, dict]`,  *optional*, defaults...

[View in documentation](configuration_superglue.py_docs.md)

### `keypoint_encoder_sizes`

Occurrences: 7

Context: ...        The dimension of the descriptors.         keypoint_encoder_sizes (`list[int]`, *optional*, defaults to `[32, 64, 1...

[View in documentation](configuration_superglue.py_docs.md)

### `layer_type`

Occurrences: 2

Context: ...s are either 'self' or 'cross'         if not all(layer_type in ["self", "cross"] for layer_type in self.gnn_l...

[View in documentation](configuration_superglue.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   i...

[View in documentation](configuration_superglue.py_docs.md)

### `matching_threshold`

Occurrences: 4

Context: ...       The number of Sinkhorn iterations.         matching_threshold (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_superglue.py_docs.md)

### `model_type`

Occurrences: 4

Context: ...iguration = model.config         ```     """      model_type = "superglue"     sub_configs = {"keypoint_detect...

[View in documentation](configuration_superglue.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...layers. Must be either 'self' or 'cross'.         num_attention_heads (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_superglue.py_docs.md)

### `sinkhorn_iterations`

Occurrences: 4

Context: ...   The number of heads in the GNN layers.         sinkhorn_iterations (`int`, *optional*, defaults to 100):            ...

[View in documentation](configuration_superglue.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...    ```     """      model_type = "superglue"     sub_configs = {"keypoint_detector_config": AutoConfig}      d...

[View in documentation](configuration_superglue.py_docs.md)

### `superglue_indoor`

Occurrences: 2

Context: ...o that of the SuperGlue     [magic-leap-community/superglue_indoor](https://huggingface.co/magic-leap-community/supe...

[View in documentation](configuration_superglue.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...     Examples:         ```python         >>> from transformers import SuperGlueConfig, SuperGlueModel          >...

[View in documentation](configuration_superglue.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.      Exampl...

[View in documentation](configuration_superglue.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import TYPE_CHECKING, Optional  from ...configura...

[View in documentation](configuration_superglue.py_docs.md)

### `zero`

Occurrences: 1

Context: ...dden_size % num_attention_heads is different from zero")          self.keypoint_encoder_sizes = (       ...

[View in documentation](configuration_superglue.py_docs.md)

