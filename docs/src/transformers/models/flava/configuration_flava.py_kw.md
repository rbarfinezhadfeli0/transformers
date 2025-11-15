# Keywords: configuration_flava.py

**File**: `src/transformers/models/flava/configuration_flava.py`
**Keywords extracted**: 83

---

## Keyword Index

### `FlavaConfig`

Occurrences: 6

Context: ...elf.initializer_range = initializer_range   class FlavaConfig(PreTrainedConfig):     r"""     [`FlavaConfig`] i...

[View in documentation](configuration_flava.py_docs.md)

### `FlavaForPreTraining`

Occurrences: 3

Context: ...from transformers import FlavaConfig, FlavaModel, FlavaForPreTraining      >>> # Initializing a FlavaConfig with style ...

[View in documentation](configuration_flava.py_docs.md)

### `FlavaImageCodebook`

Occurrences: 6

Context: ...ts to 8192):             Vocabulary size of the [`FlavaImageCodebook`] used in conjunction with [`FlavaImageModel`] fo...

[View in documentation](configuration_flava.py_docs.md)

### `FlavaImageCodebookConfig`

Occurrences: 11

Context: ...       self.use_cls_token = use_cls_token   class FlavaImageCodebookConfig(PreTrainedConfig):     model_type = "flava_image_...

[View in documentation](configuration_flava.py_docs.md)

### `FlavaImageConfig`

Occurrences: 11

Context: ...g   logger = logging.get_logger(__name__)   class FlavaImageConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_flava.py_docs.md)

### `FlavaImageModel`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`FlavaImageModel`]. It is used to instantiate an     FLAVA model a...

[View in documentation](configuration_flava.py_docs.md)

### `FlavaModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`FlavaModel`]. It is used to     instantiate FLAVA model acco...

[View in documentation](configuration_flava.py_docs.md)

### `FlavaMultimodalConfig`

Occurrences: 11

Context: ...         self.pad_token_id = pad_token_id   class FlavaMultimodalConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_flava.py_docs.md)

### `FlavaMultimodalModel`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`FlavaMultimodalModel`]. It is used to instantiate     an FLAVA model a...

[View in documentation](configuration_flava.py_docs.md)

### `FlavaTextConfig`

Occurrences: 11

Context: ...oken         self.vocab_size = vocab_size   class FlavaTextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_flava.py_docs.md)

### `FlavaTextModel`

Occurrences: 7

Context: ...iguration class to store the configuration of a [`FlavaTextModel`]. It is used to instantiate an     FLAVA model a...

[View in documentation](configuration_flava.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...8 # Copyright 2022 Meta Platforms authors and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](configuration_flava.py_docs.md)

### `PreTrainedConfig`

Occurrences: 16

Context: ...Any, Optional  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_flava.py_docs.md)

### `__init__`

Occurrences: 11

Context: ...el"     base_config_key = "image_config"      def __init__(         self,         hidden_size: int = 768,   ...

[View in documentation](configuration_flava.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 12

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_flava.py_docs.md)

### `base_config_key`

Occurrences: 4

Context: ... ```"""      model_type = "flava_image_model"     base_config_key = "image_config"      def __init__(         self,...

[View in documentation](configuration_flava.py_docs.md)

### `ce_ignore_index`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         ce_ignore_index (`int`, *optional*, defaults to -100):           ...

[View in documentation](configuration_flava.py_docs.md)

### `configuration_pre`

Occurrences: 1

Context: ...tion     >>> configuration = model.config     >>> configuration_pre = model_pre.config     ```     """      model_typ...

[View in documentation](configuration_flava.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ons"""  from typing import Any, Optional  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_flava.py_docs.md)

### `default`

Occurrences: 8

Context: ...         )                     # If inferred from default argument values (just to be super careful)       ...

[View in documentation](configuration_flava.py_docs.md)

### `flava_image_codebook`

Occurrences: 1

Context: ...debookConfig(PreTrainedConfig):     model_type = "flava_image_codebook"     base_config_key = "image_codebook_config"   ...

[View in documentation](configuration_flava.py_docs.md)

### `flava_image_model`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "flava_image_model"     base_config_key = "image_config"      def __...

[View in documentation](configuration_flava.py_docs.md)

### `flava_multimodal_model`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "flava_multimodal_model"     base_config_key = "multimodal_config"      d...

[View in documentation](configuration_flava.py_docs.md)

### `flava_text_model`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "flava_text_model"     base_config_key = "text_config"      def __i...

[View in documentation](configuration_flava.py_docs.md)

### `gelu_new`

Occurrences: 3

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_flava.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class FlavaImageConfig(PreTrainedConf...

[View in documentation](configuration_flava.py_docs.md)

### `global_backprop_contrastive`

Occurrences: 4

Context: ...t to be assigned to MMM loss's text part.         global_backprop_contrastive (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_flava.py_docs.md)

### `global_contrastive_weight`

Occurrences: 4

Context: ... (Masked Language Modeling) unimodal loss         global_contrastive_weight (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_flava.py_docs.md)

### `hidden_act`

Occurrences: 12

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_flava.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 12

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_flava.py_docs.md)

### `hidden_size`

Occurrences: 20

Context: ...onfig`] for more information.       Args:         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_flava.py_docs.md)

