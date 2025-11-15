# Keywords: configuration_maskformer.py

**File**: `src/transformers/models/maskformer/configuration_maskformer.py`
**Keywords extracted**: 68

---

## Keyword Index

### `AutoBackbone`

Occurrences: 1

Context: ...*):             Keyword arguments to be passed to AutoBackbone when loading from a checkpoint             e.g. `...

[View in documentation](configuration_maskformer.py_docs.md)

### `AutoConfig`

Occurrences: 3

Context: ...nfig_arguments from ..auto import CONFIG_MAPPING, AutoConfig from ..detr import DetrConfig from ..swin import ...

[View in documentation](configuration_maskformer.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...rify_backbone_config_arguments from ..auto import CONFIG_MAPPING, AutoConfig from ..detr import DetrConfig from .....

[View in documentation](configuration_maskformer.py_docs.md)

### `DetrConfig`

Occurrences: 2

Context: ...ort CONFIG_MAPPING, AutoConfig from ..detr import DetrConfig from ..swin import SwinConfig   logger = logging....

[View in documentation](configuration_maskformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2022 Meta Platforms, Inc.and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_maskformer.py_docs.md)

### `MaskFormer`

Occurrences: 6

Context: ...rmissions and # limitations under the License. """MaskFormer model configuration"""  from typing import Option...

[View in documentation](configuration_maskformer.py_docs.md)

### `MaskFormerConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class MaskFormerConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_maskformer.py_docs.md)

### `MaskFormerForInstanceSegmentationOutput`

Occurrences: 1

Context: ...l*, defaults to `False`):             If `True` [`MaskFormerForInstanceSegmentationOutput`] will contain the auxiliary losses computed usin...

[View in documentation](configuration_maskformer.py_docs.md)

### `MaskFormerModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`MaskFormerModel`]. It is used to instantiate a     MaskFormer mod...

