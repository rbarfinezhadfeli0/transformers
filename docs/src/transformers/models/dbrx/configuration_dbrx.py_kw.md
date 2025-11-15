# Keywords: configuration_dbrx.py

**File**: `src/transformers/models/dbrx/configuration_dbrx.py`
**Keywords extracted**: 62

---

## Keyword Index

### `DbrxAttention`

Occurrences: 1

Context: ..."""Configuration class for Dbrx Attention.      [`DbrxAttention`] class. It is used to instantiate attention laye...

[View in documentation](configuration_dbrx.py_docs.md)

### `DbrxAttentionConfig`

Occurrences: 5

Context: ...g   logger = logging.get_logger(__name__)   class DbrxAttentionConfig(PreTrainedConfig):     """Configuration class for...

[View in documentation](configuration_dbrx.py_docs.md)

### `DbrxConfig`

Occurrences: 4

Context: ...se ValueError(f"Found unknown {kwargs=}")   class DbrxConfig(PreTrainedConfig):     r"""      This is the conf...

[View in documentation](configuration_dbrx.py_docs.md)

### `DbrxFFNConfig`

Occurrences: 5

Context: ..._qkv         self.kv_n_heads = kv_n_heads   class DbrxFFNConfig(PreTrainedConfig):     """Configuration class for...

[View in documentation](configuration_dbrx.py_docs.md)

### `DbrxModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`DbrxModel`]. It is used to instantiate a Dbrx model accordi...

[View in documentation](configuration_dbrx.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...Copyright 2024 Databricks Mosaic Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_dbrx.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ...Any, Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_dbrx.py_docs.md)

### `RopeParameters`

