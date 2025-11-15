# Keywords: configuration_distilbert.py

**File**: `src/transformers/models/distilbert/configuration_distilbert.py`
**Keywords extracted**: 32

---

## Keyword Index

### `DistilBertConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class DistilBertConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_distilbert.py_docs.md)

### `DistilBertForQuestionAnswering`

Occurrences: 1

Context: ...babilities used in the question answering model [`DistilBertForQuestionAnswering`].         seq_classif_dropout (`float`, *optiona...

[View in documentation](configuration_distilbert.py_docs.md)

### `DistilBertForSequenceClassification`

Occurrences: 1

Context: ...ation and the multiple choice model             [`DistilBertForSequenceClassification`].      Examples:      ```python     >>> from tra...

[View in documentation](configuration_distilbert.py_docs.md)

### `DistilBertModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`DistilBertModel`] or a [`TFDistilBertModel`]. It     is used to i...

[View in documentation](configuration_distilbert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2019-present, the HuggingFace Inc. team, The Google AI Language Team and Facebo...

[View in documentation](configuration_distilbert.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_distilbert.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...  "num_hidden_layers": "n_layers",     }      def __init__(         self,         vocab_size=30522,         ...

[View in documentation](configuration_distilbert.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_distilbert.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...fig     ```"""      model_type = "distilbert"     attribute_map = {         "hidden_size": "dim",         "num_at...

[View in documentation](configuration_distilbert.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...se. """DistilBERT model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_distilbert.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         initializer_range (`floa...

[View in documentation](configuration_distilbert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class DistilBertConfig(PreTrainedConf...

[View in documentation](configuration_distilbert.py_docs.md)

### `hidden_dim`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         hidden_dim (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_distilbert.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...ype = "distilbert"     attribute_map = {         "hidden_size": "dim",         "num_attention_heads": "n_heads"...

[View in documentation](configuration_distilbert.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_distilbert.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`DistilBertModel`] or [`TFD...

[View in documentation](configuration_distilbert.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class D...

[View in documentation](configuration_distilbert.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...stilBertModel`] or [`TFDistilBertModel`].         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_distilbert.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "distilbert"     attribute_map = {         "hid...

[View in documentation](configuration_distilbert.py_docs.md)

### `n_heads`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         n_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_distilbert.py_docs.md)

### `n_layers`

Occurrences: 5

Context: ... to use sinusoidal positional embeddings.         n_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](configuration_distilbert.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...te_map = {         "hidden_size": "dim",         "num_attention_heads": "n_heads",         "num_hidden_layers": "n_laye...

[View in documentation](configuration_distilbert.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...       "num_attention_heads": "n_heads",         "num_hidden_layers": "n_layers",     }      def __init__(         se...

[View in documentation](configuration_distilbert.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...out=0.1,         seq_classif_dropout=0.2,         pad_token_id=0,         **kwargs,     ):         self.vocab_si...

[View in documentation](configuration_distilbert.py_docs.md)

### `qa_dropout`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         qa_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_distilbert.py_docs.md)

### `seq_classif_dropout`

Occurrences: 4

Context: ...model [`DistilBertForQuestionAnswering`].         seq_classif_dropout (`float`, *optional*, defaults to 0.2):          ...

[View in documentation](configuration_distilbert.py_docs.md)

### `sinusoidal_pos_embds`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         sinusoidal_pos_embds (`boolean`, *optional*, defaults to `False`):    ...

[View in documentation](configuration_distilbert.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ion`].      Examples:      ```python     >>> from transformers import DistilBertConfig, DistilBertModel      >>>...

[View in documentation](configuration_distilbert.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         qa_...

[View in documentation](configuration_distilbert.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_distilbert.py_docs.md)

