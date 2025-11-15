# Keywords: configuration_prompt_depth_anything.py

**File**: `src/transformers/models/prompt_depth_anything/configuration_prompt_depth_anything.py`
**Keywords extracted**: 52

---

## Keyword Index

### `AutoBackbone`

Occurrences: 3

Context: ...or in case you want to             leverage the [`AutoBackbone`] API.         backbone (`str`, *optional*):     ...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ... ..auto.configuration_auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class P...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...g_arguments from ..auto.configuration_auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # Copyright 2025 The HuggingFace Team. All rights reserved. # Licensed under the A...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `LiheYoung`

Occurrences: 2

Context: ...iguration to that of the PromptDepthAnything     [LiheYoung/depth-anything-small-hf](https://huggingface.co/L...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `PreTrainedConfig`

Occurrences: 5

Context: ... the License.  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ...utils.backbo...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `PromptDepthAnything`

Occurrences: 4

Context: ...DepthAnythingModel`]. It is used to instantiate a PromptDepthAnything     model according to the specified arguments, d...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `PromptDepthAnythingConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class PromptDepthAnythingConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `PromptDepthAnythingForDepthEstimation`

Occurrences: 2

Context: ...om transformers import PromptDepthAnythingConfig, PromptDepthAnythingForDepthEstimation      >>> # Initializing a PromptDepthAnything sma...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `PromptDepthAnythingModel`

Occurrences: 1

Context: ...iguration class to store the configuration of a [`PromptDepthAnythingModel`]. It is used to instantiate a PromptDepthAnythin...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... not in ["relative", "metric"]:             raise ValueError("depth_estimation_type must be one of ['relative'...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...onfigs = {"backbone_config": AutoConfig}      def __init__(         self,         backbone_config=None,     ...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `apply_layernorm`

Occurrences: 1

Context: ...     out_indices=[9, 10, 11, 12],                 apply_layernorm=True,                 reshape_hidden_states=False...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `backbone_config`

Occurrences: 16

Context: ...Config`] for more information.      Args:         backbone_config (`Union[dict[str, Any], PreTrainedConfig]`, *opti...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `backbone_kwargs`

Occurrences: 6

Context: ...use the [`AutoBackbone`]             API.         backbone_kwargs (`dict`, *optional*):             Keyword argumen...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `backbone_model_type`

Occurrences: 2

Context: ...if isinstance(backbone_config, dict):             backbone_model_type = backbone_config.get("model_type")             c...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...Config from ...utils import logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..au...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...e = backbone_config.get("model_type")             config_class = CONFIG_MAPPING[backbone_model_type]            ...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...port verify_backbone_config_arguments from ..auto.configuration_auto import CONFIG_MAPPING, AutoConfig   logger = logg...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ons and # limitations under the License.  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `depth_estimation_type`

Occurrences: 6

Context: ...convolution of the depth estimation head.         depth_estimation_type (`str`, *optional*, defaults to `"relative"`):   ...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ..._type]             backbone_config = config_class.from_dict(backbone_config)          verify_backbone_config_...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `fusion_hidden_size`

Occurrences: 4

Context: ... to for the feature maps of the backbone.         fusion_hidden_size (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class PromptDepthAnythingConfig(PreTr...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `head_hidden_size`

Occurrences: 4

Context: ...ures to use in the depth estimation head.         head_hidden_size (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `head_in_index`

Occurrences: 4

Context: ...    The number of channels before fusion.         head_in_index (`int`, *optional*, defaults to -1):             ...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...(                 image_size=518,                 hidden_size=384,                 num_attention_heads=6,      ...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...onfig = CONFIG_MAPPING["dinov2"](                 image_size=518,                 hidden_size=384,            ...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...es to extract from the backbone features.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `is_hybrid`

Occurrences: 1

Context: ...uration of the backbone model. Only used in case `is_hybrid` is `True` or in case you want to             lev...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ...utils.backbone_utils import verify_backbo...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `max_depth`

Occurrences: 5

Context: .... Can be one of `["relative", "metric"]`.         max_depth (`float`, *optional*):             The maximum de...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `model_type`

Occurrences: 2

Context: ... >>> configuration = model.config     ```"""      model_type = "prompt_depth_anything"     sub_configs = {"bac...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `modular_prompt_depth_anything`

Occurrences: 2

Context: ...rom src/transformers/models/prompt_depth_anything/modular_prompt_depth_anything.py. #               Do NOT edit this file manuall...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `neck_hidden_sizes`

Occurrences: 4

Context: ...ampling factors of the reassemble layers.         neck_hidden_sizes (`list[str]`, *optional*, defaults to `[48, 96, 1...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...                 hidden_size=384,                 num_attention_heads=6,                 out_indices=[9, 10, 11, 12],  ...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `out_indices`

Occurrences: 2

Context: ...hen loading from a checkpoint             e.g. `{'out_indices': (0, 1, 2, 3)}`. Cannot be specified if `backbon...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...be specified if `backbone_config` is set.         patch_size (`int`, *optional*, defaults to 14):             ...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `prompt_depth_anything`

Occurrences: 2

Context: ...omatically generated from src/transformers/models/prompt_depth_anything/modular_prompt_depth_anything.py. #              ...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `reassemble_factors`

Occurrences: 4

Context: ... input channels of the reassemble layers.         reassemble_factors (`list[int]`, *optional*, defaults to `[4, 2, 1, ...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `reassemble_hidden_size`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         reassemble_hidden_size (`int`, *optional*, defaults to 384):            ...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `reshape_hidden_states`

Occurrences: 1

Context: ...            apply_layernorm=True,                 reshape_hidden_states=False,             )         elif isinstance(back...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ..."""      model_type = "prompt_depth_anything"     sub_configs = {"backbone_config": AutoConfig}      def __init...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...   This file was automatically generated from src/transformers/models/prompt_depth_anything/modular_prompt_depth...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rea...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 8

Context: ...bone to use when `backbone_config` is `None`. If `use_pretrained_backbone` is `True`, this             will load the corres...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `use_timm_backbone`

Occurrences: 6

Context: ... use pretrained weights for the backbone.         use_timm_backbone (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

### `verify_backbone_config_arguments`

Occurrences: 2

Context: ...mport logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..auto.configuration_auto import CONFIG_MAPP...

[View in documentation](configuration_prompt_depth_anything.py_docs.md)

