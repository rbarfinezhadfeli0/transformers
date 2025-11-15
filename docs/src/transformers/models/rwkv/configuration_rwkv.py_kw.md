# Keywords: configuration_rwkv.py

**File**: `src/transformers/models/rwkv/configuration_rwkv.py`
**Keywords extracted**: 27

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2023 The OpenAI Team Authors and HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](configuration_rwkv.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_rwkv.py_docs.md)

### `RwkvConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class RwkvConfig(PreTrainedConfig):     """     This is the config...

[View in documentation](configuration_rwkv.py_docs.md)

### `RwkvModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`RwkvModel`]. It is used to instantiate a RWKV     model acc...

[View in documentation](configuration_rwkv.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._position_embeddings": "context_length"}      def __init__(         self,         vocab_size=50277,         ...

[View in documentation](configuration_rwkv.py_docs.md)

### `attention_hidden_size`

Occurrences: 5

Context: ...    Number of hidden layers in the model.         attention_hidden_size (`int`, *optional*):             Dimensionality o...

[View in documentation](configuration_rwkv.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...el.config     ```"""      model_type = "rwkv"     attribute_map = {"max_position_embeddings": "context_length"}  ...

[View in documentation](configuration_rwkv.py_docs.md)

### `bos_token_id`

Occurrences: 6

Context: ...to use in the layer normalization layers.         bos_token_id (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_rwkv.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...er the License. """RWKV configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_rwkv.py_docs.md)

### `context_length`

Occurrences: 5

Context: ...s_ids` passed when calling [`RwkvModel`].         context_length (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_rwkv.py_docs.md)

### `eos_token_id`

Occurrences: 6

Context: ...he same tokenizer             as GPTNeoX.         eos_token_id (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_rwkv.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class RwkvConfig(PreTrainedConfig):  ...

[View in documentation](configuration_rwkv.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...           lets use any sequence length).         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_rwkv.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`RwkvModel`].         conte...

[View in documentation](configuration_rwkv.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: .... Will default to `hidden_size` if unset.         intermediate_size (`int`, *optional*):             Dimensionality o...

[View in documentation](configuration_rwkv.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 4

Context: ...efault to 4 times `hidden_size` if unset.         layer_norm_epsilon (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_rwkv.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class R...

[View in documentation](configuration_rwkv.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...""      model_type = "rwkv"     attribute_map = {"max_position_embeddings": "context_length"}      def __init__(         se...

[View in documentation](configuration_rwkv.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "rwkv"     attribute_map = {"max_position_embed...

[View in documentation](configuration_rwkv.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...lity of the embeddings and hidden states.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_rwkv.py_docs.md)

### `rescale_every`

Occurrences: 5

Context: ...he same tokenizer as             GPTNeoX.         rescale_every (`int`, *optional*, defaults to 6):             A...

[View in documentation](configuration_rwkv.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...or a negative number, no rescale is done.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_rwkv.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...state.       Example:      ```python     >>> from transformers import RwkvConfig, RwkvModel      >>> # Initializ...

[View in documentation](configuration_rwkv.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...beddings with the input token embeddings.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_rwkv.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 50277):          ...

[View in documentation](configuration_rwkv.py_docs.md)

