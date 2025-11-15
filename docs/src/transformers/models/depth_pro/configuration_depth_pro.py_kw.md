# Keywords: configuration_depth_pro.py

**File**: `src/transformers/models/depth_pro/configuration_depth_pro.py`
**Keywords extracted**: 46

---

## Keyword Index

### `AutoConfig`

Occurrences: 4

Context: ... ..auto.configuration_auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class D...

[View in documentation](configuration_depth_pro.py_docs.md)

### `AutoModel`

Occurrences: 3

Context: ... image encoder model, which is loaded using the [`AutoModel`] API.             By default, Dinov2 model is us...

[View in documentation](configuration_depth_pro.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 4

Context: ...ort logging from ..auto.configuration_auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_depth_pro.py_docs.md)

### `DepthPro`

Occurrences: 8

Context: ...rmissions and # limitations under the License. """DepthPro model configuration"""  from copy import deepcopy...

[View in documentation](configuration_depth_pro.py_docs.md)

### `DepthProConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class DepthProConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_depth_pro.py_docs.md)

### `DepthProFovModel`

Occurrences: 2

Context: ...defaults to `False`):             Whether to use `DepthProFovModel` to generate the field of view.         num_fov_h...

[View in documentation](configuration_depth_pro.py_docs.md)

### `DepthProModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`DepthProModel`]. It is used to instantiate a     DepthPro model...

[View in documentation](configuration_depth_pro.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](configuration_depth_pro.py_docs.md)

### `KeyError`

Occurrences: 1

Context: ...ype" not in sub_config:                     raise KeyError(                         f"The `model_type` key i...

[View in documentation](configuration_depth_pro.py_docs.md)

### `PreTrainedConfig`

Occurrences: 9

Context: ...port deepcopy  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ..auto.configur...

