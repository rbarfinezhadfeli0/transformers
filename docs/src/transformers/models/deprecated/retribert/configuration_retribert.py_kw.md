# Keywords: configuration_retribert.py

**File**: `src/transformers/models/deprecated/retribert/configuration_retribert.py`
**Keywords extracted**: 31

---

## Keyword Index

### `BertModel`

Occurrences: 1

Context: ...bulary size of the *token_type_ids* passed into [`BertModel`].         initializer_range (`float`, *optional*...

[View in documentation](configuration_retribert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2019-present, the HuggingFace Inc. team, The Google AI Language Team and Facebo...

[View in documentation](configuration_retribert.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...iguration"""  from ....configuration_utils import PreTrainedConfig from ....utils import logging   logger = logging....

[View in documentation](configuration_retribert.py_docs.md)

### `RetriBertConfig`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class RetriBertConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_retribert.py_docs.md)

### `RetriBertModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`RetriBertModel`]. It is used to instantiate a     RetriBertModel...

[View in documentation](configuration_retribert.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...on     """      model_type = "retribert"      def __init__(         self,         vocab_size=30522,         ...

[View in documentation](configuration_retribert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_retribert.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...se. """RetriBERT model configuration"""  from ....configuration_utils import PreTrainedConfig from ....utils import log...

[View in documentation](configuration_retribert.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_retribert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... from ....utils import logging   logger = logging.get_logger(__name__)   class RetriBertConfig(PreTrainedConfi...

[View in documentation](configuration_retribert.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_retribert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_retribert.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...s` passed when calling [`RetriBertModel`]         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_retribert.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...oken_type_ids* passed into [`BertModel`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_retribert.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`RetriBertModel`]         h...

[View in documentation](configuration_retribert.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_retribert.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_retribert.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ils import PreTrainedConfig from ....utils import logging   logger = logging.get_logger(__name__)   class R...

[View in documentation](configuration_retribert.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_retribert.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...ment representation after projection     """      model_type = "retribert"      def __init__(         self,   ...

[View in documentation](configuration_retribert.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_retribert.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_retribert.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...ncoders=True,         projection_dim=128,         pad_token_id=0,         **kwargs,     ):         super().__ini...

[View in documentation](configuration_retribert.py_docs.md)

### `projection_dim`

Occurrences: 4

Context: ...type encoder for the queries and document         projection_dim (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_retribert.py_docs.md)

### `share_encoders`

Occurrences: 4

Context: ...n used by the layer normalization layers.         share_encoders (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_retribert.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the *token_type_ids* passed into [`BertModel`].         initializer_r...

[View in documentation](configuration_retribert.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_retribert.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_retribert.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_retribert.py_docs.md)

