# Keywords: configuration_emu3.py

**File**: `src/transformers/models/emu3/configuration_emu3.py`
**Keywords extracted**: 66

---

## Keyword Index

### `Emu3Config`

Occurrences: 4

Context: ...ython     >>> from transformers import Emu3Model, Emu3Config      >>> # Initializing a Emu3-community/Emu3-Cha...

[View in documentation](configuration_emu3.py_docs.md)

### `Emu3Model`

Occurrences: 4

Context: ...he             `inputs_ids` passed when calling [`Emu3Model`]         hidden_size (`int`, *optional*, default...

[View in documentation](configuration_emu3.py_docs.md)

### `Emu3TextConfig`

Occurrences: 8

Context: ...elf.attention_dropout = attention_dropout   class Emu3TextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_emu3.py_docs.md)

### `Emu3VQVAE`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`Emu3VQVAE`]. It is used to instantiate an VQ-VAE     model ...

[View in documentation](configuration_emu3.py_docs.md)

### `Emu3VQVAEConfig`

Occurrences: 10

Context: ...onfig_validation, standardize_rope_params   class Emu3VQVAEConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_emu3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](configuration_emu3.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...imitations under the License.  from typing import Optional, Union  from ...configuration_utils import PreTra...

[View in documentation](configuration_emu3.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ...tional, Union  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_emu3.py_docs.md)

### `RopeParameters`

Occurrences: 3

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_emu3.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...vqgan"     base_config_key = "vq_config"      def __init__(         self,         codebook_size: int = 32768...

[View in documentation](configuration_emu3.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...j and gate_proj layers in the MLP layers.         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_emu3.py_docs.md)

### `attention_dropout`

Occurrences: 8

Context: ...attention heads for each attention layer.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_emu3.py_docs.md)

### `attn_resolutions`

Occurrences: 4

Context: ...     Residual block number in each stage.         attn_resolutions (`list[int]`, *optional*, defaults to `[3]`):    ...

[View in documentation](configuration_emu3.py_docs.md)

### `base_channels`

Occurrences: 4

Context: ...:             Temporal downsample factor.         base_channels (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_emu3.py_docs.md)

### `base_config_key`

Occurrences: 2

Context: ...fig     ```"""      model_type = "emu3_vqgan"     base_config_key = "vq_config"      def __init__(         self,   ...

[View in documentation](configuration_emu3.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...to 151643):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 151849):         ...

[View in documentation](configuration_emu3.py_docs.md)

### `channel_multiplier`

Occurrences: 4

Context: ...hannel number of the intermediate blocks.         channel_multiplier (`list[int]`, *optional*, defaults to `[1, 2, 2, ...

[View in documentation](configuration_emu3.py_docs.md)

### `codebook_size`

Occurrences: 4

Context: ...dConfig`] for more information.     Args:         codebook_size (`int`, *optional*, defaults to 32768):          ...

[View in documentation](configuration_emu3.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...nse.  from typing import Optional, Union  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_emu3.py_docs.md)

### `double_latent`

Occurrences: 4

Context: ... encoder and the input channel of decoder         double_latent (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_emu3.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...`):             Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers.         a...

[View in documentation](configuration_emu3.py_docs.md)

### `embed_dim`

Occurrences: 4

Context: ...           Codebook size of the VQ model.         embed_dim (`int`, *optional*, defaults to 4):             D...

[View in documentation](configuration_emu3.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 151850):         ...

[View in documentation](configuration_emu3.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...  Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers.         attention_bias ...

[View in documentation](configuration_emu3.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_emu3.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...        Stage indices to apply attention.         hidden_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_emu3.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ...self.vocabulary_map = vocabulary_map         self.image_token_id = vocabulary_map.get("<image>") if vocabulary_map...

[View in documentation](configuration_emu3.py_docs.md)

### `in_channels`

Occurrences: 4

Context: ...her double the output dim of the encoder.         in_channels (`int`, *optional*, defaults to 3):             I...

[View in documentation](configuration_emu3.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_emu3.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Emu3Model`]         hidden...

[View in documentation](configuration_emu3.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 14336):          ...

[View in documentation](configuration_emu3.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, d...

[View in documentation](configuration_emu3.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 8):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_emu3.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 2

Context: ...xt_model"     base_config_key = "text_config"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_emu3.py_docs.md)

### `latent_channels`

Occurrences: 4

Context: ...sion of the quantized vector in codebook.         latent_channels (`int`, *optional*, defaults to 4):             D...

[View in documentation](configuration_emu3.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 9216):           ...

[View in documentation](configuration_emu3.py_docs.md)

### `mlp_bias`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         mlp_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_emu3.py_docs.md)

### `model_type`

Occurrences: 3

Context: ... >>> configuration = model.config     ```"""      model_type = "emu3_vqgan"     base_config_key = "vq_config" ...

[View in documentation](configuration_emu3.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_emu3.py_docs.md)

### `num_attention_heads`

Occurrences: 10

Context: ...n representations in the attention layer.         num_attention_heads (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_emu3.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_emu3.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_emu3.py_docs.md)

### `num_res_blocks`

Occurrences: 4

Context: ...caling factor of the intermediate blocks.         num_res_blocks (`int`, *optional*, defaults to 2):             R...

[View in documentation](configuration_emu3.py_docs.md)

### `out_channels`

Occurrences: 4

Context: ...3):             Input channel of encoder.         out_channels (`int`, *optional*, defaults to 3):             O...

[View in documentation](configuration_emu3.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, defaults to 151643):         ...

[View in documentation](configuration_emu3.py_docs.md)

### `past_key_values`

Occurrences: 2

Context: ..."text_config"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_...

[View in documentation](configuration_emu3.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...sed with. Emu supports up to 9216 tokens,         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_emu3.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params   class Emu3VQVAEConfig(...

[View in documentation](configuration_emu3.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_emu3.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...dropout = attention_dropout         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_emu3.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_emu3.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params   class Emu3VQVAEConfig(PreTrainedConfig):     r"...

[View in documentation](configuration_emu3.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     sub_configs = {"text_config": Emu3TextConfig, "vq_config": Em...

[View in documentation](configuration_emu3.py_docs.md)

### `temporal_downsample_factor`

Occurrences: 4

Context: ...):             Output channel of decoder.         temporal_downsample_factor (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_emu3.py_docs.md)

### `text_config`

Occurrences: 11

Context: ...l_type = "emu3_text_model"     base_config_key = "text_config"     keys_to_ignore_at_inference = ["past_key_val...

[View in documentation](configuration_emu3.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...850):             End of stream token id.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_emu3.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ention probabilities.      ```python     >>> from transformers import Emu3VQVAE, Emu3VQVAEConfig      >>> # Init...

[View in documentation](configuration_emu3.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.       ```py...

[View in documentation](configuration_emu3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional, Union  from ...configuration_uti...

[View in documentation](configuration_emu3.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ...to `False`):             Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers...

[View in documentation](configuration_emu3.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_emu3.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 184622):         ...

[View in documentation](configuration_emu3.py_docs.md)

### `vocabulary_map`

Occurrences: 6

Context: ...the configuration for the language model.         vocabulary_map (`dict`, *optional*):             A dictionary co...

[View in documentation](configuration_emu3.py_docs.md)

### `vq_config`

Occurrences: 11

Context: ... model_type = "emu3_vqgan"     base_config_key = "vq_config"      def __init__(         self,         codeboo...

[View in documentation](configuration_emu3.py_docs.md)

