# Keywords: configuration_phi4_multimodal.py

**File**: `src/transformers/models/phi4_multimodal/configuration_phi4_multimodal.py`
**Keywords extracted**: 108

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # Copyright 2025 Microsoft and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `Optional`

Occurrences: 25

Context: ...nder the License.  import math from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `Phi4MultimodalAudioConfig`

Occurrences: 9

Context: ...       self.feature_layer = feature_layer   class Phi4MultimodalAudioConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `Phi4MultimodalConfig`

Occurrences: 4

Context: ... 1)         self.nemo_final_size = length   class Phi4MultimodalConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `Phi4MultimodalModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`Phi4MultimodalModel`]. It is used to instantiate a     Phi4Multimodal...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `Phi4MultimodalVisionConfig`

Occurrences: 9

Context: ...onfig_validation, standardize_rope_params   class Phi4MultimodalVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...    if time_reduction % 2 != 0:             raise ValueError("`time_reduction` should be a multiple of 2!")   ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...n"     base_config_key = "vision_config"      def __init__(         self,         hidden_size=1152,         ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `_rope_parameters_adjustment`

Occurrences: 2

Context: ...        rope_config_validation(self)         self._rope_parameters_adjustment()         self._rope_parameters_validation()     ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `_rope_parameters_validation`

Occurrences: 2

Context: ...  self._rope_parameters_adjustment()         self._rope_parameters_validation()         self.sliding_window = sliding_window   ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `attention_dropout`

Occurrences: 8

Context: ...n used by the layer normalization layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `audio_config`

Occurrences: 9

Context: ....co/microsoft/Phi-4-multimodal-instruct).         audio_config (`Phi4MultimodalAudioConfig` or `dict`, *optional...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `audio_token_id`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         audio_token_id (`int`, *optional*, defaults to 200011):         ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `base_config_key`

Occurrences: 1

Context: ...""      model_type = "phi4_multimodal_vision"     base_config_key = "vision_config"      def __init__(         self...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...icate here due to the `chunk` operation     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.self_attn.qkv_proj": "colwi...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `bias_max_distance`

Occurrences: 4

Context: ...     Time reduction (subsampling factor).         bias_max_distance (`int`, *optional*, defaults to 1000):           ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `bias_symmetric`

Occurrences: 4

Context: ...e for the relative attention bias module.         bias_symmetric (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...y embedding. Must be between 0.0 and 1.0.         bos_token_id (`int`, *optional*, defaults to 199999):         ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `chunk_size`

Occurrences: 4

Context: ...n-linear activation function in the MLPs.         chunk_size (`int`, *optional*, defaults to -1):             ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `colwise_rep`

Occurrences: 2

Context: ..._plan = {         "layers.*.self_attn.qkv_proj": "colwise_rep",  # we need to replicate here due to the slicing...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... import math from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `conv_activation`

Occurrences: 4

Context: ...or the depth-wise separable conv modules.         conv_activation (`str`, *optional*, defaults to `"swish"`):      ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `conv_glu_type`

Occurrences: 4

Context: ...          Input size for the audio model.         conv_glu_type (`str`, *optional*, defaults to `"swish"`):      ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `crop_size`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         crop_size (`int`, *optional*, defaults to 448):            ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `depthwise_multiplier`

Occurrences: 4

Context: ...in the depth-wise separable conv modules.         depthwise_multiplier (`int`, *optional*, defaults to 1):             I...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `depthwise_separable_out_channel`

Occurrences: 4

Context: ... channels in the point-wise conv modules.         depthwise_separable_out_channel (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...ue to the `chunk` operation         "layers.*.mlp.down_proj": "rowwise_rep",  # we need to replicate here due...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `downsample_rate`

Occurrences: 4

Context: ...ber of channels in the nemo conv modules.         downsample_rate (`int`, *optional*, defaults to 1):             D...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `dropout_rate`

Occurrences: 4

Context: ...      The left chunk to create the masks.         dropout_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `embd_pdrop`

Occurrences: 4

Context: ...     Dropout probability for mlp outputs.         embd_pdrop (`int`, *optional*, defaults to 0.0):            ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...eration     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ... id of the "beginning-of-sequence" token.         eos_token_id (`int` or `list[int]`, *optional*, defaults to `[...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `ext_pw_out_channel`

Occurrences: 4

Context: ...s to 0.0):             The dropout ratio.         ext_pw_out_channel (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `feature_layer`

Occurrences: 8

Context: ... 200010):             The image token id.         feature_layer (`int`, *optional*, defaults to -2):             ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...tion     >>> configuration = Phi4MultimodalConfig.from_pretrained("microsoft/Phi-4-multimodal-instruct")      >>> #...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `gate_up_proj`

Occurrences: 1

Context: ...e due to the slicing of qkv         "layers.*.mlp.gate_up_proj": "colwise_rep",  # we need to replicate here due...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_nor...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 2

Context: ...t (`str` or `function`, *optional*, defaults to `"gelu_pytorch_tanh"`):             The non-linear activation functio...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...     The size (resolution) of each patch.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `hidden_size`

Occurrences: 13

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 1152):           ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...  Number of channels in the input images.         image_size (`int`, *optional*, defaults to 448):            ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...          Crop size for the input images.         image_token_id (`int`, *optional*, defaults to 200010):         ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `initializer_range`

Occurrences: 8

