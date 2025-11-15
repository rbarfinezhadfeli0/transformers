# Keywords: modeling_hgnet_v2.py

**File**: `src/transformers/models/hgnet_v2/modeling_hgnet_v2.py`
**Keywords extracted**: 105

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...rch import Tensor, nn  from ...activations import ACT2FN from ...modeling_outputs import BackboneOutput, B...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...ransformers import HGNetV2ForImageClassification, AutoImageProcessor         >>> from PIL import Image          >>> ur...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `BackboneMixin`

Occurrences: 2

Context: ...uto_docstring from ...utils.backbone_utils import BackboneMixin from .configuration_hgnet_v2 import HGNetV2Config...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `BackboneOutput`

Occurrences: 3

Context: ...ons import ACT2FN from ...modeling_outputs import BackboneOutput, BaseModelOutputWithNoAttention, ImageClassifierO...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `BaseModelOutputWithNoAttention`

Occurrences: 3

Context: ...N from ...modeling_outputs import BackboneOutput, BaseModelOutputWithNoAttention, ImageClassifierOutputWithNoAttention from ...mod...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...       self,         pixel_values: Optional[torch.FloatTensor] = None,         labels: Optional[torch.LongTenso...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `HGNetV2Backbone`

Occurrences: 4

Context: ...   hidden_states=hidden_states,         )   class HGNetV2Backbone(HGNetV2PreTrainedModel, BackboneMixin):     has_a...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `HGNetV2BasicLayer`

Occurrences: 3

Context: ...ut_modalities = "image"     _no_split_modules = ["HGNetV2BasicLayer"]   class HGNetV2LearnableAffineBlock(nn.Module):...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `HGNetV2Config`

Occurrences: 9

Context: ...BackboneMixin from .configuration_hgnet_v2 import HGNetV2Config   # General docstring   @auto_docstring class HGN...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `HGNetV2ConvLayer`

Occurrences: 12

