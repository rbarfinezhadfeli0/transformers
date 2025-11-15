# Keywords: configuration_bloom.py

**File**: `src/transformers/models/bloom/configuration_bloom.py`
**Keywords extracted**: 34

---

## Keyword Index

### `BloomConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class BloomConfig(PreTrainedConfig):     """     This is the config...

[View in documentation](configuration_bloom.py_docs.md)

### `BloomModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`BloomModel`]. It is used to instantiate a Bloom     model ac...

[View in documentation](configuration_bloom.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...f-8 # Copyright 2022 the Big Science Workshop and HuggingFace Inc. team.  All rights reserved. # # Licensed und...

[View in documentation](configuration_bloom.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_bloom.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...  "num_attention_heads": "n_head",     }      def __init__(         self,         vocab_size=250880,        ...

[View in documentation](configuration_bloom.py_docs.md)

### `apply_residual_connection_post_layernorm`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         apply_residual_connection_post_layernorm (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_bloom.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...the dropout function on the bias dropout.         attention_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_bloom.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "num_hidden_layers": "n_layer",      ...

[View in documentation](configuration_bloom.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...lizer_range=0.02,         use_cache=True,         bos_token_id=1,         eos_token_id=2,         apply_residual...

[View in documentation](configuration_bloom.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...r the License. """Bloom configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_bloom.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ...  use_cache=True,         bos_token_id=1,         eos_token_id=2,         apply_residual_connection_post_layerno...

[View in documentation](configuration_bloom.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class BloomConfig(PreTrainedConfig): ...

[View in documentation](configuration_bloom.py_docs.md)

### `hidden_dropout`

Occurrences: 4

Context: ...as the residual in the transformer blocks         hidden_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_bloom.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...           `vocab_size` has been defined.         hidden_size (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_bloom.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...to use in the layer normalization layers.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_bloom.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented             by the `inputs_ids` passed when calling [`BloomModel`]. Check [this ...

[View in documentation](configuration_bloom.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...l.config     ```"""      model_type = "bloom"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {      ...

[View in documentation](configuration_bloom.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         layer_norm_epsilon (`float`, *optional*, defaults to 1e-5):         ...

[View in documentation](configuration_bloom.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class B...

[View in documentation](configuration_bloom.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "bloom"     keys_to_ignore_at_inference = ["pas...

[View in documentation](configuration_bloom.py_docs.md)

### `n_embed`

Occurrences: 5

Context: ... vocab_size         # Backward compatibility with n_embed kwarg         n_embed = kwargs.pop("n_embed", Non...

[View in documentation](configuration_bloom.py_docs.md)

### `n_head`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         n_head (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_bloom.py_docs.md)

### `n_layer`

Occurrences: 5

Context: ...lity of the embeddings and hidden states.         n_layer (`int`, *optional*, defaults to 2):             N...

[View in documentation](configuration_bloom.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...         "num_hidden_layers": "n_layer",         "num_attention_heads": "n_head",     }      def __init__(         self...

[View in documentation](configuration_bloom.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ..."past_key_values"]     attribute_map = {         "num_hidden_layers": "n_layer",         "num_attention_heads": "n_he...

[View in documentation](configuration_bloom.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...ype = "bloom"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "num_hidden_layer...

[View in documentation](configuration_bloom.py_docs.md)

### `pretraining_tp`

Occurrences: 4

Context: ...lues attentions (not used by all models).         pretraining_tp (`int`, *optional*, defaults to `1`):            ...

[View in documentation](configuration_bloom.py_docs.md)

### `slow_but_exact`

Occurrences: 5

Context: ... also that this is enabled only when             `slow_but_exact=True`.         slow_but_exact (`bool`, *optional*...

[View in documentation](configuration_bloom.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...            document](https://huggingface.co/docs/transformers/parallelism) to understand more about it. This va...

[View in documentation](configuration_bloom.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         app...

[View in documentation](configuration_bloom.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...opout rate applied to the attention probs         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_bloom.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 250880):         ...

[View in documentation](configuration_bloom.py_docs.md)

