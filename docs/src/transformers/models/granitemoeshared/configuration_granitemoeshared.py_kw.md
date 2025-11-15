# Keywords: configuration_granitemoeshared.py

**File**: `src/transformers/models/granitemoeshared/configuration_granitemoeshared.py`
**Keywords extracted**: 56

---

## Keyword Index

### `GraniteMoeShared`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """GraniteMoeShared model configuration"""  from typing import Option...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `GraniteMoeSharedConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class GraniteMoeSharedConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `GraniteMoeSharedModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`GraniteMoeSharedModel`]. It is used to instantiate an GraniteMoeShared ...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... coding=utf-8 # Copyright 2024 EleutherAI and the HuggingFace Inc. team. All rights reserved. # # This code is ...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `Optional`

Occurrences: 28

Context: ...Shared model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...gnore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `attention_multiplier`

Occurrences: 4

Context: ...l*, defaults to 1.0): residual multiplier         attention_multiplier (`float`, *optional*, defaults to 1.0): attention...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...optional*):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 1):             B...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `embedding_multiplier`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         embedding_multiplier (`float`, *optional*, defaults to 1.0): embedding...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 2):             E...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class GraniteMoeSharedConfig(PreTrain...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...ed when calling [`GraniteMoeSharedModel`]         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`GraniteMoeSharedModel`]   ...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 11008):          ...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*): ...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...  ```"""      model_type = "granitemoeshared"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class G...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `logits_scaling`

Occurrences: 4

Context: ...*, defaults to 1.0): embedding multiplier         logits_scaling (`float`, *optional*, defaults to 1.0): divisor f...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "granitemoeshared"     keys_to_ignore_at_infere...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `num_experts_per_tok`

Occurrences: 4

Context: ..., defaults to 8): total number of experts         num_experts_per_tok (`int`, *optional*, defaults to 2): number of exp...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `num_local_experts`

Occurrences: 4

Context: ...*, defaults to 1.0): attention multiplier         num_local_experts (`int`, *optional*, defaults to 8): total number ...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `output_router_logits`

Occurrences: 4

Context: ...faults to 2): number of experts per token         output_router_logits (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*):             Padding token id...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...itemoeshared"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `position_embedding_type`

Occurrences: 1

Context: ...ope embedding type, hardcoded for BC         self.position_embedding_type = "rope"         # Try to set `rope_scaling` if a...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `residual_multiplier`

Occurrences: 4

Context: ...faults to 1.0): divisor for output logits         residual_multiplier (`float`, *optional*, defaults to 1.0): residual ...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `rope_config_validation`

Occurrences: 3

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...ion_embedding_type = "rope"         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 4

Context: ...w the model to output the auxiliary loss.         router_aux_loss_coef (`float`, *optional*, defaults to 0.001): router ...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `shared_intermediate_size`

Occurrences: 4

Context: ...0.001): router auxiliary loss coefficient         shared_intermediate_size (`int`, *optional*, defaults to 0): intermediate ...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...o 2):             End of stream token id.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...   no shared experts.      ```python     >>> from transformers import GraniteMoeSharedModel, GraniteMoeSharedCon...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `typing`

Occurrences: 1

Context: ... """GraniteMoeShared model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_granitemoeshared.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 32000):          ...

[View in documentation](configuration_granitemoeshared.py_docs.md)

