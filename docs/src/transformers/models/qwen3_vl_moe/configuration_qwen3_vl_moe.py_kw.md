# Keywords: configuration_qwen3_vl_moe.py

**File**: `src/transformers/models/qwen3_vl_moe/configuration_qwen3_vl_moe.py`
**Keywords extracted**: 83

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...ding=utf-8 # Copyright 2025 The Qwen Team and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `Optional`

Occurrences: 22

Context: ...imitations under the License.  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeConfig`

Occurrences: 6

Context: ...ormers import Qwen3VLMoeForConditionalGeneration, Qwen3VLMoeConfig      >>> # Initializing a Qwen3VLMoe style config...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeForConditionalGeneration`

Occurrences: 4

Context: ....      ```python     >>> from transformers import Qwen3VLMoeForConditionalGeneration, Qwen3VLMoeConfig      >>> # Initializing a Qwen3...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeTextConfig`

Occurrences: 4

Context: ...onfig_validation, standardize_rope_params   class Qwen3VLMoeTextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeVisionConfig`

Occurrences: 3

Context: ...embeddings=tie_word_embeddings, **kwargs)   class Qwen3VLMoeVisionConfig(PreTrainedConfig):     model_type = "qwen3_vl_moe...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `RopeParameters`

Occurrences: 3

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...nd output word embeddings should be tied.         attention_bias (`bool`, defaults to `False`, *optional*, default...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `base_config_key`

Occurrences: 2

Context: ... ```"""      model_type = "qwen3_vl_moe_text"     base_config_key = "text_config"     keys_to_ignore_at_inference =...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...sor parallel plan for base model `Qwen3VLMoe`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...he License.  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `decoder_sparse_step`

Occurrences: 5

Context: ...ut ratio for the attention probabilities.         decoder_sparse_step (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `deepstack_visual_indexes`

Occurrences: 3

Context: ...84,         num_position_embeddings=2304,         deepstack_visual_indexes=[8, 16, 24],         initializer_range=0.02,     ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ....*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {    ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...lf_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "col...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 1

Context: ...27,         hidden_size=1152,         hidden_act="gelu_pytorch_tanh",         intermediate_size=4304,         num_hea...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         head_dim (`int`, *optional*):             The dimension of...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `hidden_act`

Occurrences: 7

Context: ...t is not specified, will default to `32`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...ds` passed when calling [`Qwen2MoeModel`]         hidden_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `ignore_keys`

Occurrences: 1

Context: ...=rope_theta)         rope_config_validation(self, ignore_keys={"mrope_section", "mrope_interleaved"})          ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...ect or dictionary of the vision backbone.         image_token_id (`int`, *optional*, defaults to 151655):         ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `in_channels`

Occurrences: 3

Context: ...rmediate_size=4304,         num_heads=16,         in_channels=3,         patch_size=16,         spatial_merge_s...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `initializer_range`

Occurrences: 7

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Qwen2MoeModel`]         hi...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `intermediate_size`

Occurrences: 7

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 5632):           ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *opti...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...efaults to 16):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 2

Context: ...moe_text"     base_config_key = "text_config"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parall...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 128000):         ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `mlp_only_layers`

Occurrences: 6

Context: ...0):             Number of routed experts.         mlp_only_layers (`List[int]`, *optional*, defaults to `[]`):     ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `model_type`

Occurrences: 3

Context: ... >>> configuration = model.config     ```"""      model_type = "qwen3_vl_moe_text"     base_config_key = "text...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `moe_intermediate_size`

Occurrences: 4

Context: ...          The frequency of the MoE layer.         moe_intermediate_size (`int`, *optional*, defaults to 1408):           ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `mrope_interleaved`

Occurrences: 1

Context: ...g_validation(self, ignore_keys={"mrope_section", "mrope_interleaved"})          # MoE arguments         self.decoder_...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `mrope_section`

Occurrences: 1

Context: ...       rope_config_validation(self, ignore_keys={"mrope_section", "mrope_interleaved"})          # MoE arguments ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `num_experts`

Occurrences: 4

Context: ...:             Number of selected experts.         num_experts (`int`, *optional*, defaults to 60):             ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 4

Context: ...  Intermediate size of the routed expert.         num_experts_per_tok (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ...ch_tanh",         intermediate_size=4304,         num_heads=16,         in_channels=3,         patch_size=16,...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer encoder.         num_key_value_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...         The list contains layer index, from 0 to num_layers-1 if we have num_layers layers             If `ml...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `num_position_embeddings`

Occurrences: 3

Context: ...tch_size=2,         out_hidden_size=3584,         num_position_embeddings=2304,         deepstack_visual_indexes=[8, 16, 24...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "c...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `out_hidden_size`

Occurrences: 3

Context: ...ge_size=2,         temporal_patch_size=2,         out_hidden_size=3584,         num_position_embeddings=2304,      ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `past_key_values`

Occurrences: 2

Context: ..."text_config"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parallel plan for base mod...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `patch_size`

Occurrences: 3

Context: ...     num_heads=16,         in_channels=3,         patch_size=16,         spatial_merge_size=2,         tempora...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params   class Qwen3VLMoeTextCo...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ..._step` is used to determine the sparsity.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...size // num_attention_heads         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...Moe`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `spatial_merge_size`

Occurrences: 3

Context: ...    in_channels=3,         patch_size=16,         spatial_merge_size=2,         temporal_patch_size=2,         out_hid...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params   class Qwen3VLMoeTextConfig(PreTrainedConfig):  ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `sub_configs`

Occurrences: 5

Context: ...g     ```"""      model_type = "qwen3_vl_moe"     sub_configs = {"vision_config": Qwen3VLMoeVisionConfig, "text...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `temporal_patch_size`

Occurrences: 3

Context: ...ch_size=16,         spatial_merge_size=2,         temporal_patch_size=2,         out_hidden_size=3584,         num_posi...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `text_config`

Occurrences: 11

Context: ...type = "qwen3_vl_moe_text"     base_config_key = "text_config"     keys_to_ignore_at_inference = ["past_key_val...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `tie_word_embeddings`

Occurrences: 8

Context: ...    relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...   This file was automatically generated from src/transformers/models/qwen3_vl_moe/modular_qwen3_vl_moe.py. #   ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ....mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "r...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `video_token_id`

Occurrences: 4

Context: ...e token index to encode the image prompt.         video_token_id (`int`, *optional*, defaults to 151656):         ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `vision_config`

Occurrences: 11

Context: ...odel_type = "qwen3_vl_moe"     base_config_key = "vision_config"      def __init__(         self,         depth=2...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `vision_end_token_id`

Occurrences: 4

Context: ...t token index to encode the image prompt.         vision_end_token_id (`int`, *optional*, defaults to 151653):         ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `vision_start_token_id`

Occurrences: 4

Context: ...o token index to encode the image prompt.         vision_start_token_id (`int`, *optional*, defaults to 151652):         ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 151936):         ...

[View in documentation](configuration_qwen3_vl_moe.py_docs.md)

