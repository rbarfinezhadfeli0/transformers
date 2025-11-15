# Keywords: configuration_gpt_neox.py

**File**: `src/transformers/models/gpt_neox/configuration_gpt_neox.py`
**Keywords extracted**: 60

---

## Keyword Index

### `GPTNeoXConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class GPTNeoXConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... coding=utf-8 # Copyright 2022 EleutherAI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `Optional`

Occurrences: 21

Context: ...PTNeoX model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... self.num_attention_heads != 0:             raise ValueError(                 "The hidden size is not divisibl...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...mensions to allocate to rotary embeddings         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._states"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "final_layer_norm"...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...layers.*.mlp.dense_4h_to_h": "rowwise",     }     base_model_pp_plan = {         "embed_in": (["input_ids"], ["inputs_...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.attention.query_key_value":...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...        use_cache: Optional[bool] = True,         bos_token_id: Optional[int] = 0,         eos_token_id: Optiona...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `classifier_dropout`

Occurrences: 4

Context: ...) the post-mlp             hidden states.         classifier_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `emb_dropout`

Occurrences: 1

Context: ...in": (["input_ids"], ["inputs_embeds"]),         "emb_dropout": (["inputs_embeds"], ["hidden_states"]),        ...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `embed_in`

Occurrences: 1

Context: ...wwise",     }     base_model_pp_plan = {         "embed_in": (["input_ids"], ["inputs_embeds"]),         "em...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...         bos_token_id: Optional[int] = 0,         eos_token_id: Optional[int] = 2,         tie_word_embeddings: ...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `final_layer_norm`

Occurrences: 1

Context: ..., "attention_mask"], ["hidden_states"]),         "final_layer_norm": (["hidden_states"], ["hidden_states"]),     }  ...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         rotary_pct (`float`, *op...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class GPTNeoXConfig(PreTrainedConfig)...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `gpt_neox`

Occurrences: 1

Context: ...g  # doctest: +SKIP     ```"""      model_type = "gpt_neox"     keys_to_ignore_at_inference = ["past_key_val...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `hidden_dropout`

Occurrences: 4

Context: ...ratio probability of the attention score.         hidden_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...ds` passed when calling [`GPTNeoXModel`].         hidden_size (`int`, *optional*, defaults to 6144):           ...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `hidden_states`

Occurrences: 5

Context: ..."]),         "emb_dropout": (["inputs_embeds"], ["hidden_states"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         initializer_range (`float`, *optional*, defaults to 1e-5):         ...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...    base_model_pp_plan = {         "embed_in": (["input_ids"], ["inputs_embeds"]),         "emb_dropout": (["...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...pp_plan = {         "embed_in": (["input_ids"], ["inputs_embeds"]),         "emb_dropout": (["inputs_embeds"], ["...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`GPTNeoXModel`].         hi...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 24576):          ...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         use_parallel_residual (`bool`, *op...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...+SKIP     ```"""      model_type = "gpt_neox"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = { ...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class G...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...  The dropout ratio for the hidden layer.         max_position_embeddings (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... = model.config  # doctest: +SKIP     ```"""      model_type = "gpt_neox"     keys_to_ignore_at_inference = ["...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 44):             ...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `partial_rotary_factor`

Occurrences: 1

Context: ...        self.rotary_pct = rotary_pct         self.partial_rotary_factor = rotary_pct         self.attention_dropout = att...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ... = "gpt_neox"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.at...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `query_key_value`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.attention.query_key_value": "colwise",         "layers.*.attention.dense": ...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `rope_parameters`

Occurrences: 8

Context: ...      speedup at large scales (e.g. 20B).         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `rope_scaling`

Occurrences: 8

Context: ...ual = use_parallel_residual         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `rope_theta`

Occurrences: 4

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `rotary_emb_base`

Occurrences: 1

Context: ...dings parameters         rope_theta = kwargs.get("rotary_emb_base", 10000.0)         standardize_rope_params(self, ...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `rotary_pct`

Occurrences: 5

Context: ... `"selu"` and `"gelu_new"` are supported.         rotary_pct (`float`, *optional*, defaults to 0.25):         ...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `tie_word_embeddings`

Occurrences: 3

Context: ...         eos_token_id: Optional[int] = 2,         tie_word_embeddings: Optional[bool] = False,         use_parallel_res...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...on.          Example:      ```python     >>> from transformers import GPTNeoXConfig, GPTNeoXModel      >>> # Ini...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 1e-5):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `typing`

Occurrences: 1

Context: ... License. """GPTNeoX model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...n used by the layer normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `use_parallel_residual`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         use_parallel_residual (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_gpt_neox.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 50432):          ...

[View in documentation](configuration_gpt_neox.py_docs.md)