[View in documentation](configuration_depth_pro.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...        )             else:                 raise TypeError(                     f"Invalid type for `sub_conf...

[View in documentation](configuration_depth_pro.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...= sorted(scaled_images_ratios):             raise ValueError(                 f"Values in scaled_images_ratios...

[View in documentation](configuration_depth_pro.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...oConfig, "fov_model_config": AutoConfig}      def __init__(         self,         fusion_hidden_size=256,   ...

[View in documentation](configuration_depth_pro.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...edConfig from ...utils import logging from ..auto.configuration_auto import CONFIG_MAPPING, AutoConfig   logger = logg...

[View in documentation](configuration_depth_pro.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...figuration"""  from copy import deepcopy  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_depth_pro.py_docs.md)

### `copy`

Occurrences: 2

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](configuration_depth_pro.py_docs.md)

### `deepcopy`

Occurrences: 2

Context: ...DepthPro model configuration"""  from copy import deepcopy  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_depth_pro.py_docs.md)

### `depth_pro`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "depth_pro"     sub_configs = {"image_model_config": AutoCon...

[View in documentation](configuration_depth_pro.py_docs.md)

### `fov_model_config`

Occurrences: 5

Context: ...efault, Dinov2 model is used as backbone.         fov_model_config (`Union[dict[str, Any], PreTrainedConfig]`, *opti...

[View in documentation](configuration_depth_pro.py_docs.md)

### `fusion_hidden_size`

Occurrences: 9

Context: ...Config`] for more information.      Args:         fusion_hidden_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_depth_pro.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class DepthProConfig(PreTrainedConfig...

[View in documentation](configuration_depth_pro.py_docs.md)

### `image_model_config`

Occurrences: 5

Context: ...layers in the head of `DepthProFovModel`.         image_model_config (`Union[dict[str, Any], PreTrainedConfig]`, *opti...

[View in documentation](configuration_depth_pro.py_docs.md)

### `image_size`

Occurrences: 16

Context: ...size (resolution) of each patch. This is also the image_size for backbone model.         initializer_range (`f...

[View in documentation](configuration_depth_pro.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...s also the image_size for backbone model.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_depth_pro.py_docs.md)

### `intermediate_feature_dims`

Occurrences: 8

Context: ...from the patch encoder to use for fusion.         intermediate_feature_dims (`list[int]`, *optional*, defaults to `[256, 256]...

[View in documentation](configuration_depth_pro.py_docs.md)

### `intermediate_hook_ids`

Occurrences: 9

Context: ...zer for initializing all weight matrices.         intermediate_hook_ids (`list[int]`, *optional*, defaults to `[11, 5]`):...

[View in documentation](configuration_depth_pro.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ..auto.configuration_auto import CONFIG_MAPP...

[View in documentation](configuration_depth_pro.py_docs.md)

### `merge_padding_value`

Occurrences: 4

Context: ...h scaled image in `scaled_images_ratios`.         merge_padding_value (`int`, *optional*, defaults to 3):             W...

[View in documentation](configuration_depth_pro.py_docs.md)

### `model_type`

Occurrences: 6

Context: ... >>> configuration = model.config     ```"""      model_type = "depth_pro"     sub_configs = {"image_model_con...

[View in documentation](configuration_depth_pro.py_docs.md)

### `num_fov_head_layers`

Occurrences: 9

Context: ...oFovModel` to generate the field of view.         num_fov_head_layers (`int`, *optional*, defaults to 2):             N...

[View in documentation](configuration_depth_pro.py_docs.md)

### `patch_model_config`

Occurrences: 5

Context: ...efault, Dinov2 model is used as backbone.         patch_model_config (`Union[dict[str, Any], PreTrainedConfig]`, *opti...

[View in documentation](configuration_depth_pro.py_docs.md)

### `patch_size`

Occurrences: 15

Context: ...    The number of channels before fusion.         patch_size (`int`, *optional*, defaults to 384):            ...

[View in documentation](configuration_depth_pro.py_docs.md)

### `scaled_images_feature_dims`

Occurrences: 8

Context: ...h scaled image in `scaled_images_ratios`.         scaled_images_feature_dims (`list[int]`, *optional*, defaults to `[1024, 102...

[View in documentation](configuration_depth_pro.py_docs.md)

### `scaled_images_overlap_ratios`

Occurrences: 8

Context: ...d images to be used by the patch encoder.         scaled_images_overlap_ratios (`list[float]`, *optional*, defaults to `[0.0, 0....

[View in documentation](configuration_depth_pro.py_docs.md)

### `scaled_images_ratios`

Occurrences: 15

Context: ... hidden state in `intermediate_hook_ids`.         scaled_images_ratios (`list[float]`, *optional*, defaults to `[0.25, 0...

[View in documentation](configuration_depth_pro.py_docs.md)

### `sub_config`

Occurrences: 19

Context: ...r sub_config_key in self.sub_configs:             sub_config = getattr(self, sub_config_key)              if s...

[View in documentation](configuration_depth_pro.py_docs.md)

### `sub_config_key`

Occurrences: 10

Context: ....fov_model_config = fov_model_config          for sub_config_key in self.sub_configs:             sub_config = get...

[View in documentation](configuration_depth_pro.py_docs.md)

### `sub_configs`

Occurrences: 2

Context: ...nfig     ```"""      model_type = "depth_pro"     sub_configs = {"image_model_config": AutoConfig, "patch_model...

[View in documentation](configuration_depth_pro.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ckbone.      Example:      ```python     >>> from transformers import DepthProConfig, DepthProModel      >>> # I...

[View in documentation](configuration_depth_pro.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         int...

[View in documentation](configuration_depth_pro.py_docs.md)

### `use_batch_norm_in_fusion_residual`

Occurrences: 4

Context: ...apping sections of this size are removed.         use_batch_norm_in_fusion_residual (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_depth_pro.py_docs.md)

### `use_bias_in_fusion_residual`

Occurrences: 4

Context: ...vate residual units of the fusion blocks.         use_bias_in_fusion_residual (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_depth_pro.py_docs.md)

### `use_fov_model`

Occurrences: 4

Context: ...vate residual units of the fusion blocks.         use_fov_model (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_depth_pro.py_docs.md)

