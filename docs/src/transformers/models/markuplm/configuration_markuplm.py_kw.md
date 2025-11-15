# Keywords: configuration_markuplm.py

**File**: `src/transformers/models/markuplm/configuration_markuplm.py`
**Keywords extracted**: 41

---

## Keyword Index

### `BertConfig`

Occurrences: 2

Context: ...ecture.      Configuration objects inherit from [`BertConfig`] and can be used to control the model outputs. R...

[View in documentation](configuration_markuplm.py_docs.md)

### `MarkupLMConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class MarkupLMConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_markuplm.py_docs.md)

### `MarkupLMModel`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`MarkupLMModel`]. It is used to instantiate a     MarkupLM model...

[View in documentation](configuration_markuplm.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_markuplm.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...     ```"""      model_type = "markuplm"      def __init__(         self,         vocab_size=30522,         ...

[View in documentation](configuration_markuplm.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_markuplm.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...r_norm_eps=1e-12,         pad_token_id=0,         bos_token_id=0,         eos_token_id=2,         max_xpath_tag_...

[View in documentation](configuration_markuplm.py_docs.md)

### `classifier_dropout`

Occurrences: 3

Context: ...    max_depth=50,         use_cache=True,         classifier_dropout=None,         **kwargs,     ):         super().__...

[View in documentation](configuration_markuplm.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ense. """MarkupLM model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_markuplm.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=0,         bos_token_id=0,         eos_token_id=2,         max_xpath_tag_unit_embeddings=256,    ...

[View in documentation](configuration_markuplm.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_markuplm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class MarkupLMConfig(PreTrainedConfig...

[View in documentation](configuration_markuplm.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_markuplm.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_markuplm.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ... the forward method of [`MarkupLMModel`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_markuplm.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ..._type_ids` passed into [`MarkupLMModel`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_markuplm.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             *inputs_ids* passed to the forward method of [`MarkupLMModel`...

[View in documentation](configuration_markuplm.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_markuplm.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_markuplm.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class M...

[View in documentation](configuration_markuplm.py_docs.md)

### `max_depth`

Occurrences: 4

Context: ...     (50*xpath_tag_unit_hidden_size)-dim.         max_depth (`int`, *optional*, defaults to 50):             ...

[View in documentation](configuration_markuplm.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_markuplm.py_docs.md)

### `max_tree_id_unit_embeddings`

Occurrences: 1

Context: ...n used by the layer normalization layers.         max_tree_id_unit_embeddings (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_markuplm.py_docs.md)

### `max_xpath_subs_unit_embeddings`

Occurrences: 4

Context: ...rge             just in case (e.g., 256).         max_xpath_subs_unit_embeddings (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_markuplm.py_docs.md)

### `max_xpath_tag_unit_embeddings`

Occurrences: 4

Context: ...ge             just in case (e.g., 1024).         max_xpath_tag_unit_embeddings (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_markuplm.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "markuplm"      def __init__(         self,    ...

[View in documentation](configuration_markuplm.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_markuplm.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_markuplm.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...range=0.02,         layer_norm_eps=1e-12,         pad_token_id=0,         bos_token_id=0,         eos_token_id=2...

[View in documentation](configuration_markuplm.py_docs.md)

### `subs_pad_id`

Occurrences: 4

Context: ...d of the padding token in the xpath tags.         subs_pad_id (`int`, *optional*, defaults to 1001):           ...

[View in documentation](configuration_markuplm.py_docs.md)

### `tag_pad_id`

Occurrences: 4

Context: ...         large just in case (e.g., 1024).         tag_pad_id (`int`, *optional*, defaults to 216):            ...

[View in documentation](configuration_markuplm.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the `token_type_ids` passed into [`MarkupLMModel`].         initializ...

[View in documentation](configuration_markuplm.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...xpath.      Examples:      ```python     >>> from transformers import MarkupLMModel, MarkupLMConfig      >>> # I...

[View in documentation](configuration_markuplm.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_markuplm.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_markuplm.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...nit_hidden_size=32,         max_depth=50,         use_cache=True,         classifier_dropout=None,         **...

[View in documentation](configuration_markuplm.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_markuplm.py_docs.md)

### `xpath_tag_unit_hidden_size`

Occurrences: 2

Context: ...he padding token in the xpath subscripts.         xpath_tag_unit_hidden_size (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_markuplm.py_docs.md)

### `xpath_unit_hidden_size`

Occurrences: 3

Context: ...tag_pad_id=216,         subs_pad_id=1001,         xpath_unit_hidden_size=32,         max_depth=50,         use_cache=True,...

[View in documentation](configuration_markuplm.py_docs.md)

