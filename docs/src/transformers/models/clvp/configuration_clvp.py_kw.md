# Keywords: configuration_clvp.py

**File**: `src/transformers/models/clvp/configuration_clvp.py`
**Keywords extracted**: 83

---

## Keyword Index

### `ClvpConditioningEncoder`

Occurrences: 2

Context: ... Denotes the number of self attention layers in [`ClvpConditioningEncoder`].         activation_function (`str`, *optional*...

[View in documentation](configuration_clvp.py_docs.md)

### `ClvpConfig`

Occurrences: 9

Context: ... load only text or speech configs from the nested ClvpConfig.         if config_type not in cls.base_config_ke...

[View in documentation](configuration_clvp.py_docs.md)

### `ClvpDecoder`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`ClvpDecoder`]. It is used to instantiate a CLVP     Decoder M...

[View in documentation](configuration_clvp.py_docs.md)

### `ClvpDecoderConfig`

Occurrences: 12

Context: ...turn cls.from_dict(config_dict, **kwargs)   class ClvpDecoderConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_clvp.py_docs.md)

### `ClvpEncoder`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`ClvpEncoder`]. It is used to instantiate a CLVP     text or C...

[View in documentation](configuration_clvp.py_docs.md)

### `ClvpEncoderConfig`

Occurrences: 16

Context: ...g   logger = logging.get_logger(__name__)   class ClvpEncoderConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_clvp.py_docs.md)

### `ClvpModelForConditionalGeneration`

Occurrences: 5

Context: ...quence token id, used in the method             [`ClvpModelForConditionalGeneration.fix_speech_decoder_output()`] to correct decoder ...

[View in documentation](configuration_clvp.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_clvp.py_docs.md)

### `PathLike`

Occurrences: 1

Context: ...cls, pretrained_model_name_or_path: Union[str, os.PathLike], config_type: str = "text_config", **kwargs     ...

[View in documentation](configuration_clvp.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ... import Union  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_clvp.py_docs.md)

### `Union`

Occurrences: 2

Context: ...el configuration"""  import os from typing import Union  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_clvp.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ype not in cls.base_config_key:             raise ValueError(                 f"We can only load either 'text_...

[View in documentation](configuration_clvp.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...g_key = ["text_config", "speech_config"]      def __init__(         self,         vocab_size=256,         hi...

[View in documentation](configuration_clvp.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...on layers in [`ClvpConditioningEncoder`].         activation_function (`str`, *optional*, defaults to `"gelu_new"`):   ...

[View in documentation](configuration_clvp.py_docs.md)

### `attention_dropout`

Occurrences: 8

Context: ...n used by the layer normalization layers.         attention_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_clvp.py_docs.md)

### `base_config_key`

Occurrences: 3

Context: ...g     ```"""      model_type = "clvp_encoder"     base_config_key = ["text_config", "speech_config"]      def __ini...

[View in documentation](configuration_clvp.py_docs.md)

### `bos_token_id`

Occurrences: 12

Context: ... for initialization             testing).         bos_token_id (`int`, *optional*, defaults to 255):            ...

[View in documentation](configuration_clvp.py_docs.md)

### `cls_index`

Occurrences: 4

