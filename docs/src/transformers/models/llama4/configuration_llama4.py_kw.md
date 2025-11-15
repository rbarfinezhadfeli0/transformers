# Keywords: configuration_llama4.py

**File**: `src/transformers/models/llama4/configuration_llama4.py`
**Keywords extracted**: 115

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The LLAMA4 and HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](configuration_llama4.py_docs.md)

### `Llama4Config`

Occurrences: 4

Context: ...eta)         rope_config_validation(self)   class Llama4Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_llama4.py_docs.md)

### `Llama4Model`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`Llama4Model`]. It is used to instantiate an     Llama4 model ...

[View in documentation](configuration_llama4.py_docs.md)

### `Llama4TextConfig`

Occurrences: 7

Context: ...(self)         super().__init__(**kwargs)   class Llama4TextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_llama4.py_docs.md)

### `Llama4VisionConfig`

Occurrences: 7

Context: ...g   logger = logging.get_logger(__name__)   class Llama4VisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_llama4.py_docs.md)

### `Optional`

Occurrences: 21

Context: ...imitations under the License.  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_llama4.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_util...

[View in documentation](configuration_llama4.py_docs.md)

### `RopeParameters`

Occurrences: 7

Context: ...ype_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_llama4.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...l"     base_config_key = "vision_config"      def __init__(         self,         hidden_size: Optional[int]...

[View in documentation](configuration_llama4.py_docs.md)

### `attention_bias`

Occurrences: 1

Context: ...ttention_heads = num_attention_heads         self.attention_bias = False         # for backward compatibility     ...

[View in documentation](configuration_llama4.py_docs.md)

### `attention_chunk_size`

Occurrences: 4

Context: ...         `no_rope_layer_interval` layers.         attention_chunk_size (`int`, *optional*, defaults to 8192):           ...

[View in documentation](configuration_llama4.py_docs.md)

### `attention_dropout`

Occurrences: 8

Context: ...`int`, *optional*, defaults to 0.0): TODO         attention_dropout (`int`, *optional*, defaults to 0.0): TODO       ...

[View in documentation](configuration_llama4.py_docs.md)

### `attn_scale`

Occurrences: 4

Context: ...int`, *optional*, defaults to 8192): TODO         attn_scale (`int`, *optional*, defaults to 0.1): TODO      E...

[View in documentation](configuration_llama4.py_docs.md)

### `attn_temperature_tuning`

Occurrences: 4

Context: ...        Attention pattern for each layer.         attn_temperature_tuning (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_llama4.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ....config     ```"""      model_type = "llama4"     attribute_map = {         "image_token_id": "image_token_index"...

[View in documentation](configuration_llama4.py_docs.md)

### `base_config_key`

Occurrences: 1

Context: ...     }     model_type = "llama4_vision_model"     base_config_key = "vision_config"      def __init__(         self...

[View in documentation](configuration_llama4.py_docs.md)

### `base_model_ep_plan`

Occurrences: 1

Context: ...     "layers.*.feed_forward": "gather",     }     base_model_ep_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](configuration_llama4.py_docs.md)

### `base_model_tp_plan`

Occurrences: 3

Context: ...ional*):             RoPE Parameters     """      base_model_tp_plan = {         "model.layers.*.self_attn.q_proj": "c...

[View in documentation](configuration_llama4.py_docs.md)

### `boi_token_id`

Occurrences: 1

Context: ...  "image_token_id": "image_token_index",         "boi_token_id": "boi_token_index",         "eoi_token_id": "eoi...

[View in documentation](configuration_llama4.py_docs.md)

### `boi_token_index`

Occurrences: 5

Context: ...al*):             The Llama4 Text config.         boi_token_index (`int`, *optional*, defaults to 200080):         ...

