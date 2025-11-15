# Keywords: modeling_regnet.py

**File**: `src/transformers/models/regnet/modeling_regnet.py`
**Keywords extracted**: 92

---

## Keyword Index

### `ACT2FN`

Occurrences: 4

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_regnet.py_docs.md)

### `BaseModelOutputWithNoAttention`

Occurrences: 3

Context: ...port ACT2FN from ...modeling_outputs import (     BaseModelOutputWithNoAttention,     BaseModelOutputWithPoolingAndNoAttention,   ...

[View in documentation](modeling_regnet.py_docs.md)

### `BaseModelOutputWithPoolingAndNoAttention`

Occurrences: 3

Context: ... import (     BaseModelOutputWithNoAttention,     BaseModelOutputWithPoolingAndNoAttention,     ImageClassifierOutputWithNoAttention, ) from...

[View in documentation](modeling_regnet.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...       self,         pixel_values: Optional[torch.FloatTensor] = None,         labels: Optional[torch.LongTenso...

[View in documentation](modeling_regnet.py_docs.md)

### `GroupNorm`

Occurrences: 1

Context: ...      elif isinstance(module, (nn.BatchNorm2d, nn.GroupNorm)):             init.constant_(module.weight, 1)  ...

[View in documentation](modeling_regnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...f-8 # Copyright 2022 Meta Platforms, Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_regnet.py_docs.md)

### `ImageClassifierOutputWithNoAttention`

Occurrences: 3

Context: ...    BaseModelOutputWithPoolingAndNoAttention,     ImageClassifierOutputWithNoAttention, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_regnet.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...ayer on top of the pooled features), e.g. for     ImageNet.     """ ) # Copied from transformers.models.resn...

[View in documentation](modeling_regnet.py_docs.md)

### `Linear`

Occurrences: 3

Context: ...pied from the `reset_parameters` method of `class Linear(Module)` in `torch`.         elif isinstance(modu...

[View in documentation](modeling_regnet.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...oatTensor] = None,         labels: Optional[torch.LongTensor] = None,         output_hidden_states: Optional[b...

[View in documentation](modeling_regnet.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...      super().__init__()         self.stages = nn.ModuleList([])         # based on `downsample_in_first_stage...

[View in documentation](modeling_regnet.py_docs.md)

### `Optional`

Occurrences: 8

Context: ... RegNet model."""  import math from typing import Optional  import torch from torch import Tensor, nn  from ...

[View in documentation](modeling_regnet.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...tWithNoAttention, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_regnet.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch RegNet model."""  import math from typing import ...

[View in documentation](modeling_regnet.py_docs.md)

### `RegNet`

Occurrences: 10

Context: ...s and # limitations under the License. """PyTorch RegNet model."""  import math from typing import Optiona...

[View in documentation](modeling_regnet.py_docs.md)

### `RegNetConfig`

Occurrences: 7

Context: ...string, logging from .configuration_regnet import RegNetConfig   logger = logging.get_logger(__name__)   class R...

[View in documentation](modeling_regnet.py_docs.md)

### `RegNetConvLayer`

Occurrences: 8

Context: ...g   logger = logging.get_logger(__name__)   class RegNetConvLayer(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_regnet.py_docs.md)

### `RegNetEmbeddings`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class RegNetEmbeddings(nn.Module):     """     RegNet Embeddings (stem) ...

[View in documentation](modeling_regnet.py_docs.md)

### `RegNetEncoder`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class RegNetEncoder(nn.Module):     def __init__(self, config: RegNet...

[View in documentation](modeling_regnet.py_docs.md)

### `RegNetForImageClassification`

Occurrences: 2

Context: ...ESNET->REGNET,ResNet->RegNet,resnet->regnet class RegNetForImageClassification(RegNetPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_regnet.py_docs.md)

### `RegNetModel`

Occurrences: 3

Context: ...NetModel with RESNET->REGNET,ResNet->RegNet class RegNetModel(RegNetPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_regnet.py_docs.md)

### `RegNetPreTrainedModel`

Occurrences: 4

Context: ...den_states=hidden_states)   @auto_docstring class RegNetPreTrainedModel(PreTrainedModel):     config: RegNetConfig     ba...

[View in documentation](modeling_regnet.py_docs.md)

### `RegNetSELayer`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class RegNetSELayer(nn.Module):     """     Squeeze and Excitation la...

[View in documentation](modeling_regnet.py_docs.md)

### `RegNetShortCut`

Occurrences: 3

Context: ...g_resnet.ResNetShortCut with ResNet->RegNet class RegNetShortCut(nn.Module):     """     RegNet shortcut, used to ...

[View in documentation](modeling_regnet.py_docs.md)

### `RegNetStage`

Occurrences: 3

Context: ...hidden_state)         return hidden_state   class RegNetStage(nn.Module):     """     A RegNet stage composed b...

[View in documentation](modeling_regnet.py_docs.md)

### `RegNetXLayer`

Occurrences: 2

Context: ...e * attention         return hidden_state   class RegNetXLayer(nn.Module):     """     RegNet's layer composed b...

[View in documentation](modeling_regnet.py_docs.md)

### `RegNetYLayer`

Occurrences: 3

Context: ...hidden_state)         return hidden_state   class RegNetYLayer(nn.Module):     """     RegNet's Y layer: an X la...

[View in documentation](modeling_regnet.py_docs.md)

### `ResNet`

Occurrences: 4

Context: ...models.resnet.modeling_resnet.ResNetShortCut with ResNet->RegNet class RegNetShortCut(nn.Module):     """ ...

[View in documentation](modeling_regnet.py_docs.md)

### `ResNetForImageClassification`

Occurrences: 1

Context: ...d from transformers.models.resnet.modeling_resnet.ResNetForImageClassification with RESNET->REGNET,ResNet->RegNet,resnet->regnet...

[View in documentation](modeling_regnet.py_docs.md)

### `ResNetModel`

Occurrences: 1

Context: ...d from transformers.models.resnet.modeling_resnet.ResNetModel with RESNET->REGNET,ResNet->RegNet class RegNetMo...

[View in documentation](modeling_regnet.py_docs.md)

### `ResNetShortCut`

Occurrences: 1

Context: ...d from transformers.models.resnet.modeling_resnet.ResNetShortCut with ResNet->RegNet class RegNetShortCut(nn.Modul...

[View in documentation](modeling_regnet.py_docs.md)

### `Tensor`

Occurrences: 5

Context: ...g import Optional  import torch from torch import Tensor, nn  from ... import initialization as init from ...

[View in documentation](modeling_regnet.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ..._channels != self.num_channels:             raise ValueError(                 "Make sure that the channel dime...

[View in documentation](modeling_regnet.py_docs.md)

### `__init__`

Occurrences: 20

Context: ...me__)   class RegNetConvLayer(nn.Module):     def __init__(         self,         in_channels: int,         ...

[View in documentation](modeling_regnet.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ... = ["RegNetYLayer"]      @torch.no_grad()     def _init_weights(self, module):         if isinstance(module, nn.C...

[View in documentation](modeling_regnet.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from .configuration_regnet import RegNet...

[View in documentation](modeling_regnet.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...el(PreTrainedModel):     config: RegNetConfig     base_model_prefix = "regnet"     main_input_name = "pixel_values"  ...

[View in documentation](modeling_regnet.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ..."""         labels (`torch.LongTensor` of shape `(batch_size,)`, *optional*):             Labels for computing...

[View in documentation](modeling_regnet.py_docs.md)

### `configuration_regnet`

Occurrences: 1

Context: ...rom ...utils import auto_docstring, logging from .configuration_regnet import RegNetConfig   logger = logging.get_logger...

[View in documentation](modeling_regnet.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...s.hidden_states,         )   @auto_docstring(     custom_intro="""     RegNet Model with an image classification...

[View in documentation](modeling_regnet.py_docs.md)

### `downsample_in_first_stage`

Occurrences: 2

Context: ...lf.stages = nn.ModuleList([])         # based on `downsample_in_first_stage`, the first layer of the first stage may or may n...

[View in documentation](modeling_regnet.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...ot None else self.config.use_return_dict          embedding_output = self.embedder(pixel_values)          encoder_ou...

[View in documentation](modeling_regnet.py_docs.md)

### `embedding_size`

Occurrences: 2

Context: ...onvLayer(             config.num_channels, config.embedding_size, kernel_size=3, stride=2, activation=config.hidde...

[View in documentation](modeling_regnet.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ...ing_output = self.embedder(pixel_values)          encoder_outputs = self.encoder(             embedding_output, out...

[View in documentation](modeling_regnet.py_docs.md)

### `fan_in`

Occurrences: 3

Context: ...      if module.bias is not None:                 fan_in, _ = torch.nn.init._calculate_fan_in_and_fan_out(...

[View in documentation](modeling_regnet.py_docs.md)

### `fan_out`

Occurrences: 1

Context: ...        init.kaiming_normal_(module.weight, mode="fan_out", nonlinearity="relu")         # copied from the ...

[View in documentation](modeling_regnet.py_docs.md)

### `forward`

Occurrences: 10

Context: ...ctivation is not None else nn.Identity()      def forward(self, hidden_state):         hidden_state = self....

[View in documentation](modeling_regnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ion_regnet import RegNetConfig   logger = logging.get_logger(__name__)   class RegNetConvLayer(nn.Module):    ...

[View in documentation](modeling_regnet.py_docs.md)

### `groups_width`

Occurrences: 2

Context: ... 1         groups = max(1, out_channels // config.groups_width)         self.shortcut = (             RegNetShor...

[View in documentation](modeling_regnet.py_docs.md)

### `hidden_act`

Occurrences: 7

Context: ..._size, kernel_size=3, stride=2, activation=config.hidden_act         )         self.num_channels = config.num_...

[View in documentation](modeling_regnet.py_docs.md)

### `hidden_sizes`

Occurrences: 4

Context: ...    config.embedding_size,                 config.hidden_sizes[0],                 stride=2 if config.downsample...

[View in documentation](modeling_regnet.py_docs.md)

### `hidden_state`

Occurrences: 46

Context: ...ot None else nn.Identity()      def forward(self, hidden_state):         hidden_state = self.convolution(hidden_...

[View in documentation](modeling_regnet.py_docs.md)

### `hidden_states`

Occurrences: 12

Context: ...     ) -> BaseModelOutputWithNoAttention:         hidden_states = () if output_hidden_states else None          f...

[View in documentation](modeling_regnet.py_docs.md)

### `in_channels`

Occurrences: 20

Context: ....Module):     def __init__(         self,         in_channels: int,         out_channels: int,         kernel_s...

[View in documentation](modeling_regnet.py_docs.md)

### `in_out_channels`

Occurrences: 2

Context: ...config.depths[0],             )         )         in_out_channels = zip(config.hidden_sizes, config.hidden_sizes[1:...

[View in documentation](modeling_regnet.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...rch from torch import Tensor, nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_regnet.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...f isinstance(module, nn.Conv2d):             init.kaiming_normal_(module.weight, mode="fan_out", nonlinearity="relu...

[View in documentation](modeling_regnet.py_docs.md)

### `kaiming_uniform_`

Occurrences: 1

Context: ...f isinstance(module, nn.Linear):             init.kaiming_uniform_(module.weight, a=math.sqrt(5))             if mod...

[View in documentation](modeling_regnet.py_docs.md)

### `kernel_size`

Occurrences: 12

Context: ...channels: int,         out_channels: int,         kernel_size: int = 3,         stride: int = 1,         groups...

[View in documentation](modeling_regnet.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...e)          return BaseModelOutputWithNoAttention(last_hidden_state=hidden_state, hidden_states=hidden_states)   @aut...

[View in documentation](modeling_regnet.py_docs.md)

### `layer_type`

Occurrences: 1

Context: ..._init__()          layer = RegNetXLayer if config.layer_type == "x" else RegNetYLayer          self.layers = n...

[View in documentation](modeling_regnet.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modeling_regnet.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...RegNetConfig     base_model_prefix = "regnet"     main_input_name = "pixel_values"     _no_split_modules = ["RegNet...

[View in documentation](modeling_regnet.py_docs.md)

### `math`

Occurrences: 3

Context: ... the License. """PyTorch RegNet model."""  import math from typing import Optional  import torch from to...

[View in documentation](modeling_regnet.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_outputs import (     BaseModelOutputWithNoAttention,     ...

[View in documentation](modeling_regnet.py_docs.md)

### `modeling_resnet`

Occurrences: 3

Context: ..._state   # Copied from transformers.models.resnet.modeling_resnet.ResNetShortCut with ResNet->RegNet class RegNetSh...

[View in documentation](modeling_regnet.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...  ImageClassifierOutputWithNoAttention, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_regnet.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ... _no_split_modules = ["RegNetYLayer"]      @torch.no_grad()     def _init_weights(self, module):         if...

[View in documentation](modeling_regnet.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf.embedder = RegNetConvLayer(             config.num_channels, config.embedding_size, kernel_size=3, stride=2, ...

[View in documentation](modeling_regnet.py_docs.md)

### `num_labels`

Occurrences: 6

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.regnet = RegNetM...

[View in documentation](modeling_regnet.py_docs.md)

### `out_channels`

Occurrences: 31

Context: ...(         self,         in_channels: int,         out_channels: int,         kernel_size: int = 3,         strid...

[View in documentation](modeling_regnet.py_docs.md)

### `output_hidden_states`

Occurrences: 14

Context: ... def forward(         self, hidden_state: Tensor, output_hidden_states: bool = False, return_dict: bool = True     ) -> ...

[View in documentation](modeling_regnet.py_docs.md)

### `pixel_values`

Occurrences: 8

Context: ...nels = config.num_channels      def forward(self, pixel_values):         num_channels = pixel_values.shape[1]   ...

[View in documentation](modeling_regnet.py_docs.md)

### `pooled_output`

Occurrences: 5

Context: ...  last_hidden_state = encoder_outputs[0]          pooled_output = self.pooler(last_hidden_state)          if not ...

[View in documentation](modeling_regnet.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ... last_hidden_state=last_hidden_state,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_regnet.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_regnet.py_docs.md)

### `reduced_channels`

Occurrences: 4

Context: ...    """      def __init__(self, in_channels: int, reduced_channels: int):         super().__init__()          self.p...

[View in documentation](modeling_regnet.py_docs.md)

### `reset_parameters`

Occurrences: 1

Context: ..., nonlinearity="relu")         # copied from the `reset_parameters` method of `class Linear(Module)` in `torch`.    ...

[View in documentation](modeling_regnet.py_docs.md)

### `return_dict`

Occurrences: 17

Context: ...tate: Tensor, output_hidden_states: bool = False, return_dict: bool = True     ) -> BaseModelOutputWithNoAttent...

[View in documentation](modeling_regnet.py_docs.md)

### `should_apply_shortcut`

Occurrences: 4

Context: ...ide: int = 1):         super().__init__()         should_apply_shortcut = in_channels != out_channels or stride != 1     ...

[View in documentation](modeling_regnet.py_docs.md)

### `stage_module`

Occurrences: 2

Context: ...() if output_hidden_states else None          for stage_module in self.stages:             if output_hidden_stat...

[View in documentation](modeling_regnet.py_docs.md)

### `torch`

Occurrences: 8

Context: ...  import math from typing import Optional  import torch from torch import Tensor, nn  from ... import ini...

[View in documentation](modeling_regnet.py_docs.md)

### `transformers.models.resnet.modeling_resnet.ResNetForImageClassification`

Occurrences: 1

Context: ...), e.g. for     ImageNet.     """ ) # Copied from transformers.models.resnet.modeling_resnet.ResNetForImageClassification with RESNET->REGNET,ResNet->RegNet,resnet->regnet...

[View in documentation](modeling_regnet.py_docs.md)

### `transformers.models.resnet.modeling_resnet.ResNetModel`

Occurrences: 1

Context: ..._(module.bias, 0)   @auto_docstring # Copied from transformers.models.resnet.modeling_resnet.ResNetModel with RESNET->REGNET,ResNet->RegNet class RegNetMo...

[View in documentation](modeling_regnet.py_docs.md)

### `transformers.models.resnet.modeling_resnet.ResNetShortCut`

Occurrences: 1

Context: ...lues)         return hidden_state   # Copied from transformers.models.resnet.modeling_resnet.ResNetShortCut with ResNet->RegNet class RegNetShortCut(nn.Modul...

[View in documentation](modeling_regnet.py_docs.md)

### `typing`

Occurrences: 1

Context: ...se. """PyTorch RegNet model."""  import math from typing import Optional  import torch from torch import T...

[View in documentation](modeling_regnet.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          embedding_output = self.embedder(pixel_v...

[View in documentation](modeling_regnet.py_docs.md)

