# Keywords: configuration_rembert.py

**File**: `src/transformers/models/rembert/configuration_rembert.py`
**Keywords extracted**: 37

---

## Keyword Index

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright The HuggingFace Team and The HuggingFace Inc. team. All rights re...

[View in documentation](configuration_rembert.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_rembert.py_docs.md)

### `RemBertConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class RemBertConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_rembert.py_docs.md)

### `RemBertModel`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`RemBertModel`]. It is used to instantiate an     RemBERT model...

[View in documentation](configuration_rembert.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...g     ```"""      model_type = "rembert"      def __init__(         self,         vocab_size=250300,        ...

[View in documentation](configuration_rembert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0):            ...

[View in documentation](configuration_rembert.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...  use_cache=True,         pad_token_id=0,         bos_token_id=312,         eos_token_id=313,         **kwargs, ...

[View in documentation](configuration_rembert.py_docs.md)

### `classifier_dropout_prob`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         classifier_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_rembert.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...cense. """RemBERT model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_rembert.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...pad_token_id=0,         bos_token_id=312,         eos_token_id=313,         **kwargs,     ):         super().__i...

[View in documentation](configuration_rembert.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_rembert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class RemBertConfig(PreTrainedConfig)...

[View in documentation](configuration_rembert.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_rembert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0):            ...

[View in documentation](configuration_rembert.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...d method of             [`RemBertModel`].         hidden_size (`int`, *optional*, defaults to 1152):           ...

[View in documentation](configuration_rembert.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...g [`RemBertModel`] or [`TFRemBertModel`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_rembert.py_docs.md)

### `input_embedding_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         input_embedding_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_rembert.py_docs.md)

### `inputs_ids`

Occurrences: 2

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`RemBertModel`] or [`TFRemB...

[View in documentation](configuration_rembert.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimensionality of the output embeddings.         intermediate_size (`int`, *optional*, defaults to 4608):           ...

[View in documentation](configuration_rembert.py_docs.md)

### `is_decoder`

Occurrences: 2

Context: ...n used by the layer normalization layers.         is_decoder (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_rembert.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_rembert.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class R...

[View in documentation](configuration_rembert.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...or the classifier layer when fine-tuning.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_rembert.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "rembert"      def __init__(         self,     ...

[View in documentation](configuration_rembert.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 18):             ...

[View in documentation](configuration_rembert.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_rembert.py_docs.md)

### `output_embedding_size`

Occurrences: 4

Context: ...  Dimensionality of the input embeddings.         output_embedding_size (`int`, *optional*, defaults to 1664):           ...

[View in documentation](configuration_rembert.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...r_norm_eps=1e-12,         use_cache=True,         pad_token_id=0,         bos_token_id=312,         eos_token_id...

[View in documentation](configuration_rembert.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...s         self.use_cache = use_cache         self.tie_word_embeddings = False   __all__ = ["RemBertConfig"] ...

[View in documentation](configuration_rembert.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the `token_type_ids` passed when calling [`RemBertModel`] or [`TFRemB...

[View in documentation](configuration_rembert.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...=True`.      Example:      ```python     >>> from transformers import RemBertModel, RemBertConfig      >>> # Ini...

[View in documentation](configuration_rembert.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_rembert.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_rembert.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...`False`, the model is used as an encoder.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_rembert.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 250300):         ...

[View in documentation](configuration_rembert.py_docs.md)

