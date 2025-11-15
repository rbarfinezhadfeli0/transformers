# Keywords: configuration_mobilebert.py

**File**: `src/transformers/models/mobilebert/configuration_mobilebert.py`
**Keywords extracted**: 41

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](configuration_mobilebert.py_docs.md)

### `MobileBertConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class MobileBertConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_mobilebert.py_docs.md)

### `MobileBertModel`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`MobileBertModel`] or a [`TFMobileBertModel`]. It     is used to i...

[View in documentation](configuration_mobilebert.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_mobilebert.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...`     """      model_type = "mobilebert"      def __init__(         self,         vocab_size=30522,         ...

[View in documentation](configuration_mobilebert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_mobilebert.py_docs.md)

### `classifier_activation`

Occurrences: 3

Context: ...=4,         normalization_type="no_norm",         classifier_activation=True,         classifier_dropout=None,         **...

[View in documentation](configuration_mobilebert.py_docs.md)

### `classifier_dropout`

Occurrences: 4

Context: ...    The normalization type in MobileBERT.         classifier_dropout (`float`, *optional*):             The dropout ra...

[View in documentation](configuration_mobilebert.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...se. """MobileBERT model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_mobilebert.py_docs.md)

### `embedding_size`

Occurrences: 4

Context: ... in the word embedding to use as padding.         embedding_size (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_mobilebert.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_mobilebert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class MobileBertConfig(PreTrainedConf...

[View in documentation](configuration_mobilebert.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"r...

[View in documentation](configuration_mobilebert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_mobilebert.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...bileBertModel`] or [`TFMobileBertModel`].         hidden_size (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_mobilebert.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...l`] or             [`TFMobileBertModel`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_mobilebert.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`MobileBertModel`] or [`TFM...

[View in documentation](configuration_mobilebert.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_mobilebert.py_docs.md)

### `intra_bottleneck_size`

Occurrences: 5

Context: ...       Whether to use bottleneck in BERT.         intra_bottleneck_size (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_mobilebert.py_docs.md)

### `key_query_shared_bottleneck`

Occurrences: 4

Context: ...nputs from the bottleneck transformation.         key_query_shared_bottleneck (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_mobilebert.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_mobilebert.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class M...

[View in documentation](configuration_mobilebert.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_mobilebert.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...configuration = model.config     ```     """      model_type = "mobilebert"      def __init__(         self,  ...

[View in documentation](configuration_mobilebert.py_docs.md)

### `no_norm`

Occurrences: 2

Context: ...malization_type (`str`, *optional*, defaults to `"no_norm"`):             The normalization type in MobileB...

[View in documentation](configuration_mobilebert.py_docs.md)

### `normalization_type`

Occurrences: 4

Context: ...):             Number of FFNs in a block.         normalization_type (`str`, *optional*, defaults to `"no_norm"`):    ...

[View in documentation](configuration_mobilebert.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_mobilebert.py_docs.md)

### `num_feedforward_networks`

Occurrences: 4

Context: ...ormation for query&key in the bottleneck.         num_feedforward_networks (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_mobilebert.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_mobilebert.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ... used by the layer normalization layers.          pad_token_id (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_mobilebert.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the `token_type_ids` passed when calling [`MobileBertModel`] or      ...

[View in documentation](configuration_mobilebert.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... head.      Examples:      ```python     >>> from transformers import MobileBertConfig, MobileBertModel      >>>...

[View in documentation](configuration_mobilebert.py_docs.md)

### `trigram_input`

Occurrences: 4

Context: ... dimension of the word embedding vectors.         trigram_input (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_mobilebert.py_docs.md)

### `true_hidden_size`

Occurrences: 2

Context: ...         if self.use_bottleneck:             self.true_hidden_size = intra_bottleneck_size         else:            ...

[View in documentation](configuration_mobilebert.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_mobilebert.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_mobilebert.py_docs.md)

### `use_bottleneck`

Occurrences: 5

Context: ...   Use a convolution of trigram as input.         use_bottleneck (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_mobilebert.py_docs.md)

### `use_bottleneck_attention`

Occurrences: 4

Context: ...         Size of bottleneck layer output.         use_bottleneck_attention (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_mobilebert.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_mobilebert.py_docs.md)

