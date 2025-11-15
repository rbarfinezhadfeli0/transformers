# Keywords: configuration_clipseg.py

**File**: `src/transformers/models/clipseg/configuration_clipseg.py`
**Keywords extracted**: 58

---

## Keyword Index

### `CLIPSegConfig`

Occurrences: 8

Context: ..._eps         self.hidden_act = hidden_act   class CLIPSegConfig(PreTrainedConfig):     r"""     [`CLIPSegConfig`]...

[View in documentation](configuration_clipseg.py_docs.md)

### `CLIPSegTextConfig`

Occurrences: 14

Context: ...g   logger = logging.get_logger(__name__)   class CLIPSegTextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_clipseg.py_docs.md)

### `CLIPSegVisionConfig`

Occurrences: 14

Context: ...elf.attention_dropout = attention_dropout   class CLIPSegVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_clipseg.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_clipseg.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_clipseg.py_docs.md)

### `__init__`

Occurrences: 7

Context: ...del"     base_config_key = "text_config"      def __init__(         self,         vocab_size=49408,         ...

[View in documentation](configuration_clipseg.py_docs.md)

### `attention_dropout`

Occurrences: 8

Context: ...n used by the layer normalization layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_clipseg.py_docs.md)

### `base_config_key`

Occurrences: 2

Context: ...```"""      model_type = "clipseg_text_model"     base_config_key = "text_config"      def __init__(         self, ...

[View in documentation](configuration_clipseg.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...ults to 1):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 49406):          ...

[View in documentation](configuration_clipseg.py_docs.md)

### `clipseg_text_model`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "clipseg_text_model"     base_config_key = "text_config"      def __i...

[View in documentation](configuration_clipseg.py_docs.md)

### `clipseg_vision_model`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "clipseg_vision_model"     base_config_key = "vision_config"      def _...

[View in documentation](configuration_clipseg.py_docs.md)

### `conditional_layer`

Occurrences: 4

Context: ...rward) layers in the Transformer decoder.         conditional_layer (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_clipseg.py_docs.md)

### `config_text`

Occurrences: 2

Context: ...IPSegText and CLIPSegVision configuration     >>> config_text = CLIPSegTextConfig()     >>> config_vision = CLI...

[View in documentation](configuration_clipseg.py_docs.md)

### `config_vision`

Occurrences: 2

Context: ...    >>> config_text = CLIPSegTextConfig()     >>> config_vision = CLIPSegVisionConfig()      >>> config = CLIPSeg...

[View in documentation](configuration_clipseg.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...cense. """CLIPSeg model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_clipseg.py_docs.md)

### `decoder_attention_dropout`

Occurrences: 4

Context: ...ttention heads in the decoder of CLIPSeg.         decoder_attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_clipseg.py_docs.md)

### `decoder_hidden_act`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         decoder_hidden_act (`str` or `function`, *optional*, defaults to `"q...

[View in documentation](configuration_clipseg.py_docs.md)

### `decoder_intermediate_size`

Occurrences: 4

Context: ..."gelu_new"` `"quick_gelu"` are supported.         decoder_intermediate_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_clipseg.py_docs.md)

### `decoder_num_attention_heads`

Occurrences: 4

Context: ...lity to reduce the CLIP vision embedding.         decoder_num_attention_heads (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_clipseg.py_docs.md)

### `default`

Occurrences: 4

Context: ...         )                     # If inferred from default argument values (just to be super careful)       ...

[View in documentation](configuration_clipseg.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 49407):          ...

[View in documentation](configuration_clipseg.py_docs.md)

### `extract_layers`

Occurrences: 4

Context: ... per the original CLIPSeg implementation.         extract_layers (`list[int]`, *optional*, defaults to `[3, 6, 9]`...

[View in documentation](configuration_clipseg.py_docs.md)

### `gelu_new`

Occurrences: 3

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_nor...

[View in documentation](configuration_clipseg.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class CLIPSegTextConfig(PreTrainedCon...

[View in documentation](configuration_clipseg.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...just in case (e.g., 512 or 1024 or 2048).         hidden_act (`str` or `function`, *optional*, defaults to `"q...

[View in documentation](configuration_clipseg.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...ds` passed when calling [`CLIPSegModel`].         hidden_size (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_clipseg.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...            The number of input channels.         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_clipseg.py_docs.md)

### `initializer_factor`

Occurrences: 9

Context: ...zer for initializing all weight matrices.         initializer_factor (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_clipseg.py_docs.md)

### `initializer_range`

Occurrences: 8

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_clipseg.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented             by the `inputs_ids` passed when calling [`CLIPSegModel`].         hi...

[View in documentation](configuration_clipseg.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ... the encoder layers and the pooler layer.         intermediate_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_clipseg.py_docs.md)

### `layer_norm_eps`

Occurrences: 8

Context: ..."gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_clipseg.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class C...

[View in documentation](configuration_clipseg.py_docs.md)

### `logit_scale`

Occurrences: 1

Context: ...to 2.6592):             The initial value of the *logit_scale* parameter. Default is used as per the original C...

[View in documentation](configuration_clipseg.py_docs.md)

### `logit_scale_init_value`

Occurrences: 4

Context: ...ity of text and vision projection layers.         logit_scale_init_value (`float`, *optional*, defaults to 2.6592):       ...

[View in documentation](configuration_clipseg.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         max_position_embeddings (`int`, *optional*, defaults to 77):             ...

[View in documentation](configuration_clipseg.py_docs.md)

### `model_type`

Occurrences: 3

Context: ... >>> configuration = model.config     ```"""      model_type = "clipseg_text_model"     base_config_key = "tex...

[View in documentation](configuration_clipseg.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_clipseg.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_clipseg.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...orward) layer in the Transformer encoder.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_clipseg.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ... for initialization             testing).         pad_token_id (`int`, *optional*, defaults to 1):             P...

