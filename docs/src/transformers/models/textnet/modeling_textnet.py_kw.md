# Keywords: modeling_textnet.py

**File**: `src/transformers/models/textnet/modeling_textnet.py`
**Keywords extracted**: 108

---

## Keyword Index

### `ACT2CLS`

Occurrences: 2

Context: ...TrainedModel from transformers.activations import ACT2CLS from transformers.modeling_outputs import (     B...

[View in documentation](modeling_textnet.py_docs.md)

### `AutoBackbone`

Occurrences: 2

Context: ... >>> from transformers import AutoImageProcessor, AutoBackbone          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_textnet.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...import Image         >>> from transformers import AutoImageProcessor, AutoBackbone          >>> url = "http://images.c...

[View in documentation](modeling_textnet.py_docs.md)

### `BackboneMixin`

Occurrences: 2

Context: ...ing from transformers.utils.backbone_utils import BackboneMixin  from ...utils import auto_docstring   logger = l...

[View in documentation](modeling_textnet.py_docs.md)

### `BackboneOutput`

Occurrences: 3

Context: ...S from transformers.modeling_outputs import (     BackboneOutput,     BaseModelOutputWithNoAttention,     BaseMode...

[View in documentation](modeling_textnet.py_docs.md)

### `BaseModelOutputWithNoAttention`

Occurrences: 3

Context: ...modeling_outputs import (     BackboneOutput,     BaseModelOutputWithNoAttention,     BaseModelOutputWithPoolingAndNoAttention,   ...

[View in documentation](modeling_textnet.py_docs.md)

### `BaseModelOutputWithPoolingAndNoAttention`

Occurrences: 3

Context: ...neOutput,     BaseModelOutputWithNoAttention,     BaseModelOutputWithPoolingAndNoAttention,     ImageClassifierOutputWithNoAttention, ) from...

[View in documentation](modeling_textnet.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...       self,         pixel_values: Optional[torch.FloatTensor] = None,         labels: Optional[torch.LongTenso...

[View in documentation](modeling_textnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...g=utf-8 # Copyright 2024 the Fast authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_textnet.py_docs.md)

### `Image`

Occurrences: 4

Context: ...TextNetImageProcessor         >>> from PIL import Image          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_textnet.py_docs.md)

### `ImageClassifierOutputWithNoAttention`

Occurrences: 3

Context: ...    BaseModelOutputWithPoolingAndNoAttention,     ImageClassifierOutputWithNoAttention, ) from transformers.models.textnet.configuration...

[View in documentation](modeling_textnet.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...ayer on top of the pooled features), e.g. for     ImageNet.     """ ) class TextNetForImageClassification(Te...

[View in documentation](modeling_textnet.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...oatTensor] = None,         labels: Optional[torch.LongTensor] = None,         output_hidden_states: Optional[b...

[View in documentation](modeling_textnet.py_docs.md)

### `MaskFormer`

Occurrences: 1

Context: ...ackbone, to be used with frameworks like DETR and MaskFormer.     """ ) class TextNetBackbone(TextNetPreTraine...

[View in documentation](modeling_textnet.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...r(config, *stage_config))         self.stage = nn.ModuleList(stage)      def forward(self, hidden_state):     ...

[View in documentation](modeling_textnet.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...rom torch import Tensor  from transformers import PreTrainedModel from transformers.activations import ACT2CLS from...

[View in documentation](modeling_textnet.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch TextNet model."""  from typing import Any, Option...

[View in documentation](modeling_textnet.py_docs.md)

### `Tensor`

Occurrences: 8

Context: ...ort torch import torch.nn as nn from torch import Tensor  from transformers import PreTrainedModel from tr...

[View in documentation](modeling_textnet.py_docs.md)

### `TextNet`

Occurrences: 3

Context: ...s and # limitations under the License. """PyTorch TextNet model."""  from typing import Any, Optional, Unio...

[View in documentation](modeling_textnet.py_docs.md)

### `TextNetBackbone`

Occurrences: 2

Context: ...meworks like DETR and MaskFormer.     """ ) class TextNetBackbone(TextNetPreTrainedModel, BackboneMixin):     has_a...

[View in documentation](modeling_textnet.py_docs.md)

### `TextNetConfig`

Occurrences: 6

Context: ...rmers.models.textnet.configuration_textnet import TextNetConfig from transformers.utils import logging from trans...

[View in documentation](modeling_textnet.py_docs.md)

### `TextNetConvLayer`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class TextNetConvLayer(nn.Module):     def __init__(self, config: TextNe...

[View in documentation](modeling_textnet.py_docs.md)

### `TextNetEncoder`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class TextNetEncoder(nn.Module):     def __init__(self, config: TextNe...

[View in documentation](modeling_textnet.py_docs.md)

### `TextNetForImageClassification`

Occurrences: 4

Context: ...features), e.g. for     ImageNet.     """ ) class TextNetForImageClassification(TextNetPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_textnet.py_docs.md)

### `TextNetImageProcessor`

Occurrences: 2

Context: ...ransformers import TextNetForImageClassification, TextNetImageProcessor         >>> from PIL import Image          >>> ur...

[View in documentation](modeling_textnet.py_docs.md)

### `TextNetModel`

Occurrences: 4

Context: ...put_name = "pixel_values"   @auto_docstring class TextNetModel(TextNetPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_textnet.py_docs.md)

### `TextNetPreTrainedModel`

Occurrences: 5

Context: ...den_states=hidden_states)   @auto_docstring class TextNetPreTrainedModel(PreTrainedModel):     config: TextNetConfig     b...

[View in documentation](modeling_textnet.py_docs.md)

### `TextNetRepConvLayer`

Occurrences: 2

Context: ...    return self.activation(hidden_states)   class TextNetRepConvLayer(nn.Module):     r"""     This layer supports re-p...

[View in documentation](modeling_textnet.py_docs.md)

### `TextNetStage`

Occurrences: 2

Context: ...rn self.activation_function(main_outputs)   class TextNetStage(nn.Module):     def __init__(self, config: TextNe...

[View in documentation](modeling_textnet.py_docs.md)

### `__init__`

Occurrences: 14

Context: ...e__)   class TextNetConvLayer(nn.Module):     def __init__(self, config: TextNetConfig):         super().__i...

[View in documentation](modeling_textnet.py_docs.md)

### `activation_function`

Occurrences: 5

Context: ...    self.stride = config.stem_stride         self.activation_function = config.stem_act_func          padding = (      ...

[View in documentation](modeling_textnet.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ..._utils import BackboneMixin  from ...utils import auto_docstring   logger = logging.get_logger(__name__)   class T...

[View in documentation](modeling_textnet.py_docs.md)

### `avg_pool`

Occurrences: 2

Context: ... self.textnet = TextNetModel(config)         self.avg_pool = nn.AdaptiveAvgPool2d((1, 1))         self.flatt...

[View in documentation](modeling_textnet.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...mers.utils import logging from transformers.utils.backbone_utils import BackboneMixin  from ...utils import auto_d...

[View in documentation](modeling_textnet.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...l(PreTrainedModel):     config: TextNetConfig     base_model_prefix = "textnet"     main_input_name = "pixel_values" ...

[View in documentation](modeling_textnet.py_docs.md)

### `batch_norm`

Occurrences: 2

Context: ...g,             bias=False,         )         self.batch_norm = nn.BatchNorm2d(config.stem_out_channels, config...

[View in documentation](modeling_textnet.py_docs.md)

### `batch_norm_eps`

Occurrences: 5

Context: ...= nn.BatchNorm2d(config.stem_out_channels, config.batch_norm_eps)          self.activation = nn.Identity()        ...

[View in documentation](modeling_textnet.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ..."""         labels (`torch.LongTensor` of shape `(batch_size,)`, *optional*):             Labels for computing...

[View in documentation](modeling_textnet.py_docs.md)

### `configuration_textnet`

Occurrences: 1

Context: ...thNoAttention, ) from transformers.models.textnet.configuration_textnet import TextNetConfig from transformers.utils impo...

[View in documentation](modeling_textnet.py_docs.md)

### `conv_layer_kernel_sizes`

Occurrences: 2

Context: ...  super().__init__()         kernel_size = config.conv_layer_kernel_sizes[depth]         stride = config.conv_layer_strides...

[View in documentation](modeling_textnet.py_docs.md)

### `conv_layer_strides`

Occurrences: 1

Context: ...layer_kernel_sizes[depth]         stride = config.conv_layer_strides[depth]          num_layers = len(kernel_size)    ...

[View in documentation](modeling_textnet.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...tates else None,         )   @auto_docstring(     custom_intro="""     TextNet Model with an image classificatio...

[View in documentation](modeling_textnet.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ...  hidden_state = self.stem(pixel_values)          encoder_outputs = self.encoder(             hidden_state, output_...

[View in documentation](modeling_textnet.py_docs.md)

### `feature_maps`

Occurrences: 5

Context: ...en_states if return_dict else outputs[2]          feature_maps = ()         for idx, stage in enumerate(self.sta...

[View in documentation](modeling_textnet.py_docs.md)

### `forward`

Occurrences: 7

Context: ...on = ACT2CLS[self.activation_function]()      def forward(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modeling_textnet.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...w)          >>> processor = TextNetImageProcessor.from_pretrained("czczup/textnet-base")         >>> model = TextNe...

[View in documentation](modeling_textnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ......utils import auto_docstring   logger = logging.get_logger(__name__)   class TextNetConvLayer(nn.Module):   ...

[View in documentation](modeling_textnet.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...kbone(TextNetPreTrainedModel, BackboneMixin):     has_attentions = False      def __init__(self, config):         ...

[View in documentation](modeling_textnet.py_docs.md)

### `hidden_sizes`

Occurrences: 4

Context: ...rnel_size)         stage_in_channel_size = config.hidden_sizes[depth]         stage_out_channel_size = config.hi...

[View in documentation](modeling_textnet.py_docs.md)

### `hidden_state`

Occurrences: 13

Context: ...age = nn.ModuleList(stage)      def forward(self, hidden_state):         for block in self.stage:             hi...

[View in documentation](modeling_textnet.py_docs.md)

### `hidden_states`

Occurrences: 27

Context: ...elf.activation_function]()      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_textnet.py_docs.md)

### `horizontal_batch_norm`

Occurrences: 3

Context: ...       bias=False,             )             self.horizontal_batch_norm = nn.BatchNorm2d(num_features=out_channels, eps=c...

[View in documentation](modeling_textnet.py_docs.md)

### `horizontal_conv`

Occurrences: 4

Context: ...         if kernel_size[0] != 1:             self.horizontal_conv = nn.Conv2d(                 in_channels=in_chann...

[View in documentation](modeling_textnet.py_docs.md)

### `horizontal_outputs`

Occurrences: 4

Context: ... if self.horizontal_conv is not None:             horizontal_outputs = self.horizontal_conv(hidden_states)            ...

[View in documentation](modeling_textnet.py_docs.md)

### `horizontal_padding`

Occurrences: 2

Context: ..._padding = ((kernel_size[0] - 1) // 2, 0)         horizontal_padding = (0, (kernel_size[1] - 1) // 2)          if kern...

[View in documentation](modeling_textnet.py_docs.md)

### `id_out`

Occurrences: 2

Context: ...    if self.rbr_identity is not None:             id_out = self.rbr_identity(hidden_states)             ma...

[View in documentation](modeling_textnet.py_docs.md)

### `in_channels`

Occurrences: 12

Context: ...""      def __init__(self, config: TextNetConfig, in_channels: int, out_channels: int, kernel_size: int, stride...

[View in documentation](modeling_textnet.py_docs.md)

### `kernel_size`

Occurrences: 22

Context: ...Config):         super().__init__()          self.kernel_size = config.stem_kernel_size         self.stride = c...

[View in documentation](modeling_textnet.py_docs.md)

### `last_hidden_state`

Occurrences: 10

Context: ...ut          return BaseModelOutputWithNoAttention(last_hidden_state=hidden_state, hidden_states=hidden_states)   @aut...

[View in documentation](modeling_textnet.py_docs.md)

### `logging`

Occurrences: 2

Context: ...port TextNetConfig from transformers.utils import logging from transformers.utils.backbone_utils import Bac...

[View in documentation](modeling_textnet.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modeling_textnet.py_docs.md)

### `main_batch_norm`

Occurrences: 2

Context: ...g,             bias=False,         )         self.main_batch_norm = nn.BatchNorm2d(num_features=out_channels, eps=c...

[View in documentation](modeling_textnet.py_docs.md)

### `main_conv`

Occurrences: 2

Context: ...elf.activation_function = nn.ReLU()          self.main_conv = nn.Conv2d(             in_channels=in_channels,...

[View in documentation](modeling_textnet.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...xtNetConfig     base_model_prefix = "textnet"     main_input_name = "pixel_values"   @auto_docstring class TextNetM...

[View in documentation](modeling_textnet.py_docs.md)

### `main_outputs`

Occurrences: 10

Context: ...en_states: torch.Tensor) -> torch.Tensor:         main_outputs = self.main_conv(hidden_states)         main_outp...

[View in documentation](modeling_textnet.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...mers.activations import ACT2CLS from transformers.modeling_outputs import (     BackboneOutput,     BaseModelOutputW...

[View in documentation](modeling_textnet.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...mage, return_tensors="pt")         >>> with torch.no_grad():         ...     outputs = model(**inputs)     ...

[View in documentation](modeling_textnet.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...e: int):         super().__init__()          self.num_channels = in_channels         self.out_channels = out_cha...

[View in documentation](modeling_textnet.py_docs.md)

### `num_features`

Occurrences: 5

Context: ...  )         self.main_batch_norm = nn.BatchNorm2d(num_features=out_channels, eps=config.batch_norm_eps)         ...

[View in documentation](modeling_textnet.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.textnet = TextNe...

[View in documentation](modeling_textnet.py_docs.md)

### `num_layers`

Occurrences: 3

Context: ...tride = config.conv_layer_strides[depth]          num_layers = len(kernel_size)         stage_in_channel_size ...

[View in documentation](modeling_textnet.py_docs.md)

### `num_stages`

Occurrences: 2

Context: ...  super().__init__()          stages = []         num_stages = len(config.conv_layer_kernel_sizes)         for...

[View in documentation](modeling_textnet.py_docs.md)

### `out_channels`

Occurrences: 15

Context: ...__(self, config: TextNetConfig, in_channels: int, out_channels: int, kernel_size: int, stride: int):         sup...

[View in documentation](modeling_textnet.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...e(self.stage_names):             if stage in self.out_features:                 feature_maps += (hidden_states[i...

[View in documentation](modeling_textnet.py_docs.md)

### `output_hidden_states`

Occurrences: 22

Context: ...self,         hidden_state: torch.Tensor,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_textnet.py_docs.md)

### `pixel_values`

Occurrences: 7

Context: ...e_model_prefix = "textnet"     main_input_name = "pixel_values"   @auto_docstring class TextNetModel(TextNetPreT...

[View in documentation](modeling_textnet.py_docs.md)

### `pooled_output`

Occurrences: 3

Context: ...   last_hidden_state = encoder_outputs[0]         pooled_output = self.pooler(last_hidden_state)          if not ...

[View in documentation](modeling_textnet.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ... last_hidden_state=last_hidden_state,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_textnet.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...ooler = nn.AdaptiveAvgPool2d((2, 2))         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_textnet.py_docs.md)

### `rbr_identity`

Occurrences: 3

Context: ....horizontal_batch_norm = None, None          self.rbr_identity = (             nn.BatchNorm2d(num_features=in_ch...

[View in documentation](modeling_textnet.py_docs.md)

### `requests`

Occurrences: 4

Context: ...ython         >>> import torch         >>> import requests         >>> from transformers import TextNetForIm...

[View in documentation](modeling_textnet.py_docs.md)

### `return_dict`

Occurrences: 25

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> BaseModelOutputW...

[View in documentation](modeling_textnet.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...e")          >>> inputs = processor(images=image, return_tensors="pt")         >>> with torch.no_grad():         ....

[View in documentation](modeling_textnet.py_docs.md)

### `stage_config`

Occurrences: 2

Context: ...ize] * num_layers          stage = []         for stage_config in zip(in_channels, out_channels, kernel_size, st...

[View in documentation](modeling_textnet.py_docs.md)

### `stage_in_channel_size`

Occurrences: 2

Context: ...h]          num_layers = len(kernel_size)         stage_in_channel_size = config.hidden_sizes[depth]         stage_out_ch...

[View in documentation](modeling_textnet.py_docs.md)

### `stage_ix`

Occurrences: 2

Context: ...= len(config.conv_layer_kernel_sizes)         for stage_ix in range(num_stages):             stages.append(T...

[View in documentation](modeling_textnet.py_docs.md)

### `stage_names`

Occurrences: 1

Context: ...aps = ()         for idx, stage in enumerate(self.stage_names):             if stage in self.out_features:     ...

[View in documentation](modeling_textnet.py_docs.md)

### `stage_out_channel_size`

Occurrences: 3

Context: ...channel_size = config.hidden_sizes[depth]         stage_out_channel_size = config.hidden_sizes[depth + 1]          in_chan...

[View in documentation](modeling_textnet.py_docs.md)

### `stem_act_func`

Occurrences: 1

Context: ..._stride         self.activation_function = config.stem_act_func          padding = (             (config.kernel_s...

[View in documentation](modeling_textnet.py_docs.md)

### `stem_kernel_size`

Occurrences: 4

Context: ...r().__init__()          self.kernel_size = config.stem_kernel_size         self.stride = config.stem_stride         ...

[View in documentation](modeling_textnet.py_docs.md)

### `stem_num_channels`

Occurrences: 1

Context: ...        self.conv = nn.Conv2d(             config.stem_num_channels,             config.stem_out_channels,           ...

[View in documentation](modeling_textnet.py_docs.md)

### `stem_out_channels`

Occurrences: 2

Context: ...     config.stem_num_channels,             config.stem_out_channels,             kernel_size=config.stem_kernel_size,...

[View in documentation](modeling_textnet.py_docs.md)

### `stem_stride`

Occurrences: 2

Context: ...fig.stem_kernel_size         self.stride = config.stem_stride         self.activation_function = config.stem_ac...

[View in documentation](modeling_textnet.py_docs.md)

### `torch`

Occurrences: 16

Context: ...  from typing import Any, Optional, Union  import torch import torch.nn as nn from torch import Tensor  f...

[View in documentation](modeling_textnet.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ... import Any, Optional, Union  import torch import torch.nn as nn from torch import Tensor  from transformers...

[View in documentation](modeling_textnet.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...ort torch.nn as nn from torch import Tensor  from transformers import PreTrainedModel from transformers.activati...

[View in documentation](modeling_textnet.py_docs.md)

### `transformers.activations`

Occurrences: 1

Context: ...or  from transformers import PreTrainedModel from transformers.activations import ACT2CLS from transformers.modeling_outputs...

[View in documentation](modeling_textnet.py_docs.md)

### `transformers.modeling_outputs`

Occurrences: 1

Context: ...from transformers.activations import ACT2CLS from transformers.modeling_outputs import (     BackboneOutput,     BaseModelOutputW...

[View in documentation](modeling_textnet.py_docs.md)

### `transformers.models.textnet.configuration_textnet`

Occurrences: 1

Context: ...     ImageClassifierOutputWithNoAttention, ) from transformers.models.textnet.configuration_textnet import TextNetConfig from transformers.utils impo...

[View in documentation](modeling_textnet.py_docs.md)

### `transformers.utils`

Occurrences: 2

Context: ...t.configuration_textnet import TextNetConfig from transformers.utils import logging from transformers.utils.backbone_u...

[View in documentation](modeling_textnet.py_docs.md)

### `transformers.utils.backbone_utils`

Occurrences: 1

Context: ...onfig from transformers.utils import logging from transformers.utils.backbone_utils import BackboneMixin  from ...utils import auto_d...

[View in documentation](modeling_textnet.py_docs.md)

### `typing`

Occurrences: 1

Context: ...r the License. """PyTorch TextNet model."""  from typing import Any, Optional, Union  import torch import ...

[View in documentation](modeling_textnet.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict         output_hidden_states = (             outp...

[View in documentation](modeling_textnet.py_docs.md)

### `vertical_batch_norm`

Occurrences: 3

Context: ...       bias=False,             )             self.vertical_batch_norm = nn.BatchNorm2d(num_features=out_channels, eps=c...

[View in documentation](modeling_textnet.py_docs.md)

### `vertical_conv`

Occurrences: 4

Context: ...         if kernel_size[1] != 1:             self.vertical_conv = nn.Conv2d(                 in_channels=in_chann...

[View in documentation](modeling_textnet.py_docs.md)

### `vertical_outputs`

Occurrences: 4

Context: ...   if self.vertical_conv is not None:             vertical_outputs = self.vertical_conv(hidden_states)             v...

[View in documentation](modeling_textnet.py_docs.md)

### `vertical_padding`

Occurrences: 2

Context: ...out_channels, eps=config.batch_norm_eps)          vertical_padding = ((kernel_size[0] - 1) // 2, 0)         horizont...

[View in documentation](modeling_textnet.py_docs.md)

