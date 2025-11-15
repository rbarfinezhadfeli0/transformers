# Keywords: configuration_mllama.py

**File**: `src/transformers/models/mllama/configuration_mllama.py`
**Keywords extracted**: 70

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...rmation.      Args:         vision_config (`Union[AutoConfig, dict]`, *optional*, defaults to `MllamaVisionCon...

[View in documentation](configuration_mllama.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 HuggingFace Inc. team. All rights reserved. # Licensed under ...

[View in documentation](configuration_mllama.py_docs.md)

### `MllamaConfig`

Occurrences: 4

Context: ...beddings,             **kwargs,         )   class MllamaConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_mllama.py_docs.md)

### `MllamaForConditionalGeneration`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`MllamaForConditionalGeneration`]. It is used to instantiate an     Mllama model ...

[View in documentation](configuration_mllama.py_docs.md)

### `MllamaTextConfig`

Occurrences: 10

Context: ... return len(self.supported_aspect_ratios)   class MllamaTextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_mllama.py_docs.md)

### `MllamaTextModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`MllamaTextModel`]. It is used to instantiate an     Mllama text m...

[View in documentation](configuration_mllama.py_docs.md)

### `MllamaVisionConfig`

Occurrences: 10

Context: ...g   logger = logging.get_logger(__name__)   class MllamaVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_mllama.py_docs.md)

### `MllamaVisionModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`MllamaVisionModel`]. It is used to instantiate an     Mllama vision...

