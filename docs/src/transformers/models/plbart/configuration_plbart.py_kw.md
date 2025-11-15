# Keywords: configuration_plbart.py

**File**: `src/transformers/models/plbart/configuration_plbart.py`
**Keywords extracted**: 46

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ..., UCLA NLP, The Facebook AI Research Team and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_plbart.py_docs.md)

### `LayerDrop`

Occurrences: 4

Context: ...t`, *optional*, defaults to 0.0):             The LayerDrop probability for the encoder. See the [LayerDrop p...

[View in documentation](configuration_plbart.py_docs.md)

### `PLBartConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class PLBartConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_plbart.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_plbart.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...  "initializer_range": "init_std",     }      def __init__(         self,         vocab_size=50005,         ...

[View in documentation](configuration_plbart.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_plbart.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...ten named feed-forward) layer in decoder.         activation_function (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_plbart.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_plbart.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "num_attention_heads": "encoder_atten...

[View in documentation](configuration_plbart.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...e_embedding=True,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         forced_eos_tok...

[View in documentation](configuration_plbart.py_docs.md)

### `classifier_dropout`

Occurrences: 4

Context: ...vations inside the fully connected layer.         classifier_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_plbart.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...icense. """PLBART model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_plbart.py_docs.md)

### `d_model`

Occurrences: 7

Context: ...ids` passed when calling [`PLBartModel`].         d_model (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_plbart.py_docs.md)

### `decoder_attention_heads`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         decoder_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_plbart.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         decoder_ffn_dim (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_plbart.py_docs.md)

### `decoder_layerdrop`

Occurrences: 4

Context: ...1909.11556)             for more details.         decoder_layerdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_plbart.py_docs.md)

### `decoder_layers`

Occurrences: 4

Context: ...6):             Number of encoder layers.         decoder_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](configuration_plbart.py_docs.md)

### `encoder_attention_heads`

Occurrences: 5

Context: ...6):             Number of decoder layers.         encoder_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_plbart.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 4

Context: ...ten named feed-forward) layer in decoder.         encoder_ffn_dim (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_plbart.py_docs.md)

### `encoder_layerdrop`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         encoder_layerdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_plbart.py_docs.md)

### `encoder_layers`

Occurrences: 5

Context: ...ality of the layers and the pooler layer.         encoder_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](configuration_plbart.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...x_length` is reached. Usually set to             `eos_token_id`.      Example:      ```python     >>> from trans...

[View in documentation](configuration_plbart.py_docs.md)

### `forced_eos_token_id`

Occurrences: 4

Context: ...alues attentions (not used by all models)         forced_eos_token_id (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_plbart.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         dropout (`float`, *optio...

[View in documentation](configuration_plbart.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class PLBartConfig(PreTrainedConfig):...

[View in documentation](configuration_plbart.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...ntion_heads": "encoder_attention_heads",         "hidden_size": "d_model",         "initializer_range": "init_s...

[View in documentation](configuration_plbart.py_docs.md)

### `init_std`

Occurrences: 5

Context: ...just in case (e.g., 512 or 1024 or 2048).         init_std (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_plbart.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...eads",         "hidden_size": "d_model",         "initializer_range": "init_std",     }      def __init__(         se...

[View in documentation](configuration_plbart.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`PLBartModel`].         d_m...

[View in documentation](configuration_plbart.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ...er_layerdrop=0.0,         use_cache=True,         is_encoder_decoder=True,         activation_function="gelu",        ...

[View in documentation](configuration_plbart.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ....config     ```"""      model_type = "plbart"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {      ...

[View in documentation](configuration_plbart.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class P...

[View in documentation](configuration_plbart.py_docs.md)

### `max_length`

Occurrences: 1

Context: ... token to force as the last generated token when `max_length` is reached. Usually set to             `eos_toke...

[View in documentation](configuration_plbart.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...        The dropout ratio for classifier.         max_position_embeddings (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_plbart.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "plbart"     keys_to_ignore_at_inference = ["pa...

[View in documentation](configuration_plbart.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ..."past_key_values"]     attribute_map = {         "num_attention_heads": "encoder_attention_heads",         "hidden_size...

[View in documentation](configuration_plbart.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...t         self.use_cache = use_cache         self.num_hidden_layers = encoder_layers         self.scale_embedding = s...

[View in documentation](configuration_plbart.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...ropout=0.0,         scale_embedding=True,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2...

[View in documentation](configuration_plbart.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...pe = "plbart"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "num_attention_he...

[View in documentation](configuration_plbart.py_docs.md)

### `scale_embedding`

Occurrences: 4

Context: ...1909.11556)             for more details.         scale_embedding (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_plbart.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...en_id`.      Example:      ```python     >>> from transformers import PLBartConfig, PLBartModel      >>> # Initi...

[View in documentation](configuration_plbart.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         enc...

[View in documentation](configuration_plbart.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...le embeddings by diving by sqrt(d_model).         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_plbart.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 50005):          ...

[View in documentation](configuration_plbart.py_docs.md)

