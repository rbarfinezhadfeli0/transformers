# Keywords: configuration_roc_bert.py

**File**: `src/transformers/models/roc_bert/configuration_roc_bert.py`
**Keywords extracted**: 46

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 WeChatAI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_roc_bert.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_roc_bert.py_docs.md)

### `RoCBertConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class RoCBertConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_roc_bert.py_docs.md)

### `RoCBertModel`

Occurrences: 7

Context: ...iguration class to store the configuration of a [`RoCBertModel`]. It is used to instantiate a     RoCBert model ...

[View in documentation](configuration_roc_bert.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...     ```"""      model_type = "roc_bert"      def __init__(         self,         vocab_size=30522,         ...

[View in documentation](configuration_roc_bert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_roc_bert.py_docs.md)

### `classifier_dropout`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         classifier_dropout (`float`, *optional*):             The dropout ra...

[View in documentation](configuration_roc_bert.py_docs.md)

### `concat_input`

Occurrences: 4

Context: ...ds` passed when calling [`RoCBertModel`].         concat_input (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_roc_bert.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...cense. """RoCBert model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_roc_bert.py_docs.md)

### `enable_pronunciation`

Occurrences: 4

Context: ...ropout ratio for the classification head.         enable_pronunciation (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_roc_bert.py_docs.md)

### `enable_shape`

Occurrences: 4

Context: ...el use pronunciation embed when training.         enable_shape (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_roc_bert.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_roc_bert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class RoCBertConfig(PreTrainedConfig)...

[View in documentation](configuration_roc_bert.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_roc_bert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_roc_bert.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...ds` passed when calling [`RoCBertModel`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_roc_bert.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ds` passed when calling [`RoCBertModel`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_roc_bert.py_docs.md)

### `input_pronunciation_ids`

Occurrences: 1

Context: ...okens that can be             represented by the `input_pronunciation_ids` passed when calling [`RoCBertModel`].         sh...

[View in documentation](configuration_roc_bert.py_docs.md)

### `input_shape_ids`

Occurrences: 1

Context: ...okens that can be represented             by the `input_shape_ids` passed when calling [`RoCBertModel`].         co...

[View in documentation](configuration_roc_bert.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`RoCBertModel`].         hi...

[View in documentation](configuration_roc_bert.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_roc_bert.py_docs.md)

### `is_decoder`

Occurrences: 2

Context: ...n used by the layer normalization layers.         is_decoder (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_roc_bert.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_roc_bert.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class R...

[View in documentation](configuration_roc_bert.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_roc_bert.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "roc_bert"      def __init__(         self,    ...

[View in documentation](configuration_roc_bert.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_roc_bert.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_roc_bert.py_docs.md)

### `output_embed`

Occurrences: 2

Context: ...and word_embed, if the value is true,             output_embed = torch.cat((word_embed, shape_embed, pronunciati...

[View in documentation](configuration_roc_bert.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...r_norm_eps=1e-12,         use_cache=True,         pad_token_id=0,         classifier_dropout=None,         enabl...

[View in documentation](configuration_roc_bert.py_docs.md)

### `pronunciation_embed`

Occurrences: 4

Context: ...*, defaults to 768):             Dimension of the pronunciation_embed.         pronunciation_vocab_size (`int`, *option...

[View in documentation](configuration_roc_bert.py_docs.md)

### `pronunciation_embed_dim`

Occurrences: 4

Context: ... the model use shape embed when training.         pronunciation_embed_dim (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_roc_bert.py_docs.md)

### `pronunciation_vocab_size`

Occurrences: 4

Context: ...    Dimension of the pronunciation_embed.         pronunciation_vocab_size (`int`, *optional*, defaults to 910):            ...

[View in documentation](configuration_roc_bert.py_docs.md)

### `roc_bert`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "roc_bert"      def __init__(         self,         vocab_s...

[View in documentation](configuration_roc_bert.py_docs.md)

### `shape_embed`

Occurrences: 4

Context: ...*, defaults to 512):             Dimension of the shape_embed.         shape_vocab_size (`int`, *optional*, def...

[View in documentation](configuration_roc_bert.py_docs.md)

### `shape_embed_dim`

Occurrences: 4

Context: ...ds` passed when calling [`RoCBertModel`].         shape_embed_dim (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_roc_bert.py_docs.md)

### `shape_vocab_size`

Occurrences: 4

Context: ...            Dimension of the shape_embed.         shape_vocab_size (`int`, *optional*, defaults to 24858):          ...

[View in documentation](configuration_roc_bert.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the `token_type_ids` passed when calling [`RoCBertModel`].         in...

[View in documentation](configuration_roc_bert.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... / 3         Example:      ```python     >>> from transformers import RoCBertModel, RoCBertConfig      >>> # Ini...

[View in documentation](configuration_roc_bert.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_roc_bert.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_roc_bert.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...`False`, the model is used as an encoder.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_roc_bert.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_roc_bert.py_docs.md)

### `word_embed`

Occurrences: 3

Context: ... merging the shape_embed, pronunciation_embed and word_embed, if the value is true,             output_embed =...

[View in documentation](configuration_roc_bert.py_docs.md)

