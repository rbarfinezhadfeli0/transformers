# Keywords: configuration_canine.py

**File**: `src/transformers/models/canine/configuration_canine.py`
**Keywords extracted**: 34

---

## Keyword Index

### `CanineConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class CanineConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_canine.py_docs.md)

### `CanineModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`CanineModel`]. It is used to instantiate an     CANINE model ...

[View in documentation](configuration_canine.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright Google AI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_canine.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_canine.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ig     ```"""      model_type = "canine"      def __init__(         self,         hidden_size=768,         n...

[View in documentation](configuration_canine.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ... in the embeddings, encoders, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_canine.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...ults to 0):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 57344):          ...

[View in documentation](configuration_canine.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...icense. """CANINE model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_canine.py_docs.md)

### `downsampling_rate`

Occurrences: 4

Context: ...345):             End of stream token id.         downsampling_rate (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_canine.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 57345):          ...

[View in documentation](configuration_canine.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_canine.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class CanineConfig(PreTrainedConfig):...

[View in documentation](configuration_canine.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...rward) layer in the Transformer encoders.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_canine.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_canine.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...onfig`] for more information.       Args:         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_canine.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ids` passed when calling [`CanineModel`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_canine.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...ention layer in the Transformer encoders.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_canine.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_canine.py_docs.md)

### `local_transformer_stride`

Occurrences: 4

Context: ...       The number of hash buckets to use.         local_transformer_stride (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_canine.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class C...

[View in documentation](configuration_canine.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 16384):          ...

[View in documentation](configuration_canine.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "canine"      def __init__(         self,      ...

[View in documentation](configuration_canine.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...n layers in the deep Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_canine.py_docs.md)

### `num_hash_buckets`

Occurrences: 4

Context: ...sh function has its own embedding matrix.         num_hash_buckets (`int`, *optional*, defaults to 16384):          ...

[View in documentation](configuration_canine.py_docs.md)

### `num_hash_functions`

Occurrences: 4

Context: ...ck from `hidden_size`*2 to `hidden_size`.         num_hash_functions (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_canine.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_canine.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...n used by the layer normalization layers.         pad_token_id (`int`, *optional*, defaults to 0):             P...

[View in documentation](configuration_canine.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...s to 16):             The vocabulary size of the `token_type_ids` passed when calling [`CanineModel`].         ini...

[View in documentation](configuration_canine.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...gnment.      Example:      ```python     >>> from transformers import CanineConfig, CanineModel      >>> # Initi...

[View in documentation](configuration_canine.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_canine.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ... that this model might ever be used with.         type_vocab_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_canine.py_docs.md)

### `upsampling_kernel_size`

Occurrences: 4

Context: ...the deep Transformer             encoder.         upsampling_kernel_size (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_canine.py_docs.md)

