# Keywords: configuration_convbert.py

**File**: `src/transformers/models/convbert/configuration_convbert.py`
**Keywords extracted**: 38

---

## Keyword Index

### `ConvBert`

Occurrences: 1

Context: ...he number of groups for grouped linear layers for ConvBert model         conv_kernel_size (`int`, *optional*...

[View in documentation](configuration_convbert.py_docs.md)

### `ConvBertConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class ConvBertConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_convbert.py_docs.md)

### `ConvBertModel`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`ConvBertModel`]. It is used to instantiate an     ConvBERT mode...

[View in documentation](configuration_convbert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright The HuggingFace team. All rights reserved. # # Licensed under the...

[View in documentation](configuration_convbert.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_convbert.py_docs.md)

### `YituTech`

Occurrences: 2

Context: ...imilar configuration to that of the ConvBERT     [YituTech/conv-bert-base](https://huggingface.co/YituTech/c...

[View in documentation](configuration_convbert.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...     ```"""      model_type = "convbert"      def __init__(         self,         vocab_size=30522,         ...

[View in documentation](configuration_convbert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_convbert.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...r_norm_eps=1e-12,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         embedding_size...

[View in documentation](configuration_convbert.py_docs.md)

### `classifier_dropout`

Occurrences: 4

Context: ...    The size of the convolutional kernel.         classifier_dropout (`float`, *optional*):             The dropout ra...

[View in documentation](configuration_convbert.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ense. """ConvBERT model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_convbert.py_docs.md)

### `conv_kernel_size`

Occurrences: 4

Context: ... grouped linear layers for ConvBert model         conv_kernel_size (`int`, *optional*, defaults to 9):             T...

[View in documentation](configuration_convbert.py_docs.md)

### `embedding_size`

Occurrences: 3

Context: ...  bos_token_id=0,         eos_token_id=2,         embedding_size=768,         head_ratio=2,         conv_kernel_si...

[View in documentation](configuration_convbert.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         embedding_size=768,         head_ratio...

[View in documentation](configuration_convbert.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_convbert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class ConvBertConfig(PreTrainedConfig...

[View in documentation](configuration_convbert.py_docs.md)

### `head_ratio`

Occurrences: 4

Context: ...n used by the layer normalization layers.         head_ratio (`int`, *optional*, defaults to 2):             R...

[View in documentation](configuration_convbert.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_convbert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_convbert.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...[`ConvBertModel`] or [`TFConvBertModel`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_convbert.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...[`ConvBertModel`] or [`TFConvBertModel`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_convbert.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`ConvBertModel`] or [`TFCon...

[View in documentation](configuration_convbert.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_convbert.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_convbert.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class C...

[View in documentation](configuration_convbert.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_convbert.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "convbert"      def __init__(         self,    ...

[View in documentation](configuration_convbert.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_convbert.py_docs.md)

### `num_groups`

Occurrences: 4

Context: ... to reduce the number of attention heads.         num_groups (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_convbert.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_convbert.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...range=0.02,         layer_norm_eps=1e-12,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2...

[View in documentation](configuration_convbert.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the `token_type_ids` passed when calling [`ConvBertModel`] or [`TFCon...

[View in documentation](configuration_convbert.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...n head.      Example:      ```python     >>> from transformers import ConvBertConfig, ConvBertModel      >>> # I...

[View in documentation](configuration_convbert.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_convbert.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_convbert.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_convbert.py_docs.md)

