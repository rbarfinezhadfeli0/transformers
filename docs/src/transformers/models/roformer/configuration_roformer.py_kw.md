# Keywords: configuration_roformer.py

**File**: `src/transformers/models/roformer/configuration_roformer.py`
**Keywords extracted**: 35

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_roformer.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_roformer.py_docs.md)

### `RoFormer`

Occurrences: 5

Context: ...rmissions and # limitations under the License. """RoFormer model configuration"""  from ...configuration_uti...

[View in documentation](configuration_roformer.py_docs.md)

### `RoFormerConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class RoFormerConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_roformer.py_docs.md)

### `RoFormerModel`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`RoFormerModel`]. It is used to instantiate an     RoFormer mode...

[View in documentation](configuration_roformer.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...     ```"""      model_type = "roformer"      def __init__(         self,         vocab_size=50000,         ...

[View in documentation](configuration_roformer.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_roformer.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ense. """RoFormer model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_roformer.py_docs.md)

### `embedding_size`

Occurrences: 5

Context: ...[`RoFormerModel`] or [`TFRoFormerModel`].         embedding_size (`int`, *optional*, defaults to None):           ...

[View in documentation](configuration_roformer.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_roformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class RoFormerConfig(PreTrainedConfig...

[View in documentation](configuration_roformer.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_roformer.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_roformer.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...der layers and the pooler layer. Defaults to the `hidden_size` if not provided.         hidden_size (`int`, *op...

[View in documentation](configuration_roformer.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...[`RoFormerModel`] or [`TFRoFormerModel`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_roformer.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`RoFormerModel`] or [`TFRoF...

[View in documentation](configuration_roformer.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_roformer.py_docs.md)

### `is_decoder`

Occurrences: 2

Context: ...n used by the layer normalization layers.         is_decoder (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_roformer.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_roformer.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class R...

[View in documentation](configuration_roformer.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 1536):           ...

[View in documentation](configuration_roformer.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "roformer"      def __init__(         self,    ...

[View in documentation](configuration_roformer.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_roformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_roformer.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...range=0.02,         layer_norm_eps=1e-12,         pad_token_id=0,         rotary_value=False,         use_cache=...

[View in documentation](configuration_roformer.py_docs.md)

### `roformer_chinese_base`

Occurrences: 4

Context: ...configuration to that of the RoFormer     [junnyu/roformer_chinese_base](https://huggingface.co/junnyu/roformer_chinese_b...

[View in documentation](configuration_roformer.py_docs.md)

### `rotary_value`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         rotary_value (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_roformer.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the `token_type_ids` passed when calling [`RoFormerModel`] or [`TFRoF...

[View in documentation](configuration_roformer.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... layer.      Example:      ```python     >>> from transformers import RoFormerModel, RoFormerConfig      >>> # I...

[View in documentation](configuration_roformer.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_roformer.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 1536).         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_roformer.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...`False`, the model is used as an encoder.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_roformer.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 50000):          ...

[View in documentation](configuration_roformer.py_docs.md)

