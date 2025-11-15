# Keywords: configuration_electra.py

**File**: `src/transformers/models/electra/configuration_electra.py`
**Keywords extracted**: 38

---

## Keyword Index

### `ElectraConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class ElectraConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_electra.py_docs.md)

### `ElectraModel`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`ElectraModel`] or a [`TFElectraModel`]. It is     used to inst...

[View in documentation](configuration_electra.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... 2018 The Google AI Language Team Authors and The HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](configuration_electra.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_electra.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...g     ```"""      model_type = "electra"      def __init__(         self,         vocab_size=30522,         ...

[View in documentation](configuration_electra.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_electra.py_docs.md)

### `classifier_dropout`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         classifier_dropout (`float`, *optional*):             The dropout ra...

[View in documentation](configuration_electra.py_docs.md)

### `cls_index`

Occurrences: 1

Context: ... of all tokens hidden states.                 - `"cls_index"`: Supply a Tensor of classification token positi...

[View in documentation](configuration_electra.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...cense. """ELECTRA model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_electra.py_docs.md)

### `embedding_size`

Occurrences: 4

Context: ...g [`ElectraModel`] or [`TFElectraModel`].         embedding_size (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_electra.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_electra.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class ElectraConfig(PreTrainedConfig)...

[View in documentation](configuration_electra.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `Callable`, *optional*, defaults to `"g...

[View in documentation](configuration_electra.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_electra.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         hidden_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_electra.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...g [`ElectraModel`] or [`TFElectraModel`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_electra.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`ElectraModel`] or [`TFElec...

[View in documentation](configuration_electra.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_electra.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         classifier_dropout (`float`, *opti...

[View in documentation](configuration_electra.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_electra.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class E...

[View in documentation](configuration_electra.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_electra.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "electra"      def __init__(         self,     ...

[View in documentation](configuration_electra.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_electra.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_electra.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ..."gelu",         summary_last_dropout=0.1,         pad_token_id=0,         use_cache=True,         classifier_dro...

[View in documentation](configuration_electra.py_docs.md)

### `summary_activation`

Occurrences: 4

Context: ...a projection after the vector extraction.         summary_activation (`str`, *optional*):             Argument used wh...

[View in documentation](configuration_electra.py_docs.md)

### `summary_last_dropout`

Occurrences: 4

Context: ...other value will result in no activation.         summary_last_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_electra.py_docs.md)

### `summary_type`

Occurrences: 4

Context: ...n used by the layer normalization layers.         summary_type (`str`, *optional*, defaults to `"first"`):      ...

[View in documentation](configuration_electra.py_docs.md)

### `summary_use_proj`

Occurrences: 4

Context: ...mplemented now, use multi-head attention.         summary_use_proj (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_electra.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the `token_type_ids` passed when calling [`ElectraModel`] or [`TFElec...

[View in documentation](configuration_electra.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... head.      Examples:      ```python     >>> from transformers import ElectraConfig, ElectraModel      >>> # Ini...

[View in documentation](configuration_electra.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_electra.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_electra.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...used after the projection and activation.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_electra.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_electra.py_docs.md)

