# Keywords: configuration_mask2former.py

**File**: `src/transformers/models/mask2former/configuration_mask2former.py`
**Keywords extracted**: 75

---

## Keyword Index

### `AutoBackbone`

Occurrences: 1

Context: ...*):             Keyword arguments to be passed to AutoBackbone when loading from a checkpoint             e.g. `...

[View in documentation](configuration_mask2former.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...nfig_arguments from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class M...

[View in documentation](configuration_mask2former.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...rify_backbone_config_arguments from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_mask2former.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2022 Meta Platforms, Inc.and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_mask2former.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...aults to `False`):             Whether to use pre-LayerNorm or not for transformer decoder.         enforce_i...

[View in documentation](configuration_mask2former.py_docs.md)

### `Mask2FormerConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class Mask2FormerConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_mask2former.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...Former model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_mask2former.py_docs.md)

### `PreTrainedConfig`

Occurrences: 5

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ...utils.backbo...

[View in documentation](configuration_mask2former.py_docs.md)

### `SwinConfig`

Occurrences: 1

Context: ...rainedConfig` or `dict`, *optional*, defaults to `SwinConfig()`):             The configuration of the backbon...

[View in documentation](configuration_mask2former.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...bute_map = {"hidden_size": "hidden_dim"}      def __init__(         self,         backbone_config: Optional[...

[View in documentation](configuration_mask2former.py_docs.md)

### `activation_function`

Occurrences: 3

Context: ...     encoder_feedforward_dim: int = 1024,         activation_function: str = "relu",         encoder_layers: int = 6,  ...

[View in documentation](configuration_mask2former.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...utoConfig}     backbones_supported = ["swin"]     attribute_map = {"hidden_size": "hidden_dim"}      def __init__...

[View in documentation](configuration_mask2former.py_docs.md)

### `auxiliary_logits`

Occurrences: 1

Context: ...ional*):             Should the model output its `auxiliary_logits` or not.      Examples:      ```python     >>> fr...

[View in documentation](configuration_mask2former.py_docs.md)

### `backbone`

Occurrences: 18