Context: ...e + self.bias         return hidden_state   class HGNetV2ConvLayer(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `HGNetV2ConvLayerLight`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class HGNetV2ConvLayerLight(nn.Module):     def __init__(         self, in_ch...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `HGNetV2Embeddings`

Occurrences: 3

Context: ...hidden_state)         return hidden_state   class HGNetV2Embeddings(nn.Module):     def __init__(self, config: HGNetV...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `HGNetV2Encoder`

Occurrences: 3

Context: ...hidden_state)         return hidden_state   class HGNetV2Encoder(nn.Module):     def __init__(self, config: HGNetV...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `HGNetV2ForImageClassification`

Occurrences: 4

Context: ...features), e.g. for     ImageNet.     """ ) class HGNetV2ForImageClassification(HGNetV2PreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `HGNetV2LearnableAffineBlock`

Occurrences: 2

Context: ..._no_split_modules = ["HGNetV2BasicLayer"]   class HGNetV2LearnableAffineBlock(nn.Module):     def __init__(self, scale_value: f...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `HGNetV2PreTrainedModel`

Occurrences: 4

Context: ...fig   # General docstring   @auto_docstring class HGNetV2PreTrainedModel(PreTrainedModel):     config: HGNetV2Config     b...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `HGNetV2Stage`

Occurrences: 2

Context: ...e) + identity         return hidden_state   class HGNetV2Stage(nn.Module):     def __init__(self, config: HGNetV...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Baidu Inc and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `Image`

Occurrences: 2

Context: ...n, AutoImageProcessor         >>> from PIL import Image          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `ImageClassifierOutputWithNoAttention`

Occurrences: 3

Context: ...t BackboneOutput, BaseModelOutputWithNoAttention, ImageClassifierOutputWithNoAttention from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...ayer on top of the pooled features), e.g. for     ImageNet.     """ ) class HGNetV2ForImageClassification(HG...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...oatTensor] = None,         labels: Optional[torch.LongTensor] = None,         output_hidden_states: Optional[b...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `ModuleList`

Occurrences: 4

Context: ...elf.residual = residual          self.layers = nn.ModuleList()         for i in range(layer_num):             ...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `Optional`

Occurrences: 7

Context: ...mitations under the License.   from typing import Optional  import torch import torch.nn.functional as F fro...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...tputWithNoAttention from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring from ...utils...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `Tensor`

Occurrences: 15

Context: ...import torch.nn.functional as F from torch import Tensor, nn  from ...activations import ACT2FN from ...mo...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ..._channels != self.num_channels:             raise ValueError(                 "Make sure that the channel dime...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `__init__`

Occurrences: 18

Context: ...s HGNetV2LearnableAffineBlock(nn.Module):     def __init__(self, scale_value: float = 1.0, bias_value: float...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `aggregation_excitation_conv`

Occurrences: 2

Context: ...ock=use_learnable_affine_block,         )         aggregation_excitation_conv = HGNetV2ConvLayer(             out_channels // 2...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `aggregation_squeeze_conv`

Occurrences: 2

Context: ...in_channels + layer_num * middle_channels         aggregation_squeeze_conv = HGNetV2ConvLayer(             total_channels,  ...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...utils import PreTrainedModel from ...utils import auto_docstring from ...utils.backbone_utils import BackboneMixin...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `avg_pool`

Occurrences: 2

Context: ...elf.encoder = HGNetV2Encoder(config)         self.avg_pool = nn.AdaptiveAvgPool2d((1, 1))         self.flatt...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...from ...utils import auto_docstring from ...utils.backbone_utils import BackboneMixin from .configuration_hgnet_v2...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...l(PreTrainedModel):     config: HGNetV2Config     base_model_prefix = "hgnetv2"     main_input_name = "pixel_values" ...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ..."""         labels (`torch.LongTensor` of shape `(batch_size,)`, *optional*):             Labels for computing...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `bias_value`

Occurrences: 2

Context: ...     def __init__(self, scale_value: float = 1.0, bias_value: float = 0.0):         super().__init__()        ...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `blocks_list`

Occurrences: 3

Context: ...         self.downsample = nn.Identity()          blocks_list = []         for i in range(num_blocks):         ...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `ceil_mode`

Occurrences: 1

Context: ...self.pool = nn.MaxPool2d(kernel_size=2, stride=1, ceil_mode=True)         self.num_channels = config.num_chan...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...attentions=None,         )   @auto_docstring(     custom_intro="""     HGNetV2 Model with an image classificatio...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `drop_path`

Occurrences: 8

Context: ...False,         light_block: bool = False,         drop_path: float = 0.0,         use_learnable_affine_block:...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `embedding_output`

Occurrences: 4

Context: ...lf.config.output_hidden_states         )          embedding_output = self.embedder(pixel_values)          outputs = ...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...config.depths         self.num_features = [config.embedding_size] + config.hidden_sizes         self.embedder = HG...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `feature_maps`

Occurrences: 8

Context: .....     outputs = model(pixel_values)          >>> feature_maps = outputs.feature_maps         >>> list(feature_m...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `forward`

Occurrences: 9

Context: ...ensor([bias_value]), requires_grad=True)      def forward(self, hidden_state: Tensor) -> Tensor:         hi...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...        >>> model = HGNetV2ForImageClassification.from_pretrained("ustc-community/hgnet-v2")         >>> processor ...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...kbone(HGNetV2PreTrainedModel, BackboneMixin):     has_attentions = False      def __init__(self, config: HGNetV2Co...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...          stride=2,             activation=config.hidden_act,             use_learnable_affine_block=config.us...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `hidden_sizes`

Occurrences: 2

Context: ...f.num_features = [config.embedding_size] + config.hidden_sizes         self.embedder = HGNetV2Embeddings(config)...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `hidden_state`

Occurrences: 43

Context: ...lue]), requires_grad=True)      def forward(self, hidden_state: Tensor) -> Tensor:         hidden_state = self.s...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `hidden_states`

Occurrences: 16

Context: ...     ) -> BaseModelOutputWithNoAttention:         hidden_states = () if output_hidden_states else None          f...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `in_channels`

Occurrences: 14

