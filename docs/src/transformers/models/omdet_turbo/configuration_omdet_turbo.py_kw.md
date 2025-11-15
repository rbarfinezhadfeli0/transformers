# Keywords: configuration_omdet_turbo.py

**File**: `src/transformers/models/omdet_turbo/configuration_omdet_turbo.py`
**Keywords extracted**: 80

---

## Keyword Index

### `AutoConfig`

Occurrences: 3

Context: ...nfig_arguments from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class O...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 5

Context: ...rify_backbone_config_arguments from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `ConvNormLayer`

Occurrences: 1

Context: ...lu"`):             The activation function of the ConvNormLayer layers of the encoder.         encoder_feedforwar...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `OmDet`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """OmDet-Turbo model configuration"""  from ...configurati...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `OmDetTurboConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class OmDetTurboConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `OmDetTurboForObjectDetection`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`OmDetTurboForObjectDetection`].     It is used to instantiate a OmDet-Turbo mo...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `PreTrainedConfig`

Occurrences: 6

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ...utils.backbo...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ..._type not in ["cosine", "dot"]:             raise ValueError(                 f"Invalid `class_distance_type`....

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...heads": "encoder_attention_heads",     }      def __init__(         self,         text_config=None,         ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `always_partition`

Occurrences: 1

Context: ...     "img_size": image_size,                     "always_partition": True,                 }         elif backbone_c...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `apply_layernorm_after_vision_backbone`

Occurrences: 4

Context: ...ther to use a pretrained vision backbone.         apply_layernorm_after_vision_backbone (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...nfig": AutoConfig, "text_config": AutoConfig}     attribute_map = {         "encoder_hidden_dim": "d_model",     ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `backbone_config`

Occurrences: 15

Context: ...  The configuration of the text backbone.         backbone_config (`PreTrainedConfig`, *optional*):             The...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `backbone_kwargs`

Occurrences: 7

Context: ...the same architecture `backbone` is used.         backbone_kwargs (`dict`, *optional*):             Additional kwar...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `backbone_model_type`

Occurrences: 2

Context: ...if isinstance(backbone_config, dict):             backbone_model_type = backbone_config.get("model_type")             c...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...Config from ...utils import logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..au...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `batch_norm_eps`

Occurrences: 4

Context: ...he epsilon value for layer normalization.         batch_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `cache_size`

Occurrences: 4

Context: ...      Whether to learn the initial query.         cache_size (`int`, *optional*, defaults to 100):            ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `class_distance_type`

Occurrences: 7

Context: ... The dimension of the classes embeddings.         class_distance_type (`str`, *optional*, defaults to `"cosine"`):     ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `class_embed_dim`

Occurrences: 4

Context: ...edforward dimension for the task encoder.         class_embed_dim (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `clip_text_model`

Occurrences: 2

Context: ...`None`. Initializing the config with the default `clip_text_model` text config."             )             text_con...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...e = backbone_config.get("model_type")             config_class = CONFIG_MAPPING[backbone_model_type]            ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...e. """OmDet-Turbo model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `conv_norm_activation`

Occurrences: 4

Context: ...ge Partial (CSP) networks of the encoder.         conv_norm_activation (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `csp_activation`

Occurrences: 4

Context: ... 900):             The number of queries.         csp_activation (`str`, *optional*, defaults to `"silu"`):       ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `d_model`

Occurrences: 1

