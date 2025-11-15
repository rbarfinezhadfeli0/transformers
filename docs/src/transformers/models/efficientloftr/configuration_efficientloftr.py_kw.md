# Keywords: configuration_efficientloftr.py

**File**: `src/transformers/models/efficientloftr/configuration_efficientloftr.py`
**Keywords extracted**: 56

---

## Keyword Index

### `EfficientLoFTRConfig`

Occurrences: 4

Context: ...onfig_validation, standardize_rope_params   class EfficientLoFTRConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `LocalFeatureTransformer`

Occurrences: 1

Context: ...4):             Number of attention layers in the LocalFeatureTransformer         num_attention_heads (`int`, *optional*, d...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...limitations under the License. from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import rope_config_va...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `RopeParameters`

Occurrences: 1

Context: ... is used to compensate.         rope_parameters (`RopeParameters`, *optional*):             Dictionary containing ...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ..._size != self.out_features[-1]:             raise ValueError(                 f"hidden_size should be equal to...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...  """      model_type = "efficientloftr"      def __init__(         self,         stage_num_blocks: Optional...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...        The dimension of the descriptors.         activation_function (`str`, *optional*, defaults to `"relu"`):       ...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...   The number of heads in the GNN layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `batch_norm_eps`

Occurrences: 4

Context: ...l size used for the fine feature matching         batch_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `coarse_matching_border_removal`

Occurrences: 4

Context: ... to apply to the coarse similarity matrix         coarse_matching_border_removal (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `coarse_matching_skip_softmax`

Occurrences: 4

Context: ...function used in the attention mlp layer.         coarse_matching_skip_softmax (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `coarse_matching_temperature`

Occurrences: 4

Context: ...r the minimum score required for a match.         coarse_matching_temperature (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `coarse_matching_threshold`

Occurrences: 4

Context: ...ftmax or not at the coarse matching step.         coarse_matching_threshold (`float`, *optional*, defaults to 0.2):          ...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...the License. from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `fine_fusion_dims`

Occurrences: 1

Context: ...ine matching level of EfficientLoFTR         self.fine_fusion_dims = list(reversed(self.out_features))[:-1]         ...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `fine_kernel_size`

Occurrences: 4

Context: ...e border to remove during coarse matching         fine_kernel_size (`int`, *optional*, defaults to 8):             K...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `fine_matching_regress_temperature`

Occurrences: 4

Context: ...he first and second fine matching stages.         fine_matching_regress_temperature (`float`, *optional*, defaults to 10.0):         ...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `fine_matching_slice_dim`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         fine_matching_slice_dim (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ...            The stride used in each stage         hidden_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...re to apply to the fine similarity matrix         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...self.attention_bias = attention_bias         self.intermediate_size = self.hidden_size * 2         self.mlp_activatio...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `kv_aggregation_kernel_size`

Occurrences: 4

Context: ...ion of query states in the fusion network         kv_aggregation_kernel_size (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `kv_aggregation_stride`

Occurrences: 4

Context: ...ion of query states in the fusion network         kv_aggregation_stride (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `leaky_relu`

Occurrences: 2

Context: ...vation_function (`str`, *optional*, defaults to `"leaky_relu"`):             Activation function used in the a...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...ase you want to use RoPE             with longer `max_position_embeddings`.         fine_matching_slice_dim (`int`, *option...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `mlp_activation_function`

Occurrences: 4

Context: ...utput projection layers during attention.         mlp_activation_function (`str`, *optional*, defaults to `"leaky_relu"`): ...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...iguration = model.config         ```     """      model_type = "efficientloftr"      def __init__(         sel...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import rope_config_validation, standardize_rope_p...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...ion layers in the LocalFeatureTransformer         num_attention_heads (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `num_attention_layers`

Occurrences: 4

Context: ...ey and value states in the fusion network         num_attention_layers (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `num_blocks`

Occurrences: 4

Context: ...ge_block_stride = [             [stride] + [1] * (num_blocks - 1) for stride, num_blocks in zip(self.stage_str...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...= fine_matching_regress_temperature          self.num_key_value_heads = num_attention_heads         self.partial_rotary...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `out_features`

Occurrences: 12

Context: ...      The number of blocks in each stages         out_features (`List`, *optional*, defaults to [64, 64, 128, 25...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `partial_rotary_factor`

Occurrences: 4

Context: ...n used by the batch normalization layers.         partial_rotary_factor (`float`, *optional*, defaults to 4.0):          ...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `q_aggregation_kernel_size`

Occurrences: 4

Context: ... activation function used in the backbone         q_aggregation_kernel_size (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `q_aggregation_stride`

Occurrences: 4

Context: ...ey and value states in the fusion network         q_aggregation_stride (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...eTrainedConfig from ...modeling_rope_utils import rope_config_validation, standardize_rope_params   class EfficientLoFTRCo...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...ze, so this factor is used to compensate.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...r_range = initializer_range         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `stage_block_in_channels`

Occurrences: 1

Context: ...ate(self.stage_num_blocks)         ]         self.stage_block_in_channels = [             [self.stage_in_channels[stage_idx...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `stage_block_out_channels`

Occurrences: 2

Context: ...de, self.stage_num_blocks)         ]         self.stage_block_out_channels = [             [self.out_features[stage_idx]] * ...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `stage_block_stride`

Occurrences: 1

Context: ...-1]          # Block level of RepVGG         self.stage_block_stride = [             [stride] + [1] * (num_blocks - 1)...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `stage_idx`

Occurrences: 5

Context: ...k_out_channels = [             [self.out_features[stage_idx]] * num_blocks for stage_idx, num_blocks in enume...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `stage_in_channels`

Occurrences: 2

Context: ... is not None else [64, 64, 128, 256]         self.stage_in_channels = [1] + self.out_features[:-1]          # Block l...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `stage_num_blocks`

Occurrences: 8

Context: ...Config`] for more information.      Args:         stage_num_blocks (`List`, *optional*, defaults to [1, 2, 4, 14]): ...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `stage_stride`

Occurrences: 6

Context: ...     The number of channels in each stage         stage_stride (`List`, *optional*, defaults to [2, 1, 2, 2]):  ...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...odeling_rope_utils import rope_config_validation, standardize_rope_params   class EfficientLoFTRConfig(PreTrainedConfig):  ...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...     Examples:         ```python         >>> from transformers import EfficientLoFTRConfig, EfficientLoFTRForKey...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.      Exampl...

[View in documentation](configuration_efficientloftr.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_efficientloftr.py_docs.md)

