# Keywords: modeling_vitmatte.py

**File**: `src/transformers/models/vitmatte/modeling_vitmatte.py`
**Keywords extracted**: 92

---

## Keyword Index

### `CityScapes`

Occurrences: 1

Context: ...k leveraging any vision backbone e.g. for ADE20k, CityScapes.     """ ) class VitMatteForImageMatting(VitMatte...

[View in documentation](modeling_vitmatte.py_docs.md)

### `ConvStream`

Occurrences: 2

Context: ...VitMatteConvStream(nn.Module):     """     Simple ConvStream containing a series of basic conv3x3 layers to ex...

[View in documentation](modeling_vitmatte.py_docs.md)

### `FloatTensor`

Occurrences: 8

Context: ...ingOutput(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `labe...

[View in documentation](modeling_vitmatte.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 HUST-VL and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_vitmatte.py_docs.md)

### `Image`

Occurrences: 3

Context: ...     >>> import torch         >>> from PIL import Image         >>> from huggingface_hub import hf_hub_do...

[View in documentation](modeling_vitmatte.py_docs.md)

### `ImageMattingOutput`

Occurrences: 2

Context: ... outputs of image matting models.     """ ) class ImageMattingOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_vitmatte.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ... None,     ):         r"""         labels (`torch.LongTensor` of shape `(batch_size, height, width)`, *optiona...

[View in documentation](modeling_vitmatte.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring from ...utils.backbone_utils impo...

[View in documentation](modeling_vitmatte.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ....convstream_hidden_sizes          self.convs = nn.ModuleList()         self.conv_chans = [in_channels] + out_c...

[View in documentation](modeling_vitmatte.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...         if labels is not None:             raise NotImplementedError("Training is not yet supported")          outputs...

[View in documentation](modeling_vitmatte.py_docs.md)

### `Optional`

Occurrences: 10

Context: ...m dataclasses import dataclass from typing import Optional  import torch from torch import nn  from ... impo...

[View in documentation](modeling_vitmatte.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...tialization as init from ...modeling_utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring ...

[View in documentation](modeling_vitmatte.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch ViTMatte model."""  from dataclasses import datac...

[View in documentation](modeling_vitmatte.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...g.convstream_hidden_sizes) + 1:             raise ValueError(                 "The length of fusion_hidden_siz...

[View in documentation](modeling_vitmatte.py_docs.md)

### `VitMatteBasicConv3x3`

Occurrences: 3

Context: ...                 init.zeros_(module.bias)   class VitMatteBasicConv3x3(nn.Module):     """     Basic convolution layers ...

[View in documentation](modeling_vitmatte.py_docs.md)

### `VitMatteConfig`

Occurrences: 2

Context: ...load_backbone from .configuration_vitmatte import VitMatteConfig   @dataclass @auto_docstring(     custom_intro=""...

[View in documentation](modeling_vitmatte.py_docs.md)

### `VitMatteConvStream`

Occurrences: 2

Context: ...idden_state)          return hidden_state   class VitMatteConvStream(nn.Module):     """     Simple ConvStream contain...

[View in documentation](modeling_vitmatte.py_docs.md)

### `VitMatteDetailCaptureModule`

Occurrences: 2

Context: ...idden_state)          return hidden_state   class VitMatteDetailCaptureModule(nn.Module):     """     Simple and lightweight De...

[View in documentation](modeling_vitmatte.py_docs.md)

### `VitMatteForImageMatting`

Occurrences: 4

Context: ...bone e.g. for ADE20k, CityScapes.     """ ) class VitMatteForImageMatting(VitMattePreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_vitmatte.py_docs.md)

### `VitMatteFusionBlock`

Occurrences: 2

Context: ...e_] = embeddings          return out_dict   class VitMatteFusionBlock(nn.Module):     """     Simple fusion block to fu...

[View in documentation](modeling_vitmatte.py_docs.md)

### `VitMatteHead`

Occurrences: 2

Context: ... out = self.conv(out)          return out   class VitMatteHead(nn.Module):     """     Simple Matting Head, cont...

[View in documentation](modeling_vitmatte.py_docs.md)

### `VitMatteImageProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import VitMatteImageProcessor, VitMatteForImageMatting         >>> import torch...

[View in documentation](modeling_vitmatte.py_docs.md)

### `VitMattePreTrainedModel`

Occurrences: 3

Context: ...orch.FloatTensor]] = None   @auto_docstring class VitMattePreTrainedModel(PreTrainedModel):     config: VitMatteConfig     ...

