# Keywords: configuration_qwen2_5_vl.py

**File**: `src/transformers/models/qwen2_5_vl/configuration_qwen2_5_vl.py`
**Keywords extracted**: 88

---

## Keyword Index

### `BaseClass`

Occurrences: 1

Context: ...t values         # that are in text config to the BaseClass defaults. The Base         # config has many text...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ding=utf-8 # Copyright 2025 The Qwen Team and The HuggingFace Inc. team. All rights reserved. # # This code is ...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `Optional`

Occurrences: 19

Context: ...imitations under the License.  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_util...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLConfig`

Occurrences: 6

Context: ...>>> from transformers import Qwen2_5_VLTextModel, Qwen2_5_VLConfig      >>> # Initializing a Qwen2_5_VL style config...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLForConditionalGeneration`

Occurrences: 2

Context: ....      ```python     >>> from transformers import Qwen2_5_VLForConditionalGeneration, Qwen2_5_VLConfig      >>> # Initializing a Qwen2...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLTextConfig`

Occurrences: 5

Context: ...elf.initializer_range = initializer_range   class Qwen2_5_VLTextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLTextModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`Qwen2_5_VLTextModel`]. It is used to instantiate a     Qwen2-VL model...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLVisionConfig`

Occurrences: 3

Context: ...onfig_validation, standardize_rope_params   class Qwen2_5_VLVisionConfig(PreTrainedConfig):     model_type = "qwen2_5_vl" ...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...ype_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `TextConfig`

Occurrences: 1

Context: ...one:             # For BC use all kwargs to init `TextConfig`             self.text_config = self.sub_configs[...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `__getattribute__`

Occurrences: 5

Context: ...         if (             (text_config := super().__getattribute__("__dict__").get("text_config")) is not None      ...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...l"     base_config_key = "vision_config"      def __init__(         self,         depth=32,         hidden_s...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `__setattr__`

Occurrences: 2

Context: ... kwargs.pop("attn_implementation", None)      def __setattr__(self, key, value):         if (             (text...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...        Attention pattern for each layer.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...d         self._attn_implementation = kwargs.pop("attn_implementation", None)      def __setattr__(self, key, value):  ...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `base_config_key`

Occurrences: 2

Context: ...TrainedConfig):     model_type = "qwen2_5_vl"     base_config_key = "vision_config"      def __init__(         self...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...sor parallel plan for base model `Qwen2_5_VL`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...he License.  from typing import Optional  from ...configuration_utils import PreTrainedConfig, layer_type_validation fr...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ....*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {    ...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...i >= self.max_window_layers                 else "full_attention"                 for i in range(self.num_hidden_l...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `fullatt_block_indexes`

Occurrences: 3

Context: ...w_size=112,         out_hidden_size=3584,         fullatt_block_indexes=[7, 15, 23, 31],         initializer_range=0.02, ...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...lf_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "col...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `hidden_act`

Occurrences: 7

Context: ...      depth=32,         hidden_size=3584,         hidden_act="silu",         intermediate_size=3420,         n...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...__init__(         self,         depth=32,         hidden_size=3584,         hidden_act="silu",         intermed...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `ignore_keys`

Occurrences: 1

Context: ... = "default"         rope_config_validation(self, ignore_keys={"mrope_section"})         super().__init__(tie_w...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...ect or dictionary of the vision backbone.         image_token_id (`int`, *optional*, defaults to 151655):         ...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `in_channels`

Occurrences: 3

Context: ...rmediate_size=3420,         num_heads=16,         in_channels=3,         patch_size=14,         spatial_merge_s...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `initializer_range`

Occurrences: 7

Context: ...   fullatt_block_indexes=[7, 15, 23, 31],         initializer_range=0.02,         **kwargs,     ):         super().__...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Qwen2_5_VLModel`]         ...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `intermediate_size`

Occurrences: 7

Context: ...den_size=3584,         hidden_act="silu",         intermediate_size=3420,         num_heads=16,         in_channels=3...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *opti...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 8):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 2

Context: ..._vl_text"     base_config_key = "text_config"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parall...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `layer_type_validation`

Occurrences: 2

