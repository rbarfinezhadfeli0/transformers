# Keywords: configuration_layoutlm.py

**File**: `src/transformers/models/layoutlm/configuration_layoutlm.py`
**Keywords extracted**: 29

---

## Keyword Index

### `BertConfig`

Occurrences: 2

Context: ...ecture.      Configuration objects inherit from [`BertConfig`] and can be used to control the model outputs. R...

[View in documentation](configuration_layoutlm.py_docs.md)

### `LayoutLMConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class LayoutLMConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_layoutlm.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ..."LayoutLM model configuration"""  from ... import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_layoutlm.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...     ```"""      model_type = "layoutlm"      def __init__(         self,         vocab_size=30522,         ...

[View in documentation](configuration_layoutlm.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_layoutlm.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_layoutlm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class LayoutLMConfig(PreTrainedConfig...

[View in documentation](configuration_layoutlm.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_layoutlm.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_layoutlm.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ... the forward method of [`LayoutLMModel`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_layoutlm.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ..._type_ids` passed into [`LayoutLMModel`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_layoutlm.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...defaults to 0):             The value used to pad input_ids.         use_cache (`bool`, *optional*, defaults ...

[View in documentation](configuration_layoutlm.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             *inputs_ids* passed to the forward method of [`LayoutLMModel`...

[View in documentation](configuration_layoutlm.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_layoutlm.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         max_2d_position_embeddings (`int`,...

[View in documentation](configuration_layoutlm.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_layoutlm.py_docs.md)

### `logging`

Occurrences: 2

Context: ... ... import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class L...

[View in documentation](configuration_layoutlm.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_layoutlm.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "layoutlm"      def __init__(         self,    ...

[View in documentation](configuration_layoutlm.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_layoutlm.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_layoutlm.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...n used by the layer normalization layers.         pad_token_id (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_layoutlm.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the `token_type_ids` passed into [`LayoutLMModel`].         initializ...

[View in documentation](configuration_layoutlm.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...1024).      Examples:      ```python     >>> from transformers import LayoutLMConfig, LayoutLMModel      >>> # I...

[View in documentation](configuration_layoutlm.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_layoutlm.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_layoutlm.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...         The value used to pad input_ids.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_layoutlm.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_layoutlm.py_docs.md)

