# Keywords: configuration_clap.py

**File**: `src/transformers/models/clap/configuration_clap.py`
**Keywords extracted**: 71

---

## Keyword Index

### `ClapAudioConfig`

Occurrences: 14

Context: ...     self.projection_dim = projection_dim   class ClapAudioConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_clap.py_docs.md)

### `ClapAudioModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`ClapAudioModel`]. It is used to instantiate a     CLAP audio enc...

[View in documentation](configuration_clap.py_docs.md)

### `ClapConfig`

Occurrences: 8

Context: ...ection_hidden_act = projection_hidden_act   class ClapConfig(PreTrainedConfig):     r"""     [`ClapConfig`] is...

[View in documentation](configuration_clap.py_docs.md)

### `ClapFeatureExtractor`

Occurrences: 1

Context: ... be different from the output of the             `ClapFeatureExtractor`, in which case the input features will be resize...

[View in documentation](configuration_clap.py_docs.md)

### `ClapModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`ClapModel`]. It is used to instantiate     a CLAP model acc...

[View in documentation](configuration_clap.py_docs.md)

### `ClapProcessor`

Occurrences: 1

Context: ...ames. Should correspond to the value used in the `ClapProcessor` class.         spec_size (`int`, *optional*, def...

[View in documentation](configuration_clap.py_docs.md)

### `ClapText`

Occurrences: 1

Context: ...Config, ClapAudioConfig      >>> # Initializing a ClapText and ClapAudioConfig configuration     >>> config_...

[View in documentation](configuration_clap.py_docs.md)

### `ClapTextConfig`

Occurrences: 12

Context: ...g   logger = logging.get_logger(__name__)   class ClapTextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_clap.py_docs.md)

### `ClapTextModel`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`ClapTextModel`]. It is used to instantiate a CLAP     model acc...

[View in documentation](configuration_clap.py_docs.md)

### `ClapTextModelWithProjection`

Occurrences: 1

Context: ...         Dimension of the projection head of the `ClapTextModelWithProjection`.      Examples:      ```python     >>> from tran...

[View in documentation](configuration_clap.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_clap.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_clap.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...del"     base_config_key = "text_config"      def __init__(         self,         vocab_size=50265,         ...

[View in documentation](configuration_clap.py_docs.md)

### `aff_block_r`

Occurrences: 4

Context: ...o of the mlp hidden dim to embedding dim.         aff_block_r (`int`, *optional*, defaults to 4):             d...

[View in documentation](configuration_clap.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 8

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_clap.py_docs.md)

### `audio_config`

Occurrences: 16

Context: ..._type = "clap_audio_model"     base_config_key = "audio_config"      def __init__(         self,         window_...

[View in documentation](configuration_clap.py_docs.md)

### `base_config_key`

Occurrences: 2

Context: ...   ```"""      model_type = "clap_text_model"     base_config_key = "text_config"      def __init__(         self, ...

[View in documentation](configuration_clap.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...ojection_dim=512,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         use_cache=True...

[View in documentation](configuration_clap.py_docs.md)

### `clap_audio_model`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "clap_audio_model"     base_config_key = "audio_config"      def __...

[View in documentation](configuration_clap.py_docs.md)

### `clap_text_model`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "clap_text_model"     base_config_key = "text_config"      def __i...

[View in documentation](configuration_clap.py_docs.md)

### `config_audio`

Occurrences: 2

Context: ...on     >>> config_text = ClapTextConfig()     >>> config_audio = ClapAudioConfig()      >>> config = ClapConfig(...

[View in documentation](configuration_clap.py_docs.md)

### `config_text`

Occurrences: 2

Context: ...lapText and ClapAudioConfig configuration     >>> config_text = ClapTextConfig()     >>> config_audio = ClapAud...

[View in documentation](configuration_clap.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... License. """CLAP model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_clap.py_docs.md)

### `downsize_ratio`

Occurrences: 1

Context: ...r (`int`, *optional*, defaults to 4):             downsize_ratio used in the AudioFF block         num_hidden_laye...

[View in documentation](configuration_clap.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ...er normalization for the patch embeddings         drop_path_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_clap.py_docs.md)

### `enable_fusion`

Occurrences: 4

Context: ...ed for the Swin Layers of the audio model         enable_fusion (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_clap.py_docs.md)

### `enable_patch_layer_norm`

Occurrences: 4

Context: ...is used as the number of output channels.         enable_patch_layer_norm (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_clap.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         use_cache=True,         projection_hid...

[View in documentation](configuration_clap.py_docs.md)

### `flatten_patch_embeds`

Occurrences: 4

Context: ...f channels used for the input spectrogram         flatten_patch_embeds (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_clap.py_docs.md)

### `fusion_type`

Occurrences: 4

Context: ...ll fully connected layers in the encoder.         fusion_type (`[type]`, *optional*):             Fusion type u...

[View in documentation](configuration_clap.py_docs.md)

### `gelu_new`

Occurrences: 3

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         projection_dim (`int`, *...

[View in documentation](configuration_clap.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class ClapTextConfig(PreTrainedConfig...

[View in documentation](configuration_clap.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `Callable`, *optional*, defaults to `"r...

[View in documentation](configuration_clap.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 8

Context: ... `"silu"` and `"relu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_clap.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ...s` passed when calling [`ClapTextModel`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_clap.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...put features will be resized. Corresponds to the `image_size`             of the audio models.         hidden_...

[View in documentation](configuration_clap.py_docs.md)

### `initializer_factor`

Occurrences: 11

Context: ...mbeddings=514,         type_vocab_size=1,         initializer_factor=1.0,         layer_norm_eps=1e-12,         projec...

[View in documentation](configuration_clap.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`ClapTextModel`].         h...

[View in documentation](configuration_clap.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_clap.py_docs.md)

### `is_decoder`

Occurrences: 2

Context: ...n used by the layer normalization layers.         is_decoder (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_clap.py_docs.md)

### `layer_norm_eps`

Occurrences: 8

Context: ...s` passed when calling [`ClapTextModel`].         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_clap.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class C...

[View in documentation](configuration_clap.py_docs.md)

### `logit_scale`

Occurrences: 1

Context: ... to 14.29):             The initial value of the *logit_scale* parameter. Default is used as per the original C...

[View in documentation](configuration_clap.py_docs.md)

### `logit_scale_init_value`

Occurrences: 4

Context: ...s used to initialize [`ClapAudioConfig`].         logit_scale_init_value (`float`, *optional*, defaults to 14.29):        ...

[View in documentation](configuration_clap.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_clap.py_docs.md)

### `mlp_ratio`

Occurrences: 4

Context: ...ias to the query, key, value projections.         mlp_ratio (`float`, *optional*, defaults to 4.0):          ...

[View in documentation](configuration_clap.py_docs.md)

### `model_type`

Occurrences: 3

Context: ... >>> configuration = model.config     ```"""      model_type = "clap_text_model"     base_config_key = "text_c...

[View in documentation](configuration_clap.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_clap.py_docs.md)

### `num_classes`

Occurrences: 4

Context: ...   Patch stride for the audio spectrogram         num_classes (`int`, *optional*, defaults to 527):            ...

[View in documentation](configuration_clap.py_docs.md)

### `num_hidden_layers`

Occurrences: 10

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_clap.py_docs.md)

### `num_mel_bins`

Occurrences: 4

Context: ...            Image size of the spectrogram         num_mel_bins (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_clap.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...rm_eps=1e-12,         projection_dim=512,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2...

[View in documentation](configuration_clap.py_docs.md)

### `patch_embed_input_channels`

Occurrences: 4

Context: ...   Fusion type used for the patch fusion.         patch_embed_input_channels (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_clap.py_docs.md)

### `patch_embeds_hidden_size`

Occurrences: 4

Context: ...er or not to flatten the patch embeddings         patch_embeds_hidden_size (`int`, *optional*, defaults to 96):             ...

[View in documentation](configuration_clap.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         patch_size (`int`, *optional*, defaults to 4):             P...

[View in documentation](configuration_clap.py_docs.md)

### `patch_stride`

Occurrences: 4

Context: ...     Patch size for the audio spectrogram         patch_stride (`list`, *optional*, defaults to `[4, 4]`):      ...

[View in documentation](configuration_clap.py_docs.md)

### `projection_dim`

Occurrences: 16

Context: ... `"silu"` and `"gelu_new"` are supported.         projection_dim (`int`, *optional*, defaults to 512)             ...

[View in documentation](configuration_clap.py_docs.md)

### `projection_hidden_act`

Occurrences: 16

Context: ...    relevant if `config.is_decoder=True`.         projection_hidden_act (`str`, *optional*, defaults to `"relu"`):       ...

[View in documentation](configuration_clap.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_clap.py_docs.md)

### `relu_new`

Occurrences: 1

Context: ...g, `"relu"`,             `"relu"`, `"silu"` and `"relu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_clap.py_docs.md)

### `spec_size`

Occurrences: 4

Context: ... value used in the `ClapProcessor` class.         spec_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_clap.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...ig_audio)     ```"""      model_type = "clap"     sub_configs = {"text_config": ClapTextConfig, "audio_config":...

[View in documentation](configuration_clap.py_docs.md)

### `text_config`

Occurrences: 17

Context: ...l_type = "clap_text_model"     base_config_key = "text_config"      def __init__(         self,         vocab_s...

[View in documentation](configuration_clap.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the `token_type_ids` passed when calling [`ClapTextModel`].         l...

[View in documentation](configuration_clap.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...tion`.      Examples:      ```python     >>> from transformers import ClapTextConfig, ClapTextModel      >>> # I...

[View in documentation](configuration_clap.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_clap.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...`False`, the model is used as an encoder.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_clap.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_clap.py_docs.md)

### `window_size`

Occurrences: 6

Context: ...Config`] for more information.      Args:         window_size (`int`, *optional*, defaults to 8):             I...

[View in documentation](configuration_clap.py_docs.md)

