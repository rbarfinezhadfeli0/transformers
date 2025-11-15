# Keywords: configuration_hgnet_v2.py

**File**: `src/transformers/models/hgnet_v2/configuration_hgnet_v2.py`
**Keywords extracted**: 34

---

## Keyword Index

### `BackboneConfigMixin`

Occurrences: 2

Context: ...TrainedConfig from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   # T...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `HGNetV2Config`

Occurrences: 2

Context: ...import for configuration like resnet_resnet class HGNetV2Config(BackboneConfigMixin, PreTrainedConfig):     """  ...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Baidu Inc and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...the License.   from ...configuration_utils import PreTrainedConfig from ...utils.backbone_utils import BackboneConfi...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...tage_numb_of_layers)         ):             raise ValueError("All stage configuration lists must have the same...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...es.     """      model_type = "hgnet_v2"      def __init__(         self,         num_channels=3,         em...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...ation_utils import PreTrainedConfig from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_fe...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ns and # limitations under the License.   from ...configuration_utils import PreTrainedConfig from ...utils.backbone_ut...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `dfine_x_coco`

Occurrences: 2

Context: ...tion to that of D-FINE-X-COCO B4 "[ustc-community/dfine_x_coco"](https://huggingface.co/ustc-community/dfine_x_c...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `embedding_size`

Occurrences: 4

Context: ...            The number of input channels.         embedding_size (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...ck. If string, `"gelu"`, `"relu"`, `"selu"` and `"gelu_new"`             are supported.         out_features...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `get_aligned_output_features_output_indices`

Occurrences: 2

Context: ....utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   # TODO: Modular conversion for resnet must be f...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...mensionality (hidden size) at each stage.         hidden_act (`str`, *optional*, defaults to `"relu"`):       ...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `hidden_sizes`

Occurrences: 4

Context: ... Depth (number of layers) for each stage.         hidden_sizes (`list[int]`, *optional*, defaults to `[256, 512,...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...bias parameters after certain operations.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...or initializing all weight matrices.     """      model_type = "hgnet_v2"      def __init__(         self,    ...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...Config`] for more information.      Args:         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `out_features`

Occurrences: 6

Context: ...d `"gelu_new"`             are supported.         out_features (`list[str]`, *optional*):             If used as...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `out_indices`

Occurrences: 6

Context: ... on how many stages the model has). If unset and `out_indices` is set, will default to the             correspo...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `resnet_resnet`

Occurrences: 1

Context: ... provides incorrect import for configuration like resnet_resnet class HGNetV2Config(BackboneConfigMixin, PreTrain...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `stage_downsample`

Occurrences: 5

Context: ...g how many convolutional blocks to stack.         stage_downsample (`list[bool]`, *optional*, defaults to `[False, T...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `stage_in_channels`

Occurrences: 5

Context: ...Third number (48) is output stem channels         stage_in_channels (`list[int]`, *optional*, defaults to `[48, 128, ...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `stage_kernel_size`

Occurrences: 5

Context: ...al blocks that may have fewer parameters.         stage_kernel_size (`list[int]`, *optional*, defaults to `[3, 3, 5, ...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `stage_light_block`

Occurrences: 5

Context: ...ions of the feature maps will be reduced.         stage_light_block (`list[bool]`, *optional*, defaults to `[False, F...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `stage_mid_channels`

Occurrences: 5

Context: ...annels the input to each stage will have.         stage_mid_channels (`list[int]`, *optional*, defaults to `[48, 96, 1...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `stage_names`

Occurrences: 5

Context: ... in the             same order as defined in the `stage_names` attribute.         out_indices (`list[int]`, *op...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `stage_num_blocks`

Occurrences: 5

Context: ...nnels the output of each stage will have.         stage_num_blocks (`list[int]`, *optional*, defaults to `[1, 1, 3, ...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `stage_numb_of_layers`

Occurrences: 5

Context: ...r the convolutional layers in each stage.         stage_numb_of_layers (`list[int]`, *optional*, defaults to `[6, 6, 6, ...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `stage_out_channels`

Occurrences: 5

Context: ...in the intermediate layers of each stage.         stage_out_channels (`list[int]`, *optional*, defaults to `[128, 512,...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `stem_channels`

Occurrences: 4

Context: ...s defined in the `stage_names` attribute.         stem_channels (`list[int]`, *optional*, defaults to `[3, 32, 48...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.     """    ...

[View in documentation](configuration_hgnet_v2.py_docs.md)

### `use_learnable_affine_block`

Occurrences: 4

Context: ...rs to be used in each block of the stage.         use_learnable_affine_block (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_hgnet_v2.py_docs.md)

