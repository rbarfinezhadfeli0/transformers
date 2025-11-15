# Keywords: configuration_edgetam.py

**File**: `src/transformers/models/edgetam/configuration_edgetam.py`
**Keywords extracted**: 65

---

## Keyword Index

### `AutoConfig`

Occurrences: 4

Context: ...eTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   class EdgeTamVisionConfig(PreTrainedConfig):   ...

[View in documentation](configuration_edgetam.py_docs.md)

### `AutoModel`

Occurrences: 1

Context: ...ed to instantiate the backbone using             `AutoModel.from_config`.         backbone_channel_list (`Lis...

[View in documentation](configuration_edgetam.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ..._utils import PreTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   class EdgeTamVisionConfig(PreTraine...

[View in documentation](configuration_edgetam.py_docs.md)

### `EdgeTamConfig`

Occurrences: 6

Context: ...wnsample_rate = attention_downsample_rate   class EdgeTamConfig(PreTrainedConfig):     r"""     [`EdgeTamConfig`]...

[View in documentation](configuration_edgetam.py_docs.md)

### `EdgeTamMaskDecoder`

Occurrences: 1

Context: ...iguration class to store the configuration of a [`EdgeTamMaskDecoder`]. It is used to instantiate a EDGETAM     memory...

[View in documentation](configuration_edgetam.py_docs.md)

### `EdgeTamMaskDecoderConfig`

Occurrences: 10

Context: ...layer_norm_eps         self.scale = scale   class EdgeTamMaskDecoderConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_edgetam.py_docs.md)

### `EdgeTamModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`EdgeTamModel`]. It is used to instantiate a     EDGETAM model ...

[View in documentation](configuration_edgetam.py_docs.md)

### `EdgeTamPromptEncoder`

Occurrences: 2

Context: ...iguration class to store the configuration of a [`EdgeTamPromptEncoder`]. The [`EdgeTamPromptEncoder`]     module is use...

[View in documentation](configuration_edgetam.py_docs.md)

### `EdgeTamPromptEncoderConfig`

Occurrences: 10

Context: ..._range         super().__init__(**kwargs)   class EdgeTamPromptEncoderConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_edgetam.py_docs.md)

### `EdgeTamVisionConfig`

Occurrences: 7

Context: ... ..auto import CONFIG_MAPPING, AutoConfig   class EdgeTamVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_edgetam.py_docs.md)

### `EdgeTamVisionModel`

Occurrences: 1

Context: ...iguration class to store the configuration of a [`EdgeTamVisionModel`]. It is used to instantiate a SAM     vision enc...

[View in documentation](configuration_edgetam.py_docs.md)

### `EdgeTamconfig`

Occurrences: 1

Context: ...iny"` style configuration     >>> configuration = EdgeTamconfig()      >>> # Initializing a EdgeTamModel (with ra...

[View in documentation](configuration_edgetam.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2025 The Meta AI Authors and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](configuration_edgetam.py_docs.md)

### `MaskDecoder`

Occurrences: 1

