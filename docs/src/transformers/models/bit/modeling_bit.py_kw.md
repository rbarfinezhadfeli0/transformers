# Keywords: modeling_bit.py

**File**: `src/transformers/models/bit/modeling_bit.py`
**Keywords extracted**: 156

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_outputs import (     BackboneOut...

[View in documentation](modeling_bit.py_docs.md)

### `AutoBackbone`

Occurrences: 2

Context: ... >>> from transformers import AutoImageProcessor, AutoBackbone         >>> import torch         >>> from PIL imp...

[View in documentation](modeling_bit.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoImageProcessor, AutoBackbone         >>> import torch         >>...

[View in documentation](modeling_bit.py_docs.md)

### `BackboneMixin`

Occurrences: 2

Context: ...ring, logging from ...utils.backbone_utils import BackboneMixin from .configuration_bit import BitConfig   logger...

[View in documentation](modeling_bit.py_docs.md)

### `BackboneOutput`

Occurrences: 3

Context: ...port ACT2FN from ...modeling_outputs import (     BackboneOutput,     BaseModelOutputWithNoAttention,     BaseMode...

[View in documentation](modeling_bit.py_docs.md)

### `BaseModelOutputWithNoAttention`

Occurrences: 3

Context: ...modeling_outputs import (     BackboneOutput,     BaseModelOutputWithNoAttention,     BaseModelOutputWithPoolingAndNoAttention,   ...

[View in documentation](modeling_bit.py_docs.md)

### `BaseModelOutputWithPoolingAndNoAttention`

Occurrences: 3

Context: ...neOutput,     BaseModelOutputWithNoAttention,     BaseModelOutputWithPoolingAndNoAttention,     ImageClassifierOutputWithNoAttention, ) from...

[View in documentation](modeling_bit.py_docs.md)

### `BeitDropPath`

Occurrences: 1

Context: ...opied from transformers.models.beit.modeling_beit.BeitDropPath with Beit->Bit class BitDropPath(nn.Module):     ...

[View in documentation](modeling_bit.py_docs.md)

### `BitBackbone`

Occurrences: 2

Context: ...meworks like DETR and MaskFormer.     """ ) class BitBackbone(BitPreTrainedModel, BackboneMixin):     has_atten...

[View in documentation](modeling_bit.py_docs.md)

### `BitBottleneckLayer`

Occurrences: 2

Context: ...)         return hidden_states + shortcut   class BitBottleneckLayer(nn.Module):     """Non Pre-activation bottleneck ...

[View in documentation](modeling_bit.py_docs.md)

### `BitConfig`

Occurrences: 4

Context: ...port BackboneMixin from .configuration_bit import BitConfig   logger = logging.get_logger(__name__)   def get...

[View in documentation](modeling_bit.py_docs.md)

### `BitDownsampleConv`

Occurrences: 3

Context: ... if is_first_layer:             self.downsample = BitDownsampleConv(                 config,                 in_chann...

[View in documentation](modeling_bit.py_docs.md)

### `BitDropPath`

Occurrences: 3

Context: ...t.modeling_beit.BeitDropPath with Beit->Bit class BitDropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_bit.py_docs.md)

### `BitEmbeddings`

Occurrences: 3

Context: ..., self.dilation, self.ceil_mode         )   class BitEmbeddings(nn.Module):     """     BiT Embeddings (stem) com...

[View in documentation](modeling_bit.py_docs.md)

### `BitEncoder`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class BitEncoder(nn.Module):     def __init__(self, config: BitCon...

[View in documentation](modeling_bit.py_docs.md)

### `BitForImageClassification`

Occurrences: 2

Context: ...features), e.g. for     ImageNet.     """ ) class BitForImageClassification(BitPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_bit.py_docs.md)

### `BitGroupNormActivation`

Occurrences: 10

Context: ...ups         )         return hidden_state   class BitGroupNormActivation(nn.GroupNorm):     r"""     A module that combine...

[View in documentation](modeling_bit.py_docs.md)

### `BitMaxPool2d`

Occurrences: 2

Context: ...value,             )         return input   class BitMaxPool2d(nn.MaxPool2d):     def __init__(         self,   ...

[View in documentation](modeling_bit.py_docs.md)

### `BitModel`

Occurrences: 4

Context: ...constant_(module.bias, 0)   @auto_docstring class BitModel(BitPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_bit.py_docs.md)

### `BitPreActivationBottleneckLayer`

Occurrences: 2

Context: ...new_value += divisor     return new_value   class BitPreActivationBottleneckLayer(nn.Module):     """Pre-activation (v2) bottleneck...

