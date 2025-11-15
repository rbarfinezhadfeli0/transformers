# Keywords: configuration_phimoe.py

**File**: `src/transformers/models/phimoe/configuration_phimoe.py`
**Keywords extracted**: 62

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Microsoft and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_phimoe.py_docs.md)

### `Optional`

Occurrences: 27

Context: ... """PyTorch Phi-MoE model."""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_phimoe.py_docs.md)

### `PhimoeConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class PhimoeConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_phimoe.py_docs.md)

### `PhimoeModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`PhimoeModel`]. It is used to instantiate a Phi-moe     model ...

[View in documentation](configuration_phimoe.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_phimoe.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...missions and # limitations under the License.  """PyTorch Phi-MoE model."""  from typing import Optional  f...

[View in documentation](configuration_phimoe.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_phimoe.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ...hort_mscale, (int, float)):                 raise TypeError(                     f"`rope_parameters`'s short_...

[View in documentation](configuration_phimoe.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...gnore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_phimoe.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...al*, defaults to 0.0): Input jitter noise         attention_bias (`bool`, *optional*, defaults to `False`): Attent...

[View in documentation](configuration_phimoe.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... not specified, will default to `262144`.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_phimoe.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...             The id of the padding token.         bos_token_id (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_phimoe.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...E model."""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_phimoe.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ... id of the "beginning-of-sequence" token.         eos_token_id (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_phimoe.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...onfiguration     >>> configuration = PhimoeConfig.from_pretrained("microsoft/Phi-3.5-MoE-instruct")     >>> # Initi...

[View in documentation](configuration_phimoe.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class PhimoeConfig(PreTrainedConfig):...

[View in documentation](configuration_phimoe.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...it is not specified, will default to `8`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_phimoe.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ..._ids` passed when calling [`PhimoeModel`]         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_phimoe.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... allows sequence of up to 4096*32 tokens.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_phimoe.py_docs.md)

### `input_jitter_noise`

Occurrences: 4

Context: ...    Amount of noise to add to the router.         input_jitter_noise (`float`, *optional*, defaults to 0.0): Input jit...

[View in documentation](configuration_phimoe.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`PhimoeModel`]         hidd...

[View in documentation](configuration_phimoe.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 6400):           ...

[View in documentation](configuration_phimoe.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*): ...

[View in documentation](configuration_phimoe.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 8):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_phimoe.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ....config     ```"""      model_type = "phimoe"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_phimoe.py_docs.md)

### `lm_head_bias`

Occurrences: 4

Context: ...al*, defaults to `False`): Attention bias         lm_head_bias (`bool`, *optional*, defaults to `False`): LM hea...

[View in documentation](configuration_phimoe.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class P...

[View in documentation](configuration_phimoe.py_docs.md)

### `long_mscale`

Occurrences: 2

Context: ...arameters_long_mscale = self.rope_parameters.get("long_mscale", None)             if not isinstance(rope_parame...

[View in documentation](configuration_phimoe.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to `4096*32`):      ...

[View in documentation](configuration_phimoe.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "phimoe"     keys_to_ignore_at_inference = ["pa...

[View in documentation](configuration_phimoe.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_phimoe.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_phimoe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         num_experts_per_tok (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_phimoe.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_phimoe.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer encoder.         num_key_value_heads (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_phimoe.py_docs.md)

### `num_local_experts`

Occurrences: 4

Context: ...the `top-p` routing             parameter         num_local_experts (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_phimoe.py_docs.md)

### `original_max_position_embeddings`

Occurrences: 3

Context: ...meters["rope_type"] != "default":             if "original_max_position_embeddings" in self.rope_parameters:                 self.or...

[View in documentation](configuration_phimoe.py_docs.md)

### `output_router_logits`

Occurrences: 4

Context: ...  Number of experts per Sparse MLP layer.         output_router_logits (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_phimoe.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*):             The id of the pa...

[View in documentation](configuration_phimoe.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...pe = "phimoe"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_...

[View in documentation](configuration_phimoe.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_phimoe.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_phimoe.py_docs.md)

### `rope_parameters`

Occurrences: 12

Context: ...nd output word embeddings should be tied.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_phimoe.py_docs.md)

### `rope_parameters_long_mscale`

Occurrences: 3

Context: ..._parameters.get("short_mscale", None)             rope_parameters_long_mscale = self.rope_parameters.get("long_mscale", None)  ...

[View in documentation](configuration_phimoe.py_docs.md)

### `rope_parameters_short_mscale`

Occurrences: 3

Context: ...s["original_max_position_embeddings"]             rope_parameters_short_mscale = self.rope_parameters.get("short_mscale", None) ...

[View in documentation](configuration_phimoe.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ..._noise = input_jitter_noise         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_phimoe.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_phimoe.py_docs.md)

### `rope_type`

Occurrences: 1

Context: ...eta=rope_theta)          if self.rope_parameters["rope_type"] != "default":             if "original_max_posi...

[View in documentation](configuration_phimoe.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 4

Context: ...liary loss. See [here]() for more details         router_aux_loss_coef (`float`, *optional*, defaults to 0.001):        ...

[View in documentation](configuration_phimoe.py_docs.md)

### `router_jitter_noise`

Occurrences: 4

Context: ...  The aux loss factor for the total loss.         router_jitter_noise (`float`, *optional*, defaults to 0.01):         ...

[View in documentation](configuration_phimoe.py_docs.md)

### `short_mscale`

Occurrences: 2

Context: ...rameters_short_mscale = self.rope_parameters.get("short_mscale", None)             rope_parameters_long_mscale =...

[View in documentation](configuration_phimoe.py_docs.md)

### `sliding_window`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         sliding_window (`int`, *optional*):             Sliding window a...

[View in documentation](configuration_phimoe.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_phimoe.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...   The id of the "end-of-sequence" token.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_phimoe.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ad bias      Example:      ```python     >>> from transformers import PhimoeModel, PhimoeConfig     >>> # Initia...

[View in documentation](configuration_phimoe.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_phimoe.py_docs.md)

### `typing`

Occurrences: 1

Context: ... the License.  """PyTorch Phi-MoE model."""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_phimoe.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_phimoe.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...dConfig`] for more information.     Args:         vocab_size (`int`, *optional*, defaults to 32064):          ...

[View in documentation](configuration_phimoe.py_docs.md)

