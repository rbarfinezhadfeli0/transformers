# Keywords: configuration_pixtral.py

**File**: `src/transformers/models/pixtral/configuration_pixtral.py`
**Keywords extracted**: 34

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 HuggingFace Inc. team. All rights reserved. # Licensed under ...

[View in documentation](configuration_pixtral.py_docs.md)

### `Optional`

Occurrences: 12

Context: ...ixtral model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_pixtral.py_docs.md)

### `PixtralVisionConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class PixtralVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_pixtral.py_docs.md)

### `PixtralVisionModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`PixtralVisionModel`]. It is used to instantiate an     Pixtral visio...

[View in documentation](configuration_pixtral.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_pixtral.py_docs.md)

### `RopeParameters`

Occurrences: 5

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_pixtral.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...g     ```"""      model_type = "pixtral"      def __init__(         self,         hidden_size: Optional[int]...

[View in documentation](configuration_pixtral.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...ation function used in the hidden layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_pixtral.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_pixtral.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class PixtralVisionConfig(PreTrainedC...

[View in documentation](configuration_pixtral.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ...        self.hidden_act = hidden_act         self.head_dim = hidden_size // num_attention_heads         self...

[View in documentation](configuration_pixtral.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...):             Size of the image patches.         hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_pixtral.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_pixtral.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...er of input channels in the input images.         image_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_pixtral.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ptional*):             The RopeParameters         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_pixtral.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_pixtral.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class P...

[View in documentation](configuration_pixtral.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "pixtral"      def __init__(         self,     ...

[View in documentation](configuration_pixtral.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_pixtral.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_pixtral.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...tention heads in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_pixtral.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_pixtral.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...       Max dimension of the input images.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_pixtral.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_pixtral.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...out probability for the attention layers.         rope_parameters (`RopeParameters`, *optional*):             The R...

[View in documentation](configuration_pixtral.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...r_range = initializer_range         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_pixtral.py_docs.md)

### `rope_theta`

Occurrences: 4

Context: ... of rotary position embeddings parameters         rope_theta = kwargs.get("rope_theta", 10000.0)         stand...

[View in documentation](configuration_pixtral.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_pixtral.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...trices.      Example:      ```python     >>> from transformers import PixtralVisionModel, PixtralVisionConfig   ...

[View in documentation](configuration_pixtral.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.      Exampl...

[View in documentation](configuration_pixtral.py_docs.md)

### `typing`

Occurrences: 1

Context: ... License. """Pixtral model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_pixtral.py_docs.md)

