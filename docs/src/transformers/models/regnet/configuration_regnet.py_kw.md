# Keywords: configuration_regnet.py

**File**: `src/transformers/models/regnet/configuration_regnet.py`
**Keywords extracted**: 25

---

## Keyword Index

### `BottleNeck`

Occurrences: 1

Context: ... either `"x" or `"y"`. An `x` layer is a ResNet's BottleNeck layer with             `reduction` fixed to `1`. ...

[View in documentation](configuration_regnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...f-8 # Copyright 2022 Meta Platforms, Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_regnet.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_regnet.py_docs.md)

### `RegNet`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """RegNet model configuration"""  from ...configuration_uti...

[View in documentation](configuration_regnet.py_docs.md)

### `RegNetConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class RegNetConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_regnet.py_docs.md)

### `RegNetModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`RegNetModel`]. It is used to instantiate a RegNet     model a...

[View in documentation](configuration_regnet.py_docs.md)

### `ResNet`

Occurrences: 1

Context: ...it can be either `"x" or `"y"`. An `x` layer is a ResNet's BottleNeck layer with             `reduction` f...

[View in documentation](configuration_regnet.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...r_type not in self.layer_types:             raise ValueError(f"layer_type={layer_type} is not one of {','.join...

[View in documentation](configuration_regnet.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... = "regnet"     layer_types = ["x", "y"]      def __init__(         self,         num_channels=3,         em...

[View in documentation](configuration_regnet.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...icense. """RegNet model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_regnet.py_docs.md)

### `downsample_in_first_stage`

Occurrences: 2

Context: ...d `"gelu_new"`             are supported.         downsample_in_first_stage (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_regnet.py_docs.md)

### `embedding_size`

Occurrences: 4

Context: ...            The number of input channels.         embedding_size (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_regnet.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...ck. If string, `"gelu"`, `"relu"`, `"selu"` and `"gelu_new"`             are supported.         downsample_i...

[View in documentation](configuration_regnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class RegNetConfig(PreTrainedConfig):...

[View in documentation](configuration_regnet.py_docs.md)

### `groups_width`

Occurrences: 3

Context: ...512, 1088],         depths=[2, 6, 12, 2],         groups_width=64,         layer_type="y",         hidden_act="r...

[View in documentation](configuration_regnet.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ion of how these layers were constructed.         hidden_act (`str`, *optional*, defaults to `"relu"`):       ...

[View in documentation](configuration_regnet.py_docs.md)

### `hidden_sizes`

Occurrences: 4

Context: ...ty (hidden size) for the embedding layer.         hidden_sizes (`list[int]`, *optional*, defaults to `[256, 512,...

[View in documentation](configuration_regnet.py_docs.md)

### `layer_type`

Occurrences: 7

Context: ... Depth (number of layers) for each stage.         layer_type (`str`, *optional*, defaults to `"y"`):          ...

[View in documentation](configuration_regnet.py_docs.md)

### `layer_types`

Occurrences: 3

Context: ...ig     ```     """      model_type = "regnet"     layer_types = ["x", "y"]      def __init__(         self,    ...

[View in documentation](configuration_regnet.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class R...

[View in documentation](configuration_regnet.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...configuration = model.config     ```     """      model_type = "regnet"     layer_types = ["x", "y"]      def ...

[View in documentation](configuration_regnet.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...Config`] for more information.      Args:         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_regnet.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...e` of 2.      Example:     ```python     >>> from transformers import RegNetConfig, RegNetModel      >>> # Initi...

[View in documentation](configuration_regnet.py_docs.md)

