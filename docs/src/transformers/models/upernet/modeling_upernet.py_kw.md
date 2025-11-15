# Keywords: modeling_upernet.py

**File**: `src/transformers/models/upernet/modeling_upernet.py`
**Keywords extracted**: 105

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoImageProcessor, UperNetForSemanticSegmentation         >>> from ...

[View in documentation](modeling_upernet.py_docs.md)

### `BatchNorm`

Occurrences: 1

Context: ... which are commonly used with a norm layer (e.g., BatchNorm) and activation layer (e.g., ReLU).     """      ...

[View in documentation](modeling_upernet.py_docs.md)

### `CityScapes`

Occurrences: 1

Context: ...k leveraging any vision backbone e.g. for ADE20k, CityScapes.     """ ) class UperNetForSemanticSegmentation(U...

[View in documentation](modeling_upernet.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss  from ...modeling_outputs import SemanticSegmente...

[View in documentation](modeling_upernet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_upernet.py_docs.md)

### `Image`

Occurrences: 2

Context: ...rSemanticSegmentation         >>> from PIL import Image         >>> from huggingface_hub import hf_hub_do...

[View in documentation](modeling_upernet.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...enterOutput]:         r"""         labels (`torch.LongTensor` of shape `(batch_size, height, width)`, *optiona...

[View in documentation](modeling_upernet.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...     # FPN Module         self.lateral_convs = nn.ModuleList()         self.fpn_convs = nn.ModuleList()       ...

[View in documentation](modeling_upernet.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...open-mmlab/mmsegmentation."""  from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_upernet.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...nticSegmenterOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring from ...utils...

[View in documentation](modeling_upernet.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch UperNet model. Based on OpenMMLab's implementatio...

[View in documentation](modeling_upernet.py_docs.md)

### `SemanticSegmenterOutput`

Occurrences: 3

Context: ...CrossEntropyLoss  from ...modeling_outputs import SemanticSegmenterOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_upernet.py_docs.md)

### `UperNet`

Occurrences: 2

Context: ...s and # limitations under the License. """PyTorch UperNet model. Based on OpenMMLab's implementation, found...

[View in documentation](modeling_upernet.py_docs.md)

### `UperNetConfig`

Occurrences: 2

Context: ... load_backbone from .configuration_upernet import UperNetConfig   class UperNetConvModule(nn.Module):     """    ...

[View in documentation](modeling_upernet.py_docs.md)

### `UperNetConvModule`

Occurrences: 9

Context: ...onfiguration_upernet import UperNetConfig   class UperNetConvModule(nn.Module):     """     A convolutional block tha...

[View in documentation](modeling_upernet.py_docs.md)

### `UperNetFCNHead`

Occurrences: 2

Context: ...classifier(output)          return output   class UperNetFCNHead(nn.Module):     """     Fully Convolution Network...

[View in documentation](modeling_upernet.py_docs.md)

### `UperNetForSemanticSegmentation`

Occurrences: 4

Context: ...bone e.g. for ADE20k, CityScapes.     """ ) class UperNetForSemanticSegmentation(UperNetPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_upernet.py_docs.md)

### `UperNetHead`

Occurrences: 2

Context: ...psampled_ppm_out)         return ppm_outs   class UperNetHead(nn.Module):     """     Unified Perceptual Parsin...

[View in documentation](modeling_upernet.py_docs.md)

### `UperNetPreTrainedModel`

Occurrences: 3

Context: ...ut)         return output   @auto_docstring class UperNetPreTrainedModel(PreTrainedModel):     config: UperNetConfig     m...

[View in documentation](modeling_upernet.py_docs.md)

### `UperNetPyramidPoolingBlock`

Occurrences: 2

Context: ...activation(output)          return output   class UperNetPyramidPoolingBlock(nn.Module):     def __init__(self, pool_scale: in...

[View in documentation](modeling_upernet.py_docs.md)

### `UperNetPyramidPoolingModule`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class UperNetPyramidPoolingModule(nn.Module):     """     Pyramid Pooling Module (P...

[View in documentation](modeling_upernet.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...nd self.config.num_labels == 1:             raise ValueError("The number of labels should be greater than one"...

[View in documentation](modeling_upernet.py_docs.md)

### `__init__`

Occurrences: 12

Context: ...d activation layer (e.g., ReLU).     """      def __init__(         self,         in_channels: int,         ...

[View in documentation](modeling_upernet.py_docs.md)

### `add_module`

Occurrences: 2

Context: ...layer in enumerate(self.layers):             self.add_module(str(i), layer)      def forward(self, input: torc...

[View in documentation](modeling_upernet.py_docs.md)

### `align_corners`

Occurrences: 16

Context: ... Channels after modules, before conv_seg.         align_corners (`bool`):             align_corners argument of F...

[View in documentation](modeling_upernet.py_docs.md)

### `auto_docstring`

Occurrences: 4

Context: ...utils import PreTrainedModel from ...utils import auto_docstring from ...utils.backbone_utils import load_backbone...

[View in documentation](modeling_upernet.py_docs.md)

### `auxiliary_channels`

Occurrences: 1

Context: ...channels         )         self.channels = config.auxiliary_channels         self.num_convs = config.auxiliary_num_con...

[View in documentation](modeling_upernet.py_docs.md)

### `auxiliary_concat_input`

Occurrences: 1

Context: ...iary_num_convs         self.concat_input = config.auxiliary_concat_input         self.in_index = in_index          conv_pa...

[View in documentation](modeling_upernet.py_docs.md)

### `auxiliary_head`

Occurrences: 3

Context: ... in_channels=self.backbone.channels)         self.auxiliary_head = (             UperNetFCNHead(config, in_channel...

[View in documentation](modeling_upernet.py_docs.md)

### `auxiliary_in_channels`

Occurrences: 2

Context: ...s = (             in_channels[in_index] if config.auxiliary_in_channels is None else config.auxiliary_in_channels        ...

[View in documentation](modeling_upernet.py_docs.md)

### `auxiliary_logits`

Occurrences: 6

Context: ...], mode="bilinear", align_corners=False)          auxiliary_logits = None         if self.auxiliary_head is not None...

[View in documentation](modeling_upernet.py_docs.md)

### `auxiliary_loss`

Occurrences: 2

Context: ... if auxiliary_logits is not None:                 auxiliary_loss = loss_fct(auxiliary_logits, labels)             ...

[View in documentation](modeling_upernet.py_docs.md)

### `auxiliary_loss_weight`

Occurrences: 1

Context: ...gits, labels)                 loss += self.config.auxiliary_loss_weight * auxiliary_loss          if not return_dict:    ...

[View in documentation](modeling_upernet.py_docs.md)

### `auxiliary_num_convs`

Occurrences: 1

Context: ...uxiliary_channels         self.num_convs = config.auxiliary_num_convs         self.concat_input = config.auxiliary_conc...

[View in documentation](modeling_upernet.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...from ...utils import auto_docstring from ...utils.backbone_utils import load_backbone from .configuration_upernet ...

[View in documentation](modeling_upernet.py_docs.md)

### `batch_norm`

Occurrences: 2

Context: ...        dilation=dilation,         )         self.batch_norm = nn.BatchNorm2d(out_channels)         self.activ...

[View in documentation](modeling_upernet.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ..."""         labels (`torch.LongTensor` of shape `(batch_size, height, width)`, *optional*):             Ground...

[View in documentation](modeling_upernet.py_docs.md)

### `concat_input`

Occurrences: 3

Context: ...m_convs = config.auxiliary_num_convs         self.concat_input = config.auxiliary_concat_input         self.in_i...

[View in documentation](modeling_upernet.py_docs.md)

### `configuration_upernet`

Occurrences: 1

Context: .....utils.backbone_utils import load_backbone from .configuration_upernet import UperNetConfig   class UperNetConvModule(nn...

[View in documentation](modeling_upernet.py_docs.md)

### `conv_cat`

Occurrences: 2

Context: ...s)         if self.concat_input:             self.conv_cat = UperNetConvModule(                 self.in_chan...

[View in documentation](modeling_upernet.py_docs.md)

### `conv_padding`

Occurrences: 3

Context: ...t_input         self.in_index = in_index          conv_padding = (kernel_size // 2) * dilation         convs = [...

[View in documentation](modeling_upernet.py_docs.md)

### `conv_seg`

Occurrences: 1

Context: ...int`):             Channels after modules, before conv_seg.         align_corners (`bool`):             alig...

[View in documentation](modeling_upernet.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...    _no_split_modules = []   @auto_docstring(     custom_intro="""     UperNet framework leveraging any vision b...

[View in documentation](modeling_upernet.py_docs.md)

### `decode_head`

Occurrences: 2

Context: ...     # Semantic segmentation head(s)         self.decode_head = UperNetHead(config, in_channels=self.backbone.c...

[View in documentation](modeling_upernet.py_docs.md)

### `encoder_hidden_states`

Occurrences: 5

Context: ...ts)          return output      def forward(self, encoder_hidden_states: torch.Tensor) -> torch.Tensor:         # build l...

[View in documentation](modeling_upernet.py_docs.md)

### `feature_maps`

Occurrences: 1

Context: ...t_attentions         )         features = outputs.feature_maps          logits = self.decode_head(features)     ...

[View in documentation](modeling_upernet.py_docs.md)

### `forward`

Occurrences: 6

Context: ...els)         self.activation = nn.ReLU()      def forward(self, input: torch.Tensor) -> torch.Tensor:      ...

[View in documentation](modeling_upernet.py_docs.md)

### `forward_with_filtered_kwargs`

Occurrences: 1

Context: ...utput_attentions          outputs = self.backbone.forward_with_filtered_kwargs(             pixel_values, output_hidden_states=o...

[View in documentation](modeling_upernet.py_docs.md)

### `fpn_bottleneck`

Occurrences: 2

Context: ...    self.fpn_convs.append(fpn_conv)          self.fpn_bottleneck = UperNetConvModule(             len(self.in_chan...

[View in documentation](modeling_upernet.py_docs.md)

### `fpn_conv`

Occurrences: 2

Context: ...annels, self.channels, kernel_size=1)             fpn_conv = UperNetConvModule(self.channels, self.channels,...

[View in documentation](modeling_upernet.py_docs.md)

### `fpn_convs`

Occurrences: 3

Context: ...self.lateral_convs = nn.ModuleList()         self.fpn_convs = nn.ModuleList()         for in_channels in self...

[View in documentation](modeling_upernet.py_docs.md)

### `fpn_outs`

Occurrences: 8

Context: ...rs             )          # build outputs         fpn_outs = [self.fpn_convs[i](laterals[i]) for i in range(...

[View in documentation](modeling_upernet.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("openmmlab/upernet-convnext-tiny")         >>> mo...

[View in documentation](modeling_upernet.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...ort Image         >>> from huggingface_hub import hf_hub_download          >>> image_processor = AutoImageProcessor...

[View in documentation](modeling_upernet.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...nels = in_channels         self.channels = config.hidden_size         self.align_corners = False         self.c...

[View in documentation](modeling_upernet.py_docs.md)

### `hidden_state`

Occurrences: 4

Context: ...lf, input: torch.Tensor) -> torch.Tensor:         hidden_state = input         for layer in self.layers:        ...

[View in documentation](modeling_upernet.py_docs.md)

### `hidden_states`

Occurrences: 5

Context: ...    # just take the relevant feature maps         hidden_states = encoder_hidden_states[self.in_index]         ou...

[View in documentation](modeling_upernet.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...       >>> from PIL import Image         >>> from huggingface_hub import hf_hub_download          >>> image_process...

[View in documentation](modeling_upernet.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...hted loss             loss_fct = CrossEntropyLoss(ignore_index=self.config.loss_ignore_index)             loss =...

[View in documentation](modeling_upernet.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...ggingface_hub import hf_hub_download          >>> image_processor = AutoImageProcessor.from_pretrained("openmmlab/u...

[View in documentation](modeling_upernet.py_docs.md)

### `in_channels`

Occurrences: 28

Context: ...     """      def __init__(         self,         in_channels: int,         out_channels: int,         kernel_s...

[View in documentation](modeling_upernet.py_docs.md)

### `in_index`

Occurrences: 5

Context: ... def __init__(         self, config, in_channels, in_index: int = 2, kernel_size: int = 3, dilation: Union[i...

[View in documentation](modeling_upernet.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...etConfig     main_input_name = "pixel_values"     input_modalities = "image"     _no_split_modules = []   @auto_docs...

[View in documentation](modeling_upernet.py_docs.md)

### `kernel_size`

Occurrences: 20

Context: ...channels: int,         out_channels: int,         kernel_size: Union[int, tuple[int, int]],         padding: Un...

[View in documentation](modeling_upernet.py_docs.md)

### `l_conv`

Occurrences: 2

Context: ..._channels[:-1]:  # skip the top layer             l_conv = UperNetConvModule(in_channels, self.channels, k...

[View in documentation](modeling_upernet.py_docs.md)

### `lateral_conv`

Occurrences: 2

Context: ...sor:         # build laterals         laterals = [lateral_conv(encoder_hidden_states[i]) for i, lateral_conv in ...

[View in documentation](modeling_upernet.py_docs.md)

### `lateral_convs`

Occurrences: 3

Context: ...ng=1,         )         # FPN Module         self.lateral_convs = nn.ModuleList()         self.fpn_convs = nn.Mod...

[View in documentation](modeling_upernet.py_docs.md)

### `load_backbone`

Occurrences: 2

Context: ...uto_docstring from ...utils.backbone_utils import load_backbone from .configuration_upernet import UperNetConfig ...

[View in documentation](modeling_upernet.py_docs.md)

### `loss_fct`

Occurrences: 3

Context: ...:             # compute weighted loss             loss_fct = CrossEntropyLoss(ignore_index=self.config.loss_...

[View in documentation](modeling_upernet.py_docs.md)

### `loss_ignore_index`

Occurrences: 1

Context: ...s_fct = CrossEntropyLoss(ignore_index=self.config.loss_ignore_index)             loss = loss_fct(logits, labels)     ...

[View in documentation](modeling_upernet.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...l(PreTrainedModel):     config: UperNetConfig     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_upernet.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...nn from torch.nn import CrossEntropyLoss  from ...modeling_outputs import SemanticSegmenterOutput from ...modeling_u...

[View in documentation](modeling_upernet.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ng_outputs import SemanticSegmenterOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_upernet.py_docs.md)

### `num_convs`

Occurrences: 3

Context: ...channels = config.auxiliary_channels         self.num_convs = config.auxiliary_num_convs         self.concat_...

[View in documentation](modeling_upernet.py_docs.md)

### `num_labels`

Occurrences: 6

Context: ...self.classifier = nn.Conv2d(self.channels, config.num_labels, kernel_size=1)          # PSP Module         sel...

[View in documentation](modeling_upernet.py_docs.md)

### `out_channels`

Occurrences: 4

Context: ...(         self,         in_channels: int,         out_channels: int,         kernel_size: Union[int, tuple[int, ...

[View in documentation](modeling_upernet.py_docs.md)

### `output_attentions`

Occurrences: 7

Context: ...el_values: Optional[torch.Tensor] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modeling_upernet.py_docs.md)

### `output_hidden_states`

Occurrences: 8

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         labels: Optional[...

[View in documentation](modeling_upernet.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...     config: UperNetConfig     main_input_name = "pixel_values"     input_modalities = "image"     _no_split_mod...

[View in documentation](modeling_upernet.py_docs.md)

### `pool_scale`

Occurrences: 5

Context: ...idPoolingBlock(nn.Module):     def __init__(self, pool_scale: int, in_channels: int, channels: int) -> None:  ...

[View in documentation](modeling_upernet.py_docs.md)

### `pool_scales`

Occurrences: 9

Context: ...g Module (PPM) used in PSPNet.      Args:         pool_scales (`tuple[int]`):             Pooling scales used i...

[View in documentation](modeling_upernet.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_upernet.py_docs.md)

### `ppm_out`

Occurrences: 2

Context: ... = []         for ppm in self.blocks:             ppm_out = ppm(x)             upsampled_ppm_out = nn.funct...

[View in documentation](modeling_upernet.py_docs.md)

### `ppm_outs`

Occurrences: 3

Context: ..., x: torch.Tensor) -> list[torch.Tensor]:         ppm_outs = []         for ppm in self.blocks:             ...

[View in documentation](modeling_upernet.py_docs.md)

### `prev_shape`

Occurrences: 2

Context: ...nge(used_backbone_levels - 1, 0, -1):             prev_shape = laterals[i - 1].shape[2:]             laterals[...

[View in documentation](modeling_upernet.py_docs.md)

### `psp_forward`

Occurrences: 2

Context: ...size=3,             padding=1,         )      def psp_forward(self, inputs):         x = inputs[-1]         psp...

[View in documentation](modeling_upernet.py_docs.md)

### `psp_modules`

Occurrences: 2

Context: ...kernel_size=1)          # PSP Module         self.psp_modules = UperNetPyramidPoolingModule(             self.p...

[View in documentation](modeling_upernet.py_docs.md)

### `psp_outs`

Occurrences: 5

Context: ...ard(self, inputs):         x = inputs[-1]         psp_outs = [x]         psp_outs.extend(self.psp_modules(x)...

[View in documentation](modeling_upernet.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...  >>> filepath = hf_hub_download(         ...     repo_id="hf-internal-testing/fixtures_ade20k", filename="...

[View in documentation](modeling_upernet.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...ixtures_ade20k", filename="ADE_val_00000001.jpg", repo_type="dataset"         ... )         >>> image = Image...

[View in documentation](modeling_upernet.py_docs.md)

### `return_dict`

Occurrences: 5

Context: ...   labels: Optional[torch.Tensor] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple, Sem...

[View in documentation](modeling_upernet.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...       >>> inputs = image_processor(images=image, return_tensors="pt")          >>> outputs = model(**inputs)     ...

[View in documentation](modeling_upernet.py_docs.md)

### `torch`

Occurrences: 19

Context: ...n."""  from typing import Optional, Union  import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_upernet.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import CrossEntropyLoss  from ...modeling_outputs...

[View in documentation](modeling_upernet.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...     Examples:         ```python         >>> from transformers import AutoImageProcessor, UperNetForSemanticSegm...

[View in documentation](modeling_upernet.py_docs.md)

### `typing`

Occurrences: 1

Context: ...://github.com/open-mmlab/mmsegmentation."""  from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_upernet.py_docs.md)

### `upsampled_ppm_out`

Occurrences: 2

Context: ....blocks:             ppm_out = ppm(x)             upsampled_ppm_out = nn.functional.interpolate(                 ppm_...

[View in documentation](modeling_upernet.py_docs.md)

### `use_auxiliary_head`

Occurrences: 1

Context: ...ig, in_channels=self.backbone.channels) if config.use_auxiliary_head else None         )          # Initialize weights...

[View in documentation](modeling_upernet.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict         output_hidden_states = (             outp...

[View in documentation](modeling_upernet.py_docs.md)

### `used_backbone_levels`

Occurrences: 4

Context: ...n_states))          # build top-down path         used_backbone_levels = len(laterals)         for i in range(used_backb...

[View in documentation](modeling_upernet.py_docs.md)

