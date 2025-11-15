# Keywords: configuration_granitemoehybrid.py

**File**: `src/transformers/models/granitemoehybrid/configuration_granitemoehybrid.py`
**Keywords extracted**: 73

---

## Keyword Index

### `GraniteMoeHybrid`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """GraniteMoeHybrid model configuration"""  from typing import Option...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridConfig`

Occurrences: 5

Context: ...g   logger = logging.get_logger(__name__)   class GraniteMoeHybridConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridModel`

Occurrences: 2

Context: ...esented by the `inputs_ids` passed when calling [`GraniteMoeHybridModel`]         hidden_size (`int`, *optional*, default...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 IBM and the HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `HybridMambaAttentionDynamicCache`

Occurrences: 1

Context: ...       )      # overwrite the function to use in `HybridMambaAttentionDynamicCache`     @property     def layers_block_type(self):  ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `Optional`

Occurrences: 38

Context: ...Hybrid model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...for layer_type in layer_types):             raise ValueError("layer_types must be a list strings in  [`mamba` ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...gnore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `attention_multiplier`

Occurrences: 4

Context: ...*, defaults to 1.0): residual multiplier.         attention_multiplier (`float`, *optional*, defaults to 1.0): attention...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...  ```"""      model_type = "granitemoehybrid"     attribute_map = {         "layers_block_type": "layer_types",  ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...optional*):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 1):             B...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `embedding_multiplier`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         embedding_multiplier (`float`, *optional*, defaults to 1.0): embedding...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 2):             E...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class GraniteMoeHybridConfig(PreTrain...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...ed when calling [`GraniteMoeHybridModel`]         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `in_proj`

Occurrences: 1

Context: ...o use bias in the input and output projections (["in_proj", "out_proj"])             of the mamba mixer blo...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that             can be represented by the `inputs_ids` passed when calling [`GraniteMoeHybridModel`]   ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 11008):          ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models).             Only relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*): ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...    "layers_block_type": "layer_types",     }     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `layer_type`

Occurrences: 2

Context: ..._size          if layer_types is not None and any(layer_type not in ["mamba", "attention"] for layer_type in l...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `layer_types`

Occurrences: 10

Context: ...4): intermediate size for shared experts.         layer_types (`List`, *optional*): list of strings to be used ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `layers_block_type`

Occurrences: 2

Context: ..."granitemoehybrid"     attribute_map = {         "layers_block_type": "layer_types",     }     keys_to_ignore_at_infe...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class G...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `logits_scaling`

Occurrences: 4

Context: ..., defaults to 1.0): embedding multiplier.         logits_scaling (`float`, *optional*, defaults to 1.0): divisor f...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `mamba_chunk_size`

Occurrences: 4

Context: ...to determine the mamba intermediate size.         mamba_chunk_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `mamba_conv_bias`

Occurrences: 4

Context: ...the sequence when doing prefill/training.         mamba_conv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `mamba_d_conv`

Occurrences: 4

Context: ...           Head embedding dimension size.         mamba_d_conv (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `mamba_d_head`

Occurrences: 7

Context: ...e dimension the mamba latent state space.         mamba_d_head (`int`, *optional*, defaults to `"auto"`):       ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `mamba_d_state`

Occurrences: 4

Context: ...     The number of the mamba groups used.         mamba_d_state (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `mamba_expand`

Occurrences: 6

Context: ...The size of the mamba convolution kernel.         mamba_expand (`int`, *optional*, defaults to 2):             E...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `mamba_intermediate`

Occurrences: 4

Context: ...ta)         rope_config_validation(self)          mamba_intermediate = mamba_expand * hidden_size          if layer_ty...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `mamba_n_groups`

Occurrences: 4

Context: ...          The number of mamba heads used.         mamba_n_groups (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `mamba_n_heads`

Occurrences: 8

Context: ...   Allowed choices: "mamba", "attention".         mamba_n_heads (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `mamba_proj_bias`

Occurrences: 4

Context: ...nvolution layer of the mamba mixer block.         mamba_proj_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "granitemoehybrid"     attribute_map = {       ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `num_experts_per_tok`

Occurrences: 4

Context: ... defaults to 8): total number of experts.         num_experts_per_tok (`int`, *optional*, defaults to 2): number of exp...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `num_local_experts`

Occurrences: 4

Context: ..., defaults to 1.0): attention multiplier.         num_local_experts (`int`, *optional*, defaults to 8): total number ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ...in the input and output projections (["in_proj", "out_proj"])             of the mamba mixer block.     ```p...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `output_router_logits`

Occurrences: 4

Context: ...aults to 2): number of experts per token.         output_router_logits (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...nly relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*):             Padding token id...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...types",     }     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `residual_multiplier`

Occurrences: 4

Context: ...aults to 1.0): divisor for output logits.         residual_multiplier (`float`, *optional*, defaults to 1.0): residual ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ... = shared_intermediate_size         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 4

Context: ...w the model to output the auxiliary loss.         router_aux_loss_coef (`float`, *optional*, defaults to 0.001): router ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `shared_intermediate_size`

Occurrences: 4

Context: ...0.001): router auxiliary loss coefficient         shared_intermediate_size (`int`, *optional*, defaults to 1024): intermedia...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...o 2):             End of stream token id.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...the mamba mixer block.     ```python     >>> from transformers import GraniteMoeHybridModel, GraniteMoeHybridCon...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `typing`

Occurrences: 1

Context: ... """GraniteMoeHybrid model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 32000):          ...

[View in documentation](configuration_granitemoehybrid.py_docs.md)