[View in documentation](modeling_bit.py_docs.md)

### `BitPreTrainedModel`

Occurrences: 5

Context: ...=hidden_states,         )   @auto_docstring class BitPreTrainedModel(PreTrainedModel):     config: BitConfig     base_...

[View in documentation](modeling_bit.py_docs.md)

### `BitStage`

Occurrences: 2

Context: ...):         return self.norm(self.conv(x))   class BitStage(nn.Module):     """     A ResNet v2 stage compose...

[View in documentation](modeling_bit.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_bit.py_docs.md)

### `DynamicPad2d`

Occurrences: 3

Context: ...  )         if is_dynamic:             self.pad = DynamicPad2d(kernel_size, stride, dilation)         else:     ...

[View in documentation](modeling_bit.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...       self,         pixel_values: Optional[torch.FloatTensor] = None,         labels: Optional[torch.LongTenso...

[View in documentation](modeling_bit.py_docs.md)

### `GroupNorm`

Occurrences: 2

Context: ...rn hidden_state   class BitGroupNormActivation(nn.GroupNorm):     r"""     A module that combines group norma...

[View in documentation](modeling_bit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 Google AI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_bit.py_docs.md)

### `Image`

Occurrences: 2

Context: ...     >>> import torch         >>> from PIL import Image         >>> import requests          >>> url = "h...

[View in documentation](modeling_bit.py_docs.md)

### `ImageClassifierOutputWithNoAttention`

Occurrences: 3

