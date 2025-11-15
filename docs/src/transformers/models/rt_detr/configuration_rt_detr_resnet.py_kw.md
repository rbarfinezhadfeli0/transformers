# Keywords: configuration_rt_detr_resnet.py

**File**: `src/transformers/models/rt_detr/configuration_rt_detr_resnet.py`
**Keywords extracted**: 31

---

## Keyword Index

### `BackboneConfigMixin`

Occurrences: 2

Context: ...mport logging from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   log...

[View in documentation](configuration_rt_detr_resnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_rt_detr_resnet.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ...utils.backbo...

[View in documentation](configuration_rt_detr_resnet.py_docs.md)

### `RTDetrResNetConfig`

Occurrences: 4

Context: ...s   logger = logging.get_logger(__name__)   class RTDetrResNetConfig(BackboneConfigMixin, PreTrainedConfig):     r""" ...

[View in documentation](configuration_rt_detr_resnet.py_docs.md)

### `ResNet`

Occurrences: 4

Context: ...s and # limitations under the License. """RT-DETR ResNet model configuration"""  from ...configuration_uti...

[View in documentation](configuration_rt_detr_resnet.py_docs.md)

### `ResNetBottleNeckLayer`

Occurrences: 1

Context: ...e`):             If `True`, the first conv 1x1 in ResNetBottleNeckLayer will downsample the inputs using a `stride` of 2....

[View in documentation](configuration_rt_detr_resnet.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...r_type not in self.layer_types:             raise ValueError(f"layer_type={layer_type} is not one of {','.join...

[View in documentation](configuration_rt_detr_resnet.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   layer_types = ["basic", "bottleneck"]      def __init__(         self,         num_channels=3,         em...

[View in documentation](configuration_rt_detr_resnet.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...Config from ...utils import logging from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_fe...

[View in documentation](configuration_rt_detr_resnet.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ..."""RT-DETR ResNet model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_rt_detr_resnet.py_docs.md)

### `downsample_in_bottleneck`

Occurrences: 4

Context: ...nsample the inputs using a `stride` of 2.         downsample_in_bottleneck (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_rt_detr_resnet.py_docs.md)

### `downsample_in_first_stage`

Occurrences: 4

Context: ...d `"gelu_new"`             are supported.         downsample_in_first_stage (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_rt_detr_resnet.py_docs.md)

### `embedding_size`

Occurrences: 4

Context: ...            The number of input channels.         embedding_size (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_rt_detr_resnet.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...ck. If string, `"gelu"`, `"relu"`, `"selu"` and `"gelu_new"`             are supported.         downsample_i...

[View in documentation](configuration_rt_detr_resnet.py_docs.md)

### `get_aligned_output_features_output_indices`

Occurrences: 2

Context: ....utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   logger = logging.get_logger(__name__)   class R...

[View in documentation](configuration_rt_detr_resnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...output_features_output_indices   logger = logging.get_logger(__name__)   class RTDetrResNetConfig(BackboneConf...

[View in documentation](configuration_rt_detr_resnet.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ... larger models like resnet-50 and above).         hidden_act (`str`, *optional*, defaults to `"relu"`):       ...

[View in documentation](configuration_rt_detr_resnet.py_docs.md)

### `hidden_sizes`

Occurrences: 4

Context: ...ty (hidden size) for the embedding layer.         hidden_sizes (`list[int]`, *optional*, defaults to `[256, 512,...

[View in documentation](configuration_rt_detr_resnet.py_docs.md)

### `layer_type`

Occurrences: 7

Context: ... Depth (number of layers) for each stage.         layer_type (`str`, *optional*, defaults to `"bottleneck"`): ...

[View in documentation](configuration_rt_detr_resnet.py_docs.md)

### `layer_types`

Occurrences: 3

Context: ...``     """      model_type = "rt_detr_resnet"     layer_types = ["basic", "bottleneck"]      def __init__(     ...

[View in documentation](configuration_rt_detr_resnet.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ...utils.backbone_utils import BackboneConfi...

[View in documentation](configuration_rt_detr_resnet.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...configuration = model.config     ```     """      model_type = "rt_detr_resnet"     layer_types = ["basic", "b...

[View in documentation](configuration_rt_detr_resnet.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...Config`] for more information.      Args:         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_rt_detr_resnet.py_docs.md)

### `out_features`

Occurrences: 6

Context: ...nsample the inputs using a `stride` of 2.         out_features (`list[str]`, *optional*):             If used as...

[View in documentation](configuration_rt_detr_resnet.py_docs.md)

### `out_indices`

Occurrences: 6

Context: ... on how many stages the model has). If unset and `out_indices` is set, will default to the             correspo...

[View in documentation](configuration_rt_detr_resnet.py_docs.md)

### `rt_detr_resnet`

Occurrences: 1

Context: ...= model.config     ```     """      model_type = "rt_detr_resnet"     layer_types = ["basic", "bottleneck"]      d...

[View in documentation](configuration_rt_detr_resnet.py_docs.md)

### `stage_names`

Occurrences: 5

Context: ... in the             same order as defined in the `stage_names` attribute.         out_indices (`list[int]`, *op...

[View in documentation](configuration_rt_detr_resnet.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...tribute.      Example:     ```python     >>> from transformers import RTDetrResNetConfig, RTDetrResnetBackbone  ...

[View in documentation](configuration_rt_detr_resnet.py_docs.md)

