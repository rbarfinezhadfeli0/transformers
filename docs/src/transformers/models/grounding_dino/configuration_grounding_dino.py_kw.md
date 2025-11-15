# Keywords: configuration_grounding_dino.py

**File**: `src/transformers/models/grounding_dino/configuration_grounding_dino.py`
**Keywords extracted**: 79

---

## Keyword Index

### `AutoBackbone`

Occurrences: 1

Context: ...*):             Keyword arguments to be passed to AutoBackbone when loading from a checkpoint             e.g. `...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `AutoConfig`

Occurrences: 4

Context: ...nfig_arguments from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class G...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `BertConfig`

Occurrences: 2

Context: ...nion[AutoConfig, dict]`, *optional*, defaults to `BertConfig`):             The config object or dictionary of...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 5

Context: ...rify_backbone_config_arguments from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `GroundingDinoConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class GroundingDinoConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `GroundingDinoModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`GroundingDinoModel`]. It is used to instantiate a     Grounding DINO...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `PreTrainedConfig`

Occurrences: 5

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ...utils.backbo...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...s custom             kernels are not supported by PyTorch ONNX export.         max_text_len (`int`, *option...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `ResNetConfig`

Occurrences: 1

Context: ...rainedConfig` or `dict`, *optional*, defaults to `ResNetConfig()`):             The configuration of the backbon...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...d not decoder_bbox_embed_share:             raise ValueError("If two_stage_bbox_embed_share is True, decoder_b...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...heads": "encoder_attention_heads",     }      def __init__(         self,         backbone_config=None,     ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...del is used as an encoder/decoder or not.         activation_function (`str` or `function`, *optional*, defaults to `"r...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...nfig": AutoConfig, "text_config": AutoConfig}     attribute_map = {         "hidden_size": "d_model",         "nu...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `auxiliary_loss`

Occurrences: 4

Context: ...vations inside the fully connected layer.         auxiliary_loss (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `backbone_config`

Occurrences: 16

Context: ...Config`] for more information.      Args:         backbone_config (`PreTrainedConfig` or `dict`, *optional*, defaul...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `backbone_kwargs`

Occurrences: 6

Context: ...rom the transformers             library.         backbone_kwargs (`dict`, *optional*):             Keyword argumen...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `backbone_model_type`

Occurrences: 2

Context: ...if isinstance(backbone_config, dict):             backbone_model_type = backbone_config.pop("model_type")             c...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...Config from ...utils import logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..au...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `bbox_cost`

Occurrences: 4

Context: ...ion error in the Hungarian matching cost.         bbox_cost (`float`, *optional*, defaults to 5.0):          ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `bbox_loss_coefficient`

Occurrences: 4

Context: ...nding box in the Hungarian matching cost.         bbox_loss_coefficient (`float`, *optional*, defaults to 5.0):          ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `class_cost`

Occurrences: 4

Context: ...er for iterative bounding box refinement.         class_cost (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...e = backbone_config.pop("model_type")             config_class = CONFIG_MAPPING[backbone_model_type]            ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ..."""Grounding DINO model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `d_model`

Occurrences: 5

Context: ... `"silu"` and `"gelu_new"` are supported.         d_model (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `decoder_attention_heads`

Occurrences: 4

Context: ...ten named feed-forward) layer in decoder.         decoder_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `decoder_bbox_embed_share`

Occurrences: 6

Context: ...       The dimension of the query vector.         decoder_bbox_embed_share (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 4

Context: ...6):             Number of decoder layers.         decoder_ffn_dim (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `decoder_layers`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         decoder_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `decoder_n_points`

Occurrences: 4

Context: ...l for each attention head in the encoder.         decoder_n_points (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `disable_custom_kernels`

Occurrences: 4

Context: ...       Alpha parameter in the focal loss.         disable_custom_kernels (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...,                 image_size=224,                 embed_dim=96,                 depths=[2, 2, 6, 2],         ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `embedding_init_target`

Occurrences: 4

Context: ... The dropout ratio for the fusion module.         embedding_init_target (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `encoder_attention_heads`

Occurrences: 5

Context: ...ten named feed-forward) layer in decoder.         encoder_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 4

Context: ...6):             Number of encoder layers.         encoder_ffn_dim (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `encoder_layers`

Occurrences: 4

Context: ...DinoModel`] can detect in a single image.         encoder_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `encoder_n_points`

Occurrences: 4

Context: ...      The number of input feature levels.         encoder_n_points (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `focal_alpha`

Occurrences: 4

Context: ...ed IoU loss in the object detection loss.         focal_alpha (`float`, *optional*, defaults to 0.25):         ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ..._type]             backbone_config = config_class.from_dict(backbone_config)          verify_backbone_config_...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `fusion_dropout`

Occurrences: 4

Context: ...The droppath ratio for the fusion module.         fusion_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `fusion_droppath`

Occurrences: 4

Context: ... The dropout ratio for the text enhancer.         fusion_droppath (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         d_model (`int`, *optiona...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class GroundingDinoConfig(PreTrainedC...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `giou_cost`

Occurrences: 4

Context: ...ordinates in the Hungarian matching cost.         giou_cost (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `giou_loss_coefficient`

Occurrences: 4

Context: ...ng box loss in the object detection loss.         giou_loss_coefficient (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...nfig": AutoConfig}     attribute_map = {         "hidden_size": "d_model",         "num_attention_heads": "enco...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...](                 window_size=7,                 image_size=224,                 embed_dim=96,               ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `init_std`

Occurrences: 4

Context: ...at is used together with vision backbone.         init_std (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `is_encoder_decoder`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         is_encoder_decoder (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ...utils.backbone_utils import verify_backbo...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `max_text_len`

Occurrences: 4

Context: ...are not supported by PyTorch ONNX export.         max_text_len (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `model_type`

Occurrences: 5

Context: ... >>> configuration = model.config     ```"""      model_type = "grounding-dino"     sub_configs = {"backbone_c...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...ap = {         "hidden_size": "d_model",         "num_attention_heads": "encoder_attention_heads",     }      def __ini...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `num_feature_levels`

Occurrences: 4

Context: ...features. One of `"sine"` or `"learned"`.         num_feature_levels (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...             depths=[2, 2, 6, 2],                 num_heads=[3, 6, 12, 24],                 out_indices=[2, 3...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `num_queries`

Occurrences: 4

Context: ...bject or dictionary of the text backbone.         num_queries (`int`, *optional*, defaults to 900):            ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `out_indices`

Occurrences: 2

Context: ...hen loading from a checkpoint             e.g. `{'out_indices': (0, 1, 2, 3)}`. Cannot be specified if `backbon...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `position_embedding_type`

Occurrences: 4

Context: ...ss at each decoder layer) are to be used.         position_embedding_type (`str`, *optional*, defaults to `"sine"`):       ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `positional_embedding_temperature`

Occurrences: 4

Context: ...e region proposal             generation.         positional_embedding_temperature (`float`, *optional*, defaults to 20):           ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `query_dim`

Occurrences: 4

Context: ...ialize the target with Embedding weights.         query_dim (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...    ```"""      model_type = "grounding-dino"     sub_configs = {"backbone_config": AutoConfig, "text_config": ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `text_config`

Occurrences: 16

Context: ...be specified if `backbone_config` is set.         text_config (`Union[AutoConfig, dict]`, *optional*, defaults ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `text_enhancer_dropout`

Occurrences: 4

Context: ...    The maximum length of the text input.         text_enhancer_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `tie_encoder_decoder`

Occurrences: 2

Context: ...ecoder=is_encoder_decoder, **kwargs)         self.tie_encoder_decoder = True         self.tie_encoder_decoder = True   ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...corresponding pretrained weights from the timm or transformers library. If `use_pretrained_backbone`            ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `two_stage`

Occurrences: 4

Context: ...l for each attention head in the decoder.         two_stage (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `two_stage_bbox_embed_share`

Occurrences: 6

Context: ...x regression head for all decoder layers.         two_stage_bbox_embed_share (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 8

Context: ...bone to use when `backbone_config` is `None`. If `use_pretrained_backbone` is `True`, this             will load the corres...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `use_timm_backbone`

Occurrences: 6

Context: ... use pretrained weights for the backbone.         use_timm_backbone (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `verify_backbone_config_arguments`

Occurrences: 2

Context: ...mport logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..auto import CONFIG_MAPPING, AutoConfig   l...

[View in documentation](configuration_grounding_dino.py_docs.md)

### `window_size`

Occurrences: 1

Context: ..._config = CONFIG_MAPPING["swin"](                 window_size=7,                 image_size=224,               ...

[View in documentation](configuration_grounding_dino.py_docs.md)

