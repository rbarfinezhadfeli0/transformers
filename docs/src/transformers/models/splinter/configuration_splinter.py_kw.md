# Keywords: configuration_splinter.py

**File**: `src/transformers/models/splinter/configuration_splinter.py`
**Keywords extracted**: 32

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2021 Tel AViv University, AllenAI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_splinter.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_splinter.py_docs.md)

### `SplinterConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class SplinterConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_splinter.py_docs.md)

### `SplinterModel`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`SplinterModel`]. It is used to instantiate an     Splinter mode...

[View in documentation](configuration_splinter.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...     ```"""      model_type = "splinter"      def __init__(         self,         vocab_size=30522,         ...

[View in documentation](configuration_splinter.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_splinter.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ense. """Splinter model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_splinter.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_splinter.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class SplinterConfig(PreTrainedConfig...

[View in documentation](configuration_splinter.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_splinter.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_splinter.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...s` passed when calling [`SplinterModel`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_splinter.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...s` passed when calling [`SplinterModel`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_splinter.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`SplinterModel`].         h...

[View in documentation](configuration_splinter.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_splinter.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         question_token_id (`int`, *optiona...

[View in documentation](configuration_splinter.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_splinter.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class S...

[View in documentation](configuration_splinter.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_splinter.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "splinter"      def __init__(         self,    ...

[View in documentation](configuration_splinter.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_splinter.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_splinter.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...r_norm_eps=1e-12,         use_cache=True,         pad_token_id=0,         question_token_id=104,         **kwarg...

[View in documentation](configuration_splinter.py_docs.md)

### `question_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         question_token_id (`int`, *optional*, defaults to 104):            ...

[View in documentation](configuration_splinter.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the `token_type_ids` passed when calling [`SplinterModel`].         i...

[View in documentation](configuration_splinter.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... token.      Example:      ```python     >>> from transformers import SplinterModel, SplinterConfig      >>> # I...

[View in documentation](configuration_splinter.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_splinter.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_splinter.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...n used by the layer normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_splinter.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_splinter.py_docs.md)