[View in documentation](configuration_maskformer.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...Former model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_maskformer.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ...utils.backbo...

[View in documentation](configuration_maskformer.py_docs.md)

### `SwinConfig`

Occurrences: 2

Context: ... from ..detr import DetrConfig from ..swin import SwinConfig   logger = logging.get_logger(__name__)   class M...

[View in documentation](configuration_maskformer.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ... `auxiliary_logits` or not.      Raises:         `ValueError`:             Raised if the backbone model type s...

[View in documentation](configuration_maskformer.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...swin"]     decoders_supported = ["detr"]      def __init__(         self,         fpn_feature_size: int = 25...

[View in documentation](configuration_maskformer.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...g": AutoConfig, "decoder_config": AutoConfig}     attribute_map = {"hidden_size": "mask_feature_size"}     backbo...

[View in documentation](configuration_maskformer.py_docs.md)

### `auxiliary_logits`

Occurrences: 1

Context: ...ional*):             Should the model output its `auxiliary_logits` or not.      Raises:         `ValueError`:      ...

[View in documentation](configuration_maskformer.py_docs.md)

### `backbone_config`

Occurrences: 18

Context: ...        logits from each decoder's stage.         backbone_config (`Dict`, *optional*):             The configurati...

[View in documentation](configuration_maskformer.py_docs.md)

### `backbone_kwargs`

Occurrences: 6

Context: ...rom the transformers             library.         backbone_kwargs (`dict`, *optional*):             Keyword argumen...

[View in documentation](configuration_maskformer.py_docs.md)

### `backbone_model_type`

Occurrences: 2

Context: ...if isinstance(backbone_config, dict):             backbone_model_type = backbone_config.pop("model_type")             c...

[View in documentation](configuration_maskformer.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...Config from ...utils import logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..au...

[View in documentation](configuration_maskformer.py_docs.md)

### `backbones_supported`

Occurrences: 3

Context: ...te_map = {"hidden_size": "mask_feature_size"}     backbones_supported = ["resnet", "swin"]     decoders_supported = ["d...

[View in documentation](configuration_maskformer.py_docs.md)

### `config_class`

Occurrences: 4

Context: ...e = backbone_config.pop("model_type")             config_class = CONFIG_MAPPING[backbone_model_type]            ...

[View in documentation](configuration_maskformer.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_maskformer.py_docs.md)

### `cross_entropy_weight`

Occurrences: 4

Context: ...            The weight for the dice loss.         cross_entropy_weight (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_maskformer.py_docs.md)

### `decoder_config`

Occurrences: 15

Context: ...be specified if `backbone_config` is set.         decoder_config (`Dict`, *optional*):             The configurati...

[View in documentation](configuration_maskformer.py_docs.md)

### `decoder_type`

Occurrences: 4

Context: ... verify that the decoder is supported             decoder_type = (                 decoder_config.pop("model_typ...

[View in documentation](configuration_maskformer.py_docs.md)

### `decoders_supported`

Occurrences: 3

Context: ...     backbones_supported = ["resnet", "swin"]     decoders_supported = ["detr"]      def __init__(         self,      ...

[View in documentation](configuration_maskformer.py_docs.md)

### `dice_weight`

Occurrences: 4

Context: ...tion gain in the HM Attention map module.         dice_weight (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_maskformer.py_docs.md)

### `drop_path_rate`

Occurrences: 1

Context: ...,                 window_size=12,                 drop_path_rate=0.3,                 out_features=["stage1", "sta...

[View in documentation](configuration_maskformer.py_docs.md)

### `each`

Occurrences: 1

Context: ...losses computed using the             logits from each decoder's stage.         backbone_config (`Dict`,...

[View in documentation](configuration_maskformer.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...=3,                 patch_size=4,                 embed_dim=128,                 depths=[2, 2, 18, 2],       ...

[View in documentation](configuration_maskformer.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...   self.num_attention_heads = self.decoder_config.encoder_attention_heads         self.num_hidden_layers = self.decoder_con...

[View in documentation](configuration_maskformer.py_docs.md)

### `fpn_feature_size`

Occurrences: 3

Context: ...["detr"]      def __init__(         self,         fpn_feature_size: int = 256,         mask_feature_size: int = 256,...

[View in documentation](configuration_maskformer.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ..._type]             backbone_config = config_class.from_dict(backbone_config)          verify_backbone_config_...

[View in documentation](configuration_maskformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... from ..swin import SwinConfig   logger = logging.get_logger(__name__)   class MaskFormerConfig(PreTrainedConf...

[View in documentation](configuration_maskformer.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...ecoder_config": AutoConfig}     attribute_map = {"hidden_size": "mask_feature_size"}     backbones_supported = ...

[View in documentation](configuration_maskformer.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...    backbone_config = SwinConfig(                 image_size=384,                 num_channels=3,             ...

[View in documentation](configuration_maskformer.py_docs.md)

### `init_std`

Occurrences: 4

Context: ...detr-resnet-50`             will be used.         init_std (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_maskformer.py_docs.md)

### `init_xavier_std`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         init_xavier_std (`float`, *optional*, defaults to 1):            ...

[View in documentation](configuration_maskformer.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ...utils.backbone_utils import verify_backbo...

[View in documentation](configuration_maskformer.py_docs.md)

### `mask_feature_size`

Occurrences: 5

Context: ...ransformer](swin) as backbone.      Args:         mask_feature_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_maskformer.py_docs.md)

### `mask_weight`

Occurrences: 4

Context: ...   The weight for the cross entropy loss.         mask_weight (`float`, *optional*, defaults to 20.0):         ...

[View in documentation](configuration_maskformer.py_docs.md)

### `model_type`

Occurrences: 6

Context: ...onfiguration = model.config     ```      """      model_type = "maskformer"     sub_configs = {"backbone_confi...

[View in documentation](configuration_maskformer.py_docs.md)

### `no_object_weight`

Occurrences: 4

Context: ...ramid Network features'             size.         no_object_weight (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_maskformer.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...ry_logits = output_auxiliary_logits          self.num_attention_heads = self.decoder_config.encoder_attention_heads    ...

[View in documentation](configuration_maskformer.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...(                 image_size=384,                 num_channels=3,                 patch_size=4,                 ...

[View in documentation](configuration_maskformer.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...            depths=[2, 2, 18, 2],                 num_heads=[4, 8, 16, 32],                 window_size=12,  ...

[View in documentation](configuration_maskformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...coder_config.encoder_attention_heads         self.num_hidden_layers = self.decoder_config.num_hidden_layers         s...

[View in documentation](configuration_maskformer.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...              drop_path_rate=0.3,                 out_features=["stage1", "stage2", "stage3", "stage4"],        ...

[View in documentation](configuration_maskformer.py_docs.md)

### `out_indices`

Occurrences: 1

Context: ...hen loading from a checkpoint             e.g. `{'out_indices': (0, 1, 2, 3)}`. Cannot be specified if `backbon...

[View in documentation](configuration_maskformer.py_docs.md)

### `output_auxiliary_logits`

Occurrences: 4

Context: ...            The weight for the mask loss.         output_auxiliary_logits (`bool`, *optional*):             Should the mode...

[View in documentation](configuration_maskformer.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...,                 num_channels=3,                 patch_size=4,                 embed_dim=128,                ...

[View in documentation](configuration_maskformer.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...  ```      """      model_type = "maskformer"     sub_configs = {"backbone_config": AutoConfig, "decoder_config...

[View in documentation](configuration_maskformer.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...corresponding pretrained weights from the timm or transformers library. If `use_pretrained_backbone`            ...

[View in documentation](configuration_maskformer.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         ini...

[View in documentation](configuration_maskformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense. """MaskFormer model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_maskformer.py_docs.md)

### `use_auxiliary_loss`

Occurrences: 4

Context: ...t to apply to the null (no object) class.         use_auxiliary_loss(`bool`, *optional*, defaults to `False`):        ...

[View in documentation](configuration_maskformer.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 8

Context: ...bone to use when `backbone_config` is `None`. If `use_pretrained_backbone` is `True`, this             will load the corres...

[View in documentation](configuration_maskformer.py_docs.md)

### `use_timm_backbone`

Occurrences: 6

Context: ... use pretrained weights for the backbone.         use_timm_backbone (`bool`, *optional*, `False`):             Whethe...

[View in documentation](configuration_maskformer.py_docs.md)

### `verify_backbone_config_arguments`

Occurrences: 2

Context: ...mport logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..auto import CONFIG_MAPPING, AutoConfig fro...

[View in documentation](configuration_maskformer.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...t in self.backbones_supported:             logger.warning_once(                 f"Backbone {backbone_config.mode...

[View in documentation](configuration_maskformer.py_docs.md)

### `window_size`

Occurrences: 1

Context: ...        num_heads=[4, 8, 16, 32],                 window_size=12,                 drop_path_rate=0.3,          ...

[View in documentation](configuration_maskformer.py_docs.md)

