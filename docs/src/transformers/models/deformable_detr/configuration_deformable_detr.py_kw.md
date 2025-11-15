# Keywords: configuration_deformable_detr.py

**File**: `src/transformers/models/deformable_detr/configuration_deformable_detr.py`
**Keywords extracted**: 80

---

## Keyword Index

### `AutoBackbone`

Occurrences: 2

Context: ...r the backbone. If set to `False`, will use the [`AutoBackbone`]             API.         backbone_config (`PreT...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...nfig_arguments from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class D...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...rify_backbone_config_arguments from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `DeformableDetrConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class DeformableDetrConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `DeformableDetrModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`DeformableDetrModel`]. It is used to instantiate     a Deformable DET...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 SenseTime and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...t`, *optional*, defaults to 0.0):             The LayerDrop probability for the encoder. See the [LayerDrop p...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `PreTrainedConfig`

Occurrences: 5

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ...utils.backbo...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...s custom             kernels are not supported by PyTorch ONNX export.      Examples:      ```python     >>...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `ResNet`

Occurrences: 1

Context: ...`None`. Initializing the config with the default `ResNet` backbone.")                 backbone_config = CO...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `ResNetConfig`

Occurrences: 1

Context: ...se` in which             case it will default to `ResNetConfig()`.         num_channels (`int`, *optional*, defa...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `SenseTime`

Occurrences: 5

Context: ...# coding=utf-8 # Copyright 2022 SenseTime and The HuggingFace Inc. team. All rights reserve...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...e and with_box_refine is False:             raise ValueError("If two_stage is True, with_box_refine must be Tr...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...heads": "encoder_attention_heads",     }      def __init__(         self,         use_timm_backbone=True,   ...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...ten named feed-forward) layer in decoder.         activation_function (`str` or `function`, *optional*, defaults to `"r...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...sub_configs = {"backbone_config": AutoConfig}     attribute_map = {         "hidden_size": "d_model",         "nu...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `auxiliary_loss`

Occurrences: 4

Context: ...1909.11556)             for more details.         auxiliary_loss (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `backbone_config`

Occurrences: 16

Context: ...use the [`AutoBackbone`]             API.         backbone_config (`PreTrainedConfig` or `dict`, *optional*):      ...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `backbone_kwargs`

Occurrences: 11

Context: ... use pretrained weights for the backbone.         backbone_kwargs (`dict`, *optional*):             Keyword argumen...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `backbone_model_type`

Occurrences: 2

Context: ...sinstance(backbone_config, dict):                 backbone_model_type = backbone_config.get("model_type")              ...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...Config from ...utils import logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..au...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `bbox_cost`

Occurrences: 4

Context: ...ion error in the Hungarian matching cost.         bbox_cost (`float`, *optional*, defaults to 5):            ...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `bbox_loss_coefficient`

Occurrences: 4

Context: ...1 loss in the panoptic segmentation loss.         bbox_loss_coefficient (`float`, *optional*, defaults to 5):            ...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `class_cost`

Occurrences: 4

Context: ...            `use_timm_backbone` = `True`.         class_cost (`float`, *optional*, defaults to 1):            ...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...backbone_config.get("model_type")                 config_class = CONFIG_MAPPING[backbone_model_type]            ...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...""Deformable DETR model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `d_model`

Occurrences: 5

Context: ...       `two_stage_num_proposals` instead.         d_model (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `decoder_attention_heads`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         decoder_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         decoder_ffn_dim (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `decoder_layers`

Occurrences: 4

Context: ...6):             Number of encoder layers.         decoder_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `decoder_n_points`

Occurrences: 4

Context: ...l for each attention head in the encoder.         decoder_n_points (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `deformable_detr`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "deformable_detr"     sub_configs = {"backbone_config": AutoConfig...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `dice_loss_coefficient`

Occurrences: 4

Context: ...l loss in the panoptic segmentation loss.         dice_loss_coefficient (`float`, *optional*, defaults to 1):            ...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `disable_custom_kernels`

Occurrences: 4

Context: ...       Alpha parameter in the focal loss.         disable_custom_kernels (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `encoder_attention_heads`

Occurrences: 5

Context: ...6):             Number of decoder layers.         encoder_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 4

Context: ...ten named feed-forward) layer in decoder.         encoder_ffn_dim (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `encoder_layerdrop`

Occurrences: 4

Context: ...tion gain in the HM Attention map module.         encoder_layerdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `encoder_layers`

Occurrences: 4

Context: ...56):             Dimension of the layers.         encoder_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `encoder_n_points`

Occurrences: 4

Context: ...      The number of input feature levels.         encoder_n_points (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `eos_coefficient`

Occurrences: 4

Context: ...ed IoU loss in the object detection loss.         eos_coefficient (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `focal_alpha`

Occurrences: 4

Context: ... the predictions from the previous layer.         focal_alpha (`float`, *optional*, defaults to 0.25):         ...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...e]                 backbone_config = config_class.from_dict(backbone_config)          verify_backbone_config_...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         dropout (`float`, *optio...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class DeformableDetrConfig(PreTrained...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `giou_cost`

Occurrences: 4

Context: ...ordinates in the Hungarian matching cost.         giou_cost (`float`, *optional*, defaults to 2):            ...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `giou_loss_coefficient`

Occurrences: 4

Context: ...ng box loss in the object detection loss.         giou_loss_coefficient (`float`, *optional*, defaults to 2):            ...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...nfig": AutoConfig}     attribute_map = {         "hidden_size": "d_model",         "num_attention_heads": "enco...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `in_chans`

Occurrences: 1

Context: ..._levels > 1 else [4]             backbone_kwargs["in_chans"] = num_channels         # Backwards compatibilit...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `init_std`

Occurrences: 4

Context: ...vations inside the fully connected layer.         init_std (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `init_xavier_std`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         init_xavier_std (`float`, *optional*, defaults to 1):            ...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ...n_heads=8,         encoder_layerdrop=0.0,         is_encoder_decoder=True,         activation_function="relu",        ...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ...utils.backbone_utils import verify_backbo...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `mask_loss_coefficient`

Occurrences: 4

Context: ...nding box in the Hungarian matching cost.         mask_loss_coefficient (`float`, *optional*, defaults to 1):            ...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ... num_channels=3,         num_queries=300,         max_position_embeddings=1024,         encoder_layers=6,         encoder_f...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `model_type`

Occurrences: 2

Context: ... >>> configuration = model.config     ```"""      model_type = "deformable_detr"     sub_configs = {"backbone_...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...ap = {         "hidden_size": "d_model",         "num_attention_heads": "encoder_attention_heads",     }      def __ini...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...case it will default to `ResNetConfig()`.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `num_feature_levels`

Occurrences: 5

Context: ...ject' class in the object detection loss.         num_feature_levels (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `num_queries`

Occurrences: 4

Context: ...            The number of input channels.         num_queries (`int`, *optional*, defaults to 300):            ...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...       backbone_config = CONFIG_MAPPING["resnet"](out_features=["stage4"])             elif isinstance(backbone_...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `out_indices`

Occurrences: 2

Context: ...hen loading from a checkpoint             e.g. `{'out_indices': (0, 1, 2, 3)}`. Cannot be specified if `backbon...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `output_stride`

Occurrences: 1

Context: ...    if dilation:                 backbone_kwargs["output_stride"] = 16             backbone_kwargs["out_indices"]...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `position_embedding_type`

Occurrences: 4

Context: ...ss at each decoder layer) are to be used.         position_embedding_type (`str`, *optional*, defaults to `"sine"`):       ...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `return_intermediate`

Occurrences: 1

Context: ...it_std=0.02,         init_xavier_std=1.0,         return_intermediate=True,         auxiliary_loss=False,         posit...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...   ```"""      model_type = "deformable_detr"     sub_configs = {"backbone_config": AutoConfig}     attribute_m...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `tie_encoder_decoder`

Occurrences: 1

Context: ...ecoder=is_encoder_decoder, **kwargs)         self.tie_encoder_decoder = True   __all__ = ["DeformableDetrConfig"] ...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...corresponding pretrained weights from the timm or transformers library. If `use_pretrained_backbone`            ...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         ini...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `two_stage`

Occurrences: 8

Context: ...etrModel`] can detect in a single image. In case `two_stage` is set to `True`, we use             `two_stage_...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `two_stage_num_proposals`

Occurrences: 5

Context: ...`two_stage` is set to `True`, we use             `two_stage_num_proposals` instead.         d_model (`int`, *optional*, def...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 8

Context: ...bone to use when `backbone_config` is `None`. If `use_pretrained_backbone` is `True`, this             will load the corres...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `use_timm_backbone`

Occurrences: 10

Context: ...Config`] for more information.      Args:         use_timm_backbone (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `verify_backbone_config_arguments`

Occurrences: 2

Context: ...mport logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..auto import CONFIG_MAPPING, AutoConfig   l...

[View in documentation](configuration_deformable_detr.py_docs.md)

### `with_box_refine`

Occurrences: 6

Context: ...ed, in case `two_stage` is set to `True`.         with_box_refine (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_deformable_detr.py_docs.md)

