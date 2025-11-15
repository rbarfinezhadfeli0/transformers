# Keywords: configuration_qwen3_vl.py

**File**: `src/transformers/models/qwen3_vl/configuration_qwen3_vl.py`
**Keywords extracted**: 63

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...ding=utf-8 # Copyright 2025 The Qwen Team and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `Optional`

Occurrences: 17

Context: ...limitations under the License. from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `Qwen3VLConfig`

Occurrences: 4

Context: ...embeddings=tie_word_embeddings, **kwargs)   class Qwen3VLConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `Qwen3VLForConditionalGeneration`

Occurrences: 2

Context: ....      ```python     >>> from transformers import Qwen3VLForConditionalGeneration, Qwen3VLConfig      >>> # Initializing a Qwen3-VL...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `Qwen3VLTextConfig`

Occurrences: 6

Context: ...visual_indexes = deepstack_visual_indexes   class Qwen3VLTextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `Qwen3VLTextModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`Qwen3VLTextModel`]. It is used to instantiate a     Qwen3-VL model...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `Qwen3VLVisionConfig`

Occurrences: 3

Context: ...onfig_validation, standardize_rope_params   class Qwen3VLVisionConfig(PreTrainedConfig):     model_type = "qwen3_vl"   ...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...l"     base_config_key = "vision_config"      def __init__(         self,         depth=27,         hidden_s...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, defaults to `False`, *optional*, default...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `base_config_key`

Occurrences: 2

Context: ...reTrainedConfig):     model_type = "qwen3_vl"     base_config_key = "vision_config"      def __init__(         self...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...the License. from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `deepstack_visual_indexes`

Occurrences: 3

Context: ...84,         num_position_embeddings=2304,         deepstack_visual_indexes=[8, 16, 24],         initializer_range=0.02,     ...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 1

Context: ...27,         hidden_size=1152,         hidden_act="gelu_pytorch_tanh",         intermediate_size=4304,         num_hea...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...t is not specified, will default to `32`.         head_dim (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `hidden_act`

Occurrences: 7

Context: ...      depth=27,         hidden_size=1152,         hidden_act="gelu_pytorch_tanh",         intermediate_size=43...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...__init__(         self,         depth=27,         hidden_size=1152,         hidden_act="gelu_pytorch_tanh",    ...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `ignore_keys`

Occurrences: 1

Context: ...=rope_theta)         rope_config_validation(self, ignore_keys={"mrope_section", "mrope_interleaved"})          ...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...ect or dictionary of the vision backbone.         image_token_id (`int`, *optional*, defaults to 151655):         ...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `in_channels`

Occurrences: 3

Context: ...rmediate_size=4304,         num_heads=16,         in_channels=3,         patch_size=16,         spatial_merge_s...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `initializer_range`

Occurrences: 7

Context: ...    deepstack_visual_indexes=[8, 16, 24],         initializer_range=0.02,         **kwargs,     ):         super().__...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Qwen3VLModel`]         hid...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `intermediate_size`

Occurrences: 7

Context: ...,         hidden_act="gelu_pytorch_tanh",         intermediate_size=4304,         num_heads=16,         in_channels=3...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *opti...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...efaults to 32):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...sionConfig, "text_config": Qwen3VLTextConfig}     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 128000):         ...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `model_type`

Occurrences: 3

Context: ... class Qwen3VLVisionConfig(PreTrainedConfig):     model_type = "qwen3_vl"     base_config_key = "vision_config...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `mrope_interleaved`

Occurrences: 1

Context: ...g_validation(self, ignore_keys={"mrope_section", "mrope_interleaved"})          super().__init__(tie_word_embeddings=...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `mrope_section`

Occurrences: 1

Context: ...       rope_config_validation(self, ignore_keys={"mrope_section", "mrope_interleaved"})          super().__init__...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ...ch_tanh",         intermediate_size=4304,         num_heads=16,         in_channels=3,         patch_size=16,...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer encoder.         num_key_value_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `num_position_embeddings`

Occurrences: 3

Context: ...tch_size=2,         out_hidden_size=3584,         num_position_embeddings=2304,         deepstack_visual_indexes=[8, 16, 24...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `out_hidden_size`

Occurrences: 3

Context: ...ge_size=2,         temporal_patch_size=2,         out_hidden_size=3584,         num_position_embeddings=2304,      ...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...VLTextConfig}     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         text_c...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `patch_size`

Occurrences: 3

Context: ...     num_heads=16,         in_channels=3,         patch_size=16,         spatial_merge_size=2,         tempora...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params   class Qwen3VLVisionCon...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...nd output word embeddings should be tied.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...dropout = attention_dropout         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `spatial_merge_size`

Occurrences: 3

Context: ...    in_channels=3,         patch_size=16,         spatial_merge_size=2,         temporal_patch_size=2,         out_hid...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params   class Qwen3VLVisionConfig(PreTrainedConfig):   ...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `sub_configs`

Occurrences: 5

Context: ...onfig     ```"""      model_type = "qwen3_vl"     sub_configs = {"vision_config": Qwen3VLVisionConfig, "text_co...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `temporal_patch_size`

Occurrences: 3

Context: ...ch_size=16,         spatial_merge_size=2,         temporal_patch_size=2,         out_hidden_size=3584,         num_posi...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `text_config`

Occurrences: 11

Context: ...del_type = "qwen3_vl_text"     base_config_key = "text_config"      def __init__(         self,         vocab_s...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `tie_word_embeddings`

Occurrences: 8

Context: ...    relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...   This file was automatically generated from src/transformers/models/qwen3_vl/modular_qwen3_vl.py. #           ...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `video_token_id`

Occurrences: 4

Context: ...e token index to encode the image prompt.         video_token_id (`int`, *optional*, defaults to 151656):         ...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `vision_config`

Occurrences: 11

Context: ...   model_type = "qwen3_vl"     base_config_key = "vision_config"      def __init__(         self,         depth=2...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `vision_end_token_id`

Occurrences: 4

Context: ...t token index to encode the image prompt.         vision_end_token_id (`int`, *optional*, defaults to 151653):         ...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `vision_start_token_id`

Occurrences: 4

Context: ...o token index to encode the image prompt.         vision_start_token_id (`int`, *optional*, defaults to 151652):         ...

[View in documentation](configuration_qwen3_vl.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 151936):         ...

[View in documentation](configuration_qwen3_vl.py_docs.md)

