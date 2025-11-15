# Keywords: modeling_dinov3_convnext.py

**File**: `src/transformers/models/dinov3_convnext/modeling_dinov3_convnext.py`
**Keywords extracted**: 94

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_outputs import BackboneOutput, B...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `BackboneMixin`

Occurrences: 2

Context: ...ring, logging from ...utils.backbone_utils import BackboneMixin from ...utils.generic import can_return_tuple fro...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `BackboneOutput`

Occurrences: 3

Context: ...ons import ACT2FN from ...modeling_outputs import BackboneOutput, BaseModelOutputWithPoolingAndNoAttention from .....

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `BaseModelOutputWithPoolingAndNoAttention`

Occurrences: 3

Context: ...N from ...modeling_outputs import BackboneOutput, BaseModelOutputWithPoolingAndNoAttention from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `ConvNext`

Occurrences: 2

Context: ...s and # limitations under the License. """PyTorch ConvNext model."""  from typing import Optional  import nu...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `ConvNextDropPath`

Occurrences: 1

Context: ...om transformers.models.convnext.modeling_convnext.ConvNextDropPath with ConvNext->DINOv3ConvNext class DINOv3ConvNex...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `DINOv3ConvNextBackbone`

Occurrences: 2

Context: ...ates else None,         )   @auto_docstring class DINOv3ConvNextBackbone(DINOv3ConvNextPreTrainedModel, BackboneMixin):   ...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `DINOv3ConvNextConfig`

Occurrences: 8

Context: ..._tuple from .configuration_dinov3_convnext import DINOv3ConvNextConfig   logger = logging.get_logger(__name__)   # Copie...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `DINOv3ConvNextDropPath`

Occurrences: 2

Context: ...vNextDropPath with ConvNext->DINOv3ConvNext class DINOv3ConvNextDropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `DINOv3ConvNextLayer`

Occurrences: 4

Context: ...forward(features)         return features   class DINOv3ConvNextLayer(nn.Module):     """This corresponds to the `Block...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `DINOv3ConvNextLayerNorm`

Occurrences: 4

Context: ...str:         return f"p={self.drop_prob}"   class DINOv3ConvNextLayerNorm(nn.LayerNorm):     r"""LayerNorm that supports tw...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `DINOv3ConvNextModel`

Occurrences: 2

Context: ...g.layer_scale_init_value)   @auto_docstring class DINOv3ConvNextModel(DINOv3ConvNextPreTrainedModel):     def __init__(...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `DINOv3ConvNextPreTrainedModel`

Occurrences: 4

Context: ...)         return features   @auto_docstring class DINOv3ConvNextPreTrainedModel(PreTrainedModel):     config: DINOv3ConvNextConfi...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `DINOv3ConvNextStage`

Occurrences: 3