[View in documentation](configuration_mllama.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...Mllama model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_mllama.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import rope_config_va...

[View in documentation](configuration_mllama.py_docs.md)

### `RopeParameters`

Occurrences: 1

Context: ...he Transformer encoder.         rope_parameters (`RopeParameters`, *optional*):             Dictionary containing ...

[View in documentation](configuration_mllama.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...     if max_num_tiles != 4:                 raise ValueError("max_num_tiles must be 4 for default supported as...

[View in documentation](configuration_mllama.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...l"     base_config_key = "vision_config"      def __init__(         self,         hidden_size: int = 1280,  ...

[View in documentation](configuration_mllama.py_docs.md)

### `attention_heads`

Occurrences: 1

Context: ...les         self.norm_eps = norm_eps         self.attention_heads = num_attention_heads         self.supported_aspe...

[View in documentation](configuration_mllama.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ....config     ```"""      model_type = "mllama"     attribute_map = {         "image_token_id": "image_token_index"...

[View in documentation](configuration_mllama.py_docs.md)

### `base_config_key`

Occurrences: 2

Context: ...``"""      model_type = "mllama_vision_model"     base_config_key = "vision_config"      def __init__(         self...

[View in documentation](configuration_mllama.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...ity for self- and cross-attention layers.         bos_token_id (`int`, *optional*, defaults to 128000):         ...

[View in documentation](configuration_mllama.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_mllama.py_docs.md)

### `cross_attention_layers`

Occurrences: 6

Context: ...         Whether to tie weight embeddings         cross_attention_layers (`list[int]`, *optional*):             Indices of...

[View in documentation](configuration_mllama.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...he id of the beginning of sentence token.         eos_token_id (`int`, *optional*, defaults to 128001):         ...

[View in documentation](configuration_mllama.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         num_hidde...

[View in documentation](configuration_mllama.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class MllamaVisionConfig(PreTrainedCo...

[View in documentation](configuration_mllama.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ... the encoder layers and the pooler layer.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_mllama.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 1280):           ...

[View in documentation](configuration_mllama.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...te layers and global transformer encoder.         image_size (`int`, *optional*, defaults to 448):            ...

[View in documentation](configuration_mllama.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ...el_type = "mllama"     attribute_map = {         "image_token_id": "image_token_index",     }     sub_configs = {"...

[View in documentation](configuration_mllama.py_docs.md)

### `image_token_index`

Occurrences: 5

Context: ...bject or dictionary of the text backbone.         image_token_index (`int`, *optional*, defaults to 128256):         ...

[View in documentation](configuration_mllama.py_docs.md)

### `initializer_range`

Occurrences: 8

Context: ...], [3, 1], [4, 1]] for `max_num_tiles=4`.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_mllama.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented             by the `inputs_ids` passed when calling [`MllamaTextModel`].        ...

[View in documentation](configuration_mllama.py_docs.md)

### `intermediate_layers_indices`

Occurrences: 6

Context: ...imum number of tiles for image splitting.         intermediate_layers_indices (`list[int]`, *optional*, defaults to [3, 7, 15, ...

[View in documentation](configuration_mllama.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ...   Number of channels in the input image.         intermediate_size (`int`, *optional*, defaults to 5120):           ...

[View in documentation](configuration_mllama.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 8):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_mllama.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class M...

[View in documentation](configuration_mllama.py_docs.md)

### `max_aspect_ratio_id`

Occurrences: 1

Context: ...super().__init__(**kwargs)      @property     def max_aspect_ratio_id(self) -> int:         return len(self.supported_a...

[View in documentation](configuration_mllama.py_docs.md)

### `max_num_tiles`

Occurrences: 7

Context: ...n used by the layer normalization layers.         max_num_tiles (`int`, *optional*, defaults to 4):             M...

[View in documentation](configuration_mllama.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...ase you want to use RoPE             with longer `max_position_embeddings`.         rms_norm_eps (`float`, *optional*, defa...

[View in documentation](configuration_mllama.py_docs.md)

### `mllama_text_model`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "mllama_text_model"     base_config_key = "text_config"      def __i...

[View in documentation](configuration_mllama.py_docs.md)

### `mllama_vision_model`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "mllama_vision_model"     base_config_key = "vision_config"      def _...

[View in documentation](configuration_mllama.py_docs.md)

### `model_type`

Occurrences: 3

Context: ... >>> configuration = model.config     ```"""      model_type = "mllama_vision_model"     base_config_key = "vi...

[View in documentation](configuration_mllama.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import rope_config_validation, standardize_rope_p...

[View in documentation](configuration_mllama.py_docs.md)

### `norm_eps`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_mllama.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...econd transformer encoder, called global.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_mllama.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_mllama.py_docs.md)

### `num_global_layers`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_global_layers (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_mllama.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ..."gelu_new"` `"quick_gelu"` are supported.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_mllama.py_docs.md)

### `num_key_value_heads`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_key_value_heads (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_mllama.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...     The id of the end of sentence token.         pad_token_id (`int`, *optional*, defaults to 128004):         ...

[View in documentation](configuration_mllama.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...e size (resolution) of each image *tile*.         patch_size (`int`, *optional*, defaults to 14):             ...

[View in documentation](configuration_mllama.py_docs.md)

### `quick_gelu`

Occurrences: 1

Context: ...            `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         num_hidden_layers (`int`...

[View in documentation](configuration_mllama.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_mllama.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...eTrainedConfig from ...modeling_rope_utils import rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_mllama.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...orward) layer in the Transformer encoder.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_mllama.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...s = max_position_embeddings         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_mllama.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_mllama.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...odeling_rope_utils import rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_mllama.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ... "image_token_id": "image_token_index",     }     sub_configs = {"text_config": MllamaTextConfig, "vision_confi...

[View in documentation](configuration_mllama.py_docs.md)

### `supported_aspect_ratios`

Occurrences: 7

Context: ...inal hidden state of transformer encoder.         supported_aspect_ratios (`list[list[int]]`, *optional*):             List...

[View in documentation](configuration_mllama.py_docs.md)

### `text_config`

Occurrences: 15

Context: ...type = "mllama_text_model"     base_config_key = "text_config"      def __init__(         self,         vocab_s...

[View in documentation](configuration_mllama.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...ld return the last key/values attentions.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_mllama.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...trices.      Example:      ```python     >>> from transformers import MllamaVisionConfig, MllamaVisionModel     ...

[View in documentation](configuration_mllama.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.      Exampl...

[View in documentation](configuration_mllama.py_docs.md)

### `typing`

Occurrences: 1

Context: ...e License. """Mllama model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_mllama.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_mllama.py_docs.md)

### `vision_config`

Occurrences: 15

Context: ...pe = "mllama_vision_model"     base_config_key = "vision_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_mllama.py_docs.md)

### `vision_output_dim`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         vision_output_dim (`int`, *optional*, defaults to 7680):           ...

[View in documentation](configuration_mllama.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 128256):         ...

[View in documentation](configuration_mllama.py_docs.md)

### `which`

Occurrences: 1

Context: ...f intermediate layers of transformer encoder from which to extract and output features.             These...

[View in documentation](configuration_mllama.py_docs.md)

