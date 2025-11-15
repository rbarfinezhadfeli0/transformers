# Keywords: configuration_textnet.py

**File**: `src/transformers/models/textnet/configuration_textnet.py`
**Keywords extracted**: 32

---

## Keyword Index

### `BackboneConfigMixin`

Occurrences: 2

Context: ...ing from transformers.utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   log...

[View in documentation](configuration_textnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...oding=utf-8 # Copyright 2024 the Fast authors and HuggingFace Inc. team.  All rights reserved. # # Licensed und...

[View in documentation](configuration_textnet.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ... model configuration"""  from transformers import PreTrainedConfig from transformers.utils import logging from trans...

[View in documentation](configuration_textnet.py_docs.md)

### `TextNet`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """TextNet model configuration"""  from transformers import ...

[View in documentation](configuration_textnet.py_docs.md)

### `TextNetBackbone`

Occurrences: 2

Context: ...n     >>> from transformers import TextNetConfig, TextNetBackbone      >>> # Initializing a TextNetConfig     >>> c...

[View in documentation](configuration_textnet.py_docs.md)

### `TextNetConfig`

Occurrences: 5

Context: ...s   logger = logging.get_logger(__name__)   class TextNetConfig(BackboneConfigMixin, PreTrainedConfig):     r""" ...

[View in documentation](configuration_textnet.py_docs.md)

### `TextNext`

Occurrences: 1

Context: ...`TextNextModel`]. It is used to instantiate a     TextNext model according to the specified arguments, defin...

[View in documentation](configuration_textnet.py_docs.md)

### `TextNextModel`

Occurrences: 1

Context: ...iguration class to store the configuration of a [`TextNextModel`]. It is used to instantiate a     TextNext model...

[View in documentation](configuration_textnet.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...g     ```"""      model_type = "textnet"      def __init__(         self,         stem_kernel_size=3,       ...

[View in documentation](configuration_textnet.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...mers.utils import logging from transformers.utils.backbone_utils import BackboneConfigMixin, get_aligned_output_fe...

[View in documentation](configuration_textnet.py_docs.md)

### `batch_norm_eps`

Occurrences: 4

Context: ...mensionality (hidden size) at each stage.         batch_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_textnet.py_docs.md)

### `conv_layer_kernel_sizes`

Occurrences: 7

Context: ...     The size (resolution) of each image.         conv_layer_kernel_sizes (`list[list[list[int]]]`, *optional*):           ...

[View in documentation](configuration_textnet.py_docs.md)

### `conv_layer_strides`

Occurrences: 6

Context: ... 3]], [[3, 3], [3, 1], [1, 3], [3, 3]]]`.         conv_layer_strides (`list[list[int]]`, *optional*):             A li...

[View in documentation](configuration_textnet.py_docs.md)

### `get_aligned_output_features_output_indices`

Occurrences: 2

Context: ....utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   logger = logging.get_logger(__name__)   class T...

[View in documentation](configuration_textnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...output_features_output_indices   logger = logging.get_logger(__name__)   class TextNetConfig(BackboneConfigMix...

[View in documentation](configuration_textnet.py_docs.md)

### `hidden_sizes`

Occurrences: 4

Context: ..., 1, 1, 1], [2, 1, 1, 1], [2, 1, 1, 1]]`.         hidden_sizes (`list[int]`, *optional*, defaults to `[64, 64, 1...

[View in documentation](configuration_textnet.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...nction for the initial convolution layer.         image_size (`tuple[int, int]`, *optional*, defaults to `[640...

[View in documentation](configuration_textnet.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...n used by the batch normalization layers.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_textnet.py_docs.md)

### `logging`

Occurrences: 2

Context: ...t PreTrainedConfig from transformers.utils import logging from transformers.utils.backbone_utils import Bac...

[View in documentation](configuration_textnet.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "textnet"      def __init__(         self,     ...

[View in documentation](configuration_textnet.py_docs.md)

### `out_features`

Occurrences: 6

Context: ...zer for initializing all weight matrices.         out_features (`list[str]`, *optional*):             If used as...

[View in documentation](configuration_textnet.py_docs.md)

### `out_indices`

Occurrences: 6

Context: ... on how many stages the model has). If unset and `out_indices` is set, will default to the             correspo...

[View in documentation](configuration_textnet.py_docs.md)

### `stage_names`

Occurrences: 3

Context: ...yer in self.conv_layer_kernel_sizes]         self.stage_names = ["stem"] + [f"stage{idx}" for idx in range(1, 5...

[View in documentation](configuration_textnet.py_docs.md)

### `stem_act_func`

Occurrences: 4

Context: ...in out for the initial convolution layer.         stem_act_func (`str`, *optional*, defaults to `"relu"`):       ...

[View in documentation](configuration_textnet.py_docs.md)

### `stem_kernel_size`

Occurrences: 4

Context: ...ig`]     for more information.      Args:         stem_kernel_size (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_textnet.py_docs.md)

### `stem_num_channels`

Occurrences: 4

Context: ...stride for the initial convolution layer.         stem_num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_textnet.py_docs.md)

### `stem_out_channels`

Occurrences: 4

Context: ... input for the initial convolution layer.         stem_out_channels (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_textnet.py_docs.md)

### `stem_stride`

Occurrences: 4

Context: ...l size for the initial convolution layer.         stem_stride (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_textnet.py_docs.md)

### `transformers`

Occurrences: 4

Context: ... License. """TextNet model configuration"""  from transformers import PreTrainedConfig from transformers.utils i...

[View in documentation](configuration_textnet.py_docs.md)

### `transformers.utils`

Occurrences: 2

Context: ..."  from transformers import PreTrainedConfig from transformers.utils import logging from transformers.utils.backbone_u...

[View in documentation](configuration_textnet.py_docs.md)

### `transformers.utils.backbone_utils`

Occurrences: 1

Context: ...onfig from transformers.utils import logging from transformers.utils.backbone_utils import BackboneConfigMixin, get_aligned_output_fe...

[View in documentation](configuration_textnet.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         out...

[View in documentation](configuration_textnet.py_docs.md)

