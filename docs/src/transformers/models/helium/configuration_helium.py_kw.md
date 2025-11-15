# Keywords: configuration_helium.py

**File**: `src/transformers/models/helium/configuration_helium.py`
**Keywords extracted**: 60

---

## Keyword Index

### `HeliumConfig`

Occurrences: 4

Context: ...onfig_validation, standardize_rope_params   class HeliumConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_helium.py_docs.md)

### `HeliumModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`HeliumModel`]. It is used to instantiate an Helium     model ...

[View in documentation](configuration_helium.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The Kyutai and HuggingFace Inc. teams. All rights reserved. # # # Licensed u...

[View in documentation](configuration_helium.py_docs.md)

### `Optional`

Occurrences: 21

Context: ...imitations under the License.  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_helium.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_helium.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_helium.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_helium.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...            Beginning of stream token id.         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_helium.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...s overwritten by the `hidden_activation`.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_helium.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_helium.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_helium.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](configuration_helium.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...o 2):             End of stream token id.         bos_token_id (`int`, *optional*, defaults to 1):             B...

[View in documentation](configuration_helium.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...he License.  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_helium.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...`):             Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers.      ```p...

[View in documentation](configuration_helium.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_helium.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...ults to 3):             Padding token id.         eos_token_id (`int` | `list`, *optional*, defaults to 2):     ...

[View in documentation](configuration_helium.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...  Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers.      ```python     >>> ...

[View in documentation](configuration_helium.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         head_dim (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_helium.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...            The attention head dimension.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_helium.py_docs.md)

### `hidden_activation`

Occurrences: 1

Context: ...cy activation function. It is overwritten by the `hidden_activation`.         attention_dropout (`float`, *optional*,...

[View in documentation](configuration_helium.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ..._ids` passed when calling [`HeliumModel`]         hidden_size (`int`, *optional*, defaults to 2560):           ...

[View in documentation](configuration_helium.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_helium.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_helium.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](configuration_helium.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_helium.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`HeliumModel`]         hidd...

[View in documentation](configuration_helium.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 7040):           ...

[View in documentation](configuration_helium.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *opti...

[View in documentation](configuration_helium.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](configuration_helium.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...efaults to 20):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_helium.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ....config     ```"""      model_type = "helium"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = { ...

[View in documentation](configuration_helium.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_helium.py_docs.md)

### `mlp_bias`

Occurrences: 4

Context: ... projection layers during self-attention.         mlp_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_helium.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "helium"     keys_to_ignore_at_inference = ["pa...

[View in documentation](configuration_helium.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_helium.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 20):             ...

[View in documentation](configuration_helium.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_helium.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*, defaults to 20):             ...

[View in documentation](configuration_helium.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "c...

[View in documentation](configuration_helium.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         pad_token_id (`int`, *optional*, defaults to 3):             P...

[View in documentation](configuration_helium.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...pe = "helium"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.se...

[View in documentation](configuration_helium.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](configuration_helium.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-08):        ...

[View in documentation](configuration_helium.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params   class HeliumConfig(Pre...

[View in documentation](configuration_helium.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_helium.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...   self.mlp_bias = mlp_bias         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_helium.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_helium.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...es"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](configuration_helium.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params   class HeliumConfig(PreTrainedConfig):     r""" ...

[View in documentation](configuration_helium.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_helium.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...rs in the MLP layers.      ```python     >>> from transformers import HeliumModel, HeliumConfig     >>> # Initia...

[View in documentation](configuration_helium.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_helium.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_helium.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...to `False`):             Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers...

[View in documentation](configuration_helium.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_helium.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](configuration_helium.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 48000):          ...

[View in documentation](configuration_helium.py_docs.md)

