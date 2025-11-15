# Keywords: configuration_granite_speech.py

**File**: `src/transformers/models/granite_speech/configuration_granite_speech.py`
**Keywords extracted**: 39

---

## Keyword Index

### `AutoConfig`

Occurrences: 5

Context: ...eTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   class GraniteSpeechEncoderConfig(PreTrainedConf...

[View in documentation](configuration_granite_speech.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 5

Context: ..._utils import PreTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   class GraniteSpeechEncoderConfig(Pr...

[View in documentation](configuration_granite_speech.py_docs.md)

### `GraniteConfig`

Occurrences: 1

Context: ...nion[AutoConfig, dict]`, *optional*, defaults to `GraniteConfig`):             The config object or dictionary of...

[View in documentation](configuration_granite_speech.py_docs.md)

### `GraniteSpeechConfig`

Occurrences: 5

Context: ...or         self.max_pos_emb = max_pos_emb   class GraniteSpeechConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_granite_speech.py_docs.md)

### `GraniteSpeechEncoderConfig`

Occurrences: 9

Context: ... ..auto import CONFIG_MAPPING, AutoConfig   class GraniteSpeechEncoderConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_granite_speech.py_docs.md)

### `GraniteSpeechForConditionalGeneration`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`GraniteSpeechForConditionalGeneration`]. It is used to instantiate an     Granite Speec...

[View in documentation](configuration_granite_speech.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](configuration_granite_speech.py_docs.md)

### `PreTrainedConfig`

Occurrences: 7

Context: ...te Speech."""  from ...configuration_utils import PreTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   c...

[View in documentation](configuration_granite_speech.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...   model_type = "granite_speech_encoder"      def __init__(         self,         input_dim=160,         num...

[View in documentation](configuration_granite_speech.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...    ```"""      model_type = "granite_speech"     attribute_map = {         "audio_token_id": "audio_token_index"...

[View in documentation](configuration_granite_speech.py_docs.md)

### `audio_token_id`

Occurrences: 1

Context: ...= "granite_speech"     attribute_map = {         "audio_token_id": "audio_token_index",     }     sub_configs = { ...

[View in documentation](configuration_granite_speech.py_docs.md)

### `audio_token_index`

Occurrences: 5

Context: ...ect or dictionary of the audio projector.         audio_token_index (`int`, *optional*, defaults to 49155):          ...

[View in documentation](configuration_granite_speech.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: .... """Config class for Granite Speech."""  from ...configuration_utils import PreTrainedConfig from ..auto import CONFIG...

[View in documentation](configuration_granite_speech.py_docs.md)

### `context_size`

Occurrences: 4

Context: ...ed to every other encoder block's output.         context_size (`int`, *optional*, defaults to 200):            ...

[View in documentation](configuration_granite_speech.py_docs.md)

### `conv_expansion_factor`

Occurrences: 4

Context: ...r 1D convolution in each conformer block.         conv_expansion_factor (`int`, *optional*, defaults to 2):             I...

[View in documentation](configuration_granite_speech.py_docs.md)

### `conv_kernel_size`

Occurrences: 4

Context: ...or fully connected layers in the encoder.         conv_kernel_size (`int`, *optional*, defaults to 15):             ...

[View in documentation](configuration_granite_speech.py_docs.md)

### `dim_head`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         dim_head (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_granite_speech.py_docs.md)

### `downsample_rate`

Occurrences: 4

Context: ...be activate when processing audio inputs.         downsample_rate (`int`, *optional*, defaults to 5):             D...

[View in documentation](configuration_granite_speech.py_docs.md)

### `encoder_config`

Occurrences: 11

Context: ...bject or dictionary of the text backbone.         encoder_config (`GraniteSpeechEncoderConfig`, *optional*):      ...

[View in documentation](configuration_granite_speech.py_docs.md)

### `feedforward_mult`

Occurrences: 5

Context: ...rmediate layers in the conformer encoder.         feedforward_mult (`int`, *optional*, defaults to 4):             M...

[View in documentation](configuration_granite_speech.py_docs.md)

### `granite_speech`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "granite_speech"     attribute_map = {         "audio_token_id": ...

[View in documentation](configuration_granite_speech.py_docs.md)

### `granite_speech_encoder`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "granite_speech_encoder"      def __init__(         self,         input_d...

[View in documentation](configuration_granite_speech.py_docs.md)

### `has_lora_adapter`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         has_lora_adapter (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_granite_speech.py_docs.md)

### `hidden_dim`

Occurrences: 5

Context: ...0):             Number of encoder blocks.         hidden_dim (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_granite_speech.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...o token index to encode the audio prompt.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_granite_speech.py_docs.md)

### `input_dim`

Occurrences: 4

Context: ...Config`] for more information.      Args:         input_dim (`int`, *optional*, defaults to 160):            ...

[View in documentation](configuration_granite_speech.py_docs.md)

### `max_pos_emb`

Occurrences: 4

Context: ...t size to be used in conformer attention.         max_pos_emb (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_granite_speech.py_docs.md)

### `model_type`

Occurrences: 8

Context: ... >>> configuration = model.config     ```"""      model_type = "granite_speech_encoder"      def __init__(    ...

[View in documentation](configuration_granite_speech.py_docs.md)

### `num_heads`

Occurrences: 4

Context: ... of size `hidden_dim * feedforward_mult`.         num_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_granite_speech.py_docs.md)

### `num_layers`

Occurrences: 4

Context: ...of the first hidden layer of the encoder.         num_layers (`int`, *optional*, defaults to 10):             ...

[View in documentation](configuration_granite_speech.py_docs.md)

### `output_dim`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         output_dim (`int`, *optional*, defaults to 42):             ...

[View in documentation](configuration_granite_speech.py_docs.md)

### `projector_config`

Occurrences: 13

Context: ...ionary of the Granite Speech CTC Encoder.         projector_config (`Union[AutoConfig, dict]`, *optional*, defaults ...

[View in documentation](configuration_granite_speech.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ... "audio_token_id": "audio_token_index",     }     sub_configs = {         "text_config": AutoConfig,         "e...

[View in documentation](configuration_granite_speech.py_docs.md)

### `text_config`

Occurrences: 13

Context: ...Config`] for more information.      Args:         text_config (`Union[AutoConfig, dict]`, *optional*, defaults ...

[View in documentation](configuration_granite_speech.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...utions.      Example:      ```python     >>> from transformers import GraniteSpeechEncoderConfig, GraniteSpeechC...

[View in documentation](configuration_granite_speech.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         has...

[View in documentation](configuration_granite_speech.py_docs.md)

### `window_size`

Occurrences: 4

Context: ...ple rate for the audio feature extractor.         window_size (`int`, *optional*, defaults to 15):             ...

[View in documentation](configuration_granite_speech.py_docs.md)

