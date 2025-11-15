# Keywords: configuration_chameleon.py

**File**: `src/transformers/models/chameleon/configuration_chameleon.py`
**Keywords extracted**: 67

---

## Keyword Index

### `ChameleonConfig`

Occurrences: 4

Context: ...elf.initializer_range = initializer_range   class ChameleonConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_chameleon.py_docs.md)

### `ChameleonModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`ChameleonModel`]. It is used to instantiate a     chameleon mode...

[View in documentation](configuration_chameleon.py_docs.md)

### `ChameleonVQVAEConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class ChameleonVQVAEConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_chameleon.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Meta Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_chameleon.py_docs.md)

### `Optional`

Occurrences: 25

Context: ...meleon model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_chameleon.py_docs.md)

### `PreTrainedConfig`

Occurrences: 7

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_chameleon.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, standardize_rope_params from ...utils import log...

[View in documentation](configuration_chameleon.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...vqgan"     base_config_key = "vq_config"      def __init__(         self,         embed_dim: int = 256,     ...

[View in documentation](configuration_chameleon.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, defaults to `False`, *optional*, default...

[View in documentation](configuration_chameleon.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_chameleon.py_docs.md)

### `attn_resolutions`

Occurrences: 4

Context: ...):             Number of residual blocks.         attn_resolutions (`list[int]`, *optional*):             Resolution...

[View in documentation](configuration_chameleon.py_docs.md)

### `attn_type`

Occurrences: 4

Context: ...faults to 0.0):             Dropout rate.         attn_type (`str`, *optional*, defaults to `"vanilla"`):    ...

[View in documentation](configuration_chameleon.py_docs.md)

### `base_channels`

Occurrences: 4

Context: ...3):             Number of input channels.         base_channels (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_chameleon.py_docs.md)

### `base_config_key`

Occurrences: 1

Context: ....     """      model_type = "chameleon_vqgan"     base_config_key = "vq_config"      def __init__(         self,   ...

[View in documentation](configuration_chameleon.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...optional*):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 1):             B...

[View in documentation](configuration_chameleon.py_docs.md)

### `chameleon_vqgan`

Occurrences: 1

Context: ...g all weight matrices.     """      model_type = "chameleon_vqgan"     base_config_key = "vq_config"      def __ini...

[View in documentation](configuration_chameleon.py_docs.md)

### `channel_multiplier`

Occurrences: 4

Context: ... to 128):             Base channel count.         channel_multiplier (`list[int]`, *optional*, defaults to `[1, 1, 2, ...

[View in documentation](configuration_chameleon.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_chameleon.py_docs.md)

### `double_latent`

Occurrences: 4

Context: ...           Number of codebook embeddings.         double_latent (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_chameleon.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...`):             Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers.       ```...

[View in documentation](configuration_chameleon.py_docs.md)

### `embed_dim`

Occurrences: 4

Context: ...ingface.co/meta/chameleon-7B).      Args:         embed_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_chameleon.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 2):             E...

[View in documentation](configuration_chameleon.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...  Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers.       ```python     >>>...

[View in documentation](configuration_chameleon.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class ChameleonVQVAEConfig(PreTrained...

[View in documentation](configuration_chameleon.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_chameleon.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...l`]; this includes text and image tokens.         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_chameleon.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ...self.vocabulary_map = vocabulary_map         self.image_token_id = vocabulary_map.get("<image>") if vocabulary_map...

[View in documentation](configuration_chameleon.py_docs.md)

### `in_channels`

Occurrences: 4

Context: ...          Resolution of the input images.         in_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_chameleon.py_docs.md)

### `initializer_range`

Occurrences: 8

Context: ...VQ-GAN encoder. Can be "vanilla" or None.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_chameleon.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`ChameleonModel`]; this inc...

[View in documentation](configuration_chameleon.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 11008):          ...

[View in documentation](configuration_chameleon.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*): ...

[View in documentation](configuration_chameleon.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...efaults to 32):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_chameleon.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...configs = {"vq_config": ChameleonVQVAEConfig}     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_chameleon.py_docs.md)

### `latent_channels`

Occurrences: 4

Context: ...        Whether to use double z channels.         latent_channels (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_chameleon.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ers, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class C...

[View in documentation](configuration_chameleon.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_chameleon.py_docs.md)

### `mlp_bias`

Occurrences: 4

Context: ...d to obtain tokens from the image inputs.         mlp_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_chameleon.py_docs.md)

### `model_parallel_size`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         model_parallel_size (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_chameleon.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...or initializing all weight matrices.     """      model_type = "chameleon_vqgan"     base_config_key = "vq_con...

[View in documentation](configuration_chameleon.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, standardize_rope_params fr...

[View in documentation](configuration_chameleon.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_chameleon.py_docs.md)

### `num_embeddings`

Occurrences: 4

Context: ... Dimensionality of each embedding vector.         num_embeddings (`int`, *optional*, defaults to 8192):           ...

[View in documentation](configuration_chameleon.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_chameleon.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_chameleon.py_docs.md)

### `num_res_blocks`

Occurrences: 4

Context: ... Channel multipliers for each resolution.         num_res_blocks (`int`, *optional*, defaults to 2):             N...

[View in documentation](configuration_chameleon.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*):             Padding token id...

[View in documentation](configuration_chameleon.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...nVQVAEConfig}     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_...

[View in documentation](configuration_chameleon.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_chameleon.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_chameleon.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ... self.swin_norm = swin_norm         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_chameleon.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_chameleon.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_chameleon.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...nfig     ```"""      model_type = "chameleon"     sub_configs = {"vq_config": ChameleonVQVAEConfig}     keys_to...

[View in documentation](configuration_chameleon.py_docs.md)

### `swin_norm`

Occurrences: 4

Context: ... layers and each rank has its own biases.         swin_norm (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_chameleon.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...o 2):             End of stream token id.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_chameleon.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...s in the MLP layers.       ```python     >>> from transformers import ChameleonModel, ChameleonConfig      >>> #...

[View in documentation](configuration_chameleon.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.     """    ...

[View in documentation](configuration_chameleon.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. """chameleon model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_chameleon.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ...to `False`):             Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers...

[View in documentation](configuration_chameleon.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_chameleon.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 65536):          ...

[View in documentation](configuration_chameleon.py_docs.md)

### `vocabulary_map`

Occurrences: 6

Context: ...g the configuration for the VQ-VAE model.         vocabulary_map (`dict`, *optional*):             A dictionary co...

[View in documentation](configuration_chameleon.py_docs.md)

### `vq_config`

Occurrences: 9

Context: ...l_type = "chameleon_vqgan"     base_config_key = "vq_config"      def __init__(         self,         embed_d...

[View in documentation](configuration_chameleon.py_docs.md)

