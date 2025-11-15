# Keywords: modeling_rt_detr_resnet.py

**File**: `src/transformers/models/rt_detr/modeling_rt_detr_resnet.py`
**Keywords extracted**: 96

---

## Keyword Index

### `ACT2FN`

Occurrences: 4

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_outputs import BackboneOutput, B...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `BackboneMixin`

Occurrences: 2

Context: ...ring, logging from ...utils.backbone_utils import BackboneMixin from .configuration_rt_detr_resnet import RTDetrR...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `BackboneOutput`

Occurrences: 3

Context: ...ons import ACT2FN from ...modeling_outputs import BackboneOutput, BaseModelOutputWithNoAttention from ...modeling_...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `BaseModelOutputWithNoAttention`

Occurrences: 3

Context: ...N from ...modeling_outputs import BackboneOutput, BaseModelOutputWithNoAttention from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `GroupNorm`

Occurrences: 1

Context: ...      elif isinstance(module, (nn.BatchNorm2d, nn.GroupNorm)):             init.constant_(module.weight, 1)  ...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 Microsoft Research, Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `Linear`

Occurrences: 2

Context: ...pied from the `reset_parameters` method of `class Linear(Module)` in `torch`.         elif isinstance(modu...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...      super().__init__()         self.stages = nn.ModuleList([])         # based on `downsample_in_first_stage...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `Optional`

Occurrences: 3

Context: ... for details. """  import math from typing import Optional  import torch from torch import Tensor, nn  from ...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...tputWithNoAttention from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...missions and # limitations under the License. """ PyTorch RTDetr specific ResNet model. The main difference...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `RTDetrResNetBackbone`

Occurrences: 4

Context: ...used with frameworks like RTDETR.     """ ) class RTDetrResNetBackbone(RTDetrResNetPreTrainedModel, BackboneMixin):     ...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `RTDetrResNetBasicLayer`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class RTDetrResNetBasicLayer(nn.Module):     """     A classic ResNet's residu...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `RTDetrResNetBottleNeckLayer`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class RTDetrResNetBottleNeckLayer(nn.Module):     """     A classic RTDetrResNet's ...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `RTDetrResNetConfig`

Occurrences: 9

Context: ...neMixin from .configuration_rt_detr_resnet import RTDetrResNetConfig   logger = logging.get_logger(__name__)   # Copie...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `RTDetrResNetConvLayer`

Occurrences: 11

Context: ....models.resnet.modeling_resnet.ResNetConvLayer -> RTDetrResNetConvLayer class RTDetrResNetConvLayer(nn.Module):     def _...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `RTDetrResNetEmbeddings`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class RTDetrResNetEmbeddings(nn.Module):     """     ResNet Embeddings (stem) ...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `RTDetrResNetEncoder`

Occurrences: 2

Context: ...net.ResNetEncoder with ResNet->RTDetrResNet class RTDetrResNetEncoder(nn.Module):     def __init__(self, config: RTDetr...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `RTDetrResNetPreTrainedModel`

Occurrences: 3

Context: ...etPreTrainedModel with ResNet->RTDetrResNet class RTDetrResNetPreTrainedModel(PreTrainedModel):     config: RTDetrResNetConfig ...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `RTDetrResNetShortCut`

Occurrences: 6

Context: ...snet.ResNetShortCut -> RTDetrResNetChortCut class RTDetrResNetShortCut(nn.Module):     """     ResNet shortcut, used to ...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `RTDetrResNetStage`

Occurrences: 3

Context: ...hidden_state)         return hidden_state   class RTDetrResNetStage(nn.Module):     """     A RTDetrResNet stage comp...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `ResNet`

Occurrences: 8

Context: ...ns under the License. """ PyTorch RTDetr specific ResNet model. The main difference between hugginface Res...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `ResNetConvLayer`

Occurrences: 1

Context: ...d from transformers.models.resnet.modeling_resnet.ResNetConvLayer -> RTDetrResNetConvLayer class RTDetrResNetConvLa...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `ResNetEncoder`

Occurrences: 1

Context: ...d from transformers.models.resnet.modeling_resnet.ResNetEncoder with ResNet->RTDetrResNet class RTDetrResNetEncod...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `ResNetPreTrainedModel`

Occurrences: 1

Context: ...d from transformers.models.resnet.modeling_resnet.ResNetPreTrainedModel with ResNet->RTDetrResNet class RTDetrResNetPreTr...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `ResNetShortCut`

Occurrences: 1

Context: ...d from transformers.models.resnet.modeling_resnet.ResNetShortCut -> RTDetrResNetChortCut class RTDetrResNetShortCu...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `Tensor`

Occurrences: 11

