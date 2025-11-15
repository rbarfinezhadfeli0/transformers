# Keywords: configuration_dpt.py

**File**: `src/transformers/models/dpt/configuration_dpt.py`
**Keywords extracted**: 73

---

## Keyword Index

### `AutoBackbone`

Occurrences: 2

Context: ...or in case you want to             leverage the [`AutoBackbone`] API.         backbone (`str`, *optional*):     ...

[View in documentation](configuration_dpt.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ... ..auto.configuration_auto import CONFIG_MAPPING, AutoConfig from ..bit import BitConfig   logger = logging.ge...

[View in documentation](configuration_dpt.py_docs.md)

### `BitConfig`

Occurrences: 2

Context: ...port CONFIG_MAPPING, AutoConfig from ..bit import BitConfig   logger = logging.get_logger(__name__)   class D...

[View in documentation](configuration_dpt.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 2

Context: ...g_arguments from ..auto.configuration_auto import CONFIG_MAPPING, AutoConfig from ..bit import BitConfig   logger ...

[View in documentation](configuration_dpt.py_docs.md)

### `DPTConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class DPTConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_dpt.py_docs.md)

### `DPTModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`DPTModel`]. It is used to instantiate an DPT     model acc...

[View in documentation](configuration_dpt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_dpt.py_docs.md)

### `PreTrainedConfig`

Occurrences: 7

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ...utils.backbo...

[View in documentation](configuration_dpt.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ..._config, PreTrainedConfig):                 raise ValueError(                     f"backbone_config must be a ...

[View in documentation](configuration_dpt.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...onfigs = {"backbone_config": AutoConfig}      def __init__(         self,         hidden_size=768,         n...

[View in documentation](configuration_dpt.py_docs.md)

### `add_projection`

Occurrences: 4

Context: ...vate residual units of the fusion blocks.         add_projection (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_dpt.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_dpt.py_docs.md)

### `auxiliary_loss_weight`

Occurrences: 4

Context: ...to use an auxiliary head during training.         auxiliary_loss_weight (`float`, *optional*, defaults to 0.4):          ...

[View in documentation](configuration_dpt.py_docs.md)

### `backbone_config`

Occurrences: 25

Context: ...e stages of the readout layers to ignore.         backbone_config (`Union[dict[str, Any], PreTrainedConfig]`, *opti...

[View in documentation](configuration_dpt.py_docs.md)

### `backbone_featmap_shape`

Occurrences: 6

Context: ...tio for the semantic classification head.         backbone_featmap_shape (`list[int]`, *optional*, defaults to `[1, 1024, ...

[View in documentation](configuration_dpt.py_docs.md)

### `backbone_kwargs`

Occurrences: 6

Context: ...rom the transformers             library.         backbone_kwargs (`dict`, *optional*):             Keyword argumen...

[View in documentation](configuration_dpt.py_docs.md)

### `backbone_model_type`

Occurrences: 2

Context: ...sinstance(backbone_config, dict):                 backbone_model_type = backbone_config.get("model_type")              ...

[View in documentation](configuration_dpt.py_docs.md)

### `backbone_out_indices`

Occurrences: 4

Context: ...d a bias to the queries, keys and values.         backbone_out_indices (`list[int]`, *optional*, defaults to `[2, 5, 8, ...

[View in documentation](configuration_dpt.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...Config from ...utils import logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..au...

[View in documentation](configuration_dpt.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...backbone_config.get("model_type")                 config_class = CONFIG_MAPPING[backbone_model_type]            ...

[View in documentation](configuration_dpt.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...port verify_backbone_config_arguments from ..auto.configuration_auto import CONFIG_MAPPING, AutoConfig from ..bit impo...

[View in documentation](configuration_dpt.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...e License. """DPT model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_dpt.py_docs.md)

### `embedding_dynamic_padding`

Occurrences: 1

Context: ...tage1", "stage2", "stage3"],                     "embedding_dynamic_padding": True,                 }              if isinsta...

[View in documentation](configuration_dpt.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...e]                 backbone_config = config_class.from_dict(backbone_config)              self.backbone_confi...

[View in documentation](configuration_dpt.py_docs.md)

### `fusion_hidden_size`

Occurrences: 4

Context: ... to for the feature maps of the backbone.         fusion_hidden_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_dpt.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_dpt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ig from ..bit import BitConfig   logger = logging.get_logger(__name__)   class DPTConfig(PreTrainedConfig):   ...

[View in documentation](configuration_dpt.py_docs.md)

### `global_padding`

Occurrences: 1

Context: ...         backbone_config = {                     "global_padding": "same",                     "layer_type": "bott...

[View in documentation](configuration_dpt.py_docs.md)

### `head_in_index`

Occurrences: 4

Context: ...    The number of channels before fusion.         head_in_index (`int`, *optional*, defaults to -1):             ...

[View in documentation](configuration_dpt.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_dpt.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_dpt.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...onfig`] for more information.       Args:         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_dpt.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...n used by the layer normalization layers.         image_size (`int`, *optional*, defaults to 384):            ...

[View in documentation](configuration_dpt.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_dpt.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_dpt.py_docs.md)

### `is_hybrid`

Occurrences: 6

Context: ...            The number of input channels.         is_hybrid (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_dpt.py_docs.md)

### `is_hydrid`

Occurrences: 1

Context: ...          # We only use load_backbone when config.is_hydrid is False             verify_backbone_config_argum...

[View in documentation](configuration_dpt.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_dpt.py_docs.md)

### `layer_type`

Occurrences: 1

Context: ...   "global_padding": "same",                     "layer_type": "bottleneck",                     "depths": [3,...

[View in documentation](configuration_dpt.py_docs.md)

### `load_backbone`

Occurrences: 1

Context: ...eck_ignore_stages = []              # We only use load_backbone when config.is_hydrid is False             verify...

[View in documentation](configuration_dpt.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ...utils.backbone_utils import verify_backbo...

[View in documentation](configuration_dpt.py_docs.md)

### `model_type`

Occurrences: 2

Context: ... >>> configuration = model.config     ```"""      model_type = "dpt"     sub_configs = {"backbone_config": Aut...

[View in documentation](configuration_dpt.py_docs.md)

### `neck_hidden_sizes`

Occurrences: 4

Context: ...ampling factors of the reassemble layers.         neck_hidden_sizes (`list[str]`, *optional*, defaults to `[96, 192, ...

[View in documentation](configuration_dpt.py_docs.md)

### `neck_ignore_stages`

Occurrences: 6

Context: ...hape of the feature maps of the backbone.         neck_ignore_stages (`list[int]`, *optional*, defaults to `[0, 1]`): ...

[View in documentation](configuration_dpt.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_dpt.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_dpt.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_dpt.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...        "depths": [3, 4, 9],                     "out_features": ["stage1", "stage2", "stage3"],                ...

[View in documentation](configuration_dpt.py_docs.md)

### `out_indices`

Occurrences: 1

Context: ...hen loading from a checkpoint             e.g. `{'out_indices': (0, 1, 2, 3)}`. Cannot be specified if `backbon...

[View in documentation](configuration_dpt.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_dpt.py_docs.md)

### `pooler_act`

Occurrences: 4

Context: ...ayer. If None, defaults to `hidden_size`.         pooler_act (`str`, *optional*, defaults to `"tanh"`):       ...

[View in documentation](configuration_dpt.py_docs.md)

### `pooler_output_size`

Occurrences: 5

Context: ...be specified if `backbone_config` is set.         pooler_output_size (`int`, *optional*):            Dimensionality of...

[View in documentation](configuration_dpt.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...the context of loading DPT-Hybrid models.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_dpt.py_docs.md)

### `readout_type`

Occurrences: 6

Context: ...diate hidden states to use from backbone.         readout_type (`str`, *optional*, defaults to `"project"`):    ...

[View in documentation](configuration_dpt.py_docs.md)

### `reassemble_factors`

Occurrences: 4

Context: ...r layer followed by a GELU non-linearity.         reassemble_factors (`list[int]`, *optional*, defaults to `[4, 2, 1, ...

[View in documentation](configuration_dpt.py_docs.md)

### `semantic_classifier_dropout`

Occurrences: 4

Context: ...ction of the semantic segmentation model.         semantic_classifier_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_dpt.py_docs.md)

### `semantic_loss_ignore_index`

Occurrences: 4

Context: ...cross-entropy loss of the auxiliary head.         semantic_loss_ignore_index (`int`, *optional*, defaults to 255):            ...

[View in documentation](configuration_dpt.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...del.config     ```"""      model_type = "dpt"     sub_configs = {"backbone_config": AutoConfig}      def __init...

[View in documentation](configuration_dpt.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...corresponding pretrained weights from the timm or transformers library. If `use_pretrained_backbone`            ...

[View in documentation](configuration_dpt.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_dpt.py_docs.md)

### `use_autobackbone`

Occurrences: 5

Context: ..._size         self.is_hybrid = is_hybrid          use_autobackbone = False         if self.is_hybrid:             if...

[View in documentation](configuration_dpt.py_docs.md)

### `use_auxiliary_head`

Occurrences: 4

Context: ...n layer before the depth estimation head.         use_auxiliary_head (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_dpt.py_docs.md)

### `use_batch_norm_in_fusion_residual`

Occurrences: 4

Context: ...ndex of the features to use in the heads.         use_batch_norm_in_fusion_residual (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_dpt.py_docs.md)

### `use_bias_in_fusion_residual`

Occurrences: 4

Context: ...vate residual units of the fusion blocks.         use_bias_in_fusion_residual (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_dpt.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 8

Context: ...bone to use when `backbone_config` is `None`. If `use_pretrained_backbone` is `True`, this             will load the corres...

[View in documentation](configuration_dpt.py_docs.md)

### `use_timm_backbone`

Occurrences: 6

Context: ... use pretrained weights for the backbone.         use_timm_backbone (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_dpt.py_docs.md)

### `verify_backbone_config_arguments`

Occurrences: 2

Context: ...mport logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..auto.configuration_auto import CONFIG_MAPP...

[View in documentation](configuration_dpt.py_docs.md)