Context: ...op_path(features)         return features   class DINOv3ConvNextStage(nn.Module):     """ """      def __init__(self, c...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `DwConv`

Occurrences: 2

Context: ...There are two equivalent implementations:      1) DwConv, LayerNorm (channels_first), Conv, GELU, Conv (al...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...   def forward(         self, pixel_values: torch.FloatTensor, output_hidden_states: Optional[bool] = None     ...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...f-8 # Copyright 2025 Meta Platforms, Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...lf.drop_prob}"   class DINOv3ConvNextLayerNorm(nn.LayerNorm):     r"""LayerNorm that supports two data format...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `ModuleList`

Occurrences: 5

Context: ...idx == 0:             self.downsample_layers = nn.ModuleList(                 [                     nn.Conv2d(...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...nnels_last", "channels_first"]:             raise NotImplementedError(f"Unsupported data format: {data_format}")       ...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `Optional`

Occurrences: 4

Context: ..."""PyTorch ConvNext model."""  from typing import Optional  import numpy as np import torch from torch impor...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...olingAndNoAttention from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...rmissions and # limitations under the License. """PyTorch ConvNext model."""  from typing import Optional  ...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `__init__`

Occurrences: 12

Context: ...ied in main path of residual blocks)."""      def __init__(self, drop_prob: Optional[float] = None) -> None:...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...NOv3ConvNextLayer"]      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...annels)  # can be seen as a 1x1 conv         self.activation_fn = ACT2FN[config.hidden_act]         self.pointwis...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...tates or self.config.output_hidden_states         all_hidden_states = [hidden_states] if output_hidden_states else []...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from ...utils.backbone_utils import Back...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...tils import auto_docstring, logging from ...utils.backbone_utils import BackboneMixin from ...utils.generic import...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...ainedModel):     config: DINOv3ConvNextConfig     base_model_prefix = "dinov3_convnext"     main_input_name = "pixel_...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `batch_size`

Occurrences: 10

Context: .... channels_last corresponds to inputs with shape (batch_size, height,     width, channels) while channels_firs...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ...import BackboneMixin from ...utils.generic import can_return_tuple from .configuration_dinov3_convnext import DINOv3...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `channels_first`

Occurrences: 7

Context: ...orts two data formats: channels_last (default) or channels_first.     The ordering of the dimensions in the inputs...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `channels_last`

Occurrences: 5

Context: ...    r"""LayerNorm that supports two data formats: channels_last (default) or channels_first.     The ordering of ...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `data_format`

Occurrences: 8

Context: ...t, width).     """      def __init__(self, *args, data_format="channels_last", **kwargs):         super().__ini...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `depthwise_conv`

Occurrences: 2

Context: ...t = 0.0):         super().__init__()         self.depthwise_conv = nn.Conv2d(channels, channels, kernel_size=7, pa...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `downsample_layers`

Occurrences: 3

Context: ...idx]          if stage_idx == 0:             self.downsample_layers = nn.ModuleList(                 [               ...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `drop_path`

Occurrences: 10

Context: ...opied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `drop_path_rate`

Occurrences: 1

Context: ...)         drop_path_rates = np.linspace(0, config.drop_path_rate, num_total_layers).tolist()          self.layers ...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `drop_path_rates`

Occurrences: 2

Context: ...    num_total_layers = sum(config.depths)         drop_path_rates = np.linspace(0, config.drop_path_rate, num_total...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...beit.drop_path def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `feature_maps`

Occurrences: 4

Context: ...tch_size, channels, height, width) format         feature_maps: list[torch.Tensor] = []         for stage, hidde...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `forward`

Occurrences: 8

Context: ...t__()         self.drop_prob = drop_prob      def forward(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ....num_stages)])          self.post_init()      def get_input_embeddings(self):         return None      @can_return_tuple...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...xt import DINOv3ConvNextConfig   logger = logging.get_logger(__name__)   # Copied from transformers.models.bei...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...1 conv         self.activation_fn = ACT2FN[config.hidden_act]         self.pointwise_conv2 = nn.Linear(4 * cha...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `hidden_sizes`

Occurrences: 4

Context: ... super().__init__()          in_channels = config.hidden_sizes[stage_idx - 1] if stage_idx > 0 else config.num_c...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `hidden_states`

Occurrences: 26

Context: ...self.drop_prob = drop_prob      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         return dr...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `in_channels`

Occurrences: 3

Context: ...ge_idx: int):         super().__init__()          in_channels = config.hidden_sizes[stage_idx - 1] if stage_idx...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...onvnext"     main_input_name = "pixel_values"     input_modalities = "image"     _no_split_modules = ["DINOv3ConvNex...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `kernel_size`

Occurrences: 3

Context: ...lf.depthwise_conv = nn.Conv2d(channels, channels, kernel_size=7, padding=3, groups=channels)         self.layer...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...ModelOutputWithPoolingAndNoAttention(             last_hidden_state=hidden_states,             pooler_output=hidden_s...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `layer_norm`

Occurrences: 4

Context: ..._size=7, padding=3, groups=channels)         self.layer_norm = DINOv3ConvNextLayerNorm(channels, eps=config.la...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...rm = DINOv3ConvNextLayerNorm(channels, eps=config.layer_norm_eps)         self.pointwise_conv1 = nn.Linear(channel...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `layer_scale_init_value`

Occurrences: 2

Context: ...mma = nn.Parameter(torch.full((channels,), config.layer_scale_init_value), requires_grad=True)         self.drop_path = DI...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...fig     base_model_prefix = "dinov3_convnext"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `modeling_beit`

Occurrences: 1

Context: ..._name__)   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `modeling_convnext`

Occurrences: 1

Context: ...tput   # Copied from transformers.models.convnext.modeling_convnext.ConvNextDropPath with ConvNext->DINOv3ConvNext cl...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_outputs import BackboneOutput, BaseModelOutputWithPooling...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... BaseModelOutputWithPoolingAndNoAttention from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...lit_modules = ["DINOv3ConvNextLayer"]      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `num_channels`

Occurrences: 3

Context: ...sizes[stage_idx - 1] if stage_idx > 0 else config.num_channels         out_channels = config.hidden_sizes[stage_...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `num_features`

Occurrences: 1

Context: ...     super()._init_backbone(config)          self.num_features = [config.num_channels] + list(config.hidden_size...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `num_previous_layers`

Occurrences: 3

Context: ...m_stage_layers = config.depths[stage_idx]         num_previous_layers = sum(config.depths[:stage_idx])         num_tota...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `num_stage_layers`

Occurrences: 2

Context: ...ride=2),                 ]             )          num_stage_layers = config.depths[stage_idx]         num_previous_l...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `num_stages`

Occurrences: 2

Context: ...(config, stage_idx) for stage_idx in range(config.num_stages)])         self.layer_norm = nn.LayerNorm(config....

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `num_total_layers`

Occurrences: 2

Context: ...s_layers = sum(config.depths[:stage_idx])         num_total_layers = sum(config.depths)         drop_path_rates = np...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...xt model."""  from typing import Optional  import numpy as np import torch from torch import nn  from ......

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `out_channels`

Occurrences: 5

Context: ...if stage_idx > 0 else config.num_channels         out_channels = config.hidden_sizes[stage_idx]          if stag...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `out_features`

Occurrences: 1

Context: ... all_hidden_states):             if stage in self.out_features:                 feature_maps.append(hidden_state...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `output_hidden_states`

Occurrences: 12

Context: ...d(         self, pixel_values: torch.FloatTensor, output_hidden_states: Optional[bool] = None     ) -> BaseModelOutputWi...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...prefix = "dinov3_convnext"     main_input_name = "pixel_values"     input_modalities = "image"     _no_split_mod...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `pooled_output`

Occurrences: 4

Context: ... global representation, a.k.a [CLS] token         pooled_output = self.pool(hidden_states)          # (batch_size...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...     last_hidden_state=hidden_states,             pooler_output=hidden_states[:, 0],             hidden_states=tu...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `post_init`

Occurrences: 2

Context: ... self.pool = nn.AdaptiveAvgPool2d(1)         self.post_init()      @can_return_tuple     @auto_docstring     ...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...full((channels,), config.layer_scale_init_value), requires_grad=True)         self.drop_path = DINOv3ConvNextDrop...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `stage_idx`

Occurrences: 9

Context: ... def __init__(self, config: DINOv3ConvNextConfig, stage_idx: int):         super().__init__()          in_cha...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `stage_names`

Occurrences: 1

Context: ...= []         for stage, hidden_states in zip(self.stage_names, all_hidden_states):             if stage in self...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `torch`

Occurrences: 20

Context: ...typing import Optional  import numpy as np import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `transformers.models.beit.modeling_beit.drop_path`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `transformers.models.convnext.modeling_convnext.ConvNextDropPath`

Occurrences: 1

Context: ...* random_tensor     return output   # Copied from transformers.models.convnext.modeling_convnext.ConvNextDropPath with ConvNext->DINOv3ConvNext class DINOv3ConvNex...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

### `typing`

Occurrences: 1

Context: ... the License. """PyTorch ConvNext model."""  from typing import Optional  import numpy as np import torch ...

[View in documentation](modeling_dinov3_convnext.py_docs.md)

