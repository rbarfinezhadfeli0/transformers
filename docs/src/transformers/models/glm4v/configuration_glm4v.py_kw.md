# Keywords: configuration_glm4v.py

**File**: `src/transformers/models/glm4v/configuration_glm4v.py`
**Keywords extracted**: 81

---

## Keyword Index

### `Glm4vConfig`

Occurrences: 6

Context: ...     >>> from transformers import Glm4vTextModel, Glm4vConfig      >>> # Initializing a GLM-4.1V style configur...

[View in documentation](configuration_glm4v.py_docs.md)

### `Glm4vForConditionalGeneration`

Occurrences: 2

Context: ....      ```python     >>> from transformers import Glm4vForConditionalGeneration, Glm4vConfig      >>> # Initializing a GLM-4.1V s...

[View in documentation](configuration_glm4v.py_docs.md)

### `Glm4vTextConfig`

Occurrences: 4

Context: ...elf.attention_dropout = attention_dropout   class Glm4vTextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_glm4v.py_docs.md)

### `Glm4vTextModel`

Occurrences: 2

Context: ....      ```python     >>> from transformers import Glm4vTextModel, Glm4vConfig      >>> # Initializing a GLM-4.1V s...

[View in documentation](configuration_glm4v.py_docs.md)

### `Glm4vVisionConfig`

Occurrences: 6

Context: ...onfig_validation, standardize_rope_params   class Glm4vVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_glm4v.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...=utf-8 # Copyright 2025 The ZhipuAI Inc. team and HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_glm4v.py_docs.md)

### `Optional`

Occurrences: 17

Context: ...limitations under the License. from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_glm4v.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_glm4v.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_glm4v.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...v"     base_config_key = "vision_config"      def __init__(         self,         depth=24,         hidden_s...

[View in documentation](configuration_glm4v.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...   Number of layers (depth) in the model.         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_glm4v.py_docs.md)

### `attention_dropout`

Occurrences: 8

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_glm4v.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_glm4v.py_docs.md)

### `base_config_key`

Occurrences: 2

