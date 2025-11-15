# Keywords: configuration_oneformer.py

**File**: `src/transformers/models/oneformer/configuration_oneformer.py`
**Keywords extracted**: 83

---

## Keyword Index

### `AutoBackbone`

Occurrences: 1

Context: ...*):             Keyword arguments to be passed to AutoBackbone when loading from a checkpoint             e.g. `...

[View in documentation](configuration_oneformer.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...nfig_arguments from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class O...

[View in documentation](configuration_oneformer.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...rify_backbone_config_arguments from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_oneformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 SHI Labs and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_oneformer.py_docs.md)

### `OneFormer`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """OneFormer model configuration"""  from typing import Option...

[View in documentation](configuration_oneformer.py_docs.md)

### `OneFormerConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class OneFormerConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_oneformer.py_docs.md)

### `OneFormerModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`OneFormerModel`]. It is used to instantiate a     OneFormer mode...

[View in documentation](configuration_oneformer.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...Former model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_oneformer.py_docs.md)

### `PreTrainedConfig`

Occurrences: 5

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ...utils.backbo...

[View in documentation](configuration_oneformer.py_docs.md)

### `SwinConfig`

Occurrences: 1

Context: ...fig (`PreTrainedConfig`, *optional*, defaults to `SwinConfig`):             The configuration of the backbone ...

