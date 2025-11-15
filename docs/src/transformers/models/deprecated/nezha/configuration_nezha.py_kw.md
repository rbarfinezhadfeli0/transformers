# Keywords: configuration_nezha.py

**File**: `src/transformers/models/deprecated/nezha/configuration_nezha.py`
**Keywords extracted**: 29

---

## Keyword Index

### `NezhaConfig`

Occurrences: 4

Context: ...from .... import PreTrainedConfig   class NezhaConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_nezha.py_docs.md)

### `NezhaModel`

Occurrences: 5

Context: ...guration class to store the configuration of an [`NezhaModel`]. It is used to instantiate an Nezha     model a...

[View in documentation](configuration_nezha.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...from .... import PreTrainedConfig   class NezhaConfig(PreTrainedConfig):     r"""  ...

[View in documentation](configuration_nezha.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...fig     ```"""      model_type = "nezha"      def __init__(         self,         vocab_size=21128,         ...

[View in documentation](configuration_nezha.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, optional, defaults to 0.1):            ...

[View in documentation](configuration_nezha.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...fier_dropout=0.1,         pad_token_id=0,         bos_token_id=2,         eos_token_id=3,         use_cache=True...

[View in documentation](configuration_nezha.py_docs.md)

### `classifier_dropout`

Occurrences: 4

Context: ...n used by the layer normalization layers.         classifier_dropout (`float`, optional, defaults to 0.1):            ...

[View in documentation](configuration_nezha.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=0,         bos_token_id=2,         eos_token_id=3,         use_cache=True,         **kwargs,     ...

[View in documentation](configuration_nezha.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, optional, defaults to "gelu...

[View in documentation](configuration_nezha.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...ion or string) in the encoder and pooler.         hidden_dropout_prob (`float`, optional, defaults to 0.1):            ...

[View in documentation](configuration_nezha.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ... to the forward method of [`NezhaModel`].         hidden_size (`int`, optional, defaults to 768):             D...

[View in documentation](configuration_nezha.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ken_type_ids* passed into [`NezhaModel`].         initializer_range (`float`, optional, defaults to 0.02):           ...

[View in documentation](configuration_nezha.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             *inputs_ids* passed to the forward method of [`NezhaModel`]. ...

[View in documentation](configuration_nezha.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, optional, defaults to 3072):             ...

[View in documentation](configuration_nezha.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...e dropout ratio for attached classifiers.         is_decoder (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_nezha.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, optional, defaults to 1e-12):          ...

[View in documentation](configuration_nezha.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, optional, defaults to 512):             T...

[View in documentation](configuration_nezha.py_docs.md)

### `max_relative_position`

Occurrences: 3

Context: ...0.1,         max_position_embeddings=512,         max_relative_position=64,         type_vocab_size=2,         initialize...

[View in documentation](configuration_nezha.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "nezha"      def __init__(         self,       ...

[View in documentation](configuration_nezha.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, optional, defaults to 12):             Nu...

[View in documentation](configuration_nezha.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, optional, defaults to 12):             Nu...

[View in documentation](configuration_nezha.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...ps=1e-12,         classifier_dropout=0.1,         pad_token_id=0,         bos_token_id=2,         eos_token_id=3...

[View in documentation](configuration_nezha.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the *token_type_ids* passed into [`NezhaModel`].         initializer_...

[View in documentation](configuration_nezha.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ncoder.      Example:      ```python     >>> from transformers import NezhaConfig, NezhaModel      >>> # Initial...

[View in documentation](configuration_nezha.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_nezha.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...             (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, optional, defaults to 2):             The...

[View in documentation](configuration_nezha.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...  bos_token_id=2,         eos_token_id=3,         use_cache=True,         **kwargs,     ):         super().__...

[View in documentation](configuration_nezha.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, optional, defaults to 21128):            ...

[View in documentation](configuration_nezha.py_docs.md)

