# Keywords: configuration_cohere2.py

**File**: `src/transformers/models/cohere2/configuration_cohere2.py`
**Keywords extracted**: 66

---

## Keyword Index

### `Cohere2Config`

Occurrences: 4

Context: ...onfig_validation, standardize_rope_params   class Cohere2Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_cohere2.py_docs.md)

### `Cohere2Model`

Occurrences: 2

Context: ....      ```python     >>> from transformers import Cohere2Model, Cohere2Config      >>> # Initializing a Cohere N...

[View in documentation](configuration_cohere2.py_docs.md)

### `CohereModel`

Occurrences: 2

Context: ...iguration class to store the configuration of a [`CohereModel`]. It is used to instantiate an Cohere     model ...

[View in documentation](configuration_cohere2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2024 Cohere Inc. HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](configuration_cohere2.py_docs.md)

### `Optional`

Occurrences: 22

Context: ...limitations under the License. from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_cohere2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_util...

[View in documentation](configuration_cohere2.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...ype_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_cohere2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_cohere2.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, defaults to `False`, *optional*, default...

[View in documentation](configuration_cohere2.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_cohere2.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_cohere2.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_cohere2.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](configuration_cohere2.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...ults to 0):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 5):             B...

[View in documentation](configuration_cohere2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...the License. from typing import Optional  from ...configuration_utils import PreTrainedConfig, layer_type_validation fr...

[View in documentation](configuration_cohere2.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ....*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {    ...

[View in documentation](configuration_cohere2.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_cohere2.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 255001):         ...

[View in documentation](configuration_cohere2.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...ool((i + 1) % self._sliding_window_pattern) else "full_attention"                 for i in range(self.num_hidden_l...

[View in documentation](configuration_cohere2.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...lf_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "col...

[View in documentation](configuration_cohere2.py_docs.md)

### `head_dim`

Occurrences: 2

Context: ...ling or rope_parameters         # Need to specify head_dim in the config so it can be used in the attention ...

[View in documentation](configuration_cohere2.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_cohere2.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ..._ids` passed when calling [`CohereModel`]         hidden_size (`int`, *optional*, defaults to 8192):           ...

[View in documentation](configuration_cohere2.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_cohere2.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_cohere2.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](configuration_cohere2.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_cohere2.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`CohereModel`]         hidd...

[View in documentation](configuration_cohere2.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 22528):          ...

[View in documentation](configuration_cohere2.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, d...

[View in documentation](configuration_cohere2.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](configuration_cohere2.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_cohere2.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...P     ```     """      model_type = "cohere2"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = { ...

[View in documentation](configuration_cohere2.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_cohere2.py_docs.md)

### `layer_type_validation`

Occurrences: 2

Context: ...m ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_cohere2.py_docs.md)

### `layer_types`

Occurrences: 7

Context: ... of the sliding window attention context.         layer_types (`list`, *optional*):             Attention patte...

[View in documentation](configuration_cohere2.py_docs.md)

### `logit_scale`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         logit_scale (`float`, *optional*, defaults to 0.0625):       ...

[View in documentation](configuration_cohere2.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 8192):           ...

[View in documentation](configuration_cohere2.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...odel.config # doctest: +SKIP     ```     """      model_type = "cohere2"     keys_to_ignore_at_inference = ["p...

[View in documentation](configuration_cohere2.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...t PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_cohere2.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_cohere2.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...The scaling factor for the output logits.         num_hidden_layers (`int`, *optional*, defaults to 40):             ...

[View in documentation](configuration_cohere2.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](configuration_cohere2.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "c...

[View in documentation](configuration_cohere2.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, defaults to 0):             P...

[View in documentation](configuration_cohere2.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...e = "cohere2"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.se...

[View in documentation](configuration_cohere2.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](configuration_cohere2.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params   class Cohere2Config(Pr...

[View in documentation](configuration_cohere2.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_cohere2.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...f.layer_types = layer_types         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_cohere2.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_cohere2.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...es"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](configuration_cohere2.py_docs.md)

### `sliding_attention`

Occurrences: 1

Context: ...            self.layer_types = [                 "sliding_attention" if bool((i + 1) % self._sliding_window_pattern) ...

[View in documentation](configuration_cohere2.py_docs.md)

### `sliding_window`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         sliding_window (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_cohere2.py_docs.md)

### `sliding_window_pattern`

Occurrences: 2

Context: ...       self._sliding_window_pattern = kwargs.get("sliding_window_pattern", 4)          if self.layer_types is None:       ...

[View in documentation](configuration_cohere2.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params   class Cohere2Config(PreTrainedConfig):     r"""...

[View in documentation](configuration_cohere2.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...001):             End of stream token id.         tie_word_embeddings (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_cohere2.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...   This file was automatically generated from src/transformers/models/cohere2/modular_cohere2.py. #             ...

[View in documentation](configuration_cohere2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_cohere2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_cohere2.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ....mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "r...

[View in documentation](configuration_cohere2.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ... epsilon used by the layer normalization.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_cohere2.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](configuration_cohere2.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...AI/c4ai-command-r-v01) model.       Args:         vocab_size (`int`, *optional*, defaults to 256000):         ...

[View in documentation](configuration_cohere2.py_docs.md)