[View in documentation](configuration_llama4.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...             The id of the padding token.         bos_token_id (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_llama4.py_docs.md)

### `chunked_attention`

Occurrences: 1

Context: ...            self.layer_types = [                 "chunked_attention" if no_rope else "full_attention" for no_rope in ...

[View in documentation](configuration_llama4.py_docs.md)

### `colwise_rep`

Occurrences: 2

Context: ...2": "rowwise",         "patch_embedding.linear": "colwise_rep",     }     model_type = "llama4_vision_model"   ...

[View in documentation](configuration_llama4.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...he License.  from typing import Optional  from ...configuration_utils import PreTrainedConfig, layer_type_validation fr...

[View in documentation](configuration_llama4.py_docs.md)

### `default_no_rope_layers`

Occurrences: 2

Context: ...== []:             no_rope_layers = None          default_no_rope_layers = [             int((layer_idx + 1) % no_rope_lay...

[View in documentation](configuration_llama4.py_docs.md)

### `down_proj`

Occurrences: 5

Context: ...se",         "layers.*.feed_forward.shared_expert.down_proj": "local_rowwise",         "layers.*.feed_forward...

[View in documentation](configuration_llama4.py_docs.md)

### `eoi_token_id`

Occurrences: 1

Context: ...      "boi_token_id": "boi_token_index",         "eoi_token_id": "eoi_token_index",     }     sub_configs = {"te...

[View in documentation](configuration_llama4.py_docs.md)

### `eoi_token_index`

Occurrences: 5

Context: ...age token index to wrap the image prompt.         eoi_token_index (`int`, *optional*, defaults to 200081):         ...

[View in documentation](configuration_llama4.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...he id of the beginning of sentence token.         eos_token_id (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_llama4.py_docs.md)

### `ep_router`

Occurrences: 1

Context: ...owwise",         "layers.*.feed_forward.router": "ep_router",     }      def __init__(         self,         ...

[View in documentation](configuration_llama4.py_docs.md)

### `feed_forward`

Occurrences: 17

Context: ...*.self_attn.o_proj": "rowwise",         "layers.*.feed_forward.shared_expert.gate_proj": "local_colwise",       ...

[View in documentation](configuration_llama4.py_docs.md)

### `floor_scale`

Occurrences: 4

Context: ...okens) to maintain stable output results.         floor_scale (`int`, *optional*, defaults to 8192): TODO      ...

[View in documentation](configuration_llama4.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...             "chunked_attention" if no_rope else "full_attention" for no_rope in self.no_rope_layers             ]...

[View in documentation](configuration_llama4.py_docs.md)

### `gate_proj`

Occurrences: 3

Context: ...se",         "layers.*.feed_forward.shared_expert.gate_proj": "local_colwise",         "layers.*.feed_forward...

[View in documentation](configuration_llama4.py_docs.md)

### `gate_up_proj`

Occurrences: 2

Context: ..._rowwise",         "layers.*.feed_forward.experts.gate_up_proj": "local_packed_rowwise",  # row because not line...

[View in documentation](configuration_llama4.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         num_hidde...

[View in documentation](configuration_llama4.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class Llama4VisionConfig(PreTrainedCo...

[View in documentation](configuration_llama4.py_docs.md)

### `grouped_gemm`

Occurrences: 2

Context: ...   "layers.*.feed_forward.experts.gate_up_proj": "grouped_gemm",  # row because not linear         "layers.*.fee...

[View in documentation](configuration_llama4.py_docs.md)

### `head_dim`

Occurrences: 5

Context: ...d, will default to `num_attention_heads`.         head_dim (`int`, *optional*, defaults to 128): TODO       ...

[View in documentation](configuration_llama4.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ... the encoder layers and the pooler layer.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_llama4.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_llama4.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...te layers and global transformer encoder.         image_size (`int`, *optional*, defaults to 448):            ...

[View in documentation](configuration_llama4.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ...el_type = "llama4"     attribute_map = {         "image_token_id": "image_token_index",         "boi_token_id": "b...

[View in documentation](configuration_llama4.py_docs.md)

### `image_token_index`

Occurrences: 5

Context: ...age token index to wrap the image prompt.         image_token_index (`int`, *optional*, defaults to 200092):         ...

[View in documentation](configuration_llama4.py_docs.md)

### `initializer_range`

Occurrences: 8

Context: ...optional*, defaults to `"default"`): TODO         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_llama4.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented             by the `inputs_ids` passed when calling [`Llama4TextModel`].        ...

[View in documentation](configuration_llama4.py_docs.md)

### `interleave_moe_layer_step`

Occurrences: 6

Context: ...     moe_layers (`int`, *optional*): TODO         interleave_moe_layer_step (`int`, *optional*, defaults to 1): TODO         ...

[View in documentation](configuration_llama4.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ...   Number of channels in the input image.         intermediate_size (`int`, *optional*, defaults to 5632):           ...

[View in documentation](configuration_llama4.py_docs.md)

### `intermediate_size_mlp`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         intermediate_size_mlp (`int`, *optional*, defaults to 16384): TODO     ...

[View in documentation](configuration_llama4.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ...oj": "colwise",         "model.layers.*.self_attn.k_proj": "colwise",         "model.layers.*.self_attn.v_...

[View in documentation](configuration_llama4.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 8):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_llama4.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...mple:     """      model_type = "llama4_text"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = { ...

[View in documentation](configuration_llama4.py_docs.md)

### `layer_idx`

Occurrences: 2

Context: ...      default_no_rope_layers = [             int((layer_idx + 1) % no_rope_layer_interval != 0) for layer_idx...

[View in documentation](configuration_llama4.py_docs.md)

### `layer_type_validation`

Occurrences: 2

Context: ...m ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_llama4.py_docs.md)

### `layer_types`

Occurrences: 7

Context: ...l*, defaults to 8192):             <TODO>         layer_types (`list`, *optional*):             Attention patte...

[View in documentation](configuration_llama4.py_docs.md)

### `local_colwise`

Occurrences: 7

Context: ..."layers.*.feed_forward.shared_expert.gate_proj": "local_colwise",         "layers.*.feed_forward.shared_expert.up...

[View in documentation](configuration_llama4.py_docs.md)

### `local_packed_rowwise`

Occurrences: 1

Context: ...   "layers.*.feed_forward.experts.gate_up_proj": "local_packed_rowwise",  # row because not linear         "layers.*.fee...

[View in documentation](configuration_llama4.py_docs.md)

### `local_rowwise`

Occurrences: 3

Context: ..."layers.*.feed_forward.shared_expert.down_proj": "local_rowwise",         "layers.*.feed_forward.experts.gate_up_...

[View in documentation](configuration_llama4.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class L...

[View in documentation](configuration_llama4.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...ion or string) in the encoder and pooler.         max_position_embeddings (`int`, *optional*, defaults to 131072):         ...

[View in documentation](configuration_llama4.py_docs.md)

### `model_type`

Occurrences: 3

Context: ...patch_embedding.linear": "colwise_rep",     }     model_type = "llama4_vision_model"     base_config_key = "vi...

[View in documentation](configuration_llama4.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...t PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_llama4.py_docs.md)

### `moe_layers`

Occurrences: 5

Context: ...(`int`, *optional*, defaults to 16): TODO         moe_layers (`int`, *optional*): TODO         interleave_moe_...

[View in documentation](configuration_llama4.py_docs.md)

### `multi_modal_projector`

Occurrences: 1

Context: ...VisionConfig}     base_model_tp_plan = {         "multi_modal_projector.linear_1": "colwise_rep",     }      def __init__...

[View in documentation](configuration_llama4.py_docs.md)

### `multi_modal_projector_bias`

Occurrences: 4

Context: ...int`, *optional*, defaults to 4096): TODO         multi_modal_projector_bias (`int`, *optional*, defaults to `False`): TODO   ...

[View in documentation](configuration_llama4.py_docs.md)

### `no_rope`

Occurrences: 2

Context: ..._types = [                 "chunked_attention" if no_rope else "full_attention" for no_rope in self.no_rope...

[View in documentation](configuration_llama4.py_docs.md)

### `no_rope_layer_interval`

Occurrences: 4

Context: ...e a `0` indicates that it's a NoPE layer.         no_rope_layer_interval (`int`, *optional*, defaults to 4):             I...

[View in documentation](configuration_llama4.py_docs.md)

### `no_rope_layers`

Occurrences: 9

Context: ...s`.             <TODO>             <TODO>         no_rope_layers (`list[int]`, *optional*):             List with ...

[View in documentation](configuration_llama4.py_docs.md)

### `norm_eps`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_llama4.py_docs.md)

### `num_attention_heads`

Occurrences: 11

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_llama4.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_llama4.py_docs.md)

### `num_experts_per_tok`

Occurrences: 4

Context: ...`int`, *optional*, defaults to 0.0): TODO         num_experts_per_tok (`int`, *optional*, defaults to 1): TODO         ...

[View in documentation](configuration_llama4.py_docs.md)

### `num_hidden_layers`

Occurrences: 11

Context: ..."gelu_new"` `"quick_gelu"` are supported.         num_hidden_layers (`int`, *optional*, defaults to 34):             ...

[View in documentation](configuration_llama4.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...tention layer in the Transformer encoder.         num_key_value_heads (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_llama4.py_docs.md)

### `num_local_experts`

Occurrences: 4

Context: ... (`int`, *optional*, defaults to 1): TODO         num_local_experts (`int`, *optional*, defaults to 16): TODO        ...

[View in documentation](configuration_llama4.py_docs.md)

### `o_proj`

Occurrences: 3

Context: ...oj": "colwise",         "model.layers.*.self_attn.o_proj": "rowwise",         "vision_adapter.mlp.fc1": "c...

[View in documentation](configuration_llama4.py_docs.md)

### `output_router_logits`

Occurrences: 4

Context: ...t`, *optional*, defaults to `True`): TODO         output_router_logits (`int`, *optional*, defaults to `False`): TODO   ...

[View in documentation](configuration_llama4.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...ld return the last key/values attentions.         pad_token_id (`int`, *optional*, defaults to 128004):         ...

[View in documentation](configuration_llama4.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ..."llama4_text"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.se...

[View in documentation](configuration_llama4.py_docs.md)

### `patch_embedding`

Occurrences: 1

Context: ...    "vision_adapter.mlp.fc2": "rowwise",         "patch_embedding.linear": "colwise_rep",     }     model_type = "l...

[View in documentation](configuration_llama4.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...e size (resolution) of each image *tile*.         patch_size (`int`, *optional*, defaults to 14):             ...

[View in documentation](configuration_llama4.py_docs.md)

### `pixel_shuffle_ratio`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         pixel_shuffle_ratio (`int`, *optional*, defaults to 0.5): TODO       ...

[View in documentation](configuration_llama4.py_docs.md)

### `projector_dropout`

Occurrences: 4

Context: ...`, *optional*, defaults to `False`): TODO         projector_dropout (`int`, *optional*, defaults to 0.0): TODO       ...

[View in documentation](configuration_llama4.py_docs.md)

### `projector_input_dim`

Occurrences: 4

Context: ...`int`, *optional*, defaults to 0.5): TODO         projector_input_dim (`int`, *optional*, defaults to 4096): TODO      ...

[View in documentation](configuration_llama4.py_docs.md)

### `projector_output_dim`

Occurrences: 4

Context: ...int`, *optional*, defaults to 4096): TODO         projector_output_dim (`int`, *optional*, defaults to 4096): TODO      ...

[View in documentation](configuration_llama4.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...del_tp_plan = {         "model.layers.*.self_attn.q_proj": "colwise",         "model.layers.*.self_attn.k_...

[View in documentation](configuration_llama4.py_docs.md)

### `quick_gelu`

Occurrences: 1

Context: ...            `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         num_hidden_layers (`int`...

[View in documentation](configuration_llama4.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_llama4.py_docs.md)

### `rope_config_validation`

Occurrences: 3

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_llama4.py_docs.md)

### `rope_parameters`

Occurrences: 10

Context: ...`int`, *optional*, defaults to 0.0): TODO         rope_parameters (`RopeParameters`, *optional*):             RoPE ...

[View in documentation](configuration_llama4.py_docs.md)

### `rope_scaling`

Occurrences: 8

Context: ...ion_feature_select_strategy         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_llama4.py_docs.md)

### `rope_theta`

Occurrences: 9

Context: ... of rotary position embeddings parameters         rope_theta = kwargs.get("rope_theta", 10000.0)         stand...

[View in documentation](configuration_llama4.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 4

Context: ...`, *optional*, defaults to `False`): TODO         router_aux_loss_coef (`int`, *optional*, defaults to 0.001): TODO     ...

[View in documentation](configuration_llama4.py_docs.md)

### `router_jitter_noise`

Occurrences: 4

Context: ...nt`, *optional*, defaults to 0.001): TODO         router_jitter_noise (`int`, *optional*, defaults to 0.0): TODO       ...

[View in documentation](configuration_llama4.py_docs.md)

### `self_attn`

Occurrences: 12

Context: ...   base_model_tp_plan = {         "model.layers.*.self_attn.q_proj": "colwise",         "model.layers.*.self_...

[View in documentation](configuration_llama4.py_docs.md)

### `shared_expert`

Occurrences: 3

Context: ..._proj": "rowwise",         "layers.*.feed_forward.shared_expert.gate_proj": "local_colwise",         "layers.*.fe...

[View in documentation](configuration_llama4.py_docs.md)

### `standardize_rope_params`

Occurrences: 3

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_llama4.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...     "eoi_token_id": "eoi_token_index",     }     sub_configs = {"text_config": Llama4TextConfig, "vision_confi...

[View in documentation](configuration_llama4.py_docs.md)

### `text_config`

Occurrences: 12

Context: ...*):             The Llama4 Vision config.         text_config (`Llama4TextConfig`, *optional*):             The...

[View in documentation](configuration_llama4.py_docs.md)

### `tie_word_embeddings`

Occurrences: 8

Context: ...     The id of the end of sentence token.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_llama4.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...dings should be tied.      ```python     >>> from transformers import Llama4Model, Llama4Config      >>> # Initi...

[View in documentation](configuration_llama4.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         pix...

[View in documentation](configuration_llama4.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_llama4.py_docs.md)

### `up_proj`

Occurrences: 3

Context: ...se",         "layers.*.feed_forward.shared_expert.up_proj": "local_colwise",         "layers.*.feed_forward...

[View in documentation](configuration_llama4.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_llama4.py_docs.md)

### `use_qk_norm`

Occurrences: 4

Context: ... (`int`, *optional*, defaults to 1): TODO         use_qk_norm (`int`, *optional*, defaults to `True`): TODO    ...

[View in documentation](configuration_llama4.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...oj": "colwise",         "model.layers.*.self_attn.v_proj": "colwise",         "model.layers.*.self_attn.o_...

[View in documentation](configuration_llama4.py_docs.md)

### `vision_adapter`

Occurrences: 2

Context: ...l.layers.*.self_attn.o_proj": "rowwise",         "vision_adapter.mlp.fc1": "colwise",         "vision_adapter.mlp....

[View in documentation](configuration_llama4.py_docs.md)

### `vision_config`

Occurrences: 13

Context: ...pe = "llama4_vision_model"     base_config_key = "vision_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_llama4.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 4

Context: ...n used by the layer normalization layers.         vision_feature_select_strategy (`int`, *optional*, defaults to `"default"`): TOD...

[View in documentation](configuration_llama4.py_docs.md)

### `vision_output_dim`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         vision_output_dim (`int`, *optional*, defaults to 7680):           ...

[View in documentation](configuration_llama4.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 202048):         ...

[View in documentation](configuration_llama4.py_docs.md)

