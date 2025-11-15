# Keywords: configuration_qwen2_audio.py

**File**: `src/transformers/models/qwen2_audio/configuration_qwen2_audio.py`
**Keywords extracted**: 39

---

## Keyword Index

### `AutoConfig`

Occurrences: 5

Context: ...import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class Q...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 5

Context: ...g from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...esearch & University of Wisconsin-Madison and the HuggingFace Inc. team. All rights reserved. # Licensed under ...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...t`, *optional*, defaults to 0.0):             The LayerDrop probability for the encoder. See the [LayerDrop p...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `LlamaConfig`

Occurrences: 1

Context: ...nion[AutoConfig, dict]`, *optional*, defaults to `LlamaConfig`):             The config object or dictionary of...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `PreTrainedConfig`

Occurrences: 7

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ..auto import C...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `Qwen2AudioConfig`

Occurrences: 4

Context: ...x_source_positions = max_source_positions   class Qwen2AudioConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `Qwen2AudioEncoderConfig`

Occurrences: 7

Context: ...g   logger = logging.get_logger(__name__)   class Qwen2AudioEncoderConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `Qwen2AudioForConditionalGeneration`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`Qwen2AudioForConditionalGeneration`]. It is used to instantiate an     Qwen2-Audio m...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...      model_type = "qwen2_audio_encoder"      def __init__(         self,         num_mel_bins=128,         ...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `activation_function`

Occurrences: 5

Context: ...ut ratio for the attention probabilities.         activation_function (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...ig     ```"""      model_type = "qwen2_audio"     attribute_map = {         "audio_token_id": "audio_token_index"...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `audio_config`

Occurrences: 15

Context: ...Config`] for more information.      Args:         audio_config (`Union[AutoConfig, dict]`,  *optional*, defaults...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `audio_token_id`

Occurrences: 1

Context: ...pe = "qwen2_audio"     attribute_map = {         "audio_token_id": "audio_token_index",     }     sub_configs = {"...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `audio_token_index`

Occurrences: 5

Context: ...bject or dictionary of the text backbone.         audio_token_index (`int`, *optional*, defaults to 151646):         ...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...se. """Qwen2Audio model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `d_model`

Occurrences: 7

Context: ...1909.11556)             for more details.         d_model (`int`, *optional*, defaults to 1280):           ...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `encoder_attention_heads`

Occurrences: 5

Context: ...2):             Number of encoder layers.         encoder_attention_heads (`int`, *optional*, defaults to 20):             ...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 5

Context: ...tention layer in the Transformer encoder.         encoder_ffn_dim (`int`, *optional*, defaults to 5120):           ...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `encoder_layerdrop`

Occurrences: 5

Context: ...ten named feed-forward) layer in encoder.         encoder_layerdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `encoder_layers`

Occurrences: 6

Context: ...             `Qwen2AudioProcessor` class.         encoder_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         activation_dropout (`flo...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class Qwen2AudioEncoderConfig(PreTrai...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...le embeddings by diving by sqrt(d_model).         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   l...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `max_source_positions`

Occurrences: 5

Context: ...zer for initializing all weight matrices.         max_source_positions (`int`, *optional*, defaults to 1500):           ...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `model_type`

Occurrences: 8

Context: ... >>> configuration = model.config     ```"""      model_type = "qwen2_audio_encoder"      def __init__(       ...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...ncoder_layerdrop = encoder_layerdrop         self.num_hidden_layers = encoder_layers         self.initializer_range =...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `num_mel_bins`

Occurrences: 5

Context: ...Config`] for more information.      Args:         num_mel_bins (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `scale_embedding`

Occurrences: 5

Context: ...vations inside the fully connected layer.         scale_embedding (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ... "audio_token_id": "audio_token_index",     }     sub_configs = {"text_config": AutoConfig, "audio_config": Aut...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `text_config`

Occurrences: 15

Context: ...ject or dictionary of the audio backbone.         text_config (`Union[AutoConfig, dict]`, *optional*, defaults ...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...d with.      Example:      ```python     >>> from transformers import Qwen2AudioEncoderConfig, Qwen2AudioEncoder...

[View in documentation](configuration_qwen2_audio.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         max...

[View in documentation](configuration_qwen2_audio.py_docs.md)

