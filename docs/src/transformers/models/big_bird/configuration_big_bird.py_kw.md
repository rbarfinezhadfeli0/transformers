# Keywords: configuration_big_bird.py

**File**: `src/transformers/models/big_bird/configuration_big_bird.py`
**Keywords extracted**: 44

---

## Keyword Index

### `BigBird`

Occurrences: 5

Context: ...rmissions and # limitations under the License. """BigBird model configuration"""  from ...configuration_uti...

[View in documentation](configuration_big_bird.py_docs.md)

### `BigBirdConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class BigBirdConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_big_bird.py_docs.md)

### `BigBirdModel`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`BigBirdModel`]. It is used to instantiate an     BigBird model...

[View in documentation](configuration_big_bird.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ng=utf-8 # Copyright 2021 Google Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_big_bird.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_big_bird.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...     ```"""      model_type = "big_bird"      def __init__(         self,         vocab_size=50358,         ...

[View in documentation](configuration_big_bird.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_big_bird.py_docs.md)

### `attention_type`

Occurrences: 6

Context: ...    relevant if `config.is_decoder=True`.         attention_type (`str`, *optional*, defaults to `"block_sparse"`)...

[View in documentation](configuration_big_bird.py_docs.md)

### `big_bird`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "big_bird"      def __init__(         self,         vocab_s...

[View in documentation](configuration_big_bird.py_docs.md)

### `block_size`

Occurrences: 4

Context: ...ale embeddings with (hidden_size ** 0.5).         block_size (`int`, *optional*, defaults to 64)             S...

[View in documentation](configuration_big_bird.py_docs.md)

### `block_sparse`

Occurrences: 5

Context: ... attention_type (`str`, *optional*, defaults to `"block_sparse"`)             Whether to use block sparse attent...

[View in documentation](configuration_big_bird.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...  use_cache=True,         pad_token_id=0,         bos_token_id=1,         eos_token_id=2,         sep_token_id=6...

[View in documentation](configuration_big_bird.py_docs.md)

### `classifier_dropout`

Occurrences: 4

Context: ...tion_type ==             "block_sparse"`.         classifier_dropout (`float`, *optional*):             The dropout ra...

[View in documentation](configuration_big_bird.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...cense. """BigBird model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_big_bird.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=0,         bos_token_id=1,         eos_token_id=2,         sep_token_id=66,         attention_typ...

[View in documentation](configuration_big_bird.py_docs.md)

### `gelu_new`

Occurrences: 3

Context: ...t (`str` or `function`, *optional*, defaults to `"gelu_new"`):             The non-linear activation functio...

[View in documentation](configuration_big_bird.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class BigBirdConfig(PreTrainedConfig)...

[View in documentation](configuration_big_bird.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_big_bird.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_big_bird.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...ds` passed when calling [`BigBirdModel`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_big_bird.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ds` passed when calling [`BigBirdModel`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_big_bird.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`BigBirdModel`].         hi...

[View in documentation](configuration_big_bird.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_big_bird.py_docs.md)

### `is_decoder`

Occurrences: 2

Context: ...n used by the layer normalization layers.         is_decoder (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_big_bird.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_big_bird.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class B...

[View in documentation](configuration_big_bird.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_big_bird.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "big_bird"      def __init__(         self,    ...

[View in documentation](configuration_big_bird.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_big_bird.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_big_bird.py_docs.md)

### `num_random_blocks`

Occurrences: 4

Context: ... when `attention_type == "block_sparse"`.         num_random_blocks (`int`, *optional*, defaults to 3)             Ea...

[View in documentation](configuration_big_bird.py_docs.md)

### `original_full`

Occurrences: 1

Context: ...ayer (with n^2 complexity). Possible values are `"original_full"` and `"block_sparse"`.         use_bias (`bool`,...

[View in documentation](configuration_big_bird.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...r_norm_eps=1e-12,         use_cache=True,         pad_token_id=0,         bos_token_id=1,         eos_token_id=2...

[View in documentation](configuration_big_bird.py_docs.md)

### `rescale_embeddings`

Occurrences: 4

Context: ...Whether to use bias in query, key, value.         rescale_embeddings (`bool`, *optional*, defaults to `False`)        ...

[View in documentation](configuration_big_bird.py_docs.md)

### `sep_token_id`

Occurrences: 3

Context: ...  bos_token_id=1,         eos_token_id=2,         sep_token_id=66,         attention_type="block_sparse",       ...

[View in documentation](configuration_big_bird.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the `token_type_ids` passed when calling [`BigBirdModel`].         in...

[View in documentation](configuration_big_bird.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...n head.      Example:      ```python     >>> from transformers import BigBirdConfig, BigBirdModel      >>> # Ini...

[View in documentation](configuration_big_bird.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_big_bird.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...ust in case (e.g., 1024 or 2048 or 4096).         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_big_bird.py_docs.md)

### `use_bias`

Occurrences: 4

Context: ...e `"original_full"` and `"block_sparse"`.         use_bias (`bool`, *optional*, defaults to `True`)         ...

[View in documentation](configuration_big_bird.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...`False`, the model is used as an encoder.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_big_bird.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 50358):          ...

[View in documentation](configuration_big_bird.py_docs.md)

