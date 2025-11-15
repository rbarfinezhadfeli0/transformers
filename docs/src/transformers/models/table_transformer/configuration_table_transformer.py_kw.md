# Keywords: configuration_table_transformer.py

**File**: `src/transformers/models/table_transformer/configuration_table_transformer.py`
**Keywords extracted**: 72

---

## Keyword Index

### `AutoBackbone`

Occurrences: 2

Context: ...r the backbone. If set to `False`, will use the [`AutoBackbone`]             API.         backbone_config (`PreT...

[View in documentation](configuration_table_transformer.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...nfig_arguments from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class T...

[View in documentation](configuration_table_transformer.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...rify_backbone_config_arguments from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_table_transformer.py_docs.md)

### `DetrConfig`

Occurrences: 1

Context: ... from transformers.models.detr.configuration_detr.DetrConfig.__init__     def __init__(         self,         ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_table_transformer.py_docs.md)

### `LayerDrop`

Occurrences: 4

Context: ...t`, *optional*, defaults to 0.0):             The LayerDrop probability for the encoder. See the [LayerDrop p...

[View in documentation](configuration_table_transformer.py_docs.md)

### `PreTrainedConfig`

Occurrences: 5

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ...utils.backbo...

[View in documentation](configuration_table_transformer.py_docs.md)

### `ResNet`

Occurrences: 1

Context: ...`None`. Initializing the config with the default `ResNet` backbone.")                 backbone_config = CO...

[View in documentation](configuration_table_transformer.py_docs.md)

### `ResNetConfig`

Occurrences: 1

Context: ...se` in which             case it will default to `ResNetConfig()`.         num_channels (`int`, *optional*, defa...

[View in documentation](configuration_table_transformer.py_docs.md)

### `TableTransformerConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class TableTransformerConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_table_transformer.py_docs.md)

### `TableTransformerModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`TableTransformerModel`]. It is used to     instantiate a Table Transfor...

