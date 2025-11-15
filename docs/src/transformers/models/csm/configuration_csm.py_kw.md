# Keywords: configuration_csm.py

**File**: `src/transformers/models/csm/configuration_csm.py`
**Keywords extracted**: 71

---

## Keyword Index

### `AutoConfig`

Occurrences: 4

Context: ...ort logging from ..auto.configuration_auto import AutoConfig   logger = logging.get_logger(__name__)   class C...

[View in documentation](configuration_csm.py_docs.md)

### `CsmConfig`

Occurrences: 6

Context: ...eta)         rope_config_validation(self)   class CsmConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_csm.py_docs.md)

### `CsmDepthDecoder`

Occurrences: 3

Context: ...ults to 2051):             Vocabulary size of the CsmDepthDecoder model. Defines the number of different audio toke...

[View in documentation](configuration_csm.py_docs.md)

### `CsmDepthDecoderConfig`

Occurrences: 10

Context: ...g   logger = logging.get_logger(__name__)   class CsmDepthDecoderConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_csm.py_docs.md)

### `CsmDepthDecoderModel`

Occurrences: 2

Context: ...iguration class to store the configuration of a [`CsmDepthDecoderModel`]. It is used to instantiate an CSM depth decoder...

[View in documentation](configuration_csm.py_docs.md)

### `CsmForConditionalGeneration`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`CsmForConditionalGeneration`]. It is used to instantiate an CSM     model acc...

[View in documentation](configuration_csm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Sesame and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_csm.py_docs.md)

### `Optional`

Occurrences: 50

Context: ...imitations under the License.  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_csm.py_docs.md)

### `PreTrainedConfig`

Occurrences: 9

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_csm.py_docs.md)

### `RopeParameters`

Occurrences: 7

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_csm.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...("tie_word_embeddings", False):             raise ValueError("`tie_word_embeddings=True` is not supported for ...

[View in documentation](configuration_csm.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...gnore_at_inference = ["past_key_values"]      def __init__(         self,         num_codebooks: Optional[in...

[View in documentation](configuration_csm.py_docs.md)

### `attention_bias`

Occurrences: 8

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_csm.py_docs.md)

### `attention_dropout`

Occurrences: 8

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_csm.py_docs.md)

### `audio_eos_token_id`

Occurrences: 4

Context: ...        Audio token id in the text input.         audio_eos_token_id (`int`, *optional*, defaults to 128003):         ...

[View in documentation](configuration_csm.py_docs.md)

### `audio_token_id`

Occurrences: 4

Context: ...al*):             End of stream token id.         audio_token_id (`int`, *optional*, defaults to 128002):         ...

[View in documentation](configuration_csm.py_docs.md)

### `backbone_hidden_size`

Occurrences: 4

Context: ...del responsible for tokenizing the audio.         backbone_hidden_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_csm.py_docs.md)

### `base_config_key`

Occurrences: 2

Context: ..."      model_type = "csm_depth_decoder_model"     base_config_key = "depth_decoder_config"     keys_to_ignore_at_in...

[View in documentation](configuration_csm.py_docs.md)

### `bos_token_id`

Occurrences: 8

Context: ...s to 2050):             Padding token id.         bos_token_id (`int`, *optional*):             Beginning of str...

[View in documentation](configuration_csm.py_docs.md)

### `codebook_eos_token_id`

Occurrences: 4

Context: ...    Padding token id for codebook tokens.         codebook_eos_token_id (`int`, *optional*, defaults to 0):             E...

[View in documentation](configuration_csm.py_docs.md)

### `codebook_pad_token_id`

Occurrences: 4

Context: ...to 128002):             Padding token id.         codebook_pad_token_id (`int`, *optional*, defaults to 2050):           ...

[View in documentation](configuration_csm.py_docs.md)

### `codec_config`

Occurrences: 12

Context: ...     Configuration for the depth decoder.         codec_config (`PreTrainedConfig`, *optional*):             Con...

