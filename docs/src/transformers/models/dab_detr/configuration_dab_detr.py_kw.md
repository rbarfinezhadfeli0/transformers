# Keywords: configuration_dab_detr.py

**File**: `src/transformers/models/dab_detr/configuration_dab_detr.py`
**Keywords extracted**: 79

---

## Keyword Index

### `AutoBackbone`

Occurrences: 2

Context: ...r the backbone. If set to `False`, will use the [`AutoBackbone`]             API.         backbone_config (`PreT...

[View in documentation](configuration_dab_detr.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...nfig_arguments from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class D...

[View in documentation](configuration_dab_detr.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...rify_backbone_config_arguments from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_dab_detr.py_docs.md)

### `DabDetrConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class DabDetrConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_dab_detr.py_docs.md)

### `DabDetrModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`DabDetrModel`]. It is used to instantiate     a DAB-DETR model...

[View in documentation](configuration_dab_detr.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_dab_detr.py_docs.md)

### `PreTrainedConfig`

Occurrences: 5

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ...utils.backbo...

[View in documentation](configuration_dab_detr.py_docs.md)

### `ResNet`

Occurrences: 1

Context: ...`None`. Initializing the config with the default `ResNet` backbone.")                 backbone_config = CO...

[View in documentation](configuration_dab_detr.py_docs.md)

### `ResNetConfig`

Occurrences: 1

Context: ...se` in which             case it will default to `ResNetConfig()`.         backbone (`str`, *optional*, defaults...

[View in documentation](configuration_dab_detr.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...  ):         if query_dim != 4:             raise ValueError("The query dimensions has to be 4.")          # W...

[View in documentation](configuration_dab_detr.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...heads": "encoder_attention_heads",     }      def __init__(         self,         use_timm_backbone=True,   ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...rchitecture is an encoder-decoder or not.         activation_function (`str` or `function`, *optional*, defaults to `"p...

