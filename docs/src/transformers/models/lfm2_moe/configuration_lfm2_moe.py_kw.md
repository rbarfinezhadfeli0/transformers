# Keywords: configuration_lfm2_moe.py

**File**: `src/transformers/models/lfm2_moe/configuration_lfm2_moe.py`
**Keywords extracted**: 48

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `Lfm2MoeConfig`

Occurrences: 4

Context: ...onfig_validation, standardize_rope_params   class Lfm2MoeConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `Lfm2MoeModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`Lfm2MoeModel`]. It is used to instantiate a LFM2 Moe     model...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...limitations under the License. from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `RopeParameters`

Occurrences: 3

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...gnore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_size: int = 65536,  ...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...ults to 0):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 1):             B...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...the License. from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `conv_bias`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         conv_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 2):             E...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...ts_ids` passed when calling [`Lfm2Model`]         hidden_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Lfm2Model`]         hidden...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 7168):           ...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         norm_eps (`float`, *optional*, def...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 8):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...onfig     ```"""      model_type = "lfm2_moe"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `layer_types`

Occurrences: 4

Context: ...ther to normalize the topk probabilities.         layer_types (`Optional`, *optional*):             Type of eac...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...ers(embed->dense->dense->...->dense->moe->moe...->lm_head).         num_experts_per_tok (`int`, *optional*,...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...ase you want to use RoPE             with longer `max_position_embeddings`.         max_position_embeddings (`int`, *option...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "lfm2_moe"     keys_to_ignore_at_inference = ["...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `moe_intermediate_size`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         moe_intermediate_size (`int`, *optional*, defaults to 1792):           ...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `norm_eps`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `norm_topk_prob`

Occurrences: 4

Context: ... factor for routed experts in MoE models.         norm_topk_prob (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...lon used by the rms normalization layers.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `num_dense_layers`

Occurrences: 4

Context: ...          L_cache dim in the conv layers.         num_dense_layers (`int`, *optional*, defaults to 2):             N...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `num_experts`

Occurrences: 4

Context: ...:             Number of selected experts.         num_experts (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 4

Context: ...dense->...->dense->moe->moe...->lm_head).         num_experts_per_tok (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...  Intermediate size of the routed expert.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...hidden layers in the Transformer decoder.         pad_token_id (`int`, *optional*, defaults to 0):             P...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ... = "lfm2_moe"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params   class Lfm2MoeConfig(Pr...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ..._layers = num_hidden_layers         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `routed_scaling_factor`

Occurrences: 4

Context: ...e the expert bias on the routing weights.         routed_scaling_factor (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params   class Lfm2MoeConfig(PreTrainedConfig):     r"""...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `tie_embedding`

Occurrences: 1

Context: ...(self)          tie_word_embeddings = kwargs.get("tie_embedding", tie_word_embeddings)  # to fit original config ...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `tie_word_embeddings`

Occurrences: 6

Context: ...o 2):             End of stream token id.         tie_word_embeddings (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... Type of each layers.      ```python     >>> from transformers import Lfm2MoeModel, Lfm2MoeConfig      >>> # Ini...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ... that this model might ever be used with.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `use_expert_bias`

Occurrences: 4

Context: ...2):             Number of routed experts.         use_expert_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_lfm2_moe.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 65536):          ...

[View in documentation](configuration_lfm2_moe.py_docs.md)

