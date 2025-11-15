# Keywords: configuration_trocr.py

**File**: `src/transformers/models/trocr/configuration_trocr.py`
**Keywords extracted**: 40

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_trocr.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...t`, *optional*, defaults to 0.0):             The LayerDrop probability for the decoder. See the [LayerDrop p...

[View in documentation](configuration_trocr.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_trocr.py_docs.md)

### `TrOCRConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class TrOCRConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_trocr.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._hidden_layers": "decoder_layers",     }      def __init__(         self,         vocab_size=50265,         ...

[View in documentation](configuration_trocr.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_trocr.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...ten named feed-forward) layer in decoder.         activation_function (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_trocr.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...ted layers in the embeddings, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_trocr.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "num_attention_heads": "decoder_atten...

[View in documentation](configuration_trocr.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...m_embedding=True,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         **kwargs,     ...

[View in documentation](configuration_trocr.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...License. """TrOCR model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_trocr.py_docs.md)

### `d_model`

Occurrences: 6

Context: ...passed when calling [`TrOCRForCausalLM`].         d_model (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_trocr.py_docs.md)

### `decoder_attention_heads`

Occurrences: 5

Context: ...2):             Number of decoder layers.         decoder_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_trocr.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         decoder_ffn_dim (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_trocr.py_docs.md)

### `decoder_layerdrop`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         decoder_layerdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_trocr.py_docs.md)

### `decoder_layers`

Occurrences: 5

Context: ...ality of the layers and the pooler layer.         decoder_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_trocr.py_docs.md)

### `decoder_start_token_id`

Occurrences: 3

Context: ...pout=0.0,         activation_dropout=0.0,         decoder_start_token_id=2,         init_std=0.02,         decoder_layerdr...

[View in documentation](configuration_trocr.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         **kwargs,     ):         self.vocab_si...

[View in documentation](configuration_trocr.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`, `"relu"`,             `"silu"` and `"gelu_new"` are supported.         max_position_embeddings ...

[View in documentation](configuration_trocr.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class TrOCRConfig(PreTrainedConfig): ...

[View in documentation](configuration_trocr.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...ntion_heads": "decoder_attention_heads",         "hidden_size": "d_model",         "num_hidden_layers": "decode...

[View in documentation](configuration_trocr.py_docs.md)

### `init_std`

Occurrences: 4

Context: ...vations inside the fully connected layer.         init_std (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_trocr.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`TrOCRForCausalLM`].       ...

[View in documentation](configuration_trocr.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...l.config     ```"""      model_type = "trocr"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {      ...

[View in documentation](configuration_trocr.py_docs.md)

### `layernorm_embedding`

Occurrences: 4

Context: ...usoidal position embeddings will be used.         layernorm_embedding (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_trocr.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class T...

[View in documentation](configuration_trocr.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_trocr.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "trocr"     keys_to_ignore_at_inference = ["pas...

[View in documentation](configuration_trocr.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ..."past_key_values"]     attribute_map = {         "num_attention_heads": "decoder_attention_heads",         "hidden_size...

[View in documentation](configuration_trocr.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...eads",         "hidden_size": "d_model",         "num_hidden_layers": "decoder_layers",     }      def __init__(     ...

[View in documentation](configuration_trocr.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...s=True,         layernorm_embedding=True,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2...

[View in documentation](configuration_trocr.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...ype = "trocr"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "num_attention_he...

[View in documentation](configuration_trocr.py_docs.md)

### `scale_embedding`

Occurrences: 4

Context: ...lues attentions (not used by all models).         scale_embedding (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_trocr.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ddings.      Example:      ```python     >>> from transformers import TrOCRConfig, TrOCRForCausalLM      >>> # I...

[View in documentation](configuration_trocr.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         dec...

[View in documentation](configuration_trocr.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...1909.11556)             for more details.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_trocr.py_docs.md)

### `use_learned_position_embeddings`

Occurrences: 4

Context: ...ale the word embeddings by sqrt(d_model).         use_learned_position_embeddings (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_trocr.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 50265):          ...

[View in documentation](configuration_trocr.py_docs.md)