Occurrences: 3

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_dbrx.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...k)         if len(kwargs) != 0:             raise ValueError(f"Found unknown {kwargs=}")   class DbrxConfig(Pr...

[View in documentation](configuration_dbrx.py_docs.md)

### `__init__`

Occurrences: 6

Context: ..."""      base_config_key = "attn_config"      def __init__(         self,         attn_pdrop: float = 0.0,  ...

[View in documentation](configuration_dbrx.py_docs.md)

### `attn_config`

Occurrences: 12

Context: ...mber of kv heads.     """      base_config_key = "attn_config"      def __init__(         self,         attn_pd...

[View in documentation](configuration_dbrx.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ..._expert_weights          for k in ["model_type", "attn_implementation", "transformers_version", "_commit_hash", "torch_...

[View in documentation](configuration_dbrx.py_docs.md)

### `attn_pdrop`

Occurrences: 4

Context: ...Config`] for more information.      Args:         attn_pdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_dbrx.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...AttentionConfig, "ffn_config": DbrxFFNConfig}     attribute_map = {         "num_attention_heads": "n_heads",    ...

[View in documentation](configuration_dbrx.py_docs.md)

### `base_config_key`

Occurrences: 2

Context: ... user to specify number of kv heads.     """      base_config_key = "attn_config"      def __init__(         self, ...

[View in documentation](configuration_dbrx.py_docs.md)

### `clip_qkv`

Occurrences: 4

Context: ...out probability for the attention layers.         clip_qkv (`float`, *optional*):             If set, clip t...

[View in documentation](configuration_dbrx.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ion"""  from typing import Any, Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_dbrx.py_docs.md)

### `d_model`

Occurrences: 6

Context: ...onfig`] for more information.       Args:         d_model (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_dbrx.py_docs.md)

### `emb_pdrop`

Occurrences: 4

Context: ...on output before combining with residual.         emb_pdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_dbrx.py_docs.md)

### `ffn_act_fn`

Occurrences: 6

Context: ...Config`] for more information.      Args:         ffn_act_fn (`dict`, *optional*, defaults to `None`): A dict ...

[View in documentation](configuration_dbrx.py_docs.md)

### `ffn_config`

Occurrences: 11

Context: ...e expert weights.     """      base_config_key = "ffn_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_dbrx.py_docs.md)

### `ffn_hidden_size`

Occurrences: 4

Context: ...f `None`, then set to `{"name": "silu"}`.         ffn_hidden_size (`int`, *optional*, defaults to 3584): The hidden...

[View in documentation](configuration_dbrx.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class DbrxAttentionConfig(PreTrainedC...

[View in documentation](configuration_dbrx.py_docs.md)

### `grouped_query_attention`

Occurrences: 1

Context: ...int`, *optional*, defaults to 1):             For grouped_query_attention only, allow user to specify number of kv heads.  ...

[View in documentation](configuration_dbrx.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ..._config"      def __init__(         self,         hidden_size=6144,         ffn_act_fn: Optional[dict] = None, ...

[View in documentation](configuration_dbrx.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...lues attentions (not used by all models).         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_dbrx.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`DbrxModel`].         resid...

[View in documentation](configuration_dbrx.py_docs.md)

### `kv_n_heads`

Occurrences: 5

Context: ...ues in the attention layer to this value.         kv_n_heads (`int`, *optional*, defaults to 1):             F...

[View in documentation](configuration_dbrx.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class D...

[View in documentation](configuration_dbrx.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...        "num_hidden_layers": "n_layers",         "max_position_embeddings": "max_seq_len",     }      def __init__(        ...

[View in documentation](configuration_dbrx.py_docs.md)

### `max_seq_len`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         max_seq_len (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_dbrx.py_docs.md)

### `model_type`

Occurrences: 2

Context: ... moe_normalize_expert_weights          for k in ["model_type", "attn_implementation", "transformers_version", ...

[View in documentation](configuration_dbrx.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_dbrx.py_docs.md)

### `moe_jitter_eps`

Occurrences: 4

Context: ...s to use in the mixture of experts layer.         moe_jitter_eps (`float`, *optional*, defaults to `None`): If not...

[View in documentation](configuration_dbrx.py_docs.md)

### `moe_loss_weight`

Occurrences: 4

Context: ...epsilon for the mixture of experts layer.         moe_loss_weight (`float`, *optional*, defaults to 0.01): The loss...

[View in documentation](configuration_dbrx.py_docs.md)

### `moe_normalize_expert_weights`

Occurrences: 4

Context: ... weight for the mixture of experts layer.         moe_normalize_expert_weights (`float`, *optional*, defaults to 1.0): The norma...

[View in documentation](configuration_dbrx.py_docs.md)

### `moe_num_experts`

Occurrences: 4

Context: ...e hidden size of the feedforward network.         moe_num_experts (`int`, *optional*, defaults to 4): The number of...

[View in documentation](configuration_dbrx.py_docs.md)

### `moe_top_k`

Occurrences: 4

Context: ... experts in the mixture of experts layer.         moe_top_k (`int`, *optional*, defaults to 1): The number of...

[View in documentation](configuration_dbrx.py_docs.md)

### `n_heads`

Occurrences: 6

Context: ...lity of the embeddings and hidden states.         n_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_dbrx.py_docs.md)

### `n_layers`

Occurrences: 6

Context: ...tention layer in the Transformer encoder.         n_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_dbrx.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...g": DbrxFFNConfig}     attribute_map = {         "num_attention_heads": "n_heads",         "hidden_size": "d_model",   ...

[View in documentation](configuration_dbrx.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...eads",         "hidden_size": "d_model",         "num_hidden_layers": "n_layers",         "max_position_embeddings": ...

[View in documentation](configuration_dbrx.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...router_logits = output_router_logits         self.num_key_value_heads = self.attn_config.kv_n_heads         tie_word_em...

[View in documentation](configuration_dbrx.py_docs.md)

### `output_router_logits`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         output_router_logits (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_dbrx.py_docs.md)

### `resid_pdrop`

Occurrences: 4

Context: ...s_ids` passed when calling [`DbrxModel`].         resid_pdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_dbrx.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_dbrx.py_docs.md)

### `rope_parameters`

Occurrences: 4

Context: ...ut_router_logits: Optional[bool] = False,         rope_parameters: Optional[RopeParameters | dict[str, RopeParamete...

[View in documentation](configuration_dbrx.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...pported for DBRX models.")          # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_dbrx.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ... parameters         standardize_rope_params(self, rope_theta=10000.0)         rope_config_validation(self)    ...

[View in documentation](configuration_dbrx.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_dbrx.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...nfig     ```     """      model_type = "dbrx"     sub_configs = {"attn_config": DbrxAttentionConfig, "ffn_confi...

[View in documentation](configuration_dbrx.py_docs.md)

### `tie_word_embeddings`

Occurrences: 6

Context: ...value_heads = self.attn_config.kv_n_heads         tie_word_embeddings = kwargs.pop("tie_word_embeddings", False)       ...

[View in documentation](configuration_dbrx.py_docs.md)

### `torch_dtype`

Occurrences: 1

Context: ...tation", "transformers_version", "_commit_hash", "torch_dtype", "dtype"]:             if k in kwargs:          ...

[View in documentation](configuration_dbrx.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...etails.       Example:     ```python     >>> from transformers import DbrxConfig, DbrxModel      >>> # Initializ...

[View in documentation](configuration_dbrx.py_docs.md)

### `transformers_version`

Occurrences: 1

Context: ...  for k in ["model_type", "attn_implementation", "transformers_version", "_commit_hash", "torch_dtype", "dtype"]:       ...

[View in documentation](configuration_dbrx.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         out...

[View in documentation](configuration_dbrx.py_docs.md)

### `typing`

Occurrences: 1

Context: ...the License. """DBRX model configuration"""  from typing import Any, Optional  from ...configuration_utils...

[View in documentation](configuration_dbrx.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...used to configure the model's FFN module.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_dbrx.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...The maximum sequence length of the model.         vocab_size (`int`, *optional*, defaults to 32000):          ...

[View in documentation](configuration_dbrx.py_docs.md)

