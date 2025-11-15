# Keywords: configuration_ibert.py

**File**: `src/transformers/models/ibert/configuration_ibert.py`
**Keywords extracted**: 32

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...hael Mahoney, Kurt Keutzer - UC Berkeley) and The HuggingFace Inc. team. # Copyright (c) 20121, NVIDIA CORPORAT...

[View in documentation](configuration_ibert.py_docs.md)

### `IBertConfig`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class IBertConfig(PreTrainedConfig):     """     This is the config...

[View in documentation](configuration_ibert.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...orm"` to             dequantize GELU, Softmax, or LayerNorm, respectively. `"nonlinear"` will dequantize all ...

[View in documentation](configuration_ibert.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_ibert.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...rNorm.     """      model_type = "ibert"      def __init__(         self,         vocab_size=30522,         ...

[View in documentation](configuration_ibert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_ibert.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...r_norm_eps=1e-12,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         quant_mode=Fal...

[View in documentation](configuration_ibert.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... the License. """I-BERT configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_ibert.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         quant_mode=False,         force_dequan...

[View in documentation](configuration_ibert.py_docs.md)

### `force_dequant`

Occurrences: 4

Context: ...    Whether to quantize the model or not.         force_dequant (`str`, *optional*, defaults to `"none"`):       ...

[View in documentation](configuration_ibert.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_ibert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class IBertConfig(PreTrainedConfig): ...

[View in documentation](configuration_ibert.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `Callable`, *optional*, defaults to `"g...

[View in documentation](configuration_ibert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_ibert.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...s_ids` passed when calling [`IBertModel`]         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_ibert.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...e_ids` passed when calling [`IBertModel`]         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_ibert.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`IBertModel`]         hidde...

[View in documentation](configuration_ibert.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_ibert.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_ibert.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class I...

[View in documentation](configuration_ibert.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_ibert.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... i.e., GELU, Softmax, and LayerNorm.     """      model_type = "ibert"      def __init__(         self,       ...

[View in documentation](configuration_ibert.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_ibert.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_ibert.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...range=0.02,         layer_norm_eps=1e-12,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2...

[View in documentation](configuration_ibert.py_docs.md)

### `quant_mode`

Occurrences: 4

Context: ...n used by the layer normalization layers.         quant_mode (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_ibert.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the `token_type_ids` passed when calling [`IBertModel`]         initi...

[View in documentation](configuration_ibert.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_ibert.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_ibert.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_ibert.py_docs.md)

