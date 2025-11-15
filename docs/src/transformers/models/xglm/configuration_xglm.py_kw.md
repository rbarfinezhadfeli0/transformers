# Keywords: configuration_xglm.py

**File**: `src/transformers/models/xglm/configuration_xglm.py`
**Keywords extracted**: 38

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_xglm.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...t`, *optional*, defaults to 0.0):             The LayerDrop probability for the encoder. See the [LayerDrop p...

[View in documentation](configuration_xglm.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_xglm.py_docs.md)

### `XGLMConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class XGLMConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_xglm.py_docs.md)

### `XGLMModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`XGLMModel`]. It is used to instantiate an XGLM     model ac...

[View in documentation](configuration_xglm.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..."num_hidden_layers": "num_layers",     }      def __init__(         self,         vocab_size=256008,        ...

[View in documentation](configuration_xglm.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_xglm.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         activation_function (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_xglm.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... in the embeddings, dencoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_xglm.py_docs.md)

### `attention_heads`

Occurrences: 5

Context: ...ber of hidden layers Transformer decoder.         attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_xglm.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...to_ignore_at_inference = ["past_key_values"]      attribute_map = {         "num_attention_heads": "attention_hea...

[View in documentation](configuration_xglm.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...start_token_id=2,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         **kwargs,     ...

[View in documentation](configuration_xglm.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... License. """XGLM model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_xglm.py_docs.md)

### `d_model`

Occurrences: 7

Context: ...just in case (e.g., 512 or 1024 or 2048).         d_model (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_xglm.py_docs.md)

### `decoder_start_token_id`

Occurrences: 3

Context: ...e_embedding=True,         use_cache=True,         decoder_start_token_id=2,         pad_token_id=1,         bos_token_id=0...

[View in documentation](configuration_xglm.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         **kwargs,     ):         self.vocab_si...

[View in documentation](configuration_xglm.py_docs.md)

### `ffn_dim`

Occurrences: 4

Context: ...nsion of the layers and the pooler layer.         ffn_dim (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_xglm.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         dropout (`float`, *optio...

[View in documentation](configuration_xglm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class XGLMConfig(PreTrainedConfig):  ...

[View in documentation](configuration_xglm.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...num_attention_heads": "attention_heads",         "hidden_size": "d_model",         "num_hidden_layers": "num_la...

[View in documentation](configuration_xglm.py_docs.md)

### `init_std`

Occurrences: 4

Context: ...1909.11556)             for more details.         init_std (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_xglm.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`XGLMModel`].         max_p...

[View in documentation](configuration_xglm.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...el.config     ```"""      model_type = "xglm"     keys_to_ignore_at_inference = ["past_key_values"]      attribute_map = {     ...

[View in documentation](configuration_xglm.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class X...

[View in documentation](configuration_xglm.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...s_ids` passed when calling [`XGLMModel`].         max_position_embeddings (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_xglm.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "xglm"     keys_to_ignore_at_inference = ["past...

[View in documentation](configuration_xglm.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...past_key_values"]      attribute_map = {         "num_attention_heads": "attention_heads",         "hidden_size": "d_mo...

[View in documentation](configuration_xglm.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...eads",         "hidden_size": "d_model",         "num_hidden_layers": "num_layers",     }      def __init__(         ...

[View in documentation](configuration_xglm.py_docs.md)

### `num_layers`

Occurrences: 5

Context: ...ten named feed-forward) layer in decoder.         num_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_xglm.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...e=True,         decoder_start_token_id=2,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2...

[View in documentation](configuration_xglm.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...type = "xglm"     keys_to_ignore_at_inference = ["past_key_values"]      attribute_map = {         "num_attention_h...

[View in documentation](configuration_xglm.py_docs.md)

### `scale_embedding`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         scale_embedding (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_xglm.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...odels).      Example:      ```python     >>> from transformers import XGLMModel, XGLMConfig      >>> # Initializ...

[View in documentation](configuration_xglm.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         sca...

[View in documentation](configuration_xglm.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...le embeddings by diving by sqrt(d_model).         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_xglm.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 256008):         ...

[View in documentation](configuration_xglm.py_docs.md)

