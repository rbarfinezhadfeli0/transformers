# Keywords: configuration_glm4v_moe.py

**File**: `src/transformers/models/glm4v_moe/configuration_glm4v_moe.py`
**Keywords extracted**: 94

---

## Keyword Index

### `Glm4vMoeConfig`

Occurrences: 6

Context: ...  >>> from transformers import Glm4vMoeTextModel, Glm4vMoeConfig      >>> # Initializing a GLM-4.5V style configur...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `Glm4vMoeForConditionalGeneration`

Occurrences: 2

Context: ....      ```python     >>> from transformers import Glm4vMoeForConditionalGeneration, Glm4vMoeConfig      >>> # Initializing a GLM-4.5...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `Glm4vMoeTextConfig`

Occurrences: 4

Context: ...elf.attention_dropout = attention_dropout   class Glm4vMoeTextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `Glm4vMoeTextModel`

Occurrences: 2

Context: ...s.     ```python     >>> from transformers import Glm4vMoeTextModel, Glm4vMoeConfig      >>> # Initializing a GLM-4.5...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `Glm4vMoeVisionConfig`

Occurrences: 6

Context: ...onfig_validation, standardize_rope_params   class Glm4vMoeVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...=utf-8 # Copyright 2025 The ZhipuAI Inc. team and HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `Optional`

Occurrences: 27

Context: ...limitations under the License. from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...e"     base_config_key = "vision_config"      def __init__(         self,         depth=24,         hidden_s...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `attention_bias`

Occurrences: 8

Context: ...   Number of layers (depth) in the model.         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `attention_dropout`

Occurrences: 8

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...(["hidden_states"], ["hidden_states"]),     }     attribute_map = {         "num_local_experts": "n_routed_expert...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `base_config_key`

Occurrences: 2

Context: ...nfig     ```"""      model_type = "glm4v_moe"     base_config_key = "vision_config"      def __init__(         self...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...ensor parallel plan for base model `Glm4vMoe`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...the License. from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ....*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {    ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `first_k_dense_replace`

Occurrences: 4

Context: ...erts is only within `topk_group` groups).         first_k_dense_replace (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...lf_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "col...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 1

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...o/THUDM/GLM-4.1V-9B-Thinking).      Args:         hidden_size (`int`, *optional*, defaults to 1536):           ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `ignore_keys`

Occurrences: 1

Context: ...=rope_theta)         rope_config_validation(self, ignore_keys={"mrope_section"})          # MoE arguments      ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `image_end_token_id`

Occurrences: 4

Context: ...token index to encode the start of image.         image_end_token_id (`int`, *optional*, defaults to 151340):         ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         image_size (`int` or `list[int]`, *optional*, defaults to `[...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `image_start_token_id`

Occurrences: 4

Context: ...o token index to encode the image prompt.         image_start_token_id (`int`, *optional*, defaults to 151339):         ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...ect or dictionary of the vision backbone.         image_token_id (`int`, *optional*, defaults to 151363):         ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `in_channels`

Occurrences: 3

Context: ...ention_dropout=0.0,         num_heads=12,         in_channels=3,         image_size=336,         patch_size=14,...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `initializer_range`

Occurrences: 8

Context: ...out probability for the projection layer.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Glm4vMoeModel`]         hi...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ...d a bias to the queries, keys and values.         intermediate_size (`int`, *optional*, defaults to 13696):          ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *opti...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 8):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 2

Context: ...     ```"""      model_type = "Glm4vMoe_text"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parall...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...ers(embed->dense->dense->...->dense->moe->moe...->lm_head).                                                ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 65536):          ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `model_type`

Occurrences: 3

Context: ... >>> configuration = model.config     ```"""      model_type = "glm4v_moe"     base_config_key = "vision_confi...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `moe_intermediate_size`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         moe_intermediate_size (`int`, *optional*, defaults to 1408):           ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `mrope_section`

Occurrences: 1

Context: ...       rope_config_validation(self, ignore_keys={"mrope_section"})          # MoE arguments         self.moe_inte...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `n_group`

Occurrences: 4

Context: ...        Scaling factor or routed experts.         n_group (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `n_routed_experts`

Occurrences: 5

Context: ...1):             Number of shared experts.         n_routed_experts (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `n_shared_experts`

Occurrences: 4

Context: ...             number of experts per token.         n_shared_experts (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `norm_topk_prob`

Occurrences: 4

Context: ...                     \--k dense layers--/         norm_topk_prob (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 96):             ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...     The size (resolution) of each patch.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 4

Context: ...  Intermediate size of the routed expert.         num_experts_per_tok (`int`, *optional*, defaults to 8):             n...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ...ias=False,         attention_dropout=0.0,         num_heads=12,         in_channels=3,         image_size=336...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 46):             ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...he factor of the partial rotary position.         num_key_value_heads (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `num_local_experts`

Occurrences: 1

Context: ...n_states"]),     }     attribute_map = {         "num_local_experts": "n_routed_experts",     }     base_config_key =...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "c...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `out_hidden_size`

Occurrences: 4

Context: ...            The number of input channels.         out_hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `partial_rotary_factor`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         partial_rotary_factor (`float`, *optional*, defaults to 0.5): The facto...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `past_key_values`

Occurrences: 2

Context: ...lm4vMoe_text"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parallel plan for base mod...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to `14`):           ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `projection_dropout`

Occurrences: 1

Context: ...ropout probability for attention weights.         projection_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `rms_norm_eps`

Occurrences: 8

Context: ...e output hidden size of the vision model.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params   class Glm4vMoeVisionCo...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...nd output word embeddings should be tied.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...dropout = attention_dropout         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `routed_scaling_factor`

Occurrences: 4

Context: ...8):             Number of routed experts.         routed_scaling_factor (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 4

Context: ...ther to normalize the topk probabilities.         router_aux_loss_coef (`float`, *optional*, defaults to 0.0001):       ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...Moe`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `spatial_merge_size`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         spatial_merge_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params   class Glm4vMoeVisionConfig(PreTrainedConfig):  ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `sub_configs`

Occurrences: 5

Context: ...nfig     ```"""      model_type = "glm4v_moe"     sub_configs = {"vision_config": Glm4vMoeVisionConfig, "text_c...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `temporal_patch_size`

Occurrences: 4

Context: ...size used for merging spatial dimensions.         temporal_patch_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `text_config`

Occurrences: 11

Context: ... "n_routed_experts",     }     base_config_key = "text_config"      def __init__(         self,         vocab_s...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `topk_group`

Occurrences: 5

Context: ...     Number of groups for routed experts.         topk_group (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...   This file was automatically generated from src/transformers/models/glm4v_moe/modular_glm4v_moe.py. #         ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         ima...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ....mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "r...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `video_end_token_id`

Occurrences: 4

Context: ...token index to encode the start of video.         video_end_token_id (`int`, *optional*, defaults to 151342):         ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `video_start_token_id`

Occurrences: 4

Context: ...d token index to encode the end of image.         video_start_token_id (`int`, *optional*, defaults to 151341):         ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `video_token_id`

Occurrences: 4

Context: ...e token index to encode the image prompt.         video_token_id (`int`, *optional*, defaults to 151364):         ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `vision_config`

Occurrences: 11

Context: ...  model_type = "glm4v_moe"     base_config_key = "vision_config"      def __init__(         self,         depth=2...

[View in documentation](configuration_glm4v_moe.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 151424):         ...

[View in documentation](configuration_glm4v_moe.py_docs.md)

