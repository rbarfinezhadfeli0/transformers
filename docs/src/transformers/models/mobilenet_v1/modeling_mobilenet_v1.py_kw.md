# Keywords: modeling_mobilenet_v1.py

**File**: `src/transformers/models/mobilenet_v1/modeling_mobilenet_v1.py`
**Keywords extracted**: 83

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ... from torch import nn  from ...activations import ACT2FN from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `BaseModelOutputWithPoolingAndNoAttention`

Occurrences: 3

Context: ...ons import ACT2FN from ...modeling_outputs import BaseModelOutputWithPoolingAndNoAttention, ImageClassifierOutputWithNoAttention from ...mod...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... coding=utf-8 # Copyright 2022 Apple Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `ImageClassifierOutputWithNoAttention`

Occurrences: 3

Context: ... import BaseModelOutputWithPoolingAndNoAttention, ImageClassifierOutputWithNoAttention from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...ayer on top of the pooled features), e.g. for     ImageNet.     """ ) class MobileNetV1ForImageClassificatio...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...NoAttention]:         r"""         labels (`torch.LongTensor` of shape `(batch_size,)`, *optional*):          ...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `MobileNetV1Config`

Occurrences: 5

Context: ..., logging from .configuration_mobilenet_v1 import MobileNetV1Config   logger = logging.get_logger(__name__)   def app...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `MobileNetV1ConvLayer`

Occurrences: 4

Context: ...l.pad(features, padding, "constant", 0.0)   class MobileNetV1ConvLayer(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `MobileNetV1ForImageClassification`

Occurrences: 2

Context: ...features), e.g. for     ImageNet.     """ ) class MobileNetV1ForImageClassification(MobileNetV1PreTrainedModel):     def __init__(sel...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `MobileNetV1Model`

Occurrences: 3

Context: ...   _no_split_modules = []   @auto_docstring class MobileNetV1Model(MobileNetV1PreTrainedModel):     def __init__(sel...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `MobileNetV1PreTrainedModel`

Occurrences: 4

Context: ...)         return features   @auto_docstring class MobileNetV1PreTrainedModel(PreTrainedModel):     config: MobileNetV1Config  ...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ... 2, 1, 1, 1, 1, 1, 2, 1]          self.layer = nn.ModuleList()         for i in range(13):             in_chan...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `Optional`

Occurrences: 12

Context: ...PyTorch MobileNetV1 model."""  from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...tputWithNoAttention from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch MobileNetV1 model."""  from typing import Optiona...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `TensorFlow`

Occurrences: 1

Context: ...er: nn.Conv2d) -> torch.Tensor:     """     Apply TensorFlow-style "SAME" padding to a convolution layer. See ...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...  if in_channels % groups != 0:             raise ValueError(f"Input channels ({in_channels}) are not divisibl...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...   class MobileNetV1ConvLayer(nn.Module):     def __init__(         self,         config: MobileNetV1Config,...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `add_pooling_layer`

Occurrences: 3

Context: ...    def __init__(self, config: MobileNetV1Config, add_pooling_layer: bool = True):         r"""         add_pooling_l...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...en_states = self.conv_stem(pixel_values)          all_hidden_states = () if output_hidden_states else None          f...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `api_docs`

Occurrences: 1

Context: ... See the notes at:     https://www.tensorflow.org/api_docs/python/tf/nn#notes_on_padding_2     """     in_he...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `apply_tf_padding`

Occurrences: 2

Context: ...fig   logger = logging.get_logger(__name__)   def apply_tf_padding(features: torch.Tensor, conv_layer: nn.Conv2d) ->...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from .configuration_mobilenet_v1 import ...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...eTrainedModel):     config: MobileNetV1Config     base_model_prefix = "mobilenet_v1"     main_input_name = "pixel_val...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ..."""         labels (`torch.LongTensor` of shape `(batch_size,)`, *optional*):             Labels for computing...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `classifier_dropout_prob`

Occurrences: 1

Context: ...ier head         self.dropout = nn.Dropout(config.classifier_dropout_prob, inplace=True)         self.classifier = nn.Linea...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `conv_layer`

Occurrences: 3

Context: ..._)   def apply_tf_padding(features: torch.Tensor, conv_layer: nn.Conv2d) -> torch.Tensor:     """     Apply Te...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `conv_stem`

Occurrences: 2

Context: ...epth_multiplier), config.min_depth)          self.conv_stem = MobileNetV1ConvLayer(             config,      ...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...l_hidden_states,         )   @auto_docstring(     custom_intro="""     MobileNetV1 model with an image classific...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `depth_multiplier`

Occurrences: 2

Context: ... 32         out_channels = max(int(depth * config.depth_multiplier), config.min_depth)          self.conv_stem = Mob...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `forward`

Occurrences: 3

