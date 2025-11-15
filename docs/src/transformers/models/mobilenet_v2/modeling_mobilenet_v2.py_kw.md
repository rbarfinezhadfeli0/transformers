# Keywords: modeling_mobilenet_v2.py

**File**: `src/transformers/models/mobilenet_v2/modeling_mobilenet_v2.py`
**Keywords extracted**: 131

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...port CrossEntropyLoss  from ...activations import ACT2FN from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoImageProcessor, MobileNetV2ForSemanticSegmentation         >>> f...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `BaseModelOutputWithPoolingAndNoAttention`

Occurrences: 3

Context: ...port ACT2FN from ...modeling_outputs import (     BaseModelOutputWithPoolingAndNoAttention,     ImageClassifierOutputWithNoAttention,     Se...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss  from ...activations import ACT2FN from ...modeli...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... coding=utf-8 # Copyright 2022 Apple Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `Image`

Occurrences: 3

Context: ...er with Atrous Separable Convolution for Semantic Image     Segmentation" https://huggingface.co/papers/1...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `ImageClassifierOutputWithNoAttention`

Occurrences: 3

Context: ...    BaseModelOutputWithPoolingAndNoAttention,     ImageClassifierOutputWithNoAttention,     SemanticSegmenterOutput, ) from ...modeling_...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...ayer on top of the pooled features), e.g. for     ImageNet.     """ ) class MobileNetV2ForImageClassificatio...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...NoAttention]:         r"""         labels (`torch.LongTensor` of shape `(batch_size,)`, *optional*):          ...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `MobileNetV2Config`

Occurrences: 10

Context: ..., logging from .configuration_mobilenet_v2 import MobileNetV2Config   logger = logging.get_logger(__name__)   def mak...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `MobileNetV2ConvLayer`

Occurrences: 13

Context: ...l.pad(features, padding, "constant", 0.0)   class MobileNetV2ConvLayer(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `MobileNetV2DeepLabV3Plus`

Occurrences: 2

Context: ...n_states=outputs.hidden_states,         )   class MobileNetV2DeepLabV3Plus(nn.Module):     """     The neural network from t...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `MobileNetV2ForImageClassification`

Occurrences: 2

Context: ...features), e.g. for     ImageNet.     """ ) class MobileNetV2ForImageClassification(MobileNetV2PreTrainedModel):     def __init__(sel...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `MobileNetV2ForSemanticSegmentation`

Occurrences: 4

Context: ...head on top, e.g. for Pascal VOC.     """ ) class MobileNetV2ForSemanticSegmentation(MobileNetV2PreTrainedModel):     def __init__(sel...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `MobileNetV2InvertedResidual`

Occurrences: 2

Context: ...ivation(features)         return features   class MobileNetV2InvertedResidual(nn.Module):     def __init__(         self, confi...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `MobileNetV2Model`

Occurrences: 4

Context: ...   _no_split_modules = []   @auto_docstring class MobileNetV2Model(MobileNetV2PreTrainedModel):     def __init__(sel...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `MobileNetV2PreTrainedModel`

Occurrences: 5

Context: ...)         return features   @auto_docstring class MobileNetV2PreTrainedModel(PreTrainedModel):     config: MobileNetV2Config  ...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `MobileNetV2Stem`

Occurrences: 2

Context: ...atures if self.use_residual else features   class MobileNetV2Stem(nn.Module):     def __init__(self, config: Mobile...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...e 2         dilation = 1          self.layer = nn.ModuleList()         for i in range(16):             # Keep ...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `Optional`

Occurrences: 14

Context: ...PyTorch MobileNetV2 model."""  from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...cSegmenterOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch MobileNetV2 model."""  from typing import Optiona...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `SemanticSegmenterOutput`

Occurrences: 3

Context: ...on,     ImageClassifierOutputWithNoAttention,     SemanticSegmenterOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `TensorFlow`

Occurrences: 1

Context: ...er: nn.Conv2d) -> torch.Tensor:     """     Apply TensorFlow-style "SAME" padding to a convolution layer. See ...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...  if in_channels % groups != 0:             raise ValueError(f"Input channels ({in_channels}) are not divisibl...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `__init__`

Occurrences: 14

Context: ...   class MobileNetV2ConvLayer(nn.Module):     def __init__(         self,         config: MobileNetV2Config,...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `add_pooling_layer`

Occurrences: 4

Context: ...    def __init__(self, config: MobileNetV2Config, add_pooling_layer: bool = True):         r"""         add_pooling_l...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `align_corners`

Occurrences: 2

Context: ...eatures_pool, size=spatial_size, mode="bilinear", align_corners=True         )          features_aspp = self.conv...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...en_states = self.conv_stem(pixel_values)          all_hidden_states = () if output_hidden_states else None          f...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `api_docs`

Occurrences: 1

Context: ... See the notes at:     https://www.tensorflow.org/api_docs/python/tf/nn#notes_on_padding_2     """     in_he...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `apply_depth_multiplier`

Occurrences: 6

Context: ..._value += divisor     return int(new_value)   def apply_depth_multiplier(config: MobileNetV2Config, channels: int) -> int:...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `apply_tf_padding`

Occurrences: 2

Context: ...onfig.depth_divisible_by, config.min_depth)   def apply_tf_padding(features: torch.Tensor, conv_layer: nn.Conv2d) ->...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from .configuration_mobilenet_v2 import ...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `avg_pool`

Occurrences: 2

Context: ...-> None:         super().__init__()          self.avg_pool = nn.AdaptiveAvgPool2d(output_size=1)          se...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...eTrainedModel):     config: MobileNetV2Config     base_model_prefix = "mobilenet_v2"     main_input_name = "pixel_val...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ..."""         labels (`torch.LongTensor` of shape `(batch_size,)`, *optional*):             Labels for computing...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `classifier_dropout_prob`

Occurrences: 2

Context: ...ier head         self.dropout = nn.Dropout(config.classifier_dropout_prob, inplace=True)         self.classifier = nn.Linea...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `conv_aspp`

Occurrences: 2

Context: ...     layer_norm_eps=1e-5,         )          self.conv_aspp = MobileNetV2ConvLayer(             config,      ...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `conv_layer`

Occurrences: 4

Context: ...h)   def apply_tf_padding(features: torch.Tensor, conv_layer: nn.Conv2d) -> torch.Tensor:     """     Apply Te...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `conv_pool`

Occurrences: 2

Context: ...nn.AdaptiveAvgPool2d(output_size=1)          self.conv_pool = MobileNetV2ConvLayer(             config,      ...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `conv_projection`

Occurrences: 2

Context: ...     layer_norm_eps=1e-5,         )          self.conv_projection = MobileNetV2ConvLayer(             config,      ...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `conv_stem`

Occurrences: 2

Context: ...1, 2, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1]          self.conv_stem = MobileNetV2Stem(             config,           ...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `current_stride`

Occurrences: 3

Context: ...     out_channels=channels[0],         )          current_stride = 2  # first conv layer has stride 2         dila...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...l_hidden_states,         )   @auto_docstring(     custom_intro="""     MobileNetV2 model with an image classific...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `depth_divisible_by`

