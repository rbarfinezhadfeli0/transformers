# Keywords: configuration_opt.py

**File**: `src/transformers/models/opt/configuration_opt.py`
**Keywords extracted**: 34

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2022 The Metaseq Authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_opt.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...t`, *optional*, defaults to 0.0):             The LayerDrop probability. See the [LayerDrop paper](see https:...

[View in documentation](configuration_opt.py_docs.md)

### `OPTConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class OPTConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_opt.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_opt.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...gnore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_size=50272,         ...

[View in documentation](configuration_opt.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         activation_function (`str` or `function`, *optional*, defaults to `"r...

[View in documentation](configuration_opt.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_opt.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...  use_cache=True,         pad_token_id=1,         bos_token_id=2,         eos_token_id=2,         enable_bias=Tr...

[View in documentation](configuration_opt.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...e License. """OPT model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_opt.py_docs.md)

### `do_layer_norm_before`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         do_layer_norm_before (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_opt.py_docs.md)

### `enable_bias`

Occurrences: 4

Context: ...lues attentions (not used by all models).         enable_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_opt.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=1,         bos_token_id=2,         eos_token_id=2,         enable_bias=True,         layer_norm_e...

[View in documentation](configuration_opt.py_docs.md)

### `ffn_dim`

Occurrences: 4

Context: ...2):             Number of decoder layers.         ffn_dim (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_opt.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         max_position_embeddings ...

[View in documentation](configuration_opt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class OPTConfig(PreTrainedConfig):   ...

[View in documentation](configuration_opt.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...uts_ids` passed when calling [`OPTModel`]         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_opt.py_docs.md)

### `init_std`

Occurrences: 4

Context: ...1909.11556) for more             details.         init_std (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_opt.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`OPTModel`]         hidden_...

[View in documentation](configuration_opt.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...del.config     ```"""      model_type = "opt"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_opt.py_docs.md)

### `layer_norm_elementwise_affine`

Occurrences: 4

Context: ...ttention blocks should use the bias term.         layer_norm_elementwise_affine (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_opt.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class O...

[View in documentation](configuration_opt.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         max_position_embeddings (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_opt.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "opt"     keys_to_ignore_at_inference = ["past_...

[View in documentation](configuration_opt.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...ten named feed-forward) layer in decoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_opt.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...ality of the layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_opt.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...   init_std=0.02,         use_cache=True,         pad_token_id=1,         bos_token_id=2,         eos_token_id=2...

[View in documentation](configuration_opt.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ..._type = "opt"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_...

[View in documentation](configuration_opt.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...meters.      Example:      ```python     >>> from transformers import OPTConfig, OPTModel      >>> # Initializin...

[View in documentation](configuration_opt.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         use...

[View in documentation](configuration_opt.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_opt.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 50272):          ...

[View in documentation](configuration_opt.py_docs.md)

### `word_embed_proj_dim`

Occurrences: 6

Context: ...normalization before the attention block.         word_embed_proj_dim (`int`, *optional*):             `word_embed_proj...

[View in documentation](configuration_opt.py_docs.md)

