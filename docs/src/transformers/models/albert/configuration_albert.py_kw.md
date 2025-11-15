# Keywords: configuration_albert.py

**File**: `src/transformers/models/albert/configuration_albert.py`
**Keywords extracted**: 34

---

## Keyword Index

### `AlbertConfig`

Occurrences: 5

Context: ...nfiguration_utils import PreTrainedConfig   class AlbertConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_albert.py_docs.md)

### `AlbertModel`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`AlbertModel`] or a [`TFAlbertModel`]. It is used     to insta...

[View in documentation](configuration_albert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... 2018 The Google AI Language Team Authors and The HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](configuration_albert.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig   class AlbertConfig(PreTrainedConfig):     r""" ...

[View in documentation](configuration_albert.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ig     ```"""      model_type = "albert"      def __init__(         self,         vocab_size=30000,         ...

[View in documentation](configuration_albert.py_docs.md)

### `albert_base_configuration`

Occurrences: 1

Context: ...lizing an ALBERT-base style configuration     >>> albert_base_configuration = AlbertConfig(     ...     hidden_size=768,     ...

[View in documentation](configuration_albert.py_docs.md)

### `albert_xxlarge_configuration`

Occurrences: 2

Context: ...ing an ALBERT-xxlarge style configuration     >>> albert_xxlarge_configuration = AlbertConfig()      >>> # Initializing an ALBER...

[View in documentation](configuration_albert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0):            ...

[View in documentation](configuration_albert.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...ults to 0):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 2):             B...

[View in documentation](configuration_albert.py_docs.md)

### `classifier_dropout_prob`

Occurrences: 4

Context: ...n used by the layer normalization layers.         classifier_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_albert.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...icense. """ALBERT model configuration"""  from ...configuration_utils import PreTrainedConfig   class AlbertConfig(PreT...

[View in documentation](configuration_albert.py_docs.md)

### `embedding_size`

Occurrences: 4

Context: ...ing [`AlbertModel`] or [`TFAlbertModel`].         embedding_size (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_albert.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 3):             E...

[View in documentation](configuration_albert.py_docs.md)

### `gelu_new`

Occurrences: 3

Context: ...t (`str` or `Callable`, *optional*, defaults to `"gelu_new"`):             The non-linear activation functio...

[View in documentation](configuration_albert.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...of inner repetition of attention and ffn.         hidden_act (`str` or `Callable`, *optional*, defaults to `"g...

[View in documentation](configuration_albert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0):            ...

[View in documentation](configuration_albert.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ... Dimensionality of vocabulary embeddings.         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_albert.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ing [`AlbertModel`] or [`TFAlbertModel`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_albert.py_docs.md)

### `inner_group_num`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         inner_group_num (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_albert.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`AlbertModel`] or [`TFAlber...

[View in documentation](configuration_albert.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 16384):          ...

[View in documentation](configuration_albert.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_albert.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_albert.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "albert"      def __init__(         self,      ...

[View in documentation](configuration_albert.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ... parameters in the same group are shared.         num_attention_heads (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_albert.py_docs.md)

### `num_hidden_groups`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_hidden_groups (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_albert.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_albert.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...e dropout ratio for attached classifiers.         pad_token_id (`int`, *optional*, defaults to 0):             P...

[View in documentation](configuration_albert.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the `token_type_ids` passed when calling [`AlbertModel`] or [`TFAlber...

[View in documentation](configuration_albert.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...en id.      Examples:      ```python     >>> from transformers import AlbertConfig, AlbertModel      >>> # Initi...

[View in documentation](configuration_albert.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_albert.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...             (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_albert.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 30000):          ...

[View in documentation](configuration_albert.py_docs.md)

