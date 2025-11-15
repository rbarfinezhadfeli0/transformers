# Keywords: configuration_decision_transformer.py

**File**: `src/transformers/models/decision_transformer/configuration_decision_transformer.py`
**Keywords extracted**: 47

---

## Keyword Index

### `DecisionTransformer`

Occurrences: 2

Context: ...similar configuration to that of the standard     DecisionTransformer architecture. Many of the config options are used...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `DecisionTransformerConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class DecisionTransformerConfig(PreTrainedConfig):     """     This is the config...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `DecisionTransformerModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`DecisionTransformerModel`]. It is used to     instantiate a Decision Trans...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Team and The HuggingFace Inc. team. All rights re...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   "num_hidden_layers": "n_layer",     }      def __init__(         self,         state_dim=17,         act_...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `act_dim`

Occurrences: 4

Context: ...    The state size for the RL environment         act_dim (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `action_tanh`

Occurrences: 4

Context: ...m length of an episode in the environment         action_tanh (`bool`, *optional*, defaults to True):          ...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ... unset, will default to 4 times `n_embd`.         activation_function (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `attn_pdrop`

Occurrences: 4

Context: ...    The dropout ratio for the embeddings.         attn_pdrop (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "max_position_embeddings": "n_positio...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...ttn_weights=True,         use_cache=True,         bos_token_id=50256,         eos_token_id=50256,         scale_...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ision Transformer model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `decision_transformer`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "decision_transformer"     keys_to_ignore_at_inference = ["past_key_val...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `embd_pdrop`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         embd_pdrop (`int`, *optional*, defaults to 0.1):            ...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ...e_cache=True,         bos_token_id=50256,         eos_token_id=50256,         scale_attn_by_inverse_layer_idx=Fa...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...ed in the list `["relu", "silu", "gelu", "tanh", "gelu_new"]`.         resid_pdrop (`float`, *optional*, def...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class DecisionTransformerConfig(PreTr...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...      The size of the output action space         hidden_size (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...to use in the layer normalization layers.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`DecisionTransformerModel`]...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...`"""      model_type = "decision_transformer"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {      ...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `layer_idx`

Occurrences: 1

Context: ...r to additionally scale attention weights by `1 / layer_idx + 1`.         reorder_and_upcast_attn (`bool`, *o...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 4

Context: ...     The dropout ratio for the attention.         layer_norm_epsilon (`float`, *optional*, defaults to 1e-5):         ...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class D...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `max_ep_len`

Occurrences: 4

Context: ...            The size of the hidden layers         max_ep_len (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ..."past_key_values"]     attribute_map = {         "max_position_embeddings": "n_positions",         "num_attention_heads": "...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "decision_transformer"     keys_to_ignore_at_in...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `n_embd`

Occurrences: 1

Context: ...orward layers. If unset, will default to 4 times `n_embd`.         activation_function (`str`, *optional*,...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `n_head`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         n_head (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `n_inner`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         n_inner (`int`, *optional*):             Dimensionality o...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `n_layer`

Occurrences: 5

Context: ...just in case (e.g., 512 or 1024 or 2048).         n_layer (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `n_positions`

Occurrences: 5

Context: ...hen calling [`DecisionTransformerModel`].         n_positions (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...max_position_embeddings": "n_positions",         "num_attention_heads": "n_head",         "num_hidden_layers": "n_layer...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...        "num_attention_heads": "n_head",         "num_hidden_layers": "n_layer",     }      def __init__(         sel...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ..._transformer"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "max_position_emb...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `reorder_and_upcast_attn`

Occurrences: 4

Context: ...attention weights by `1 / layer_idx + 1`.         reorder_and_upcast_attn (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `resid_pdrop`

Occurrences: 4

Context: ...u", "silu", "gelu", "tanh", "gelu_new"]`.         resid_pdrop (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `scale_attn_by_inverse_layer_idx`

Occurrences: 4

Context: ...lues attentions (not used by all models).         scale_attn_by_inverse_layer_idx (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `scale_attn_weights`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         scale_attn_weights (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `state_dim`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         state_dim (`int`, *optional*, defaults to 17):             ...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...cision.      Example:      ```python     >>> from transformers import DecisionTransformerConfig, DecisionTransfo...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         sca...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...eights by dividing by sqrt(hidden_size)..         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_decision_transformer.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...se a tanh activation on action prediction         vocab_size (`int`, *optional*, defaults to 50257):          ...

[View in documentation](configuration_decision_transformer.py_docs.md)

