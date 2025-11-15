# Keywords: configuration_luke.py

**File**: `src/transformers/models/luke/configuration_luke.py`
**Keywords extracted**: 36

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright Studio Ousia and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](configuration_luke.py_docs.md)

### `LukeConfig`

Occurrences: 5

Context: ...g   logger = logging.get_logger(__name__)   class LukeConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_luke.py_docs.md)

### `LukeModel`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`LukeModel`]. It is used to instantiate a LUKE     model acc...

[View in documentation](configuration_luke.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_luke.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...nfig     ```"""      model_type = "luke"      def __init__(         self,         vocab_size=50267,         ...

[View in documentation](configuration_luke.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_luke.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...ults to 1):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 0):             B...

[View in documentation](configuration_luke.py_docs.md)

### `classifier_dropout`

Occurrences: 4

Context: ...ttps://huggingface.co/papers/2010.01057).         classifier_dropout (`float`, *optional*):             The dropout ra...

[View in documentation](configuration_luke.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...er the License. """LUKE configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_luke.py_docs.md)

### `entity_emb_size`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         entity_emb_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_luke.py_docs.md)

### `entity_ids`

Occurrences: 1

Context: ...ities that can be represented             by the `entity_ids` passed when calling [`LukeModel`].         hidde...

[View in documentation](configuration_luke.py_docs.md)

### `entity_vocab_size`

Occurrences: 4

Context: ...s_ids` passed when calling [`LukeModel`].         entity_vocab_size (`int`, *optional*, defaults to 500000):         ...

[View in documentation](configuration_luke.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 2):             E...

[View in documentation](configuration_luke.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_luke.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class LukeConfig(PreTrainedConfig):  ...

[View in documentation](configuration_luke.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `Callable`, *optional*, defaults to `"g...

[View in documentation](configuration_luke.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_luke.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...y_ids` passed when calling [`LukeModel`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_luke.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...e_ids` passed when calling [`LukeModel`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_luke.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`LukeModel`].         entit...

[View in documentation](configuration_luke.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_luke.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_luke.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class L...

[View in documentation](configuration_luke.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_luke.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "luke"      def __init__(         self,        ...

[View in documentation](configuration_luke.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_luke.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...er of dimensions of the entity embedding.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_luke.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...ropout ratio for the classification head.         pad_token_id (`int`, *optional*, defaults to 1):             P...

[View in documentation](configuration_luke.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the `token_type_ids` passed when calling [`LukeModel`].         initi...

[View in documentation](configuration_luke.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...en id.      Examples:      ```python     >>> from transformers import LukeConfig, LukeModel      >>> # Initializ...

[View in documentation](configuration_luke.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_luke.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_luke.py_docs.md)

### `use_entity_aware_attention`

Occurrences: 4

Context: ...n used by the layer normalization layers.         use_entity_aware_attention (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_luke.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 50267):          ...

[View in documentation](configuration_luke.py_docs.md)

