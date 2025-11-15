# Keywords: configuration_tvp.py

**File**: `src/transformers/models/tvp/configuration_tvp.py`
**Keywords extracted**: 53

---

## Keyword Index

### `AutoBackbone`

Occurrences: 1

Context: ...*):             Keyword arguments to be passed to AutoBackbone when loading from a checkpoint             e.g. `...

[View in documentation](configuration_tvp.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...nfig_arguments from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class T...

[View in documentation](configuration_tvp.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...rify_backbone_config_arguments from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_tvp.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... # Copyright 2023 The Intel AIA Team Authors, and HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_tvp.py_docs.md)

### `PreTrainedConfig`

Occurrences: 5

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ...utils.backbo...

[View in documentation](configuration_tvp.py_docs.md)

### `ResNet`

Occurrences: 1

Context: ...`None`. Initializing the config with the default `ResNet` backbone.")             backbone_config = CONFIG...

[View in documentation](configuration_tvp.py_docs.md)

### `TvpConfig`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class TvpConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_tvp.py_docs.md)

### `TvpModel`

Occurrences: 2

Context: ...iguration class to store the configuration of a [`TvpModel`]. It is used to instantiate an Tvp     model acc...

[View in documentation](configuration_tvp.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...onfigs = {"backbone_config": AutoConfig}      def __init__(         self,         backbone_config=None,     ...

[View in documentation](configuration_tvp.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_tvp.py_docs.md)

### `backbone_config`

Occurrences: 16

Context: ...onfig`] for more information.       Args:         backbone_config (`PreTrainedConfig` or `dict`, *optional*):      ...

[View in documentation](configuration_tvp.py_docs.md)

### `backbone_kwargs`

Occurrences: 6

Context: ...rom the transformers             library.         backbone_kwargs (`dict`, *optional*):             Keyword argumen...

[View in documentation](configuration_tvp.py_docs.md)

### `backbone_model_type`

Occurrences: 2

Context: ...if isinstance(backbone_config, dict):             backbone_model_type = backbone_config.get("model_type")             c...

[View in documentation](configuration_tvp.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...Config from ...utils import logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..au...

[View in documentation](configuration_tvp.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...e = backbone_config.get("model_type")             config_class = CONFIG_MAPPING[backbone_model_type]            ...

[View in documentation](configuration_tvp.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...e License. """TVP model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_tvp.py_docs.md)

### `distance_loss_weight`

Occurrences: 4

Context: ...be specified if `backbone_config` is set.         distance_loss_weight (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_tvp.py_docs.md)

### `duration_loss_weight`

Occurrences: 4

Context: ...             The weight of distance loss.         duration_loss_weight (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_tvp.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ..._type]             backbone_config = config_class.from_dict(backbone_config)          verify_backbone_config_...

[View in documentation](configuration_tvp.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_nor...

[View in documentation](configuration_tvp.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class TvpConfig(PreTrainedConfig):   ...

[View in documentation](configuration_tvp.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...The dropout probability of hidden layers.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_tvp.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...r of vertical patches from a video frame.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_tvp.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...ts_ids` passed when calling [`TvpModel`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_tvp.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...n used by the layer normalization layers.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_tvp.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`TvpModel`].         hidden...

[View in documentation](configuration_tvp.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...    Dimensionality of the encoder layers.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_tvp.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ..."gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_tvp.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ...utils.backbone_utils import verify_backbo...

[View in documentation](configuration_tvp.py_docs.md)

### `max_grid_col_position_embeddings`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         max_grid_col_position_embeddings (`int`, *optional*, defaults to 100):            ...

[View in documentation](configuration_tvp.py_docs.md)

### `max_grid_row_position_embeddings`

Occurrences: 4

Context: ...of horizontal patches from a video frame.         max_grid_row_position_embeddings (`int`, *optional*, defaults to 100):            ...

[View in documentation](configuration_tvp.py_docs.md)

### `max_img_size`

Occurrences: 4

Context: ...):             The size of visual prompt.         max_img_size (`int`, *optional*, defaults to 448):            ...

[View in documentation](configuration_tvp.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_tvp.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...out probability of attention layers.     """      model_type = "tvp"     sub_configs = {"backbone_config": Aut...

[View in documentation](configuration_tvp.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_tvp.py_docs.md)

### `num_frames`

Occurrences: 4

Context: ...):             The maximum size of frame.         num_frames (`int`, *optional*, defaults to 48):             ...

[View in documentation](configuration_tvp.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_tvp.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...       backbone_config = CONFIG_MAPPING["resnet"](out_features=["stage4"])         elif isinstance(backbone_conf...

[View in documentation](configuration_tvp.py_docs.md)

### `out_indices`

Occurrences: 1

Context: ...hen loading from a checkpoint             e.g. `{'out_indices': (0, 1, 2, 3)}`. Cannot be specified if `backbon...

[View in documentation](configuration_tvp.py_docs.md)

### `quick_gelu`

Occurrences: 1

Context: ...            `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`,...

[View in documentation](configuration_tvp.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...ntion layers.     """      model_type = "tvp"     sub_configs = {"backbone_config": AutoConfig}      def __init...

[View in documentation](configuration_tvp.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         att...

[View in documentation](configuration_tvp.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 8

Context: ...bone to use when `backbone_config` is `None`. If `use_pretrained_backbone` is `True`, this             will load the corres...

[View in documentation](configuration_tvp.py_docs.md)

### `use_timm_backbone`

Occurrences: 6

Context: ... use pretrained weights for the backbone.         use_timm_backbone (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_tvp.py_docs.md)

### `verify_backbone_config_arguments`

Occurrences: 2

Context: ...mport logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..auto import CONFIG_MAPPING, AutoConfig   l...

[View in documentation](configuration_tvp.py_docs.md)

### `visual_prompt_size`

Occurrences: 4

Context: ... one of "replace", or "add", or "remove".         visual_prompt_size (`int`, *optional*, defaults to 96):             ...

[View in documentation](configuration_tvp.py_docs.md)

### `visual_prompter_apply`

Occurrences: 4

Context: ... "framepad"             or "framedownpad"         visual_prompter_apply (`str`, *optional*, defaults to `"replace"`):    ...

[View in documentation](configuration_tvp.py_docs.md)

### `visual_prompter_type`

Occurrences: 4

Context: ...             The weight of duration loss.         visual_prompter_type (`str`, *optional*, defaults to `"framepad"`):   ...

[View in documentation](configuration_tvp.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ... number of frames extracted from a video.         vocab_size (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_tvp.py_docs.md)

