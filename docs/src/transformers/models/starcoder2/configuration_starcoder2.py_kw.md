# Keywords: configuration_starcoder2.py

**File**: `src/transformers/models/starcoder2/configuration_starcoder2.py`
**Keywords extracted**: 62

---

## Keyword Index

### `BigCode`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 BigCode and the HuggingFace Inc. team. All rights reserve...

[View in documentation](configuration_starcoder2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 BigCode and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_starcoder2.py_docs.md)

### `Optional`

Occurrences: 20

Context: ...coder2 model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_starcoder2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_starcoder2.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_starcoder2.py_docs.md)

### `Starcoder2Config`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class Starcoder2Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_starcoder2.py_docs.md)

### `Starcoder2Model`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`Starcoder2Model`]. It is used to instantiate a     Starcoder2 mod...

[View in documentation](configuration_starcoder2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_starcoder2.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...ll default to `None` (no sliding window).         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_starcoder2.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_starcoder2.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...      "layers.*.mlp.c_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_starcoder2.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...sor parallel plan for base model `Starcoder2`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](configuration_starcoder2.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         bos_token_id (`int`, *optional*, defaults to 50256):          ...

[View in documentation](configuration_starcoder2.py_docs.md)

### `c_fc`

Occurrences: 1

Context: ...lf_attn.o_proj": "rowwise",         "layers.*.mlp.c_fc": "colwise",         "layers.*.mlp.c_proj": "roww...

[View in documentation](configuration_starcoder2.py_docs.md)

### `c_proj`

Occurrences: 1

Context: ...ers.*.mlp.c_fc": "colwise",         "layers.*.mlp.c_proj": "rowwise",     }     base_model_pp_plan = {    ...

[View in documentation](configuration_starcoder2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_starcoder2.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_starcoder2.py_docs.md)

### `embedding_dropout`

Occurrences: 4

Context: ...       Residual connection dropout value.         embedding_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_starcoder2.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ... id of the "beginning-of-sequence" token.         eos_token_id (`int`, *optional*, defaults to 50256):          ...

[View in documentation](configuration_starcoder2.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 2

Context: ...t (`str` or `function`, *optional*, defaults to `"gelu_pytorch_tanh"`):             The non-linear activation functio...

[View in documentation](configuration_starcoder2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class Starcoder2Config(PreTrainedConf...

[View in documentation](configuration_starcoder2.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...it is not specified, will default to `8`.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_starcoder2.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...` passed when calling [`Starcoder2Model`]         hidden_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_starcoder2.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_starcoder2.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... allows sequence of up to 4096*32 tokens.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_starcoder2.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](configuration_starcoder2.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_starcoder2.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Starcoder2Model`]         ...

[View in documentation](configuration_starcoder2.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 12288):          ...

[View in documentation](configuration_starcoder2.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         bos_token_id (`int`, *optional*, d...

[View in documentation](configuration_starcoder2.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](configuration_starcoder2.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 2):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_starcoder2.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...fig     ```"""      model_type = "starcoder2"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parall...

[View in documentation](configuration_starcoder2.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class S...

[View in documentation](configuration_starcoder2.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_starcoder2.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "starcoder2"     keys_to_ignore_at_inference = ...

[View in documentation](configuration_starcoder2.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_starcoder2.py_docs.md)

### `norm_epsilon`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         norm_epsilon (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_starcoder2.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_starcoder2.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 30):             ...

[View in documentation](configuration_starcoder2.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...tention layer in the Transformer encoder.         num_key_value_heads (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_starcoder2.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.c_fc": "colwis...

[View in documentation](configuration_starcoder2.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ... "starcoder2"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parallel plan for base mod...

[View in documentation](configuration_starcoder2.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](configuration_starcoder2.py_docs.md)

### `residual_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         residual_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_starcoder2.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_starcoder2.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...   The id of the "end-of-sequence" token.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_starcoder2.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...dropout = embedding_dropout         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_starcoder2.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_starcoder2.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...er2`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](configuration_starcoder2.py_docs.md)

### `sliding_window`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         sliding_window (`int`, *optional*):             Sliding window a...

[View in documentation](configuration_starcoder2.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_starcoder2.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...layers of the model.       ```python     >>> from transformers import Starcoder2Model, Starcoder2Config      >>>...

[View in documentation](configuration_starcoder2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         nor...

[View in documentation](configuration_starcoder2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense. """Starcoder2 model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_starcoder2.py_docs.md)

### `use_bias`

Occurrences: 4

Context: ...s to 0.0):             Embedding dropout.         use_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_starcoder2.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...         Epsilon value for the layer norm         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_starcoder2.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](configuration_starcoder2.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 49152):          ...

[View in documentation](configuration_starcoder2.py_docs.md)

