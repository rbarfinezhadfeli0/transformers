# Keywords: configuration_modernbert.py

**File**: `src/transformers/models/modernbert/configuration_modernbert.py`
**Keywords extracted**: 69

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...024 Answer.AI, LightOn, and contributors, and the HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](configuration_modernbert.py_docs.md)

### `LightOn`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # Copyright 2024 Answer.AI, LightOn, and contributors, and the HuggingFace Inc. team....

[View in documentation](configuration_modernbert.py_docs.md)

### `Literal`

Occurrences: 2

Context: ...imitations under the License.  from typing import Literal, Optional  from ...configuration_utils import Pre...

[View in documentation](configuration_modernbert.py_docs.md)

### `ModernBert`

Occurrences: 3

Context: ...[`ModernBertModel`]. It is used to instantiate an ModernBert     model according to the specified arguments, d...

[View in documentation](configuration_modernbert.py_docs.md)

### `ModernBertConfig`

Occurrences: 4

Context: ...onfig_validation, standardize_rope_params   class ModernBertConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_modernbert.py_docs.md)

### `ModernBertModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`ModernBertModel`]. It is used to instantiate an ModernBert     mo...

[View in documentation](configuration_modernbert.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...ral, Optional  from ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_util...

[View in documentation](configuration_modernbert.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...ype_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_modernbert.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...pooling not in ["cls", "mean"]:             raise ValueError(                 f'Invalid value for `classifier_...

[View in documentation](configuration_modernbert.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...gnore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_modernbert.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ... 50282):             Separation token id.         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_modernbert.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_modernbert.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...fig     ```"""      model_type = "modernbert"     attribute_map = {"rope_theta": "global_rope_theta"}     keys_to...

[View in documentation](configuration_modernbert.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...282):             End of stream token id.         bos_token_id (`int`, *optional*, defaults to 50281):          ...

[View in documentation](configuration_modernbert.py_docs.md)

### `classifier_activation`

Occurrences: 4

Context: ...   Whether to use bias in the classifier.         classifier_activation (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_modernbert.py_docs.md)

### `classifier_bias`

Occurrences: 4

Context: ...    The dropout ratio for the classifier.         classifier_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_modernbert.py_docs.md)

### `classifier_dropout`

Occurrences: 4

Context: ...t attend to all tokens on long sequences.         classifier_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_modernbert.py_docs.md)

### `classifier_pooling`

Occurrences: 7

Context: ...hether to use bias in the decoder layers.         classifier_pooling (`str`, *optional*, defaults to `"cls"`):        ...

[View in documentation](configuration_modernbert.py_docs.md)

### `cls_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         cls_token_id (`int`, *optional*, defaults to 50281):          ...

[View in documentation](configuration_modernbert.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...e.  from typing import Literal, Optional  from ...configuration_utils import PreTrainedConfig, layer_type_validation fr...

[View in documentation](configuration_modernbert.py_docs.md)

### `decoder_bias`

Occurrences: 4

Context: ...    The dropout ratio for the MLP layers.         decoder_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_modernbert.py_docs.md)

### `deterministic_flash_attn`

Occurrences: 4

Context: ...e activation function for the classifier.         deterministic_flash_attn (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_modernbert.py_docs.md)

### `embedding_dropout`

Occurrences: 4

Context: ...     The window size for local attention.         embedding_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_modernbert.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ... to 50283):             Padding token id.         eos_token_id (`int`, *optional*, defaults to 50282):          ...

[View in documentation](configuration_modernbert.py_docs.md)

### `full_attention`

Occurrences: 2

Context: ...f bool(i % self.global_attn_every_n_layers) else "full_attention"                 for i in range(self.num_hidden_l...

[View in documentation](configuration_modernbert.py_docs.md)

### `global_attn_every_n_layers`

Occurrences: 3

Context: ... still present in configs on the Hub         self.global_attn_every_n_layers = kwargs.get("global_attn_every_n_layers", 3)    ...

[View in documentation](configuration_modernbert.py_docs.md)

### `global_rope_theta`

Occurrences: 2

Context: ... "modernbert"     attribute_map = {"rope_theta": "global_rope_theta"}     keys_to_ignore_at_inference = ["past_key_va...

[View in documentation](configuration_modernbert.py_docs.md)

### `hidden_activation`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         hidden_activation (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_modernbert.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...` passed when calling [`ModernBertModel`]         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_modernbert.py_docs.md)

### `initializer_cutoff_factor`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         initializer_cutoff_factor (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](configuration_modernbert.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_modernbert.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`ModernBertModel`]         ...

[View in documentation](configuration_modernbert.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 1152):           ...

[View in documentation](configuration_modernbert.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...ute_map = {"rope_theta": "global_rope_theta"}     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_modernbert.py_docs.md)

### `layer_type_validation`

Occurrences: 2

Context: ...m ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_modernbert.py_docs.md)

### `layer_types`

Occurrences: 7

Context: ...ut ratio for the attention probabilities.         layer_types (`list`, *optional*):             Attention patte...

[View in documentation](configuration_modernbert.py_docs.md)

### `local_attention`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         local_attention (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_modernbert.py_docs.md)

### `local_rope_theta`

Occurrences: 1

Context: ....0)         rope_local_base_freq = getattr(self, "local_rope_theta", 10000.0)         standardize_rope_params(      ...

[View in documentation](configuration_modernbert.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...to `"gelu"`             if not specified.         max_position_embeddings (`int`, *optional*, defaults to 8192):           ...

[View in documentation](configuration_modernbert.py_docs.md)

### `mlp_bias`

Occurrences: 4

Context: ...    The dropout ratio for the embeddings.         mlp_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_modernbert.py_docs.md)

### `mlp_dropout`

Occurrences: 4

Context: ...   Whether to use bias in the MLP layers.         mlp_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_modernbert.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "modernbert"     attribute_map = {"rope_theta":...

[View in documentation](configuration_modernbert.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...t PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_modernbert.py_docs.md)

### `modular_modernbert`

Occurrences: 2

Context: ...generated from src/transformers/models/modernbert/modular_modernbert.py. #               Do NOT edit this file manuall...

[View in documentation](configuration_modernbert.py_docs.md)

### `norm_bias`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         norm_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_modernbert.py_docs.md)

### `norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_modernbert.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_modernbert.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 22):             ...

[View in documentation](configuration_modernbert.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ... to use bias in the normalization layers.         pad_token_id (`int`, *optional*, defaults to 50283):          ...

[View in documentation](configuration_modernbert.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ..._rope_theta"}     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_...

[View in documentation](configuration_modernbert.py_docs.md)

### `reference_compile`

Occurrences: 5

Context: ...ndex to ignore for the sparse prediction.         reference_compile (`bool`, *optional*):             Whether to comp...

[View in documentation](configuration_modernbert.py_docs.md)

### `repad_logits_with_grad`

Occurrences: 4

Context: ...             be faster in some scenarios.         repad_logits_with_grad (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_modernbert.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params   class ModernBertConfig...

[View in documentation](configuration_modernbert.py_docs.md)

### `rope_local_base_freq`

Occurrences: 2

Context: ...ttr(self, "global_rope_theta", 160_000.0)         rope_local_base_freq = getattr(self, "local_rope_theta", 10000.0)     ...

[View in documentation](configuration_modernbert.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...        Attention pattern for each layer.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_modernbert.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...ad = repad_logits_with_grad         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_modernbert.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_modernbert.py_docs.md)

### `sep_token_id`

Occurrences: 4

Context: ...81):             Classification token id.         sep_token_id (`int`, *optional*, defaults to 50282):          ...

[View in documentation](configuration_modernbert.py_docs.md)

### `sliding_attention`

Occurrences: 2

Context: ...            self.layer_types = [                 "sliding_attention" if bool(i % self.global_attn_every_n_layers) els...

[View in documentation](configuration_modernbert.py_docs.md)

### `sparse_pred_ignore_index`

Occurrences: 4

Context: ...stead of returning the full dense logits.         sparse_pred_ignore_index (`int`, *optional*, defaults to -100):           ...

[View in documentation](configuration_modernbert.py_docs.md)

### `sparse_prediction`

Occurrences: 4

Context: ...nce will be faster but not deterministic.         sparse_prediction (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_modernbert.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params   class ModernBertConfig(PreTrainedConfig):     r...

[View in documentation](configuration_modernbert.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...  )         rope_config_validation(self)      def to_dict(self):         output = super().to_dict()        ...

[View in documentation](configuration_modernbert.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...   This file was automatically generated from src/transformers/models/modernbert/modular_modernbert.py. #       ...

[View in documentation](configuration_modernbert.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         ini...

[View in documentation](configuration_modernbert.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Literal, Optional  from ...configuration_u...

[View in documentation](configuration_modernbert.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 50368):          ...

[View in documentation](configuration_modernbert.py_docs.md)

