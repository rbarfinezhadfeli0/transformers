# Keywords: configuration_deta.py

**File**: `src/transformers/models/deprecated/deta/configuration_deta.py`
**Keywords extracted**: 73

---

## Keyword Index

### `AutoBackbone`

Occurrences: 1

Context: ...*):             Keyword arguments to be passed to AutoBackbone when loading from a checkpoint             e.g. `...

[View in documentation](configuration_deta.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...from ....utils import logging from ...auto import CONFIG_MAPPING   logger = logging.get_logger(__name__)   class D...

[View in documentation](configuration_deta.py_docs.md)

### `DetaConfig`

Occurrences: 4

Context: ...G   logger = logging.get_logger(__name__)   class DetaConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_deta.py_docs.md)

### `DetaModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`DetaModel`]. It is used to instantiate a DETA     model acc...

[View in documentation](configuration_deta.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 SenseTime and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_deta.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...t`, *optional*, defaults to 0.0):             The LayerDrop probability for the encoder. See the [LayerDrop p...

[View in documentation](configuration_deta.py_docs.md)

### `PreTrainedConfig`

Occurrences: 5

Context: ...iguration"""  from ....configuration_utils import PreTrainedConfig from ....utils import logging from ...auto import...

[View in documentation](configuration_deta.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...s custom             kernels are not supported by PyTorch ONNX export.      Examples:      ```python     >>...

[View in documentation](configuration_deta.py_docs.md)

### `ResNet`

Occurrences: 1

Context: ...`None`. Initializing the config with the default `ResNet` backbone.")             backbone_config = CONFIG...

[View in documentation](configuration_deta.py_docs.md)

### `ResNetConfig`

Occurrences: 1

Context: ...rainedConfig` or `dict`, *optional*, defaults to `ResNetConfig()`):             The configuration of the backbon...

[View in documentation](configuration_deta.py_docs.md)

### `SenseTime`

Occurrences: 5

Context: ...# coding=utf-8 # Copyright 2022 SenseTime and The HuggingFace Inc. team. All rights reserve...

[View in documentation](configuration_deta.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...    if use_pretrained_backbone:             raise ValueError("Pretrained backbones are not supported yet.")   ...

[View in documentation](configuration_deta.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...heads": "encoder_attention_heads",     }      def __init__(         self,         backbone_config=None,     ...

[View in documentation](configuration_deta.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_deta.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...ten named feed-forward) layer in decoder.         activation_function (`str` or `function`, *optional*, defaults to `"r...

[View in documentation](configuration_deta.py_docs.md)

### `assign_first_stage`

Occurrences: 4

Context: ...       Alpha parameter in the focal loss.         assign_first_stage (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_deta.py_docs.md)

### `assign_second_stage`

Occurrences: 4

Context: ...e overlap is larger than a threshold 0.7.         assign_second_stage (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_deta.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_deta.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...el.config     ```"""      model_type = "deta"     attribute_map = {         "hidden_size": "d_model",         "nu...

[View in documentation](configuration_deta.py_docs.md)

### `auxiliary_loss`

Occurrences: 4

Context: ...1909.11556)             for more details.         auxiliary_loss (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_deta.py_docs.md)

### `backbone_config`

Occurrences: 20

Context: ...Config`] for more information.      Args:         backbone_config (`PreTrainedConfig` or `dict`, *optional*, defaul...

[View in documentation](configuration_deta.py_docs.md)

### `backbone_kwargs`

Occurrences: 7

Context: ...rom the transformers             library.         backbone_kwargs (`dict`, *optional*):             Keyword argumen...

[View in documentation](configuration_deta.py_docs.md)

### `backbone_model_type`

Occurrences: 2

Context: ...sinstance(backbone_config, dict):                 backbone_model_type = backbone_config.pop("model_type")              ...

[View in documentation](configuration_deta.py_docs.md)

### `bbox_cost`

Occurrences: 4

Context: ...ion error in the Hungarian matching cost.         bbox_cost (`float`, *optional*, defaults to 5):            ...

[View in documentation](configuration_deta.py_docs.md)

### `bbox_loss_coefficient`

Occurrences: 4

Context: ...1 loss in the panoptic segmentation loss.         bbox_loss_coefficient (`float`, *optional*, defaults to 5):            ...

[View in documentation](configuration_deta.py_docs.md)

### `class_cost`

Occurrences: 4

Context: ...features. One of `"sine"` or `"learned"`.         class_cost (`float`, *optional*, defaults to 1):            ...

[View in documentation](configuration_deta.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...backbone_config.pop("model_type")                 config_class = CONFIG_MAPPING[backbone_model_type]            ...

[View in documentation](configuration_deta.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...License. """DETA model configuration"""  from ....configuration_utils import PreTrainedConfig from ....utils import log...

[View in documentation](configuration_deta.py_docs.md)

### `d_model`

Occurrences: 6

Context: ...we use `two_stage_num_proposals` instead.         d_model (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_deta.py_docs.md)

### `decoder_attention_heads`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         decoder_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_deta.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         decoder_ffn_dim (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_deta.py_docs.md)

### `decoder_layers`

Occurrences: 4

Context: ...6):             Number of encoder layers.         decoder_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](configuration_deta.py_docs.md)

### `decoder_n_points`

Occurrences: 4

Context: ...l for each attention head in the encoder.         decoder_n_points (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_deta.py_docs.md)

### `dice_loss_coefficient`

Occurrences: 4

Context: ...l loss in the panoptic segmentation loss.         dice_loss_coefficient (`float`, *optional*, defaults to 1):            ...

[View in documentation](configuration_deta.py_docs.md)

### `disable_custom_kernels`

Occurrences: 4

Context: ...ows the first stage assignment procedure.         disable_custom_kernels (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_deta.py_docs.md)

### `encoder_attention_heads`

Occurrences: 6

Context: ...6):             Number of decoder layers.         encoder_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_deta.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 4

Context: ...ten named feed-forward) layer in decoder.         encoder_ffn_dim (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_deta.py_docs.md)

