# Keywords: configuration_sam2_video.py

**File**: `src/transformers/models/sam2_video/configuration_sam2_video.py`
**Keywords extracted**: 74

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...eTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   class Sam2VideoPromptEncoderConfig(PreTrainedCo...

[View in documentation](configuration_sam2_video.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 2

Context: ..._utils import PreTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   class Sam2VideoPromptEncoderConfig(...

[View in documentation](configuration_sam2_video.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2025 The Meta AI Authors and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](configuration_sam2_video.py_docs.md)

### `MaskDecoder`

Occurrences: 1

Context: ...         The number of channels to be fed to the `MaskDecoder` module.         num_point_embeddings (`int`, *op...

[View in documentation](configuration_sam2_video.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ...r the License. from ...configuration_utils import PreTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   c...

[View in documentation](configuration_sam2_video.py_docs.md)

### `Sam2VideoConfig`

Occurrences: 2

Context: ...wnsample_rate = attention_downsample_rate   class Sam2VideoConfig(PreTrainedConfig):     r"""     [`Sam2Config`] is...

[View in documentation](configuration_sam2_video.py_docs.md)

### `Sam2VideoMaskDecoderConfig`

Occurrences: 5

Context: ...layer_norm_eps         self.scale = scale   class Sam2VideoMaskDecoderConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_sam2_video.py_docs.md)

### `Sam2VideoPromptEncoderConfig`

Occurrences: 5

Context: ... ..auto import CONFIG_MAPPING, AutoConfig   class Sam2VideoPromptEncoderConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_sam2_video.py_docs.md)

### `TwoWayTransformer`

Occurrences: 1

Context: ...h = dynamic_multimask_stability_thresh          # TwoWayTransformer configuration         self.num_hidden_layers = nu...

[View in documentation](configuration_sam2_video.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...ase_config_key = "prompt_encoder_config"      def __init__(         self,         hidden_size=256,         i...

[View in documentation](configuration_sam2_video.py_docs.md)

### `attention_downsample_rate`

Occurrences: 4

Context: ...tention heads in the two-way transformer.         attention_downsample_rate (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_sam2_video.py_docs.md)

### `base_config_key`

Occurrences: 2

Context: ...scale factor for the prompt encoder.     """      base_config_key = "prompt_encoder_config"      def __init__(     ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ions and # limitations under the License. from ...configuration_utils import PreTrainedConfig from ..auto import CONFIG...

[View in documentation](configuration_sam2_video.py_docs.md)

### `dynamic_multimask_stability_delta`

Occurrences: 4

Context: ...r to use dynamic multimask via stability.         dynamic_multimask_stability_delta (`float`, *optional*, defaults to 0.05):         ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `dynamic_multimask_stability_thresh`

Occurrences: 4

Context: ...tability delta for the dynamic multimask.         dynamic_multimask_stability_thresh (`float`, *optional*, defaults to 0.98):         ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `dynamic_multimask_via_stability`

Occurrences: 4

Context: ...    The hidden dimension of the IoU head.         dynamic_multimask_via_stability (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `enable_occlusion_spatial_embedding`

Occurrences: 4

Context: ...e sigmoid function in the memory encoder.         enable_occlusion_spatial_embedding (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `enable_temporal_pos_encoding_for_object_pointers`

Occurrences: 4

Context: ...number of object pointers in the encoder.         enable_temporal_pos_encoding_for_object_pointers (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...he number of point embeddings to be used.         hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `image_size`

Occurrences: 8

Context: ...     Dimensionality of the hidden states.         image_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... to initialize [`Sam2MaskDecoderConfig`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `iou_head_depth`

Occurrences: 4

Context: ...         The number of multimask outputs.         iou_head_depth (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_sam2_video.py_docs.md)

### `iou_head_hidden_dim`

Occurrences: 4

Context: ...):             The depth of the IoU head.         iou_head_hidden_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...ation function in the encoder and pooler.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `mask_decoder_config`

Occurrences: 14

Context: ...namic multimask.      """      base_config_key = "mask_decoder_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_sam2_video.py_docs.md)

### `mask_downsampler_embed_dim`

Occurrences: 4

Context: ...f output channels for the memory encoder.         mask_downsampler_embed_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `mask_downsampler_hidden_act`

Occurrences: 4

Context: ...he total stride for the mask downsampler.         mask_downsampler_hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `mask_downsampler_kernel_size`

Occurrences: 4

Context: ...ension of the mask downsampler embedding.         mask_downsampler_kernel_size (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_sam2_video.py_docs.md)

### `mask_downsampler_padding`

Occurrences: 4

Context: ...     The stride for the mask downsampler.         mask_downsampler_padding (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_sam2_video.py_docs.md)

### `mask_downsampler_stride`

Occurrences: 4

Context: ...The kernel size for the mask downsampler.         mask_downsampler_stride (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_sam2_video.py_docs.md)

### `mask_downsampler_total_stride`

Occurrences: 4

Context: ...    The padding for the mask downsampler.         mask_downsampler_total_stride (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `mask_input_channels`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         mask_input_channels (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `max_object_pointers_in_encoder`

Occurrences: 4

Context: ...her to use multimask output for tracking.         max_object_pointers_in_encoder (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `memory_attention_downsample_rate`

Occurrences: 4

Context: ... attention layer in the memory attention.         memory_attention_downsample_rate (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_sam2_video.py_docs.md)

### `memory_attention_dropout`

Occurrences: 4

Context: ...d network in the memory attention module.         memory_attention_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `memory_attention_feed_forward_hidden_act`

Occurrences: 4

Context: ...d network in the memory attention module.         memory_attention_feed_forward_hidden_act (`str`, *optional*, defaults to `"relu"`):       ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `memory_attention_feed_forward_hidden_size`

Occurrences: 4

Context: ...downsample rate for the attention layers.         memory_attention_feed_forward_hidden_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `memory_attention_hidden_size`

Occurrences: 4

Context: ... positional encoding for object pointers.         memory_attention_hidden_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `memory_attention_num_attention_heads`

Occurrences: 4

Context: ...of layers in the memory attention module.         memory_attention_num_attention_heads (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_sam2_video.py_docs.md)

### `memory_attention_num_layers`

Occurrences: 4

Context: ...ty of the memory attention hidden states.         memory_attention_num_layers (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_sam2_video.py_docs.md)

### `memory_attention_rope_dropout`

Occurrences: 4

Context: ...e sizes for the Rope positional encoding.         memory_attention_rope_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `memory_attention_rope_feat_sizes`

Occurrences: 7

Context: ...0):             The Rope theta parameter.         memory_attention_rope_feat_sizes (`list[int]`, *optional*, defaults to `[64, 64]`)...

[View in documentation](configuration_sam2_video.py_docs.md)

### `memory_attention_rope_theta`

Occurrences: 4

Context: ...out rate for the memory attention module.         memory_attention_rope_theta (`float`, *optional*, defaults to 10000):        ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `memory_encoder_hidden_size`

Occurrences: 4

Context: ...ut rate for the Rope positional encoding.         memory_encoder_hidden_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `memory_encoder_output_channels`

Occurrences: 4

Context: ...lity of the memory encoder hidden states.         memory_encoder_output_channels (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `memory_fuser_embed_dim`

Occurrences: 4

Context: ...The number of layers in the memory fuser.         memory_fuser_embed_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `memory_fuser_hidden_act`

Occurrences: 4

Context: ... for the layer scale in the memory fuser.         memory_fuser_hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `memory_fuser_intermediate_dim`

Occurrences: 4

Context: ... the embedding layer in the memory fuser.         memory_fuser_intermediate_dim (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `memory_fuser_kernel_size`

Occurrences: 4

Context: ...e intermediate layer in the memory fuser.         memory_fuser_kernel_size (`int`, *optional*, defaults to 7):             T...

[View in documentation](configuration_sam2_video.py_docs.md)

### `memory_fuser_layer_scale_init_value`

Occurrences: 4

Context: ...        The padding for the memory fuser.         memory_fuser_layer_scale_init_value (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `memory_fuser_num_layers`

Occurrences: 4

Context: ...ivation function in the mask downsampler.         memory_fuser_num_layers (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_sam2_video.py_docs.md)

### `memory_fuser_padding`

Occurrences: 4

Context: ...    The kernel size for the memory fuser.         memory_fuser_padding (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_sam2_video.py_docs.md)

### `mlp_dim`

Occurrences: 4

Context: ... function in the SAM2_VIDEO mask decoder.         mlp_dim (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `model_type`

Occurrences: 4

Context: ...oder_config, mask_decoder_config)     ```"""      model_type = "sam2_video"     sub_configs = {         "visio...

[View in documentation](configuration_sam2_video.py_docs.md)

### `multimask_max_pt_num`

Occurrences: 4

Context: ...er of points to trigger multimask output.         multimask_max_pt_num (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_sam2_video.py_docs.md)

### `multimask_min_pt_num`

Occurrences: 4

Context: ... output multiple masks from the SAM head.         multimask_min_pt_num (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_sam2_video.py_docs.md)

### `multimask_output_for_tracking`

Occurrences: 4

Context: ...er of points to trigger multimask output.         multimask_output_for_tracking (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `multimask_output_in_sam`

Occurrences: 4

Context: ... enable spatial embedding for occlusions.         multimask_output_in_sam (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the two-way transformer.         num_attention_heads (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_sam2_video.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...on of the MLP in the two-way transformer.         num_hidden_layers (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_sam2_video.py_docs.md)

### `num_maskmem`

Occurrences: 4

Context: ...d deviation for parameter initialization.         num_maskmem (`int`, *optional*, defaults to 7):             T...

[View in documentation](configuration_sam2_video.py_docs.md)

### `num_multimask_outputs`

Occurrences: 4

Context: ...downsample rate for the attention layers.         num_multimask_outputs (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_sam2_video.py_docs.md)

### `num_point_embeddings`

Occurrences: 4

Context: ...ls to be fed to the `MaskDecoder` module.         num_point_embeddings (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_sam2_video.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ... expected output resolution of the image.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `prompt_encoder_config`

Occurrences: 14

Context: ...e prompt encoder.     """      base_config_key = "prompt_encoder_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_sam2_video.py_docs.md)

### `sigmoid_bias_for_mem_enc`

Occurrences: 4

Context: ...e sigmoid function in the memory encoder.         sigmoid_bias_for_mem_enc (`float`, *optional*, defaults to -10.0):        ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `sigmoid_scale_for_mem_enc`

Occurrences: 4

Context: ...            The size of the input images.         sigmoid_scale_for_mem_enc (`float`, *optional*, defaults to 20.0):         ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...ig)     ```"""      model_type = "sam2_video"     sub_configs = {         "vision_config": AutoConfig,         ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...    prompt_encoder_config = prompt_encoder_config.to_dict()         if isinstance(mask_decoder_config, Sam2...

[View in documentation](configuration_sam2_video.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...   This file was automatically generated from src/transformers/models/sam2_video/modular_sam2_video.py. #       ...

[View in documentation](configuration_sam2_video.py_docs.md)

### `vision_config`

Occurrences: 16

Context: ...Config`] for more information.      Args:         vision_config (Union[`dict`, `Sam2VisionConfig`], *optional*): ...

[View in documentation](configuration_sam2_video.py_docs.md)

