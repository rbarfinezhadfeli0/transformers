# Keywords: modular_hgnet_v2.py

**File**: `src/transformers/models/hgnet_v2/modular_hgnet_v2.py`
**Keywords extracted**: 118

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...ransformers import HGNetV2ForImageClassification, AutoImageProcessor         >>> from PIL import Image          >>> ur...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `BackboneConfigMixin`

Occurrences: 2

Context: ..._docstring, ) from ...utils.backbone_utils import BackboneConfigMixin, BackboneMixin, get_aligned_output_features_outpu...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `BackboneMixin`

Occurrences: 2

Context: ....utils.backbone_utils import BackboneConfigMixin, BackboneMixin, get_aligned_output_features_output_indices from ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `BackboneOutput`

Occurrences: 3

Context: ...ainedConfig from ...modeling_outputs import (     BackboneOutput,     BaseModelOutputWithNoAttention,     ImageCla...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `BaseModelOutputWithNoAttention`

Occurrences: 3

Context: ...modeling_outputs import (     BackboneOutput,     BaseModelOutputWithNoAttention,     ImageClassifierOutputWithNoAttention, ) from...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...       self,         pixel_values: Optional[torch.FloatTensor] = None,         labels: Optional[torch.LongTenso...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `HGNetV2Backbone`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`HGNetV2Backbone`]. It is used to instantiate a HGNet-V2     model...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `HGNetV2BasicLayer`

Occurrences: 3

Context: ...ut_modalities = "image"     _no_split_modules = ["HGNetV2BasicLayer"]   class HGNetV2LearnableAffineBlock(nn.Module):...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `HGNetV2Config`

Occurrences: 10

Context: ...import for configuration like resnet_resnet class HGNetV2Config(BackboneConfigMixin, PreTrainedConfig):     """  ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `HGNetV2ConvLayer`

Occurrences: 12

Context: ...e + self.bias         return hidden_state   class HGNetV2ConvLayer(RTDetrResNetConvLayer):     def __init__(        ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `HGNetV2ConvLayerLight`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class HGNetV2ConvLayerLight(nn.Module):     def __init__(         self, in_ch...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `HGNetV2Embeddings`

Occurrences: 3

Context: ...hidden_state)         return hidden_state   class HGNetV2Embeddings(nn.Module):     def __init__(self, config: HGNetV...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `HGNetV2Encoder`

Occurrences: 3

Context: ...hidden_state)         return hidden_state   class HGNetV2Encoder(nn.Module):     def __init__(self, config: HGNetV...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `HGNetV2ForImageClassification`

Occurrences: 4

Context: ...features), e.g. for     ImageNet.     """ ) class HGNetV2ForImageClassification(HGNetV2PreTrainedModel):     def __init__(self, c...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `HGNetV2LearnableAffineBlock`

Occurrences: 2

Context: ..._no_split_modules = ["HGNetV2BasicLayer"]   class HGNetV2LearnableAffineBlock(nn.Module):     def __init__(self, scale_value: f...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `HGNetV2PreTrainedModel`

Occurrences: 4

Context: ....")   # General docstring   @auto_docstring class HGNetV2PreTrainedModel(PreTrainedModel):     config: HGNetV2Config     b...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `HGNetV2Stage`

Occurrences: 2

Context: ...e) + identity         return hidden_state   class HGNetV2Stage(nn.Module):     def __init__(self, config: HGNetV...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Baidu Inc and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `Image`

Occurrences: 2

Context: ...n, AutoImageProcessor         >>> from PIL import Image          >>> url = "http://images.cocodataset.org...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `ImageClassifierOutputWithNoAttention`

Occurrences: 3

Context: ...neOutput,     BaseModelOutputWithNoAttention,     ImageClassifierOutputWithNoAttention, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...ayer on top of the pooled features), e.g. for     ImageNet.     """ ) class HGNetV2ForImageClassification(HG...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...oatTensor] = None,         labels: Optional[torch.LongTensor] = None,         output_hidden_states: Optional[b...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `ModuleList`

Occurrences: 4

Context: ...elf.residual = residual          self.layers = nn.ModuleList()         for i in range(layer_num):             ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `Optional`

Occurrences: 7

Context: ...mitations under the License.   from typing import Optional  import torch import torch.nn.functional as F fro...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...rt Tensor, nn  from ...configuration_utils import PreTrainedConfig from ...modeling_outputs import (     BackboneOut...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...tWithNoAttention, ) from ...modeling_utils import PreTrainedModel from ...utils import (     auto_docstring, ) from...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `RTDetrResNetConvLayer`

Occurrences: 2

Context: ...ces from ..rt_detr.modeling_rt_detr_resnet import RTDetrResNetConvLayer   # TODO: Modular conversion for resnet must be f...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `Tensor`

Occurrences: 15

Context: ...import torch.nn.functional as F from torch import Tensor, nn  from ...configuration_utils import PreTraine...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...tage_numb_of_layers)         ):             raise ValueError("All stage configuration lists must have the same...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `__init__`

Occurrences: 20

Context: ...es.     """      model_type = "hgnet_v2"      def __init__(         self,         num_channels=3,         em...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `aggregation_excitation_conv`

Occurrences: 2

Context: ...ock=use_learnable_affine_block,         )         aggregation_excitation_conv = HGNetV2ConvLayer(             out_channels // 2...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `aggregation_squeeze_conv`

Occurrences: 2

Context: ...in_channels + layer_num * middle_channels         aggregation_squeeze_conv = HGNetV2ConvLayer(             total_channels,  ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...import PreTrainedModel from ...utils import (     auto_docstring, ) from ...utils.backbone_utils import BackboneCo...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `avg_pool`

Occurrences: 2

Context: ...elf.encoder = HGNetV2Encoder(config)         self.avg_pool = nn.AdaptiveAvgPool2d((1, 1))         self.flatt...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...tils import (     auto_docstring, ) from ...utils.backbone_utils import BackboneConfigMixin, BackboneMixin, get_al...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...l(PreTrainedModel):     config: HGNetV2Config     base_model_prefix = "hgnetv2"     main_input_name = "pixel_values" ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ..."""         labels (`torch.LongTensor` of shape `(batch_size,)`, *optional*):             Labels for computing...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `bias_value`

Occurrences: 2

Context: ...     def __init__(self, scale_value: float = 1.0, bias_value: float = 0.0):         super().__init__()        ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `blocks_list`

Occurrences: 3

Context: ...         self.downsample = nn.Identity()          blocks_list = []         for i in range(num_blocks):         ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `ceil_mode`

Occurrences: 1

Context: ...self.pool = nn.MaxPool2d(kernel_size=2, stride=1, ceil_mode=True)         self.num_channels = config.num_chan...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...tional as F from torch import Tensor, nn  from ...configuration_utils import PreTrainedConfig from ...modeling_outputs ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...attentions=None,         )   @auto_docstring(     custom_intro="""     HGNetV2 Model with an image classificatio...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `dfine_x_coco`

Occurrences: 2

Context: ...tion to that of D-FINE-X-COCO B4 "[ustc-community/dfine_x_coco"](https://huggingface.co/ustc-community/dfine_x_c...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `drop_path`

Occurrences: 8

Context: ...False,         light_block: bool = False,         drop_path: float = 0.0,         use_learnable_affine_block:...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `embedding_output`

Occurrences: 4

Context: ...lf.config.output_hidden_states         )          embedding_output = self.embedder(pixel_values)          outputs = ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `embedding_size`

Occurrences: 5

Context: ...            The number of input channels.         embedding_size (`int`, *optional*, defaults to 64):             ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `feature_maps`

Occurrences: 8

Context: .....     outputs = model(pixel_values)          >>> feature_maps = outputs.feature_maps         >>> list(feature_m...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `forward`

Occurrences: 9

Context: ...ensor([bias_value]), requires_grad=True)      def forward(self, hidden_state: Tensor) -> Tensor:         hi...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...        >>> model = HGNetV2ForImageClassification.from_pretrained("ustc-community/hgnet-v2")         >>> processor ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...ck. If string, `"gelu"`, `"relu"`, `"selu"` and `"gelu_new"`             are supported.         out_features...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `get_aligned_output_features_output_indices`

Occurrences: 2

Context: ..._utils import BackboneConfigMixin, BackboneMixin, get_aligned_output_features_output_indices from ..rt_detr.modeling_rt_detr_resnet import RTD...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...kbone(HGNetV2PreTrainedModel, BackboneMixin):     has_attentions = False      def __init__(self, config: HGNetV2Co...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `hidden_act`

Occurrences: 9

Context: ...mensionality (hidden size) at each stage.         hidden_act (`str`, *optional*, defaults to `"relu"`):       ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `hidden_sizes`

Occurrences: 6

Context: ... Depth (number of layers) for each stage.         hidden_sizes (`list[int]`, *optional*, defaults to `[256, 512,...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `hidden_state`

Occurrences: 43

Context: ...lue]), requires_grad=True)      def forward(self, hidden_state: Tensor) -> Tensor:         hidden_state = self.s...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `hidden_states`

Occurrences: 16

Context: ...     ) -> BaseModelOutputWithNoAttention:         hidden_states = () if output_hidden_states else None          f...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `in_channels`

Occurrences: 15

Context: ...nvLayer):     def __init__(         self,         in_channels: int,         out_channels: int,         kernel_s...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...bias parameters after certain operations.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...hgnetv2"     main_input_name = "pixel_values"     input_modalities = "image"     _no_split_modules = ["HGNetV2BasicL...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `kernel_size`

Occurrences: 26

Context: ...channels: int,         out_channels: int,         kernel_size: int,         stride: int = 1,         groups: in...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...eturn BaseModelOutputWithNoAttention(             last_hidden_state=hidden_state,             hidden_states=hidden_st...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `layer_num`

Occurrences: 3

Context: ...channels: int,         out_channels: int,         layer_num: int,         kernel_size: int = 3,         resid...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `light_block`

Occurrences: 5

Context: ... int = 3,         residual: bool = False,         light_block: bool = False,         drop_path: float = 0.0,   ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...NetV2Config     base_model_prefix = "hgnetv2"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `mid_channels`

Occurrences: 2

Context: ...s = config.stage_in_channels[stage_index]         mid_channels = config.stage_mid_channels[stage_index]         ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `middle_channels`

Occurrences: 5

Context: ...(         self,         in_channels: int,         middle_channels: int,         out_channels: int,         layer_nu...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...or initializing all weight matrices.     """      model_type = "hgnet_v2"      def __init__(         self,    ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_outputs import (     BackboneOutput,     BaseModelOutputW...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `modeling_rt_detr_resnet`

Occurrences: 1

Context: ...ned_output_features_output_indices from ..rt_detr.modeling_rt_detr_resnet import RTDetrResNetConvLayer   # TODO: Modular co...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...  ImageClassifierOutputWithNoAttention, ) from ...modeling_utils import PreTrainedModel from ...utils import (    ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...rch.randn(1, 3, 224, 224)          >>> with torch.no_grad():         ...     outputs = model(pixel_values) ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `num_blocks`

Occurrences: 2

Context: ... = config.stage_out_channels[stage_index]         num_blocks = config.stage_num_blocks[stage_index]         nu...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `num_channels`

Occurrences: 9

Context: ...Config`] for more information.      Args:         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `num_features`

Occurrences: 1

Context: ...         self.depths = config.depths         self.num_features = [config.embedding_size] + config.hidden_sizes  ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.embedder = HGNet...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...ks = config.stage_num_blocks[stage_index]         num_layers = config.stage_numb_of_layers[stage_index]       ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `out_channels`

Occurrences: 17

Context: ...(         self,         in_channels: int,         out_channels: int,         kernel_size: int,         stride: i...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `out_features`

Occurrences: 7

Context: ...d `"gelu_new"`             are supported.         out_features (`list[str]`, *optional*):             If used as...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `out_indices`

Occurrences: 6

Context: ... on how many stages the model has). If unset and `out_indices` is set, will default to the             correspo...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `output_hidden_states`

Occurrences: 19

Context: ... def forward(         self, hidden_state: Tensor, output_hidden_states: bool = False, return_dict: bool = True     ) -> ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `pixel_values`

Occurrences: 10

Context: ...e_model_prefix = "hgnetv2"     main_input_name = "pixel_values"     input_modalities = "image"     _no_split_mod...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `pooled_emb`

Occurrences: 2

Context: ...   emb_stem_2a = self.stem2b(emb_stem_2a)         pooled_emb = self.pool(embedding)         embedding = torch....

[View in documentation](modular_hgnet_v2.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `requests`

Occurrences: 2

Context: ...ython         >>> import torch         >>> import requests         >>> from transformers import HGNetV2ForIm...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `requires_grad`

Occurrences: 2

Context: ...scale = nn.Parameter(torch.tensor([scale_value]), requires_grad=True)         self.bias = nn.Parameter(torch.tens...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `resnet_resnet`

Occurrences: 1

Context: ... provides incorrect import for configuration like resnet_resnet class HGNetV2Config(BackboneConfigMixin, PreTrain...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `resnet_stage`

Occurrences: 2

Context: ...range(len(config.stage_in_channels)):             resnet_stage = HGNetV2Stage(config, stage_index)             s...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `return_dict`

Occurrences: 15

Context: ...tate: Tensor, output_hidden_states: bool = False, return_dict: bool = True     ) -> BaseModelOutputWithNoAttent...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...2")          >>> inputs = processor(images=image, return_tensors="pt")         >>> with torch.no_grad():         ....

[View in documentation](modular_hgnet_v2.py_docs.md)

### `rt_detr`

Occurrences: 1

Context: ...get_aligned_output_features_output_indices from ..rt_detr.modeling_rt_detr_resnet import RTDetrResNetConvLa...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `scale_value`

Occurrences: 2

Context: ...bleAffineBlock(nn.Module):     def __init__(self, scale_value: float = 1.0, bias_value: float = 0.0):         s...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `stage_downsample`

Occurrences: 6

Context: ...g how many convolutional blocks to stack.         stage_downsample (`list[bool]`, *optional*, defaults to `[False, T...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `stage_in_channels`

Occurrences: 7

Context: ...Third number (48) is output stem channels         stage_in_channels (`list[int]`, *optional*, defaults to `[48, 128, ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `stage_index`

Occurrences: 11

Context: ...e):     def __init__(self, config: HGNetV2Config, stage_index: int, drop_path: float = 0.0):         super().__...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `stage_kernel_size`

Occurrences: 6

Context: ...al blocks that may have fewer parameters.         stage_kernel_size (`list[int]`, *optional*, defaults to `[3, 3, 5, ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `stage_light_block`

Occurrences: 6

Context: ...ions of the feature maps will be reduced.         stage_light_block (`list[bool]`, *optional*, defaults to `[False, F...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `stage_mid_channels`

Occurrences: 6

Context: ...annels the input to each stage will have.         stage_mid_channels (`list[int]`, *optional*, defaults to `[48, 96, 1...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `stage_names`

Occurrences: 6

Context: ... in the             same order as defined in the `stage_names` attribute.         out_indices (`list[int]`, *op...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `stage_num_blocks`

Occurrences: 6

Context: ...nnels the output of each stage will have.         stage_num_blocks (`list[int]`, *optional*, defaults to `[1, 1, 3, ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `stage_numb_of_layers`

Occurrences: 6

Context: ...r the convolutional layers in each stage.         stage_numb_of_layers (`list[int]`, *optional*, defaults to `[6, 6, 6, ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `stage_out_channels`

Occurrences: 6

Context: ...in the intermediate layers of each stage.         stage_out_channels (`list[int]`, *optional*, defaults to `[128, 512,...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `stem_channels`

Occurrences: 14

Context: ...s defined in the `stage_names` attribute.         stem_channels (`list[int]`, *optional*, defaults to `[3, 32, 48...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `temp_in_channels`

Occurrences: 3

Context: ...()         for i in range(layer_num):             temp_in_channels = in_channels if i == 0 else middle_channels     ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `torch`

Occurrences: 16

Context: ...he License.   from typing import Optional  import torch import torch.nn.functional as F from torch import...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ... from typing import Optional  import torch import torch.nn.functional as F from torch import Tensor, nn  from ...config...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `total_channels`

Occurrences: 2

Context: ...end(block)          # feature aggregation         total_channels = in_channels + layer_num * middle_channels      ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...    Examples:          ```python         >>> from transformers import HGNetV2Config, HGNetV2Backbone         >>>...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.     """    ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...sions and # limitations under the License.   from typing import Optional  import torch import torch.nn.fun...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `use_learnable_affine_block`

Occurrences: 34

Context: ...rs to be used in each block of the stage.         use_learnable_affine_block (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_hgnet_v2.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict         output_hidden_states = (             outp...

[View in documentation](modular_hgnet_v2.py_docs.md)

