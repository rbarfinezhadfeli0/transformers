# Keywords: configuration_sam2.py

**File**: `src/transformers/models/sam2/configuration_sam2.py`
**Keywords extracted**: 70

---

## Keyword Index

### `AutoConfig`

Occurrences: 3

Context: ...import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class S...

[View in documentation](configuration_sam2.py_docs.md)

### `AutoModel`

Occurrences: 1

Context: ...ed to instantiate the backbone using             `AutoModel.from_config`.         backbone_channel_list (`Lis...

[View in documentation](configuration_sam2.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...g from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_sam2.py_docs.md)

### `HieraDet`

Occurrences: 1

Context: ...2HieraDetModel`]. It is used to instantiate     a HieraDet model as defined in the original sam2 repo accord...

[View in documentation](configuration_sam2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_sam2.py_docs.md)

### `MaskDecoder`

Occurrences: 1

Context: ...         The number of channels to be fed to the `MaskDecoder` module.         num_point_embeddings (`int`, *op...

[View in documentation](configuration_sam2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 17

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ..auto import C...

[View in documentation](configuration_sam2.py_docs.md)

### `Sam2Config`

Occurrences: 6

Context: ...wnsample_rate = attention_downsample_rate   class Sam2Config(PreTrainedConfig):     r"""     [`Sam2Config`] is...

[View in documentation](configuration_sam2.py_docs.md)

### `Sam2HieraDetConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class Sam2HieraDetConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_sam2.py_docs.md)

### `Sam2MaskDecoderConfig`

Occurrences: 10

Context: ...layer_norm_eps         self.scale = scale   class Sam2MaskDecoderConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_sam2.py_docs.md)

### `Sam2PromptEncoderConfig`

Occurrences: 10

Context: ..._range         super().__init__(**kwargs)   class Sam2PromptEncoderConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_sam2.py_docs.md)

### `Sam2VisionConfig`

Occurrences: 7

Context: ...elf.initializer_range = initializer_range   class Sam2VisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_sam2.py_docs.md)

### `TwoWayTransformer`

Occurrences: 1

Context: ...h = dynamic_multimask_stability_thresh          # TwoWayTransformer configuration         self.num_hidden_layers = nu...

[View in documentation](configuration_sam2.py_docs.md)

### `__init__`

Occurrences: 10

Context: ...     model_type = "sam2_hiera_det_model"      def __init__(         self,         hidden_size=96,         nu...

[View in documentation](configuration_sam2.py_docs.md)

### `attention_downsample_rate`

Occurrences: 4

Context: ...tention heads in the two-way transformer.         attention_downsample_rate (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_sam2.py_docs.md)

### `backbone_channel_list`

Occurrences: 7

Context: ...sing             `AutoModel.from_config`.         backbone_channel_list (`List[int]`, *optional*, defaults to `[768, 384,...

[View in documentation](configuration_sam2.py_docs.md)

### `backbone_config`

Occurrences: 15

Context: ...weight matrices.      """      base_config_key = "backbone_config"     model_type = "sam2_hiera_det_model"      def...

[View in documentation](configuration_sam2.py_docs.md)

### `backbone_feature_sizes`

Occurrences: 7

Context: ...t of channel dimensions for the backbone.         backbone_feature_sizes (`List[List[int]]`, *optional*, defaults to `[[25...

[View in documentation](configuration_sam2.py_docs.md)

### `base_config_key`

Occurrences: 4

Context: ...r initializing all weight matrices.      """      base_config_key = "backbone_config"     model_type = "sam2_hiera_...

[View in documentation](configuration_sam2.py_docs.md)

### `blocks_per_stage`

Occurrences: 7

Context: ...         The number of query pool stages.         blocks_per_stage (`list[int]`, *optional*, defaults to `[1, 2, 7, ...

[View in documentation](configuration_sam2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... License. """SAM2 model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_sam2.py_docs.md)

### `dynamic_multimask_stability_delta`

Occurrences: 4

Context: ...r to use dynamic multimask via stability.         dynamic_multimask_stability_delta (`float`, *optional*, defaults to 0.05):         ...

[View in documentation](configuration_sam2.py_docs.md)

### `dynamic_multimask_stability_thresh`

Occurrences: 4

Context: ...tability delta for the dynamic multimask.         dynamic_multimask_stability_thresh (`float`, *optional*, defaults to 0.98):         ...

[View in documentation](configuration_sam2.py_docs.md)

### `dynamic_multimask_via_stability`

Occurrences: 4

Context: ...    The hidden dimension of the IoU head.         dynamic_multimask_via_stability (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_sam2.py_docs.md)

### `embed_dim_per_stage`

Occurrences: 7

Context: ...          The number of blocks per stage.         embed_dim_per_stage (`list[int]`, *optional*, defaults to `[96, 192, ...

[View in documentation](configuration_sam2.py_docs.md)

### `fpn_hidden_size`

Occurrences: 4

Context: ...es of the feature maps from the backbone.         fpn_hidden_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_sam2.py_docs.md)

### `fpn_kernel_size`

Occurrences: 4

Context: ...         The hidden dimension of the FPN.         fpn_kernel_size (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_sam2.py_docs.md)

### `fpn_padding`

Occurrences: 4

Context: ... stride for the convolutions in the neck.         fpn_padding (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_sam2.py_docs.md)

### `fpn_stride`

Occurrences: 4

Context: ...el size for the convolutions in the neck.         fpn_stride (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_sam2.py_docs.md)

### `fpn_top_down_levels`

Occurrences: 7

Context: ...padding for the convolutions in the neck.         fpn_top_down_levels (`List[int]`, *optional*, defaults to `[2, 3]`): ...

[View in documentation](configuration_sam2.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...antiate the backbone using             `AutoModel.from_config`.         backbone_channel_list (`List[int]`, *op...

[View in documentation](configuration_sam2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class Sam2HieraDetConfig(PreTrainedCo...

[View in documentation](configuration_sam2.py_docs.md)

### `global_attention_blocks`

Occurrences: 7

Context: ...):             The window size per stage.         global_attention_blocks (`list[int]`, *optional*, defaults to `[5, 7, 9]`...

[View in documentation](configuration_sam2.py_docs.md)

### `hidden_act`

Occurrences: 16

Context: ...den dimension to the embedding dimension.         hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_sam2.py_docs.md)

### `hidden_size`

Occurrences: 14

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 96):             ...

[View in documentation](configuration_sam2.py_docs.md)

### `image_size`

Occurrences: 11

Context: ...     The number of channels in the image.         image_size (`list[int]`, *optional*, defaults to `[1024, 102...

[View in documentation](configuration_sam2.py_docs.md)

### `initializer_range`

Occurrences: 12

Context: ... The epsilon for the layer normalization.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_sam2.py_docs.md)

### `iou_head_depth`

Occurrences: 4

Context: ...         The number of multimask outputs.         iou_head_depth (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_sam2.py_docs.md)

### `iou_head_hidden_dim`

Occurrences: 4

Context: ...):             The depth of the IoU head.         iou_head_hidden_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_sam2.py_docs.md)

### `layer_norm_eps`

Occurrences: 12

Context: ...n-linear activation function in the neck.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_sam2.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   l...

[View in documentation](configuration_sam2.py_docs.md)

### `mask_decoder_config`

Occurrences: 14

Context: ...namic multimask.      """      base_config_key = "mask_decoder_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_sam2.py_docs.md)

### `mask_input_channels`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         mask_input_channels (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_sam2.py_docs.md)

### `mlp_dim`

Occurrences: 4

Context: ...vation function in the SAM2 mask decoder.         mlp_dim (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_sam2.py_docs.md)

### `mlp_ratio`

Occurrences: 4

Context: ...he blocks where global attention is used.         mlp_ratio (`float`, *optional*, defaults to 4.0):          ...

[View in documentation](configuration_sam2.py_docs.md)

### `model_type`

Occurrences: 9

Context: ... """      base_config_key = "backbone_config"     model_type = "sam2_hiera_det_model"      def __init__(      ...

[View in documentation](configuration_sam2.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...he hidden dimension of the image encoder.         num_attention_heads (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_sam2.py_docs.md)

### `num_attention_heads_per_stage`

Occurrences: 7

Context: ...       The embedding dimension per stage.         num_attention_heads_per_stage (`list[int]`, *optional*, defaults to `[1, 2, 4, ...

[View in documentation](configuration_sam2.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_sam2.py_docs.md)

### `num_feature_levels`

Occurrences: 4

Context: ... levels for the top-down FPN connections.         num_feature_levels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_sam2.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...on of the MLP in the two-way transformer.         num_hidden_layers (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_sam2.py_docs.md)

### `num_multimask_outputs`

Occurrences: 4

Context: ...downsample rate for the attention layers.         num_multimask_outputs (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_sam2.py_docs.md)

### `num_point_embeddings`

Occurrences: 4

Context: ...ls to be fed to the `MaskDecoder` module.         num_point_embeddings (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_sam2.py_docs.md)

### `num_query_pool_stages`

Occurrences: 4

Context: ...er stage when not using global attention.         num_query_pool_stages (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_sam2.py_docs.md)

### `patch_kernel_size`

Occurrences: 7

Context: ...24]`):             The size of the image.         patch_kernel_size (`list[int]`, *optional*, defaults to `[7, 7]`): ...

[View in documentation](configuration_sam2.py_docs.md)

### `patch_padding`

Occurrences: 7

Context: ...]`):             The stride of the patch.         patch_padding (`list[int]`, *optional*, defaults to `[3, 3]`): ...

[View in documentation](configuration_sam2.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ... expected output resolution of the image.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_sam2.py_docs.md)

### `patch_stride`

Occurrences: 7

Context: ...            The kernel size of the patch.         patch_stride (`list[int]`, *optional*, defaults to `[4, 4]`): ...

[View in documentation](configuration_sam2.py_docs.md)

### `prompt_encoder_config`

Occurrences: 14

Context: ...e prompt encoder.     """      base_config_key = "prompt_encoder_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_sam2.py_docs.md)

### `query_stride`

Occurrences: 7

Context: ...`):             The padding of the patch.         query_stride (`list[int]`, *optional*, defaults to `[2, 2]`): ...

[View in documentation](configuration_sam2.py_docs.md)

### `sub_configs`

Occurrences: 2

Context: ..._config"     model_type = "sam2_vision_model"     sub_configs = {         "backbone_config": AutoConfig,     } ...

[View in documentation](configuration_sam2.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...    prompt_encoder_config = prompt_encoder_config.to_dict()         if isinstance(mask_decoder_config, Sam2...

[View in documentation](configuration_sam2.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...zation.      Example:      ```python     >>> from transformers import (     ...     Sam2VisionConfig,     ...   ...

[View in documentation](configuration_sam2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.      """   ...

[View in documentation](configuration_sam2.py_docs.md)

### `vision_config`

Occurrences: 17

Context: ...weight matrices.      """      base_config_key = "vision_config"     model_type = "sam2_vision_model"     sub_con...

[View in documentation](configuration_sam2.py_docs.md)

### `window_positional_embedding_background_size`

Occurrences: 7

Context: ...    The downsample stride between stages.         window_positional_embedding_background_size (`list[int]`, *optional*, defaults to `[7, 7]`): ...

[View in documentation](configuration_sam2.py_docs.md)

### `window_size_per_stage`

Occurrences: 7

Context: ... The number of attention heads per stage.         window_size_per_stage (`list[int]`, *optional*, defaults to `[8, 4, 14,...

[View in documentation](configuration_sam2.py_docs.md)

