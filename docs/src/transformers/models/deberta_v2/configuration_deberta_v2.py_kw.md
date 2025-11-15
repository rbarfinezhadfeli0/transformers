# Keywords: configuration_deberta_v2.py

**File**: `src/transformers/models/deberta_v2/configuration_deberta_v2.py`
**Keywords extracted**: 38

---

## Keyword Index

### `DebertaModel`

Occurrences: 1

Context: ...ize of the `token_type_ids` passed when calling [`DebertaModel`] or [`TFDebertaModel`].         initializer_rang...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `DebertaV2Config`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class DebertaV2Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... coding=utf-8 # Copyright 2020, Microsoft and the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   ```"""      model_type = "deberta-v2"      def __init__(         self,         vocab_size=128100,        ...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...se. """DeBERTa-v2 model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `gelu_fast`

Occurrences: 1

Context: ...        `"relu"`, `"silu"`, `"gelu"`, `"tanh"`, `"gelu_fast"`, `"mish"`, `"linear"`, `"sigmoid"` and `"gelu_n...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...u_fast"`, `"mish"`, `"linear"`, `"sigmoid"` and `"gelu_new"`             are supported.         hidden_dropo...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class DebertaV2Config(PreTrainedConfi...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `Callable`, *optional*, defaults to `"g...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...d `"gelu_new"`             are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...` passed when calling [`DebertaV2Model`].         hidden_size (`int`, *optional*, defaults to 1536):           ...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...g [`DebertaModel`] or [`TFDebertaModel`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...defaults to 0):             The value used to pad input_ids.         position_biased_input (`bool`, *optional...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`DebertaV2Model`].         ...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 6144):           ...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-7):         ...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class D...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `max_position_embeddings`

Occurrences: 7

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `max_relative_positions`

Occurrences: 4

Context: ...  Whether use relative position encoding.         max_relative_positions (`int`, *optional*, defaults to -1):             ...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "deberta-v2"      def __init__(         self,  ...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...            as `max_position_embeddings`.         pad_token_id (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `pooler_dropout`

Occurrences: 3

Context: ...ed_input=True,         pos_att_type=None,         pooler_dropout=0,         pooler_hidden_act="gelu",         lega...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `pooler_hidden_act`

Occurrences: 3

Context: ..._att_type=None,         pooler_dropout=0,         pooler_hidden_act="gelu",         legacy=True,         **kwargs,   ...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `pooler_hidden_size`

Occurrences: 2

Context: ...elf.layer_norm_eps = layer_norm_eps          self.pooler_hidden_size = kwargs.get("pooler_hidden_size", hidden_size)  ...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `pos_att_type`

Occurrences: 7

Context: ... position embedding to content embedding.         pos_att_type (`list[str]`, *optional*):             The type o...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `position_biased_input`

Occurrences: 4

Context: ...         The value used to pad input_ids.         position_biased_input (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `relative_attention`

Occurrences: 4

Context: ...n used by the layer normalization layers.         relative_attention (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 0):             The vocabulary size of the `token_type_ids` passed when calling [`DebertaModel`] or [`TFDebe...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... tasks.      Example:      ```python     >>> from transformers import DebertaV2Config, DebertaV2Model      >>> #...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_deberta_v2.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...g`] for more information.      Arguments:         vocab_size (`int`, *optional*, defaults to 128100):         ...

[View in documentation](configuration_deberta_v2.py_docs.md)

