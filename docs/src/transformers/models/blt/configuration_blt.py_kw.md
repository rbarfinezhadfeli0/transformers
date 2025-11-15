# Keywords: configuration_blt.py

**File**: `src/transformers/models/blt/configuration_blt.py`
**Keywords extracted**: 69

---

## Keyword Index

### `BltConfig`

Occurrences: 4

Context: ...it__(**kwargs, tie_word_embeddings=False)   class BltConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_blt.py_docs.md)

### `BltGlobalTransformerConfig`

Occurrences: 7

Context: ...it__(**kwargs, tie_word_embeddings=False)   class BltGlobalTransformerConfig(PreTrainedConfig):     """     Configuration clas...

[View in documentation](configuration_blt.py_docs.md)

### `BltLocalDecoderConfig`

Occurrences: 7

Context: ...it__(**kwargs, tie_word_embeddings=False)   class BltLocalDecoderConfig(PreTrainedConfig):     """     Configuration clas...

[View in documentation](configuration_blt.py_docs.md)

### `BltLocalEncoderConfig`

Occurrences: 7

Context: ...g   logger = logging.get_logger(__name__)   class BltLocalEncoderConfig(PreTrainedConfig):     """     Configuration clas...

[View in documentation](configuration_blt.py_docs.md)

### `BltModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`BltModel`]. It is used to instantiate a     Blt model acco...

[View in documentation](configuration_blt.py_docs.md)

### `BltPatcherConfig`

Occurrences: 7

Context: ...it__(**kwargs, tie_word_embeddings=False)   class BltPatcherConfig(PreTrainedConfig):     r"""     Configuration cla...

[View in documentation](configuration_blt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_blt.py_docs.md)

### `Optional`

Occurrences: 72