Context: ...    BaseModelOutputWithPoolingAndNoAttention,     ImageClassifierOutputWithNoAttention, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_bit.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...ayer on top of the pooled features), e.g. for     ImageNet.     """ ) class BitForImageClassification(BitPre...

[View in documentation](modeling_bit.py_docs.md)

### `KaimingHe`

Occurrences: 1

Context: ...n Deep Residual Networks":     https://github.com/KaimingHe/resnet-1k-layers/blob/master/resnet-pre-act.lua  ...

[View in documentation](modeling_bit.py_docs.md)

### `Linear`

Occurrences: 3

Context: ...pied from the `reset_parameters` method of `class Linear(Module)` in `torch`.         elif isinstance(modu...

[View in documentation](modeling_bit.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...oatTensor] = None,         labels: Optional[torch.LongTensor] = None,         output_hidden_states: Optional[b...

[View in documentation](modeling_bit.py_docs.md)

### `MaskFormer`

Occurrences: 1

Context: ...ackbone, to be used with frameworks like DETR and MaskFormer.     """ ) class BitBackbone(BitPreTrainedModel, ...

[View in documentation](modeling_bit.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...      super().__init__()         self.stages = nn.ModuleList([])          prev_chs = config.embedding_size    ...

[View in documentation](modeling_bit.py_docs.md)

### `Optional`

Occurrences: 10

Context: ...import collections import math from typing import Optional  import numpy as np import torch from torch impor...

[View in documentation](modeling_bit.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...tWithNoAttention, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_bit.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...rmissions and # limitations under the License. """PyTorch BiT model. Also supports backbone for ViT hybrid....

[View in documentation](modeling_bit.py_docs.md)

### `ResNet`

Occurrences: 1

Context: ...nv(x))   class BitStage(nn.Module):     """     A ResNet v2 stage composed by stacked layers.     """     ...

[View in documentation](modeling_bit.py_docs.md)

### `Tensor`

Occurrences: 13

Context: ...import numpy as np import torch from torch import Tensor, nn  from ... import initialization as init from ...

[View in documentation](modeling_bit.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ..._channels != self.num_channels:             raise ValueError(                 "Make sure that the channel dime...

[View in documentation](modeling_bit.py_docs.md)

### `WeightStandardizedConv2d`

Occurrences: 9

Context: ...ze - 1)) // 2     return padding, dynamic   class WeightStandardizedConv2d(nn.Conv2d):     """Conv2d with Weight Standardiza...

[View in documentation](modeling_bit.py_docs.md)

### `__init__`

Occurrences: 28

Context: ...gingface.co/papers/1903.10520v2)     """      def __init__(         self,         in_channel,         out_ch...

[View in documentation](modeling_bit.py_docs.md)

### `_get_updated_hyperparameters`

Occurrences: 4

Context: ...    stride, drop_path_rate, is_first_layer = self._get_updated_hyperparameters(                 layer_idx, stride, layer_dropout...

[View in documentation](modeling_bit.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...= ["BitEmbeddings"]      @torch.no_grad()     def _init_weights(self, module):         if isinstance(module, nn.C...

[View in documentation](modeling_bit.py_docs.md)

### `add_module`

Occurrences: 2

Context: ...er_dropout             )              self.layers.add_module(                 str(layer_idx),                 ...

[View in documentation](modeling_bit.py_docs.md)

### `apply_activation`

Occurrences: 4

Context: ...elf, config, num_channels, eps=1e-5, affine=True, apply_activation=True):         super().__init__(config.num_groups...

[View in documentation](modeling_bit.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from ...utils.backbone_utils import Back...

[View in documentation](modeling_bit.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...tils import auto_docstring, logging from ...utils.backbone_utils import BackboneMixin from .configuration_bit impo...

[View in documentation](modeling_bit.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...Model(PreTrainedModel):     config: BitConfig     base_model_prefix = "bit"     input_modalities = "image"     main_i...

[View in documentation](modeling_bit.py_docs.md)

### `batch_norm`

Occurrences: 1

Context: ....pad(hidden_state)         weight = nn.functional.batch_norm(             self.weight.reshape(1, self.out_chan...

[View in documentation](modeling_bit.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ..."""         labels (`torch.LongTensor` of shape `(batch_size,)`, *optional*):             Labels for computing...

[View in documentation](modeling_bit.py_docs.md)

### `bottle_ratio`

Occurrences: 7

Context: ...  in_channels,         out_channels=None,         bottle_ratio=0.25,         stride=1,         dilation=1,      ...

[View in documentation](modeling_bit.py_docs.md)

### `ceil_mode`

Occurrences: 3

Context: ...         stride=None,         dilation=1,         ceil_mode=False,         padding=(0, 0),         padding_va...

[View in documentation](modeling_bit.py_docs.md)

### `collections`

Occurrences: 4

Context: ...Also supports backbone for ViT hybrid."""  import collections import math from typing import Optional  import n...

[View in documentation](modeling_bit.py_docs.md)

### `compute_padding`

Occurrences: 5

Context: ... dilation         self.value = value          def compute_padding(x, kernel_size, stride, dilation):             re...

[View in documentation](modeling_bit.py_docs.md)

### `configuration_bit`

Occurrences: 1

Context: .....utils.backbone_utils import BackboneMixin from .configuration_bit import BitConfig   logger = logging.get_logger(__...

[View in documentation](modeling_bit.py_docs.md)

### `current_depth`

Occurrences: 2

Context: ...config.depths)         ]          for stage_idx, (current_depth, current_hidden_size, layer_dropout) in enumerate...

[View in documentation](modeling_bit.py_docs.md)

### `current_hidden_size`

Occurrences: 4

Context: ...        ]          for stage_idx, (current_depth, current_hidden_size, layer_dropout) in enumerate(             zip(con...

[View in documentation](modeling_bit.py_docs.md)

### `current_stride`

Occurrences: 5

Context: ...          # These needs to stay hardcoded         current_stride = 4         dilation = 1          layer_dropouts ...

[View in documentation](modeling_bit.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...s.hidden_states,         )   @auto_docstring(     custom_intro="""     BiT Model with an image classification he...

[View in documentation](modeling_bit.py_docs.md)

### `drop_path`

Occurrences: 7

Context: ...om transformers.models.convnext.modeling_convnext.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_bit.py_docs.md)

