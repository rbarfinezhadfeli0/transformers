# Keywords: modeling_convnext.py

**File**: `src/transformers/models/convnext/modeling_convnext.py`
**Keywords extracted**: 123

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_outputs import (     BackboneOut...

[View in documentation](modeling_convnext.py_docs.md)

### `AutoBackbone`

Occurrences: 2

Context: ... >>> from transformers import AutoImageProcessor, AutoBackbone         >>> import torch         >>> from PIL imp...

[View in documentation](modeling_convnext.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoImageProcessor, AutoBackbone         >>> import torch         >>...

[View in documentation](modeling_convnext.py_docs.md)

### `BackboneMixin`

Occurrences: 2

Context: ...ring, logging from ...utils.backbone_utils import BackboneMixin from ...utils.generic import can_return_tuple fro...

[View in documentation](modeling_convnext.py_docs.md)

### `BackboneOutput`

Occurrences: 3

Context: ...port ACT2FN from ...modeling_outputs import (     BackboneOutput,     BaseModelOutputWithNoAttention,     BaseMode...

[View in documentation](modeling_convnext.py_docs.md)

### `BaseModelOutputWithNoAttention`

Occurrences: 4

Context: ...modeling_outputs import (     BackboneOutput,     BaseModelOutputWithNoAttention,     BaseModelOutputWithPoolingAndNoAttention,   ...

[View in documentation](modeling_convnext.py_docs.md)

### `BaseModelOutputWithPoolingAndNoAttention`

Occurrences: 5

Context: ...neOutput,     BaseModelOutputWithNoAttention,     BaseModelOutputWithPoolingAndNoAttention,     ImageClassifierOutputWithNoAttention, ) from...

[View in documentation](modeling_convnext.py_docs.md)

### `BeitDropPath`

Occurrences: 1

Context: ...opied from transformers.models.beit.modeling_beit.BeitDropPath with Beit->ConvNext class ConvNextDropPath(nn.Mod...

[View in documentation](modeling_convnext.py_docs.md)

### `ConvNeXt`

Occurrences: 1

Context: ...    )   @auto_docstring(     custom_intro="""     ConvNeXt backbone, to be used with frameworks like DETR an...

[View in documentation](modeling_convnext.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_convnext.py_docs.md)

### `ConvNext`

Occurrences: 3

Context: ...s and # limitations under the License. """PyTorch ConvNext model."""  from typing import Optional  import to...

[View in documentation](modeling_convnext.py_docs.md)

### `ConvNextBackbone`

Occurrences: 2

Context: ...meworks like DETR and MaskFormer.     """ ) class ConvNextBackbone(ConvNextPreTrainedModel, BackboneMixin):     has_...

[View in documentation](modeling_convnext.py_docs.md)

### `ConvNextConfig`

Occurrences: 4

Context: ..._return_tuple from .configuration_convnext import ConvNextConfig   logger = logging.get_logger(__name__)   # Copie...

[View in documentation](modeling_convnext.py_docs.md)

### `ConvNextDropPath`

Occurrences: 2

Context: ...eling_beit.BeitDropPath with Beit->ConvNext class ConvNextDropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_convnext.py_docs.md)

### `ConvNextEmbeddings`

Occurrences: 3

Context: ...forward(features)         return features   class ConvNextEmbeddings(nn.Module):     """This class is comparable to (a...

[View in documentation](modeling_convnext.py_docs.md)

### `ConvNextEncoder`

Occurrences: 3

Context: ...= layer(features)         return features   class ConvNextEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_convnext.py_docs.md)

### `ConvNextForImageClassification`

Occurrences: 2

Context: ...features), e.g. for     ImageNet.     """ ) class ConvNextForImageClassification(ConvNextPreTrainedModel):     accepts_loss_kwargs...

[View in documentation](modeling_convnext.py_docs.md)

### `ConvNextLayer`

Occurrences: 4

Context: ...orm(embeddings)         return embeddings   class ConvNextLayer(nn.Module):     """This corresponds to the `Block...

[View in documentation](modeling_convnext.py_docs.md)

### `ConvNextLayerNorm`

Occurrences: 5

Context: ...str:         return f"p={self.drop_prob}"   class ConvNextLayerNorm(nn.LayerNorm):     r"""LayerNorm that supports tw...

[View in documentation](modeling_convnext.py_docs.md)

### `ConvNextModel`

Occurrences: 3

Context: ...g.layer_scale_init_value)   @auto_docstring class ConvNextModel(ConvNextPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_convnext.py_docs.md)

