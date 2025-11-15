# Keywords: configuration_falcon.py

**File**: `src/transformers/models/falcon/configuration_falcon.py`
**Keywords extracted**: 48

---

## Keyword Index

### `FalconConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class FalconConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_falcon.py_docs.md)

### `FalconModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`FalconModel`]. It is used to instantiate a Falcon     model a...

[View in documentation](configuration_falcon.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ing=utf-8 # Copyright 2023 the Falcon authors and HuggingFace Inc. team.  All rights reserved. # # Licensed und...

[View in documentation](configuration_falcon.py_docs.md)

### `Optional`

Occurrences: 23

Context: ...e. """Falcon configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_falcon.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_falcon.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_falcon.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...gnore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_falcon.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...  The dropout probability for MLP layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_falcon.py_docs.md)

### `bos_token_id`

Occurrences: 6

Context: ...   with longer `max_position_embeddings`.         bos_token_id (`int`, *optional*, defaults to 11):             ...

[View in documentation](configuration_falcon.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_falcon.py_docs.md)

### `eos_token_id`

Occurrences: 6

Context: ... id of the "beginning-of-sequence" token.         eos_token_id (`int`, *optional*, defaults to 11):             ...

[View in documentation](configuration_falcon.py_docs.md)

### `ffn_hidden_size`

Occurrences: 6

Context: ...   The id of the "end-of-sequence" token.         ffn_hidden_size (`int`, *optional*):             The hidden size ...

[View in documentation](configuration_falcon.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class FalconConfig(PreTrainedConfig):...

[View in documentation](configuration_falcon.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ...id=eos_token_id, **kwargs)      @property     def head_dim(self):         return self.hidden_size // self.nu...

[View in documentation](configuration_falcon.py_docs.md)

### `hidden_dropout`

Occurrences: 4

Context: ... if             `config.is_decoder=True`.         hidden_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_falcon.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ..._ids` passed when calling [`FalconModel`]         hidden_size (`int`, *optional*, defaults to 4544):           ...

[View in documentation](configuration_falcon.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...n used by the layer normalization layers.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_falcon.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`FalconModel`]         hidd...

[View in documentation](configuration_falcon.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only relevant if             `config.is_decoder=True`.         hidden_dropout (`float`, *optional...

[View in documentation](configuration_falcon.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ....config     ```"""      model_type = "falcon"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_falcon.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 4

Context: ...llel             attention, otherwise, 1.         layer_norm_epsilon (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_falcon.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class F...

[View in documentation](configuration_falcon.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...    Whether to use bias on Linear layers.         max_position_embeddings (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_falcon.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "falcon"     keys_to_ignore_at_inference = ["pa...

[View in documentation](configuration_falcon.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_falcon.py_docs.md)

### `multi_query`

Occurrences: 5

Context: ...Falcon-40B) decoder architecture. If `True`, the `multi_query` and `parallel_attn`             arguments are ig...

[View in documentation](configuration_falcon.py_docs.md)

### `n_embed`

Occurrences: 5

Context: ... vocab_size         # Backward compatibility with n_embed kwarg         n_embed = kwargs.pop("n_embed", Non...

[View in documentation](configuration_falcon.py_docs.md)

### `new_decoder_architecture`

Occurrences: 7

Context: ... positional biases during self-attention.         new_decoder_architecture (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_falcon.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 71):             ...

[View in documentation](configuration_falcon.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ... Dimension of the hidden representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_falcon.py_docs.md)

### `num_kv_heads`

Occurrences: 5

Context: ...dropout probability for attention layers.         num_kv_heads (`int`, *optional*):             Number of key-va...

[View in documentation](configuration_falcon.py_docs.md)

### `num_ln_in_parallel_attn`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_ln_in_parallel_attn (`int`, *optional*):             Set to 2 if sepa...

[View in documentation](configuration_falcon.py_docs.md)

### `parallel_attn`

Occurrences: 5

Context: ...r architecture. If `True`, the `multi_query` and `parallel_attn`             arguments are ignored, as the new de...

[View in documentation](configuration_falcon.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...pe = "falcon"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_...

[View in documentation](configuration_falcon.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_falcon.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...dels with RoPE support up to 2048 tokens.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_falcon.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...den_size = ffn_hidden_size          # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_falcon.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_falcon.py_docs.md)

### `rotary`

Occurrences: 2

Context: ...parameters          # Validate the correctness of rotary position embeddings parameters         rope_theta...

[View in documentation](configuration_falcon.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_falcon.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... layer.      Example:      ```python     >>> from transformers import FalconModel, FalconConfig      >>> # Initi...

[View in documentation](configuration_falcon.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         use...

[View in documentation](configuration_falcon.py_docs.md)

### `typing`

Occurrences: 1

Context: ...der the License. """Falcon configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_falcon.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_falcon.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 65024):          ...

[View in documentation](configuration_falcon.py_docs.md)

