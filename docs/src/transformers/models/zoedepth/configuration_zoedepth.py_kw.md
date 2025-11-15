# Keywords: configuration_zoedepth.py

**File**: `src/transformers/models/zoedepth/configuration_zoedepth.py`
**Keywords extracted**: 67

---

## Keyword Index

### `AutoBackbone`

Occurrences: 1

Context: ...*):             Keyword arguments to be passed to AutoBackbone when loading from a checkpoint             e.g. `...

[View in documentation](configuration_zoedepth.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ... ..auto.configuration_auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)  ZOEDEPTH...

[View in documentation](configuration_zoedepth.py_docs.md)

### `BeitConfig`

Occurrences: 1

Context: ...ny], PreTrainedConfig]`, *optional*, defaults to `BeitConfig()`):             The configuration of the backbon...

[View in documentation](configuration_zoedepth.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...ort logging from ..auto.configuration_auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_zoedepth.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_zoedepth.py_docs.md)

### `PreTrainedConfig`

Occurrences: 5

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ..auto.configur...

[View in documentation](configuration_zoedepth.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...n ["ignore", "add", "project"]:             raise ValueError("Readout_type must be one of ['ignore', 'add', 'p...

[View in documentation](configuration_zoedepth.py_docs.md)

### `ZoeDepth`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """ZoeDepth model configuration"""  from ...configuration_uti...

[View in documentation](configuration_zoedepth.py_docs.md)

### `ZoeDepthConfig`

Occurrences: 4

Context: ...zoedepth-nyu/resolve/main/config.json", }   class ZoeDepthConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_zoedepth.py_docs.md)

### `ZoeDepthForDepthEstimation`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`ZoeDepthForDepthEstimation`]. It is used to instantiate an ZoeDepth     mode...

[View in documentation](configuration_zoedepth.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...onfigs = {"backbone_config": AutoConfig}      def __init__(         self,         backbone_config=None,     ...

[View in documentation](configuration_zoedepth.py_docs.md)

### `add_projection`

Occurrences: 4

Context: ...se in the relative depth estimation head.         add_projection (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_zoedepth.py_docs.md)

### `attractor_alpha`

Occurrences: 4

Context: ...     The dimension of the bin embeddings.         attractor_alpha (`int`, *optional*, defaults to 1000):           ...

[View in documentation](configuration_zoedepth.py_docs.md)

### `attractor_gamma`

Occurrences: 4

Context: ... The alpha value to use in the attractor.         attractor_gamma (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_zoedepth.py_docs.md)

### `attractor_kind`

Occurrences: 5

Context: ... The gamma value to use in the attractor.         attractor_kind (`str`, *optional*, defaults to `"mean"`):       ...

[View in documentation](configuration_zoedepth.py_docs.md)

### `backbone_config`

Occurrences: 18

Context: ...Config`] for more information.      Args:         backbone_config (`Union[dict[str, Any], PreTrainedConfig]`, *opti...

[View in documentation](configuration_zoedepth.py_docs.md)

### `backbone_kwargs`

Occurrences: 5

Context: ... use pretrained weights for the backbone.         backbone_kwargs (`dict`, *optional*):             Keyword argumen...

[View in documentation](configuration_zoedepth.py_docs.md)

### `backbone_model_type`

Occurrences: 2

Context: ...if isinstance(backbone_config, dict):             backbone_model_type = backbone_config.get("model_type")             c...

[View in documentation](configuration_zoedepth.py_docs.md)

### `batch_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         batch_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_zoedepth.py_docs.md)

### `bin_centers_type`

Occurrences: 4

Context: ...he maximum temperature value to consider.         bin_centers_type (`str`, *optional*, defaults to `"softplus"`):   ...

[View in documentation](configuration_zoedepth.py_docs.md)

### `bin_configurations`

Occurrences: 4

Context: ...ctivation is used and thus are unbounded.         bin_configurations (`list[dict]`, *optional*, defaults to `[{'n_bins...

[View in documentation](configuration_zoedepth.py_docs.md)

### `bin_embedding_dim`

Occurrences: 4

Context: ...umber of attractors to use in each stage.         bin_embedding_dim (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_zoedepth.py_docs.md)

### `bottleneck_features`

Occurrences: 4

Context: ...n layer before the depth estimation head.         bottleneck_features (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_zoedepth.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...e = backbone_config.get("model_type")             config_class = CONFIG_MAPPING[backbone_model_type]            ...

[View in documentation](configuration_zoedepth.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...edConfig from ...utils import logging from ..auto.configuration_auto import CONFIG_MAPPING, AutoConfig   logger = logg...

[View in documentation](configuration_zoedepth.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ense. """ZoeDepth model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_zoedepth.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ..._type]             backbone_config = config_class.from_dict(backbone_config)          if backbone_kwargs is n...

[View in documentation](configuration_zoedepth.py_docs.md)

### `fusion_hidden_size`

Occurrences: 4

Context: ... to for the feature maps of the backbone.         fusion_hidden_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_zoedepth.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         initializer_range (`floa...

[View in documentation](configuration_zoedepth.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)  ZOEDEPTH_PRETRAINED_CONFIG_ARCHIVE_MAP...

[View in documentation](configuration_zoedepth.py_docs.md)

### `head_in_index`

Occurrences: 4

Context: ...    The number of channels before fusion.         head_in_index (`int`, *optional*, defaults to -1):             ...

[View in documentation](configuration_zoedepth.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...be specified if `backbone_config` is set.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_zoedepth.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...            num_hidden_layers=24,                 hidden_size=1024,                 intermediate_size=4096,    ...

[View in documentation](configuration_zoedepth.py_docs.md)

### `image_size`

Occurrences: 1

Context: ..._config = CONFIG_MAPPING["beit"](                 image_size=384,                 num_hidden_layers=24,       ...

[View in documentation](configuration_zoedepth.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_zoedepth.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...                hidden_size=1024,                 intermediate_size=4096,                 num_attention_heads=16,    ...

[View in documentation](configuration_zoedepth.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ..auto.configuration_auto import CONFIG_MAPP...

[View in documentation](configuration_zoedepth.py_docs.md)

### `max_depth`

Occurrences: 3

Context: ...defaults to `[{'n_bins': 64, 'min_depth': 0.001, 'max_depth': 10.0}]`):             Configuration for each of...

[View in documentation](configuration_zoedepth.py_docs.md)

### `max_temp`

Occurrences: 4

Context: ...he minimum temperature value to consider.         max_temp (`float`, *optional*, defaults to 50.0):         ...

[View in documentation](configuration_zoedepth.py_docs.md)

### `min_depth`

Occurrences: 3

Context: ...dict]`, *optional*, defaults to `[{'n_bins': 64, 'min_depth': 0.001, 'max_depth': 10.0}]`):             Confi...

[View in documentation](configuration_zoedepth.py_docs.md)

### `min_temp`

Occurrences: 4

Context: ...o use. Can be one of [`"mean"`, `"sum"`].         min_temp (`float`, *optional*, defaults to 0.0212):       ...

[View in documentation](configuration_zoedepth.py_docs.md)

### `model_type`

Occurrences: 2

Context: ... >>> configuration = model.config     ```"""      model_type = "zoedepth"     sub_configs = {"backbone_config"...

[View in documentation](configuration_zoedepth.py_docs.md)

### `n_bins`

Occurrences: 3

Context: ...ations (`list[dict]`, *optional*, defaults to `[{'n_bins': 64, 'min_depth': 0.001, 'max_depth': 10.0}]`): ...

[View in documentation](configuration_zoedepth.py_docs.md)

### `neck_hidden_sizes`

Occurrences: 4

Context: ...ampling factors of the reassemble layers.         neck_hidden_sizes (`list[str]`, *optional*, defaults to `[96, 192, ...

[View in documentation](configuration_zoedepth.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...          intermediate_size=4096,                 num_attention_heads=16,                 use_relative_position_bias=Tr...

[View in documentation](configuration_zoedepth.py_docs.md)

### `num_attractors`

Occurrences: 4

Context: ...mber of features in the bottleneck layer.         num_attractors (`list[int], *optional*, defaults to `[16, 8, 4, ...

[View in documentation](configuration_zoedepth.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...(                 image_size=384,                 num_hidden_layers=24,                 hidden_size=1024,            ...

[View in documentation](configuration_zoedepth.py_docs.md)

### `num_patch_transformer_layers`

Occurrences: 4

Context: ... heads with the specified configurations.         num_patch_transformer_layers (`int`, *optional*):             The number of tr...

[View in documentation](configuration_zoedepth.py_docs.md)

### `num_relative_features`

Occurrences: 4

Context: ...vate residual units of the fusion blocks.         num_relative_features (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_zoedepth.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...     reshape_hidden_states=False,                 out_features=["stage6", "stage12", "stage18", "stage24"],     ...

[View in documentation](configuration_zoedepth.py_docs.md)

### `out_indices`

Occurrences: 1

Context: ...hen loading from a checkpoint             e.g. `{'out_indices': (0, 1, 2, 3)}`. Cannot be specified if `backbon...

[View in documentation](configuration_zoedepth.py_docs.md)

### `patch_transformer_hidden_size`

Occurrences: 4

Context: ...d in case of multiple bin configurations.         patch_transformer_hidden_size (`int`, *optional*):             The hidden size ...

[View in documentation](configuration_zoedepth.py_docs.md)

### `patch_transformer_intermediate_size`

Occurrences: 4

Context: ...d in case of multiple bin configurations.         patch_transformer_intermediate_size (`int`, *optional*):             The intermediate...

[View in documentation](configuration_zoedepth.py_docs.md)

### `patch_transformer_num_attention_heads`

Occurrences: 4

Context: ...d in case of multiple bin configurations.         patch_transformer_num_attention_heads (`int`, *optional*):             The number of at...

[View in documentation](configuration_zoedepth.py_docs.md)

### `readout_type`

Occurrences: 5

Context: ...n used by the batch normalization layers.         readout_type (`str`, *optional*, defaults to `"project"`):    ...

[View in documentation](configuration_zoedepth.py_docs.md)

### `reassemble_factors`

Occurrences: 4

Context: ...r layer followed by a GELU non-linearity.         reassemble_factors (`list[int]`, *optional*, defaults to `[4, 2, 1, ...

[View in documentation](configuration_zoedepth.py_docs.md)

### `reshape_hidden_states`

Occurrences: 1

Context: ... use_relative_position_bias=True,                 reshape_hidden_states=False,                 out_features=["stage6", "s...

[View in documentation](configuration_zoedepth.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...onfig     ```"""      model_type = "zoedepth"     sub_configs = {"backbone_config": AutoConfig}      def __init...

[View in documentation](configuration_zoedepth.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...corresponding pretrained weights from the timm or transformers library. If `use_pretrained_backbone`            ...

[View in documentation](configuration_zoedepth.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         bat...

[View in documentation](configuration_zoedepth.py_docs.md)

### `use_batch_norm_in_fusion_residual`

Occurrences: 4

Context: ...ndex of the features to use in the heads.         use_batch_norm_in_fusion_residual (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_zoedepth.py_docs.md)

### `use_bias_in_fusion_residual`

Occurrences: 4

Context: ...vate residual units of the fusion blocks.         use_bias_in_fusion_residual (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_zoedepth.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 7

Context: ...bone to use when `backbone_config` is `None`. If `use_pretrained_backbone` is `True`, this             will load the corres...

[View in documentation](configuration_zoedepth.py_docs.md)

### `use_relative_position_bias`

Occurrences: 1

Context: ...          num_attention_heads=16,                 use_relative_position_bias=True,                 reshape_hidden_states=False...

[View in documentation](configuration_zoedepth.py_docs.md)

