# Keywords: configuration_whisper.py

**File**: `src/transformers/models/whisper/configuration_whisper.py`
**Keywords extracted**: 66

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_whisper.py_docs.md)

### `LayerDrop`

Occurrences: 4

Context: ...t`, *optional*, defaults to 0.0):             The LayerDrop probability for the encoder. See the [LayerDrop p...

[View in documentation](configuration_whisper.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_whisper.py_docs.md)

### `SpecAugment`

Occurrences: 3

Context: ...faults to `False`):             Whether to apply *SpecAugment* data augmentation to the outputs of the feature ...

[View in documentation](configuration_whisper.py_docs.md)

### `WhisperConfig`

Occurrences: 4

Context: ...4, 50258, 50360, 50361, 50362 ] # fmt: on   class WhisperConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_whisper.py_docs.md)

### `WhisperForAudioClassification`

Occurrences: 2

Context: ... relevant when using an             instance of [`WhisperForAudioClassification`].         classifier_proj_size (`int`, *optional...

[View in documentation](configuration_whisper.py_docs.md)

### `WhisperModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`WhisperModel`]. It is used to instantiate a     Whisper model ...

[View in documentation](configuration_whisper.py_docs.md)

### `WhisperProcessor`

Occurrences: 1

Context: ... correspond to the value used in the             `WhisperProcessor` class.         encoder_layers (`int`, *optional*...

[View in documentation](configuration_whisper.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...         "hidden_size": "d_model",     }      def __init__(         self,         vocab_size=51865,         ...

[View in documentation](configuration_whisper.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_whisper.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...del is used as an encoder/decoder or not.         activation_function (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_whisper.py_docs.md)

### `apply_spec_augment`

Occurrences: 6

Context: ...nce of [`WhisperForAudioClassification`].         apply_spec_augment (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_whisper.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_whisper.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "num_key_value_heads": "encoder_atten...

[View in documentation](configuration_whisper.py_docs.md)

### `begin_suppress_tokens`

Occurrences: 4

Context: ...and the             `multilingual` model.         begin_suppress_tokens (`list[int]`, *optional*, defaults to `[220,50256...

[View in documentation](configuration_whisper.py_docs.md)

### `blank_token_id`

Occurrences: 1

Context: ... Initialized as             the token for `" "` (`blank_token_id`) and the `eos_token_id`         use_weighted_lay...

[View in documentation](configuration_whisper.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ... to 50256):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 50256):          ...

[View in documentation](configuration_whisper.py_docs.md)

### `classifier_proj_size`

Occurrences: 4

Context: ...nce of [`WhisperForAudioClassification`].         classifier_proj_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_whisper.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...cense. """Whisper model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_whisper.py_docs.md)

### `d_model`

Occurrences: 7

Context: ... `"silu"` and `"gelu_new"` are supported.         d_model (`int`, *optional*, defaults to 384):            ...

[View in documentation](configuration_whisper.py_docs.md)

### `decoder_attention_heads`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         decoder_attention_heads (`int`, *optional*, defaults to 6):             N...

[View in documentation](configuration_whisper.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 4

Context: ...ten named feed-forward) layer in encoder.         decoder_ffn_dim (`int`, *optional*, defaults to 1536):           ...

[View in documentation](configuration_whisper.py_docs.md)

### `decoder_input_ids`

Occurrences: 2

Context: ...okens that can be represented by the             `decoder_input_ids` passed when calling [`WhisperModel`]         num...

[View in documentation](configuration_whisper.py_docs.md)

### `decoder_layerdrop`

Occurrences: 4

Context: ...1909.11556)             for more details.         decoder_layerdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_whisper.py_docs.md)

### `decoder_layers`

Occurrences: 4

Context: ...4):             Number of encoder layers.         decoder_layers (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_whisper.py_docs.md)

### `decoder_start_token_id`

Occurrences: 4

Context: ...1909.11556)             for more details.         decoder_start_token_id (`int`, *optional*, defaults to 50257):          ...

[View in documentation](configuration_whisper.py_docs.md)

### `encoder_attention_heads`

Occurrences: 6

Context: ...4):             Number of decoder layers.         encoder_attention_heads (`int`, *optional*, defaults to 6):             N...

[View in documentation](configuration_whisper.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         encoder_ffn_dim (`int`, *optional*, defaults to 1536):           ...

[View in documentation](configuration_whisper.py_docs.md)

### `encoder_layerdrop`

Occurrences: 4

Context: ...ten named feed-forward) layer in decoder.         encoder_layerdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_whisper.py_docs.md)

### `encoder_layers`

Occurrences: 5

Context: ...the             `WhisperProcessor` class.         encoder_layers (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_whisper.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ...6):             Begin of stream token id.         eos_token_id (`int`, *optional*, defaults to 50256):          ...

[View in documentation](configuration_whisper.py_docs.md)

### `feature_axis`

Occurrences: 2

Context: ...asking procedure generates `mask_feature_prob*len(feature_axis)/mask_time_length` independent masks over        ...

[View in documentation](configuration_whisper.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         d_model (`int`, *optiona...

[View in documentation](configuration_whisper.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   # fmt: off NON_SPEECH_TOKENS = [     ...

[View in documentation](configuration_whisper.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...ntion_heads": "encoder_attention_heads",         "hidden_size": "d_model",     }      def __init__(         sel...

[View in documentation](configuration_whisper.py_docs.md)

### `init_std`

Occurrences: 4

Context: ...vations inside the fully connected layer.         init_std (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_whisper.py_docs.md)

### `is_encoder_decoder`

Occurrences: 4

Context: ...lues attentions (not used by all models).         is_encoder_decoder (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_whisper.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...config     ```"""      model_type = "whisper"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {      ...

[View in documentation](configuration_whisper.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   # fmt: ...

[View in documentation](configuration_whisper.py_docs.md)

### `mask_feature_length`

Occurrences: 8

Context: ...           The minimum number of masks of length `mask_feature_length` generated along the time axis, each time step,  ...

[View in documentation](configuration_whisper.py_docs.md)

### `mask_feature_min_masks`

Occurrences: 5

Context: ...th of vector span along the feature axis.         mask_feature_min_masks (`int`, *optional*, defaults to 0),:             ...

[View in documentation](configuration_whisper.py_docs.md)

### `mask_feature_prob`

Occurrences: 9

Context: ...s, each time step,             irrespectively of `mask_feature_prob`. Only relevant if ''mask_time_prob*len(time_axis...

[View in documentation](configuration_whisper.py_docs.md)

### `mask_time_length`

Occurrences: 8

Context: ...rocedure generates `mask_time_prob*len(time_axis)/mask_time_length` independent masks over the axis. If             ...

[View in documentation](configuration_whisper.py_docs.md)

### `mask_time_min_masks`

Occurrences: 5

Context: ...ength of vector span along the time axis.         mask_time_min_masks (`int`, *optional*, defaults to 2),:             ...

[View in documentation](configuration_whisper.py_docs.md)

### `mask_time_prob`

Occurrences: 7

Context: ...ttps://huggingface.co/papers/1904.08779).         mask_time_prob (`float`, *optional*, defaults to 0.05):         ...

[View in documentation](configuration_whisper.py_docs.md)

### `max_source_positions`

Occurrences: 4

Context: ...le embeddings by diving by sqrt(d_model).         max_source_positions (`int`, *optional*, defaults to 1500):           ...

[View in documentation](configuration_whisper.py_docs.md)

### `max_target_positions`

Occurrences: 4

Context: ... that this model might ever be used with.         max_target_positions (`int`, *optional*, defaults to 448):            ...

[View in documentation](configuration_whisper.py_docs.md)

### `median_filter_width`

Occurrences: 4

Context: ...feature_length < mask_feature_min_masks`.         median_filter_width (`int`, *optional*, defaults to 7):             W...

[View in documentation](configuration_whisper.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "whisper"     keys_to_ignore_at_inference = ["p...

[View in documentation](configuration_whisper.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...value_heads": "encoder_attention_heads",         "num_attention_heads": "encoder_attention_heads",         "hidden_size...

[View in documentation](configuration_whisper.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...p         self.use_cache = use_cache         self.num_hidden_layers = encoder_layers         self.scale_embedding = s...

[View in documentation](configuration_whisper.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ..."past_key_values"]     attribute_map = {         "num_key_value_heads": "encoder_attention_heads",         "num_attenti...

[View in documentation](configuration_whisper.py_docs.md)

### `num_mel_bins`

Occurrences: 4

Context: ...ids` passed when calling [`WhisperModel`]         num_mel_bins (`int`, *optional*, defaults to 80):             ...

[View in documentation](configuration_whisper.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         pad_token_id (`int`, *optional*, defaults to 50256):          ...

[View in documentation](configuration_whisper.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...e = "whisper"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "num_key_value_he...

[View in documentation](configuration_whisper.py_docs.md)

### `prob_vector_start`

Occurrences: 2

Context: ...e             masked, *mask_time_prob* should be `prob_vector_start*mask_time_length`. Note that overlap may decrease...

[View in documentation](configuration_whisper.py_docs.md)

### `scale_embedding`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         scale_embedding (`bool`, *optional*, defaults to False):         ...

[View in documentation](configuration_whisper.py_docs.md)

### `suppress_tokens`

Occurrences: 4

Context: ...256):             End of stream token id.         suppress_tokens (`list[int]`, *optional*):             A list con...

[View in documentation](configuration_whisper.py_docs.md)

### `time_axis`

Occurrences: 2

Context: ...          procedure generates `mask_time_prob*len(time_axis)/mask_time_length` independent masks over the axi...

[View in documentation](configuration_whisper.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...number.      Example:      ```python     >>> from transformers import WhisperConfig, WhisperModel      >>> # Ini...

[View in documentation](configuration_whisper.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         sca...

[View in documentation](configuration_whisper.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...rocess depending on             the task.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_whisper.py_docs.md)

### `use_weighted_layer_sum`

Occurrences: 4

Context: ...(`blank_token_id`) and the `eos_token_id`         use_weighted_layer_sum (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_whisper.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 51865):          ...

[View in documentation](configuration_whisper.py_docs.md)

