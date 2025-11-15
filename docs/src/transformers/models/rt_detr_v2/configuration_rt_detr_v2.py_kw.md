# Keywords: configuration_rt_detr_v2.py

**File**: `src/transformers/models/rt_detr_v2/configuration_rt_detr_v2.py`
**Keywords extracted**: 102

---

## Keyword Index

### `AutoBackbone`

Occurrences: 1

Context: ...*):             Keyword arguments to be passed to AutoBackbone when loading from a checkpoint             e.g. `...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...nfig_arguments from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class R...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...rify_backbone_config_arguments from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Baidu Inc and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `HybridEncoder`

Occurrences: 1

Context: ...,         backbone_kwargs=None,         # encoder HybridEncoder         encoder_hidden_dim=256,         encoder_i...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ... the License.  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ...utils.backbo...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `RTDetrV2Config`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class RTDetrV2Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `ResNet`

Occurrences: 1

Context: ...nitializing the config with the default `RTDetrV2-ResNet` backbone."             )             backbone_mo...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...heads": "encoder_attention_heads",     }      def __init__(         self,         initializer_range=0.01,   ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...        The ratio for all dropout layers.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         activation_function (`str`, *optional*, defaults to `"silu"`):       ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `anchor_image_size`

Occurrences: 4

Context: ...decoder should be learned during training         anchor_image_size (`tuple[int, int]`, *optional*):             Heig...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...ig}     layer_types = ["basic", "bottleneck"]     attribute_map = {         "hidden_size": "d_model",         "nu...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `auxiliary_loss`

Occurrences: 4

Context: ...r informing if focal loss should be used.         auxiliary_loss (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `backbone_config`

Occurrences: 16

Context: ...n used by the batch normalization layers.         backbone_config (`Dict`, *optional*, defaults to `RTDetrV2ResNetC...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `backbone_kwargs`

Occurrences: 6

Context: ...tch normalization layers in the backbone.         backbone_kwargs (`dict`, *optional*):             Keyword argumen...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `backbone_model_type`

Occurrences: 4

Context: ...trV2-ResNet` backbone."             )             backbone_model_type = "rt_detr_resnet"             config_class = CON...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...Config from ...utils import logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..au...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `batch_norm_eps`

Occurrences: 4

Context: ...n used by the layer normalization layers.         batch_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `box_noise_scale`

Occurrences: 4

Context: ...ls to which random noise should be added.         box_noise_scale (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `class_embed`

Occurrences: 1

Context: ...er to initialize biases for `enc_score_head` and `class_embed`.             If `None`, `prior_prob` computed as...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `config_class`

Occurrences: 4

Context: ...ackbone_model_type = "rt_detr_resnet"             config_class = CONFIG_MAPPING[backbone_model_type]            ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ons and # limitations under the License.  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `d_model`

Occurrences: 6

Context: ...sion size of RepVGGBlock and CSPRepLayer.         d_model (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `decoder_activation_function`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         decoder_activation_function (`str`, *optional*, defaults to `"relu"`):       ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `decoder_attention_heads`

Occurrences: 4

Context: ...6):             Number of decoder layers.         decoder_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 4

Context: ...ulti level features dimension for decoder         decoder_ffn_dim (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `decoder_in_channels`

Occurrences: 4

Context: ...0):             Number of object queries.         decoder_in_channels (`list`, *optional*, defaults to `[256, 256, 256]...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `decoder_layers`

Occurrences: 4

Context: ...l for each attention head in the decoder.         decoder_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `decoder_method`

Occurrences: 4

Context: ... to the attention offsets in the decoder.         decoder_method (`str`, *optional*, defaults to `"default"`):    ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `decoder_n_levels`

Occurrences: 4

Context: ...ject' class in the object detection loss.         decoder_n_levels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `decoder_n_points`

Occurrences: 4

