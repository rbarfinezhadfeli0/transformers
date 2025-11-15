# Keywords: modeling_van.py

**File**: `src/transformers/models/deprecated/van/modeling_van.py`
**Keywords extracted**: 119

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...nitialization as init from ....activations import ACT2FN from ....modeling_outputs import (     BaseModelO...

[View in documentation](modeling_van.py_docs.md)

### `AutoImageProcessor`

Occurrences: 1

Context: ...ixel values. Pixel values can be obtained using [`AutoImageProcessor`]. See             [`ConvNextImageProcessor.__cal...

[View in documentation](modeling_van.py_docs.md)

### `BaseModelOutputWithNoAttention`

Occurrences: 3

Context: ...ort ACT2FN from ....modeling_outputs import (     BaseModelOutputWithNoAttention,     BaseModelOutputWithPoolingAndNoAttention,   ...

[View in documentation](modeling_van.py_docs.md)

### `BaseModelOutputWithPoolingAndNoAttention`

Occurrences: 4

Context: ... import (     BaseModelOutputWithNoAttention,     BaseModelOutputWithPoolingAndNoAttention,     ImageClassifierOutputWithNoAttention, ) from...

[View in documentation](modeling_van.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_van.py_docs.md)

### `ConvNextImageProcessor`

Occurrences: 1

Context: ...d using [`AutoImageProcessor`]. See             [`ConvNextImageProcessor.__call__`] for details.          output_hidden_st...

[View in documentation](modeling_van.py_docs.md)

### `FloatTensor`

Occurrences: 3

Context: ...ING = r"""     Args:         pixel_values (`torch.FloatTensor` of shape `(batch_size, num_channels, height, wid...

[View in documentation](modeling_van.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... University), TKLNDST (Nankai University) and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_van.py_docs.md)

### `ImageClassifierOutputWithNoAttention`

Occurrences: 4

Context: ...    BaseModelOutputWithPoolingAndNoAttention,     ImageClassifierOutputWithNoAttention, ) from ....modeling_utils import PreTrainedModel...

[View in documentation](modeling_van.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...ayer on top of the pooled features), e.g. for     ImageNet.     """,     VAN_START_DOCSTRING, ) class VanFor...

[View in documentation](modeling_van.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...      ]         )         self.normalization = nn.LayerNorm(hidden_size, eps=config.layer_norm_eps)      def ...

[View in documentation](modeling_van.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...oatTensor] = None,         labels: Optional[torch.LongTensor] = None,         output_hidden_states: Optional[b...

[View in documentation](modeling_van.py_docs.md)

### `ModelOutput`

Occurrences: 1

Context: ...:             Whether or not to return a [`~utils.ModelOutput`] instead of a plain tuple. """   @add_start_docs...

[View in documentation](modeling_van.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...      super().__init__()         self.stages = nn.ModuleList([])         patch_sizes = config.patch_sizes     ...

[View in documentation](modeling_van.py_docs.md)

### `Optional`

Occurrences: 11

Context: ...collections import OrderedDict from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_van.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...N) model."""  import math from collections import OrderedDict from typing import Optional, Union  import torch ...

[View in documentation](modeling_van.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ...WithNoAttention, ) from ....modeling_utils import PreTrainedModel from ....utils import add_code_sample_docstrings,...

[View in documentation](modeling_van.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """PyTorch Visual Attention Network (VAN) model."""  import ...

[View in documentation](modeling_van.py_docs.md)

### `VanConfig`

Occurrences: 7

Context: ...l_forward, logging from .configuration_van import VanConfig   logger = logging.get_logger(__name__)  # Genera...

[View in documentation](modeling_van.py_docs.md)

### `VanDropPath`

Occurrences: 2

Context: ...p_prob) * random_tensor     return output   class VanDropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_van.py_docs.md)

### `VanEncoder`

Occurrences: 3

Context: ...e(0, 3, 1, 2)         return hidden_state   class VanEncoder(nn.Module):     """     VanEncoder, consisting of...

[View in documentation](modeling_van.py_docs.md)

### `VanForImageClassification`

Occurrences: 2

Context: ...ageNet.     """,     VAN_START_DOCSTRING, ) class VanForImageClassification(VanPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_van.py_docs.md)

### `VanLargeKernelAttention`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class VanLargeKernelAttention(nn.Module):     """     Basic Large Kernel Attent...

[View in documentation](modeling_van.py_docs.md)

### `VanLargeKernelAttentionLayer`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class VanLargeKernelAttentionLayer(nn.Module):     """     Computes attention using ...

[View in documentation](modeling_van.py_docs.md)

### `VanLayer`

Occurrences: 2

Context: ... hidden_state         return hidden_state   class VanLayer(nn.Module):     """     Van layer composed by nor...

[View in documentation](modeling_van.py_docs.md)

### `VanLayerScaling`

Occurrences: 3

Context: ...te + residual         return hidden_state   class VanLayerScaling(nn.Module):     """     Scales the inputs by a le...

[View in documentation](modeling_van.py_docs.md)

### `VanMlpLayer`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class VanMlpLayer(nn.Module):     """     MLP with depth-wise convo...

[View in documentation](modeling_van.py_docs.md)

### `VanModel`

Occurrences: 3

Context: ..."     " layer.",     VAN_START_DOCSTRING, ) class VanModel(VanPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_van.py_docs.md)

### `VanOverlappingPatchEmbedder`

Occurrences: 2

Context: ...str:         return f"p={self.drop_prob}"   class VanOverlappingPatchEmbedder(nn.Module):     """     Downsamples the input usi...

[View in documentation](modeling_van.py_docs.md)

### `VanPreTrainedModel`

Occurrences: 4

Context: ...n_state, hidden_states=all_hidden_states)   class VanPreTrainedModel(PreTrainedModel):     """     An abstract class t...

[View in documentation](modeling_van.py_docs.md)

### `VanSpatialAttentionLayer`

Occurrences: 2

Context: ...state * attention         return attended   class VanSpatialAttentionLayer(nn.Module):     """     Van spatial attention lay...

[View in documentation](modeling_van.py_docs.md)

### `VanStage`

Occurrences: 3

Context: ... hidden_state         return hidden_state   class VanStage(nn.Module):     """     VanStage, consisting of m...

[View in documentation](modeling_van.py_docs.md)

### `__init__`

Occurrences: 24

Context: ...ied in main path of residual blocks)."""      def __init__(self, drop_prob: Optional[float] = None) -> None:...

[View in documentation](modeling_van.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_van.py_docs.md)

### `add_code_sample_docstrings`

Occurrences: 3

Context: ...tils import PreTrainedModel from ....utils import add_code_sample_docstrings, add_start_docstrings, add_start_docstrings_to_mo...

[View in documentation](modeling_van.py_docs.md)

### `add_start_docstrings`

Occurrences: 3

Context: ...from ....utils import add_code_sample_docstrings, add_start_docstrings, add_start_docstrings_to_model_forward, logging f...

[View in documentation](modeling_van.py_docs.md)

### `add_start_docstrings_to_model_forward`

Occurrences: 3

Context: ...add_code_sample_docstrings, add_start_docstrings, add_start_docstrings_to_model_forward, logging from .configuration_van import VanConfig...

[View in documentation](modeling_van.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...n[tuple, BaseModelOutputWithNoAttention]:         all_hidden_states = () if output_hidden_states else None          f...

[View in documentation](modeling_van.py_docs.md)

### `attention_layer`

Occurrences: 2

Context: ...           ]             )         )         self.attention_layer = VanLargeKernelAttentionLayer(hidden_size)      ...

[View in documentation](modeling_van.py_docs.md)

### `attention_scaling`

Occurrences: 2

Context: ...ayer(hidden_size, config.hidden_act)         self.attention_scaling = VanLayerScaling(hidden_size, config.layer_scale...

[View in documentation](modeling_van.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...ed     models.     """      config: VanConfig     base_model_prefix = "van"     main_input_name = "pixel_values"     ...