[View in documentation](modeling_vitmatte.py_docs.md)

### `__init__`

Occurrences: 12

Context: ...nv3x3, BatchNorm2d, ReLU layers.     """      def __init__(self, config, in_channels, out_channels, stride=2...

[View in documentation](modeling_vitmatte.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ..._split_modules = []      @torch.no_grad()     def _init_weights(self, module: nn.Module):         if isinstance(m...

[View in documentation](modeling_vitmatte.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...polate(features, scale_factor=2, mode="bilinear", align_corners=False)         out = torch.cat([detailed_feature_...

[View in documentation](modeling_vitmatte.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...PreTrainedModel from ...utils import ModelOutput, auto_docstring from ...utils.backbone_utils import load_backbone...

[View in documentation](modeling_vitmatte.py_docs.md)

### `backbone_config`

Occurrences: 2

Context: ...models.         in_channels = 4         if config.backbone_config is not None:             in_channels = config.bac...

[View in documentation](modeling_vitmatte.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ... import ModelOutput, auto_docstring from ...utils.backbone_utils import load_backbone from .configuration_vitmatte...

[View in documentation](modeling_vitmatte.py_docs.md)

### `batch_norm`

Occurrences: 2

Context: ...g,             bias=False,         )         self.batch_norm = nn.BatchNorm2d(out_channels, eps=config.batch_n...

[View in documentation](modeling_vitmatte.py_docs.md)

### `batch_norm_eps`

Occurrences: 1

Context: ...ch_norm = nn.BatchNorm2d(out_channels, eps=config.batch_norm_eps)         self.relu = nn.ReLU()      def forward(s...

[View in documentation](modeling_vitmatte.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ... Loss.     alphas (`torch.FloatTensor` of shape `(batch_size, num_channels, height, width)`):         Estimate...

[View in documentation](modeling_vitmatte.py_docs.md)

### `configuration_vitmatte`

Occurrences: 1

Context: .....utils.backbone_utils import load_backbone from .configuration_vitmatte import VitMatteConfig   @dataclass @auto_docstrin...

[View in documentation](modeling_vitmatte.py_docs.md)

### `conv_chans`

Occurrences: 7

Context: ...        self.convs = nn.ModuleList()         self.conv_chans = [in_channels] + out_channels          for i in ...

[View in documentation](modeling_vitmatte.py_docs.md)

### `convstream_hidden_sizes`

Occurrences: 3

Context: ...onfig.num_channels          out_channels = config.convstream_hidden_sizes          self.convs = nn.ModuleList()         sel...

[View in documentation](modeling_vitmatte.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ... VitMatteConfig   @dataclass @auto_docstring(     custom_intro="""     Class for outputs of image matting models...

