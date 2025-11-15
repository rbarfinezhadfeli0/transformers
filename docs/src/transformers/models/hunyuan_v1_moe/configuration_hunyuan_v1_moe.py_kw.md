# Keywords: configuration_hunyuan_v1_moe.py

**File**: `src/transformers/models/hunyuan_v1_moe/configuration_hunyuan_v1_moe.py`
**Keywords extracted**: 58

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...) 2025 THL A29 Limited, a Tencent company and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `HunYuan`

Occurrences: 3

Context: ...uanMoEV1Model`]. It is used to instantiate an     HunYuan model according to the specified arguments, defin...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `HunYuanMoEV1Config`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class HunYuanMoEV1Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `Optional`

Occurrences: 23

Context: ...nMoEV1 model configuration"""  from typing import Optional, Union  from ...configuration_utils import PreTra...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...tional, Union  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...len(self.rope_parameters) != 2:             raise ValueError(                 "`rope_parameters` must be a dic...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...num_local_experts": "num_experts",     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `_rope_parameters_validation`

Occurrences: 1

Context: ...eddings,             **kwargs,         )      def _rope_parameters_validation(self):         """         Validate the `rope_par...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, defaults to `False`, *optional*, default...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "num_experts_per_tok": "moe_topk",   ...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...ults to 0):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 1):             B...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...n"""  from typing import Optional, Union  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `eod_token_id`

Occurrences: 2

Context: ...o 2):             End of stream token id.         eod_token_id (int, *optional*, defaults to 3):             Tok...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 2):             E...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class HunYuanMoEV1Config(PreTrainedCo...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...st form enables layer-wise customization.         head_dim (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...passed when calling [`HunYuanMoEV1Model`]         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`HunYuanMoEV1Model`]       ...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 11008):          ...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, d...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...n.     """      model_type = "hunyuan_v1_moe"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {      ...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class H...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...       The attention head dimension.     """      model_type = "hunyuan_v1_moe"     keys_to_ignore_at_inferenc...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `moe_topk`

Occurrences: 5

Context: ... as the number of experts for each layer.         moe_topk (int or List, *optional*, defaults to 1):        ...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `num_experts`

Occurrences: 5

Context: ...ut ratio for the attention probabilities.         num_experts (`int` or `List`, *optional*, defaults to 1):    ...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 1

Context: ..."past_key_values"]     attribute_map = {         "num_experts_per_tok": "moe_topk",         "num_local_experts": "num_e...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...sentations or shared MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `num_local_experts`

Occurrences: 1

Context: ...      "num_experts_per_tok": "moe_topk",         "num_local_experts": "num_experts",     }      def __init__(        ...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, defaults to 0):             P...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...nyuan_v1_moe"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "num_experts_per_...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `pretraining_tp`

Occurrences: 4

Context: ...undaries between different text segments.         pretraining_tp (`int`, *optional*, defaults to 1):             E...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `rope_parameters`

Occurrences: 18

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `rope_parameters_alpha`

Occurrences: 6

Context: ... self.rope_parameters.get("factor", None)         rope_parameters_alpha = self.rope_parameters.get("alpha", None)        ...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `rope_parameters_factor`

Occurrences: 6

Context: ... = self.rope_parameters.get("type", None)         rope_parameters_factor = self.rope_parameters.get("factor", None)       ...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `rope_parameters_type`

Occurrences: 4

Context: ...got {self.rope_parameters}"             )         rope_parameters_type = self.rope_parameters.get("type", None)         ...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...dropout = attention_dropout         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `sep_token_id`

Occurrences: 4

Context: ...l distinguish between separate documents.         sep_token_id (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...github.com/pytorch/pytorch/issues/76232).         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `typing`

Occurrences: 1

Context: ...nse. """HunYuanMoEV1 model configuration"""  from typing import Optional, Union  from ...configuration_uti...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 290943):         ...

[View in documentation](configuration_hunyuan_v1_moe.py_docs.md)

