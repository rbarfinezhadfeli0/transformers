# Keywords: modeling_resnet.py

**File**: `src/transformers/models/resnet/modeling_resnet.py`
**Keywords extracted**: 103

---

## Keyword Index

### `ACT2FN`

Occurrences: 4

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_outputs import (     BackboneOut...

[View in documentation](modeling_resnet.py_docs.md)

### `AutoBackbone`

Occurrences: 2

Context: ... >>> from transformers import AutoImageProcessor, AutoBackbone         >>> import torch         >>> from PIL imp...

[View in documentation](modeling_resnet.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoImageProcessor, AutoBackbone         >>> import torch         >>...

[View in documentation](modeling_resnet.py_docs.md)

### `BackboneMixin`

Occurrences: 2

Context: ...ring, logging from ...utils.backbone_utils import BackboneMixin from .configuration_resnet import ResNetConfig   ...

[View in documentation](modeling_resnet.py_docs.md)

### `BackboneOutput`

Occurrences: 3

Context: ...port ACT2FN from ...modeling_outputs import (     BackboneOutput,     BaseModelOutputWithNoAttention,     BaseMode...

[View in documentation](modeling_resnet.py_docs.md)

### `BaseModelOutputWithNoAttention`

Occurrences: 3

Context: ...modeling_outputs import (     BackboneOutput,     BaseModelOutputWithNoAttention,     BaseModelOutputWithPoolingAndNoAttention,   ...

[View in documentation](modeling_resnet.py_docs.md)

### `BaseModelOutputWithPoolingAndNoAttention`

Occurrences: 3

Context: ...neOutput,     BaseModelOutputWithNoAttention,     BaseModelOutputWithPoolingAndNoAttention,     ImageClassifierOutputWithNoAttention, ) from...

[View in documentation](modeling_resnet.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...       self,         pixel_values: Optional[torch.FloatTensor] = None,         labels: Optional[torch.LongTenso...

[View in documentation](modeling_resnet.py_docs.md)

### `GroupNorm`

Occurrences: 1

Context: ...      elif isinstance(module, (nn.BatchNorm2d, nn.GroupNorm)):             init.constant_(module.weight, 1)  ...

[View in documentation](modeling_resnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 Microsoft Research, Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_resnet.py_docs.md)

### `Image`

Occurrences: 2

Context: ...     >>> import torch         >>> from PIL import Image         >>> import requests          >>> url = "h...

[View in documentation](modeling_resnet.py_docs.md)

### `ImageClassifierOutputWithNoAttention`

Occurrences: 3

Context: ...    BaseModelOutputWithPoolingAndNoAttention,     ImageClassifierOutputWithNoAttention, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_resnet.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...ayer on top of the pooled features), e.g. for     ImageNet.     """ ) class ResNetForImageClassification(Res...

[View in documentation](modeling_resnet.py_docs.md)

### `Linear`

Occurrences: 3

Context: ...pied from the `reset_parameters` method of `class Linear(Module)` in `torch`.         elif isinstance(modu...

[View in documentation](modeling_resnet.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...oatTensor] = None,         labels: Optional[torch.LongTensor] = None,         output_hidden_states: Optional[b...

[View in documentation](modeling_resnet.py_docs.md)

### `MaskFormer`

Occurrences: 1

Context: ...ackbone, to be used with frameworks like DETR and MaskFormer.     """ ) class ResNetBackbone(ResNetPreTrainedM...

[View in documentation](modeling_resnet.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...      super().__init__()         self.stages = nn.ModuleList([])         # based on `downsample_in_first_stage...

[View in documentation](modeling_resnet.py_docs.md)

### `Optional`

Occurrences: 9

Context: ... ResNet model."""  import math from typing import Optional  import torch from torch import Tensor, nn  from ...

[View in documentation](modeling_resnet.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...tWithNoAttention, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_resnet.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch ResNet model."""  import math from typing import ...

[View in documentation](modeling_resnet.py_docs.md)

### `ResNet`

Occurrences: 8

Context: ...s and # limitations under the License. """PyTorch ResNet model."""  import math from typing import Optiona...

[View in documentation](modeling_resnet.py_docs.md)

### `ResNetBackbone`

Occurrences: 2

Context: ...meworks like DETR and MaskFormer.     """ ) class ResNetBackbone(ResNetPreTrainedModel, BackboneMixin):     has_at...

[View in documentation](modeling_resnet.py_docs.md)

### `ResNetBasicLayer`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class ResNetBasicLayer(nn.Module):     """     A classic ResNet's residu...

[View in documentation](modeling_resnet.py_docs.md)

### `ResNetBottleNeckLayer`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class ResNetBottleNeckLayer(nn.Module):     """     A classic ResNet's bottle...

[View in documentation](modeling_resnet.py_docs.md)

### `ResNetConfig`

Occurrences: 5

Context: ...t BackboneMixin from .configuration_resnet import ResNetConfig   logger = logging.get_logger(__name__)   class R...

[View in documentation](modeling_resnet.py_docs.md)

### `ResNetConvLayer`

Occurrences: 8

Context: ...g   logger = logging.get_logger(__name__)   class ResNetConvLayer(nn.Module):     def __init__(         self, in_ch...

[View in documentation](modeling_resnet.py_docs.md)

### `ResNetEmbeddings`

Occurrences: 3

Context: ...hidden_state)         return hidden_state   class ResNetEmbeddings(nn.Module):     """     ResNet Embeddings (stem) ...

[View in documentation](modeling_resnet.py_docs.md)

### `ResNetEncoder`

Occurrences: 3

Context: ...hidden_state)         return hidden_state   class ResNetEncoder(nn.Module):     def __init__(self, config: ResNet...

[View in documentation](modeling_resnet.py_docs.md)

### `ResNetForImageClassification`

Occurrences: 2

Context: ...features), e.g. for     ImageNet.     """ ) class ResNetForImageClassification(ResNetPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_resnet.py_docs.md)

### `ResNetModel`

Occurrences: 3

Context: ...constant_(module.bias, 0)   @auto_docstring class ResNetModel(ResNetPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_resnet.py_docs.md)

### `ResNetPreTrainedModel`

Occurrences: 5

Context: ...=hidden_states,         )   @auto_docstring class ResNetPreTrainedModel(PreTrainedModel):     config: ResNetConfig     ba...

[View in documentation](modeling_resnet.py_docs.md)

### `ResNetShortCut`

Occurrences: 4

Context: ...ooler(embedding)         return embedding   class ResNetShortCut(nn.Module):     """     ResNet shortcut, used to ...

[View in documentation](modeling_resnet.py_docs.md)

### `ResNetStage`

Occurrences: 3

Context: ...hidden_state)         return hidden_state   class ResNetStage(nn.Module):     """     A ResNet stage composed b...

[View in documentation](modeling_resnet.py_docs.md)

### `Tensor`

Occurrences: 12

Context: ...g import Optional  import torch from torch import Tensor, nn  from ... import initialization as init from ...

[View in documentation](modeling_resnet.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ..._channels != self.num_channels:             raise ValueError(                 "Make sure that the channel dime...

[View in documentation](modeling_resnet.py_docs.md)

### `__init__`

Occurrences: 20

Context: ...me__)   class ResNetConvLayer(nn.Module):     def __init__(         self, in_channels: int, out_channels: in...

[View in documentation](modeling_resnet.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ..., "ResNetShortCut"]      @torch.no_grad()     def _init_weights(self, module):         if isinstance(module, nn.C...

[View in documentation](modeling_resnet.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from ...utils.backbone_utils import Back...

[View in documentation](modeling_resnet.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...tils import auto_docstring, logging from ...utils.backbone_utils import BackboneMixin from .configuration_resnet i...

[View in documentation](modeling_resnet.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...el(PreTrainedModel):     config: ResNetConfig     base_model_prefix = "resnet"     main_input_name = "pixel_values"  ...

[View in documentation](modeling_resnet.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ..."""         labels (`torch.LongTensor` of shape `(batch_size,)`, *optional*):             Labels for computing...

[View in documentation](modeling_resnet.py_docs.md)

### `configuration_resnet`

Occurrences: 1

Context: .....utils.backbone_utils import BackboneMixin from .configuration_resnet import ResNetConfig   logger = logging.get_logger...

[View in documentation](modeling_resnet.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...s.hidden_states,         )   @auto_docstring(     custom_intro="""     ResNet Model with an image classification...

[View in documentation](modeling_resnet.py_docs.md)

### `downsample_in_bottleneck`

Occurrences: 6

Context: ...s the reduced features to `out_channels`. If     `downsample_in_bottleneck` is true, downsample will be in the first layer i...

[View in documentation](modeling_resnet.py_docs.md)

### `downsample_in_first_stage`

Occurrences: 2

Context: ...lf.stages = nn.ModuleList([])         # based on `downsample_in_first_stage` the first layer of the first stage may or may no...

[View in documentation](modeling_resnet.py_docs.md)

### `embedding_output`

Occurrences: 4

Context: ...ot None else self.config.use_return_dict          embedding_output = self.embedder(pixel_values)          encoder_ou...

[View in documentation](modeling_resnet.py_docs.md)

### `embedding_size`

Occurrences: 3

Context: ...onvLayer(             config.num_channels, config.embedding_size, kernel_size=7, stride=2, activation=config.hidde...

[View in documentation](modeling_resnet.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ...ing_output = self.embedder(pixel_values)          encoder_outputs = self.encoder(             embedding_output, out...

[View in documentation](modeling_resnet.py_docs.md)

### `fan_in`

Occurrences: 3

Context: ...      if module.bias is not None:                 fan_in, _ = torch.nn.init._calculate_fan_in_and_fan_out(...

[View in documentation](modeling_resnet.py_docs.md)

### `fan_out`

Occurrences: 1

Context: ...        init.kaiming_normal_(module.weight, mode="fan_out", nonlinearity="relu")         # copied from the ...

[View in documentation](modeling_resnet.py_docs.md)

### `feature_maps`

Occurrences: 8

Context: ...        >>> outputs = model(**inputs)         >>> feature_maps = outputs.feature_maps         >>> list(feature_m...

[View in documentation](modeling_resnet.py_docs.md)

### `first_layer`

Occurrences: 3

Context: ...if config.layer_type == "bottleneck":             first_layer = layer(                 in_channels,            ...

[View in documentation](modeling_resnet.py_docs.md)

### `forward`

Occurrences: 10

Context: ...ctivation is not None else nn.Identity()      def forward(self, input: Tensor) -> Tensor:         hidden_st...

[View in documentation](modeling_resnet.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ....raw)          >>> processor = AutoImageProcessor.from_pretrained("microsoft/resnet-50")         >>> model = AutoBa...

[View in documentation](modeling_resnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ion_resnet import ResNetConfig   logger = logging.get_logger(__name__)   class ResNetConvLayer(nn.Module):    ...

[View in documentation](modeling_resnet.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...ckbone(ResNetPreTrainedModel, BackboneMixin):     has_attentions = False      def __init__(self, config):         ...

[View in documentation](modeling_resnet.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ..._size, kernel_size=7, stride=2, activation=config.hidden_act         )         self.pooler = nn.MaxPool2d(kern...

[View in documentation](modeling_resnet.py_docs.md)

### `hidden_sizes`

Occurrences: 5

Context: ...    config.embedding_size,                 config.hidden_sizes[0],                 stride=2 if config.downsample...

[View in documentation](modeling_resnet.py_docs.md)

### `hidden_state`

Occurrences: 37

Context: ...f forward(self, input: Tensor) -> Tensor:         hidden_state = self.convolution(input)         hidden_state = ...

[View in documentation](modeling_resnet.py_docs.md)

### `hidden_states`

Occurrences: 18

Context: ...     ) -> BaseModelOutputWithNoAttention:         hidden_states = () if output_hidden_states else None          f...

[View in documentation](modeling_resnet.py_docs.md)

### `in_channels`

Occurrences: 17

Context: ...Layer(nn.Module):     def __init__(         self, in_channels: int, out_channels: int, kernel_size: int = 3, st...

[View in documentation](modeling_resnet.py_docs.md)

### `in_out_channels`

Occurrences: 2

Context: ...config.depths[0],             )         )         in_out_channels = zip(config.hidden_sizes, config.hidden_sizes[1:...

[View in documentation](modeling_resnet.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...rch from torch import Tensor, nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_resnet.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ..."resnet"     main_input_name = "pixel_values"     input_modalities = "image"     _no_split_modules = ["ResNetConvLay...

[View in documentation](modeling_resnet.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...f isinstance(module, nn.Conv2d):             init.kaiming_normal_(module.weight, mode="fan_out", nonlinearity="relu...

[View in documentation](modeling_resnet.py_docs.md)

### `kaiming_uniform_`

Occurrences: 1

Context: ...f isinstance(module, nn.Linear):             init.kaiming_uniform_(module.weight, a=math.sqrt(5))             if mod...

[View in documentation](modeling_resnet.py_docs.md)

### `kernel_size`

Occurrences: 9

Context: ...       self, in_channels: int, out_channels: int, kernel_size: int = 3, stride: int = 1, activation: str = "rel...

[View in documentation](modeling_resnet.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...eturn BaseModelOutputWithNoAttention(             last_hidden_state=hidden_state,             hidden_states=hidden_st...

[View in documentation](modeling_resnet.py_docs.md)

### `layer_type`

Occurrences: 2

Context: ...          layer = ResNetBottleNeckLayer if config.layer_type == "bottleneck" else ResNetBasicLayer          if...

[View in documentation](modeling_resnet.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modeling_resnet.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...ResNetConfig     base_model_prefix = "resnet"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_resnet.py_docs.md)

### `math`

Occurrences: 3

Context: ... the License. """PyTorch ResNet model."""  import math from typing import Optional  import torch from to...

[View in documentation](modeling_resnet.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_outputs import (     BackboneOutput,     BaseModelOutputW...

[View in documentation](modeling_resnet.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...  ImageClassifierOutputWithNoAttention, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_resnet.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...["ResNetConvLayer", "ResNetShortCut"]      @torch.no_grad()     def _init_weights(self, module):         if...

[View in documentation](modeling_resnet.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf.embedder = ResNetConvLayer(             config.num_channels, config.embedding_size, kernel_size=7, stride=2, ...

[View in documentation](modeling_resnet.py_docs.md)

### `num_features`

Occurrences: 1

Context: ...     super()._init_backbone(config)          self.num_features = [config.embedding_size] + config.hidden_sizes  ...

[View in documentation](modeling_resnet.py_docs.md)

### `num_labels`

Occurrences: 6

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.resnet = ResNetM...

[View in documentation](modeling_resnet.py_docs.md)

### `out_channels`

Occurrences: 25

Context: ...    def __init__(         self, in_channels: int, out_channels: int, kernel_size: int = 3, stride: int = 1, acti...

[View in documentation](modeling_resnet.py_docs.md)

### `out_features`

Occurrences: 2

Context: ...retrained(         ...     "microsoft/resnet-50", out_features=["stage1", "stage2", "stage3", "stage4"]         ...

[View in documentation](modeling_resnet.py_docs.md)

### `output_hidden_states`

Occurrences: 22

Context: ... def forward(         self, hidden_state: Tensor, output_hidden_states: bool = False, return_dict: bool = True     ) -> ...

[View in documentation](modeling_resnet.py_docs.md)

### `pixel_values`

Occurrences: 10

Context: ...nels = config.num_channels      def forward(self, pixel_values: Tensor) -> Tensor:         num_channels = pixel_...

[View in documentation](modeling_resnet.py_docs.md)

### `pooled_output`

Occurrences: 5

Context: ...  last_hidden_state = encoder_outputs[0]          pooled_output = self.pooler(last_hidden_state)          if not ...

[View in documentation](modeling_resnet.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ... last_hidden_state=last_hidden_state,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_resnet.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_resnet.py_docs.md)

### `reduces_channels`

Occurrences: 5

Context: ...n_channels != out_channels or stride != 1         reduces_channels = out_channels // reduction         self.shortcut...

[View in documentation](modeling_resnet.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_resnet.py_docs.md)

### `reset_parameters`

Occurrences: 1

Context: ..., nonlinearity="relu")         # copied from the `reset_parameters` method of `class Linear(Module)` in `torch`.    ...

[View in documentation](modeling_resnet.py_docs.md)

### `return_dict`

Occurrences: 23

Context: ...tate: Tensor, output_hidden_states: bool = False, return_dict: bool = True     ) -> BaseModelOutputWithNoAttent...

[View in documentation](modeling_resnet.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...     ... )          >>> inputs = processor(image, return_tensors="pt")          >>> outputs = model(**inputs)     ...

[View in documentation](modeling_resnet.py_docs.md)

### `should_apply_shortcut`

Occurrences: 4

Context: ...str = "relu"):         super().__init__()         should_apply_shortcut = in_channels != out_channels or stride != 1     ...

[View in documentation](modeling_resnet.py_docs.md)

### `stage_module`

Occurrences: 2

Context: ...() if output_hidden_states else None          for stage_module in self.stages:             if output_hidden_stat...

[View in documentation](modeling_resnet.py_docs.md)

### `stage_names`

Occurrences: 1

Context: ...aps = ()         for idx, stage in enumerate(self.stage_names):             if stage in self.out_features:     ...

[View in documentation](modeling_resnet.py_docs.md)

### `torch`

Occurrences: 9

Context: ...  import math from typing import Optional  import torch from torch import Tensor, nn  from ... import ini...

[View in documentation](modeling_resnet.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...    Examples:          ```python         >>> from transformers import AutoImageProcessor, AutoBackbone         >...

[View in documentation](modeling_resnet.py_docs.md)

### `typing`

Occurrences: 1

Context: ...se. """PyTorch ResNet model."""  import math from typing import Optional  import torch from torch import T...

[View in documentation](modeling_resnet.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          embedding_output = self.embedder(pixel_v...

[View in documentation](modeling_resnet.py_docs.md)

