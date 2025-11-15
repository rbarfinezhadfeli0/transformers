# Keywords: configuration_led.py

**File**: `src/transformers/models/led/configuration_led.py`
**Keywords extracted**: 48

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...z Beltagy, Matthew E. Peters, Arman Cohan and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_led.py_docs.md)

### `LEDConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class LEDConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_led.py_docs.md)

### `LEDModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`LEDModel`]. It is used to instantiate an LED     model acc...

[View in documentation](configuration_led.py_docs.md)

### `LayerDrop`

Occurrences: 4

Context: ...t`, *optional*, defaults to 0.0):             The LayerDrop probability for the encoder. See the [LayerDrop p...

[View in documentation](configuration_led.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ... import Union  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_led.py_docs.md)

### `Union`

Occurrences: 2

Context: ..."""LED model configuration"""  from typing import Union  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_led.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...  "initializer_range": "init_std",     }      def __init__(         self,         vocab_size=50265,         ...

[View in documentation](configuration_led.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_led.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...ten named feed-forward) layer in decoder.         activation_function (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_led.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_led.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...eads",         "hidden_size": "d_model",         "attention_probs_dropout_prob": "attention_dropout",         "initializer_range...

[View in documentation](configuration_led.py_docs.md)

### `attention_window`

Occurrences: 3

Context: ...  bos_token_id=0,         eos_token_id=2,         attention_window: Union[list[int], int] = 512,         **kwargs,  ...

[View in documentation](configuration_led.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...del.config     ```"""      model_type = "led"     attribute_map = {         "num_attention_heads": "encoder_atten...

[View in documentation](configuration_led.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...fier_dropout=0.0,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         attention_wind...

[View in documentation](configuration_led.py_docs.md)

### `classifier_dropout`

Occurrences: 4

Context: ...vations inside the fully connected layer.         classifier_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_led.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...nfiguration"""  from typing import Union  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_led.py_docs.md)

### `d_model`

Occurrences: 5

Context: ...n calling [`LEDModel`] or [`TFLEDModel`].         d_model (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_led.py_docs.md)

### `decoder_attention_heads`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         decoder_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_led.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         decoder_ffn_dim (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_led.py_docs.md)

### `decoder_layerdrop`

Occurrences: 4

Context: ...1909.11556)             for more details.         decoder_layerdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_led.py_docs.md)

### `decoder_layers`

Occurrences: 4

Context: ...2):             Number of encoder layers.         decoder_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_led.py_docs.md)

### `decoder_start_token_id`

Occurrences: 3

Context: ...ation_dropout=0.0,         init_std=0.02,         decoder_start_token_id=2,         classifier_dropout=0.0,         pad_to...

[View in documentation](configuration_led.py_docs.md)

### `encoder_attention_heads`

Occurrences: 5

Context: ...2):             Number of decoder layers.         encoder_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_led.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 4

Context: ...ten named feed-forward) layer in decoder.         encoder_ffn_dim (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_led.py_docs.md)

### `encoder_layerdrop`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         encoder_layerdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_led.py_docs.md)

### `encoder_layers`

Occurrences: 5

Context: ...ality of the layers and the pooler layer.         encoder_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_led.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         attention_window: Union[list[int], int...

[View in documentation](configuration_led.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         dropout (`float`, *optio...

[View in documentation](configuration_led.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class LEDConfig(PreTrainedConfig):   ...

[View in documentation](configuration_led.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...ntion_heads": "encoder_attention_heads",         "hidden_size": "d_model",         "attention_probs_dropout_pro...

[View in documentation](configuration_led.py_docs.md)

### `init_std`

Occurrences: 5

Context: ...that the decoder might ever be used with.         init_std (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_led.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...robs_dropout_prob": "attention_dropout",         "initializer_range": "init_std",     }      def __init__(         se...

[View in documentation](configuration_led.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`LEDModel`] or [`TFLEDModel...

[View in documentation](configuration_led.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ...er_layerdrop=0.0,         use_cache=True,         is_encoder_decoder=True,         activation_function="gelu",        ...

[View in documentation](configuration_led.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class L...

[View in documentation](configuration_led.py_docs.md)

### `max_decoder_position_embeddings`

Occurrences: 4

Context: ...that the encoder might ever be used with.         max_decoder_position_embeddings (`int`, *optional*, defaults to 16384):          ...

[View in documentation](configuration_led.py_docs.md)

### `max_encoder_position_embeddings`

Occurrences: 4

Context: ...        The dropout ratio for classifier.         max_encoder_position_embeddings (`int`, *optional*, defaults to 16384):          ...

[View in documentation](configuration_led.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "led"     attribute_map = {         "num_attent...

[View in documentation](configuration_led.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...model_type = "led"     attribute_map = {         "num_attention_heads": "encoder_attention_heads",         "hidden_size...

[View in documentation](configuration_led.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...t         self.use_cache = use_cache         self.num_hidden_layers = encoder_layers         self.attention_window = ...

[View in documentation](configuration_led.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...ken_id=2,         classifier_dropout=0.0,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2...

[View in documentation](configuration_led.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...models)      Example:      ```python     >>> from transformers import LEDModel, LEDConfig      >>> # Initializin...

[View in documentation](configuration_led.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         enc...

[View in documentation](configuration_led.py_docs.md)

### `typing`

Occurrences: 1

Context: ... the License. """LED model configuration"""  from typing import Union  from ...configuration_utils import ...

[View in documentation](configuration_led.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...1909.11556)             for more details.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_led.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 50265):          ...

[View in documentation](configuration_led.py_docs.md)