Context: ..."""Blt model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_blt.py_docs.md)

### `PreTrainedConfig`

Occurrences: 8

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_blt.py_docs.md)

### `RopeParameters`

Occurrences: 13

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_blt.py_docs.md)

### `__init__`

Occurrences: 10

Context: ...""      model_type = "blt_local_encoder"      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_blt.py_docs.md)

### `blt_global_transformer`

Occurrences: 1

Context: ...Transformer component.     """      model_type = "blt_global_transformer"      def __init__(         self,         hidden_...

[View in documentation](configuration_blt.py_docs.md)

### `blt_local_decoder`

Occurrences: 1

Context: ...cal Decoder component.     """      model_type = "blt_local_decoder"      def __init__(         self,         vocab_s...

[View in documentation](configuration_blt.py_docs.md)

### `blt_local_encoder`

Occurrences: 1

Context: ...cal Encoder component.     """      model_type = "blt_local_encoder"      def __init__(         self,         vocab_s...

[View in documentation](configuration_blt.py_docs.md)

### `blt_patcher`

Occurrences: 1

Context: ...g all weight matrices.     """      model_type = "blt_patcher"      def __init__(         self,         vocab_s...

[View in documentation](configuration_blt.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_blt.py_docs.md)

### `cross_attn_all_layers`

Occurrences: 6

Context: ...         vocab_size: Optional[int] = 260,         cross_attn_all_layers: Optional[bool] = False,         cross_attn_k: Op...

[View in documentation](configuration_blt.py_docs.md)

### `cross_attn_k`

Occurrences: 11

Context: ..._attn_all_layers: Optional[bool] = False,         cross_attn_k: Optional[int] = 2,         hidden_size_global: O...

[View in documentation](configuration_blt.py_docs.md)

### `decoder_config`

Occurrences: 13

Context: ...the local encoder component of the model.         decoder_config (`BltLocalDecoderConfig`, *optional*):           ...

[View in documentation](configuration_blt.py_docs.md)

### `encoder_config`

Occurrences: 14

Context: ...n for the patcher component of the model.         encoder_config (`BltLocalEncoderConfig`, *optional*):           ...

[View in documentation](configuration_blt.py_docs.md)

### `encoder_cross_output_size`

Occurrences: 4

Context: ...s needed based on dimension mismatch (7b)         encoder_cross_output_size = self.encoder_config.hidden_size * self.cross_at...

[View in documentation](configuration_blt.py_docs.md)

### `encoder_hash_byte_group_nb_functions`

Occurrences: 4

Context: ...ry size for the encoder hash byte groups.         encoder_hash_byte_group_nb_functions (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_blt.py_docs.md)

### `encoder_hash_byte_group_size`

Occurrences: 4

Context: ... cross-attention heads used in the model.         encoder_hash_byte_group_size (`list`, *optional*):             List of byte gr...

[View in documentation](configuration_blt.py_docs.md)

### `encoder_hash_byte_group_vocab`

Occurrences: 4

Context: ... sizes used in the encoder hash function.         encoder_hash_byte_group_vocab (`int`, *optional*, defaults to 500002):         ...

[View in documentation](configuration_blt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class BltLocalEncoderConfig(PreTraine...

[View in documentation](configuration_blt.py_docs.md)

### `global_config`

Occurrences: 15

Context: ...the local decoder component of the model.         global_config (`BltGlobalTransformerConfig`, *optional*):      ...

[View in documentation](configuration_blt.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...y_value_heads or num_attention_heads         self.head_dim = hidden_size // num_attention_heads         self...

[View in documentation](configuration_blt.py_docs.md)

### `hidden_act`

Occurrences: 10

Context: ...ters | dict[str, RopeParameters]] = None,         hidden_act: Optional[str] = "silu",         intermediate_siz...

[View in documentation](configuration_blt.py_docs.md)

### `hidden_size`

Occurrences: 23

Context: ...hidden_size_global: Optional[int] = 2048,         hidden_size: Optional[int] = 1024,         num_attention_head...

[View in documentation](configuration_blt.py_docs.md)

### `hidden_size_global`

Occurrences: 6

Context: ...         cross_attn_k: Optional[int] = 2,         hidden_size_global: Optional[int] = 2048,         hidden_size: Optio...

[View in documentation](configuration_blt.py_docs.md)

### `initializer_range`

Occurrences: 33

Context: ... intermediate_size: Optional[int] = 2816,         initializer_range: Optional[float] = 0.02,         **kwargs,     ):...

[View in documentation](configuration_blt.py_docs.md)

### `inputs_ids`

Occurrences: 2

Context: ...okens that can be represented by the             `inputs_ids` passed when calling the patcher model.         h...

[View in documentation](configuration_blt.py_docs.md)

### `intermediate_size`

Occurrences: 13

Context: ...      hidden_act: Optional[str] = "silu",         intermediate_size: Optional[int] = 2816,         initializer_range:...

[View in documentation](configuration_blt.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_blt.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...facebook/blt)     """      model_type = "blt"     keys_to_ignore_at_inference = ["past_key_values"]     sub_configs = {        ...

[View in documentation](configuration_blt.py_docs.md)

### `kwargs`

Occurrences: 34

Context: ...tializer_range: Optional[float] = 0.02,         **kwargs,     ):         self.vocab_size = vocab_size     ...

[View in documentation](configuration_blt.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class B...

[View in documentation](configuration_blt.py_docs.md)

### `max_patch_length`

Occurrences: 4

Context: ...ch size used during the patching process.         max_patch_length (`int`, *optional*):             Maximum length o...

[View in documentation](configuration_blt.py_docs.md)

### `max_position_embeddings`

Occurrences: 19

Context: ...,         dropout: Optional[float] = 0.0,         max_position_embeddings: Optional[int] = 24576,         rope_parameters: ...

[View in documentation](configuration_blt.py_docs.md)

### `model_type`

Occurrences: 5

Context: ...for the Blt Local Encoder component.     """      model_type = "blt_local_encoder"      def __init__(         ...

[View in documentation](configuration_blt.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_blt.py_docs.md)

### `num_attention_heads`

Occurrences: 23

Context: ...       hidden_size: Optional[int] = 1024,         num_attention_heads: Optional[int] = 16,         num_key_value_heads:...

[View in documentation](configuration_blt.py_docs.md)

### `num_hidden_layers`

Occurrences: 13

Context: ...um_key_value_heads: Optional[int] = None,         num_hidden_layers: Optional[int] = 1,         rms_norm_eps: Optiona...

[View in documentation](configuration_blt.py_docs.md)

### `num_key_value_heads`

Occurrences: 16

Context: ... num_attention_heads: Optional[int] = 16,         num_key_value_heads: Optional[int] = None,         num_hidden_layers:...

[View in documentation](configuration_blt.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ..._type = "blt"     keys_to_ignore_at_inference = ["past_key_values"]     sub_configs = {         "patcher_config": B...

[View in documentation](configuration_blt.py_docs.md)

### `patch_in_forward`

Occurrences: 4

Context: ... that this model might ever be used with.         patch_in_forward (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_blt.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...perform patching during the forward pass.         patch_size (`int`, *optional*, defaults to 4):             S...

[View in documentation](configuration_blt.py_docs.md)

### `patcher_config`

Occurrences: 13

Context: ...ctions used in the encoder byte grouping.         patcher_config (`BltPatcherConfig`, *optional*):             Con...

[View in documentation](configuration_blt.py_docs.md)

### `patching_batch_size`

Occurrences: 4

Context: ...ed for determining when to apply patches.         patching_batch_size (`int`, *optional*, defaults to 1):             B...

[View in documentation](configuration_blt.py_docs.md)

### `patching_device`

Occurrences: 2

Context: ....max_patch_length = max_patch_length         self.patching_device = kwargs.get("patching_device", "cuda")         s...

[View in documentation](configuration_blt.py_docs.md)

### `patching_mode`

Occurrences: 4

Context: ...e patches used in the patching mechanism.         patching_mode (`str`, *optional*, defaults to `"entropy"`):    ...

[View in documentation](configuration_blt.py_docs.md)

### `patching_threshold`

Occurrences: 4

Context: ...patching, such as entropy-based patching.         patching_threshold (`float`, *optional*, defaults to 1.34):         ...

[View in documentation](configuration_blt.py_docs.md)

### `patching_threshold_add`

Occurrences: 2

Context: ...wargs.get("realtime_patching", True)         self.patching_threshold_add = kwargs.get("patching_threshold_add")         se...

[View in documentation](configuration_blt.py_docs.md)

### `realtime_patching`

Occurrences: 2

Context: ...wargs.get("patching_device", "cuda")         self.realtime_patching = kwargs.get("realtime_patching", True)         s...

[View in documentation](configuration_blt.py_docs.md)

### `rms_norm_eps`

Occurrences: 13

Context: ...    num_hidden_layers: Optional[int] = 1,         rms_norm_eps: Optional[float] = 1e-5,         dropout: Optiona...

[View in documentation](configuration_blt.py_docs.md)

### `rope_config_validation`

Occurrences: 3

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_blt.py_docs.md)

### `rope_parameters`

Occurrences: 22

Context: ...sition_embeddings: Optional[int] = 24576,         rope_parameters: Optional[RopeParameters | dict[str, RopeParamete...

[View in documentation](configuration_blt.py_docs.md)

### `rope_scaling`

Occurrences: 20

Context: ...r_range = initializer_range         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_blt.py_docs.md)

### `rope_theta`

Occurrences: 22

Context: ... of rotary position embeddings parameters         rope_theta = kwargs.get("rope_theta", 500000.0)         stan...

[View in documentation](configuration_blt.py_docs.md)

### `standardize_rope_params`

Occurrences: 6

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_blt.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     sub_configs = {         "patcher_config": BltPatcherConfig,  ...

[View in documentation](configuration_blt.py_docs.md)

### `tie_word_embeddings`

Occurrences: 18

Context: ...   rope_config_validation(self)          # Remove tie_word_embeddings from kwargs to avoid duplicate parameter error   ...

[View in documentation](configuration_blt.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...position_embeddings`.      ```python     >>> from transformers import BltModel, BltConfig      >>> # Initializin...

[View in documentation](configuration_blt.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.     """    ...

[View in documentation](configuration_blt.py_docs.md)

### `typing`

Occurrences: 1

Context: ... the License. """Blt model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_blt.py_docs.md)

### `vocab_size`

Occurrences: 14

Context: ...encoder"      def __init__(         self,         vocab_size: Optional[int] = 260,         cross_attn_all_laye...

[View in documentation](configuration_blt.py_docs.md)

