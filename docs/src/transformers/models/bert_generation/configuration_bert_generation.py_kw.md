# Keywords: configuration_bert_generation.py

**File**: `src/transformers/models/bert_generation/configuration_bert_generation.py`
**Keywords extracted**: 30

---

## Keyword Index

### `BertGeneration`

Occurrences: 5

Context: ...rmissions and # limitations under the License. """BertGeneration model configuration"""  from ...configuration_uti...

[View in documentation](configuration_bert_generation.py_docs.md)

### `BertGenerationConfig`

Occurrences: 4

Context: ...nfiguration_utils import PreTrainedConfig   class BertGenerationConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_bert_generation.py_docs.md)

### `BertGenerationEncoder`

Occurrences: 2

Context: ...>> from transformers import BertGenerationConfig, BertGenerationEncoder      >>> # Initializing a BertGeneration config  ...

[View in documentation](configuration_bert_generation.py_docs.md)

### `BertGenerationPreTrainedModel`

Occurrences: 1

Context: ...iguration class to store the configuration of a [`BertGenerationPreTrainedModel`]. It is used to     instantiate a BertGeneration...

[View in documentation](configuration_bert_generation.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... 2020 The Google AI Language Team Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](configuration_bert_generation.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig   class BertGenerationConfig(PreTrainedConfig):  ...

[View in documentation](configuration_bert_generation.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...`"""      model_type = "bert-generation"      def __init__(         self,         vocab_size=50358,         ...

[View in documentation](configuration_bert_generation.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_bert_generation.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...ults to 0):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 2):             B...

[View in documentation](configuration_bert_generation.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ..."""BertGeneration model configuration"""  from ...configuration_utils import PreTrainedConfig   class BertGenerationCon...

[View in documentation](configuration_bert_generation.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 1):             E...

[View in documentation](configuration_bert_generation.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_bert_generation.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_bert_generation.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_bert_generation.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...` passed when calling [`BertGeneration`].         hidden_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_bert_generation.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_bert_generation.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`BertGeneration`].         ...

[View in documentation](configuration_bert_generation.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_bert_generation.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.      Examples:      ```python     >>> from...

[View in documentation](configuration_bert_generation.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_bert_generation.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_bert_generation.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "bert-generation"      def __init__(         se...

[View in documentation](configuration_bert_generation.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_bert_generation.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_bert_generation.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...n used by the layer normalization layers.         pad_token_id (`int`, *optional*, defaults to 0):             P...

[View in documentation](configuration_bert_generation.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...True`.      Examples:      ```python     >>> from transformers import BertGenerationConfig, BertGenerationEncode...

[View in documentation](configuration_bert_generation.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_bert_generation.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...o 1):             End of stream token id.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_bert_generation.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 50358):          ...

[View in documentation](configuration_bert_generation.py_docs.md)