Context: ....Module):     def __init__(         self,         in_channels: int,         out_channels: int,         kernel_s...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...hgnetv2"     main_input_name = "pixel_values"     input_modalities = "image"     _no_split_modules = ["HGNetV2BasicL...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `kernel_size`

Occurrences: 25

Context: ...channels: int,         out_channels: int,         kernel_size: int,         stride: int = 1,         groups: in...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...eturn BaseModelOutputWithNoAttention(             last_hidden_state=hidden_state,             hidden_states=hidden_st...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `layer_num`

Occurrences: 3

Context: ...channels: int,         out_channels: int,         layer_num: int,         kernel_size: int = 3,         resid...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `light_block`

Occurrences: 5

Context: ... int = 3,         residual: bool = False,         light_block: bool = False,         drop_path: float = 0.0,   ...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...NetV2Config     base_model_prefix = "hgnetv2"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `mid_channels`

Occurrences: 2

Context: ...s = config.stage_in_channels[stage_index]         mid_channels = config.stage_mid_channels[stage_index]         ...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `middle_channels`

Occurrences: 5

Context: ...(         self,         in_channels: int,         middle_channels: int,         out_channels: int,         layer_nu...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...or, nn  from ...activations import ACT2FN from ...modeling_outputs import BackboneOutput, BaseModelOutputWithNoAtten...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ion, ImageClassifierOutputWithNoAttention from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...rch.randn(1, 3, 224, 224)          >>> with torch.no_grad():         ...     outputs = model(pixel_values) ...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `num_blocks`

Occurrences: 2

Context: ... = config.stage_out_channels[stage_index]         num_blocks = config.stage_num_blocks[stage_index]         nu...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...el_size=2, stride=1, ceil_mode=True)         self.num_channels = config.num_channels      def forward(self, pixe...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `num_features`

Occurrences: 1

Context: ...         self.depths = config.depths         self.num_features = [config.embedding_size] + config.hidden_sizes  ...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.embedder = HGNet...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...ks = config.stage_num_blocks[stage_index]         num_layers = config.stage_numb_of_layers[stage_index]       ...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `out_channels`

Occurrences: 17

Context: ...(         self,         in_channels: int,         out_channels: int,         kernel_size: int,         stride: i...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...e(self.stage_names):             if stage in self.out_features:                 feature_maps += (hidden_states[i...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `output_hidden_states`

Occurrences: 19

Context: ... def forward(         self, hidden_state: Tensor, output_hidden_states: bool = False, return_dict: bool = True     ) -> ...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `pixel_values`

Occurrences: 10

Context: ...e_model_prefix = "hgnetv2"     main_input_name = "pixel_values"     input_modalities = "image"     _no_split_mod...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `pooled_emb`

Occurrences: 2

Context: ...   emb_stem_2a = self.stem2b(emb_stem_2a)         pooled_emb = self.pool(embedding)         embedding = torch....

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `requests`

Occurrences: 2

Context: ...ython         >>> import torch         >>> import requests         >>> from transformers import HGNetV2ForIm...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `requires_grad`

Occurrences: 2

Context: ...scale = nn.Parameter(torch.tensor([scale_value]), requires_grad=True)         self.bias = nn.Parameter(torch.tens...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `resnet_stage`

Occurrences: 2

Context: ...range(len(config.stage_in_channels)):             resnet_stage = HGNetV2Stage(config, stage_index)             s...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `return_dict`

Occurrences: 15

Context: ...tate: Tensor, output_hidden_states: bool = False, return_dict: bool = True     ) -> BaseModelOutputWithNoAttent...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...2")          >>> inputs = processor(images=image, return_tensors="pt")         >>> with torch.no_grad():         ....

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `scale_value`

Occurrences: 2

Context: ...bleAffineBlock(nn.Module):     def __init__(self, scale_value: float = 1.0, bias_value: float = 0.0):         s...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `stage_downsample`

Occurrences: 1

Context: ...f_layers[stage_index]         downsample = config.stage_downsample[stage_index]         light_block = config.stage_l...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `stage_in_channels`

Occurrences: 2

Context: ...  super().__init__()         in_channels = config.stage_in_channels[stage_index]         mid_channels = config.stage_...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `stage_index`

Occurrences: 11

Context: ...e):     def __init__(self, config: HGNetV2Config, stage_index: int, drop_path: float = 0.0):         super().__...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `stage_kernel_size`

Occurrences: 1

Context: ...t_block[stage_index]         kernel_size = config.stage_kernel_size[stage_index]         use_learnable_affine_block =...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `stage_light_block`

Occurrences: 1

Context: ...nsample[stage_index]         light_block = config.stage_light_block[stage_index]         kernel_size = config.stage_k...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `stage_mid_channels`

Occurrences: 1

Context: ...annels[stage_index]         mid_channels = config.stage_mid_channels[stage_index]         out_channels = config.stage_...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `stage_names`

Occurrences: 1

Context: ...aps = ()         for idx, stage in enumerate(self.stage_names):             if stage in self.out_features:     ...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `stage_num_blocks`

Occurrences: 1

Context: ...channels[stage_index]         num_blocks = config.stage_num_blocks[stage_index]         num_layers = config.stage_nu...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `stage_numb_of_layers`

Occurrences: 1

Context: ...m_blocks[stage_index]         num_layers = config.stage_numb_of_layers[stage_index]         downsample = config.stage_do...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `stage_out_channels`

Occurrences: 1

Context: ...annels[stage_index]         out_channels = config.stage_out_channels[stage_index]         num_blocks = config.stage_nu...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `stem_channels`

Occurrences: 10

Context: ...self.stem1 = HGNetV2ConvLayer(             config.stem_channels[0],             config.stem_channels[1],         ...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `temp_in_channels`

Occurrences: 3

Context: ...()         for i in range(layer_num):             temp_in_channels = in_channels if i == 0 else middle_channels     ...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `torch`

Occurrences: 16

Context: ...he License.   from typing import Optional  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ... from typing import Optional  import torch import torch.nn.functional as F from torch import Tensor, nn  from ...activa...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `total_channels`

Occurrences: 2

Context: ...end(block)          # feature aggregation         total_channels = in_channels + layer_num * middle_channels      ...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...   This file was automatically generated from src/transformers/models/hgnet_v2/modular_hgnet_v2.py. #           ...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...sions and # limitations under the License.   from typing import Optional  import torch import torch.nn.fun...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `use_learnable_affine_block`

Occurrences: 30

Context: ...nt = 1,         activation: str = "relu",         use_learnable_affine_block: bool = False,     ):         super().__init__() ...

[View in documentation](modeling_hgnet_v2.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict         output_hidden_states = (             outp...

[View in documentation](modeling_hgnet_v2.py_docs.md)

