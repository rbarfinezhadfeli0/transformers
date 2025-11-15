# Keywords: configuration_sam.py

**File**: `src/transformers/models/sam/configuration_sam.py`
**Keywords extracted**: 53

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_sam.py_docs.md)

### `MaskDecoder`

Occurrences: 1

Context: ...         The number of channels to be fed to the `MaskDecoder` module.         num_point_embeddings (`int`, *op...

[View in documentation](configuration_sam.py_docs.md)

### `PreTrainedConfig`

Occurrences: 13

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_sam.py_docs.md)

### `SamConfig`

Occurrences: 7

Context: ...lp_ratio) if mlp_dim is None else mlp_dim   class SamConfig(PreTrainedConfig):     r"""     [`SamConfig`] is ...

[View in documentation](configuration_sam.py_docs.md)

### `SamMaskDecoder`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`SamMaskDecoder`]. It is used to instantiate a SAM     mask decod...

[View in documentation](configuration_sam.py_docs.md)

### `SamMaskDecoderConfig`

Occurrences: 10

Context: ...     self.layer_norm_eps = layer_norm_eps   class SamMaskDecoderConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_sam.py_docs.md)

### `SamModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`SamModel`]. It is used to instantiate a     SAM model acco...

[View in documentation](configuration_sam.py_docs.md)

### `SamPromptEncoder`

Occurrences: 2

Context: ...iguration class to store the configuration of a [`SamPromptEncoder`]. The [`SamPromptEncoder`]     module is used to...

[View in documentation](configuration_sam.py_docs.md)

### `SamPromptEncoderConfig`

Occurrences: 10

Context: ...g   logger = logging.get_logger(__name__)   class SamPromptEncoderConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_sam.py_docs.md)

### `SamVisionConfig`

Occurrences: 13

Context: ...     self.layer_norm_eps = layer_norm_eps   class SamVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_sam.py_docs.md)

### `SamVisionModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`SamVisionModel`]. It is used to instantiate a SAM     vision enc...

[View in documentation](configuration_sam.py_docs.md)

### `__init__`

Occurrences: 8

Context: ...ase_config_key = "prompt_encoder_config"      def __init__(         self,         hidden_size=256,         i...

[View in documentation](configuration_sam.py_docs.md)

### `attention_downsample_rate`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         attention_downsample_rate (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_sam.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...n used by the layer normalization layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_sam.py_docs.md)

### `base_config_key`

Occurrences: 3

Context: ... function in the encoder and pooler.     """      base_config_key = "prompt_encoder_config"      def __init__(     ...

[View in documentation](configuration_sam.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...e License. """SAM model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_sam.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class SamPromptEncoderConfig(PreTrain...

[View in documentation](configuration_sam.py_docs.md)

### `global_attn_indexes`

Occurrences: 4

Context: ...       Window size for relative position.         global_attn_indexes (`list[int]`, *optional*, defaults to `[2, 5, 8, ...

[View in documentation](configuration_sam.py_docs.md)

### `hidden_act`

Occurrences: 12

Context: ...he number of point embeddings to be used.         hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_sam.py_docs.md)

### `hidden_size`

Occurrences: 14

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_sam.py_docs.md)

### `image_embedding_size`

Occurrences: 1

Context: ...        self.patch_size = patch_size         self.image_embedding_size = image_size // patch_size         self.mask_inpu...

[View in documentation](configuration_sam.py_docs.md)

### `image_size`

Occurrences: 9

Context: ...     Dimensionality of the hidden states.         image_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_sam.py_docs.md)

### `initializer_range`

Occurrences: 7

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 1e-10):        ...

[View in documentation](configuration_sam.py_docs.md)

### `iou_head_depth`

Occurrences: 4

Context: ...Segment Anything paper, this is set to 3.         iou_head_depth (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_sam.py_docs.md)

### `iou_head_hidden_dim`

Occurrences: 4

Context: ... number of layers in the IoU head module.         iou_head_hidden_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_sam.py_docs.md)

### `layer_norm_eps`

Occurrences: 11

Context: ..._embeddings=4,         hidden_act="gelu",         layer_norm_eps=1e-6,         **kwargs,     ):         super().__...

[View in documentation](configuration_sam.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class S...

[View in documentation](configuration_sam.py_docs.md)

### `mask_decoder_config`

Occurrences: 14

Context: ...lization layers.      """      base_config_key = "mask_decoder_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_sam.py_docs.md)

### `mask_input_channels`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         mask_input_channels (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_sam.py_docs.md)

### `mlp_dim`

Occurrences: 9

Context: ... used inside the `SamMaskDecoder` module.         mlp_dim (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_sam.py_docs.md)

### `mlp_ratio`

Occurrences: 6

Context: ... a bias to query, key, value projections.         mlp_ratio (`float`, *optional*, defaults to 4.0):          ...

[View in documentation](configuration_sam.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...```"""      base_config_key = "vision_config"     model_type = "sam_vision_model"      def __init__(         s...

[View in documentation](configuration_sam.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_sam.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_sam.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...orward) layer in the Transformer encoder.         num_hidden_layers (`int`, *optional*, defaults to 2):             N...

[View in documentation](configuration_sam.py_docs.md)

### `num_multimask_outputs`

Occurrences: 4

Context: ...downsampling rate of the attention layer.         num_multimask_outputs (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_sam.py_docs.md)

### `num_point_embeddings`

Occurrences: 4

Context: ...ls to be fed to the `MaskDecoder` module.         num_point_embeddings (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_sam.py_docs.md)

### `num_pos_feats`

Occurrences: 4

Context: ...e indexes of the global attention layers.         num_pos_feats (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_sam.py_docs.md)

### `output_channels`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         output_channels (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_sam.py_docs.md)

### `patch_size`

Occurrences: 9

Context: ... expected output resolution of the image.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_sam.py_docs.md)

### `prompt_encoder_config`

Occurrences: 14

Context: ...coder and pooler.     """      base_config_key = "prompt_encoder_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_sam.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_sam.py_docs.md)

### `sam_vision_model`

Occurrences: 1

Context: ...se_config_key = "vision_config"     model_type = "sam_vision_model"      def __init__(         self,         hidden_...

[View in documentation](configuration_sam.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...er_config)     ```"""      model_type = "sam"     sub_configs = {         "prompt_encoder_config": SamPromptEnc...

[View in documentation](configuration_sam.py_docs.md)

### `to_dict`

Occurrences: 3

Context: ...onfig):             vision_config = vision_config.to_dict()         if isinstance(prompt_encoder_config, Sa...

[View in documentation](configuration_sam.py_docs.md)

### `transformers`

Occurrences: 2

Context: ..._size`.      Example:      ```python     >>> from transformers import (     ...     SamVisionConfig,     ...    ...

[View in documentation](configuration_sam.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ...1e-10):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         qkv...

[View in documentation](configuration_sam.py_docs.md)

### `use_abs_pos`

Occurrences: 4

Context: ...Ratio of mlp hidden dim to embedding dim.         use_abs_pos (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_sam.py_docs.md)

### `use_rel_pos`

Occurrences: 4

Context: ...ether to use absolute position embedding.         use_rel_pos (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_sam.py_docs.md)

### `vision_config`

Occurrences: 14

Context: ...= model.config     ```"""      base_config_key = "vision_config"     model_type = "sam_vision_model"      def __i...

[View in documentation](configuration_sam.py_docs.md)

### `window_size`

Occurrences: 4

Context: ...ether to use relative position embedding.         window_size (`int`, *optional*, defaults to 14):             ...

[View in documentation](configuration_sam.py_docs.md)

