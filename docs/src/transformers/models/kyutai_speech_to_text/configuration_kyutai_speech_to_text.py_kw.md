# Keywords: configuration_kyutai_speech_to_text.py

**File**: `src/transformers/models/kyutai_speech_to_text/configuration_kyutai_speech_to_text.py`
**Keywords extracted**: 60

---

## Keyword Index

### `AutoConfig`

Occurrences: 4

Context: ...ort logging from ..auto.configuration_auto import AutoConfig   logger = logging.get_logger(__name__)   class K...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextConfig`

Occurrences: 5

Context: ...g   logger = logging.get_logger(__name__)   class KyutaiSpeechToTextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextForConditionalGeneration`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`KyutaiSpeechToTextForConditionalGeneration`].     It is used to instantiate a Kyutai Speech-...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `Optional`

Occurrences: 24

Context: ...mitations under the License.s  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `PreTrainedConfig`

Occurrences: 8

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ze         if ffn_dim % 2 == 1:             raise ValueError(f"`ffn_dim={ffn_dim}` must be even.")         sel...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...b_configs = {"codec_config": AutoConfig}      def __init__(         self,         codebook_vocab_size: Optio...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...If not specified, will default to `3000`.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `audio_bos_token_id`

Occurrences: 4

Context: ... audio codebooks for each audio channels.         audio_bos_token_id (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `audio_encoder_config`

Occurrences: 1

Context: ...f keyword arguments. Notably:                 - **audio_encoder_config** ([`PreTrainedConfig`], *optional*) -- An instan...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `audio_pad_token_id`

Occurrences: 4

Context: ...g of stream token id for codebook tokens.         audio_pad_token_id (`int`, *optional*, defaults to 69569):          ...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...ults to 3):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 48000):          ...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `codebook_vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         codebook_vocab_size (`int`, *optional*, defaults to 2049):           ...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `codec_config`

Occurrences: 13

Context: ...nning of stream token id for text tokens.         codec_config (`PreTrainedConfig`, *optional*):             Con...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...e_params from ...utils import logging from ..auto.configuration_auto import AutoConfig   logger = logging.get_logger(_...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...e License.s  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `depth__config`

Occurrences: 1

Context: ...nes the audio encoder config.                 - **depth__config** ([`PreTrainedConfig`], *optional*) -- An instan...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `ffn_dim`

Occurrences: 7

Context: ...ut ratio for the attention probabilities.         ffn_dim (`int`, *optional*, defaults to 11264):          ...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `for_model`

Occurrences: 2

Context: ... None:             self.codec_config = AutoConfig.for_model("mimi")             logger.info("codec_config is ...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `frame_size`

Occurrences: 2

Context: ...  self.num_codebooks = num_codebooks         self.frame_size = self.codec_config.frame_size          self.audi...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...uration_auto import AutoConfig   logger = logging.get_logger(__name__)   class KyutaiSpeechToTextConfig(PreTra...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `head_dim`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         head_dim (`int`, *optional*, defaults to `hidden_size // n...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...input_ids` passed when calling the model.         hidden_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...            The attention head dimension.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `input_ids` passed when calling the model.         hidden_si...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         sliding_window (`int`, *optional*,...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ..."""      model_type = "kyutai_speech_to_text"     keys_to_ignore_at_inference = ["past_key_values"]     sub_configs = {"codec_c...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `kyutai_speech_to_text`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "kyutai_speech_to_text"     keys_to_ignore_at_inference = ["past_key_val...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging from ..auto.configuration_auto import AutoConfig ...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...ult to             `num_attention_heads`.         max_position_embeddings (`int`, *optional*, defaults to 750):            ...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "kyutai_speech_to_text"     keys_to_ignore_at_i...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...8):             Number of decoder layers.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `num_codebooks`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         num_codebooks (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...and the pooler layer of the main decoder.         num_hidden_layers (`int`, *optional*, defaults to 48):             ...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...ttention layer in the main decoder block.         num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...        Whether to tie weight embeddings.         pad_token_id (`int`, *optional*, defaults to 3):             P...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...eech_to_text"     keys_to_ignore_at_inference = ["past_key_values"]     sub_configs = {"codec_config": AutoConfig} ...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ... in the main decoder block. Must be even.         rms_norm_eps (`float`, *optional*, defaults to 1e-08):        ...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...just in case (e.g., 512 or 1024 or 2048).         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...ing_window = sliding_window         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `sliding_window`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         sliding_window (`int`, *optional*, defaults to 375):            ...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging from ..auto.configur...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     sub_configs = {"codec_config": AutoConfig}      def __init__(...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...    Padding token id for codebook tokens.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...config.       Example:     ```python     >>> from transformers import KyutaiSpeechToTextConfig, KyutaiSpeechToTe...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         use...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `typing`

Occurrences: 1

Context: ...sions and # limitations under the License.s  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...that can be represented by each codebook.         vocab_size (`int`, *optional*, defaults to 4001):           ...

[View in documentation](configuration_kyutai_speech_to_text.py_docs.md)

