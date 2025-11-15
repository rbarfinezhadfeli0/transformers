# Keywords: configuration_audioflamingo3.py

**File**: `src/transformers/models/audioflamingo3/configuration_audioflamingo3.py`
**Keywords extracted**: 42

---

## Keyword Index

### `AudioFlamingo3Config`

Occurrences: 4

Context: ...x_source_positions = max_source_positions   class AudioFlamingo3Config(PretrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `AudioFlamingo3EncoderConfig`

Occurrences: 10

Context: ...g   logger = logging.get_logger(__name__)   class AudioFlamingo3EncoderConfig(PretrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `AudioFlamingo3ForConditionalGeneration`

Occurrences: 3

Context: ...guration class to store the configuration of an [`AudioFlamingo3ForConditionalGeneration`]. It is used to instantiate an     AudioFlamingo...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `AutoConfig`

Occurrences: 3

Context: ...import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class A...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 5

Context: ...g from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2025 NVIDIA CORPORATION and the HuggingFace Inc. team. All rights # reserved. # # Licensed un...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...t`, *optional*, defaults to 0.0):             The LayerDrop probability for the encoder. See the [LayerDrop p...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `PretrainedConfig`

Occurrences: 7

Context: ... the License.  from ...configuration_utils import PretrainedConfig from ...utils import logging from ..auto import C...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `__init__`

Occurrences: 4

Context: ... "encoder_layerdrop": "layerdrop",     }      def __init__(         self,         num_mel_bins=128,         ...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...1909.11556)             for more details.         activation_function (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..."      model_type = "audioflamingo3_encoder"      attribute_map = {         "d_model": "hidden_size",         "en...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `audio_config`

Occurrences: 15

Context: ...Config`] for more information.      Args:         audio_config (`Union[AudioFlamingo3EncoderConfig, dict]`, *opt...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `audio_token_id`

Occurrences: 4

Context: ...bject or dictionary of the text backbone.         audio_token_id (`int`, *optional*, defaults to 151669):         ...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ons and # limitations under the License.  from ...configuration_utils import PretrainedConfig from ...utils import logg...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...lamingo3_encoder"      attribute_map = {         "d_model": "hidden_size",         "encoder_layers": "num_h...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...  "encoder_layers": "num_hidden_layers",         "encoder_attention_heads": "num_attention_heads",         "encoder_ffn_dim...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...attention_heads": "num_attention_heads",         "encoder_ffn_dim": "intermediate_size",         "encoder_layerdrop...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `encoder_layerdrop`

Occurrences: 1

Context: ... "encoder_ffn_dim": "intermediate_size",         "encoder_layerdrop": "layerdrop",     }      def __init__(         s...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...ap = {         "d_model": "hidden_size",         "encoder_layers": "num_hidden_layers",         "encoder_attention...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         hidden_size (`int`, *opt...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class AudioFlamingo3EncoderConfig(Pre...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ... `"silu"` and `"gelu_new"` are supported.         hidden_size (`int`, *optional*, defaults to 1280):           ...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...vations inside the fully connected layer.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 5120):           ...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PretrainedConfig from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   l...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `max_source_positions`

Occurrences: 4

Context: ...eddings by dividing by sqrt(hidden_size).         max_source_positions (`int`, *optional*, defaults to 1500):           ...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `model_type`

Occurrences: 8

Context: ... >>> configuration = model.config     ```"""      model_type = "audioflamingo3_encoder"      attribute_map = {...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...2):             Number of encoder layers.         num_attention_heads (`int`, *optional*, defaults to 20):             ...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `num_hidden_layers`

Occurrences: 7

Context: ...         `AudioFlamingo3Processor` class.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `num_mel_bins`

Occurrences: 4

Context: ...Config`] for more information.      Args:         num_mel_bins (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `projector_bias`

Occurrences: 4

Context: ...ctivation function used in the projector.         projector_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `projector_hidden_act`

Occurrences: 4

Context: ...o token index to encode the audio prompt.         projector_hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `scale_embedding`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         scale_embedding (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...    ```"""      model_type = "audioflamingo3"     sub_configs = {         "audio_config": AudioFlamingo3Encoder...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `text_config`

Occurrences: 15

Context: ...ject or dictionary of the audio backbone.         text_config (`Union[AutoConfig, dict]`, *optional*, defaults ...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...d with.      Example:      ```python     >>> from transformers import AudioFlamingo3EncoderConfig, AudioFlamingo...

[View in documentation](configuration_audioflamingo3.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         sca...

[View in documentation](configuration_audioflamingo3.py_docs.md)