Context: ...else:             self.activation = None      def forward(self, features: torch.Tensor) -> torch.Tensor:   ...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...et_v1 import MobileNetV1Config   logger = logging.get_logger(__name__)   def apply_tf_padding(features: torch....

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...se_activation]             elif isinstance(config.hidden_act, str):                 self.activation = ACT2FN[c...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `hidden_states`

Occurrences: 8

Context: ...rror("You have to specify pixel_values")          hidden_states = self.conv_stem(pixel_values)          all_hidde...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `in_channels`

Occurrences: 13

Context: ... self,         config: MobileNetV1Config,         in_channels: int,         out_channels: int,         kernel_s...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `in_height`

Occurrences: 3

Context: ..._docs/python/tf/nn#notes_on_padding_2     """     in_height, in_width = features.shape[-2:]     stride_height...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `in_width`

Occurrences: 3

Context: ...n/tf/nn#notes_on_padding_2     """     in_height, in_width = features.shape[-2:]     stride_height, stride_w...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...enet_v1"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = F...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `kernel_height`

Occurrences: 3

Context: ...ride_height, stride_width = conv_layer.stride     kernel_height, kernel_width = conv_layer.kernel_size      if in...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `kernel_size`

Occurrences: 8

Context: ...ride     kernel_height, kernel_width = conv_layer.kernel_size      if in_height % stride_height == 0:         p...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `kernel_width`

Occurrences: 3

Context: ...ride_width = conv_layer.stride     kernel_height, kernel_width = conv_layer.kernel_size      if in_height % stri...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `last_hidden_size`

Occurrences: 2

Context: ....mobilenet_v1 = MobileNetV1Model(config)          last_hidden_size = self.mobilenet_v1.layer[-1].convolution.out_cha...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...s = all_hidden_states + (hidden_states,)          last_hidden_state = hidden_states          if self.pooler is not No...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...if output_hidden_states else None          for i, layer_module in enumerate(self.layer):             hidden_stat...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ...features=out_channels,                 eps=config.layer_norm_eps,                 momentum=0.9997,                ...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...Config     base_model_prefix = "mobilenet_v1"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `min_depth`

Occurrences: 2

Context: ... max(int(depth * config.depth_multiplier), config.min_depth)          self.conv_stem = MobileNetV1ConvLayer( ...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...ort nn  from ...activations import ACT2FN from ...modeling_outputs import BaseModelOutputWithPoolingAndNoAttention, ...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ion, ImageClassifierOutputWithNoAttention from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...           config,             in_channels=config.num_channels,             out_channels=out_channels,          ...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `num_features`

Occurrences: 1

Context: ...f.normalization = nn.BatchNorm2d(                 num_features=out_channels,                 eps=config.layer_no...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...e:         super().__init__(config)          self.num_labels = config.num_labels         self.mobilenet_v1 = M...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `out_channels`

Occurrences: 15

Context: ...ileNetV1Config,         in_channels: int,         out_channels: int,         kernel_size: int,         stride: O...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `output_hidden_states`

Occurrences: 10

Context: ...el_values: Optional[torch.Tensor] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `pad_along_height`

Occurrences: 4

Context: ...e      if in_height % stride_height == 0:         pad_along_height = max(kernel_height - stride_height, 0)     else:...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `pad_along_width`

Occurrences: 4

Context: ... 0)      if in_width % stride_width == 0:         pad_along_width = max(kernel_width - stride_width, 0)     else:  ...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `pad_bottom`

Occurrences: 2

Context: ... pad_left     pad_top = pad_along_height // 2     pad_bottom = pad_along_height - pad_top      padding = (pad_...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `pad_left`

Occurrences: 3

Context: ...kernel_width - (in_width % stride_width), 0)      pad_left = pad_along_width // 2     pad_right = pad_along_...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ...dth), 0)      pad_left = pad_along_width // 2     pad_right = pad_along_width - pad_left     pad_top = pad_al...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `pad_top`

Occurrences: 3

Context: ... 2     pad_right = pad_along_width - pad_left     pad_top = pad_along_height // 2     pad_bottom = pad_alon...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `padding_mode`

Occurrences: 1

Context: ...groups=groups,             bias=bias,             padding_mode="zeros",         )          if use_normalization:...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `pixel_values`

Occurrences: 7

Context: ...el_prefix = "mobilenet_v1"     main_input_name = "pixel_values"     input_modalities = "image"     supports_grad...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `pooled_output`

Occurrences: 6

Context: ...          if self.pooler is not None:             pooled_output = torch.flatten(self.pooler(last_hidden_state), s...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ... last_hidden_state=last_hidden_state,             pooler_output=pooled_output,             hidden_states=all_hidd...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `return_dict`

Occurrences: 13

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple, Bas...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `start_dim`

Occurrences: 1

Context: ...t = torch.flatten(self.pooler(last_hidden_state), start_dim=1)         else:             pooled_output = None...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `stride_height`

Occurrences: 4

Context: ...    in_height, in_width = features.shape[-2:]     stride_height, stride_width = conv_layer.stride     kernel_heig...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `stride_width`

Occurrences: 4

Context: ...in_width = features.shape[-2:]     stride_height, stride_width = conv_layer.stride     kernel_height, kernel_wid...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = False     _no_split_modules = []   @auto_docstr...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `tf_padding`

Occurrences: 2

Context: ...{groups} groups.")          padding = 0 if config.tf_padding else int((kernel_size - 1) / 2)          self.con...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `torch`

Occurrences: 11

Context: ...l."""  from typing import Optional, Union  import torch from torch import nn  from ...activations import ...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `track_running_stats`

Occurrences: 1

Context: ...997,                 affine=True,                 track_running_stats=True,             )         else:             sel...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `typing`

Occurrences: 1

Context: ...e License. """PyTorch MobileNetV1 model."""  from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `use_activation`

Occurrences: 4

Context: ...use_normalization: Optional[bool] = True,         use_activation: Optional[Union[bool, str]] = True,     ) -> None...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `use_normalization`

Occurrences: 2

Context: ...nal[int] = 1,         bias: bool = False,         use_normalization: Optional[bool] = True,         use_activation: O...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if pixel_values is None:             rai...

[View in documentation](modeling_mobilenet_v1.py_docs.md)