[View in documentation](modeling_van.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...         # rearrange b c h w -> b (h w) c         batch_size, hidden_size, height, width = hidden_state.shape ...

[View in documentation](modeling_van.py_docs.md)

### `collections`

Occurrences: 1

Context: ...tention Network (VAN) model."""  import math from collections import OrderedDict from typing import Optional, U...

[View in documentation](modeling_van.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...BaseModelOutputWithPoolingAndNoAttention,         config_class=_CONFIG_FOR_DOC,         modality="vision",      ...

[View in documentation](modeling_van.py_docs.md)

### `configuration_van`

Occurrences: 1

Context: ..._start_docstrings_to_model_forward, logging from .configuration_van import VanConfig   logger = logging.get_logger(__...

[View in documentation](modeling_van.py_docs.md)

### `depth_wise`

Occurrences: 4

Context: ...hannels, hidden_size, kernel_size=1)         self.depth_wise = nn.Conv2d(hidden_size, hidden_size, kernel_size...

[View in documentation](modeling_van.py_docs.md)

### `depth_wise_dilated`

Occurrences: 2

Context: ...ze=5, padding=2, groups=hidden_size)         self.depth_wise_dilated = nn.Conv2d(             hidden_size, hidden_size...

[View in documentation](modeling_van.py_docs.md)

### `drop_path`

Occurrences: 5

Context: ..._CLASS_EXPECTED_OUTPUT = "tabby, tabby cat"   def drop_path(input: torch.Tensor, drop_prob: float = 0.0, trai...

[View in documentation](modeling_van.py_docs.md)

### `drop_path_rate`

Occurrences: 10

Context: ...en_size: int,         mlp_ratio: int = 4,         drop_path_rate: float = 0.5,     ):         super().__init__()  ...

[View in documentation](modeling_van.py_docs.md)

### `drop_path_rates`

Occurrences: 2

Context: ...hs         mlp_ratios = config.mlp_ratios         drop_path_rates = [             x.item() for x in torch.linspace(...

[View in documentation](modeling_van.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ..., tabby cat"   def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_van.py_docs.md)

### `dropout_rate`

Occurrences: 4

Context: ...s: int,         hidden_act: str = "gelu",         dropout_rate: float = 0.5,     ):         super().__init__()  ...

[View in documentation](modeling_van.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ...ot None else self.config.use_return_dict          encoder_outputs = self.encoder(             pixel_values,        ...

[View in documentation](modeling_van.py_docs.md)

### `expected_output`

Occurrences: 2

Context: ...ONFIG_FOR_DOC,         modality="vision",         expected_output=_EXPECTED_OUTPUT_SHAPE,     )     def forward(   ...

[View in documentation](modeling_van.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_van.py_docs.md)

### `fan_out`

Occurrences: 3

Context: ...  elif isinstance(module, nn.Conv2d):             fan_out = module.kernel_size[0] * module.kernel_size[1] *...

[View in documentation](modeling_van.py_docs.md)

### `forward`

Occurrences: 12

Context: ...t__()         self.drop_prob = drop_prob      def forward(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modeling_van.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...  configuration. Check out the [`~PreTrainedModel.from_pretrained`] method to load the model weights. """  VAN_INPU...

[View in documentation](modeling_van.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...iguration_van import VanConfig   logger = logging.get_logger(__name__)  # General docstring _CONFIG_FOR_DOC = ...

[View in documentation](modeling_van.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...den_size: int,         out_channels: int,         hidden_act: str = "gelu",         dropout_rate: float = 0.5,...

[View in documentation](modeling_van.py_docs.md)

### `hidden_size`

Occurrences: 45

Context: ...    """      def __init__(self, in_channels: int, hidden_size: int, patch_size: int = 7, stride: int = 4):     ...

[View in documentation](modeling_van.py_docs.md)

### `hidden_sizes`

Occurrences: 6

Context: ...ch_sizes         strides = config.strides         hidden_sizes = config.hidden_sizes         depths = config.dep...

[View in documentation](modeling_van.py_docs.md)

### `hidden_state`

Occurrences: 87

Context: ...lf, input: torch.Tensor) -> torch.Tensor:         hidden_state = self.convolution(input)         hidden_state = ...

[View in documentation](modeling_van.py_docs.md)

### `hidden_states`

Occurrences: 8

Context: ...self.drop_prob = drop_prob      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         return dr...

[View in documentation](modeling_van.py_docs.md)

### `in_channels`

Occurrences: 9

Context: ...pers/2106.13797).     """      def __init__(self, in_channels: int, hidden_size: int, patch_size: int = 7, stri...

[View in documentation](modeling_van.py_docs.md)

### `in_dense`

Occurrences: 2

Context: ...5,     ):         super().__init__()         self.in_dense = nn.Conv2d(in_channels, hidden_size, kernel_size...

[View in documentation](modeling_van.py_docs.md)

### `initial_value`

Occurrences: 3

Context: ...e inputs by a learnable parameter initialized by `initial_value`.     """      def __init__(self, hidden_size: in...

[View in documentation](modeling_van.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...port torch from torch import nn  from .... import initialization as init from ....activations import ACT2FN from ....

[View in documentation](modeling_van.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...init.trunc_normal_(module.weight, std=self.config.initializer_range)             if isinstance(module, nn.Linear) and...

[View in documentation](modeling_van.py_docs.md)

### `is_first_stage`

Occurrences: 2

Context: ...p_ratios, drop_path_rates)         ):             is_first_stage = num_stage == 0             in_channels = hidden...

[View in documentation](modeling_van.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_van.py_docs.md)

### `kernel_size`

Occurrences: 11

Context: ... nn.Conv2d(             in_channels, hidden_size, kernel_size=patch_size, stride=stride, padding=patch_size // ...

[View in documentation](modeling_van.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...e)          return BaseModelOutputWithNoAttention(last_hidden_state=hidden_state, hidden_states=all_hidden_states)   ...

[View in documentation](modeling_van.py_docs.md)

### `layer_norm_eps`

Occurrences: 2

Context: ...malization = nn.LayerNorm(hidden_size, eps=config.layer_norm_eps)      def forward(self, hidden_state: torch.Tenso...

[View in documentation](modeling_van.py_docs.md)

### `layer_scale_init_value`

Occurrences: 2

Context: ...ion_scaling = VanLayerScaling(hidden_size, config.layer_scale_init_value)         self.post_normalization = nn.BatchNorm2d...

[View in documentation](modeling_van.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modeling_van.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...nfig: VanConfig     base_model_prefix = "van"     main_input_name = "pixel_values"     supports_gradient_checkpoint...

[View in documentation](modeling_van.py_docs.md)

### `math`

Occurrences: 2

Context: ... Visual Attention Network (VAN) model."""  import math from collections import OrderedDict from typing i...

[View in documentation](modeling_van.py_docs.md)

### `mlp_expansion`

Occurrences: 2

Context: ...m_stage, (patch_size, stride, hidden_size, depth, mlp_expansion, drop_path_rate) in enumerate(             zip(pa...

[View in documentation](modeling_van.py_docs.md)

### `mlp_ratio`

Occurrences: 6

Context: ...fig: VanConfig,         hidden_size: int,         mlp_ratio: int = 4,         drop_path_rate: float = 0.5,   ...

[View in documentation](modeling_van.py_docs.md)

### `mlp_ratios`

Occurrences: 3

Context: ...dden_sizes         depths = config.depths         mlp_ratios = config.mlp_ratios         drop_path_rates = [  ...

[View in documentation](modeling_van.py_docs.md)

### `mlp_scaling`

Occurrences: 2

Context: ...n_act, config.dropout_rate         )         self.mlp_scaling = VanLayerScaling(hidden_size, config.layer_scale...

[View in documentation](modeling_van.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ... init from ....activations import ACT2FN from ....modeling_outputs import (     BaseModelOutputWithNoAttention,     ...

[View in documentation](modeling_van.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ImageClassifierOutputWithNoAttention, ) from ....modeling_utils import PreTrainedModel from ....utils import add_...

[View in documentation](modeling_van.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...upports_gradient_checkpointing = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_van.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...first_stage:                 in_channels = config.num_channels             self.stages.append(                 V...

[View in documentation](modeling_van.py_docs.md)

### `num_labels`

Occurrences: 5

Context: ...        nn.Linear(config.hidden_sizes[-1], config.num_labels) if config.num_labels > 0 else nn.Identity()     ...

[View in documentation](modeling_van.py_docs.md)

### `num_stage`

Occurrences: 3

Context: ...fig.depths), device="cpu")         ]          for num_stage, (patch_size, stride, hidden_size, depth, mlp_exp...

[View in documentation](modeling_van.py_docs.md)

### `out_channels`

Occurrences: 3

Context: ..._channels: int,         hidden_size: int,         out_channels: int,         hidden_act: str = "gelu",         d...

[View in documentation](modeling_van.py_docs.md)

### `out_dense`

Occurrences: 2

Context: ....dropout1 = nn.Dropout(dropout_rate)         self.out_dense = nn.Conv2d(hidden_size, out_channels, kernel_siz...

[View in documentation](modeling_van.py_docs.md)

### `output_hidden_states`

Occurrences: 14

Context: ...self,         hidden_state: torch.Tensor,         output_hidden_states: Optional[bool] = False,         return_dict: Opt...

[View in documentation](modeling_van.py_docs.md)

### `output_type`

Occurrences: 2

Context: ...(         checkpoint=_CHECKPOINT_FOR_DOC,         output_type=BaseModelOutputWithPoolingAndNoAttention,        ...

[View in documentation](modeling_van.py_docs.md)

### `patch_size`

Occurrences: 8

Context: ..._init__(self, in_channels: int, hidden_size: int, patch_size: int = 7, stride: int = 4):         super().__ini...

[View in documentation](modeling_van.py_docs.md)

### `patch_sizes`

Occurrences: 3

Context: ...)         self.stages = nn.ModuleList([])         patch_sizes = config.patch_sizes         strides = config.str...

[View in documentation](modeling_van.py_docs.md)

### `pixel_values`

Occurrences: 6

Context: ... base_model_prefix = "van"     main_input_name = "pixel_values"     supports_gradient_checkpointing = True      ...

[View in documentation](modeling_van.py_docs.md)

### `point_wise`

Occurrences: 2

Context: ...ding=9, groups=hidden_size         )         self.point_wise = nn.Conv2d(hidden_size, hidden_size, kernel_size...

[View in documentation](modeling_van.py_docs.md)

### `pooled_output`

Occurrences: 5

Context: ... # global average pooling, n c w h -> n c         pooled_output = last_hidden_state.mean(dim=[-2, -1])          i...

[View in documentation](modeling_van.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ... last_hidden_state=last_hidden_state,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_van.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @add_start_docstrings_to_model_forward(VAN...

[View in documentation](modeling_van.py_docs.md)

### `post_normalization`

Occurrences: 2

Context: ...size, config.layer_scale_init_value)         self.post_normalization = nn.BatchNorm2d(hidden_size)         self.mlp = ...

[View in documentation](modeling_van.py_docs.md)

### `post_projection`

Occurrences: 2

Context: ...rgeKernelAttentionLayer(hidden_size)         self.post_projection = nn.Conv2d(hidden_size, hidden_size, kernel_size...

[View in documentation](modeling_van.py_docs.md)

### `pre_normomalization`

Occurrences: 2

Context: ...p_path_rate > 0.0 else nn.Identity()         self.pre_normomalization = nn.BatchNorm2d(hidden_size)         self.attent...

[View in documentation](modeling_van.py_docs.md)

### `pre_projection`

Occurrences: 2

Context: ... "gelu"):         super().__init__()         self.pre_projection = nn.Sequential(             OrderedDict(        ...

[View in documentation](modeling_van.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_van.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...arameter(initial_value * torch.ones(hidden_size), requires_grad=True)      def forward(self, hidden_state: torch....

[View in documentation](modeling_van.py_docs.md)

### `return_dict`

Occurrences: 18

Context: ...ut_hidden_states: Optional[bool] = False,         return_dict: Optional[bool] = True,     ) -> Union[tuple, Bas...

[View in documentation](modeling_van.py_docs.md)

### `stage_module`

Occurrences: 2

Context: ...if output_hidden_states else None          for _, stage_module in enumerate(self.stages):             hidden_sta...

[View in documentation](modeling_van.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ... = "van"     main_input_name = "pixel_values"     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_van.py_docs.md)

### `torch`

Occurrences: 34

Context: ...edDict from typing import Optional, Union  import torch from torch import nn  from .... import initializa...

[View in documentation](modeling_van.py_docs.md)

### `trunc_normal_`

Occurrences: 1

Context: ...f isinstance(module, nn.Linear):             init.trunc_normal_(module.weight, std=self.config.initializer_range)...

[View in documentation](modeling_van.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ort math from collections import OrderedDict from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_van.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          encoder_outputs = self.encoder(         ...

[View in documentation](modeling_van.py_docs.md)

### `with`

Occurrences: 10

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modeling_van.py_docs.md)