### `ConvNextPreTrainedModel`

Occurrences: 5

Context: ...states=all_hidden_states)   @auto_docstring class ConvNextPreTrainedModel(PreTrainedModel):     config: ConvNextConfig     ...

[View in documentation](modeling_convnext.py_docs.md)

### `ConvNextStage`

Occurrences: 2

Context: ...op_path(features)         return features   class ConvNextStage(nn.Module):     """ConvNeXT stage, consisting of ...

[View in documentation](modeling_convnext.py_docs.md)

### `DwConv`

Occurrences: 2

Context: ....      There are two equivalent implementations: [DwConv, LayerNorm (channels_first), Conv, GELU,1x1 Conv]...

[View in documentation](modeling_convnext.py_docs.md)

### `FloatTensor`

Occurrences: 3

Context: ...annels      def forward(self, pixel_values: torch.FloatTensor) -> torch.Tensor:         num_channels = pixel_va...

[View in documentation](modeling_convnext.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...f-8 # Copyright 2022 Meta Platforms, Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_convnext.py_docs.md)

### `Image`

Occurrences: 2

Context: ...     >>> import torch         >>> from PIL import Image         >>> import requests          >>> url = "h...

[View in documentation](modeling_convnext.py_docs.md)

### `ImageClassifierOutputWithNoAttention`

Occurrences: 3

Context: ...    BaseModelOutputWithPoolingAndNoAttention,     ImageClassifierOutputWithNoAttention, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_convnext.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...ayer on top of the pooled features), e.g. for     ImageNet.     """ ) class ConvNextForImageClassification(C...

[View in documentation](modeling_convnext.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ..."p={self.drop_prob}"   class ConvNextLayerNorm(nn.LayerNorm):     r"""LayerNorm that supports two data format...

[View in documentation](modeling_convnext.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...torch.FloatTensor] = None, labels: Optional[torch.LongTensor] = None, **kwargs     ) -> ImageClassifierOutputW...

[View in documentation](modeling_convnext.py_docs.md)

### `MaskFormer`

Occurrences: 1

Context: ...ackbone, to be used with frameworks like DETR and MaskFormer.     """ ) class ConvNextBackbone(ConvNextPreTrai...

[View in documentation](modeling_convnext.py_docs.md)

### `ModuleDict`

Occurrences: 1

Context: ...els_first")         self.hidden_states_norms = nn.ModuleDict(hidden_states_norms)          # initialize weight...

[View in documentation](modeling_convnext.py_docs.md)

### `ModuleList`

Occurrences: 4

Context: ...ide > 1:             self.downsampling_layer = nn.ModuleList(                 [                     ConvNextLa...

[View in documentation](modeling_convnext.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...nnels_last", "channels_first"]:             raise NotImplementedError(f"Unsupported data format: {data_format}")       ...

[View in documentation](modeling_convnext.py_docs.md)

### `Optional`

Occurrences: 8

Context: ..."""PyTorch ConvNext model."""  from typing import Optional  import torch from torch import nn  from ... impo...

[View in documentation](modeling_convnext.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...tWithNoAttention, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_convnext.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...rmissions and # limitations under the License. """PyTorch ConvNext model."""  from typing import Optional  ...

[View in documentation](modeling_convnext.py_docs.md)

### `SwinEmbeddings`

Occurrences: 1

Context: ...This class is comparable to (and inspired by) the SwinEmbeddings class     found in src/transformers/models/swin/m...

[View in documentation](modeling_convnext.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ..._channels != self.num_channels:             raise ValueError(                 "Make sure that the channel dime...

[View in documentation](modeling_convnext.py_docs.md)

### `__init__`

Occurrences: 18

Context: ...ied in main path of residual blocks)."""      def __init__(self, drop_prob: Optional[float] = None) -> None:...

[View in documentation](modeling_convnext.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...ollected explicitly      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_convnext.py_docs.md)

### `accepts_loss_kwargs`

Occurrences: 1

Context: ...ImageClassification(ConvNextPreTrainedModel):     accepts_loss_kwargs = False      def __init__(self, config):         ...

[View in documentation](modeling_convnext.py_docs.md)

### `all_hidden_states`

Occurrences: 4

Context: ...     ) -> BaseModelOutputWithNoAttention:         all_hidden_states = [hidden_states] if output_hidden_states else No...

[View in documentation](modeling_convnext.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from ...utils.backbone_utils import Back...

[View in documentation](modeling_convnext.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...tils import auto_docstring, logging from ...utils.backbone_utils import BackboneMixin from ...utils.generic import...

[View in documentation](modeling_convnext.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...(PreTrainedModel):     config: ConvNextConfig     base_model_prefix = "convnext"     main_input_name = "pixel_values"...

[View in documentation](modeling_convnext.py_docs.md)

### `batch_size`

Occurrences: 5

Context: .... channels_last corresponds to inputs with shape (batch_size, height,     width, channels) while channels_firs...

[View in documentation](modeling_convnext.py_docs.md)

### `can_return_tuple`

Occurrences: 4

Context: ...import BackboneMixin from ...utils.generic import can_return_tuple from .configuration_convnext import ConvNextConfi...

[View in documentation](modeling_convnext.py_docs.md)

### `channels_first`

Occurrences: 8

Context: ...orts two data formats: channels_last (default) or channels_first.     The ordering of the dimensions in the inputs...

[View in documentation](modeling_convnext.py_docs.md)

### `channels_last`

Occurrences: 5

Context: ...    r"""LayerNorm that supports two data formats: channels_last (default) or channels_first.     The ordering of ...

[View in documentation](modeling_convnext.py_docs.md)

### `configuration_convnext`

Occurrences: 1

Context: ...om ...utils.generic import can_return_tuple from .configuration_convnext import ConvNextConfig   logger = logging.get_logg...

[View in documentation](modeling_convnext.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...s.hidden_states,         )   @auto_docstring(     custom_intro="""     ConvNext Model with an image classificati...

[View in documentation](modeling_convnext.py_docs.md)

### `data_format`

Occurrences: 9

Context: ...def __init__(self, normalized_shape, *, eps=1e-6, data_format="channels_last", **kwargs):         super().__ini...

[View in documentation](modeling_convnext.py_docs.md)

### `downsampling_layer`

Occurrences: 3

Context: ...s != out_channels or stride > 1:             self.downsampling_layer = nn.ModuleList(                 [               ...

[View in documentation](modeling_convnext.py_docs.md)

### `drop_path`

Occurrences: 10

Context: ...opied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_convnext.py_docs.md)

### `drop_path_rate`

Occurrences: 1

Context: ...t()             for x in torch.linspace(0, config.drop_path_rate, sum(config.depths), device="cpu").split(config.d...

[View in documentation](modeling_convnext.py_docs.md)

### `drop_path_rates`

Occurrences: 8

Context: ...depth (`int`): Number of residual blocks.         drop_path_rates(`list[float]`): Stochastic depth rates for each l...

[View in documentation](modeling_convnext.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...beit.drop_path def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_convnext.py_docs.md)

### `embedding_output`

Occurrences: 4

Context: ...rror("You have to specify pixel_values")          embedding_output = self.embeddings(pixel_values)         encoder_o...

[View in documentation](modeling_convnext.py_docs.md)

### `encoder_outputs`

Occurrences: 3

Context: ...ng_output = self.embeddings(pixel_values)         encoder_outputs: BaseModelOutputWithNoAttention = self.encoder(  ...

[View in documentation](modeling_convnext.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_convnext.py_docs.md)

### `feature_maps`

Occurrences: 4

Context: ...   hidden_states = outputs.hidden_states          feature_maps = []         for stage, hidden_state in zip(self....

[View in documentation](modeling_convnext.py_docs.md)

### `forward`

Occurrences: 11

Context: ...t__()         self.drop_prob = drop_prob      def forward(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modeling_convnext.py_docs.md)

### `found`

Occurrences: 1

Context: ...to (and inspired by) the SwinEmbeddings class     found in src/transformers/models/swin/modeling_swin.py....

[View in documentation](modeling_convnext.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ....raw)          >>> processor = AutoImageProcessor.from_pretrained("facebook/convnext-tiny-224")         >>> model =...

[View in documentation](modeling_convnext.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...convnext import ConvNextConfig   logger = logging.get_logger(__name__)   # Copied from transformers.models.bei...

[View in documentation](modeling_convnext.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...bone(ConvNextPreTrainedModel, BackboneMixin):     has_attentions = False      def __init__(self, config):         ...

[View in documentation](modeling_convnext.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...th linear layers         self.act = ACT2FN[config.hidden_act]         self.pwconv2 = nn.Linear(4 * dim, dim)  ...

[View in documentation](modeling_convnext.py_docs.md)

### `hidden_sizes`

Occurrences: 8

Context: ...n.Conv2d(             config.num_channels, config.hidden_sizes[0], kernel_size=config.patch_size, stride=config....

[View in documentation](modeling_convnext.py_docs.md)

### `hidden_state`

Occurrences: 4

Context: ...tes          feature_maps = []         for stage, hidden_state in zip(self.stage_names, hidden_states):         ...

[View in documentation](modeling_convnext.py_docs.md)

### `hidden_states`

Occurrences: 18

Context: ...self.drop_prob = drop_prob      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         return dr...

[View in documentation](modeling_convnext.py_docs.md)

### `hidden_states_norms`

Occurrences: 5

Context: ...er norms to hidden states of out_features         hidden_states_norms = {}         for stage, num_channels in zip(self....

[View in documentation](modeling_convnext.py_docs.md)

### `in_channels`

Occurrences: 6

Context: ...NextConfig`]): Model configuration class.         in_channels (`int`): Number of input channels.         out_ch...

[View in documentation](modeling_convnext.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_convnext.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...onvnext"     main_input_name = "pixel_values"     input_modalities = "image"     _no_split_modules = ["ConvNextLayer...

[View in documentation](modeling_convnext.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_convnext.py_docs.md)

### `kernel_size`

Occurrences: 5

Context: ...     config.num_channels, config.hidden_sizes[0], kernel_size=config.patch_size, stride=config.patch_size      ...

[View in documentation](modeling_convnext.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...s)          return BaseModelOutputWithNoAttention(last_hidden_state=hidden_states, hidden_states=all_hidden_states)  ...

[View in documentation](modeling_convnext.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...s] if output_hidden_states else None          for layer_module in self.stages:             hidden_states = layer...

[View in documentation](modeling_convnext.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ... nn.LayerNorm(config.hidden_sizes[-1], eps=config.layer_norm_eps)          # Initialize weights and apply final pr...

[View in documentation](modeling_convnext.py_docs.md)

### `layer_scale_init_value`

Occurrences: 3

Context: ...ale_parameter = (             nn.Parameter(config.layer_scale_init_value * torch.ones(dim), requires_grad=True)           ...

[View in documentation](modeling_convnext.py_docs.md)

### `layer_scale_parameter`

Occurrences: 5

Context: ...lf.pwconv2 = nn.Linear(4 * dim, dim)         self.layer_scale_parameter = (             nn.Parameter(config.layer_scale_i...

[View in documentation](modeling_convnext.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels=labels, pooled_logits=logits, config=self....

[View in documentation](modeling_convnext.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...NextConfig     base_model_prefix = "convnext"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_convnext.py_docs.md)

### `modeling_beit`

Occurrences: 2

Context: ..._name__)   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop...

[View in documentation](modeling_convnext.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_outputs import (     BackboneOutput,     BaseModelOutputW...

[View in documentation](modeling_convnext.py_docs.md)

### `modeling_swin`

Occurrences: 1

Context: ...s class     found in src/transformers/models/swin/modeling_swin.py.     """      def __init__(self, config):     ...

[View in documentation](modeling_convnext.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...  ImageClassifierOutputWithNoAttention, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_convnext.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...idden states are collected explicitly      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_convnext.py_docs.md)

### `normalized_shape`

Occurrences: 2

Context: ..., height, width).     """      def __init__(self, normalized_shape, *, eps=1e-6, data_format="channels_last", **kwar...

[View in documentation](modeling_convnext.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ....patch_embeddings = nn.Conv2d(             config.num_channels, config.hidden_sizes[0], kernel_size=config.patch...

[View in documentation](modeling_convnext.py_docs.md)

### `num_features`

Occurrences: 1

Context: ...lf.encoder = ConvNextEncoder(config)         self.num_features = [config.hidden_sizes[0]] + config.hidden_sizes ...

[View in documentation](modeling_convnext.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...):         super().__init__(config)          self.num_labels = config.num_labels         self.convnext = ConvN...

[View in documentation](modeling_convnext.py_docs.md)

### `num_stages`

Occurrences: 1

Context: ...fig.hidden_sizes[0]         for i in range(config.num_stages):             out_chs = config.hidden_sizes[i]   ...

[View in documentation](modeling_convnext.py_docs.md)

### `out_channels`

Occurrences: 6

Context: ...annels (`int`): Number of input channels.         out_channels (`int`): Number of output channels.         depth...

[View in documentation](modeling_convnext.py_docs.md)

### `out_chs`

Occurrences: 3

Context: ...   for i in range(config.num_stages):             out_chs = config.hidden_sizes[i]             stage = Conv...

[View in documentation](modeling_convnext.py_docs.md)

### `out_features`

Occurrences: 2

Context: ...es          # Add layer norms to hidden states of out_features         hidden_states_norms = {}         for stag...

[View in documentation](modeling_convnext.py_docs.md)

### `output_hidden_states`

Occurrences: 14

Context: ...rward(         self, hidden_states: torch.Tensor, output_hidden_states: Optional[bool] = False     ) -> BaseModelOutputW...

[View in documentation](modeling_convnext.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ... config):         super().__init__()         self.patch_embeddings = nn.Conv2d(             config.num_channels, con...

[View in documentation](modeling_convnext.py_docs.md)

### `patch_size`

Occurrences: 2

Context: ...nnels, config.hidden_sizes[0], kernel_size=config.patch_size, stride=config.patch_size         )         self....

[View in documentation](modeling_convnext.py_docs.md)

### `pixel_values`

Occurrences: 12

Context: ...nels = config.num_channels      def forward(self, pixel_values: torch.FloatTensor) -> torch.Tensor:         num_...

[View in documentation](modeling_convnext.py_docs.md)

### `pooled_logits`

Occurrences: 1

Context: ...         loss = self.loss_function(labels=labels, pooled_logits=logits, config=self.config)          return Image...

[View in documentation](modeling_convnext.py_docs.md)

### `pooled_output`

Occurrences: 4

Context: ...l average pooling, (N, C, H, W) -> (N, C)         pooled_output = self.layernorm(last_hidden_state.mean([-2, -1])...

[View in documentation](modeling_convnext.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ... last_hidden_state=last_hidden_state,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_convnext.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      @can_return_tuple     @auto_docstring     ...

[View in documentation](modeling_convnext.py_docs.md)

### `prev_chs`

Occurrences: 3

Context: ...ice="cpu").split(config.depths)         ]         prev_chs = config.hidden_sizes[0]         for i in range(c...

[View in documentation](modeling_convnext.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_convnext.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_convnext.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...(config.layer_scale_init_value * torch.ones(dim), requires_grad=True)             if config.layer_scale_init_valu...

[View in documentation](modeling_convnext.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...tiny-224")          >>> inputs = processor(image, return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modeling_convnext.py_docs.md)

### `stage_names`

Occurrences: 1

Context: ... = []         for stage, hidden_state in zip(self.stage_names, hidden_states):             if stage in self.out...

[View in documentation](modeling_convnext.py_docs.md)

### `torch`

Occurrences: 25

Context: ...xt model."""  from typing import Optional  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_convnext.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path...

[View in documentation](modeling_convnext.py_docs.md)

### `transformers.models.beit.modeling_beit.BeitDropPath`

Occurrences: 1

Context: ...* random_tensor     return output   # Copied from transformers.models.beit.modeling_beit.BeitDropPath with Beit->ConvNext class ConvNextDropPath(nn.Mod...

[View in documentation](modeling_convnext.py_docs.md)

### `transformers.models.beit.modeling_beit.drop_path`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_convnext.py_docs.md)

### `typing`

Occurrences: 1

Context: ... the License. """PyTorch ConvNext model."""  from typing import Optional  import torch from torch import n...

[View in documentation](modeling_convnext.py_docs.md)