[View in documentation](modeling_vitmatte.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...Torch ViTMatte model."""  from dataclasses import dataclass from typing import Optional  import torch from to...

[View in documentation](modeling_vitmatte.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ... the License. """PyTorch ViTMatte model."""  from dataclasses import dataclass from typing import Optional  imp...

[View in documentation](modeling_vitmatte.py_docs.md)

### `detail_features`

Occurrences: 2

Context: ...ef forward(self, features, pixel_values):         detail_features = self.convstream(pixel_values)         for i in ...

[View in documentation](modeling_vitmatte.py_docs.md)

### `detailed_feature_map`

Occurrences: 2

Context: ...de=1, padding=1)      def forward(self, features, detailed_feature_map):         upscaled_features = nn.functional.inter...

[View in documentation](modeling_vitmatte.py_docs.md)

### `detailed_feature_map_`

Occurrences: 2

Context: ... = self.convs[i](embeddings)             name_ = "detailed_feature_map_" + str(i + 1)             out_dict[name_] = embed...

[View in documentation](modeling_vitmatte.py_docs.md)

### `detailed_feature_map_name`

Occurrences: 2

Context: ... i in range(len(self.fusion_blocks)):             detailed_feature_map_name = "detailed_feature_map_" + str(len(self.fusion_b...

[View in documentation](modeling_vitmatte.py_docs.md)

### `feature_maps`

Occurrences: 1

Context: ..._attentions         )          features = outputs.feature_maps[-1]         alphas = self.decoder(features, pixel...

[View in documentation](modeling_vitmatte.py_docs.md)

### `forward`

Occurrences: 6

Context: ..._norm_eps)         self.relu = nn.ReLU()      def forward(self, hidden_state):         hidden_state = self....

[View in documentation](modeling_vitmatte.py_docs.md)

### `forward_with_filtered_kwargs`

Occurrences: 1

Context: ... yet supported")          outputs = self.backbone.forward_with_filtered_kwargs(             pixel_values, output_hidden_states=o...

[View in documentation](modeling_vitmatte.py_docs.md)

### `from`

Occurrences: 12

Context: ...under the License. """PyTorch ViTMatte model."""  from dataclasses import dataclass from typing import O...

[View in documentation](modeling_vitmatte.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...d          >>> processor = VitMatteImageProcessor.from_pretrained("hustvl/vitmatte-small-composition-1k")         >...

[View in documentation](modeling_vitmatte.py_docs.md)

### `fusion_blocks`

Occurrences: 5

Context: ..._chans = self.convstream.conv_chans          self.fusion_blocks = nn.ModuleList()         self.fusion_channels = ...

[View in documentation](modeling_vitmatte.py_docs.md)

### `fusion_channels`

Occurrences: 4

Context: ...self.fusion_blocks = nn.ModuleList()         self.fusion_channels = [config.hidden_size] + config.fusion_hidden_siz...

[View in documentation](modeling_vitmatte.py_docs.md)

### `fusion_hidden_sizes`

Occurrences: 4

Context: ... super().__init__()          in_channels = config.fusion_hidden_sizes[-1]         mid_channels = 16          self.matti...

[View in documentation](modeling_vitmatte.py_docs.md)

### `hf_hub_download`

Occurrences: 3

Context: ...ort Image         >>> from huggingface_hub import hf_hub_download          >>> processor = VitMatteImageProcessor.f...

[View in documentation](modeling_vitmatte.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...ch stage) of shape `(batch_size, sequence_length, hidden_size)`. Hidden-states         (also called feature map...

[View in documentation](modeling_vitmatte.py_docs.md)

### `hidden_state`

Occurrences: 12

Context: ...     self.relu = nn.ReLU()      def forward(self, hidden_state):         hidden_state = self.conv(hidden_state) ...

[View in documentation](modeling_vitmatte.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...ht, width)`):         Estimated alpha values.     hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_vitmatte.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...       >>> from PIL import Image         >>> from huggingface_hub import hf_hub_download          >>> processor = V...

[View in documentation](modeling_vitmatte.py_docs.md)

### `in_chan_`

Occurrences: 2

Context: ...i in range(len(self.conv_chans) - 1):             in_chan_ = self.conv_chans[i]             out_chan_ = self...

[View in documentation](modeling_vitmatte.py_docs.md)

### `in_channels`

Occurrences: 11

Context: ...U layers.     """      def __init__(self, config, in_channels, out_channels, stride=2, padding=1):         supe...

[View in documentation](modeling_vitmatte.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...modeling_utils import PreTrainedM...

[View in documentation](modeling_vitmatte.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_vitmatte.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...teConfig     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_vitmatte.py_docs.md)

### `kernel_size`

Occurrences: 3

Context: ...           out_channels=out_channels,             kernel_size=3,             stride=stride,             padding...

[View in documentation](modeling_vitmatte.py_docs.md)

### `load_backbone`

Occurrences: 2

Context: ...uto_docstring from ...utils.backbone_utils import load_backbone from .configuration_vitmatte import VitMatteConfi...

[View in documentation](modeling_vitmatte.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...(PreTrainedModel):     config: VitMatteConfig     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_vitmatte.py_docs.md)

### `matting_convs`

Occurrences: 2

Context: ...sizes[-1]         mid_channels = 16          self.matting_convs = nn.Sequential(             nn.Conv2d(in_channel...

[View in documentation](modeling_vitmatte.py_docs.md)

### `matting_head`

Occurrences: 2

Context: ...1],                 )             )          self.matting_head = VitMatteHead(config)      def forward(self, fea...

[View in documentation](modeling_vitmatte.py_docs.md)

### `mid_channels`

Occurrences: 4

Context: ...channels = config.fusion_hidden_sizes[-1]         mid_channels = 16          self.matting_convs = nn.Sequential(...

[View in documentation](modeling_vitmatte.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...n  from ... import initialization as init from ...modeling_utils import PreTrainedModel from ...utils import Model...

[View in documentation](modeling_vitmatte.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...ing = True     _no_split_modules = []      @torch.no_grad()     def _init_weights(self, module: nn.Module):...

[View in documentation](modeling_vitmatte.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...lphas (`torch.FloatTensor` of shape `(batch_size, num_channels, height, width)`):         Estimated alpha values...

[View in documentation](modeling_vitmatte.py_docs.md)

### `out_chan_`

Occurrences: 2

Context: ...        in_chan_ = self.conv_chans[i]             out_chan_ = self.conv_chans[i + 1]             self.convs.a...

[View in documentation](modeling_vitmatte.py_docs.md)

### `out_channels`

Occurrences: 9

Context: ... """      def __init__(self, config, in_channels, out_channels, stride=2, padding=1):         super().__init__()...

[View in documentation](modeling_vitmatte.py_docs.md)

### `out_dict`

Occurrences: 3

Context: ..._))      def forward(self, pixel_values):         out_dict = {"detailed_feature_map_0": pixel_values}       ...

[View in documentation](modeling_vitmatte.py_docs.md)

### `output_attentions`

Occurrences: 7

Context: ...el_values: Optional[torch.Tensor] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modeling_vitmatte.py_docs.md)

### `output_hidden_states`

Occurrences: 9

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modeling_vitmatte.py_docs.md)

### `pixel_values`

Occurrences: 9

Context: ...    config: VitMatteConfig     main_input_name = "pixel_values"     input_modalities = "image"     supports_grad...

[View in documentation](modeling_vitmatte.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_vitmatte.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...  >>> filepath = hf_hub_download(         ...     repo_id="hf-internal-testing/image-matting-fixtures", fil...

[View in documentation](modeling_vitmatte.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...ng/image-matting-fixtures", filename="image.png", repo_type="dataset"         ... )         >>> image = Image...

[View in documentation](modeling_vitmatte.py_docs.md)

### `return_dict`

Occurrences: 5

Context: ...   labels: Optional[torch.Tensor] = None,         return_dict: Optional[bool] = None,     ):         r"""      ...

[View in documentation](modeling_vitmatte.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... inputs = processor(images=image, trimaps=trimap, return_tensors="pt")          >>> with torch.no_grad():         ...

[View in documentation](modeling_vitmatte.py_docs.md)

### `scale_factor`

Occurrences: 1

Context: ...ed_features = nn.functional.interpolate(features, scale_factor=2, mode="bilinear", align_corners=False)         ...

[View in documentation](modeling_vitmatte.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ... the output of each stage) of shape `(batch_size, sequence_length, hidden_size)`. Hidden-states         (also calle...

[View in documentation](modeling_vitmatte.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True     _no_split_modules = []      @torch.no_...

[View in documentation](modeling_vitmatte.py_docs.md)

### `torch`

Occurrences: 19

Context: ...ort dataclass from typing import Optional  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_vitmatte.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...    Examples:          ```python         >>> from transformers import VitMatteImageProcessor, VitMatteForImageMa...

[View in documentation](modeling_vitmatte.py_docs.md)

### `typing`

Occurrences: 1

Context: ...model."""  from dataclasses import dataclass from typing import Optional  import torch from torch import n...

[View in documentation](modeling_vitmatte.py_docs.md)

### `upscaled_features`

Occurrences: 2

Context: ...rd(self, features, detailed_feature_map):         upscaled_features = nn.functional.interpolate(features, scale_facto...

[View in documentation](modeling_vitmatte.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict         output_hidden_states = (             outp...

[View in documentation](modeling_vitmatte.py_docs.md)