[View in documentation](configuration_table_transformer.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...formers.models.detr.configuration_detr.DetrConfig.__init__     def __init__(         self,         use_timm_...

[View in documentation](configuration_table_transformer.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...ten named feed-forward) layer in decoder.         activation_function (`str` or `function`, *optional*, defaults to `"r...

[View in documentation](configuration_table_transformer.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "hidden_size": "d_model",         "nu...

[View in documentation](configuration_table_transformer.py_docs.md)

### `auxiliary_loss`

Occurrences: 4

Context: ...1909.11556)             for more details.         auxiliary_loss (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `backbone_config`

Occurrences: 16

Context: ...use the [`AutoBackbone`]             API.         backbone_config (`PreTrainedConfig` or `dict`, *optional*):      ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `backbone_kwargs`

Occurrences: 11

Context: ... use pretrained weights for the backbone.         backbone_kwargs (`dict`, *optional*):             Keyword argumen...

[View in documentation](configuration_table_transformer.py_docs.md)

### `backbone_model_type`

Occurrences: 2

Context: ...sinstance(backbone_config, dict):                 backbone_model_type = backbone_config.get("model_type")              ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...Config from ...utils import logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..au...

[View in documentation](configuration_table_transformer.py_docs.md)

### `bbox_cost`

Occurrences: 4

Context: ...ion error in the Hungarian matching cost.         bbox_cost (`float`, *optional*, defaults to 5):            ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `bbox_loss_coefficient`

Occurrences: 4

Context: ...1 loss in the panoptic segmentation loss.         bbox_loss_coefficient (`float`, *optional*, defaults to 5):            ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `class_cost`

Occurrences: 4

Context: ...            `use_timm_backbone` = `True`.         class_cost (`float`, *optional*, defaults to 1):            ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...backbone_config.get("model_type")                 config_class = CONFIG_MAPPING[backbone_model_type]            ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `configuration_detr`

Occurrences: 1

Context: ...    }      # Copied from transformers.models.detr.configuration_detr.DetrConfig.__init__     def __init__(         sel...

[View in documentation](configuration_table_transformer.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...Table Transformer model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_table_transformer.py_docs.md)

### `d_model`

Occurrences: 5

Context: ...mage. For COCO, we recommend 100 queries.         d_model (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `decoder_attention_heads`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         decoder_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_table_transformer.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         decoder_ffn_dim (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `decoder_layerdrop`

Occurrences: 4

Context: ...1909.11556)             for more details.         decoder_layerdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `decoder_layers`

Occurrences: 4

Context: ...6):             Number of encoder layers.         decoder_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](configuration_table_transformer.py_docs.md)

### `dice_loss_coefficient`

Occurrences: 4

Context: ...l loss in the panoptic segmentation loss.         dice_loss_coefficient (`float`, *optional*, defaults to 1):            ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `encoder_attention_heads`

Occurrences: 5

Context: ...6):             Number of decoder layers.         encoder_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_table_transformer.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 4

Context: ...ten named feed-forward) layer in decoder.         encoder_ffn_dim (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `encoder_layerdrop`

Occurrences: 4

Context: ...tion gain in the HM Attention map module.         encoder_layerdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `encoder_layers`

Occurrences: 5

Context: ...56):             Dimension of the layers.         encoder_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](configuration_table_transformer.py_docs.md)

### `eos_coefficient`

Occurrences: 4

Context: ...ed IoU loss in the object detection loss.         eos_coefficient (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...e]                 backbone_config = config_class.from_dict(backbone_config)             backbone = None     ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         dropout (`float`, *optio...

[View in documentation](configuration_table_transformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class TableTransformerConfig(PreTrain...

[View in documentation](configuration_table_transformer.py_docs.md)

### `giou_cost`

Occurrences: 4

Context: ...ordinates in the Hungarian matching cost.         giou_cost (`float`, *optional*, defaults to 2):            ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `giou_loss_coefficient`

Occurrences: 4

Context: ...ng box loss in the object detection loss.         giou_loss_coefficient (`float`, *optional*, defaults to 2):            ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ..."past_key_values"]     attribute_map = {         "hidden_size": "d_model",         "num_attention_heads": "enco...

[View in documentation](configuration_table_transformer.py_docs.md)

### `in_chans`

Occurrences: 1

Context: ...ces"] = [1, 2, 3, 4]             backbone_kwargs["in_chans"] = num_channels         # Backwards compatibilit...

[View in documentation](configuration_table_transformer.py_docs.md)

### `init_std`

Occurrences: 4

Context: ...vations inside the fully connected layer.         init_std (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `init_xavier_std`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         init_xavier_std (`float`, *optional*, defaults to 1):            ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ...rdrop=0.0,         decoder_layerdrop=0.0,         is_encoder_decoder=True,         activation_function="relu",        ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...sub_configs = {"backbone_config": AutoConfig}     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {      ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ...utils.backbone_utils import verify_backbo...

[View in documentation](configuration_table_transformer.py_docs.md)

### `mask_loss_coefficient`

Occurrences: 4

Context: ...nding box in the Hungarian matching cost.         mask_loss_coefficient (`float`, *optional*, defaults to 1):            ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `model_type`

Occurrences: 2

Context: ... >>> configuration = model.config     ```"""      model_type = "table-transformer"     sub_configs = {"backbon...

[View in documentation](configuration_table_transformer.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...ap = {         "hidden_size": "d_model",         "num_attention_heads": "encoder_attention_heads",     }      # Copied ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...case it will default to `ResNetConfig()`.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_table_transformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...ecoder_layerdrop = decoder_layerdrop         self.num_hidden_layers = encoder_layers         self.auxiliary_loss = au...

[View in documentation](configuration_table_transformer.py_docs.md)

### `num_queries`

Occurrences: 4

Context: ...            The number of input channels.         num_queries (`int`, *optional*, defaults to 100):            ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...       backbone_config = CONFIG_MAPPING["resnet"](out_features=["stage4"])             elif isinstance(backbone_...

[View in documentation](configuration_table_transformer.py_docs.md)

### `out_indices`

Occurrences: 2

Context: ...hen loading from a checkpoint             e.g. `{'out_indices': (0, 1, 2, 3)}`. Cannot be specified if `backbon...

[View in documentation](configuration_table_transformer.py_docs.md)

### `output_stride`

Occurrences: 1

Context: ...    if dilation:                 backbone_kwargs["output_stride"] = 16             backbone_kwargs["out_indices"]...

[View in documentation](configuration_table_transformer.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...: AutoConfig}     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "hidden_size": "d...

[View in documentation](configuration_table_transformer.py_docs.md)

### `position_embedding_type`

Occurrences: 4

Context: ...ss at each decoder layer) are to be used.         position_embedding_type (`str`, *optional*, defaults to `"sine"`):       ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ... ```"""      model_type = "table-transformer"     sub_configs = {"backbone_config": AutoConfig}     keys_to_ign...

[View in documentation](configuration_table_transformer.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...corresponding pretrained weights from the timm or transformers library. If `use_pretrained_backbone`            ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `transformers.models.detr.configuration_detr.DetrConfig.__init__`

Occurrences: 1

Context: ...ncoder_attention_heads",     }      # Copied from transformers.models.detr.configuration_detr.DetrConfig.__init__     def __init__(         self,         use_timm_...

[View in documentation](configuration_table_transformer.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         ini...

[View in documentation](configuration_table_transformer.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 8

Context: ...bone to use when `backbone_config` is `None`. If `use_pretrained_backbone` is `True`, this             will load the corres...

[View in documentation](configuration_table_transformer.py_docs.md)

### `use_timm_backbone`

Occurrences: 10

Context: ...Config`] for more information.      Args:         use_timm_backbone (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_table_transformer.py_docs.md)

### `verify_backbone_config_arguments`

Occurrences: 2

Context: ...mport logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..auto import CONFIG_MAPPING, AutoConfig   l...

[View in documentation](configuration_table_transformer.py_docs.md)