Context: ...l.config     ```"""      model_type = "glm4v"     base_config_key = "vision_config"      def __init__(         self...

[View in documentation](configuration_glm4v.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...icate here due to the `chunk` operation     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_glm4v.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...t tensor parallel plan for base model `Glm4v`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](configuration_glm4v.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ... "rowwise",         "layers.*.mlp.gate_up_proj": "colwise_rep",  # we need to replicate here due to the `chunk`...

[View in documentation](configuration_glm4v.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...the License. from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_glm4v.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...ue to the `chunk` operation         "layers.*.mlp.down_proj": "rowwise_rep",  # we need to replicate here due...

[View in documentation](configuration_glm4v.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...eration     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_glm4v.py_docs.md)

### `gate_up_proj`

Occurrences: 1

Context: ...lf_attn.o_proj": "rowwise",         "layers.*.mlp.gate_up_proj": "colwise_rep",  # we need to replicate here due...

[View in documentation](configuration_glm4v.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_glm4v.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_glm4v.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 1

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_glm4v.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...o/THUDM/GLM-4.1V-9B-Thinking).      Args:         hidden_size (`int`, *optional*, defaults to 1536):           ...

[View in documentation](configuration_glm4v.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_glm4v.py_docs.md)

### `ignore_keys`

Occurrences: 1

Context: ...=rope_theta)         rope_config_validation(self, ignore_keys={"mrope_section"})         self.image_token_id = ...

[View in documentation](configuration_glm4v.py_docs.md)

### `image_end_token_id`

Occurrences: 4

Context: ...token index to encode the start of image.         image_end_token_id (`int`, *optional*, defaults to 151340):         ...

[View in documentation](configuration_glm4v.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         image_size (`int` or `list[int]`, *optional*, defaults to `[...

[View in documentation](configuration_glm4v.py_docs.md)

### `image_start_token_id`

Occurrences: 4

Context: ...o token index to encode the image prompt.         image_start_token_id (`int`, *optional*, defaults to 151339):         ...

[View in documentation](configuration_glm4v.py_docs.md)

### `image_token_id`

Occurrences: 8

Context: ...   with longer `max_position_embeddings`.         image_token_id (`int`, *optional*):             Token index used...

[View in documentation](configuration_glm4v.py_docs.md)

### `in_channels`

Occurrences: 3

Context: ...ention_dropout=0.0,         num_heads=12,         in_channels=3,         image_size=336,         patch_size=14,...

[View in documentation](configuration_glm4v.py_docs.md)

### `initializer_range`

Occurrences: 8

Context: ...out probability for the projection layer.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_glm4v.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](configuration_glm4v.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_glm4v.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Glm4vModel`]         hidde...

[View in documentation](configuration_glm4v.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ...d a bias to the queries, keys and values.         intermediate_size (`int`, *optional*, defaults to 13696):          ...

[View in documentation](configuration_glm4v.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *opti...

[View in documentation](configuration_glm4v.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](configuration_glm4v.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 2):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_glm4v.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 2

Context: ...m4v_text"     base_config_key = "text_config"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parall...

[View in documentation](configuration_glm4v.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 32768):          ...

[View in documentation](configuration_glm4v.py_docs.md)

### `model_type`

Occurrences: 3

Context: ... >>> configuration = model.config     ```"""      model_type = "glm4v"     base_config_key = "vision_config"  ...

[View in documentation](configuration_glm4v.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_glm4v.py_docs.md)

### `mrope_section`

Occurrences: 1

Context: ...       rope_config_validation(self, ignore_keys={"mrope_section"})         self.image_token_id = image_token_id  ...

[View in documentation](configuration_glm4v.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_glm4v.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...     The size (resolution) of each patch.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_glm4v.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ...ias=False,         attention_dropout=0.0,         num_heads=12,         in_channels=3,         image_size=336...

[View in documentation](configuration_glm4v.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 40):             ...

[View in documentation](configuration_glm4v.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer encoder.         num_key_value_heads (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_glm4v.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate_up_proj":...

[View in documentation](configuration_glm4v.py_docs.md)

### `out_hidden_size`

Occurrences: 4

Context: ...            The number of input channels.         out_hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_glm4v.py_docs.md)

### `past_key_values`

Occurrences: 2

Context: ..."text_config"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parallel plan for base mod...

[View in documentation](configuration_glm4v.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to `14`):           ...

[View in documentation](configuration_glm4v.py_docs.md)

### `projection_dropout`

Occurrences: 1

Context: ...ropout probability for attention weights.         projection_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_glm4v.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](configuration_glm4v.py_docs.md)

### `rms_norm_eps`

Occurrences: 8

Context: ...e output hidden size of the vision model.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_glm4v.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params   class Glm4vVisionConfi...

[View in documentation](configuration_glm4v.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...ut ratio for the attention probabilities.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_glm4v.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...dropout = attention_dropout         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_glm4v.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_glm4v.py_docs.md)

### `rowwise_rep`

Occurrences: 1

Context: ...unk` operation         "layers.*.mlp.down_proj": "rowwise_rep",  # we need to replicate here due to the `chunk`...

[View in documentation](configuration_glm4v.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...m4v`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](configuration_glm4v.py_docs.md)

### `spatial_merge_size`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         spatial_merge_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_glm4v.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params   class Glm4vVisionConfig(PreTrainedConfig):     ...

[View in documentation](configuration_glm4v.py_docs.md)

### `sub_configs`

Occurrences: 5

Context: ...l.config     ```"""      model_type = "glm4v"     sub_configs = {"vision_config": Glm4vVisionConfig, "text_conf...

[View in documentation](configuration_glm4v.py_docs.md)

### `temporal_patch_size`

Occurrences: 4

Context: ...size used for merging spatial dimensions.         temporal_patch_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_glm4v.py_docs.md)

### `text_config`

Occurrences: 11

Context: ... model_type = "glm4v_text"     base_config_key = "text_config"     keys_to_ignore_at_inference = ["past_key_val...

[View in documentation](configuration_glm4v.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_glm4v.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...   This file was automatically generated from src/transformers/models/glm4v/modular_glm4v.py. #               Do...

[View in documentation](configuration_glm4v.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         ima...

[View in documentation](configuration_glm4v.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_glm4v.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_glm4v.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](configuration_glm4v.py_docs.md)

### `video_end_token_id`

Occurrences: 4

Context: ...token index to encode the start of video.         video_end_token_id (`int`, *optional*, defaults to 151342):         ...

[View in documentation](configuration_glm4v.py_docs.md)

### `video_start_token_id`

Occurrences: 4

Context: ...d token index to encode the end of image.         video_start_token_id (`int`, *optional*, defaults to 151341):         ...

[View in documentation](configuration_glm4v.py_docs.md)

### `video_token_id`

Occurrences: 8

Context: ...used as placeholder for image embeddings.         video_token_id (`int`, *optional*):             Token index used...

[View in documentation](configuration_glm4v.py_docs.md)

### `vision_config`

Occurrences: 11

Context: ...      model_type = "glm4v"     base_config_key = "vision_config"      def __init__(         self,         depth=2...

[View in documentation](configuration_glm4v.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 151552):         ...

[View in documentation](configuration_glm4v.py_docs.md)

