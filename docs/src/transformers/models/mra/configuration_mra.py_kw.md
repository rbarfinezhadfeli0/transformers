# Keywords: configuration_mra.py

**File**: `src/transformers/models/mra/configuration_mra.py`
**Keywords extracted**: 35

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_mra.py_docs.md)

### `MraConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class MraConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_mra.py_docs.md)

### `MraModel`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`MraModel`]. It is used to instantiate an MRA     model acc...

[View in documentation](configuration_mra.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_mra.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...onfig     ```"""      model_type = "mra"      def __init__(         self,         vocab_size=50265,         ...

[View in documentation](configuration_mra.py_docs.md)

### `approx_mode`

Occurrences: 4

Context: ...the budget for the high resolution scale.         approx_mode (`str`, *optional*, defaults to `"full"`):       ...

[View in documentation](configuration_mra.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_mra.py_docs.md)

### `block_per_row`

Occurrences: 4

Context: ...n used by the layer normalization layers.         block_per_row (`int`, *optional*, defaults to 4):             U...

[View in documentation](configuration_mra.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...gonal_n_blocks=0,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         **kwargs,     ...

[View in documentation](configuration_mra.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...e License. """MRA model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_mra.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         **kwargs,     ):         super().__ini...

[View in documentation](configuration_mra.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_mra.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class MraConfig(PreTrainedConfig):   ...

[View in documentation](configuration_mra.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_mra.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_mra.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...ts_ids` passed when calling [`MraModel`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_mra.py_docs.md)

### `initial_prior_diagonal_n_blocks`

Occurrences: 4

Context: ...blocks for which high resolution is used.         initial_prior_diagonal_n_blocks (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_mra.py_docs.md)

### `initial_prior_first_n_blocks`

Occurrences: 4

Context: ...n and `"sparse"` for only low resolution.         initial_prior_first_n_blocks (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_mra.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...pe_ids` passed when calling [`MraModel`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_mra.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`MraModel`].         hidden...

[View in documentation](configuration_mra.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_mra.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-5):         ...

[View in documentation](configuration_mra.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class M...

[View in documentation](configuration_mra.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_mra.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "mra"      def __init__(         self,         ...

[View in documentation](configuration_mra.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_mra.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_mra.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...       initial_prior_diagonal_n_blocks=0,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2...

[View in documentation](configuration_mra.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 1):             The vocabulary size of the `token_type_ids` passed when calling [`MraModel`].         initia...

[View in documentation](configuration_mra.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...s used.      Example:      ```python     >>> from transformers import MraConfig, MraModel      >>> # Initializin...

[View in documentation](configuration_mra.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_mra.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_mra.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 50265):          ...

[View in documentation](configuration_mra.py_docs.md)