[View in documentation](configuration_dab_detr.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "num_attention_heads": "encoder_atten...

[View in documentation](configuration_dab_detr.py_docs.md)

### `auxiliary_loss`

Occurrences: 4

Context: ...tion gain in the HM Attention map module.         auxiliary_loss (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `backbone_config`

Occurrences: 16

Context: ...use the [`AutoBackbone`]             API.         backbone_config (`PreTrainedConfig` or `dict`, *optional*):      ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `backbone_kwargs`

Occurrences: 11

Context: ... use pretrained weights for the backbone.         backbone_kwargs (`dict`, *optional*):             Keyword argumen...

[View in documentation](configuration_dab_detr.py_docs.md)

### `backbone_model_type`

Occurrences: 2

Context: ...sinstance(backbone_config, dict):                 backbone_model_type = backbone_config.get("model_type")              ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...Config from ...utils import logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..au...

[View in documentation](configuration_dab_detr.py_docs.md)

### `bbox_cost`

Occurrences: 4

Context: ...ion error in the Hungarian matching cost.         bbox_cost (`float`, *optional*, defaults to 5):            ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `bbox_loss_coefficient`

Occurrences: 4

Context: ...ss in the object detection loss function.         bbox_loss_coefficient (`float`, *optional*, defaults to 5):            ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `class_cost`

Occurrences: 4

Context: ...ported when `use_timm_backbone` = `True`.         class_cost (`float`, *optional*, defaults to 2):            ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `class_embed`

Occurrences: 1

Context: ...er to initialize biases for `enc_score_head` and `class_embed`.             If `None`, `prior_prob` computed as...

[View in documentation](configuration_dab_detr.py_docs.md)

### `cls_loss_coefficient`

Occurrences: 4

Context: ...nding box in the Hungarian matching cost.         cls_loss_coefficient (`float`, *optional*, defaults to 2):            ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...backbone_config.get("model_type")                 config_class = CONFIG_MAPPING[backbone_model_type]            ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ense. """DAB-DETR model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_dab_detr.py_docs.md)

### `dab_detr`

Occurrences: 4

Context: ...ration to that of the DAB-DETR     [IDEA-Research/dab_detr-base](https://huggingface.co/IDEA-Research/dab_de...

[View in documentation](configuration_dab_detr.py_docs.md)

### `decoder_attention_heads`

Occurrences: 4

Context: ...ten named feed-forward) layer in decoder.         decoder_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_dab_detr.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 4

Context: ...6):             Number of decoder layers.         decoder_ffn_dim (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `decoder_layers`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         decoder_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](configuration_dab_detr.py_docs.md)

### `enc_score_head`

Occurrences: 1

Context: ...by the bias initializer to initialize biases for `enc_score_head` and `class_embed`.             If `None`, `prior...

[View in documentation](configuration_dab_detr.py_docs.md)

### `encoder_attention_heads`

Occurrences: 5

Context: ...ten named feed-forward) layer in encoder.         encoder_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_dab_detr.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 4

Context: ...6):             Number of encoder layers.         encoder_ffn_dim (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `encoder_layers`

Occurrences: 5

Context: ...mage. For COCO, we recommend 100 queries.         encoder_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](configuration_dab_detr.py_docs.md)

### `focal_alpha`

Occurrences: 4

Context: ...ed IoU loss in the object detection loss.         focal_alpha (`float`, *optional*, defaults to 0.25):         ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...e]                 backbone_config = config_class.from_dict(backbone_config)             backbone = None     ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         hidden_size (`int`, *opt...

[View in documentation](configuration_dab_detr.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class DabDetrConfig(PreTrainedConfig)...

[View in documentation](configuration_dab_detr.py_docs.md)

### `giou_cost`

Occurrences: 4

Context: ...ordinates in the Hungarian matching cost.         giou_cost (`float`, *optional*, defaults to 2):            ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `giou_loss_coefficient`

Occurrences: 4

Context: ...ng box loss in the object detection loss.         giou_loss_coefficient (`float`, *optional*, defaults to 2):            ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         hidden_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `in_chans`

Occurrences: 1

Context: ...ces"] = [1, 2, 3, 4]             backbone_kwargs["in_chans"] = 3  # num_channels         # Backwards compati...

[View in documentation](configuration_dab_detr.py_docs.md)

### `init_std`

Occurrences: 4

Context: ...vations inside the fully connected layer.         init_std (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `init_xavier_std`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         init_xavier_std (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `initializer_bias_prior_prob`

Occurrences: 4

Context: ...d to the normalized positional encodings.         initializer_bias_prior_prob (`float`, *optional*):             The prior prob...

[View in documentation](configuration_dab_detr.py_docs.md)

### `is_encoder_decoder`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         is_encoder_decoder (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `keep_query_pos`

Occurrences: 4

Context: ... anchor boxes with random initialization.         keep_query_pos (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...sub_configs = {"backbone_config": AutoConfig}     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {      ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ...utils.backbone_utils import verify_backbo...

[View in documentation](configuration_dab_detr.py_docs.md)

### `model_type`

Occurrences: 2

Context: ... >>> configuration = model.config     ```"""      model_type = "dab-detr"     sub_configs = {"backbone_config"...

[View in documentation](configuration_dab_detr.py_docs.md)

### `normalize_before`

Occurrences: 4

Context: ...            Number of pattern embeddings.         normalize_before (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ..."past_key_values"]     attribute_map = {         "num_attention_heads": "encoder_attention_heads",     }      def __ini...

[View in documentation](configuration_dab_detr.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...4]             backbone_kwargs["in_chans"] = 3  # num_channels         # Backwards compatibility         elif no...

[View in documentation](configuration_dab_detr.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...lf.init_xavier_std = init_xavier_std         self.num_hidden_layers = encoder_layers         self.auxiliary_loss = au...

[View in documentation](configuration_dab_detr.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...one`, `prior_prob` computed as `prior_prob = 1 / (num_labels + 1)` while initializing model weights.       Exa...

[View in documentation](configuration_dab_detr.py_docs.md)

### `num_patterns`

Occurrences: 4

Context: ...ginal query (key) in every decoder layer.         num_patterns (`int`, *optional*, defaults to 0):             N...

[View in documentation](configuration_dab_detr.py_docs.md)

### `num_queries`

Occurrences: 4

Context: ...be specified if `backbone_config` is set.         num_queries (`int`, *optional*, defaults to 300):            ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...       backbone_config = CONFIG_MAPPING["resnet"](out_features=["stage4"])             elif isinstance(backbone_...

[View in documentation](configuration_dab_detr.py_docs.md)

### `out_indices`

Occurrences: 2

Context: ...hen loading from a checkpoint             e.g. `{'out_indices': (0, 1, 2, 3)}`. Cannot be specified if `backbon...

[View in documentation](configuration_dab_detr.py_docs.md)

### `output_stride`

Occurrences: 1

Context: ...    if dilation:                 backbone_kwargs["output_stride"] = 16             backbone_kwargs["out_indices"]...

[View in documentation](configuration_dab_detr.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...: AutoConfig}     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "num_attention_he...

[View in documentation](configuration_dab_detr.py_docs.md)

### `prior_prob`

Occurrences: 2

Context: ..._head` and `class_embed`.             If `None`, `prior_prob` computed as `prior_prob = 1 / (num_labels + 1)` ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `query_dim`

Occurrences: 5

Context: ... flatness of positional attention (WIDTH)         query_dim (`int`, *optional*, defaults to 4):             Q...

[View in documentation](configuration_dab_detr.py_docs.md)

### `random_refpoints_xy`

Occurrences: 4

Context: ...represents the size of the output vector.         random_refpoints_xy (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `sine_position_embedding_scale`

Occurrences: 4

Context: ...ormalization layer in the Encoder or not.         sine_position_embedding_scale (`float`, *optional*, defaults to 'None'):       ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...onfig     ```"""      model_type = "dab-detr"     sub_configs = {"backbone_config": AutoConfig}     keys_to_ign...

[View in documentation](configuration_dab_detr.py_docs.md)

### `temperature_height`

Occurrences: 4

Context: ...       Alpha parameter in the focal loss.         temperature_height (`int`, *optional*, defaults to 20):             ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `temperature_width`

Occurrences: 4

Context: ...flatness of positional attention (HEIGHT)         temperature_width (`int`, *optional*, defaults to 20):             ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `tie_encoder_decoder`

Occurrences: 1

Context: ...ecoder=is_encoder_decoder, **kwargs)         self.tie_encoder_decoder = True  # weights have to be tied for this model ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...corresponding pretrained weights from the timm or transformers library. If `use_pretrained_backbone`            ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         ini...

[View in documentation](configuration_dab_detr.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 8

Context: ...bone to use when `backbone_config` is `None`. If `use_pretrained_backbone` is `True`, this             will load the corres...

[View in documentation](configuration_dab_detr.py_docs.md)

### `use_timm_backbone`

Occurrences: 10

Context: ...Config`] for more information.      Args:         use_timm_backbone (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_dab_detr.py_docs.md)

### `verify_backbone_config_arguments`

Occurrences: 2

Context: ...mport logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..auto import CONFIG_MAPPING, AutoConfig   l...

[View in documentation](configuration_dab_detr.py_docs.md)

