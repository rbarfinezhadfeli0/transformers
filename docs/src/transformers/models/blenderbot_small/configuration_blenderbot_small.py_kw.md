# Keywords: configuration_blenderbot_small.py

**File**: `src/transformers/models/blenderbot_small/configuration_blenderbot_small.py`
**Keywords extracted**: 48

---

## Keyword Index

### `BlenderbotSmall`

Occurrences: 5

Context: ...rmissions and # limitations under the License. """BlenderbotSmall model configuration"""  from ...configuration_uti...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `BlenderbotSmallConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class BlenderbotSmallConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `BlenderbotSmallModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`BlenderbotSmallModel`]. It is used to instantiate     an BlenderbotSma...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2021 The Facebook, Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `LayerDrop`

Occurrences: 4

Context: ...t`, *optional*, defaults to 0.0):             The LayerDrop probability for the encoder. See the [LayerDrop p...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ention_heads", "hidden_size": "d_model"}      def __init__(         self,         vocab_size=50265,         ...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...ten named feed-forward) layer in decoder.         activation_function (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {"num_attention_heads": "encoder_attention_head...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `blenderbot_small`

Occurrences: 4

Context: ...tion to that of the BlenderbotSmall     [facebook/blenderbot_small-90M](https://huggingface.co/facebook/blenderbot_s...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ..._embedding=False,         pad_token_id=0,         bos_token_id=1,         eos_token_id=2,         forced_eos_tok...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...""BlenderbotSmall model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `d_model`

Occurrences: 7

Context: ...allModel`] or [`TFBlenderbotSmallModel`].         d_model (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `decoder_attention_heads`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         decoder_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         decoder_ffn_dim (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `decoder_layerdrop`

Occurrences: 4

Context: ...1909.11556)             for more details.         decoder_layerdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `decoder_layers`

Occurrences: 4

Context: ...8):             Number of encoder layers.         decoder_layers (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `decoder_start_token_id`

Occurrences: 3

Context: ...ation_dropout=0.0,         init_std=0.02,         decoder_start_token_id=1,         scale_embedding=False,         pad_tok...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `encoder_attention_heads`

Occurrences: 5

Context: ...8):             Number of decoder layers.         encoder_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 4

Context: ...ten named feed-forward) layer in decoder.         encoder_ffn_dim (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `encoder_layerdrop`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         encoder_layerdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `encoder_layers`

Occurrences: 5

Context: ...ality of the layers and the pooler layer.         encoder_layers (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...x_length` is reached. Usually set to             `eos_token_id`.      Example:      ```python     >>> from trans...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `forced_eos_token_id`

Occurrences: 4

Context: ...alues attentions (not used by all models)         forced_eos_token_id (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         dropout (`float`, *optio...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class BlenderbotSmallConfig(PreTraine...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...num_attention_heads": "encoder_attention_heads", "hidden_size": "d_model"}      def __init__(         self,    ...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `init_std`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         init_std (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be             represented by the `inputs_ids` passed when calling [`BlenderbotSmallModel`] or ...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ...er_layerdrop=0.0,         use_cache=True,         is_encoder_decoder=True,         activation_function="gelu",        ...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...  ```"""      model_type = "blenderbot-small"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {"num_a...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class B...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `max_length`

Occurrences: 1

Context: ... token to force as the last generated token when `max_length` is reached. Usually set to             `eos_toke...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...vations inside the fully connected layer.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "blenderbot-small"     keys_to_ignore_at_infere...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...rence = ["past_key_values"]     attribute_map = {"num_attention_heads": "encoder_attention_heads", "hidden_size": "d_mo...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...p         self.use_cache = use_cache         self.num_hidden_layers = encoder_layers         self.scale_embedding = s...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...oken_id=1,         scale_embedding=False,         pad_token_id=0,         bos_token_id=1,         eos_token_id=2...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...derbot-small"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {"num_attention_heads": "en...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `scale_embedding`

Occurrences: 4

Context: ...1909.11556)             for more details.         scale_embedding (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...en_id`.      Example:      ```python     >>> from transformers import BlenderbotSmallConfig, BlenderbotSmallMode...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         enc...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...le embeddings by diving by sqrt(d_model).         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_blenderbot_small.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 50265):          ...

[View in documentation](configuration_blenderbot_small.py_docs.md)

