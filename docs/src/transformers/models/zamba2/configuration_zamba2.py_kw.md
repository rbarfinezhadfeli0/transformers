# Keywords: configuration_zamba2.py

**File**: `src/transformers/models/zamba2/configuration_zamba2.py`
**Keywords extracted**: 70

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2024 Zyphra Technologies and the HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](configuration_zamba2.py_docs.md)

### `Optional`

Occurrences: 37

Context: ...imitations under the License.  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_zamba2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_zamba2.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_zamba2.py_docs.md)

### `Zamba2Config`

Occurrences: 4

Context: ...onfig_validation, standardize_rope_params   class Zamba2Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_zamba2.py_docs.md)

### `Zamba2Model`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`Zamba2Model`]. It is used to instantiate a     Zamba2 model a...

[View in documentation](configuration_zamba2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...gnore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_zamba2.py_docs.md)

### `adapter_rank`

Occurrences: 4

Context: ...rojectors in the shared attention layers.         adapter_rank (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_zamba2.py_docs.md)

### `add_bias_linear`

Occurrences: 4

Context: ...e fused conv1d and scan in mamba2 layers.         add_bias_linear (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_zamba2.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...ttps://huggingface.co/papers/2305.13245).         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_zamba2.py_docs.md)

### `attention_head_dim`

Occurrences: 2

Context: ...type = "zamba2"     attribute_map = {"head_dim": "attention_head_dim"}     keys_to_ignore_at_inference = ["past_key_va...

[View in documentation](configuration_zamba2.py_docs.md)

### `attention_hidden_size`

Occurrences: 1

Context: ...self.num_mem_blocks = num_mem_blocks         self.attention_hidden_size = 2 * hidden_size         self.attention_head_dim...

[View in documentation](configuration_zamba2.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ....config     ```"""      model_type = "zamba2"     attribute_map = {"head_dim": "attention_head_dim"}     keys_to_...

[View in documentation](configuration_zamba2.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...             The id of the padding token.         bos_token_id (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_zamba2.py_docs.md)

### `chunk_size`

Occurrences: 4

Context: ...the convolution layer of the mixer block.         chunk_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_zamba2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...he License.  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_zamba2.py_docs.md)

### `dt_proj`

Occurrences: 3

Context: ...):             Minimum `time_step` used to bound `dt_proj.bias`.         time_step_max (`float`, *optional*...

[View in documentation](configuration_zamba2.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ... id of the "beginning-of-sequence" token.         eos_token_id (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_zamba2.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ...      model_type = "zamba2"     attribute_map = {"head_dim": "attention_head_dim"}     keys_to_ignore_at_inf...

[View in documentation](configuration_zamba2.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_zamba2.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ... that this model might ever be used with.         hidden_size (`int`, *optional*, defaults to 2560):           ...

[View in documentation](configuration_zamba2.py_docs.md)

### `hybrid_layer_ids`

Occurrences: 1

Context: ..._logits_to_keep = num_logits_to_keep         self.hybrid_layer_ids = [index for index, type in enumerate(self.layers...

[View in documentation](configuration_zamba2.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_zamba2.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Zamba2Model`]         max_...

[View in documentation](configuration_zamba2.py_docs.md)

### `intermediate_size`

Occurrences: 6

Context: ...ther or not to use bias in various layers         intermediate_size (`int`, *optional*, defaults to 4 * hidden_size):...

[View in documentation](configuration_zamba2.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         num_logits_to_keep (`int` or `None...

[View in documentation](configuration_zamba2.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_zamba2.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...bute_map = {"head_dim": "attention_head_dim"}     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_zamba2.py_docs.md)

### `kv_channels`

Occurrences: 1

Context: ...ttention_heads = num_attention_heads         self.kv_channels = self.hidden_size // self.num_attention_heads   ...

[View in documentation](configuration_zamba2.py_docs.md)

### `layers_block_type`

Occurrences: 7

Context: ...    Number of hidden layers in the model.         layers_block_type (`list`, *optional*):             List of layer t...

[View in documentation](configuration_zamba2.py_docs.md)

### `mamba_d_conv`

Occurrences: 4

Context: ...to 64): shape of the state space latents.         mamba_d_conv (`int`, *optional*, defaults to 4): Size of the c...

[View in documentation](configuration_zamba2.py_docs.md)

### `mamba_d_state`

Occurrences: 4

Context: ... which can be either "mamba" or "hybrid".         mamba_d_state (`int`, *optional*, defaults to 64): shape of the...

[View in documentation](configuration_zamba2.py_docs.md)

### `mamba_expand`

Occurrences: 5

Context: ...ts to 4): Size of the convolution kernel.         mamba_expand (`int`, *optional*, defaults to 2): Expanding fac...

[View in documentation](configuration_zamba2.py_docs.md)

### `mamba_headdim`

Occurrences: 1

Context: ...  self.n_mamba_heads = n_mamba_heads         self.mamba_headdim = int(mamba_expand * hidden_size) // n_mamba_head...

[View in documentation](configuration_zamba2.py_docs.md)

### `mamba_ngroups`

Occurrences: 4

Context: ... used to determine the intermediate size.         mamba_ngroups (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_zamba2.py_docs.md)

### `max_position_embeddings`

Occurrences: 6

Context: ..._ids` passed when calling [`Zamba2Model`]         max_position_embeddings (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_zamba2.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "zamba2"     attribute_map = {"head_dim": "atte...

[View in documentation](configuration_zamba2.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_zamba2.py_docs.md)

### `n_mamba_heads`

Occurrences: 5

Context: ...      Accepted range of time step values.         n_mamba_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_zamba2.py_docs.md)

### `num_attention_heads`

Occurrences: 10

Context: ...function (function or string) in the MLP.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_zamba2.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... Dimension of the hidden representations.         num_hidden_layers (`int`, *optional*, defaults to 54):             ...

[View in documentation](configuration_zamba2.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](configuration_zamba2.py_docs.md)

### `num_logits_to_keep`

Occurrences: 6

Context: ...    relevant if `config.is_decoder=True`.         num_logits_to_keep (`int` or `None`, *optional*, defaults to 1):    ...

[View in documentation](configuration_zamba2.py_docs.md)

### `num_mem_blocks`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         num_mem_blocks (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_zamba2.py_docs.md)

### `num_query_groups`

Occurrences: 1

Context: ...den_size // self.num_attention_heads         self.num_query_groups = self.num_attention_heads         # Below, "mamb...

[View in documentation](configuration_zamba2.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...mory footprint             significantly.         pad_token_id (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_zamba2.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...on_head_dim"}     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_...

[View in documentation](configuration_zamba2.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_zamba2.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params   class Zamba2Config(Pre...

[View in documentation](configuration_zamba2.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...udes RoPE in the shared attention layers.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_zamba2.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ..._context = use_long_context         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_zamba2.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_zamba2.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params   class Zamba2Config(PreTrainedConfig):     r""" ...

[View in documentation](configuration_zamba2.py_docs.md)

### `time_step`

Occurrences: 2

Context: ...tional*, defaults to 0.001):             Minimum `time_step` used to bound `dt_proj.bias`.         time_step_...

[View in documentation](configuration_zamba2.py_docs.md)

### `time_step_floor`

Occurrences: 4

Context: ...`time_step` used to bound `dt_proj.bias`.         time_step_floor (`float`, *optional*, defaults to 0.0001):       ...

[View in documentation](configuration_zamba2.py_docs.md)

### `time_step_limit`

Occurrences: 4

Context: ... the `dt_proj.bias` layer initialization.         time_step_limit (`tuple`, *optional*):             Accepted range...

[View in documentation](configuration_zamba2.py_docs.md)

### `time_step_max`

Occurrences: 4

Context: ...`time_step` used to bound `dt_proj.bias`.         time_step_max (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_zamba2.py_docs.md)

### `time_step_min`

Occurrences: 4

Context: ...ps for the evolution matrices of mamba 2.         time_step_min (`float`, *optional*, defaults to 0.001):        ...

[View in documentation](configuration_zamba2.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...   This file was automatically generated from src/transformers/models/zamba2/modular_zamba2.py. #               ...

[View in documentation](configuration_zamba2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_zamba2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_zamba2.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_zamba2.py_docs.md)

### `use_conv_bias`

Occurrences: 4

Context: ...ds for the evolution matrices of mamba 2.         use_conv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_zamba2.py_docs.md)

### `use_long_context`

Occurrences: 5

Context: ...   The id of the "end-of-sequence" token.         use_long_context (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_zamba2.py_docs.md)

### `use_mem_eff_path`

Occurrences: 4

Context: ...e chunks that will comprise the sequence.         use_mem_eff_path (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_zamba2.py_docs.md)

### `use_mem_rope`

Occurrences: 4

Context: ...e shared MLP and shared attention layers.         use_mem_rope (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_zamba2.py_docs.md)

### `use_shared_attention_adapter`

Occurrences: 4

Context: ...   Number of unshared transformer blocks.         use_shared_attention_adapter (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_zamba2.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...dConfig`] for more information.     Args:         vocab_size (`int`, *optional*, defaults to 32000):          ...

[View in documentation](configuration_zamba2.py_docs.md)