[View in documentation](configuration_clipseg.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_clipseg.py_docs.md)

### `projection_dim`

Occurrences: 4

Context: ...ed to initialize [`CLIPSegVisionConfig`].         projection_dim (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_clipseg.py_docs.md)

### `quick_gelu`

Occurrences: 9

Context: ...t (`str` or `function`, *optional*, defaults to `"quick_gelu"`):             The non-linear activation functio...

[View in documentation](configuration_clipseg.py_docs.md)

### `reduce_dim`

Occurrences: 4

Context: ...rough the frozen visual backbone of CLIP.         reduce_dim (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_clipseg.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...ision)     ```"""      model_type = "clipseg"     sub_configs = {"text_config": CLIPSegTextConfig, "vision_conf...

[View in documentation](configuration_clipseg.py_docs.md)

### `text_config`

Occurrences: 22

Context: ...ype = "clipseg_text_model"     base_config_key = "text_config"      def __init__(         self,         vocab_s...

[View in documentation](configuration_clipseg.py_docs.md)

### `text_config_dict`

Occurrences: 10

Context: ...ch causes a lot         # of confusion!).         text_config_dict = kwargs.pop("text_config_dict", None)         vi...

[View in documentation](configuration_clipseg.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...nfig_dict = CLIPSegTextConfig(**text_config_dict).to_dict()              # Give a warning if the values exi...

[View in documentation](configuration_clipseg.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ken id.      Example:      ```python     >>> from transformers import CLIPSegTextConfig, CLIPSegTextModel      >...

[View in documentation](configuration_clipseg.py_docs.md)

### `transformers_version`

Occurrences: 2

Context: ..._config and value != text_config[key] and key != "transformers_version":                     # If specified in `text_con...

[View in documentation](configuration_clipseg.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         ini...

[View in documentation](configuration_clipseg.py_docs.md)

### `use_complex_transposed_convolution`

Occurrences: 4

Context: ...odulation). If 0, the last layer is used.         use_complex_transposed_convolution (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_clipseg.py_docs.md)

### `vision_config`

Occurrences: 22

Context: ...e = "clipseg_vision_model"     base_config_key = "vision_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_clipseg.py_docs.md)

### `vision_config_dict`

Occurrences: 10

Context: ...ct = kwargs.pop("text_config_dict", None)         vision_config_dict = kwargs.pop("vision_config_dict", None)         ...

[View in documentation](configuration_clipseg.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 49408):          ...

[View in documentation](configuration_clipseg.py_docs.md)

