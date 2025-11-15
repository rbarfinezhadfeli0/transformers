# Keywords: configuration_recurrent_gemma.py

**File**: `src/transformers/models/recurrent_gemma/configuration_recurrent_gemma.py`
**Keywords extracted**: 53

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Google Inc. HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `Optional`

Occurrences: 23

Context: ...tGemma model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `RecurrentGemma`

Occurrences: 5

Context: ...rmissions and # limitations under the License. """RecurrentGemma model configuration"""  from typing import Option...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `RecurrentGemmaConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class RecurrentGemmaConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `RecurrentGemmaModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`RecurrentGemmaModel`]. It is used to instantiate a RecurrentGemma    ...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ads > self.num_attention_heads:             raise ValueError("The number of `num_key_value_heads` must be smal...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...`"""      model_type = "recurrent_gemma"      def __init__(         self,         num_hidden_layers: Optiona...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...6): Number of key value heads to use GQA.         attention_bias (`bool`, *optional*, defaults to `False`): whethe...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...to initialize the `temporal_block` layer.         attention_dropout (`float`, *optional*, defaults to 0.0): dropout v...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `attention_window_size`

Occurrences: 4

Context: ...of the embeddings by `sqrt(hidden_size)`.         attention_window_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `block_types`

Occurrences: 5

Context: ...   with longer `max_position_embeddings`.         block_types (`list[str]`, *optional*, defaults to `('recurren...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...o 1):             End of stream token id.         bos_token_id (`int`, *optional*, defaults to 2):             B...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...ults to 0):             Padding token id.         eos_token_id (`int`, *optional*, defaults to 1):             E...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `final_w_init_variance_scale`

Occurrences: 1

Context: ...riance_scale = w_init_variance_scale         self.final_w_init_variance_scale = 2.0 / self.num_hidden_layers         # Try to s...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 2

Context: ...(``str` or `function``, *optional*, defaults to `"gelu_pytorch_tanh"`):             The hidden activation used in the...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class RecurrentGemmaConfig(PreTrained...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ...idden_activation = hidden_activation         self.head_dim = self.hidden_size // self.num_attention_heads   ...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `hidden_activation`

Occurrences: 4

Context: ...            Beginning of stream token id.         hidden_activation (``str` or `function``, *optional*, defaults to `...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...ssed when calling [`RecurrentGemmaModel`]         hidden_size (`int`, *optional*, defaults to 2560):           ...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`RecurrentGemmaModel`]     ...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 7680):           ...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, d...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `layers_block_type`

Occurrences: 1

Context: ...       **kwargs,         )      @property     def layers_block_type(self):         return (self.block_types * 100)[: ...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class R...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `logits_soft_cap`

Occurrences: 4

Context: ...nv1d layers used in the recurrent blocks.         logits_soft_cap (`float`, *optional*, defaults to 30.0):         ...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `lru_width`

Occurrences: 6

Context: ...       This number must divide `hidden_size` and `lru_width`.         lru_width (`int` or `None`, *optional*)...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...ase you want to use RoPE             with longer `max_position_embeddings`.         block_types (`list[str]`, *optional*, d...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "recurrent_gemma"      def __init__(         se...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...    Dimension of the MLP representations.         num_attention_heads (`int`, *optional*, defaults to 10):             ...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...onfig`] for more information.       Args:         num_hidden_layers (`int`, *optional*, defaults to 26):             ...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...value to use after the attention softmax.         num_key_value_heads (`16`, *optional*, defaults to 16): Number of key...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, defaults to 0):             P...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `partial_rotary_factor`

Occurrences: 4

Context: ...l as the MLP layer of the decoder layers.         partial_rotary_factor (`float`, *optional*, defaults to 0.5):          ...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `recurrent_gemma`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "recurrent_gemma"      def __init__(         self,         num_hid...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...omputation in the Causal LM architecture.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ... initialization of the rotary embeddings.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ....0 / self.num_hidden_layers         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `temporal_block`

Occurrences: 1

Context: ...g blocks that will be repeated to initialize the `temporal_block` layer.         attention_dropout (`float`, *opti...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...itialization variance.     ```python     >>> from transformers import RecurrentGemmaModel, RecurrentGemmaConfig ...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `typing`

Occurrences: 1

Context: ...e. """RecurrentGemma model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...The number of hidden layers in the model.         vocab_size (`int`, *optional*, defaults to 256000):         ...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

### `w_init_variance_scale`

Occurrences: 4

Context: ...v of the Attention layer should have bias         w_init_variance_scale (`float`, *optional*, defaults to 0.01): weight i...

[View in documentation](configuration_recurrent_gemma.py_docs.md)

