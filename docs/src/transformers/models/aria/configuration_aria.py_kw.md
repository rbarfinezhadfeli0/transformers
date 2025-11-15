# Keywords: configuration_aria.py

**File**: `src/transformers/models/aria/configuration_aria.py`
**Keywords extracted**: 86

---

## Keyword Index

### `AriaConfig`

Occurrences: 2

Context: ...beddings,             **kwargs,         )   class AriaConfig(PreTrainedConfig):     r"""     This class handle...

[View in documentation](configuration_aria.py_docs.md)

### `AriaTextConfig`

Occurrences: 8

Context: ... ..auto import CONFIG_MAPPING, AutoConfig   class AriaTextConfig(PreTrainedConfig):     r"""     This class handle...

[View in documentation](configuration_aria.py_docs.md)

### `AriaVisionConfig`

Occurrences: 2

Context: ...e information.      Args:         vision_config (`AriaVisionConfig` or `dict`, *optional*):             Configuratio...

[View in documentation](configuration_aria.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...ze_rope_params from ..auto import CONFIG_MAPPING, AutoConfig   class AriaTextConfig(PreTrainedConfig):     r""...

[View in documentation](configuration_aria.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...ation, standardize_rope_params from ..auto import CONFIG_MAPPING, AutoConfig   class AriaTextConfig(PreTrainedConf...

[View in documentation](configuration_aria.py_docs.md)

### `CodeLlama`

Occurrences: 1

Context: ...p to 2048 tokens,             Llama 2 up to 4096, CodeLlama up to 16384.         initializer_range (`float`, ...

[View in documentation](configuration_aria.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...opyright 2024 The Rhymes-AI Teams Authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_aria.py_docs.md)

### `LlamaConfig`

Occurrences: 1

Context: ...ai/Aria) architecture.     This class extends the LlamaConfig to include additional parameters specific to the ...

[View in documentation](configuration_aria.py_docs.md)

### `LlamaModel`

Occurrences: 1

Context: ...he             `inputs_ids` passed when calling [`LlamaModel`]         hidden_size (`int`, *optional*, default...

[View in documentation](configuration_aria.py_docs.md)

### `Optional`

Occurrences: 21

Context: ...limitations under the License. from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_aria.py_docs.md)

### `PreTrainedConfig`

Occurrences: 5

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_aria.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_aria.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...   }     base_config_key = "text_config"      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_aria.py_docs.md)

### `aria_text`

Occurrences: 1

Context: ...ber of shared experts.     """      model_type = "aria_text"     keys_to_ignore_at_inference = ["past_key_val...

[View in documentation](configuration_aria.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_aria.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_aria.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_aria.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...t component.     """      model_type = "aria"     attribute_map = {         "image_token_id": "image_token_index"...

[View in documentation](configuration_aria.py_docs.md)

### `base_config_key`

Occurrences: 1

Context: ...(["hidden_states"], ["hidden_states"]),     }     base_config_key = "text_config"      def __init__(         self, ...

[View in documentation](configuration_aria.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...p.shared_experts.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_aria.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](configuration_aria.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...ults to 2):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 1):             B...

[View in documentation](configuration_aria.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...the License. from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_aria.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...`):             Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers.         h...

[View in documentation](configuration_aria.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_aria.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 2):             E...

[View in documentation](configuration_aria.py_docs.md)

### `extends`

Occurrences: 1

Context: ...e.co/rhymes-ai/Aria) architecture.     This class extends the LlamaConfig to include additional parameters ...

[View in documentation](configuration_aria.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...  Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers.         head_dim (`int`...

[View in documentation](configuration_aria.py_docs.md)

### `handles`

Occurrences: 2

Context: ...Config(PreTrainedConfig):     r"""     This class handles the configuration for the text component of the A...

[View in documentation](configuration_aria.py_docs.md)

### `head_dim`

Occurrences: 5

Context: ...j and gate_proj layers in the MLP layers.         head_dim (`int`, *optional*):             The attention he...

[View in documentation](configuration_aria.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_aria.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...s_ids` passed when calling [`LlamaModel`]         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_aria.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_aria.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ...odel_type = "aria"     attribute_map = {         "image_token_id": "image_token_index",     }     sub_configs = {"...

[View in documentation](configuration_aria.py_docs.md)

### `image_token_index`

Occurrences: 6

Context: ...pping of patch sizes to query dimensions.         image_token_index (`int`, *optional*, defaults to 9):             I...

[View in documentation](configuration_aria.py_docs.md)

### `initializer_range`

Occurrences: 8

Context: ...lama 2 up to 4096, CodeLlama up to 16384.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_aria.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](configuration_aria.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_aria.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`LlamaModel`]         hidde...

[View in documentation](configuration_aria.py_docs.md)

### `intermediate_size`

Occurrences: 6

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_aria.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, d...

[View in documentation](configuration_aria.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](configuration_aria.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_aria.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...xperts.     """      model_type = "aria_text"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = { ...

[View in documentation](configuration_aria.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_aria.py_docs.md)

### `max_value_projector_patch_to_query_dict`

Occurrences: 1

Context: ...ojector_patch_to_query_dict.items()}         self.max_value_projector_patch_to_query_dict = max(self.projector_patch_to_query_dict.values()...

[View in documentation](configuration_aria.py_docs.md)

### `mlp_bias`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         mlp_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_aria.py_docs.md)

### `model_type`

Occurrences: 6

Context: ...       The number of shared experts.     """      model_type = "aria_text"     keys_to_ignore_at_inference = [...

[View in documentation](configuration_aria.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_aria.py_docs.md)

### `modular_aria`

Occurrences: 2

Context: ...cally generated from src/transformers/models/aria/modular_aria.py. #               Do NOT edit this file manuall...

[View in documentation](configuration_aria.py_docs.md)

### `moe_num_experts`

Occurrences: 4

Context: ... will default to hidden_size // num_heads         moe_num_experts (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_aria.py_docs.md)

### `moe_num_shared_experts`

Occurrences: 4

Context: ...f top experts to route to for each token.         moe_num_shared_experts (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_aria.py_docs.md)

### `moe_topk`

Occurrences: 4

Context: ...  The number of experts in the MoE layer.         moe_topk (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_aria.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_aria.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...nsion. If None, it will default to hidden_size // num_heads         moe_num_experts (`int`, *optional*, defau...

[View in documentation](configuration_aria.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...     The size of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_aria.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](configuration_aria.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.shared_experts...

[View in documentation](configuration_aria.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, defaults to 2):             P...

[View in documentation](configuration_aria.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...= "aria_text"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.se...

[View in documentation](configuration_aria.py_docs.md)

### `perf_train_gpu_many`

Occurrences: 1

Context: ...nt](https://huggingface.co/docs/transformers/main/perf_train_gpu_many#tensor-parallelism) to             understand mor...

[View in documentation](configuration_aria.py_docs.md)

### `pretraining_tp`

Occurrences: 4

Context: ...o 2):             End of stream token id.         pretraining_tp (`int`, *optional*, defaults to 1):             E...

[View in documentation](configuration_aria.py_docs.md)

### `projector_patch_to_query_dict`

Occurrences: 9

Context: ...    Configuration for the text component.         projector_patch_to_query_dict (`dict`, *optional*):             Mapping of patc...

[View in documentation](configuration_aria.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](configuration_aria.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_aria.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ..auto import CONFI...

[View in documentation](configuration_aria.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_aria.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...// self.num_attention_heads         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_aria.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_aria.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...es"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](configuration_aria.py_docs.md)

### `shared_experts`

Occurrences: 3

Context: ...lf_attn.o_proj": "rowwise",         "layers.*.mlp.shared_experts.gate_proj": "colwise",         "layers.*.mlp.shar...

[View in documentation](configuration_aria.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ..auto import CONFIG_MAPPING, AutoConfig   c...

[View in documentation](configuration_aria.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ... "image_token_id": "image_token_index",     }     sub_configs = {"text_config": AriaTextConfig, "vision_config"...

[View in documentation](configuration_aria.py_docs.md)

### `text_config`

Occurrences: 13

Context: ... ["hidden_states"]),     }     base_config_key = "text_config"      def __init__(         self,         vocab_s...

[View in documentation](configuration_aria.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...github.com/pytorch/pytorch/issues/76232).         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_aria.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_aria.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_aria.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...to `False`):             Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers...

[View in documentation](configuration_aria.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_aria.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](configuration_aria.py_docs.md)

### `vision_config`

Occurrences: 13

Context: ...Config`] for more information.      Args:         vision_config (`AriaVisionConfig` or `dict`, *optional*):      ...

[View in documentation](configuration_aria.py_docs.md)

### `vision_feature_layer`

Occurrences: 4

Context: ...  Configuration for the vision component.         vision_feature_layer (`int`, *optional*, defaults to -1):             ...

[View in documentation](configuration_aria.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...of Experts (MoE) architecture.      Args:         vocab_size (`int`, *optional*, defaults to 32000):          ...

[View in documentation](configuration_aria.py_docs.md)