Occurrences: 2

Context: ...ound(channels * config.depth_multiplier)), config.depth_divisible_by, config.min_depth)   def apply_tf_padding(feature...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `depth_multiplier`

Occurrences: 2

Context: ...return make_divisible(int(round(channels * config.depth_multiplier)), config.depth_divisible_by, config.min_depth)  ...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `dilation_height`

Occurrences: 3

Context: ...height, kernel_width = conv_layer.kernel_size     dilation_height, dilation_width = conv_layer.dilation      if in_...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `dilation_width`

Occurrences: 3

Context: ...dth = conv_layer.kernel_size     dilation_height, dilation_width = conv_layer.dilation      if in_height % stride_...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `encoder_hidden_states`

Occurrences: 2

Context: ...      return_dict=return_dict,         )          encoder_hidden_states = outputs.hidden_states if return_dict else outpu...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `expand_ratio`

Occurrences: 1

Context: ...sible(             int(round(in_channels * config.expand_ratio)), config.depth_divisible_by, config.min_depth   ...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `expanded_channels`

Occurrences: 15

Context: ...   ) -> None:         super().__init__()          expanded_channels = make_divisible(             int(round(in_channe...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `features_aspp`

Occurrences: 2

Context: ..."bilinear", align_corners=True         )          features_aspp = self.conv_aspp(features)          features = to...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `features_pool`

Occurrences: 6

Context: ...      spatial_size = features.shape[-2:]          features_pool = self.avg_pool(features)         features_pool =...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `finegrained_output`

Occurrences: 1

Context: ...               )             )          if config.finegrained_output and config.depth_multiplier < 1.0:             ou...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `first_conv`

Occurrences: 2

Context: ...mpute the number of output channels.         self.first_conv = MobileNetV2ConvLayer(             config,      ...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `first_layer_is_expansion`

Occurrences: 1

Context: ...           stride=2,         )          if config.first_layer_is_expansion:             self.expand_1x1 = None         else:...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `forward`

Occurrences: 7

