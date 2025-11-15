# Keywords: configuration_musicgen.py

**File**: `src/transformers/models/musicgen/configuration_musicgen.py`
**Keywords extracted**: 68

---

## Keyword Index

### `AutoConfig`

Occurrences: 5

Context: ...ort logging from ..auto.configuration_auto import AutoConfig   logger = logging.get_logger(__name__)   class M...

[View in documentation](configuration_musicgen.py_docs.md)

### `EncodecConfig`

Occurrences: 2

Context: ...nDecoderConfig,     ...     T5Config,     ...     EncodecConfig,     ...     MusicgenForConditionalGeneration,   ...

[View in documentation](configuration_musicgen.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 Meta AI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_musicgen.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...t`, *optional*, defaults to 0.0):             The LayerDrop probability for the decoder. See the [LayerDrop p...

[View in documentation](configuration_musicgen.py_docs.md)

### `MusicGen`

Occurrences: 5

Context: ...rmissions and # limitations under the License. """MusicGen model configuration"""  from ...configuration_uti...

[View in documentation](configuration_musicgen.py_docs.md)

### `MusicgenConfig`

Occurrences: 5

Context: ...beddings,             **kwargs,         )   class MusicgenConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_musicgen.py_docs.md)

### `MusicgenDecoder`

Occurrences: 3

Context: ...guration class to store the configuration of an [`MusicgenDecoder`]. It is used to instantiate a     MusicGen decod...

[View in documentation](configuration_musicgen.py_docs.md)

### `MusicgenDecoderConfig`

Occurrences: 6

Context: ...g   logger = logging.get_logger(__name__)   class MusicgenDecoderConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_musicgen.py_docs.md)

### `MusicgenForConditionalGeneration`

Occurrences: 4

Context: ... T5Config,     ...     EncodecConfig,     ...     MusicgenForConditionalGeneration,     ... )      >>> # Initializing text encoder, ...

[View in documentation](configuration_musicgen.py_docs.md)

### `MusicgenModel`

Occurrences: 1

Context: ...iguration class to store the configuration of a [`MusicgenModel`]. It is used to instantiate a     MusicGen model...

[View in documentation](configuration_musicgen.py_docs.md)

### `PreTrainedConfig`

Occurrences: 7

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ..auto.configur...

[View in documentation](configuration_musicgen.py_docs.md)

### `PretrainedConfig`

Occurrences: 3

Context: ...n.      Args:         text_encoder (`Union[dict, `PretrainedConfig`]`):             An instance of a configuration o...

[View in documentation](configuration_musicgen.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...f audio_channels not in [1, 2]:             raise ValueError(f"Expected 1 (mono) or 2 (stereo) audio channels,...

[View in documentation](configuration_musicgen.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...gnore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_size=2048,         m...

[View in documentation](configuration_musicgen.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_musicgen.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...-forward) layer in the Transformer block.         activation_function (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_musicgen.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...the embeddings, text_encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_musicgen.py_docs.md)

### `audio_channels`

Occurrences: 6

Context: ...nd output word embeddings should be tied.         audio_channels (`int`, *optional*, defaults to 1             Num...

[View in documentation](configuration_musicgen.py_docs.md)

### `audio_encoder`

Occurrences: 12

Context: ...ect that defines the text encoder config.         audio_encoder (`Union[dict, `PretrainedConfig`]`):             ...

[View in documentation](configuration_musicgen.py_docs.md)

### `audio_encoder_config`

Occurrences: 2

Context: ...     >>> text_encoder_config = T5Config()     >>> audio_encoder_config = EncodecConfig()     >>> decoder_config = Musicg...

[View in documentation](configuration_musicgen.py_docs.md)

### `audio_encoder_model_type`

Occurrences: 2

Context: ...  if isinstance(audio_encoder, dict):             audio_encoder_model_type = audio_encoder.pop("model_type")             aud...

[View in documentation](configuration_musicgen.py_docs.md)

### `base_config_key`

Occurrences: 1

Context: ...     """      model_type = "musicgen_decoder"     base_config_key = "decoder_config"     keys_to_ignore_at_inferenc...

[View in documentation](configuration_musicgen.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...io_channels=1,         pad_token_id=2048,         bos_token_id=2048,         eos_token_id=None,         tie_word...

[View in documentation](configuration_musicgen.py_docs.md)

### `config_audio_encoder`

Occurrences: 1

Context: ..._text_encoder = model.config.text_encoder     >>> config_audio_encoder = model.config.audio_encoder     >>> config_decod...

[View in documentation](configuration_musicgen.py_docs.md)

### `config_decoder`

Occurrences: 1

Context: ...udio_encoder = model.config.audio_encoder     >>> config_decoder = model.config.decoder      >>> # Saving the mode...

[View in documentation](configuration_musicgen.py_docs.md)

### `config_text_encoder`

Occurrences: 1

Context: ...tion     >>> configuration = model.config     >>> config_text_encoder = model.config.text_encoder     >>> config_audio_...

[View in documentation](configuration_musicgen.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...edConfig from ...utils import logging from ..auto.configuration_auto import AutoConfig   logger = logging.get_logger(_...

[View in documentation](configuration_musicgen.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ense. """MusicGen model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_musicgen.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...ng = scale_embedding  # scale factor will be sqrt(d_model) if True         self.num_codebooks = num_codeboo...

[View in documentation](configuration_musicgen.py_docs.md)

### `decoder_config`

Occurrences: 3

Context: ..._type = "musicgen_decoder"     base_config_key = "decoder_config"     keys_to_ignore_at_inference = ["past_key_val...

[View in documentation](configuration_musicgen.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...token_id=2048,         bos_token_id=2048,         eos_token_id=None,         tie_word_embeddings=False,         ...

[View in documentation](configuration_musicgen.py_docs.md)

### `ffn_dim`

Occurrences: 4

Context: ...attention layer in the Transformer block.         ffn_dim (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_musicgen.py_docs.md)

### `for_model`

Occurrences: 2

Context: ...odel_type")             text_encoder = AutoConfig.for_model(text_encoder_model_type, **text_encoder)         ...

[View in documentation](configuration_musicgen.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...d folder     >>> musicgen_config = MusicgenConfig.from_pretrained("musicgen-model")     >>> model = MusicgenForCond...

[View in documentation](configuration_musicgen.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         dropout (`float`, *optio...

[View in documentation](configuration_musicgen.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...uration_auto import AutoConfig   logger = logging.get_logger(__name__)   class MusicgenDecoderConfig(PreTraine...

[View in documentation](configuration_musicgen.py_docs.md)

### `has_no_defaults_at_init`

Occurrences: 1

Context: ...      "decoder": MusicgenDecoderConfig,     }     has_no_defaults_at_init = True      def __init__(self, text_encoder, audi...

[View in documentation](configuration_musicgen.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ... passed when calling [`MusicgenDecoder`].         hidden_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_musicgen.py_docs.md)

### `initializer_factor`

Occurrences: 6

Context: ...just in case (e.g., 512 or 1024 or 2048).         initializer_factor (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_musicgen.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be             represented by the `inputs_ids` passed when calling [`MusicgenDecoder`].        ...

[View in documentation](configuration_musicgen.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ... self.decoder.initializer_factor          kwargs["is_encoder_decoder"] = True         super().__init__(**kwargs)      ...

[View in documentation](configuration_musicgen.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...coder"     base_config_key = "decoder_config"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_musicgen.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ..auto.configuration_auto import AutoConfig ...

[View in documentation](configuration_musicgen.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...vations inside the fully connected layer.         max_position_embeddings (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_musicgen.py_docs.md)

### `model_type`

Occurrences: 4

Context: ...nerate a single audio stream output.     """      model_type = "musicgen_decoder"     base_config_key = "decod...

[View in documentation](configuration_musicgen.py_docs.md)

### `musicgen_config`

Occurrences: 2

Context: ...g model and config from pretrained folder     >>> musicgen_config = MusicgenConfig.from_pretrained("musicgen-model"...

[View in documentation](configuration_musicgen.py_docs.md)

### `musicgen_decoder`

Occurrences: 1

Context: ...e audio stream output.     """      model_type = "musicgen_decoder"     base_config_key = "decoder_config"     keys_...

[View in documentation](configuration_musicgen.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...4):             Number of decoder layers.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_musicgen.py_docs.md)

### `num_codebooks`

Occurrences: 4

Context: ...alues attentions (not used by all models)         num_codebooks (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_musicgen.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...ality of the layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_musicgen.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...um_codebooks=4,         audio_channels=1,         pad_token_id=2048,         bos_token_id=2048,         eos_toke...

[View in documentation](configuration_musicgen.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...coder_config"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_...

[View in documentation](configuration_musicgen.py_docs.md)

### `pretrained`

Occurrences: 1

Context: ...-model")      >>> # loading model and config from pretrained folder     >>> musicgen_config = MusicgenConfig.f...

[View in documentation](configuration_musicgen.py_docs.md)

### `sampling_rate`

Occurrences: 2

Context: ...want to change the codec model on the fly     def sampling_rate(self):         return self.audio_encoder.sampling...

[View in documentation](configuration_musicgen.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ... model, including its configuration     >>> model.save_pretrained("musicgen-model")      >>> # loading model and co...

[View in documentation](configuration_musicgen.py_docs.md)

### `scale_embedding`

Occurrences: 4

Context: ...1909.11556)             for more details.         scale_embedding (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_musicgen.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...nfig)     ```"""      model_type = "musicgen"     sub_configs = {         "text_encoder": AutoConfig,         "...

[View in documentation](configuration_musicgen.py_docs.md)

### `text_encoder`

Occurrences: 12

Context: ...for all fully connected layers in the embeddings, text_encoder, and pooler.         attention_dropout (`float`, ...

[View in documentation](configuration_musicgen.py_docs.md)

### `text_encoder_config`

Occurrences: 2

Context: ...encoder, and decoder model configurations     >>> text_encoder_config = T5Config()     >>> audio_encoder_config = Encod...

[View in documentation](configuration_musicgen.py_docs.md)

### `text_encoder_model_type`

Occurrences: 2

Context: ...   if isinstance(text_encoder, dict):             text_encoder_model_type = text_encoder.pop("model_type")             text...

[View in documentation](configuration_musicgen.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...arallel codebooks forwarded to the model.         tie_word_embeddings(`bool`, *optional*, defaults to `False`):        ...

[View in documentation](configuration_musicgen.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...config.      Example:      ```python     >>> from transformers import (     ...     MusicgenConfig,     ...     ...

[View in documentation](configuration_musicgen.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_musicgen.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...mbeddings by diving by sqrt(hidden_size).         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_musicgen.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_musicgen.py_docs.md)