[View in documentation](configuration_csm.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...e_params from ...utils import logging from ..auto.configuration_auto import AutoConfig   logger = logging.get_logger(_...

[View in documentation](configuration_csm.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...he License.  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_csm.py_docs.md)

### `csm_config`

Occurrences: 1

Context: ...""      model_type = "csm"     base_config_key = "csm_config"     keys_to_ignore_at_inference = ["past_key_val...

[View in documentation](configuration_csm.py_docs.md)

### `csm_depth_decoder_model`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "csm_depth_decoder_model"     base_config_key = "depth_decoder_config"    ...

[View in documentation](configuration_csm.py_docs.md)

### `depth_decoder_config`

Occurrences: 13

Context: ... "csm_depth_decoder_model"     base_config_key = "depth_decoder_config"     keys_to_ignore_at_inference = ["past_key_val...

[View in documentation](configuration_csm.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...`):             Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers.         h...

[View in documentation](configuration_csm.py_docs.md)

### `eos_token_id`

Occurrences: 8

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*):             End of stream to...

[View in documentation](configuration_csm.py_docs.md)

### `for_model`

Occurrences: 2

Context: ... None:             self.codec_config = AutoConfig.for_model("mimi")             logger.info("codec_config is ...

[View in documentation](configuration_csm.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...  Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers.         head_dim (`int`...

[View in documentation](configuration_csm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...uration_auto import AutoConfig   logger = logging.get_logger(__name__)   class CsmDepthDecoderConfig(PreTraine...

[View in documentation](configuration_csm.py_docs.md)

### `head_dim`

Occurrences: 10

Context: ...j and gate_proj layers in the MLP layers.         head_dim (`int`, *optional*):             The attention he...

[View in documentation](configuration_csm.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...ult to             `num_attention_heads`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_csm.py_docs.md)

### `hidden_size`

Occurrences: 12

Context: ...that can be represented by each codebook.         hidden_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_csm.py_docs.md)

### `initializer_range`

Occurrences: 8

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_csm.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 8192):           ...

[View in documentation](configuration_csm.py_docs.md)

### `is_decoder`

Occurrences: 2

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, d...

[View in documentation](configuration_csm.py_docs.md)

### `key_value`

Occurrences: 2

Context: ...defaults to 2):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_csm.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 2

Context: ...     base_config_key = "depth_decoder_config"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_csm.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging from ..auto.configuration_auto import AutoConfig ...

[View in documentation](configuration_csm.py_docs.md)

### `max_position_embeddings`

Occurrences: 10

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 33):             ...

[View in documentation](configuration_csm.py_docs.md)

### `mlp_bias`

Occurrences: 8

Context: ...ut ratio for the attention probabilities.         mlp_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_csm.py_docs.md)

### `model_type`

Occurrences: 2

Context: ... >>> configuration = model.config     ```"""      model_type = "csm_depth_decoder_model"     base_config_key =...

[View in documentation](configuration_csm.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_csm.py_docs.md)

### `num_attention_heads`

Occurrences: 17

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_csm.py_docs.md)

### `num_codebooks`

Occurrences: 8

Context: ...onfig`] for more information.       Args:         num_codebooks (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_csm.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_csm.py_docs.md)

### `num_key_value_heads`

Occurrences: 16

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_csm.py_docs.md)

### `pad_token_id`

Occurrences: 8

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, defaults to 2050):           ...

[View in documentation](configuration_csm.py_docs.md)

### `past_key_values`

Occurrences: 2

Context: ...coder_config"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         num_co...

[View in documentation](configuration_csm.py_docs.md)

### `rms_norm_eps`

Occurrences: 8

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_csm.py_docs.md)

### `rope_config_validation`

Occurrences: 3

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_csm.py_docs.md)

### `rope_parameters`

Occurrences: 10

Context: ...al*):             End of stream token id.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_csm.py_docs.md)

### `rope_scaling`

Occurrences: 8

Context: ...// self.num_attention_heads         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_csm.py_docs.md)

### `rope_theta`

Occurrences: 10

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_csm.py_docs.md)

### `standardize_rope_params`

Occurrences: 3

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging from ..auto.configur...

[View in documentation](configuration_csm.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     sub_configs = {         "codec_config": AutoConfig,         "...

[View in documentation](configuration_csm.py_docs.md)

### `text_vocab_size`

Occurrences: 4

Context: ...that can be represented by each codebook.         text_vocab_size (`int`, *optional*, defaults to 128256):         ...

[View in documentation](configuration_csm.py_docs.md)

### `tie_codebooks_embeddings`

Occurrences: 4

Context: ...ult to hidden_size // num_attention_heads         tie_codebooks_embeddings (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_csm.py_docs.md)

### `tie_word_embeddings`

Occurrences: 6

Context: ...,         **kwargs,     ):         if kwargs.pop("tie_word_embeddings", False):             raise ValueError("`tie_word...

[View in documentation](configuration_csm.py_docs.md)

### `transformers`

Occurrences: 2

Context: .../ num_attention_heads      ```python     >>> from transformers import CsmDepthDecoder, CsmDepthDecoderConfig    ...

[View in documentation](configuration_csm.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_csm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_csm.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...to `False`):             Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers...

[View in documentation](configuration_csm.py_docs.md)

### `use_cache`

Occurrences: 8

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_csm.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...kbone model used with this depth decoder.         vocab_size (`int`, *optional*, defaults to 2051):           ...

[View in documentation](configuration_csm.py_docs.md)