Context: ...g import Optional  import torch from torch import Tensor, nn  from ... import initialization as init from ...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ..._channels != self.num_channels:             raise ValueError(                 "Make sure that the channel dime...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `__init__`

Occurrences: 16

Context: ...r class RTDetrResNetConvLayer(nn.Module):     def __init__(         self, in_channels: int, out_channels: in...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...etrResNetShortCut"]      @torch.no_grad()     def _init_weights(self, module):         if isinstance(module, nn.C...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `auto_docstring`

Occurrences: 4

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from ...utils.backbone_utils import Back...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...tils import auto_docstring, logging from ...utils.backbone_utils import BackboneMixin from .configuration_rt_detr_...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...TrainedModel):     config: RTDetrResNetConfig     base_model_prefix = "resnet"     main_input_name = "pixel_values"  ...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `ceil_mode`

Occurrences: 2

Context: ...tial(                     *[nn.AvgPool2d(2, 2, 0, ceil_mode=True), RTDetrResNetShortCut(in_channels, out_chan...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `configuration_rt_detr_resnet`

Occurrences: 1

Context: .....utils.backbone_utils import BackboneMixin from .configuration_rt_detr_resnet import RTDetrResNetConfig   logger = logging.get_...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ....constant_(module.bias, 0)   @auto_docstring(     custom_intro="""     ResNet backbone, to be used with framewor...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `deprecate_kwarg`

Occurrences: 5

Context: ...rt torch         from ...utils.deprecation import deprecate_kwarg         from ...utils.deprecation import deprecat...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `downsample_in_bottleneck`

Occurrences: 3

Context: ...s the reduced features to `out_channels`. If     `downsample_in_bottleneck` is true, downsample will be in the first layer i...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `downsample_in_first_stage`

Occurrences: 2

Context: ...lf.stages = nn.ModuleList([])         # based on `downsample_in_first_stage` the first layer of the first stage may or may no...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...lf.config.output_hidden_states         )          embedding_output = self.embedder(pixel_values)          outputs = ...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `embedding_size`

Occurrences: 7

Context: ...  config.num_channels,                     config.embedding_size // 2,                     kernel_size=3,         ...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `fan_in`

Occurrences: 3

Context: ...      if module.bias is not None:                 fan_in, _ = torch.nn.init._calculate_fan_in_and_fan_out(...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `fan_out`

Occurrences: 1

Context: ...        init.kaiming_normal_(module.weight, mode="fan_out", nonlinearity="relu")         # copied from the ...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `feature_maps`

Occurrences: 8

Context: ... model(pixel_values)                          >>> feature_maps = outputs.feature_maps                         >>...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `first_layer`

Occurrences: 3

Context: ...if config.layer_type == "bottleneck":             first_layer = layer(                 config,                 ...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `forward`

Occurrences: 8

Context: ...ctivation is not None else nn.Identity()      def forward(self, input: Tensor) -> Tensor:         hidden_st...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...snet import RTDetrResNetConfig   logger = logging.get_logger(__name__)   # Copied from transformers.models.res...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...(RTDetrResNetPreTrainedModel, BackboneMixin):     has_attentions = False      def __init__(self, config):         ...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...  stride=2,                     activation=config.hidden_act,                 ),                 RTDetrResNetC...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `hidden_sizes`

Occurrences: 4

Context: ...    config.embedding_size,                 config.hidden_sizes[0],                 stride=2 if config.downsample...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `hidden_state`

Occurrences: 37

Context: ...f forward(self, input: Tensor) -> Tensor:         hidden_state = self.convolution(input)         hidden_state = ...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `hidden_states`

Occurrences: 14

Context: ...     ) -> BaseModelOutputWithNoAttention:         hidden_states = () if output_hidden_states else None          f...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `in_channels`

Occurrences: 19

Context: ...Layer(nn.Module):     def __init__(         self, in_channels: int, out_channels: int, kernel_size: int = 3, st...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `in_out_channels`

Occurrences: 2

Context: ...config.depths[0],             )         )         in_out_channels = zip(config.hidden_sizes, config.hidden_sizes[1:...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...rch from torch import Tensor, nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ..."resnet"     main_input_name = "pixel_values"     input_modalities = "image"     _no_split_modules = ["RTDetrResNetC...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...f isinstance(module, nn.Conv2d):             init.kaiming_normal_(module.weight, mode="fan_out", nonlinearity="relu...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `kaiming_uniform_`

Occurrences: 1

Context: ...f isinstance(module, nn.Linear):             init.kaiming_uniform_(module.weight, a=math.sqrt(5))             if mod...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `kernel_size`

Occurrences: 11

Context: ...       self, in_channels: int, out_channels: int, kernel_size: int = 3, stride: int = 1, activation: str = "rel...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...eturn BaseModelOutputWithNoAttention(             last_hidden_state=hidden_state,             hidden_states=hidden_st...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `layer_type`

Occurrences: 2

Context: ...    layer = RTDetrResNetBottleNeckLayer if config.layer_type == "bottleneck" else RTDetrResNetBasicLayer      ...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...ResNetConfig     base_model_prefix = "resnet"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `math`

Occurrences: 3

Context: ...backbone/presnet.py#L126 for details. """  import math from typing import Optional  import torch from to...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_outputs import BackboneOutput, BaseModelOutputWithNoAtten...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `modeling_resnet`

Occurrences: 4

Context: ...ame__)   # Copied from transformers.models.resnet.modeling_resnet.ResNetConvLayer -> RTDetrResNetConvLayer class RT...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...oneOutput, BaseModelOutputWithNoAttention from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...etConvLayer", "RTDetrResNetShortCut"]      @torch.no_grad()     def _init_weights(self, module):         if...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...RTDetrResNetConvLayer(                     config.num_channels,                     config.embedding_size // 2, ...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `num_features`

Occurrences: 1

Context: ...     super()._init_backbone(config)          self.num_features = [config.embedding_size] + config.hidden_sizes  ...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `out_channels`

Occurrences: 27

Context: ...    def __init__(         self, in_channels: int, out_channels: int, kernel_size: int = 3, stride: int = 1, acti...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...e(self.stage_names):             if stage in self.out_features:                 feature_maps += (hidden_states[i...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `output_hidden_states`

Occurrences: 12

Context: ... def forward(         self, hidden_state: Tensor, output_hidden_states: bool = False, return_dict: bool = True     ) -> ...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `pixel_values`

Occurrences: 8

Context: ...nels = config.num_channels      def forward(self, pixel_values: Tensor) -> Tensor:         num_channels = pixel_...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `reduces_channels`

Occurrences: 5

Context: ...n_channels != out_channels or stride != 1         reduces_channels = out_channels // reduction         if stride == ...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `reset_parameters`

Occurrences: 1

Context: ..., nonlinearity="relu")         # copied from the `reset_parameters` method of `class Linear(Module)` in `torch`.    ...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `return_dict`

Occurrences: 8

Context: ...tate: Tensor, output_hidden_states: bool = False, return_dict: bool = True     ) -> BaseModelOutputWithNoAttent...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `rtdetr_pytorch`

Occurrences: 2

Context: ...ETR/blob/5b628eaa0a2fc25bdafec7e6148d5296b144af85/rtdetr_pytorch/src/nn/backbone/presnet.py#L126 for details. """ ...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `should_apply_shortcut`

Occurrences: 7

Context: ...t_channels: int,         stride: int = 1,         should_apply_shortcut: bool = False,     ):         super().__init__() ...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `stage_module`

Occurrences: 2

Context: ...() if output_hidden_states else None          for stage_module in self.stages:             if output_hidden_stat...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `stage_names`

Occurrences: 1

Context: ...aps = ()         for idx, stage in enumerate(self.stage_names):             if stage in self.out_features:     ...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `torch`

Occurrences: 8

Context: ...  import math from typing import Optional  import torch from torch import Tensor, nn  from ... import ini...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.resnet.modeling_resnet.ResNetConvLayer -> ...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `transformers.models.resnet.modeling_resnet.ResNetConvLayer`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.resnet.modeling_resnet.ResNetConvLayer -> RTDetrResNetConvLayer class RTDetrResNetConvLa...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `transformers.models.resnet.modeling_resnet.ResNetEncoder`

Occurrences: 1

Context: ...tate)         return hidden_state   # Copied from transformers.models.resnet.modeling_resnet.ResNetEncoder with ResNet->RTDetrResNet class RTDetrResNetEncod...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `transformers.models.resnet.modeling_resnet.ResNetPreTrainedModel`

Occurrences: 1

Context: ...states,         )   @auto_docstring # Copied from transformers.models.resnet.modeling_resnet.ResNetPreTrainedModel with ResNet->RTDetrResNet class RTDetrResNetPreTr...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `transformers.models.resnet.modeling_resnet.ResNetShortCut`

Occurrences: 1

Context: ...bedding)         return embedding   # Copied from transformers.models.resnet.modeling_resnet.ResNetShortCut -> RTDetrResNetChortCut class RTDetrResNetShortCu...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `typing`

Occurrences: 1

Context: ...resnet.py#L126 for details. """  import math from typing import Optional  import torch from torch import T...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict         output_hidden_states = (             outp...

[View in documentation](modeling_rt_detr_resnet.py_docs.md)

