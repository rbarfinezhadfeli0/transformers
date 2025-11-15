# Keywords: configuration_speech_to_text.py

**File**: `src/transformers/models/speech_to_text/configuration_speech_to_text.py`
**Keywords extracted**: 51

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `LayerDrop`

Occurrences: 4

Context: ...t`, *optional*, defaults to 0.0):             The LayerDrop probability for the encoder. See the [LayerDrop p...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `Speech2TextConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class Speech2TextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...sizes) != self.num_conv_layers:             raise ValueError(                 "Configuration for convolutional...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ention_heads", "hidden_size": "d_model"}      def __init__(         self,         vocab_size=10000,         ...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...hitecture for sequence-to-sequence tasks.         activation_function (`str` or `function`, *optional*, defaults to `"r...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {"num_attention_heads": "encoder_attention_head...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...ults to 1):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...e. """Speech2Text model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `conv_channels`

Occurrences: 4

Context: ...el_sizes` has to match `num_conv_layers`.         conv_channels (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `conv_kernel_sizes`

Occurrences: 9

Context: ... convolutional layers in the conv module.         conv_kernel_sizes (`tuple[int]`, *optional*, defaults to `(5, 5)`):...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `d_model`

Occurrences: 7

Context: ... `"silu"` and `"gelu_new"` are supported.         d_model (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `decoder_attention_heads`

Occurrences: 4

Context: ...ten named feed-forward) layer in decoder.         decoder_attention_heads (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 4

Context: ...6):             Number of decoder layers.         decoder_ffn_dim (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `decoder_layerdrop`

Occurrences: 4

Context: ...1909.11556) for             more details.         decoder_layerdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `decoder_layers`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         decoder_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `decoder_start_token_id`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         decoder_start_token_id (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `encoder_attention_heads`

Occurrences: 5

Context: ...ten named feed-forward) layer in encoder.         encoder_attention_heads (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 4

Context: ...2):             Number of encoder layers.         encoder_ffn_dim (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `encoder_layerdrop`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         encoder_layerdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `encoder_layers`

Occurrences: 5

Context: ... passed when calling [`Speech2TextModel`]         encoder_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...he id of the beginning-of-sequence token.         eos_token_id (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         d_model (`int`, *optiona...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class Speech2TextConfig(PreTrainedCon...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...num_attention_heads": "encoder_attention_heads", "hidden_size": "d_model"}      def __init__(         self,    ...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `init_std`

Occurrences: 4

Context: ...vations inside the fully connected layer.         init_std (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `input_channels`

Occurrences: 4

Context: ...log-mel filter-bank             features.         input_channels (`int`, *optional*, defaults to 1):             A...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `input_feat_per_channel`

Occurrences: 4

Context: ...final one in the             conv module.         input_feat_per_channel (`int`, *optional*, defaults to 80):             ...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`Speech2TextModel`]        ...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `is_encoder_decoder`

Occurrences: 4

Context: ...lues attentions (not used by all models).         is_encoder_decoder (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...    ```"""      model_type = "speech_to_text"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {"num_a...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class S...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `max_source_positions`

Occurrences: 4

Context: ...     The id of the end-of-sequence token.         max_source_positions (`int`, *optional*, defaults to 6000):           ...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `max_target_positions`

Occurrences: 4

Context: ... that this model might ever be used with.         max_target_positions (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "speech_to_text"     keys_to_ignore_at_inferenc...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...rence = ["past_key_values"]     attribute_map = {"num_attention_heads": "encoder_attention_heads", "hidden_size": "d_mo...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `num_conv_layers`

Occurrences: 9

Context: ...just in case (e.g., 512 or 1024 or 2048).         num_conv_layers (`int`, *optional*, defaults to 2):             N...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...p         self.use_cache = use_cache         self.num_hidden_layers = encoder_layers         self.scale_embedding = s...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...e scaled by the square root of `d_model`.         pad_token_id (`int`, *optional*, defaults to 1):             P...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...eech_to_text"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {"num_attention_heads": "en...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `scale_embedding`

Occurrences: 4

Context: ...D of the decoder when decoding sequences.         scale_embedding (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `speech_to_text`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "speech_to_text"     keys_to_ignore_at_inference = ["past_key_val...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...vector.      Example:      ```python     >>> from transformers import Speech2TextConfig, Speech2TextModel      >...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         dec...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...1909.11556) for             more details.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_speech_to_text.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 10000):          ...

[View in documentation](configuration_speech_to_text.py_docs.md)

