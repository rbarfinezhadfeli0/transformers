# Keywords: configuration_lfm2.py

**File**: `src/transformers/models/lfm2/configuration_lfm2.py`
**Keywords extracted**: 48

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](configuration_lfm2.py_docs.md)

### `Lfm2Config`

Occurrences: 4

Context: ...onfig_validation, standardize_rope_params   class Lfm2Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_lfm2.py_docs.md)

### `Lfm2Model`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`Lfm2Model`]. It is used to instantiate a LFM2     model acc...

[View in documentation](configuration_lfm2.py_docs.md)

### `Optional`

Occurrences: 25

Context: ...limitations under the License. from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_lfm2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_lfm2.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_lfm2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...gnore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_lfm2.py_docs.md)

### `block_auto_adjust_ff_dim`

Occurrences: 4

Context: ...  Multiplier for the `intermediate_size`.         block_auto_adjust_ff_dim (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_lfm2.py_docs.md)

### `block_ff_dim`

Occurrences: 1

Context: ...nfig         self.intermediate_size = kwargs.get("block_ff_dim", intermediate_size)  # to fit original config ke...

[View in documentation](configuration_lfm2.py_docs.md)

### `block_ffn_dim_multiplier`

Occurrences: 4

Context: ...    Multiple for the `intermediate_size`.         block_ffn_dim_multiplier (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_lfm2.py_docs.md)

### `block_multiple_of`

Occurrences: 4

Context: ...          L_cache dim in the conv layers.         block_multiple_of (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_lfm2.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...ults to 0):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 1):             B...

[View in documentation](configuration_lfm2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...the License. from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_lfm2.py_docs.md)

### `conv_bias`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         conv_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_lfm2.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 2):             E...

[View in documentation](configuration_lfm2.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ..._hidden_layers))             self.layer_types = ["full_attention" if i in full_attn_idxs else "conv" for i in rang...

[View in documentation](configuration_lfm2.py_docs.md)

### `full_attn_idxs`

Occurrences: 6

Context: ...djust the dim of the `intermediate_size`.         full_attn_idxs (`Optional`, *optional*):             Index of th...

[View in documentation](configuration_lfm2.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...ts_ids` passed when calling [`Lfm2Model`]         hidden_size (`int`, *optional*, defaults to 2560):           ...

[View in documentation](configuration_lfm2.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... Lfm2 2 up to 4096, CodeLfm2 up to 16384.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_lfm2.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Lfm2Model`]         hidden...

[View in documentation](configuration_lfm2.py_docs.md)

### `intermediate_size`

Occurrences: 7

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 12288):          ...

[View in documentation](configuration_lfm2.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, d...

[View in documentation](configuration_lfm2.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 8):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_lfm2.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...el.config     ```"""      model_type = "lfm2"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_lfm2.py_docs.md)

### `layer_types`

Occurrences: 6

Context: ... Index of the layers which use attention.         layer_types (`Optional`, *optional*):             Type of eac...

[View in documentation](configuration_lfm2.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...ult to             `num_attention_heads`.         max_position_embeddings (`int`, *optional*, defaults to 128000):         ...

[View in documentation](configuration_lfm2.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "lfm2"     keys_to_ignore_at_inference = ["past...

[View in documentation](configuration_lfm2.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_lfm2.py_docs.md)

### `norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_lfm2.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_lfm2.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_lfm2.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_lfm2.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, defaults to 0):             P...

[View in documentation](configuration_lfm2.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...type = "lfm2"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_...

[View in documentation](configuration_lfm2.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params   class Lfm2Config(PreTr...

[View in documentation](configuration_lfm2.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_lfm2.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ... = block_auto_adjust_ff_dim         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_lfm2.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_lfm2.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params   class Lfm2Config(PreTrainedConfig):     r"""   ...

[View in documentation](configuration_lfm2.py_docs.md)

### `tie_embedding`

Occurrences: 1

Context: ...(self)          tie_word_embeddings = kwargs.get("tie_embedding", tie_word_embeddings)  # to fit original config ...

[View in documentation](configuration_lfm2.py_docs.md)

### `tie_word_embeddings`

Occurrences: 6

Context: ...o 2):             End of stream token id.         tie_word_embeddings (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_lfm2.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... Type of each layers.      ```python     >>> from transformers import Lfm2Model, Lfm2Config      >>> # Initializ...

[View in documentation](configuration_lfm2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         nor...

[View in documentation](configuration_lfm2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_lfm2.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_lfm2.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 65536):          ...

[View in documentation](configuration_lfm2.py_docs.md)

