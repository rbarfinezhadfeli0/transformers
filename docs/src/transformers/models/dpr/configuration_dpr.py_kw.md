# Keywords: configuration_dpr.py

**File**: `src/transformers/models/dpr/configuration_dpr.py`
**Keywords extracted**: 31

---

## Keyword Index

### `BertConfig`

Occurrences: 1

Context: ... architecture.      This class is a subclass of [`BertConfig`]. Please check the superclass for the documentat...

[View in documentation](configuration_dpr.py_docs.md)

### `BertModel`

Occurrences: 2

Context: ...ds*             passed to the forward method of [`BertModel`].         hidden_size (`int`, *optional*, defaul...

[View in documentation](configuration_dpr.py_docs.md)

### `DPRConfig`

Occurrences: 5

Context: ...g   logger = logging.get_logger(__name__)   class DPRConfig(PreTrainedConfig):     r"""     [`DPRConfig`] is ...

[View in documentation](configuration_dpr.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_dpr.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...onfig     ```"""      model_type = "dpr"      def __init__(         self,         vocab_size=30522,         ...

[View in documentation](configuration_dpr.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_dpr.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...e License. """DPR model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_dpr.py_docs.md)

### `ctx_encoder`

Occurrences: 4

Context: ...o that of the DPRContextEncoder     [facebook/dpr-ctx_encoder-single-nq-base](https://huggingface.co/facebook/d...

[View in documentation](configuration_dpr.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_dpr.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class DPRConfig(PreTrainedConfig):   ...

[View in documentation](configuration_dpr.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_dpr.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_dpr.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...d to the forward method of [`BertModel`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_dpr.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...oken_type_ids* passed into [`BertModel`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_dpr.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ... different tokens that can be represented by the *inputs_ids*             passed to the forward method of [`Be...

[View in documentation](configuration_dpr.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_dpr.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_dpr.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class D...

[View in documentation](configuration_dpr.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_dpr.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "dpr"      def __init__(         self,         ...

[View in documentation](configuration_dpr.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_dpr.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_dpr.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...n used by the layer normalization layers.         pad_token_id (`int`, *optional*, defaults to 0):             P...

[View in documentation](configuration_dpr.py_docs.md)

### `projection_dim`

Occurrences: 4

Context: ...ults to 0):             Padding token id.         projection_dim (`int`, *optional*, defaults to 0):             D...

[View in documentation](configuration_dpr.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the *token_type_ids* passed into [`BertModel`].         initializer_r...

[View in documentation](configuration_dpr.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...s done.      Example:      ```python     >>> from transformers import DPRConfig, DPRContextEncoder      >>> # In...

[View in documentation](configuration_dpr.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_dpr.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_dpr.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...e documentation of all kwargs.      Args:         vocab_size (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_dpr.py_docs.md)

