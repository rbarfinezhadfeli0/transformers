# Keywords: configuration_bros.py

**File**: `src/transformers/models/bros/configuration_bros.py`
**Keywords extracted**: 34

---

## Keyword Index

### `BrosConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class BrosConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_bros.py_docs.md)

### `BrosModel`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`BrosModel`] or a [`TFBrosModel`]. It is used to     instant...

[View in documentation](configuration_bros.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...osoft Research Asia LayoutLM Team Authors and the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](configuration_bros.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_bros.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...nfig     ```"""      model_type = "bros"      def __init__(         self,         vocab_size=30522,         ...

[View in documentation](configuration_bros.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_bros.py_docs.md)

### `bbox_scale`

Occurrences: 4

Context: ...dinates. (x0, y1, x1, y0, x1, y1, x0, y1)         bbox_scale (`float`, *optional*, defaults to 100.0):        ...

[View in documentation](configuration_bros.py_docs.md)

### `classifier_dropout_prob`

Occurrences: 4

Context: ...xtraction), SpadeEL(entity linking) head.         classifier_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_bros.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... License. """Bros model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_bros.py_docs.md)

### `dim_bbox`

Occurrences: 5

Context: ...he padding token in the token vocabulary.         dim_bbox (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_bros.py_docs.md)

### `dim_bbox_projection`

Occurrences: 1

Context: ...box_sinusoid_emb_2d // self.dim_bbox         self.dim_bbox_projection = self.hidden_size // self.num_attention_heads   ...

[View in documentation](configuration_bros.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_bros.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class BrosConfig(PreTrainedConfig):  ...

[View in documentation](configuration_bros.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `Callable`, *optional*, defaults to `"g...

[View in documentation](configuration_bros.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_bros.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...calling [`BrosModel`] or [`TFBrosModel`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_bros.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...calling [`BrosModel`] or [`TFBrosModel`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_bros.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`BrosModel`] or [`TFBrosMod...

[View in documentation](configuration_bros.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_bros.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_bros.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class B...

[View in documentation](configuration_bros.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_bros.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "bros"      def __init__(         self,        ...

[View in documentation](configuration_bros.py_docs.md)

### `n_relations`

Occurrences: 4

Context: ...e factor of the bounding box coordinates.         n_relations (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_bros.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_bros.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_bros.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...n used by the layer normalization layers.         pad_token_id (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_bros.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the `token_type_ids` passed when calling [`BrosModel`] or [`TFBrosMod...

[View in documentation](configuration_bros.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...head.       Examples:      ```python     >>> from transformers import BrosConfig, BrosModel      >>> # Initializ...

[View in documentation](configuration_bros.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_bros.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_bros.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_bros.py_docs.md)

