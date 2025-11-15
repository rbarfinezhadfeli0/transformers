# Keywords: configuration_modernbert_decoder.py

**File**: `src/transformers/models/modernbert_decoder/configuration_modernbert_decoder.py`
**Keywords extracted**: 66

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...t 2025 Johns Hopkins University, LightOn, and the HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `LightOn`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨 # Copyright 2025 Johns Hopkins University, LightOn, and the HuggingFace Inc. team. All rights reserv...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `ModernBert`

Occurrences: 4

Context: ...rnBertDecoderModel`]. It is used to instantiate a ModernBert     decoder model according to the specified argu...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `ModernBertDecoderConfig`

Occurrences: 4

Context: ...onfig_validation, standardize_rope_params   class ModernBertDecoderConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `ModernBertDecoderModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`ModernBertDecoderModel`]. It is used to instantiate a ModernBert     dec...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `Optional`

Occurrences: 31

Context: ...imitations under the License.  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...gnore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ... 50282):             Separation token id.         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...```"""      model_type = "modernbert-decoder"     attribute_map = {"rope_theta": "global_rope_theta"}     keys_to...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...282):             End of stream token id.         bos_token_id (`int`, *optional*, defaults to 50281):          ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `classifier_activation`

Occurrences: 4

Context: ...   Whether to use bias in the classifier.         classifier_activation (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `classifier_bias`

Occurrences: 4

Context: ...    The dropout ratio for the classifier.         classifier_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `classifier_dropout`

Occurrences: 4

Context: ...hether to use bias in the decoder layers.         classifier_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `cls_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         cls_token_id (`int`, *optional*, defaults to 50281):          ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...he License.  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `decoder_bias`

Occurrences: 4

Context: ...    The dropout ratio for the MLP layers.         decoder_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `embedding_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         embedding_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ... to 50283):             Padding token id.         eos_token_id (`int`, *optional*, defaults to 50282):          ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `full_attention`

Occurrences: 3

Context: ...    `global_attn_every_n_layers`. Should contain "full_attention" or "sliding_attention".         rope_parameters ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `global_attn_every_n_layers`

Occurrences: 7

Context: ...of the sliding window size, so 128 => 64.         global_attn_every_n_layers (`int`, *optional*, defaults to 3):             E...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `global_rope_theta`

Occurrences: 2

Context: ...bert-decoder"     attribute_map = {"rope_theta": "global_rope_theta"}     keys_to_ignore_at_inference = ["past_key_va...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `hidden_activation`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         hidden_activation (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...d when calling [`ModernBertDecoderModel`]         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `initializer_cutoff_factor`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         initializer_cutoff_factor (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`ModernBertDecoderModel`]  ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 1152):           ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         local_attention (`int`, *optional*...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...ute_map = {"rope_theta": "global_rope_theta"}     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `layer_id`

Occurrences: 2

Context: ...            self.layer_types = []             for layer_id in range(num_hidden_layers):                 if l...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `layer_types`

Occurrences: 10

Context: ...bal attention instead of local attention.         layer_types (`list[str]`, *optional*):             List of la...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `local_attention`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         local_attention (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `local_rope_theta`

Occurrences: 1

Context: ....0)         rope_local_base_freq = getattr(self, "local_rope_theta", 10000.0)         standardize_rope_params(      ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...to `"gelu"`             if not specified.         max_position_embeddings (`int`, *optional*, defaults to 8192):           ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `mlp_bias`

Occurrences: 4

Context: ...    The dropout ratio for the embeddings.         mlp_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `mlp_dropout`

Occurrences: 4

Context: ...   Whether to use bias in the MLP layers.         mlp_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "modernbert-decoder"     attribute_map = {"rope...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `modernbert_decoder`

Occurrences: 1

Context: ...omatically generated from src/transformers/models/modernbert_decoder/modular_modernbert_decoder.py. #               Do...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `modular_modernbert_decoder`

Occurrences: 2

Context: ...d from src/transformers/models/modernbert_decoder/modular_modernbert_decoder.py. #               Do NOT edit this file manuall...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `norm_bias`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         norm_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 22):             ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ... to use bias in the normalization layers.         pad_token_id (`int`, *optional*, defaults to 50283):          ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ..._rope_theta"}     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `reference_compile`

Occurrences: 1

Context: ...   # for consistency with ModernBert         self.reference_compile = False          # Set up layer_types for standar...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params   class ModernBertDecode...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `rope_local_base_freq`

Occurrences: 2

Context: ...ttr(self, "global_rope_theta", 160_000.0)         rope_local_base_freq = getattr(self, "local_rope_theta", 10000.0)     ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ... "full_attention" or "sliding_attention".         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ... global_attn_every_n_layers         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `sep_token_id`

Occurrences: 4

Context: ...81):             Classification token id.         sep_token_id (`int`, *optional*, defaults to 50282):          ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `sliding_attention`

Occurrences: 3

Context: ...ry_n_layers`. Should contain "full_attention" or "sliding_attention".         rope_parameters (`RopeParameters`, *opt...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `sliding_window`

Occurrences: 1

Context: ...es ModernBERT but is only half of it         self.sliding_window = local_attention // 2 if local_attention else -1...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params   class ModernBertDecoderConfig(PreTrainedConfig)...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...   This file was automatically generated from src/transformers/models/modernbert_decoder/modular_modernbert_deco...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         ini...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...e activation function for the classifier.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 50368):          ...

[View in documentation](configuration_modernbert_decoder.py_docs.md)

