# Keywords: configuration_squeezebert.py

**File**: `src/transformers/models/squeezebert/configuration_squeezebert.py`
**Keywords extracted**: 38

---

## Keyword Index

### `BertModel`

Occurrences: 1

Context: ...ize of the `token_type_ids` passed when calling [`BertModel`] or [`TFBertModel`].         initializer_range (...

[View in documentation](configuration_squeezebert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... # Copyright 2020 The SqueezeBert authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](configuration_squeezebert.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_squeezebert.py_docs.md)

### `SqueezeBert`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2020 The SqueezeBert authors and The HuggingFace Inc. team. # # Licens...

[View in documentation](configuration_squeezebert.py_docs.md)

### `SqueezeBertConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class SqueezeBertConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_squeezebert.py_docs.md)

### `SqueezeBertModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`SqueezeBertModel`]. It is used to instantiate a     SqueezeBERT mo...

[View in documentation](configuration_squeezebert.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...     """      model_type = "squeezebert"      def __init__(         self,         vocab_size=30522,         ...

[View in documentation](configuration_squeezebert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_squeezebert.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...e. """SqueezeBERT model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_squeezebert.py_docs.md)

### `embedding_size`

Occurrences: 4

Context: ... in the word embedding to use as padding.         embedding_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_squeezebert.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_squeezebert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class SqueezeBertConfig(PreTrainedCon...

[View in documentation](configuration_squeezebert.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `Callable`, *optional*, defaults to `"g...

[View in documentation](configuration_squeezebert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_squeezebert.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...passed when calling [`SqueezeBertModel`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_squeezebert.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...calling [`BertModel`] or [`TFBertModel`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_squeezebert.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`SqueezeBertModel`].       ...

[View in documentation](configuration_squeezebert.py_docs.md)

### `intermediate_groups`

Occurrences: 4

Context: ... in the first feed forward network layer.         intermediate_groups (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_squeezebert.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_squeezebert.py_docs.md)

### `k_groups`

Occurrences: 4

Context: ...         The number of groups in Q layer.         k_groups (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_squeezebert.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_squeezebert.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class S...

[View in documentation](configuration_squeezebert.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_squeezebert.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...configuration = model.config     ```     """      model_type = "squeezebert"      def __init__(         self, ...

[View in documentation](configuration_squeezebert.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_squeezebert.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_squeezebert.py_docs.md)

### `output_groups`

Occurrences: 4

Context: ...in the second feed forward network layer.         output_groups (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_squeezebert.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...`float`, *optional*, defaults to 1e-12):          pad_token_id (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_squeezebert.py_docs.md)

### `post_attention_groups`

Occurrences: 4

Context: ...         The number of groups in V layer.         post_attention_groups (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_squeezebert.py_docs.md)

### `q_groups`

Occurrences: 4

Context: ...dimension of the word embedding vectors.          q_groups (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_squeezebert.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the `token_type_ids` passed when calling [`BertModel`] or [`TFBertMod...

[View in documentation](configuration_squeezebert.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...layer.      Examples:      ```python     >>> from transformers import SqueezeBertConfig, SqueezeBertModel      >...

[View in documentation](configuration_squeezebert.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_squeezebert.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_squeezebert.py_docs.md)

### `v_groups`

Occurrences: 4

Context: ...         The number of groups in K layer.         v_groups (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_squeezebert.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_squeezebert.py_docs.md)