Context: ...m ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `layer_types`

Occurrences: 7

Context: ... will use SWA (Sliding Window Attention).         layer_types (`list`, *optional*):             Attention patte...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 32768):          ...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `max_window_layers`

Occurrences: 6

Context: ...If not specified, will default to `4096`.         max_window_layers (`int`, *optional*, defaults to 80):             ...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `model_type`

Occurrences: 5

Context: ...ass Qwen2_5_VLVisionConfig(PreTrainedConfig):     model_type = "qwen2_5_vl"     base_config_key = "vision_conf...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...t PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `mrope_section`

Occurrences: 1

Context: ...       rope_config_validation(self, ignore_keys={"mrope_section"})         super().__init__(tie_word_embeddings=t...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ...t="silu",         intermediate_size=3420,         num_heads=16,         in_channels=3,         patch_size=14,...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 80):             ...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer encoder.         num_key_value_heads (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "c...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `out_hidden_size`

Occurrences: 3

Context: ...ns_per_second=4,         window_size=112,         out_hidden_size=3584,         fullatt_block_indexes=[7, 15, 23, 3...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `past_key_values`

Occurrences: 2

Context: ..."text_config"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parallel plan for base mod...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `patch_size`

Occurrences: 3

Context: ...     num_heads=16,         in_channels=3,         patch_size=14,         spatial_merge_size=2,         tempora...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params   class Qwen2_5_VLVision...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `rope_parameters`

Occurrences: 7

Context: ...ut ratio for the attention probabilities.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...dropout = attention_dropout         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `rope_type`

Occurrences: 2

Context: ...heta=rope_theta)         if self.rope_parameters["rope_type"] == "mrope":             self.rope_parameters["r...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ..._VL`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `sliding_attention`

Occurrences: 1

Context: ...            self.layer_types = [                 "sliding_attention"                 if self.sliding_window is not No...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `sliding_window`

Occurrences: 5

Context: ... Whether to use sliding window attention.         sliding_window (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `spatial_merge_size`

Occurrences: 3

Context: ...    in_channels=3,         patch_size=14,         spatial_merge_size=2,         temporal_patch_size=2,         tokens_...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params   class Qwen2_5_VLVisionConfig(PreTrainedConfig):...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `sub_configs`

Occurrences: 5

Context: ...fig     ```"""      model_type = "qwen2_5_vl"     sub_configs = {"vision_config": Qwen2_5_VLVisionConfig, "text...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `temporal_patch_size`

Occurrences: 3

Context: ...ch_size=14,         spatial_merge_size=2,         temporal_patch_size=2,         tokens_per_second=4,         window_si...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `text_config`

Occurrences: 20

Context: ...l_type = "qwen2_5_vl_text"     base_config_key = "text_config"     keys_to_ignore_at_inference = ["past_key_val...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `tokens_per_second`

Occurrences: 3

Context: ...ge_size=2,         temporal_patch_size=2,         tokens_per_second=4,         window_size=112,         out_hidden_si...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...   This file was automatically generated from src/transformers/models/qwen2_5_vl/modular_qwen2_5_vl.py. #       ...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ....mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "r...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `use_sliding_window`

Occurrences: 5

Context: ...nd output word embeddings should be tied.         use_sliding_window (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `video_token_id`

Occurrences: 4

Context: ...e token index to encode the image prompt.         video_token_id (`int`, *optional*, defaults to 151656):         ...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `vision_config`

Occurrences: 11

Context: ... model_type = "qwen2_5_vl"     base_config_key = "vision_config"      def __init__(         self,         depth=3...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `vision_end_token_id`

Occurrences: 4

Context: ...en index to denote start of vision input.         vision_end_token_id (`int`, *optional*, defaults to 151653):         ...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `vision_start_token_id`

Occurrences: 4

Context: ...o token index to encode the image prompt.         vision_start_token_id (`int`, *optional*, defaults to 151652):         ...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 152064):         ...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

### `window_size`

Occurrences: 3

Context: ...atch_size=2,         tokens_per_second=4,         window_size=112,         out_hidden_size=3584,         fullat...

[View in documentation](configuration_qwen2_5_vl.py_docs.md)