[View in documentation](configuration_oneformer.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...bute_map = {"hidden_size": "hidden_dim"}      def __init__(         self,         backbone_config: Optional[...

[View in documentation](configuration_oneformer.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...sub_configs = {"backbone_config": AutoConfig}     attribute_map = {"hidden_size": "hidden_dim"}      def __init__...

[View in documentation](configuration_oneformer.py_docs.md)

### `backbone_config`

Occurrences: 16

Context: ...Config`] for more information.      Args:         backbone_config (`PreTrainedConfig`, *optional*, defaults to `Swi...

[View in documentation](configuration_oneformer.py_docs.md)

### `backbone_kwargs`

Occurrences: 6

Context: ...rom the transformers             library.         backbone_kwargs (`dict`, *optional*):             Keyword argumen...

[View in documentation](configuration_oneformer.py_docs.md)

### `backbone_model_type`

Occurrences: 2

Context: ...if isinstance(backbone_config, dict):             backbone_model_type = backbone_config.get("model_type")             c...

[View in documentation](configuration_oneformer.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...Config from ...utils import logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..au...

[View in documentation](configuration_oneformer.py_docs.md)

### `class_weight`

Occurrences: 4

Context: ...  Weight for no-object class predictions.         class_weight (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](configuration_oneformer.py_docs.md)

### `common_stride`

Occurrences: 4

Context: ...   Number of layers in query transformer.         common_stride (`int`, *optional*, defaults to 4):             C...

[View in documentation](configuration_oneformer.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...e = backbone_config.get("model_type")             config_class = CONFIG_MAPPING[backbone_model_type]            ...

[View in documentation](configuration_oneformer.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_oneformer.py_docs.md)

### `contrastive_temperature`

Occurrences: 4

Context: ...             Weight for contrastive loss.         contrastive_temperature (`float`, *optional*, defaults to 0.07):         ...

[View in documentation](configuration_oneformer.py_docs.md)

### `contrastive_weight`

Occurrences: 4

Context: ...o 5.0):             Weight for dice loss.         contrastive_weight (`float`, *optional*, defaults to 0.5):          ...

[View in documentation](configuration_oneformer.py_docs.md)

### `conv_dim`

Occurrences: 4

Context: ...Number of learnable text context queries.         conv_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_oneformer.py_docs.md)

### `decoder_layers`

Occurrences: 5

Context: ...       Number of layers in pixel decoder.         decoder_layers (`int`, *optional*, defaults to 10):             ...

[View in documentation](configuration_oneformer.py_docs.md)

### `dice_weight`

Occurrences: 4

Context: ...):             Weight for binary CE loss.         dice_weight (`float`, *optional*, defaults to 5.0):          ...

[View in documentation](configuration_oneformer.py_docs.md)

### `dim_feedforward`

Occurrences: 4

Context: ...ility for pixel and transformer decoders.         dim_feedforward (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_oneformer.py_docs.md)

### `drop_path_rate`

Occurrences: 1

Context: ...],                 window_size=7,                 drop_path_rate=0.3,                 use_absolute_embeddings=Fals...

[View in documentation](configuration_oneformer.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...=3,                 patch_size=4,                 embed_dim=96,                 depths=[2, 2, 6, 2],         ...

[View in documentation](configuration_oneformer.py_docs.md)

### `encoder_feedforward_dim`

Occurrences: 4

Context: ...for hidden states in transformer decoder.         encoder_feedforward_dim (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_oneformer.py_docs.md)

### `encoder_layers`

Occurrences: 4

Context: ...GN"`):             Type of normalization.         encoder_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](configuration_oneformer.py_docs.md)

### `enforce_input_proj`

Occurrences: 4

Context: ... attention layers in transformer decoder.         enforce_input_proj (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_oneformer.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ..._type]             backbone_config = config_class.from_dict(backbone_config)          verify_backbone_config_...

[View in documentation](configuration_oneformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class OneFormerConfig(PreTrainedConfi...

[View in documentation](configuration_oneformer.py_docs.md)

### `hidden_dim`

Occurrences: 5

Context: ...ension for feature maps in pixel decoder.         hidden_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_oneformer.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...ckbone_config": AutoConfig}     attribute_map = {"hidden_size": "hidden_dim"}      def __init__(         self, ...

[View in documentation](configuration_oneformer.py_docs.md)

### `ignore_value`

Occurrences: 4

Context: ...be specified if `backbone_config` is set.         ignore_value (`int`, *optional*, defaults to 255):            ...

[View in documentation](configuration_oneformer.py_docs.md)

### `image_size`

Occurrences: 1

Context: ..._config = CONFIG_MAPPING["swin"](                 image_size=224,                 num_channels=3,             ...

[View in documentation](configuration_oneformer.py_docs.md)

### `importance_sample_ratio`

Occurrences: 4

Context: ... to decide how many points to oversample.         importance_sample_ratio (`float`, *optional*, defaults to 0.75):         ...

[View in documentation](configuration_oneformer.py_docs.md)

### `init_std`

Occurrences: 4

Context: ...that are sampled via importance sampling.         init_std (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_oneformer.py_docs.md)

### `init_xavier_std`

Occurrences: 4

Context: ...dard deviation for normal initialization.         init_xavier_std (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_oneformer.py_docs.md)

### `is_training`

Occurrences: 4

Context: ...         Epsilon for layer normalization.         is_training (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_oneformer.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...iation for xavier uniform initialization.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_oneformer.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ...utils.backbone_utils import verify_backbo...

[View in documentation](configuration_oneformer.py_docs.md)

### `mask_dim`

Occurrences: 4

Context: ...mension to map outputs from the backbone.         mask_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_oneformer.py_docs.md)

### `mask_weight`

Occurrences: 4

Context: ...       Weight for Classification CE loss.         mask_weight (`float`, *optional*, defaults to 5.0):          ...

[View in documentation](configuration_oneformer.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...configuration = model.config     ```     """      model_type = "oneformer"     sub_configs = {"backbone_config...

[View in documentation](configuration_oneformer.py_docs.md)

### `no_object_weight`

Occurrences: 4

Context: ...0):             Number of object queries.         no_object_weight (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_oneformer.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...     Whether to normalize the task token.         num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_oneformer.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...(                 image_size=224,                 num_channels=3,                 patch_size=4,                 ...

[View in documentation](configuration_oneformer.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...             depths=[2, 2, 6, 2],                 num_heads=[3, 6, 12, 24],                 window_size=7,   ...

[View in documentation](configuration_oneformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...  self.common_stride = common_stride         self.num_hidden_layers = decoder_layers          super().__init__(**kwar...

[View in documentation](configuration_oneformer.py_docs.md)

### `num_queries`

Occurrences: 4

Context: ...nored in GT label while calculating loss.         num_queries (`int`, *optional*, defaults to 150):            ...

[View in documentation](configuration_oneformer.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...   use_absolute_embeddings=False,                 out_features=["stage1", "stage2", "stage3", "stage4"],        ...

[View in documentation](configuration_oneformer.py_docs.md)

### `out_indices`

Occurrences: 1

Context: ...hen loading from a checkpoint             e.g. `{'out_indices': (0, 1, 2, 3)}`. Cannot be specified if `backbon...

[View in documentation](configuration_oneformer.py_docs.md)

### `output_auxiliary_logits`

Occurrences: 4

Context: ...ate predictions from transformer decoder.         output_auxiliary_logits (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_oneformer.py_docs.md)

### `oversample_ratio`

Occurrences: 4

Context: ...e calculating losses on mask predictions.         oversample_ratio (`float`, *optional*, defaults to 3.0):          ...

[View in documentation](configuration_oneformer.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...,                 num_channels=3,                 patch_size=4,                 embed_dim=96,                 ...

[View in documentation](configuration_oneformer.py_docs.md)

### `pre_norm`

Occurrences: 4

Context: ...ion for FFN layer in transformer decoder.         pre_norm (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_oneformer.py_docs.md)

### `predictions`

Occurrences: 4

Context: ...s to 0.1):             Weight for no-object class predictions.         class_weight (`float`, *optional*, defau...

[View in documentation](configuration_oneformer.py_docs.md)

### `query_dec_layers`

Occurrences: 4

Context: ...ect hidden states in transformer decoder.         query_dec_layers (`int`, *optional*, defaults to 2):             N...

[View in documentation](configuration_oneformer.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...    ```     """      model_type = "oneformer"     sub_configs = {"backbone_config": AutoConfig}     attribute_m...

[View in documentation](configuration_oneformer.py_docs.md)

### `task_seq_len`

Occurrences: 4

Context: ... strides for feature maps in the encoder.         task_seq_len (`int`, *optional*, defaults to 77):             ...

[View in documentation](configuration_oneformer.py_docs.md)

### `text_encoder_context_length`

Occurrences: 4

Context: ...            Hidden size for text encoder.         text_encoder_context_length (`int`, *optional*, defaults to 77):             ...

[View in documentation](configuration_oneformer.py_docs.md)

### `text_encoder_n_ctx`

Occurrences: 4

Context: ...f layers in MLP for project text queries.         text_encoder_n_ctx (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_oneformer.py_docs.md)

### `text_encoder_num_layers`

Occurrences: 4

Context: ...  Input sequence length for text encoder.         text_encoder_num_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](configuration_oneformer.py_docs.md)

### `text_encoder_proj_layers`

Occurrences: 4

Context: ...           Vocabulary size for tokenizer.         text_encoder_proj_layers (`int`, *optional*, defaults to 2):             N...

[View in documentation](configuration_oneformer.py_docs.md)

### `text_encoder_vocab_size`

Occurrences: 4

Context: ...f layers for transformer in text encoder.         text_encoder_vocab_size (`int`, *optional*, defaults to 49408):          ...

[View in documentation](configuration_oneformer.py_docs.md)

### `text_encoder_width`

Occurrences: 4

Context: ...ce length for tokenizing text list input.         text_encoder_width (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_oneformer.py_docs.md)

### `train_num_points`

Occurrences: 4

Context: ...value for scaling the contrastive logits.         train_num_points (`int`, *optional*, defaults to 12544):          ...

[View in documentation](configuration_oneformer.py_docs.md)

### `transformer`

Occurrences: 12

Context: ...alculate loss using intermediate predictions from transformer decoder.         output_auxiliary_logits (`bool`,...

[View in documentation](configuration_oneformer.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...corresponding pretrained weights from the timm or transformers library. If `use_pretrained_backbone`            ...

[View in documentation](configuration_oneformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. """OneFormer model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_oneformer.py_docs.md)

### `use_absolute_embeddings`

Occurrences: 1

Context: ...              drop_path_rate=0.3,                 use_absolute_embeddings=False,                 out_features=["stage1", "s...

[View in documentation](configuration_oneformer.py_docs.md)

### `use_auxiliary_loss`

Occurrences: 4

Context: ...her to run in training or inference mode.         use_auxiliary_loss (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_oneformer.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 8

Context: ...bone to use when `backbone_config` is `None`. If `use_pretrained_backbone` is `True`, this             will load the corres...

[View in documentation](configuration_oneformer.py_docs.md)

### `use_task_norm`

Occurrences: 4

Context: ... Number of layers in transformer decoder.         use_task_norm (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_oneformer.py_docs.md)

### `use_timm_backbone`

Occurrences: 6

Context: ... use pretrained weights for the backbone.         use_timm_backbone (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_oneformer.py_docs.md)

### `verify_backbone_config_arguments`

Occurrences: 2

Context: ...mport logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..auto import CONFIG_MAPPING, AutoConfig   l...

[View in documentation](configuration_oneformer.py_docs.md)

### `window_size`

Occurrences: 1

Context: ...        num_heads=[3, 6, 12, 24],                 window_size=7,                 drop_path_rate=0.3,           ...

[View in documentation](configuration_oneformer.py_docs.md)