Context: ...else:             self.activation = None      def forward(self, features: torch.Tensor) -> torch.Tensor:   ...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("google/deeplabv3_mobilenet_v2_1.0_513")         ...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...et_v2 import MobileNetV2Config   logger = logging.get_logger(__name__)   def make_divisible(value: int, diviso...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...se_activation]             elif isinstance(config.hidden_act, str):                 self.activation = ACT2FN[c...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `hidden_states`

Occurrences: 11

Context: ...rror("You have to specify pixel_values")          hidden_states = self.conv_stem(pixel_values)          all_hidde...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...        )             loss_fct = CrossEntropyLoss(ignore_index=self.config.semantic_loss_ignore_index)          ...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...(requests.get(url, stream=True).raw)          >>> image_processor = AutoImageProcessor.from_pretrained("google/deep...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `in_channels`

Occurrences: 25

Context: ... self,         config: MobileNetV2Config,         in_channels: int,         out_channels: int,         kernel_s...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `in_height`

Occurrences: 3

Context: ..._docs/python/tf/nn#notes_on_padding_2     """     in_height = int(features.shape[-2])     in_width = int(feat...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `in_width`

Occurrences: 3

Context: ...  """     in_height = int(features.shape[-2])     in_width = int(features.shape[-1])     stride_height, stri...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...enet_v2"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = F...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `kernel_height`

Occurrences: 3

Context: ...ride_height, stride_width = conv_layer.stride     kernel_height, kernel_width = conv_layer.kernel_size     dilati...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `kernel_size`

Occurrences: 17

Context: ...ride     kernel_height, kernel_width = conv_layer.kernel_size     dilation_height, dilation_width = conv_layer....

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `kernel_width`

Occurrences: 3

Context: ...ride_width = conv_layer.stride     kernel_height, kernel_width = conv_layer.kernel_size     dilation_height, dil...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `last_hidden_size`

Occurrences: 2

Context: ....mobilenet_v2 = MobileNetV2Model(config)          last_hidden_size = self.mobilenet_v2.conv_1x1.convolution.out_chan...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...s = all_hidden_states + (hidden_states,)          last_hidden_state = self.conv_1x1(hidden_states)          if self.p...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `layer_dilation`

Occurrences: 3

Context: ...                 layer_stride = 1                 layer_dilation = dilation                 dilation *= strides[i]...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...if output_hidden_states else None          for i, layer_module in enumerate(self.layer):             hidden_stat...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `layer_norm_eps`

Occurrences: 7

Context: ... use_activation: Union[bool, str] = True,         layer_norm_eps: Optional[float] = None,     ) -> None:         s...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `layer_stride`

Occurrences: 4

Context: ...t_stride == config.output_stride:                 layer_stride = 1                 layer_dilation = dilation    ...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...r", align_corners=False             )             loss_fct = CrossEntropyLoss(ignore_index=self.config.seman...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...Config     base_model_prefix = "mobilenet_v2"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `make_divisible`

Occurrences: 3

Context: ...fig   logger = logging.get_logger(__name__)   def make_divisible(value: int, divisor: int = 8, min_value: Optional...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `min_depth`

Occurrences: 2

Context: ...h_multiplier)), config.depth_divisible_by, config.min_depth)   def apply_tf_padding(features: torch.Tensor, c...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `min_value`

Occurrences: 4

Context: ... def make_divisible(value: int, divisor: int = 8, min_value: Optional[int] = None) -> int:     """     Ensure...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...pyLoss  from ...activations import ACT2FN from ...modeling_outputs import (     BaseModelOutputWithPoolingAndNoAtten...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...Attention,     SemanticSegmenterOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `new_value`

Occurrences: 4

Context: ...in_value is None:         min_value = divisor     new_value = max(min_value, int(value + divisor / 2) // divi...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...age, return_tensors="pt")          >>> with torch.no_grad():         ...     outputs = model(**inputs)     ...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...           config,             in_channels=config.num_channels,             expanded_channels=apply_depth_multip...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `num_features`

Occurrences: 1

Context: ...f.normalization = nn.BatchNorm2d(                 num_features=out_channels,                 eps=config.layer_no...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `num_labels`

Occurrences: 14

Context: ...e:         super().__init__(config)          self.num_labels = config.num_labels         self.mobilenet_v2 = M...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `out_channels`

Occurrences: 26

Context: ...ileNetV2Config,         in_channels: int,         out_channels: int,         kernel_size: int,         stride: i...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `output_channels`

Occurrences: 3

Context: ...ut and config.depth_multiplier < 1.0:             output_channels = 1280         else:             output_channels ...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `output_hidden_states`

Occurrences: 18

Context: ...el_values: Optional[torch.Tensor] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `output_size`

Occurrences: 1

Context: ..._()          self.avg_pool = nn.AdaptiveAvgPool2d(output_size=1)          self.conv_pool = MobileNetV2ConvLayer...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `output_stride`

Occurrences: 1

Context: ...volution?             if current_stride == config.output_stride:                 layer_stride = 1                ...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `pad_along_height`

Occurrences: 4

Context: ...n      if in_height % stride_height == 0:         pad_along_height = max(kernel_height - stride_height, 0)     else:...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `pad_along_width`

Occurrences: 4

Context: ... 0)      if in_width % stride_width == 0:         pad_along_width = max(kernel_width - stride_width, 0)     else:  ...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `pad_bottom`

Occurrences: 2

Context: ... pad_left     pad_top = pad_along_height // 2     pad_bottom = pad_along_height - pad_top      padding = (    ...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `pad_left`

Occurrences: 3

Context: ...kernel_width - (in_width % stride_width), 0)      pad_left = pad_along_width // 2     pad_right = pad_along_...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ...dth), 0)      pad_left = pad_along_width // 2     pad_right = pad_along_width - pad_left     pad_top = pad_al...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `pad_top`

Occurrences: 3

Context: ... 2     pad_right = pad_along_width - pad_left     pad_top = pad_along_height // 2     pad_bottom = pad_alon...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `padding_mode`

Occurrences: 1

Context: ...groups=groups,             bias=bias,             padding_mode="zeros",         )          if use_normalization:...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `pixel_values`

Occurrences: 9

Context: ...el_prefix = "mobilenet_v2"     main_input_name = "pixel_values"     input_modalities = "image"     supports_grad...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `pooled_output`

Occurrences: 6

Context: ...          if self.pooler is not None:             pooled_output = torch.flatten(self.pooler(last_hidden_state), s...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ... last_hidden_state=last_hidden_state,             pooler_output=pooled_output,             hidden_states=all_hidd...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `return_dict`

Occurrences: 21

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple, Bas...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...       >>> inputs = image_processor(images=image, return_tensors="pt")          >>> with torch.no_grad():         ...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `segmentation_head`

Occurrences: 2

Context: ...del(config, add_pooling_layer=False)         self.segmentation_head = MobileNetV2DeepLabV3Plus(config)          # Ini...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `semantic_loss_ignore_index`

Occurrences: 1

Context: ...s_fct = CrossEntropyLoss(ignore_index=self.config.semantic_loss_ignore_index)             loss = loss_fct(upsampled_logits, la...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `spatial_size`

Occurrences: 2

Context: ... features: torch.Tensor) -> torch.Tensor:         spatial_size = features.shape[-2:]          features_pool = se...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `start_dim`

Occurrences: 1

Context: ...t = torch.flatten(self.pooler(last_hidden_state), start_dim=1)         else:             pooled_output = None...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `stride_height`

Occurrences: 4

Context: ...e[-2])     in_width = int(features.shape[-1])     stride_height, stride_width = conv_layer.stride     kernel_heig...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `stride_width`

Occurrences: 4

Context: ...idth = int(features.shape[-1])     stride_height, stride_width = conv_layer.stride     kernel_height, kernel_wid...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = False     _no_split_modules = []   @auto_docstr...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `tf_padding`

Occurrences: 2

Context: ...{groups} groups.")          padding = 0 if config.tf_padding else int((kernel_size - 1) / 2) * dilation       ...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `torch`

Occurrences: 23

Context: ...l."""  from typing import Optional, Union  import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import CrossEntropyLoss  from ...activations impo...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `track_running_stats`

Occurrences: 1

Context: ...997,                 affine=True,                 track_running_stats=True,             )         else:             sel...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...    Examples:          ```python         >>> from transformers import AutoImageProcessor, MobileNetV2ForSemantic...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...e License. """PyTorch MobileNetV2 model."""  from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `upsampled_logits`

Occurrences: 2

Context: ...e logits to the images' original size             upsampled_logits = nn.functional.interpolate(                 logi...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `use_activation`

Occurrences: 10

Context: ...,         use_normalization: bool = True,         use_activation: Union[bool, str] = True,         layer_norm_eps:...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `use_normalization`

Occurrences: 6

Context: ... bool = False,         dilation: int = 1,         use_normalization: bool = True,         use_activation: Union[bool,...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `use_residual`

Occurrences: 2

Context: ...eError(f"Invalid stride {stride}.")          self.use_residual = (stride == 1) and (in_channels == out_channels)...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if pixel_values is None:             rai...

[View in documentation](modeling_mobilenet_v2.py_docs.md)

