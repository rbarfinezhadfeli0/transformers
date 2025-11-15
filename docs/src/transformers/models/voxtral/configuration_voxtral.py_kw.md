# Keywords: configuration_voxtral.py

**File**: `src/transformers/models/voxtral/configuration_voxtral.py`
**Keywords extracted**: 47

---

## Keyword Index

### `AutoConfig`

Occurrences: 5

Context: ...eTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   class VoxtralEncoderConfig(PreTrainedConfig):  ...

[View in documentation](configuration_voxtral.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 5

Context: ..._utils import PreTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   class VoxtralEncoderConfig(PreTrain...

[View in documentation](configuration_voxtral.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_voxtral.py_docs.md)

### `PreTrainedConfig`

Occurrences: 7

Context: ... the License.  from ...configuration_utils import PreTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   c...

[View in documentation](configuration_voxtral.py_docs.md)

### `Qwen2`

Occurrences: 1

Context: ...e to use Whisper with modular (here actually from Qwen2-Audio and copied from).         # After a future ...

[View in documentation](configuration_voxtral.py_docs.md)

### `VoxtralConfig`

Occurrences: 4

Context: ...elf.attention_dropout = attention_dropout   class VoxtralConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_voxtral.py_docs.md)

### `VoxtralEncoder`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`VoxtralEncoder`]. It is used to instantiate a     Voxtral audio ...

[View in documentation](configuration_voxtral.py_docs.md)

### `VoxtralEncoderConfig`

Occurrences: 5

Context: ... ..auto import CONFIG_MAPPING, AutoConfig   class VoxtralEncoderConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_voxtral.py_docs.md)

### `VoxtralForConditionalGeneration`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`VoxtralForConditionalGeneration`]. It is used to instantiate an     Voxtral model...

[View in documentation](configuration_voxtral.py_docs.md)

### `VoxtralProcessor`

Occurrences: 1

Context: ... correspond to the value used in the             `VoxtralProcessor` class.         max_source_positions (`int`, *opt...

[View in documentation](configuration_voxtral.py_docs.md)

### `__init__`

Occurrences: 4

Context: ... "encoder_layerdrop": "layerdrop",     }      def __init__(         self,         vocab_size=51866,         ...

[View in documentation](configuration_voxtral.py_docs.md)

### `activation_dropout`

Occurrences: 1

Context: ...t = 0.0         self.layerdrop = 0.0         self.activation_dropout = 0.0          self.attention_dropout = attention...

[View in documentation](configuration_voxtral.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...by dividing by sqrt(hidden_size) if True.         activation_function (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_voxtral.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_voxtral.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...  ```"""      model_type = "voxtral_encoder"      attribute_map = {         "d_model": "hidden_size",         "en...

[View in documentation](configuration_voxtral.py_docs.md)

### `audio_config`

Occurrences: 13

Context: ...Config`] for more information.      Args:         audio_config (`Union[AutoConfig, dict]`, *optional*):         ...

[View in documentation](configuration_voxtral.py_docs.md)

### `audio_token_id`

Occurrences: 5

Context: ...g object or dictionary of the text model.         audio_token_id (`int`, *optional*):             The image token ...

[View in documentation](configuration_voxtral.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ons and # limitations under the License.  from ...configuration_utils import PreTrainedConfig from ..auto import CONFIG...

[View in documentation](configuration_voxtral.py_docs.md)

### `d_model`

Occurrences: 1

Context: ..."voxtral_encoder"      attribute_map = {         "d_model": "hidden_size",         "encoder_layers": "num_h...

[View in documentation](configuration_voxtral.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...  "encoder_layers": "num_hidden_layers",         "encoder_attention_heads": "num_attention_heads",         "encoder_ffn_dim...

[View in documentation](configuration_voxtral.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...attention_heads": "num_attention_heads",         "encoder_ffn_dim": "intermediate_size",         "encoder_layerdrop...

[View in documentation](configuration_voxtral.py_docs.md)

### `encoder_layerdrop`

Occurrences: 1

Context: ... "encoder_ffn_dim": "intermediate_size",         "encoder_layerdrop": "layerdrop",     }      def __init__(         s...

[View in documentation](configuration_voxtral.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...ap = {         "d_model": "hidden_size",         "encoder_layers": "num_hidden_layers",         "encoder_attention...

[View in documentation](configuration_voxtral.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ...True,         "rope_theta": 100000000.0,         "head_dim": 128,     }      def __init__(         self,    ...

[View in documentation](configuration_voxtral.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ...            Vocabulary size of the model.         hidden_size (`int`, *optional*, defaults to 1280):           ...

[View in documentation](configuration_voxtral.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_voxtral.py_docs.md)

### `intermediate_size`

Occurrences: 6

Context: ...nsionality of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 5120):           ...

[View in documentation](configuration_voxtral.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...": 30,         "num_key_value_heads": 8,         "max_position_embeddings": 131072,         "rms_norm_eps": 1e-05,         ...

[View in documentation](configuration_voxtral.py_docs.md)

### `max_source_positions`

Occurrences: 4

Context: ...the             `VoxtralProcessor` class.         max_source_positions (`int`, *optional*, defaults to 1500):           ...

[View in documentation](configuration_voxtral.py_docs.md)

### `model_type`

Occurrences: 8

Context: ... >>> configuration = model.config     ```"""      model_type = "voxtral_encoder"      attribute_map = {       ...

[View in documentation](configuration_voxtral.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 20):             ...

[View in documentation](configuration_voxtral.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_voxtral.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...: 8192,         "num_hidden_layers": 30,         "num_key_value_heads": 8,         "max_position_embeddings": 131072,  ...

[View in documentation](configuration_voxtral.py_docs.md)

### `num_mel_bins`

Occurrences: 4

Context: ...he encoder and pooler. If string, "gelu",         num_mel_bins (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_voxtral.py_docs.md)

### `projector_hidden_act`

Occurrences: 5

Context: ...e token index to encode the image prompt.         projector_hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_voxtral.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...      "max_position_embeddings": 131072,         "rms_norm_eps": 1e-05,         "use_cache": True,         "rope...

[View in documentation](configuration_voxtral.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ..._eps": 1e-05,         "use_cache": True,         "rope_theta": 100000000.0,         "head_dim": 128,     }    ...

[View in documentation](configuration_voxtral.py_docs.md)

### `scale_embedding`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         scale_embedding (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_voxtral.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...config     ```"""      model_type = "voxtral"     sub_configs = {"text_config": AutoConfig, "audio_config": Aut...

[View in documentation](configuration_voxtral.py_docs.md)

### `text_config`

Occurrences: 15

Context: ...bject or dictionary of the audio encoder.         text_config (`Union[AutoConfig, dict]`, *optional*):         ...

[View in documentation](configuration_voxtral.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ention probabilities.      ```python     >>> from transformers import VoxtralEncoderConfig, VoxtralEncoder      ...

[View in documentation](configuration_voxtral.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         att...

[View in documentation](configuration_voxtral.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...: 131072,         "rms_norm_eps": 1e-05,         "use_cache": True,         "rope_theta": 100000000.0,       ...

[View in documentation](configuration_voxtral.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 51866):          ...

[View in documentation](configuration_voxtral.py_docs.md)

### `voxtral_encoder`

Occurrences: 3

Context: ...tion = model.config     ```"""      model_type = "voxtral_encoder"      attribute_map = {         "d_model": "hidde...

[View in documentation](configuration_voxtral.py_docs.md)

