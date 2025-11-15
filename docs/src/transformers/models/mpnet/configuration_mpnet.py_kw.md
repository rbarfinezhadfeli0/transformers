# Keywords: configuration_mpnet.py

**File**: `src/transformers/models/mpnet/configuration_mpnet.py`
**Keywords extracted**: 30

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2018 The HuggingFace Inc. team, Microsoft Corporation. # Copyright (c)...

[View in documentation](configuration_mpnet.py_docs.md)

### `MPNetConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class MPNetConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_mpnet.py_docs.md)

### `MPNetModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`MPNetModel`] or a [`TFMPNetModel`]. It is used to     instan...

[View in documentation](configuration_mpnet.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_mpnet.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...fig     ```"""      model_type = "mpnet"      def __init__(         self,         vocab_size=30527,         ...

[View in documentation](configuration_mpnet.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_mpnet.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...n_num_buckets=32,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         **kwargs,     ...

[View in documentation](configuration_mpnet.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...License. """MPNet model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_mpnet.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         **kwargs,     ):         super().__ini...

[View in documentation](configuration_mpnet.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_mpnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class MPNetConfig(PreTrainedConfig): ...

[View in documentation](configuration_mpnet.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `Callable`, *optional*, defaults to `"g...

[View in documentation](configuration_mpnet.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_mpnet.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...lling [`MPNetModel`] or [`TFMPNetModel`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_mpnet.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_mpnet.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`MPNetModel`] or [`TFMPNetM...

[View in documentation](configuration_mpnet.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_mpnet.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_mpnet.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class M...

[View in documentation](configuration_mpnet.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_mpnet.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "mpnet"      def __init__(         self,       ...

[View in documentation](configuration_mpnet.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_mpnet.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_mpnet.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...       relative_attention_num_buckets=32,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2...

[View in documentation](configuration_mpnet.py_docs.md)

### `relative_attention_num_buckets`

Occurrences: 4

Context: ...n used by the layer normalization layers.         relative_attention_num_buckets (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_mpnet.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...layer.      Examples:      ```python     >>> from transformers import MPNetModel, MPNetConfig      >>> # Initial...

[View in documentation](configuration_mpnet.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_mpnet.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 30527):          ...

[View in documentation](configuration_mpnet.py_docs.md)

