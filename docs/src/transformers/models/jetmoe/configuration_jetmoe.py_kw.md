# Keywords: configuration_jetmoe.py

**File**: `src/transformers/models/jetmoe/configuration_jetmoe.py`
**Keywords extracted**: 51

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 JetMoe AI and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_jetmoe.py_docs.md)

### `JetMoe`

Occurrences: 8

Context: ...# coding=utf-8 # Copyright 2024 JetMoe AI and the HuggingFace Inc. team. All rights rese...

[View in documentation](configuration_jetmoe.py_docs.md)

### `JetMoeConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class JetMoeConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_jetmoe.py_docs.md)

### `JetMoeModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`JetMoeModel`]. It is used to instantiate a     JetMoe model a...

[View in documentation](configuration_jetmoe.py_docs.md)

### `Optional`

Occurrences: 21

Context: ...JetMoe model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_jetmoe.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_jetmoe.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_jetmoe.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ts_per_tok > num_local_experts:             raise ValueError("`num_experts_per_tok` must be less than or equal...

[View in documentation](configuration_jetmoe.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ribute_map = {"head_dim": "kv_channels"}      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_jetmoe.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...equence of             up to 4096 tokens.         activation_function (`string`, *optional*, defaults to `"silu"`):    ...

[View in documentation](configuration_jetmoe.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_jetmoe.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {"head_dim": "kv_channels"}      def __init__( ...

[View in documentation](configuration_jetmoe.py_docs.md)

### `aux_loss_coef`

Occurrences: 4

Context: ...w the model to output the auxiliary loss.         aux_loss_coef (`float`, *optional*, defaults to 0.01):         ...

[View in documentation](configuration_jetmoe.py_docs.md)

### `bos_token_id`

Occurrences: 6

Context: ...    relevant if `config.is_decoder=True`.         bos_token_id (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_jetmoe.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_jetmoe.py_docs.md)

### `eos_token_id`

Occurrences: 6

Context: ... id of the "beginning-of-sequence" token.         eos_token_id (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_jetmoe.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class JetMoeConfig(PreTrainedConfig):...

[View in documentation](configuration_jetmoe.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ...rence = ["past_key_values"]     attribute_map = {"head_dim": "kv_channels"}      def __init__(         self,...

[View in documentation](configuration_jetmoe.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ..._ids` passed when calling [`JetMoeModel`]         hidden_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_jetmoe.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         initializer_range (`float`, *optional*, defaults to 0.01):         ...

[View in documentation](configuration_jetmoe.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`JetMoeModel`]         hidd...

[View in documentation](configuration_jetmoe.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...f channels for the key and value tensors.         intermediate_size (`int`, *optional*, defaults to 5632):           ...

[View in documentation](configuration_jetmoe.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         bos_token_id (`int`, *optional*, d...

[View in documentation](configuration_jetmoe.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ....config     ```"""      model_type = "jetmoe"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {"head_...

[View in documentation](configuration_jetmoe.py_docs.md)

### `kv_channels`

Occurrences: 5

Context: ...key and value in the Transformer encoder.         kv_channels (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_jetmoe.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class J...

[View in documentation](configuration_jetmoe.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...    Dimension of the MLP representations.         max_position_embeddings (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_jetmoe.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "jetmoe"     keys_to_ignore_at_inference = ["pa...

[View in documentation](configuration_jetmoe.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_jetmoe.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...um_hidden_layers = num_hidden_layers         self.num_attention_heads = num_key_value_heads * num_experts_per_tok      ...

[View in documentation](configuration_jetmoe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 7

Context: ...the number of experts in the MoE and MoA.         num_experts_per_tok (`int, *optional*, defaults to 2):             Th...

[View in documentation](configuration_jetmoe.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... Dimension of the hidden representations.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_jetmoe.py_docs.md)

### `num_key_value_heads`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         num_key_value_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_jetmoe.py_docs.md)

### `num_local_experts`

Occurrences: 6

Context: ... the activation function for MLP experts.         num_local_experts (`int`, *optional*, defaults to 8):             D...

[View in documentation](configuration_jetmoe.py_docs.md)

### `output_router_logits`

Occurrences: 4

Context: ...s to route per-token and for MoE and MoA.         output_router_logits (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_jetmoe.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...pe = "jetmoe"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {"head_dim": "kv_channels"}...

[View in documentation](configuration_jetmoe.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_jetmoe.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_jetmoe.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...nd output word embeddings should be tied.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_jetmoe.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...rms_norm_eps = rms_norm_eps         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_jetmoe.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_jetmoe.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_jetmoe.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...   The id of the "end-of-sequence" token.         tie_word_embeddings (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_jetmoe.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ention probabilities.      ```python     >>> from transformers import JetMoeModel, JetMoeConfig      >>> # Initi...

[View in documentation](configuration_jetmoe.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.01):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         att...

[View in documentation](configuration_jetmoe.py_docs.md)

### `typing`

Occurrences: 1

Context: ...e License. """JetMoe model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_jetmoe.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...  The coefficient for the auxiliary loss.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_jetmoe.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 32000):          ...

[View in documentation](configuration_jetmoe.py_docs.md)