Context: ...ple rate for the audio feature extractor.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `input_size`

Occurrences: 5

Context: ... activation function in the conv modules.         input_size (`int`, *optional*, defaults to 80):             ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Phi3Model`].         hidde...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `intermediate_size`

Occurrences: 12

Context: ... the encoder layers and the pooler layer.         intermediate_size (`int`, *optional*, defaults to 4304):           ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`. Whether to tie weight embeddings or not.  ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `kernel_size`

Occurrences: 4

Context: ...or the depth-wise separable conv modules.         kernel_size (`int`, *optional*, defaults to 3):             K...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 8):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...   ```"""      model_type = "phi4_multimodal"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = { ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ..."gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `left_chunk`

Occurrences: 4

Context: ...      The chunk size to create the masks.         left_chunk (`int`, *optional*, defaults to 18):             ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `long_factor`

Occurrences: 3

Context: ...arameters_long_factor = self.rope_parameters.get("long_factor", None)         rotary_ndims = int(self.hidden_si...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `math`

Occurrences: 3

Context: ...ions and # limitations under the License.  import math from typing import Optional  from ...configuratio...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 131072):         ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `model_type`

Occurrences: 3

Context: ...on = Phi4MultimodalVisionConfig()     ```"""      model_type = "phi4_multimodal_vision"     base_config_key = ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `nemo_activation`

Occurrences: 4

Context: ...ttention bias should be symmetric or not.         nemo_activation (`str`, *optional*, defaults to `"relu"`):       ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `nemo_conv_channels`

Occurrences: 4

Context: ...vation function in the nemo conv modules.         nemo_conv_channels (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `nemo_final_size`

Occurrences: 1

Context: ...h = math.floor((length - 1) / 2 + 1)         self.nemo_final_size = length   class Phi4MultimodalConfig(PreTrainedC...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `num_attention_heads`

Occurrences: 16

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `num_blocks`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         num_blocks (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...orward) layer in the Transformer encoder.         num_hidden_layers (`int`, *optional*, defaults to 27):             ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...to the slicing of qkv         "layers.*.self_attn.o_proj": "rowwise_rep",  # we need to replicate here due...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `original_max_position_embeddings`

Occurrences: 4

Context: ...             The id of the padding token.         original_max_position_embeddings (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...   The id of the "end-of-sequence" token.         pad_token_id (`int`, *optional*, defaults to 199999):         ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `partial_rotary_factor`

Occurrences: 5

Context: ...   with longer `max_position_embeddings`.         partial_rotary_factor (`float`, *optional*, defaults to `1.0`):        ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...4_multimodal"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.se...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 14):             ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `qkv_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.qkv_proj": "colwise_rep",  # we need to replicate here due...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `quick_gelu`

Occurrences: 1

Context: ...            `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`,...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `resid_pdrop`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         resid_pdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params   class Phi4MultimodalVi...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `rope_parameters`

Occurrences: 20

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `rope_parameters_long_factor`

Occurrences: 7

Context: ...rope_parameters.get("short_factor", None)         rope_parameters_long_factor = self.rope_parameters.get("long_factor", None)  ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `rope_parameters_short_factor`

Occurrences: 7

Context: ...lf.rope_parameters.get("rope_type", None)         rope_parameters_short_factor = self.rope_parameters.get("short_factor", None) ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `rope_parameters_type`

Occurrences: 6

Context: ...n for backward compatibility.         """         rope_parameters_type = self.rope_parameters.get("rope_type", None)    ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...tor = partial_rotary_factor         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `rope_type`

Occurrences: 3

Context: ... rope_parameters_type = self.rope_parameters.get("rope_type", None)          # For backward compatibility if ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `rotary_ndims`

Occurrences: 5

Context: ....rope_parameters.get("long_factor", None)         rotary_ndims = int(self.hidden_size // self.num_attention_head...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `rowwise_rep`

Occurrences: 2

Context: ...cing of qkv         "layers.*.self_attn.o_proj": "rowwise_rep",  # we need to replicate here due to the slicing...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...es"]     base_model_tp_plan = {         "layers.*.self_attn.qkv_proj": "colwise_rep",  # we need to replicate...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `short_factor`

Occurrences: 3

Context: ...rameters_short_factor = self.rope_parameters.get("short_factor", None)         rope_parameters_long_factor = sel...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `sliding_window`

Occurrences: 4

Context: ... RoPE embeddings when using long scaling.         sliding_window (`int`, *optional*):             Sliding window a...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params   class Phi4MultimodalVisionConfig(PreTrainedConf...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...["hidden_states"], ["hidden_states"]),     }      sub_configs = {"audio_config": Phi4MultimodalAudioConfig, "vi...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ... Whether to tie weight embeddings or not.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `time_reduction`

Occurrences: 7

Context: ... function in the point-wise conv modules.         time_reduction (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...   This file was automatically generated from src/transformers/models/phi4_multimodal/modular_phi4_multimodal.py...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         aud...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `typing`

Occurrences: 1

Context: ... limitations under the License.  import math from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...  The epsilon value used for the RMSNorm.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `vision_config`

Occurrences: 11

Context: ...= "phi4_multimodal_vision"     base_config_key = "vision_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 200064):         ...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

### `which`

Occurrences: 3

Context: ...       The index of the layer of the encoder from which to extract image features.      Example:      ```...

[View in documentation](configuration_phi4_multimodal.py_docs.md)