Context: ...         The number of channels to be fed to the `MaskDecoder` module.         num_point_embeddings (`int`, *op...

[View in documentation](configuration_edgetam.py_docs.md)

### `PreTrainedConfig`

Occurrences: 14

Context: ...r the License. from ...configuration_utils import PreTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   c...

[View in documentation](configuration_edgetam.py_docs.md)

### `TwoWayTransformer`

Occurrences: 1

Context: ...h = dynamic_multimask_stability_thresh          # TwoWayTransformer configuration         self.num_hidden_layers = nu...

[View in documentation](configuration_edgetam.py_docs.md)

### `__init__`

Occurrences: 8

Context: ...    "backbone_config": AutoConfig,     }      def __init__(         self,         backbone_config=None,     ...

[View in documentation](configuration_edgetam.py_docs.md)

### `attention_downsample_rate`

Occurrences: 4

Context: ...tention heads in the two-way transformer.         attention_downsample_rate (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_edgetam.py_docs.md)

### `backbone_channel_list`

Occurrences: 7

Context: ...sing             `AutoModel.from_config`.         backbone_channel_list (`List[int]`, *optional*, defaults to `[384, 192,...

[View in documentation](configuration_edgetam.py_docs.md)

### `backbone_config`

Occurrences: 13

Context: ...Config`] for more information.      Args:         backbone_config (`Union[dict, "PreTrainedConfig"]`, *optional*): ...

[View in documentation](configuration_edgetam.py_docs.md)

### `backbone_feature_sizes`

Occurrences: 7

Context: ...t of channel dimensions for the backbone.         backbone_feature_sizes (`List[List[int]]`, *optional*, defaults to `[[25...

[View in documentation](configuration_edgetam.py_docs.md)

### `base_config_key`

Occurrences: 3

Context: ...r initializing all weight matrices.      """      base_config_key = "vision_config"     model_type = "edgetam_visio...

[View in documentation](configuration_edgetam.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ions and # limitations under the License. from ...configuration_utils import PreTrainedConfig from ..auto import CONFIG...

[View in documentation](configuration_edgetam.py_docs.md)

### `dynamic_multimask_stability_delta`

Occurrences: 4

Context: ...r to use dynamic multimask via stability.         dynamic_multimask_stability_delta (`float`, *optional*, defaults to 0.05):         ...

[View in documentation](configuration_edgetam.py_docs.md)

### `dynamic_multimask_stability_thresh`

Occurrences: 4

Context: ...tability delta for the dynamic multimask.         dynamic_multimask_stability_thresh (`float`, *optional*, defaults to 0.98):         ...

[View in documentation](configuration_edgetam.py_docs.md)

### `dynamic_multimask_via_stability`

Occurrences: 4

Context: ...    The hidden dimension of the IoU head.         dynamic_multimask_via_stability (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_edgetam.py_docs.md)

### `edgetam_vision_model`

Occurrences: 2

Context: ...se_config_key = "vision_config"     model_type = "edgetam_vision_model"     sub_configs = {         "backbone_config": A...

[View in documentation](configuration_edgetam.py_docs.md)

### `features_only`

Occurrences: 1

Context: ...n1k",                 model_args={"in_chans": 3, "features_only": True, "out_indices": [0, 1, 2, 3]},            ...

[View in documentation](configuration_edgetam.py_docs.md)

### `fpn_hidden_size`

Occurrences: 4

Context: ...es of the feature maps from the backbone.         fpn_hidden_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_edgetam.py_docs.md)

### `fpn_kernel_size`

Occurrences: 4

Context: ...         The hidden dimension of the FPN.         fpn_kernel_size (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_edgetam.py_docs.md)

### `fpn_padding`

Occurrences: 4

Context: ... stride for the convolutions in the neck.         fpn_padding (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_edgetam.py_docs.md)

### `fpn_stride`

Occurrences: 4

Context: ...el size for the convolutions in the neck.         fpn_stride (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_edgetam.py_docs.md)

### `fpn_top_down_levels`

Occurrences: 7

Context: ...padding for the convolutions in the neck.         fpn_top_down_levels (`List[int]`, *optional*, defaults to `[2, 3]`): ...

[View in documentation](configuration_edgetam.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...antiate the backbone using             `AutoModel.from_config`.         backbone_channel_list (`List[int]`, *op...

[View in documentation](configuration_edgetam.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...is None:             backbone_config = AutoConfig.from_pretrained(                 "timm/repvit_m1.dist_in1k",     ...

[View in documentation](configuration_edgetam.py_docs.md)

### `hidden_act`

Occurrences: 12

Context: ...er of feature levels from the FPN to use.         hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_edgetam.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_edgetam.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...     Dimensionality of the hidden states.         image_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_edgetam.py_docs.md)

### `in_chans`

Occurrences: 1

Context: ...epvit_m1.dist_in1k",                 model_args={"in_chans": 3, "features_only": True, "out_indices": [0, 1,...

[View in documentation](configuration_edgetam.py_docs.md)

### `initializer_range`

Occurrences: 8

Context: ... The epsilon for the layer normalization.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_edgetam.py_docs.md)

### `iou_head_depth`

Occurrences: 4

Context: ...         The number of multimask outputs.         iou_head_depth (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_edgetam.py_docs.md)

### `iou_head_hidden_dim`

Occurrences: 4

Context: ...):             The depth of the IoU head.         iou_head_hidden_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_edgetam.py_docs.md)

### `layer_norm_eps`

Occurrences: 8

Context: ...n-linear activation function in the neck.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_edgetam.py_docs.md)

### `mask_decoder_config`

Occurrences: 14

Context: ...namic multimask.      """      base_config_key = "mask_decoder_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_edgetam.py_docs.md)

### `mask_input_channels`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         mask_input_channels (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_edgetam.py_docs.md)

### `mlp_dim`

Occurrences: 4

Context: ...ion function in the EDGETAM mask decoder.         mlp_dim (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_edgetam.py_docs.md)

### `model_args`

Occurrences: 1

Context: ...      "timm/repvit_m1.dist_in1k",                 model_args={"in_chans": 3, "features_only": True, "out_indic...

[View in documentation](configuration_edgetam.py_docs.md)

### `model_type`

Occurrences: 8

Context: ...   """      base_config_key = "vision_config"     model_type = "edgetam_vision_model"     sub_configs = {     ...

[View in documentation](configuration_edgetam.py_docs.md)

### `modular_edgetam`

Occurrences: 2

Context: ...ly generated from src/transformers/models/edgetam/modular_edgetam.py. #               Do NOT edit this file manuall...

[View in documentation](configuration_edgetam.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the two-way transformer.         num_attention_heads (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_edgetam.py_docs.md)

### `num_feature_levels`

Occurrences: 4

Context: ... levels for the top-down FPN connections.         num_feature_levels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_edgetam.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...on of the MLP in the two-way transformer.         num_hidden_layers (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_edgetam.py_docs.md)

### `num_multimask_outputs`

Occurrences: 4

Context: ...downsample rate for the attention layers.         num_multimask_outputs (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_edgetam.py_docs.md)

### `num_point_embeddings`

Occurrences: 4

Context: ...ls to be fed to the `MaskDecoder` module.         num_point_embeddings (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_edgetam.py_docs.md)

### `out_indices`

Occurrences: 1

Context: ...odel_args={"in_chans": 3, "features_only": True, "out_indices": [0, 1, 2, 3]},             )          self.back...

[View in documentation](configuration_edgetam.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ... expected output resolution of the image.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_edgetam.py_docs.md)

### `prompt_encoder_config`

Occurrences: 14

Context: ...e prompt encoder.     """      base_config_key = "prompt_encoder_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_edgetam.py_docs.md)

### `sub_configs`

Occurrences: 2

Context: ...nfig"     model_type = "edgetam_vision_model"     sub_configs = {         "backbone_config": AutoConfig,     } ...

[View in documentation](configuration_edgetam.py_docs.md)

### `timm_wrapper`

Occurrences: 1

Context: ...model_type"] = backbone_config.get("model_type", "timm_wrapper")             backbone_config = CONFIG_MAPPING[ba...

[View in documentation](configuration_edgetam.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...    prompt_encoder_config = prompt_encoder_config.to_dict()         if isinstance(mask_decoder_config, Edge...

[View in documentation](configuration_edgetam.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...   This file was automatically generated from src/transformers/models/edgetam/modular_edgetam.py. #             ...

[View in documentation](configuration_edgetam.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.      """   ...

[View in documentation](configuration_edgetam.py_docs.md)

### `vision_config`

Occurrences: 17

Context: ...weight matrices.      """      base_config_key = "vision_config"     model_type = "edgetam_vision_model"     sub_...

[View in documentation](configuration_edgetam.py_docs.md)

