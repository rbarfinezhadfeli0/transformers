# Keywords: configuration_musicgen_melody.py

**File**: `src/transformers/models/musicgen_melody/configuration_musicgen_melody.py`
**Keywords extracted**: 70

---

## Keyword Index

### `AutoConfig`

Occurrences: 5

Context: ...ort logging from ..auto.configuration_auto import AutoConfig   logger = logging.get_logger(__name__)   class M...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `EncodecConfig`

Occurrences: 2

Context: ...yDecoderConfig,     ...     T5Config,     ...     EncodecConfig,     ...     MusicgenMelodyForConditionalGenerati...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Meta AI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...t`, *optional*, defaults to 0.0):             The LayerDrop probability for the decoder. See the [LayerDrop p...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `MusicgenMelodyConfig`

Occurrences: 5

Context: ...beddings,             **kwargs,         )   class MusicgenMelodyConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `MusicgenMelodyDecoder`

Occurrences: 3

Context: ...guration class to store the configuration of an [`MusicgenMelodyDecoder`]. It is used to instantiate a     Musicgen Melod...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `MusicgenMelodyDecoderConfig`

Occurrences: 6

Context: ...g   logger = logging.get_logger(__name__)   class MusicgenMelodyDecoderConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `MusicgenMelodyForConditionalGeneration`

Occurrences: 4

Context: ... T5Config,     ...     EncodecConfig,     ...     MusicgenMelodyForConditionalGeneration,     ... )      >>> # Initializing text encoder, ...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `MusicgenMelodyModel`

Occurrences: 1

Context: ...iguration class to store the configuration of a [`MusicgenMelodyModel`]. It is used to instantiate a     Musicgen Melod...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `PreTrainedConfig`

Occurrences: 7

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ..auto.configur...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `PretrainedConfig`

Occurrences: 3

Context: ...n.      Args:         text_encoder (`Union[dict, `PretrainedConfig`]`):             An instance of a configuration o...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...f audio_channels not in [1, 2]:             raise ValueError(f"Expected 1 (mono) or 2 (stereo) audio channels,...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...gnore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_size=2048,         m...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...alues attentions (not used by all models)         activation_function (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...the embeddings, text_encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `audio_channels`

Occurrences: 6

Context: ...arallel codebooks forwarded to the model.         audio_channels (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `audio_encoder`

Occurrences: 12

Context: ...ect that defines the text encoder config.         audio_encoder (`Union[dict, `PretrainedConfig`]`):             ...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `audio_encoder_config`

Occurrences: 2

Context: ...     >>> text_encoder_config = T5Config()     >>> audio_encoder_config = EncodecConfig()     >>> decoder_config = Musicg...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `audio_encoder_model_type`

Occurrences: 2

Context: ...  if isinstance(audio_encoder, dict):             audio_encoder_model_type = audio_encoder.pop("model_type")             aud...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `base_config_key`

Occurrences: 1

Context: ..."      model_type = "musicgen_melody_decoder"     base_config_key = "decoder_config"     keys_to_ignore_at_inferenc...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ... to 2048): The id of the *padding* token.         bos_token_id (`int`, *optional*, defaults to 2048): The id of ...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `chroma_length`

Occurrences: 4

Context: ...            Number of chroma bins to use.         chroma_length (`int`, *optional*, defaults to 235):            ...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `config_audio_encoder`

Occurrences: 1

Context: ..._text_encoder = model.config.text_encoder     >>> config_audio_encoder = model.config.audio_encoder     >>> config_decod...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `config_decoder`

Occurrences: 1

Context: ...udio_encoder = model.config.audio_encoder     >>> config_decoder = model.config.decoder      >>> # Saving the mode...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `config_text_encoder`

Occurrences: 1

Context: ...tion     >>> configuration = model.config     >>> config_text_encoder = model.config.text_encoder     >>> config_audio_...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...edConfig from ...utils import logging from ..auto.configuration_auto import AutoConfig   logger = logging.get_logger(_...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...""Musicgen Melody model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...ng = scale_embedding  # scale factor will be sqrt(d_model) if True         self.num_codebooks = num_codeboo...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `decoder_config`

Occurrences: 3

Context: ... "musicgen_melody_decoder"     base_config_key = "decoder_config"     keys_to_ignore_at_inference = ["past_key_val...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ... id of the *beginning-of-sequence* token.         eos_token_id (`int`, *optional*): The id of the *end-of-sequen...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `ffn_dim`

Occurrences: 4

Context: ...4):             Number of decoder layers.         ffn_dim (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `for_model`

Occurrences: 2

Context: ...odel_type")             text_encoder = AutoConfig.for_model(text_encoder_model_type, **text_encoder)         ...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...>>> musicgen_melody_config = MusicgenMelodyConfig.from_pretrained("musicgen_melody-model")     >>> model = Musicgen...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         hidden_size (`int`, *opt...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...uration_auto import AutoConfig   logger = logging.get_logger(__name__)   class MusicgenMelodyDecoderConfig(Pre...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `has_no_defaults_at_init`

Occurrences: 1

Context: ..."decoder": MusicgenMelodyDecoderConfig,     }     has_no_defaults_at_init = True      def __init__(         self,         t...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ... `"silu"` and `"gelu_new"` are supported.         hidden_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `initializer_factor`

Occurrences: 4

Context: ...vations inside the fully connected layer.         initializer_factor (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be             represented by the `inputs_ids` passed when calling [`MusicgenMelodyDecoder`].  ...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...elf.chroma_length = chroma_length         kwargs["is_encoder_decoder"] = False         super().__init__(**kwargs)     ...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...coder"     base_config_key = "decoder_config"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ..auto.configuration_auto import AutoConfig ...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...d when calling [`MusicgenMelodyDecoder`].         max_position_embeddings (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `model_type`

Occurrences: 4

Context: ...rd embeddings with the text encoder.     """      model_type = "musicgen_melody_decoder"     base_config_key =...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `musicgen_melody`

Occurrences: 4

Context: ... its configuration     >>> model.save_pretrained("musicgen_melody-model")      >>> # loading model and config from ...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `musicgen_melody_config`

Occurrences: 2

Context: ...g model and config from pretrained folder     >>> musicgen_melody_config = MusicgenMelodyConfig.from_pretrained("musicgen_...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `musicgen_melody_decoder`

Occurrences: 1

Context: ...with the text encoder.     """      model_type = "musicgen_melody_decoder"     base_config_key = "decoder_config"     keys_...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...-forward) layer in the Transformer block.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `num_chroma`

Occurrences: 4

Context: ...n object that defines the decoder config.         num_chroma (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `num_codebooks`

Occurrences: 4

Context: ...mbeddings by diving by sqrt(hidden_size).         num_codebooks (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         num_hidden_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...ls generate a single audio stream output.         pad_token_id (`int`, *optional*, defaults to 2048): The id of ...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...coder_config"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `pretrained`

Occurrences: 1

Context: ...-model")      >>> # loading model and config from pretrained folder     >>> musicgen_melody_config = MusicgenM...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `sampling_rate`

Occurrences: 2

Context: ...want to change the codec model on the fly     def sampling_rate(self):         return self.audio_encoder.sampling...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ... model, including its configuration     >>> model.save_pretrained("musicgen_melody-model")      >>> # loading model...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `scale_embedding`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         scale_embedding (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...   ```"""      model_type = "musicgen_melody"     sub_configs = {         "text_encoder": AutoConfig,         "...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `text_encoder`

Occurrences: 12

Context: ...for all fully connected layers in the embeddings, text_encoder, and pooler.         attention_dropout (`float`, ...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `text_encoder_config`

Occurrences: 2

Context: ...encoder, and decoder model configurations     >>> text_encoder_config = T5Config()     >>> audio_encoder_config = Encod...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `text_encoder_model_type`

Occurrences: 2

Context: ...   if isinstance(text_encoder, dict):             text_encoder_model_type = text_encoder.pop("model_type")             text...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...): The id of the *end-of-sequence* token.         tie_word_embeddings (`bool`, *optional*, defaults to `False`): Whethe...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...aining.      Example:      ```python     >>> from transformers import (     ...     MusicgenMelodyConfig,     .....

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         sca...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...1909.11556)             for more details.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_musicgen_melody.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_musicgen_melody.py_docs.md)

