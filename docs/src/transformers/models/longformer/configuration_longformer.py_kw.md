# Keywords: configuration_longformer.py

**File**: `src/transformers/models/longformer/configuration_longformer.py`
**Keywords extracted**: 37

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...ight 2020 The Allen Institute for AI team and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](configuration_longformer.py_docs.md)

### `LongFormer`

Occurrences: 1

Context: ...will yield a similar configuration to that of the LongFormer     [allenai/longformer-base-4096](https://huggin...

[View in documentation](configuration_longformer.py_docs.md)

### `LongformerConfig`

Occurrences: 5

Context: ...g   logger = logging.get_logger(__name__)   class LongformerConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_longformer.py_docs.md)

### `LongformerModel`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`LongformerModel`] or a [`TFLongformerModel`]. It     is used to i...

[View in documentation](configuration_longformer.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ... import Union  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_longformer.py_docs.md)

### `Union`

Occurrences: 2

Context: ...""Longformer configuration"""  from typing import Union  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_longformer.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   ```"""      model_type = "longformer"      def __init__(         self,         attention_window: Union[li...

[View in documentation](configuration_longformer.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_longformer.py_docs.md)

### `attention_window`

Occurrences: 5

Context: ...n used by the layer normalization layers.         attention_window (`int` or `list[int]`, *optional*, defaults to 51...

[View in documentation](configuration_longformer.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...: int = 2,         pad_token_id: int = 1,         bos_token_id: int = 0,         eos_token_id: int = 2,         ...

[View in documentation](configuration_longformer.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...nfiguration"""  from typing import Union  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_longformer.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...: int = 1,         bos_token_id: int = 0,         eos_token_id: int = 2,         vocab_size: int = 30522,       ...

[View in documentation](configuration_longformer.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_longformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class LongformerConfig(PreTrainedConf...

[View in documentation](configuration_longformer.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `Callable`, *optional*, defaults to `"g...

[View in documentation](configuration_longformer.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_longformer.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...ngformerModel`] or [`TFLongformerModel`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_longformer.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...l`] or             [`TFLongformerModel`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_longformer.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`LongformerModel`] or [`TFL...

[View in documentation](configuration_longformer.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_longformer.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_longformer.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class L...

[View in documentation](configuration_longformer.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_longformer.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "longformer"      def __init__(         self,  ...

[View in documentation](configuration_longformer.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_longformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_longformer.py_docs.md)

### `onnx_export`

Occurrences: 3

Context: ...2,         layer_norm_eps: float = 1e-12,         onnx_export: bool = False,         **kwargs,     ):         "...

[View in documentation](configuration_longformer.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...nt] = 512,         sep_token_id: int = 2,         pad_token_id: int = 1,         bos_token_id: int = 0,         ...

[View in documentation](configuration_longformer.py_docs.md)

### `sep_token_id`

Occurrences: 3

Context: ...tion_window: Union[list[int], int] = 512,         sep_token_id: int = 2,         pad_token_id: int = 1,         ...

[View in documentation](configuration_longformer.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the `token_type_ids` passed when calling [`LongformerModel`] or      ...

[View in documentation](configuration_longformer.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ayers`.      Example:      ```python     >>> from transformers import LongformerConfig, LongformerModel      >>>...

[View in documentation](configuration_longformer.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_longformer.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_longformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...the License. """Longformer configuration"""  from typing import Union  from ...configuration_utils import ...

[View in documentation](configuration_longformer.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_longformer.py_docs.md)