### `encoder_layerdrop`

Occurrences: 4

Context: ...tion gain in the HM Attention map module.         encoder_layerdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_deta.py_docs.md)

### `encoder_layers`

Occurrences: 4

Context: ...56):             Dimension of the layers.         encoder_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](configuration_deta.py_docs.md)

### `encoder_n_points`

Occurrences: 4

Context: ...      The number of input feature levels.         encoder_n_points (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_deta.py_docs.md)

### `eos_coefficient`

Occurrences: 4

Context: ...ed IoU loss in the object detection loss.         eos_coefficient (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_deta.py_docs.md)

### `focal_alpha`

Occurrences: 4

Context: ... the predictions from the previous layer.         focal_alpha (`float`, *optional*, defaults to 0.25):         ...

[View in documentation](configuration_deta.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...e]                 backbone_config = config_class.from_dict(backbone_config)          if backbone_kwargs is n...

[View in documentation](configuration_deta.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         dropout (`float`, *optio...

[View in documentation](configuration_deta.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... ...auto import CONFIG_MAPPING   logger = logging.get_logger(__name__)   class DetaConfig(PreTrainedConfig):  ...

[View in documentation](configuration_deta.py_docs.md)

### `giou_cost`

Occurrences: 4

Context: ...ordinates in the Hungarian matching cost.         giou_cost (`float`, *optional*, defaults to 2):            ...

[View in documentation](configuration_deta.py_docs.md)

### `giou_loss_coefficient`

Occurrences: 4

Context: ...ng box loss in the object detection loss.         giou_loss_coefficient (`float`, *optional*, defaults to 2):            ...

[View in documentation](configuration_deta.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...odel_type = "deta"     attribute_map = {         "hidden_size": "d_model",         "num_attention_heads": "enco...

[View in documentation](configuration_deta.py_docs.md)

### `init_std`

Occurrences: 4

Context: ...vations inside the fully connected layer.         init_std (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_deta.py_docs.md)

### `init_xavier_std`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         init_xavier_std (`float`, *optional*, defaults to 1):            ...

[View in documentation](configuration_deta.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ...n_heads=8,         encoder_layerdrop=0.0,         is_encoder_decoder=True,         activation_function="relu",        ...

[View in documentation](configuration_deta.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ils import PreTrainedConfig from ....utils import logging from ...auto import CONFIG_MAPPING   logger = log...

[View in documentation](configuration_deta.py_docs.md)

### `mask_loss_coefficient`

Occurrences: 4

Context: ...nding box in the Hungarian matching cost.         mask_loss_coefficient (`float`, *optional*, defaults to 1):            ...

[View in documentation](configuration_deta.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...one_kwargs=None,         num_queries=900,         max_position_embeddings=2048,         encoder_layers=6,         encoder_f...

[View in documentation](configuration_deta.py_docs.md)

### `model_type`

Occurrences: 2

Context: ... >>> configuration = model.config     ```"""      model_type = "deta"     attribute_map = {         "hidden_si...

[View in documentation](configuration_deta.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...ap = {         "hidden_size": "d_model",         "num_attention_heads": "encoder_attention_heads",     }      def __ini...

[View in documentation](configuration_deta.py_docs.md)

### `num_feature_levels`

Occurrences: 4

Context: ...ject' class in the object detection loss.         num_feature_levels (`int`, *optional*, defaults to 5):             T...

[View in documentation](configuration_deta.py_docs.md)

### `num_queries`

Occurrences: 4

Context: ...be specified if `backbone_config` is set.         num_queries (`int`, *optional*, defaults to 900):            ...

[View in documentation](configuration_deta.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...       backbone_config = CONFIG_MAPPING["resnet"](out_features=["stage2", "stage3", "stage4"])         else:    ...

[View in documentation](configuration_deta.py_docs.md)

### `out_indices`

Occurrences: 1

Context: ...hen loading from a checkpoint             e.g. `{'out_indices': (0, 1, 2, 3)}`. Cannot be specified if `backbon...

[View in documentation](configuration_deta.py_docs.md)

### `position_embedding_type`

Occurrences: 4

Context: ...ss at each decoder layer) are to be used.         position_embedding_type (`str`, *optional*, defaults to `"sine"`):       ...

[View in documentation](configuration_deta.py_docs.md)

### `return_intermediate`

Occurrences: 1

Context: ...it_std=0.02,         init_xavier_std=1.0,         return_intermediate=True,         auxiliary_loss=False,         posit...

[View in documentation](configuration_deta.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...       return self.d_model      @property     def sub_configs(self):         return (             {"backbone_co...

[View in documentation](configuration_deta.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...corresponding pretrained weights from the timm or transformers library. If `use_pretrained_backbone`            ...

[View in documentation](configuration_deta.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         ini...

[View in documentation](configuration_deta.py_docs.md)

### `two_stage`

Occurrences: 8

Context: ...an             detect in a single image. In case `two_stage` is set to `True`, we use `two_stage_num_proposal...

[View in documentation](configuration_deta.py_docs.md)

### `two_stage_num_proposals`

Occurrences: 5

Context: ...ge. In case `two_stage` is set to `True`, we use `two_stage_num_proposals` instead.         d_model (`int`, *optional*, def...

[View in documentation](configuration_deta.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 7

Context: ...bone to use when `backbone_config` is `None`. If `use_pretrained_backbone` is `True`, this             will load the corres...

[View in documentation](configuration_deta.py_docs.md)

### `use_timm_backbone`

Occurrences: 4

Context: ... use pretrained weights for the backbone.         use_timm_backbone (`bool`, *optional*, `False`):             Whethe...

[View in documentation](configuration_deta.py_docs.md)

### `with_box_refine`

Occurrences: 6

Context: ...ed, in case `two_stage` is set to `True`.         with_box_refine (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_deta.py_docs.md)