Context: ... attribute_map = {         "encoder_hidden_dim": "d_model",         "num_attention_heads": "encoder_attenti...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `decoder_activation`

Occurrences: 4

Context: ...    The number of layers for the decoder.         decoder_activation (`str`, *optional*, defaults to `"relu"`):       ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `decoder_dim_feedforward`

Occurrences: 4

Context: ... The activation function for the decoder.         decoder_dim_feedforward (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `decoder_dropout`

Occurrences: 4

Context: ... multi-scale deformable attention module.         decoder_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `decoder_hidden_dim`

Occurrences: 4

Context: ...formable attention module of the decoder.         decoder_hidden_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `decoder_num_heads`

Occurrences: 4

Context: ...     The hidden dimension of the decoder.         decoder_num_heads (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `decoder_num_layers`

Occurrences: 4

Context: ...     The number of heads for the decoder.         decoder_num_layers (`int`, *optional*, defaults to 6):             T...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `decoder_num_points`

Occurrences: 4

Context: ...he feedforward dimension for the decoder.         decoder_num_points (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `disable_custom_kernels`

Occurrences: 4

Context: ...     The size (resolution) of each image.         disable_custom_kernels (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...           image_size=image_size,                 embed_dim=96,                 depths=[2, 2, 6, 2],         ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `encoder_attention_heads`

Occurrences: 5

Context: ... input features projected by each layers.         encoder_attention_heads (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `encoder_dim_feedforward`

Occurrences: 4

Context: ...umber of attention heads for the encoder.         encoder_dim_feedforward (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `encoder_dropout`

Occurrences: 4

Context: ...ation of the encoder feedforward network.         encoder_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `encoder_feedforward_activation`

Occurrences: 4

Context: ... the ConvNormLayer layers of the encoder.         encoder_feedforward_activation (`str`, *optional*, defaults to `"relu"`):       ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `encoder_feedforward_dropout`

Occurrences: 4

Context: ...r the feedforward network of the encoder.         encoder_feedforward_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `encoder_hidden_dim`

Occurrences: 5

Context: ... channels used as inputs for the decoder.         encoder_hidden_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `encoder_in_channels`

Occurrences: 4

Context: ...     The hidden dimension of the encoder.         encoder_in_channels (`List(int)`, *optional*, defaults to `[192, 384,...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `encoder_layers`

Occurrences: 4

Context: ...he feedforward dimension for the encoder.         encoder_layers (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `encoder_projection_indices`

Occurrences: 4

Context: ...      The input channels for the encoder.         encoder_projection_indices (`List(int)`, *optional*, defaults to `[2]`):    ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `eval_size`

Occurrences: 4

Context: ...        The dropout rate for the decoder.         eval_size (`tuple[int, int]`, *optional*):             Heig...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ..._type]             backbone_config = config_class.from_dict(backbone_config)          verify_backbone_config_...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class OmDetTurboConfig(PreTrainedConf...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `hidden_expansion`

Occurrences: 4

Context: ... the encoder multi-head attention module.         hidden_expansion (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `image_size`

Occurrences: 7

Context: ...ature maps of the vision backbone output.         image_size (`int`, *optional*, defaults to 640):            ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `img_size`

Occurrences: 1

Context: ...   "out_indices": [1, 2, 3],                     "img_size": image_size,                     "always_partiti...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `init_std`

Occurrences: 4

Context: ...he epsilon value for batch normalization.         init_std (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `is_encoder_decoder`

Occurrences: 6

Context: ... size for the classes and prompts caches.         is_encoder_decoder (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...       Whether to disable custom kernels.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `learn_initial_query`

Occurrences: 4

Context: ...    into account the stride (see RTDetr).         learn_initial_query (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ...utils.backbone_utils import verify_backbo...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `model_type`

Occurrences: 3

Context: ... >>> configuration = model.config     ```"""      model_type = "omdet-turbo"     sub_configs = {"backbone_conf...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...        "encoder_hidden_dim": "d_model",         "num_attention_heads": "encoder_attention_heads",     }      def __ini...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `num_feature_levels`

Occurrences: 4

Context: ...onal encoding temperature in the encoder.         num_feature_levels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...             depths=[2, 2, 6, 2],                 num_heads=[3, 6, 12, 24],                 out_indices=[2, 3...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `num_queries`

Occurrences: 4

Context: ...            Can be `"cosine"` or `"dot"`.         num_queries (`int`, *optional*, defaults to 900):            ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `out_indices`

Occurrences: 2

Context: ...         backbone_kwargs = {                     "out_indices": [1, 2, 3],                     "img_size": imag...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `positional_encoding_temperature`

Occurrences: 4

Context: ...     The number of layers in the encoder.         positional_encoding_temperature (`int`, *optional*, defaults to 10000):          ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...ig     ```"""      model_type = "omdet-turbo"     sub_configs = {"backbone_config": AutoConfig, "text_config": ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `task_encoder_hidden_dim`

Occurrences: 4

Context: ...output dimension for the text projection.         task_encoder_hidden_dim (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `text_config`

Occurrences: 12

Context: ...Config`] for more information.      Args:         text_config (`PreTrainedConfig`, *optional*):             The...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `text_model_type`

Occurrences: 2

Context: ...  elif isinstance(text_config, dict):             text_model_type = text_config.get("model_type")             text_...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `text_projection_in_dim`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         text_projection_in_dim (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `text_projection_out_dim`

Occurrences: 4

Context: ... input dimension for the text projection.         text_projection_out_dim (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...tputs.      Examples:      ```python     >>> from transformers import OmDetTurboConfig, OmDetTurboForObjectDetec...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         tex...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 7

Context: ...ame of the pretrained vision backbone to use. If `use_pretrained_backbone=False` a randomly initialized             backbon...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `use_timm_backbone`

Occurrences: 7

Context: ...The configuration of the vision backbone.         use_timm_backbone (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `verify_backbone_config_arguments`

Occurrences: 2

Context: ...mport logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..auto import CONFIG_MAPPING, AutoConfig   l...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `vision_features_channels`

Occurrences: 4

Context: ...nsion of the CSP networks in the encoder.         vision_features_channels (`tuple(int)`, *optional*, defaults to `[256, 256...

[View in documentation](configuration_omdet_turbo.py_docs.md)

### `window_size`

Occurrences: 1

Context: ..._config = CONFIG_MAPPING["swin"](                 window_size=7,                 image_size=image_size,        ...

[View in documentation](configuration_omdet_turbo.py_docs.md)