### `drop_path_rate`

Occurrences: 13

Context: ...   first_dilation=None,         groups=1,         drop_path_rate=0.0,         is_first_layer=False,     ):        ...

[View in documentation](modeling_bit.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...next.drop_path def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_bit.py_docs.md)

### `embedding_dynamic_padding`

Occurrences: 1

Context: ...rnel_size=3, stride=2, use_dynamic_padding=config.embedding_dynamic_padding)          # Use the same padding strategy as conv...

[View in documentation](modeling_bit.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...ot None else self.config.use_return_dict          embedding_output = self.embedder(pixel_values)          encoder_ou...

[View in documentation](modeling_bit.py_docs.md)

### `embedding_size`

Occurrences: 4

Context: ...          config.num_channels,             config.embedding_size,             kernel_size=7,             stride=2,...

[View in documentation](modeling_bit.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ...ing_output = self.embedder(pixel_values)          encoder_outputs = self.encoder(             embedding_output, out...

[View in documentation](modeling_bit.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_bit.py_docs.md)

### `fan_in`

Occurrences: 3

Context: ...      if module.bias is not None:                 fan_in, _ = torch.nn.init._calculate_fan_in_and_fan_out(...

[View in documentation](modeling_bit.py_docs.md)

### `fan_out`

Occurrences: 1

Context: ...        init.kaiming_normal_(module.weight, mode="fan_out", nonlinearity="relu")         # copied from the ...

[View in documentation](modeling_bit.py_docs.md)

### `feature_maps`

Occurrences: 5

Context: ...   hidden_states = outputs.hidden_states          feature_maps = ()         for idx, stage in enumerate(self.sta...

[View in documentation](modeling_bit.py_docs.md)

### `first_dilation`

Occurrences: 11

Context: ...25,         stride=1,         dilation=1,         first_dilation=None,         groups=1,         drop_path_rate=0....

[View in documentation](modeling_bit.py_docs.md)

### `forward`

Occurrences: 14

Context: ...  self.pad = None         self.eps = eps      def forward(self, hidden_state):         if self.pad is not N...

[View in documentation](modeling_bit.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ....raw)          >>> processor = AutoImageProcessor.from_pretrained("google/bit-50")         >>> model = AutoBackbone...

[View in documentation](modeling_bit.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...iguration_bit import BitConfig   logger = logging.get_logger(__name__)   def get_padding_value(padding=None, k...

[View in documentation](modeling_bit.py_docs.md)

### `get_padding_value`

Occurrences: 2

Context: ...fig   logger = logging.get_logger(__name__)   def get_padding_value(padding=None, kernel_size=7, stride=1, dilation=1...

[View in documentation](modeling_bit.py_docs.md)

### `global_padding`

Occurrences: 10

Context: ...             eps=1e-8,             padding=config.global_padding,         )          self.pooler = BitMaxPool2d(ke...

[View in documentation](modeling_bit.py_docs.md)

### `group_norm`

Occurrences: 1

Context: ...dden_state):         hidden_state = nn.functional.group_norm(hidden_state, self.num_groups, self.weight, self....

[View in documentation](modeling_bit.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...tBackbone(BitPreTrainedModel, BackboneMixin):     has_attentions = False      def __init__(self, config):         ...

[View in documentation](modeling_bit.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...tion:             self.activation = ACT2FN[config.hidden_act]         else:             self.activation = nn.I...

[View in documentation](modeling_bit.py_docs.md)

### `hidden_sizes`

Occurrences: 4

Context: ... enumerate(             zip(config.depths, config.hidden_sizes, layer_dropouts)         ):             # Get the...

[View in documentation](modeling_bit.py_docs.md)

### `hidden_state`

Occurrences: 23

Context: ...one         self.eps = eps      def forward(self, hidden_state):         if self.pad is not None:             hi...

[View in documentation](modeling_bit.py_docs.md)

### `hidden_states`

Occurrences: 55

Context: ...  self.pad = nn.Identity()      def forward(self, hidden_states):         hidden_states = self.pad(hidden_states)...

[View in documentation](modeling_bit.py_docs.md)

### `hidden_states_preact`

Occurrences: 3

Context: ...()      def forward(self, hidden_states):         hidden_states_preact = self.norm1(hidden_states)          # shortcut b...

[View in documentation](modeling_bit.py_docs.md)

### `in_channel`

Occurrences: 2

Context: ...     """      def __init__(         self,         in_channel,         out_channels,         kernel_size,      ...

[View in documentation](modeling_bit.py_docs.md)

### `in_channels`

Occurrences: 13

Context: ...f __init__(         self,         config,         in_channels,         out_channels=None,         bottle_ratio=...

[View in documentation](modeling_bit.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...rch from torch import Tensor, nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_bit.py_docs.md)

### `input_height`

Occurrences: 2

Context: ...f, input):         # Get width and height         input_height, input_width = input.size()[-2:]          # Compu...

[View in documentation](modeling_bit.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...nfig: BitConfig     base_model_prefix = "bit"     input_modalities = "image"     main_input_name = "pixel_values"   ...

[View in documentation](modeling_bit.py_docs.md)

### `input_width`

Occurrences: 2

Context: ...     # Get width and height         input_height, input_width = input.size()[-2:]          # Compute the paddin...

[View in documentation](modeling_bit.py_docs.md)

### `is_dynamic`

Occurrences: 2

Context: ...=False,         eps=1e-6,     ):         padding, is_dynamic = get_padding_value(padding, kernel_size, stride=...

[View in documentation](modeling_bit.py_docs.md)

### `is_first_layer`

Occurrences: 9

Context: ...    groups=1,         drop_path_rate=0.0,         is_first_layer=False,     ):         super().__init__()         ...

[View in documentation](modeling_bit.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...f isinstance(module, nn.Conv2d):             init.kaiming_normal_(module.weight, mode="fan_out", nonlinearity="relu...

[View in documentation](modeling_bit.py_docs.md)

### `kaiming_uniform_`

Occurrences: 1

Context: ...f isinstance(module, nn.Linear):             init.kaiming_uniform_(module.weight, a=math.sqrt(5))             if mod...

[View in documentation](modeling_bit.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_bit.py_docs.md)

### `kernel_size`

Occurrences: 33

Context: ...r(__name__)   def get_padding_value(padding=None, kernel_size=7, stride=1, dilation=1) -> tuple[tuple, bool]:  ...

[View in documentation](modeling_bit.py_docs.md)

### `last_hidden_state`

Occurrences: 8

Context: ...eturn BaseModelOutputWithNoAttention(             last_hidden_state=hidden_state,             hidden_states=hidden_st...

[View in documentation](modeling_bit.py_docs.md)

### `layer_cls`

Occurrences: 3

Context: ...if config.layer_type == "bottleneck":             layer_cls = BitBottleneckLayer         else:             la...

[View in documentation](modeling_bit.py_docs.md)

### `layer_dropout`

Occurrences: 8

Context: ...        depth,         bottle_ratio=0.25,         layer_dropout=None,     ):         super().__init__()          ...

[View in documentation](modeling_bit.py_docs.md)

### `layer_dropouts`

Occurrences: 2

Context: ... current_stride = 4         dilation = 1          layer_dropouts = [             x.tolist()             for x in t...

[View in documentation](modeling_bit.py_docs.md)

### `layer_idx`

Occurrences: 7

Context: ...        self.layers = nn.Sequential()         for layer_idx in range(depth):             # Get the current hy...

[View in documentation](modeling_bit.py_docs.md)

### `layer_type`

Occurrences: 3

Context: ...dding=(1, 1, 1, 1), value=0.0)          if config.layer_type != "preactivation":             self.norm = BitGr...

[View in documentation](modeling_bit.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modeling_bit.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...prefix = "bit"     input_modalities = "image"     main_input_name = "pixel_values"     _no_split_modules = ["BitEmb...

[View in documentation](modeling_bit.py_docs.md)

### `make_div`

Occurrences: 4

Context: ...> str:         return f"p={self.drop_prob}"   def make_div(value, divisor=8):     min_value = divisor     ne...

[View in documentation](modeling_bit.py_docs.md)

### `math`

Occurrences: 4

Context: ...one for ViT hybrid."""  import collections import math from typing import Optional  import numpy as np i...

[View in documentation](modeling_bit.py_docs.md)

### `mid_channels`

Occurrences: 7

Context: ...ut_channels = out_channels or in_channels         mid_channels = make_div(out_channels * bottle_ratio)          ...

[View in documentation](modeling_bit.py_docs.md)

### `mid_chs`

Occurrences: 7

Context: ...ut_channels = out_channels or in_channels         mid_chs = make_div(out_channels * bottle_ratio)          ...

[View in documentation](modeling_bit.py_docs.md)

### `min_value`

Occurrences: 2

Context: ...drop_prob}"   def make_div(value, divisor=8):     min_value = divisor     new_value = max(min_value, int(valu...

[View in documentation](modeling_bit.py_docs.md)

### `modeling_beit`

Occurrences: 1

Context: ...n output   # Copied from transformers.models.beit.modeling_beit.BeitDropPath with Beit->Bit class BitDropPath(nn....

[View in documentation](modeling_bit.py_docs.md)

### `modeling_convnext`

Occurrences: 1

Context: ...ding   # Copied from transformers.models.convnext.modeling_convnext.drop_path def drop_path(input: torch.Tensor, drop...

[View in documentation](modeling_bit.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_outputs import (     BackboneOutput,     BaseModelOutputW...

[View in documentation](modeling_bit.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...  ImageClassifierOutputWithNoAttention, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_bit.py_docs.md)

### `new_value`

Occurrences: 4

Context: ...iv(value, divisor=8):     min_value = divisor     new_value = max(min_value, int(value + divisor / 2) // divi...

[View in documentation](modeling_bit.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ..._no_split_modules = ["BitEmbeddings"]      @torch.no_grad()     def _init_weights(self, module):         if...

[View in documentation](modeling_bit.py_docs.md)

### `num_channels`

Occurrences: 15

Context: ...function.     """      def __init__(self, config, num_channels, eps=1e-5, affine=True, apply_activation=True):  ...

[View in documentation](modeling_bit.py_docs.md)

### `num_features`

Occurrences: 1

Context: ...         self.bit = BitModel(config)         self.num_features = [config.embedding_size] + config.hidden_sizes  ...

[View in documentation](modeling_bit.py_docs.md)

### `num_groups`

Occurrences: 2

Context: ...activation=True):         super().__init__(config.num_groups, num_channels, eps=eps, affine=affine)         if...

[View in documentation](modeling_bit.py_docs.md)

### `num_labels`

Occurrences: 6

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.bit = BitModel(c...

[View in documentation](modeling_bit.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...s import math from typing import Optional  import numpy as np import torch from torch import Tensor, nn  ...

[View in documentation](modeling_bit.py_docs.md)

### `out_channels`

Occurrences: 27

Context: ...init__(         self,         in_channel,         out_channels,         kernel_size,         stride=1,         p...

[View in documentation](modeling_bit.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...e(self.stage_names):             if stage in self.out_features:                 feature_maps += (hidden_states[i...

[View in documentation](modeling_bit.py_docs.md)

### `output_hidden_states`

Occurrences: 22

Context: ... def forward(         self, hidden_state: Tensor, output_hidden_states: bool = False, return_dict: bool = True     ) -> ...

[View in documentation](modeling_bit.py_docs.md)

### `output_stride`

Occurrences: 1

Context: ...x == 0 else 2         if current_stride >= config.output_stride:             dilation *= stride             strid...

[View in documentation](modeling_bit.py_docs.md)

### `padding_height`

Occurrences: 5

Context: ...2:]          # Compute the padding values         padding_height = self.compute_padding(input_height, self.kernel_...

[View in documentation](modeling_bit.py_docs.md)

### `padding_value`

Occurrences: 2

Context: ... ceil_mode=False,         padding=(0, 0),         padding_value=0,         use_dynamic_padding=True,     ):      ...

[View in documentation](modeling_bit.py_docs.md)

### `padding_width`

Occurrences: 5

Context: ...ize[0], self.stride[0], self.dilation[0])         padding_width = self.compute_padding(input_width, self.kernel_s...

[View in documentation](modeling_bit.py_docs.md)

### `pixel_values`

Occurrences: 10

Context: ...nels = config.num_channels      def forward(self, pixel_values: Tensor) -> Tensor:         num_channels = pixel_...

[View in documentation](modeling_bit.py_docs.md)

### `pooled_output`

Occurrences: 5

Context: ...den_state = self.norm(last_hidden_state)          pooled_output = self.pooler(last_hidden_state)          if not ...

[View in documentation](modeling_bit.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ... last_hidden_state=last_hidden_state,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_bit.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_bit.py_docs.md)

### `prev_chs`

Occurrences: 6

Context: ...er_cls = BitPreActivationBottleneckLayer          prev_chs = in_channels         self.layers = nn.Sequential...

[View in documentation](modeling_bit.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_bit.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_bit.py_docs.md)

### `reset_parameters`

Occurrences: 1

Context: ..., nonlinearity="relu")         # copied from the `reset_parameters` method of `class Linear(Module)` in `torch`.    ...

[View in documentation](modeling_bit.py_docs.md)

### `reshape_as`

Occurrences: 1

Context: ...aining=True, momentum=0.0, eps=self.eps         ).reshape_as(self.weight)         hidden_state = nn.functional...

[View in documentation](modeling_bit.py_docs.md)

### `return_dict`

Occurrences: 23

Context: ...tate: Tensor, output_hidden_states: bool = False, return_dict: bool = True     ) -> BaseModelOutputWithNoAttent...

[View in documentation](modeling_bit.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...e/bit-50")          >>> inputs = processor(image, return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modeling_bit.py_docs.md)

### `stage_idx`

Occurrences: 5

Context: ...hs))).split(config.depths)         ]          for stage_idx, (current_depth, current_hidden_size, layer_dropo...

[View in documentation](modeling_bit.py_docs.md)

### `stage_module`

Occurrences: 2

Context: ...() if output_hidden_states else None          for stage_module in self.stages:             if output_hidden_stat...

[View in documentation](modeling_bit.py_docs.md)

### `stage_names`

Occurrences: 1

Context: ...aps = ()         for idx, stage in enumerate(self.stage_names):             if stage in self.out_features:     ...

[View in documentation](modeling_bit.py_docs.md)

### `torch`

Occurrences: 15

Context: ...typing import Optional  import numpy as np import torch from torch import Tensor, nn  from ... import ini...

[View in documentation](modeling_bit.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...edding)          return embedding   # Copied from transformers.models.convnext.modeling_convnext.drop_path def d...

[View in documentation](modeling_bit.py_docs.md)

### `transformers.models.beit.modeling_beit.BeitDropPath`

Occurrences: 1

Context: ...* random_tensor     return output   # Copied from transformers.models.beit.modeling_beit.BeitDropPath with Beit->Bit class BitDropPath(nn.Module):     ...

[View in documentation](modeling_bit.py_docs.md)

### `transformers.models.convnext.modeling_convnext.drop_path`

Occurrences: 1

Context: ...edding)          return embedding   # Copied from transformers.models.convnext.modeling_convnext.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_bit.py_docs.md)

### `typing`

Occurrences: 1

Context: ...T hybrid."""  import collections import math from typing import Optional  import numpy as np import torch ...

[View in documentation](modeling_bit.py_docs.md)

### `use_dynamic_padding`

Occurrences: 3

Context: ... padding=(0, 0),         padding_value=0,         use_dynamic_padding=True,     ):         kernel_size = kernel_size if...

[View in documentation](modeling_bit.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          embedding_output = self.embedder(pixel_v...

[View in documentation](modeling_bit.py_docs.md)

### `width_factor`

Occurrences: 1

Context: ..._channels = make_div(current_hidden_size * config.width_factor)         stride = 1 if stage_idx == 0 else 2     ...

[View in documentation](modeling_bit.py_docs.md)