Context: .... `"last"`, `"first"`, `"mean"` and             `"cls_index"` are supported.         initializer_factor (`flo...

[View in documentation](configuration_clvp.py_docs.md)

### `clvp_decoder`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "clvp_decoder"     base_config_key = "decoder_config"      def ...

[View in documentation](configuration_clvp.py_docs.md)

### `clvp_dev`

Occurrences: 12

Context: ...n to that of the encoder of the CLVP     [susnato/clvp_dev](https://huggingface.co/susnato/clvp_dev) archite...

[View in documentation](configuration_clvp.py_docs.md)

### `clvp_encoder`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "clvp_encoder"     base_config_key = ["text_config", "speech_co...

[View in documentation](configuration_clvp.py_docs.md)

### `config_dict`

Occurrences: 8

Context: ...ype: str = "text_config", **kwargs     ):         config_dict, kwargs = cls.get_config_dict(pretrained_model_na...

[View in documentation](configuration_clvp.py_docs.md)

### `config_speech`

Occurrences: 2

Context: ...    >>> config_text = ClvpEncoderConfig()     >>> config_speech = ClvpEncoderConfig()     >>> decoder_config = Cl...

[View in documentation](configuration_clvp.py_docs.md)

### `config_text`

Occurrences: 2

Context: ...LVP speech and CLVP decoder configuration     >>> config_text = ClvpEncoderConfig()     >>> config_speech = Clv...

[View in documentation](configuration_clvp.py_docs.md)

### `config_type`

Occurrences: 5

Context: ...ined_model_name_or_path: Union[str, os.PathLike], config_type: str = "text_config", **kwargs     ):         con...

[View in documentation](configuration_clvp.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...n"""  import os from typing import Union  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_clvp.py_docs.md)

### `decoder_config`

Occurrences: 13

Context: ...odel_type = "clvp_decoder"     base_config_key = "decoder_config"      def __init__(         self,         vocab_s...

[View in documentation](configuration_clvp.py_docs.md)

### `decoder_configuration`

Occurrences: 2

Context: ...with susnato/clvp_dev style configuration     >>> decoder_configuration = ClvpDecoderConfig()      >>> # Initializing a C...

[View in documentation](configuration_clvp.py_docs.md)

### `decoder_fixing_codes`

Occurrences: 4

Context: ... for initialization             testing).         decoder_fixing_codes (`list`, *optional*, defaults to `[83, 45, 45, 24...

[View in documentation](configuration_clvp.py_docs.md)

### `embd_pdrop`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         embd_pdrop (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_clvp.py_docs.md)

### `encoder_configuration`

Occurrences: 2

Context: ...with susnato/clvp_dev style configuration     >>> encoder_configuration = ClvpEncoderConfig()      >>> # Initializing a C...

[View in documentation](configuration_clvp.py_docs.md)

### `eos_token_id`

Occurrences: 12

Context: ...          Beginning of sequence token id.         eos_token_id (`int`, *optional*, defaults to 0):             E...

[View in documentation](configuration_clvp.py_docs.md)

### `feature_size`

Occurrences: 4

Context: ...er_output()`] to correct decoder outputs.         feature_size (`int`, *optional*, defaults to 80):             ...

[View in documentation](configuration_clvp.py_docs.md)

### `fix_speech_decoder_output`

Occurrences: 2

Context: ...d             [`ClvpModelForConditionalGeneration.fix_speech_decoder_output()`] to correct decoder outputs.         feature_s...

[View in documentation](configuration_clvp.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ... yield errors."             )          return cls.from_dict(config_dict, **kwargs)   class ClvpDecoderConfig(...

[View in documentation](configuration_clvp.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...eos_token_id, **kwargs)      @classmethod     def from_pretrained(         cls, pretrained_model_name_or_path: Unio...

[View in documentation](configuration_clvp.py_docs.md)

### `gelu_new`

Occurrences: 4

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_nor...

[View in documentation](configuration_clvp.py_docs.md)

### `get_config_dict`

Occurrences: 1

Context: ...**kwargs     ):         config_dict, kwargs = cls.get_config_dict(pretrained_model_name_or_path, **kwargs)         ...

[View in documentation](configuration_clvp.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class ClvpEncoderConfig(PreTrainedCon...

[View in documentation](configuration_clvp.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_clvp.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ...ocabulary size of the CLVP Encoder model.         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_clvp.py_docs.md)

### `image_config`

Occurrences: 1

Context: ...g = ClvpDecoderConfig()             logger.info("`image_config` is `None`. initializing the `ClvpDecoderConfig` ...

[View in documentation](configuration_clvp.py_docs.md)

### `initializer_factor`

Occurrences: 12

Context: ...             `"cls_index"` are supported.         initializer_factor (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_clvp.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...to use in the layer normalization layers.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_clvp.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         intermediate_size (`int`, *optional*, defaults to 1536):           ...

[View in documentation](configuration_clvp.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...hat strategy to use to get pooler_output from the last_hidden_state. `"last"`, `"first"`, `"mean"` and             `"...

[View in documentation](configuration_clvp.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ..."gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_clvp.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 4

Context: ...     The dropout ratio for the attention.         layer_norm_epsilon (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_clvp.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class C...

[View in documentation](configuration_clvp.py_docs.md)

### `logit_scale`

Occurrences: 1

Context: ...to 2.6592):             The initial value of the *logit_scale* parameter. Default is used as per the original C...

[View in documentation](configuration_clvp.py_docs.md)

### `logit_scale_init_value`

Occurrences: 4

Context: ...ity of text and speech projection layers.         logit_scale_init_value (`float`, *optional*, defaults to 2.6592):       ...

[View in documentation](configuration_clvp.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...            Vocabulary size of the model.         max_position_embeddings (`int`, *optional*, defaults to 608):            ...

[View in documentation](configuration_clvp.py_docs.md)

### `max_text_tokens`

Occurrences: 4

Context: ...n_positions`             in `GPT2Config`.         max_text_tokens (`int`, *optional*, defaults to 404):            ...

[View in documentation](configuration_clvp.py_docs.md)

### `model_type`

Occurrences: 10

Context: ... >>> configuration = model.config     ```"""      model_type = "clvp_encoder"     base_config_key = ["text_con...

[View in documentation](configuration_clvp.py_docs.md)

### `n_inner`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         n_inner (`int`, *optional*):             Dimensionality o...

[View in documentation](configuration_clvp.py_docs.md)

### `n_positions`

Occurrences: 2

Context: ...t this model might ever be used with. Similar to `n_positions`             in `GPT2Config`.         max_text_to...

[View in documentation](configuration_clvp.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_clvp.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ... Dimensionality of the projection vector.         num_hidden_layers (`int`, *optional*, defaults to 20):             ...

[View in documentation](configuration_clvp.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...hether the projection outputs should have `config.num_labels` or `config.hidden_size` classes.         summary...

[View in documentation](configuration_clvp.py_docs.md)

### `num_mel_attn_blocks`

Occurrences: 4

Context: ...ne` will set it to 4 times `hidden_size`.         num_mel_attn_blocks (`int`, *optional*, defaults to 6):             D...

[View in documentation](configuration_clvp.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ..."mean"`):             What strategy to use to get pooler_output from the last_hidden_state. `"last"`, `"first"`, ...

[View in documentation](configuration_clvp.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 2

Context: ...classmethod     def from_pretrained(         cls, pretrained_model_name_or_path: Union[str, os.PathLike], config_type: str = "tex...

[View in documentation](configuration_clvp.py_docs.md)

### `projection_dim`

Occurrences: 8

Context: ...orward) layer in the Transformer encoder.         projection_dim (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_clvp.py_docs.md)

### `quick_gelu`

Occurrences: 1

Context: ...            `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`,...

[View in documentation](configuration_clvp.py_docs.md)

### `resid_pdrop`

Occurrences: 4

Context: ...u", "silu", "gelu", "tanh", "gelu_new"]`.         resid_pdrop (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_clvp.py_docs.md)

### `rotary_embedding`

Occurrences: 1

Context: ..., defaults to `True`):             Whether to use rotary_embedding or not.         use_attention_bias (`bool`, *opti...

[View in documentation](configuration_clvp.py_docs.md)

### `speech_config`

Occurrences: 14

Context: ...p_encoder"     base_config_key = ["text_config", "speech_config"]      def __init__(         self,         vocab_...

[View in documentation](configuration_clvp.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...r_config)     ```"""      model_type = "clvp"     sub_configs = {         "text_config": ClvpEncoderConfig,    ...

[View in documentation](configuration_clvp.py_docs.md)

### `summary_activation`

Occurrences: 4

Context: ...a projection after the vector extraction.         summary_activation (`str`, *optional*):             Pass `"tanh"` fo...

[View in documentation](configuration_clvp.py_docs.md)

### `summary_first_dropout`

Occurrences: 4

Context: ..._labels` or `config.hidden_size` classes.         summary_first_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_clvp.py_docs.md)

### `summary_proj_to_labels`

Occurrences: 4

Context: ...other value will result in no activation.         summary_proj_to_labels (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_clvp.py_docs.md)

### `summary_type`

Occurrences: 8

Context: ...y and Value layers during self attention.         summary_type (`str`, *optional*, defaults to `"mean"`):       ...

[View in documentation](configuration_clvp.py_docs.md)

### `summary_use_proj`

Occurrences: 4

Context: ...mplemented now, use multi-head attention.         summary_use_proj (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_clvp.py_docs.md)

### `text_config`

Occurrences: 15

Context: ...del_type = "clvp_encoder"     base_config_key = ["text_config", "speech_config"]      def __init__(         sel...

[View in documentation](configuration_clvp.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ken id.      Example:      ```python     >>> from transformers import ClvpEncoderConfig, ClvpEncoder      >>> # ...

[View in documentation](configuration_clvp.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         sum...

[View in documentation](configuration_clvp.py_docs.md)

### `typing`

Occurrences: 1

Context: ...e. """CLVP model configuration"""  import os from typing import Union  from ...configuration_utils import ...

[View in documentation](configuration_clvp.py_docs.md)

### `use_attention_bias`

Occurrences: 8

Context: ...  Whether to use rotary_embedding or not.         use_attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_clvp.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...used after the projection and activation.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_clvp.py_docs.md)

### `use_rotary_embedding`

Occurrences: 4

Context: ...eed-forward layers in [`ClvpEncoderMLP`].         use_rotary_embedding (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_clvp.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_clvp.py_docs.md)

