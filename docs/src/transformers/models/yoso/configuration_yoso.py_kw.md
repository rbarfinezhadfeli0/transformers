# Keywords: configuration_yoso.py

**File**: `src/transformers/models/yoso/configuration_yoso.py`
**Keywords extracted**: 38

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_yoso.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_yoso.py_docs.md)

### `YosoConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class YosoConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_yoso.py_docs.md)

### `YosoModel`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`YosoModel`]. It is used to instantiate an YOSO     model ac...

[View in documentation](configuration_yoso.py_docs.md)

### `YosoSelfAttention`

Occurrences: 1

Context: ...):             Number of hash functions used in [`YosoSelfAttention`].         conv_window (`int`, *optional*):      ...

[View in documentation](configuration_yoso.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...nfig     ```"""      model_type = "yoso"      def __init__(         self,         vocab_size=50265,         ...

[View in documentation](configuration_yoso.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_yoso.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...sh_backward=True,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         **kwargs,     ...

[View in documentation](configuration_yoso.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... License. """YOSO model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_yoso.py_docs.md)

### `conv_window`

Occurrences: 4

Context: ... functions used in [`YosoSelfAttention`].         conv_window (`int`, *optional*):             Kernel size of d...

[View in documentation](configuration_yoso.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         **kwargs,     ):         super().__ini...

[View in documentation](configuration_yoso.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_yoso.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class YosoConfig(PreTrainedConfig):  ...

[View in documentation](configuration_yoso.py_docs.md)

### `hash_code_len`

Occurrences: 4

Context: ...tation. Overrides any effect of num_hash.         hash_code_len (`int`, *optional*, defaults to 9):             T...

[View in documentation](configuration_yoso.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_yoso.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_yoso.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...s_ids` passed when calling [`YosoModel`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_yoso.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...e_ids` passed when calling [`YosoModel`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_yoso.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`YosoModel`].         hidde...

[View in documentation](configuration_yoso.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_yoso.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_yoso.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class Y...

[View in documentation](configuration_yoso.py_docs.md)

### `lsh_backward`

Occurrences: 4

Context: ...random projection via hadamard transform.         lsh_backward (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_yoso.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_yoso.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "yoso"      def __init__(         self,        ...

[View in documentation](configuration_yoso.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_yoso.py_docs.md)

### `num_hash`

Occurrences: 5

Context: ... to use YOSO Expectation. Overrides any effect of num_hash.         hash_code_len (`int`, *optional*, defaul...

[View in documentation](configuration_yoso.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_yoso.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...ast_hash=True,         lsh_backward=True,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2...

[View in documentation](configuration_yoso.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the `token_type_ids` passed when calling [`YosoModel`].         initi...

[View in documentation](configuration_yoso.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ashing.      Example:      ```python     >>> from transformers import YosoConfig, YosoModel      >>> # Initializ...

[View in documentation](configuration_yoso.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_yoso.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_yoso.py_docs.md)

### `use_expectation`

Occurrences: 4

Context: ...n used by the layer normalization layers.         use_expectation (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_yoso.py_docs.md)

### `use_fast_hash`

Occurrences: 4

Context: ...   Kernel size of depth-wise convolution.         use_fast_hash (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_yoso.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 50265):          ...

[View in documentation](configuration_yoso.py_docs.md)