Context: ...mer only supports the [Swin Transformer](swin) as backbone.      Args:         backbone_config (`PreTrainedC...

[View in documentation](configuration_mask2former.py_docs.md)

### `backbone_config`

Occurrences: 19

Context: ...ransformer](swin) as backbone.      Args:         backbone_config (`PreTrainedConfig` or `dict`, *optional*, defaul...

[View in documentation](configuration_mask2former.py_docs.md)

### `backbone_kwargs`

Occurrences: 6

Context: ...rom the transformers             library.         backbone_kwargs (`dict`, *optional*):             Keyword argumen...

[View in documentation](configuration_mask2former.py_docs.md)

### `backbone_model_type`

Occurrences: 2

Context: ...if isinstance(backbone_config, dict):             backbone_model_type = backbone_config.pop("model_type")             c...

[View in documentation](configuration_mask2former.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...Config from ...utils import logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..au...

[View in documentation](configuration_mask2former.py_docs.md)

### `backbones_supported`

Occurrences: 3

Context: ...sub_configs = {"backbone_config": AutoConfig}     backbones_supported = ["swin"]     attribute_map = {"hidden_size": "h...

[View in documentation](configuration_mask2former.py_docs.md)

### `class_weight`

Occurrences: 4

Context: ...t to apply to the null (no object) class.         class_weight (`int`, *optional*, defaults to 2.0):            ...

[View in documentation](configuration_mask2former.py_docs.md)

### `common_stride`

Occurrences: 4

Context: ...l             in the Transformer decoder.         common_stride (`int`, *optional*, defaults to 4):             P...

[View in documentation](configuration_mask2former.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...e = backbone_config.pop("model_type")             config_class = CONFIG_MAPPING[backbone_model_type]            ...

[View in documentation](configuration_mask2former.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_mask2former.py_docs.md)

### `decoder_layers`

Occurrences: 5

Context: ...tr encoder used as part of pixel decoder.         decoder_layers (`int`, *optional*, defaults to 10):             ...

[View in documentation](configuration_mask2former.py_docs.md)

### `dice_weight`

Occurrences: 4

Context: ...            The weight for the mask loss.         dice_weight (`int`, *optional*, defaults to 5.0):            ...

[View in documentation](configuration_mask2former.py_docs.md)

### `dim_feedforward`

Occurrences: 4

Context: ...nected layers in the embeddings, encoder.         dim_feedforward (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_mask2former.py_docs.md)

### `drop_path_rate`

Occurrences: 1

Context: ...],                 window_size=7,                 drop_path_rate=0.3,                 use_absolute_embeddings=Fals...

[View in documentation](configuration_mask2former.py_docs.md)

### `each`

Occurrences: 2

Context: ... to 8):             Number of attention heads for each attention layer.         dropout (`float`, *optio...

[View in documentation](configuration_mask2former.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...=3,                 patch_size=4,                 embed_dim=96,                 depths=[2, 2, 18, 2],        ...

[View in documentation](configuration_mask2former.py_docs.md)

### `encoder_feedforward_dim`

Occurrences: 4

Context: ...    Dimensionality of the encoder layers.         encoder_feedforward_dim (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_mask2former.py_docs.md)

### `encoder_layers`

Occurrences: 4

Context: ...tr encoder used as part of pixel decoder.         encoder_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](configuration_mask2former.py_docs.md)

### `enforce_input_projection`

Occurrences: 4

Context: ...LayerNorm or not for transformer decoder.         enforce_input_projection (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_mask2former.py_docs.md)

### `feature_size`

Occurrences: 4

Context: ...be specified if `backbone_config` is set.         feature_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_mask2former.py_docs.md)

### `feature_strides`

Occurrences: 4

Context: ...    the logits from each decoder's stage.         feature_strides (`list[int]`, *optional*, defaults to `[4, 8, 16,...

[View in documentation](configuration_mask2former.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ..._type]             backbone_config = config_class.from_dict(backbone_config)          verify_backbone_config_...

[View in documentation](configuration_mask2former.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class Mask2FormerConfig(PreTrainedCon...

[View in documentation](configuration_mask2former.py_docs.md)

### `hidden_dim`

Occurrences: 5

Context: ...ramid Network features'             size.         hidden_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_mask2former.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...kbones_supported = ["swin"]     attribute_map = {"hidden_size": "hidden_dim"}      def __init__(         self, ...

[View in documentation](configuration_mask2former.py_docs.md)

### `ignore_value`

Occurrences: 4

Context: ...FPN levels used as part of pixel decoder.         ignore_value (`int`, *optional*, defaults to 255):            ...

[View in documentation](configuration_mask2former.py_docs.md)

### `image_size`

Occurrences: 1

Context: ..._config = CONFIG_MAPPING["swin"](                 image_size=224,                 num_channels=3,             ...

[View in documentation](configuration_mask2former.py_docs.md)

### `importance_sample_ratio`

Occurrences: 4

Context: ...sed for calculating no. of sampled points         importance_sample_ratio (`float`, *optional*, defaults to 0.75):         ...

[View in documentation](configuration_mask2former.py_docs.md)

### `init_std`

Occurrences: 4

Context: ...that are sampled via importance sampling.         init_std (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_mask2former.py_docs.md)

### `init_xavier_std`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         init_xavier_std (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_mask2former.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ...utils.backbone_utils import verify_backbo...

[View in documentation](configuration_mask2former.py_docs.md)

### `mask_feature_size`

Occurrences: 4

Context: ...(channels) of the resulting feature maps.         mask_feature_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_mask2former.py_docs.md)

### `mask_weight`

Occurrences: 4

Context: ...   The weight for the cross entropy loss.         mask_weight (`int`, *optional*, defaults to 5.0):            ...

[View in documentation](configuration_mask2former.py_docs.md)

### `model_type`

Occurrences: 4

Context: ...onfiguration = model.config     ```      """      model_type = "mask2former"     sub_configs = {"backbone_conf...

[View in documentation](configuration_mask2former.py_docs.md)

### `no_object_weight`

Occurrences: 4

Context: ...       Number of queries for the decoder.         no_object_weight (`int`, *optional*, defaults to 0.1):            ...

[View in documentation](configuration_mask2former.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...ber of layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_mask2former.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...(                 image_size=224,                 num_channels=3,                 patch_size=4,                 ...

[View in documentation](configuration_mask2former.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...            depths=[2, 2, 18, 2],                 num_heads=[3, 6, 12, 24],                 window_size=7,   ...

[View in documentation](configuration_mask2former.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...ary_logits = output_auxiliary_logits         self.num_hidden_layers = decoder_layers         self.backbone = backbone...

[View in documentation](configuration_mask2former.py_docs.md)

### `num_queries`

Occurrences: 4

Context: ...ategory id to be ignored during training.         num_queries (`int`, *optional*, defaults to 100):            ...

[View in documentation](configuration_mask2former.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...   use_absolute_embeddings=False,                 out_features=["stage1", "stage2", "stage3", "stage4"],        ...

[View in documentation](configuration_mask2former.py_docs.md)

### `out_indices`

Occurrences: 1

Context: ...hen loading from a checkpoint             e.g. `{'out_indices': (0, 1, 2, 3)}`. Cannot be specified if `backbon...

[View in documentation](configuration_mask2former.py_docs.md)

### `output_auxiliary_logits`

Occurrences: 4

Context: ...features generated from backbone network.         output_auxiliary_logits (`bool`, *optional*):             Should the mode...

[View in documentation](configuration_mask2former.py_docs.md)

### `oversample_ratio`

Occurrences: 4

Context: ...sed for sampling during loss calculation.         oversample_ratio (`float`, *optional*, defaults to 3.0):          ...

[View in documentation](configuration_mask2former.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...,                 num_channels=3,                 patch_size=4,                 embed_dim=96,                 ...

[View in documentation](configuration_mask2former.py_docs.md)

### `pre_norm`

Occurrences: 4

Context: ...dforward network for transformer decoder.         pre_norm (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_mask2former.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ... ```      """      model_type = "mask2former"     sub_configs = {"backbone_config": AutoConfig}     backbones_s...

[View in documentation](configuration_mask2former.py_docs.md)

### `train_num_points`

Occurrences: 4

Context: ...            The weight for the dice loss.         train_num_points (`str` or `function`, *optional*, defaults to 125...

[View in documentation](configuration_mask2former.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...corresponding pretrained weights from the timm or transformers library. If `use_pretrained_backbone`            ...

[View in documentation](configuration_mask2former.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         ini...

[View in documentation](configuration_mask2former.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ense. """Mask2Former model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_mask2former.py_docs.md)

### `use_absolute_embeddings`

Occurrences: 1

Context: ...              drop_path_rate=0.3,                 use_absolute_embeddings=False,                 out_features=["stage1", "s...

[View in documentation](configuration_mask2former.py_docs.md)

### `use_auxiliary_loss`

Occurrences: 4

Context: ...tion gain in the HM Attention map module.         use_auxiliary_loss (`boolean``, *optional*, defaults to `True`):    ...

[View in documentation](configuration_mask2former.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 8

Context: ...bone to use when `backbone_config` is `None`. If `use_pretrained_backbone` is `True`, this             will load the corres...

[View in documentation](configuration_mask2former.py_docs.md)

### `use_timm_backbone`

Occurrences: 6

Context: ... use pretrained weights for the backbone.         use_timm_backbone (`bool`, *optional*, `False`):             Whethe...

[View in documentation](configuration_mask2former.py_docs.md)

### `verify_backbone_config_arguments`

Occurrences: 2

Context: ...mport logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..auto import CONFIG_MAPPING, AutoConfig   l...

[View in documentation](configuration_mask2former.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...t in self.backbones_supported:             logger.warning_once(                 f"Backbone {backbone_config.mode...

[View in documentation](configuration_mask2former.py_docs.md)

### `window_size`

Occurrences: 1

Context: ...        num_heads=[3, 6, 12, 24],                 window_size=7,                 drop_path_rate=0.3,           ...

[View in documentation](configuration_mask2former.py_docs.md)