### `image_codebook_config`

Occurrences: 19

Context: ...e = "flava_image_codebook"     base_config_key = "image_codebook_config"      r"""     [`FlavaImageCodebookConfig`] is th...

[View in documentation](configuration_flava.py_docs.md)

### `image_codebook_config_dict`

Occurrences: 10

Context: ...wargs.pop("multimodal_config_dict", None)         image_codebook_config_dict = kwargs.pop("image_codebook_config_dict", None) ...

[View in documentation](configuration_flava.py_docs.md)

### `image_config`

Occurrences: 23

Context: ...type = "flava_image_model"     base_config_key = "image_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_flava.py_docs.md)

### `image_config_dict`

Occurrences: 10

Context: ...ct = kwargs.pop("text_config_dict", None)         image_config_dict = kwargs.pop("image_config_dict", None)         m...

[View in documentation](configuration_flava.py_docs.md)

### `image_size`

Occurrences: 5

Context: ...n used by the layer normalization layers.         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_flava.py_docs.md)

### `init_codebook`

Occurrences: 3

Context: ...1e-12,         projection_dim: int = 768,         init_codebook: bool = True,         logit_scale_init_value: flo...

[View in documentation](configuration_flava.py_docs.md)

### `initializer_factor`

Occurrences: 1

Context: ..._init_value = logit_scale_init_value         self.initializer_factor = 1.0         self.ce_ignore_index = ce_ignore_in...

[View in documentation](configuration_flava.py_docs.md)

### `initializer_range`

Occurrences: 20

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_flava.py_docs.md)

### `input_channels`

Occurrences: 4

Context: ...    internal calculation and estimations.         input_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_flava.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`FlavaTextModel`].         ...

[View in documentation](configuration_flava.py_docs.md)

### `intermediate_size`

Occurrences: 12

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_flava.py_docs.md)

### `itm_weight`

Occurrences: 4

Context: ... global contrastive cross-alignment loss.         itm_weight (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_flava.py_docs.md)

### `layer_norm_eps`

Occurrences: 16

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_flava.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class F...

[View in documentation](configuration_flava.py_docs.md)

### `logit_scale`

Occurrences: 1

Context: ...to 2.6592):             The initial value of the *logit_scale* parameter. Default is used as per the original F...

[View in documentation](configuration_flava.py_docs.md)

### `logit_scale_init_value`

Occurrences: 4

Context: ...lity of text and image projection layers.         logit_scale_init_value (`float`, *optional*, defaults to 2.6592):       ...

[View in documentation](configuration_flava.py_docs.md)

### `mask_token`

Occurrences: 4

Context: ...d a bias to the queries, keys and values.         mask_token (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_flava.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...just in case (e.g., 512 or 1024 or 2048). For VL, max_length passed to model is 77.         hidden_size (`int`...

[View in documentation](configuration_flava.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...1 is             used similar to RoBERTa.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_flava.py_docs.md)

### `mim_weight`

Occurrences: 4

Context: ...           Cross entropy index to ignore.         mim_weight (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_flava.py_docs.md)

### `mlm_weight`

Occurrences: 4

Context: ...MIM (Masked Image Modeling) unimodal loss         mlm_weight (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_flava.py_docs.md)

### `mmm_image_weight`

Occurrences: 4

Context: ...d to image-text matching multimodal loss.         mmm_image_weight (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_flava.py_docs.md)

### `mmm_text_weight`

Occurrences: 4

Context: ... to be assigned to MMM loss's image part.         mmm_text_weight (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_flava.py_docs.md)

### `model_pre`

Occurrences: 2

Context: ...    >>> model = FlavaModel(configuration)     >>> model_pre = FlavaForPreTraining(configuration)      >>> # A...

[View in documentation](configuration_flava.py_docs.md)

### `model_type`

Occurrences: 5

Context: ... >>> configuration = model.config     ```"""      model_type = "flava_image_model"     base_config_key = "imag...