Context: ...      The number of input feature levels.         decoder_n_points (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `decoder_offset_scale`

Occurrences: 4

Context: ...er of feature levels used by the decoder.         decoder_offset_scale (`float`, *optional*, defaults to 0.5):          ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `downsample_in_bottleneck`

Occurrences: 1

Context: ... downsample_in_first_stage=False,                 downsample_in_bottleneck=False,                 out_features=None,        ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `downsample_in_first_stage`

Occurrences: 1

Context: ...               hidden_act="relu",                 downsample_in_first_stage=False,                 downsample_in_bottleneck=F...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...(                 num_channels=3,                 embedding_size=64,                 hidden_sizes=[256, 512, 1024,...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `enc_score_head`

Occurrences: 1

Context: ...by the bias initializer to initialize biases for `enc_score_head` and `class_embed`.             If `None`, `prior...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `encode_proj_layers`

Occurrences: 4

Context: ...vations inside the fully connected layer.         encode_proj_layers (`list[int]`, *optional*, defaults to `[2]`):    ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `encoder_activation_function`

Occurrences: 4

Context: ... used to create the positional encodings.         encoder_activation_function (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `encoder_attention_heads`

Occurrences: 6

Context: ...ten named feed-forward) layer in decoder.         encoder_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 4

Context: ...otal of layers to be used by the encoder.         encoder_ffn_dim (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `encoder_hidden_dim`

Occurrences: 4

Context: ...be specified if `backbone_config` is set.         encoder_hidden_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `encoder_in_channels`

Occurrences: 4

Context: ...imension of the layers in hybrid encoder.         encoder_in_channels (`list`, *optional*, defaults to `[512, 1024, 204...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `encoder_layers`

Occurrences: 4

Context: ...        Strides used in each feature map.         encoder_layers (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `eos_coefficient`

Occurrences: 4

Context: ...ed IoU loss in the object detection loss.         eos_coefficient (`float`, *optional*, defaults to 0.0001):       ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `eval_size`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         eval_size (`tuple[int, int]`, *optional*):             Heig...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `feat_strides`

Occurrences: 4

Context: ...  Multi level features input for encoder.         feat_strides (`list[int]`, *optional*, defaults to `[8, 16, 32...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `focal_loss_alpha`

Occurrences: 4

Context: ...ss at each decoder layer) are to be used.         focal_loss_alpha (`float`, *optional*, defaults to 0.75):         ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `focal_loss_gamma`

Occurrences: 4

Context: ...ter alpha used to compute the focal loss.         focal_loss_gamma (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `freeze_backbone_batch_norms`

Occurrences: 4

Context: ...rom the transformers             library.         freeze_backbone_batch_norms (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ..._type]             backbone_config = config_class.from_dict(backbone_config)          verify_backbone_config_...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `gelu_new`

Occurrences: 3

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         activation_function (`st...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class RTDetrV2Config(PreTrainedConfig...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...         layer_type="bottleneck",                 hidden_act="relu",                 downsample_in_first_stage...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `hidden_expansion`

Occurrences: 4

Context: ...ion and             feed-forward modules.         hidden_expansion (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...ic", "bottleneck"]     attribute_map = {         "hidden_size": "d_model",         "num_attention_heads": "enco...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `hidden_sizes`

Occurrences: 1

Context: ...               embedding_size=64,                 hidden_sizes=[256, 512, 1024, 2048],                 depths=[3...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `initializer_bias_prior_prob`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         initializer_bias_prior_prob (`float`, *optional*):             The prior prob...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...Config`] for more information.      Args:         initializer_range (`float`, *optional*, defaults to 0.01):         ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `is_encoder_decoder`

Occurrences: 4

Context: ... the predictions from the previous layer.         is_encoder_decoder (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `label_noise_ratio`

Occurrences: 4

Context: ...ies to be used for contrastive denoising.         label_noise_ratio (`float`, *optional*, defaults to 0.5):          ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...s + 1)` while initializing model weights.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `layer_type`

Occurrences: 1

Context: ...             depths=[3, 4, 6, 3],                 layer_type="bottleneck",                 hidden_act="relu", ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `layer_types`

Occurrences: 1

Context: ...sub_configs = {"backbone_config": AutoConfig}     layer_types = ["basic", "bottleneck"]     attribute_map = {  ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `learn_initial_query`

Occurrences: 4

Context: ... noise to be added to the bounding boxes.         learn_initial_query (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ...utils.backbone_utils import verify_backbo...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `loss`

Occurrences: 14

Context: ....0):             The relative weight of the class loss used by the Hungarian Matcher.         matcher_bb...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `matcher_alpha`

Occurrences: 4

Context: ...tecture has an encoder decoder structure.         matcher_alpha (`float`, *optional*, defaults to 0.25):         ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `matcher_bbox_cost`

Occurrences: 4

Context: ...class loss used by the Hungarian Matcher.         matcher_bbox_cost (`float`, *optional*, defaults to 5.0):          ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `matcher_class_cost`

Occurrences: 4

Context: ...eter gamma used by the Hungarian Matcher.         matcher_class_cost (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `matcher_gamma`

Occurrences: 4

Context: ...eter alpha used by the Hungarian Matcher.         matcher_gamma (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `matcher_giou_cost`

Occurrences: 4

Context: ...g box loss used by the Hungarian Matcher.         matcher_giou_cost (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...configuration = model.config     ```     """      model_type = "rt_detr_v2"     sub_configs = {"backbone_confi...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `normalize_before`

Occurrences: 4

Context: ...king             into account the stride.         normalize_before (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...ap = {         "hidden_size": "d_model",         "num_attention_heads": "encoder_attention_heads",     }      def __ini...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...  backbone_config = config_class(                 num_channels=3,                 embedding_size=64,            ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `num_denoising`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         num_denoising (`int`, *optional*, defaults to 100):            ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `num_feature_levels`

Occurrences: 4

Context: ...ten named feed-forward) layer in decoder.         num_feature_levels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...one`, `prior_prob` computed as `prior_prob = 1 / (num_labels + 1)` while initializing model weights.         l...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `num_queries`

Occurrences: 4

Context: ...ion of the layers exclude hybrid encoder.         num_queries (`int`, *optional*, defaults to 300):            ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...  downsample_in_bottleneck=False,                 out_features=None,                 out_indices=[2, 3, 4],     ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `out_indices`

Occurrences: 2

Context: ...hen loading from a checkpoint             e.g. `{'out_indices': (0, 1, 2, 3)}`. Cannot be specified if `backbon...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `positional_encoding_temperature`

Occurrences: 4

Context: ...ojected layers to be used in the encoder.         positional_encoding_temperature (`int`, *optional*, defaults to 10000):          ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `prior_prob`

Occurrences: 2

Context: ..._head` and `class_embed`.             If `None`, `prior_prob` computed as `prior_prob = 1 / (num_labels + 1)` ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `rt_detr_resnet`

Occurrences: 1

Context: ...             )             backbone_model_type = "rt_detr_resnet"             config_class = CONFIG_MAPPING[backbo...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...   ```     """      model_type = "rt_detr_v2"     sub_configs = {"backbone_config": AutoConfig}     layer_types...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `tie_encoder_decoder`

Occurrences: 1

Context: ...ecoder=is_encoder_decoder, **kwargs)         self.tie_encoder_decoder = True   __all__ = ["RTDetrV2Config"] ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...   This file was automatically generated from src/transformers/models/rt_detr_v2/modular_rt_detr_v2.py. #       ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.01):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         ini...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `use_focal_loss`

Occurrences: 4

Context: ...ou loss of used by the Hungarian Matcher.         use_focal_loss (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 8

Context: ...bone to use when `backbone_config` is `None`. If `use_pretrained_backbone` is `True`, this             will load the corres...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `use_timm_backbone`

Occurrences: 6

Context: ... use pretrained weights for the backbone.         use_timm_backbone (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `verify_backbone_config_arguments`

Occurrences: 2

Context: ...mport logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..auto import CONFIG_MAPPING, AutoConfig   l...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `weight_loss_bbox`

Occurrences: 4

Context: ...ifocal loss in the object detection loss.         weight_loss_bbox (`float`, *optional*, defaults to 5.0):          ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `weight_loss_giou`

Occurrences: 4

Context: ...ng box loss in the object detection loss.         weight_loss_giou (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `weight_loss_vfl`

Occurrences: 4

Context: ...ter gamma used to compute the focal loss.         weight_loss_vfl (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

### `with_box_refine`

Occurrences: 4

Context: ...ne, automatic generate anchor is applied.         with_box_refine (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_rt_detr_v2.py_docs.md)

