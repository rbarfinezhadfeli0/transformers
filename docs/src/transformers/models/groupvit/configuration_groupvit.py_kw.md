# Keywords: configuration_groupvit.py

**File**: `src/transformers/models/groupvit/configuration_groupvit.py`
**Keywords extracted**: 54

---

## Keyword Index

### `GroupViTConfig`

Occurrences: 3

Context: ... self.assign_mlp_ratio = assign_mlp_ratio   class GroupViTConfig(PreTrainedConfig):     r"""     [`GroupViTConfig`...

[View in documentation](configuration_groupvit.py_docs.md)

### `GroupViTTextConfig`

Occurrences: 11

Context: ...g   logger = logging.get_logger(__name__)   class GroupViTTextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_groupvit.py_docs.md)

### `GroupViTVisionConfig`

Occurrences: 11

Context: ...elf.attention_dropout = attention_dropout   class GroupViTVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_groupvit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_groupvit.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_groupvit.py_docs.md)

### `__init__`

Occurrences: 7

Context: ...del"     base_config_key = "text_config"      def __init__(         self,         vocab_size=49408,         ...

[View in documentation](configuration_groupvit.py_docs.md)

### `assign_eps`

Occurrences: 3

Context: ...nge=0.02,         initializer_factor=1.0,         assign_eps=1.0,         assign_mlp_ratio=[0.5, 4],         *...

[View in documentation](configuration_groupvit.py_docs.md)

### `assign_mlp_ratio`

Occurrences: 3

Context: ...lizer_factor=1.0,         assign_eps=1.0,         assign_mlp_ratio=[0.5, 4],         **kwargs,     ):         super(...

[View in documentation](configuration_groupvit.py_docs.md)

### `attention_dropout`

Occurrences: 8

Context: ...n used by the layer normalization layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_groupvit.py_docs.md)

### `base_config_key`

Occurrences: 2

Context: ...``"""      model_type = "groupvit_text_model"     base_config_key = "text_config"      def __init__(         self, ...

[View in documentation](configuration_groupvit.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...lizer_factor=1.0,         pad_token_id=1,         bos_token_id=49406,         eos_token_id=49407,         **kwar...

[View in documentation](configuration_groupvit.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ense. """GroupViT model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_groupvit.py_docs.md)

### `default`

Occurrences: 4

Context: ...         )                     # If inferred from default argument values (just to be super careful)       ...

[View in documentation](configuration_groupvit.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...d_token_id=1,         bos_token_id=49406,         eos_token_id=49407,         **kwargs,     ):         super()._...

[View in documentation](configuration_groupvit.py_docs.md)

### `gelu_new`

Occurrences: 2

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_nor...

[View in documentation](configuration_groupvit.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class GroupViTTextConfig(PreTrainedCo...

[View in documentation](configuration_groupvit.py_docs.md)

### `groupvit_text_model`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "groupvit_text_model"     base_config_key = "text_config"      def __i...

[View in documentation](configuration_groupvit.py_docs.md)

### `groupvit_vision_model`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "groupvit_vision_model"     base_config_key = "vision_config"      def _...

[View in documentation](configuration_groupvit.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...just in case (e.g., 512 or 1024 or 2048).         hidden_act (`str` or `function`, *optional*, defaults to `"q...

[View in documentation](configuration_groupvit.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...s` passed when calling [`GroupViTModel`].         hidden_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_groupvit.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_groupvit.py_docs.md)

### `initializer_factor`

Occurrences: 9

Context: ...zer for initializing all weight matrices.         initializer_factor (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_groupvit.py_docs.md)

### `initializer_range`

Occurrences: 9

Context: ...s in the embeddings, encoder, and pooler.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_groupvit.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented             by the `inputs_ids` passed when calling [`GroupViTModel`].         h...

[View in documentation](configuration_groupvit.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ... the encoder layers and the pooler layer.         intermediate_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_groupvit.py_docs.md)

### `layer_norm_eps`

Occurrences: 8

Context: ..."gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`, *optional*, defaults to 1e-5):         ...

[View in documentation](configuration_groupvit.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class G...

[View in documentation](configuration_groupvit.py_docs.md)

### `logit_scale`

Occurrences: 1

Context: ...to 2.6592):             The initial value of the *logit_scale* parameter. Default is used as per the original G...

[View in documentation](configuration_groupvit.py_docs.md)

### `logit_scale_init_value`

Occurrences: 4

Context: ...yer of text and vision projection layers.         logit_scale_init_value (`float`, *optional*, defaults to 2.6592):       ...

[View in documentation](configuration_groupvit.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         max_position_embeddings (`int`, *optional*, defaults to 77):             ...

[View in documentation](configuration_groupvit.py_docs.md)

### `model_type`

Occurrences: 3

Context: ... >>> configuration = model.config     ```"""      model_type = "groupvit_text_model"     base_config_key = "te...

[View in documentation](configuration_groupvit.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_groupvit.py_docs.md)

### `num_channels`

Occurrences: 3

Context: ...   image_size=224,         patch_size=16,         num_channels=3,         hidden_act="gelu",         layer_norm_...

[View in documentation](configuration_groupvit.py_docs.md)

### `num_group_tokens`

Occurrences: 4

Context: ...e number of layers in each encoder block.         num_group_tokens (`list[int]`, *optional*, defaults to [64, 8, 0])...

[View in documentation](configuration_groupvit.py_docs.md)

### `num_hidden_layers`

Occurrences: 11

Context: ...orward) layer in the Transformer encoder.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_groupvit.py_docs.md)

### `num_output_groups`

Occurrences: 4

Context: ...he number of group tokens for each stage.         num_output_groups (`list[int]`, *optional*, defaults to [64, 8, 8])...

[View in documentation](configuration_groupvit.py_docs.md)

### `output_segmentation`

Occurrences: 1

Context: ...       self.initializer_factor = 1.0         self.output_segmentation = False         super().__init__(**kwargs)   __al...

[View in documentation](configuration_groupvit.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...nge=0.02,         initializer_factor=1.0,         pad_token_id=1,         bos_token_id=49406,         eos_token_...

[View in documentation](configuration_groupvit.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_groupvit.py_docs.md)

### `projection_dim`

Occurrences: 4

Context: ...d to initialize [`GroupViTVisionConfig`].         projection_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_groupvit.py_docs.md)

### `projection_intermediate_dim`

Occurrences: 4

Context: ...ity of text and vision projection layers.         projection_intermediate_dim (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_groupvit.py_docs.md)

### `quick_gelu`

Occurrences: 4

Context: ...t (`str` or `function`, *optional*, defaults to `"quick_gelu"`):             The non-linear activation functio...

[View in documentation](configuration_groupvit.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...guments.     """      model_type = "groupvit"     sub_configs = {"text_config": GroupViTTextConfig, "vision_con...

[View in documentation](configuration_groupvit.py_docs.md)

### `text_config`

Occurrences: 21

Context: ...pe = "groupvit_text_model"     base_config_key = "text_config"      def __init__(         self,         vocab_s...

[View in documentation](configuration_groupvit.py_docs.md)

### `text_config_dict`

Occurrences: 10

Context: ...ch causes a lot         # of confusion!).         text_config_dict = kwargs.pop("text_config_dict", None)         vi...

[View in documentation](configuration_groupvit.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...fig_dict = GroupViTTextConfig(**text_config_dict).to_dict()              # Give a warning if the values exi...

[View in documentation](configuration_groupvit.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...sting).      Example:      ```python     >>> from transformers import GroupViTTextConfig, GroupViTTextModel     ...

[View in documentation](configuration_groupvit.py_docs.md)

### `transformers_version`

Occurrences: 2

Context: ..._config and value != text_config[key] and key != "transformers_version":                     # If specified in `text_con...

[View in documentation](configuration_groupvit.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         ini...

[View in documentation](configuration_groupvit.py_docs.md)

### `vision_config`

Occurrences: 21

Context: ... = "groupvit_vision_model"     base_config_key = "vision_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_groupvit.py_docs.md)

### `vision_config_dict`

Occurrences: 10

Context: ...ct = kwargs.pop("text_config_dict", None)         vision_config_dict = kwargs.pop("vision_config_dict", None)         ...

[View in documentation](configuration_groupvit.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 49408):          ...

[View in documentation](configuration_groupvit.py_docs.md)