[View in documentation](configuration_flava.py_docs.md)

### `multimodal_config`

Occurrences: 20

Context: ...= "flava_multimodal_model"     base_config_key = "multimodal_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_flava.py_docs.md)

### `multimodal_config_dict`

Occurrences: 10

Context: ...t = kwargs.pop("image_config_dict", None)         multimodal_config_dict = kwargs.pop("multimodal_config_dict", None)     ...

[View in documentation](configuration_flava.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_flava.py_docs.md)

### `num_blocks_per_group`

Occurrences: 4

Context: ...er of channels in the image to be passed.         num_blocks_per_group (`int`, *optional*, defaults to 2):             N...

[View in documentation](configuration_flava.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...     The size (resolution) of each patch.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_flava.py_docs.md)

### `num_groups`

Occurrences: 4

Context: ...Config`] for more information.      Args:         num_groups (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_flava.py_docs.md)

### `num_hidden_layers`

Occurrences: 12

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_flava.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...2,         layer_norm_eps: float = 1e-12,         pad_token_id: int = 0,         qkv_bias: bool = True,         ...

[View in documentation](configuration_flava.py_docs.md)

### `patch_size`

Occurrences: 5

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_flava.py_docs.md)

### `projection_dim`

Occurrences: 4

Context: ...n used by the layer normalization layers.         projection_dim (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_flava.py_docs.md)

### `qkv_bias`

Occurrences: 12

Context: ...            The number of input channels.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_flava.py_docs.md)

### `return_loss`

Occurrences: 4

Context: ...ose outputs are not used by FLAVA losses.         return_loss (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_flava.py_docs.md)

### `skip_unmasked_multimodal_encoder`

Occurrences: 4

Context: ... through all workers in contrastive loss.         skip_unmasked_multimodal_encoder (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_flava.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...fig     ```     """      model_type = "flava"     sub_configs = {         "text_config": FlavaTextConfig,      ...

[View in documentation](configuration_flava.py_docs.md)

### `text_config`

Occurrences: 21

Context: ..._type = "flava_text_model"     base_config_key = "text_config"      def __init__(         self,         vocab_s...

[View in documentation](configuration_flava.py_docs.md)

### `text_config_dict`

Occurrences: 10

Context: ...ch causes a lot         # of confusion!).         text_config_dict = kwargs.pop("text_config_dict", None)         im...

[View in documentation](configuration_flava.py_docs.md)

### `to_dict`

Occurrences: 4

Context: ...config_dict = FlavaTextConfig(**text_config_dict).to_dict()              # Give a warning if the values exi...

[View in documentation](configuration_flava.py_docs.md)

### `token_type_ids`

Occurrences: 2

Context: ...ts to 2):             The vocabulary size of the `token_type_ids` passed when calling [`FlavaTextModel`]. Note tha...

[View in documentation](configuration_flava.py_docs.md)

### `transformers`

Occurrences: 5

Context: ... FLAVA.      Example:      ```python     >>> from transformers import FlavaImageConfig, FlavaImageModel      >>>...

[View in documentation](configuration_flava.py_docs.md)

### `transformers_version`

Occurrences: 4

Context: ..._config and value != text_config[key] and key != "transformers_version":                     # If specified in `text_con...

[View in documentation](configuration_flava.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 5

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_flava.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...` passed when calling [`FlavaTextModel`].         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_flava.py_docs.md)

### `typing`

Occurrences: 1

Context: ...e License. """FLAVA model configurations"""  from typing import Any, Optional  from ...configuration_utils...

[View in documentation](configuration_flava.py_docs.md)

### `use_cls_token`

Occurrences: 4

Context: ...d a bias to the queries, keys and values.         use_cls_token (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_flava.py_docs.md)

### `vocab_size`

Occurrences: 12

Context: ...M (Masked Image Modeling) loss for FLAVA.         vocab_size (`int`, *optional*, defaults to 8192):           ...

[View in documentation](configuration_flava.py_docs.md)

