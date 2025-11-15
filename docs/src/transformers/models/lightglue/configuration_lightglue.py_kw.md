# Keywords: configuration_lightglue.py

**File**: `src/transformers/models/lightglue/configuration_lightglue.py`
**Keywords extracted**: 41

---

## Keyword Index

### `AutoConfig`

Occurrences: 4

Context: ...eTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig from ..superpoint import SuperPointConfig   class...

[View in documentation](configuration_lightglue.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 5

Context: ..._utils import PreTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig from ..superpoint import SuperPointCo...

[View in documentation](configuration_lightglue.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](configuration_lightglue.py_docs.md)

### `LightGlue`

Occurrences: 5

Context: ...ypointMatching`]. It is used to     instantiate a LightGlue model according to the specified arguments, defin...

[View in documentation](configuration_lightglue.py_docs.md)

### `LightGlueConfig`

Occurrences: 4

Context: ...from ..superpoint import SuperPointConfig   class LightGlueConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_lightglue.py_docs.md)

### `LightGlueForKeypointMatching`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`LightGlueForKeypointMatching`]. It is used to     instantiate a LightGlue mode...

[View in documentation](configuration_lightglue.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...the License.   from ...configuration_utils import PreTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig fro...

[View in documentation](configuration_lightglue.py_docs.md)

### `SuperPoint`

Occurrences: 3

Context: ...to trust remote code when using other models than SuperPoint as keypoint detector.      Examples:         ```p...

[View in documentation](configuration_lightglue.py_docs.md)

### `SuperPointConfig`

Occurrences: 3

Context: ...NFIG_MAPPING, AutoConfig from ..superpoint import SuperPointConfig   class LightGlueConfig(PreTrainedConfig):     r"...

[View in documentation](configuration_lightglue.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...dim % num_attention_heads != 0:             raise ValueError("descriptor_dim % num_heads is different from zer...

[View in documentation](configuration_lightglue.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...{"keypoint_detector_config": AutoConfig}      def __init__(         self,         keypoint_detector_config: ...

[View in documentation](configuration_lightglue.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         attention_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_lightglue.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...function to be used in the hidden layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_lightglue.py_docs.md)

### `attn_implementation`

Occurrences: 2

Context: ...(                     **keypoint_detector_config, attn_implementation="eager"                 )          if keypoint_de...

[View in documentation](configuration_lightglue.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ns and # limitations under the License.   from ...configuration_utils import PreTrainedConfig from ..auto import CONFIG...

[View in documentation](configuration_lightglue.py_docs.md)

### `depth_confidence`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         depth_confidence (`float`, *optional*, defaults to 0.95):         ...

[View in documentation](configuration_lightglue.py_docs.md)

### `descriptor_dim`

Occurrences: 8

Context: ...t or dictionary of the keypoint detector.         descriptor_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_lightglue.py_docs.md)

### `filter_threshold`

Occurrences: 4

Context: ...confidence threshold used to prune points         filter_threshold (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_lightglue.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...            keypoint_detector_config = AutoConfig.from_pretrained(                     keypoint_detector_config["_n...

[View in documentation](configuration_lightglue.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_lightglue.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...r_config = keypoint_detector_config          self.hidden_size = descriptor_dim         self.intermediate_size =...

[View in documentation](configuration_lightglue.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...nfidence threshold used to filter matches         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_lightglue.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...   self.hidden_size = descriptor_dim         self.intermediate_size = descriptor_dim * 2         self.hidden_act = hi...

[View in documentation](configuration_lightglue.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_lightglue.py_docs.md)

### `keypoint_detector_config`

Occurrences: 16

Context: ...Config`] for more information.      Args:         keypoint_detector_config (`Union[AutoConfig, dict]`,  *optional*, defaults...

[View in documentation](configuration_lightglue.py_docs.md)

### `lightglue_superpoint`

Occurrences: 2

Context: ...nfiguration to that of the LightGlue     [ETH-CVG/lightglue_superpoint](https://huggingface.co/ETH-CVG/lightglue_superpo...

[View in documentation](configuration_lightglue.py_docs.md)

### `model_type`

Occurrences: 5

Context: ...iguration = model.config         ```     """      model_type = "lightglue"     sub_configs = {"keypoint_detect...

[View in documentation](configuration_lightglue.py_docs.md)

### `modular_lightglue`

Occurrences: 2

Context: ... generated from src/transformers/models/lightglue/modular_lightglue.py. #               Do NOT edit this file manuall...

[View in documentation](configuration_lightglue.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...umber of self and cross attention layers.         num_attention_heads (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_lightglue.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...0:             raise ValueError("descriptor_dim % num_heads is different from zero")          self.descriptor...

[View in documentation](configuration_lightglue.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...        The dimension of the descriptors.         num_hidden_layers (`int`, *optional*, defaults to 9):             T...

[View in documentation](configuration_lightglue.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...ber of heads in the multi-head attention.         num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](configuration_lightglue.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...    ```     """      model_type = "lightglue"     sub_configs = {"keypoint_detector_config": AutoConfig}      d...

[View in documentation](configuration_lightglue.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...   This file was automatically generated from src/transformers/models/lightglue/modular_lightglue.py. #         ...

[View in documentation](configuration_lightglue.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         hid...

[View in documentation](configuration_lightglue.py_docs.md)

### `trust_remote_code`

Occurrences: 7

Context: ... projection layers during self-attention.         trust_remote_code (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_lightglue.py_docs.md)

### `width_confidence`

Occurrences: 4

Context: ... threshold used to perform early stopping         width_confidence (`float`, *optional*, defaults to 0.99):         ...

[View in documentation](configuration_lightglue.py_docs.md)

### `zero`

Occurrences: 1

Context: ...ror("descriptor_dim % num_heads is different from zero")          self.descriptor_dim = descriptor_dim  ...

[View in documentation](configuration_lightglue.py_docs.md)

