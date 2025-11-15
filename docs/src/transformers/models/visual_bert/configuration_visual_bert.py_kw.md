# Keywords: configuration_visual_bert.py

**File**: `src/transformers/models/visual_bert/configuration_visual_bert.py`
**Keywords extracted**: 37

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_visual_bert.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_visual_bert.py_docs.md)

### `VisualBertConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class VisualBertConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_visual_bert.py_docs.md)

### `VisualBertEmbeddings`

Occurrences: 1

Context: ...irectly concatenates the visual embeddings from [`VisualBertEmbeddings`] with text output from             transformers,...

[View in documentation](configuration_visual_bert.py_docs.md)

### `VisualBertModel`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`VisualBertModel`]. It is used to instantiate an     VisualBERT mo...

[View in documentation](configuration_visual_bert.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...  ```"""      model_type = "visual_bert"      def __init__(         self,         vocab_size=30522,         ...

[View in documentation](configuration_visual_bert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_visual_bert.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ..._initialize=True,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         **kwargs,     ...

[View in documentation](configuration_visual_bert.py_docs.md)

### `bypass_transformer`

Occurrences: 4

Context: ...n used by the layer normalization layers.         bypass_transformer (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_visual_bert.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...se. """VisualBERT model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_visual_bert.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         **kwargs,     ):         super().__ini...

[View in documentation](configuration_visual_bert.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...guration     >>> configuration = VisualBertConfig.from_pretrained("uclanlp/visualbert-vqa-coco-pre")      >>> # Ini...

[View in documentation](configuration_visual_bert.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_visual_bert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class VisualBertConfig(PreTrainedConf...

[View in documentation](configuration_visual_bert.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_visual_bert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_visual_bert.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...ethod of             [`VisualBertModel`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_visual_bert.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... passed when calling [`VisualBertModel`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_visual_bert.py_docs.md)

### `inputs_ids`

Occurrences: 2

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`VisualBertModel`]. Vocabul...

[View in documentation](configuration_visual_bert.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_visual_bert.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_visual_bert.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class V...

[View in documentation](configuration_visual_bert.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_visual_bert.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "visual_bert"      def __init__(         self, ...

[View in documentation](configuration_visual_bert.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_visual_bert.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...ual embeddings to be passed to the model.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_visual_bert.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...,         special_visual_initialize=True,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2...

[View in documentation](configuration_visual_bert.py_docs.md)

### `special_visual_initialize`

Occurrences: 4

Context: ...d then pass it to a self-attention layer.         special_visual_initialize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_visual_bert.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the `token_type_ids` passed when calling [`VisualBertModel`].        ...

[View in documentation](configuration_visual_bert.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ertEmbeddings`] with text output from             transformers, and then pass it to a self-attention layer.     ...

[View in documentation](configuration_visual_bert.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_visual_bert.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_visual_bert.py_docs.md)

### `visual_bert`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "visual_bert"      def __init__(         self,         vocab_s...

[View in documentation](configuration_visual_bert.py_docs.md)

### `visual_embedding_dim`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         visual_embedding_dim (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_visual_bert.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_visual_bert.py_docs.md)

