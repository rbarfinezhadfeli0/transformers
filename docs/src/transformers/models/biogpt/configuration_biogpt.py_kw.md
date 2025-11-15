# Keywords: configuration_biogpt.py

**File**: `src/transformers/models/biogpt/configuration_biogpt.py`
**Keywords extracted**: 35

---

## Keyword Index

### `BioGptConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class BioGptConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_biogpt.py_docs.md)

### `BioGptModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`BioGptModel`]. It is used to instantiate an     BioGPT model ...

[View in documentation](configuration_biogpt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Team and Microsoft Research AI4Science All rights...

[View in documentation](configuration_biogpt.py_docs.md)

### `LayerDrop`

Occurrences: 1

Context: ...0.0):             Please refer to the paper about LayerDrop: https://huggingface.co/papers/1909.11556 for fur...

[View in documentation](configuration_biogpt.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_biogpt.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ig     ```"""      model_type = "biogpt"      def __init__(         self,         vocab_size=42384,         ...

[View in documentation](configuration_biogpt.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ....co/papers/1909.11556 for further details         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_biogpt.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_biogpt.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...ults to 1):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 0):             B...

[View in documentation](configuration_biogpt.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...icense. """BioGPT model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_biogpt.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...):             Scale embeddings by diving by sqrt(d_model).         use_cache (`bool`, *optional*, defaults...

[View in documentation](configuration_biogpt.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 2):             E...

[View in documentation](configuration_biogpt.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_biogpt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class BioGptConfig(PreTrainedConfig):...

[View in documentation](configuration_biogpt.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_biogpt.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_biogpt.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...ids` passed when calling [`BioGptModel`].         hidden_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_biogpt.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_biogpt.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`BioGptModel`].         hid...

[View in documentation](configuration_biogpt.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_biogpt.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         layerdrop (`float`, *optional*, de...

[View in documentation](configuration_biogpt.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_biogpt.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class B...

[View in documentation](configuration_biogpt.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_biogpt.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "biogpt"      def __init__(         self,      ...

[View in documentation](configuration_biogpt.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_biogpt.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_biogpt.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...vations inside the fully connected layer.         pad_token_id (`int`, *optional*, defaults to 1):             P...

[View in documentation](configuration_biogpt.py_docs.md)

### `scale_embedding`

Occurrences: 4

Context: ...n used by the layer normalization layers.         scale_embedding (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_biogpt.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ken id.      Example:      ```python     >>> from transformers import BioGptModel, BioGptConfig      >>> # Initi...

[View in documentation](configuration_biogpt.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_biogpt.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...le embeddings by diving by sqrt(d_model).         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_biogpt.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 42384):          ...

[View in documentation](configuration_biogpt.py_docs.md)

