# Keywords: modeling_convnextv2.py

**File**: `src/transformers/models/convnextv2/modeling_convnextv2.py`
**Keywords extracted**: 137

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_outputs import (     BackboneOut...

[View in documentation](modeling_convnextv2.py_docs.md)

### `AutoBackbone`

Occurrences: 2

Context: ... >>> from transformers import AutoImageProcessor, AutoBackbone         >>> import torch         >>> from PIL imp...

[View in documentation](modeling_convnextv2.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoImageProcessor, AutoBackbone         >>> import torch         >>...

[View in documentation](modeling_convnextv2.py_docs.md)

### `BackboneMixin`

Occurrences: 2

Context: ...ring, logging from ...utils.backbone_utils import BackboneMixin from ...utils.generic import can_return_tuple fro...

[View in documentation](modeling_convnextv2.py_docs.md)

### `BackboneOutput`

Occurrences: 3

Context: ...port ACT2FN from ...modeling_outputs import (     BackboneOutput,     BaseModelOutputWithNoAttention,     BaseMode...

[View in documentation](modeling_convnextv2.py_docs.md)

### `BaseModelOutputWithNoAttention`

Occurrences: 4

Context: ...modeling_outputs import (     BackboneOutput,     BaseModelOutputWithNoAttention,     BaseModelOutputWithPoolingAndNoAttention,   ...

[View in documentation](modeling_convnextv2.py_docs.md)

### `BaseModelOutputWithPoolingAndNoAttention`

Occurrences: 5

Context: ...neOutput,     BaseModelOutputWithNoAttention,     BaseModelOutputWithPoolingAndNoAttention,     ImageClassifierOutputWithNoAttention, ) from...

[View in documentation](modeling_convnextv2.py_docs.md)

### `BeitDropPath`

Occurrences: 1

Context: ...opied from transformers.models.beit.modeling_beit.BeitDropPath with Beit->ConvNextV2 class ConvNextV2DropPath(nn...

[View in documentation](modeling_convnextv2.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_convnextv2.py_docs.md)

### `ConvNext`

Occurrences: 7

Context: ...convnext.modeling_convnext.ConvNextLayerNorm with ConvNext->ConvNextV2 class ConvNextV2LayerNorm(nn.LayerNor...

[View in documentation](modeling_convnextv2.py_docs.md)

### `ConvNextBackbone`

Occurrences: 1

Context: ...om transformers.models.convnext.modeling_convnext.ConvNextBackbone with CONVNEXT->CONVNEXTV2,ConvNext->ConvNextV2,fa...

[View in documentation](modeling_convnextv2.py_docs.md)

### `ConvNextEmbeddings`

Occurrences: 1

Context: ...om transformers.models.convnext.modeling_convnext.ConvNextEmbeddings with ConvNext->ConvNextV2 class ConvNextV2Embeddi...

[View in documentation](modeling_convnextv2.py_docs.md)

### `ConvNextEncoder`

Occurrences: 1

Context: ...om transformers.models.convnext.modeling_convnext.ConvNextEncoder with ConvNext->ConvNextV2 class ConvNextV2Encoder...

[View in documentation](modeling_convnextv2.py_docs.md)

### `ConvNextForImageClassification`

Occurrences: 1

Context: ...om transformers.models.convnext.modeling_convnext.ConvNextForImageClassification with CONVNEXT->CONVNEXTV2,ConvNext->ConvNextV2,co...

[View in documentation](modeling_convnextv2.py_docs.md)

### `ConvNextLayerNorm`

Occurrences: 1

Context: ...om transformers.models.convnext.modeling_convnext.ConvNextLayerNorm with ConvNext->ConvNextV2 class ConvNextV2LayerNo...

[View in documentation](modeling_convnextv2.py_docs.md)

### `ConvNextModel`

Occurrences: 1

Context: ...om transformers.models.convnext.modeling_convnext.ConvNextModel with CONVNEXT->CONVNEXTV2, ConvNext->ConvNextV2 c...

[View in documentation](modeling_convnextv2.py_docs.md)

### `ConvNextStage`

Occurrences: 1

Context: ...om transformers.models.convnext.modeling_convnext.ConvNextStage with ConvNeXT->ConvNeXTV2, ConvNext->ConvNextV2 c...

[View in documentation](modeling_convnextv2.py_docs.md)

### `ConvNextV2Backbone`

Occurrences: 2

Context: ...t-tiny-224->facebook/convnextv2-tiny-1k-224 class ConvNextV2Backbone(ConvNextV2PreTrainedModel, BackboneMixin):     ha...

[View in documentation](modeling_convnextv2.py_docs.md)

### `ConvNextV2Config`

Occurrences: 4

Context: ...eturn_tuple from .configuration_convnextv2 import ConvNextV2Config   logger = logging.get_logger(__name__)   # Copie...

[View in documentation](modeling_convnextv2.py_docs.md)

### `ConvNextV2DropPath`

Occurrences: 2

Context: ...ing_beit.BeitDropPath with Beit->ConvNextV2 class ConvNextV2DropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_convnextv2.py_docs.md)

### `ConvNextV2Embeddings`

Occurrences: 3

Context: ...onvNextEmbeddings with ConvNext->ConvNextV2 class ConvNextV2Embeddings(nn.Module):     """This class is comparable to (a...

[View in documentation](modeling_convnextv2.py_docs.md)

### `ConvNextV2Encoder`

Occurrences: 3

Context: ...t.ConvNextEncoder with ConvNext->ConvNextV2 class ConvNextV2Encoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_convnextv2.py_docs.md)

### `ConvNextV2ForImageClassification`

Occurrences: 2

Context: ...2,ConvNext->ConvNextV2,convnext->convnextv2 class ConvNextV2ForImageClassification(ConvNextV2PreTrainedModel):     accepts_loss_kwar...

[View in documentation](modeling_convnextv2.py_docs.md)

### `ConvNextV2GRN`

Occurrences: 3

Context: ...str:         return f"p={self.drop_prob}"   class ConvNextV2GRN(nn.Module):     """GRN (Global Response Normaliza...

[View in documentation](modeling_convnextv2.py_docs.md)

### `ConvNextV2Layer`

Occurrences: 3

Context: ...orm(embeddings)         return embeddings   class ConvNextV2Layer(nn.Module):     """This corresponds to the `Block...

[View in documentation](modeling_convnextv2.py_docs.md)

### `ConvNextV2LayerNorm`

Occurrences: 5

Context: ...ConvNextLayerNorm with ConvNext->ConvNextV2 class ConvNextV2LayerNorm(nn.LayerNorm):     r"""LayerNorm that supports tw...

[View in documentation](modeling_convnextv2.py_docs.md)

### `ConvNextV2Model`

Occurrences: 3

Context: ... CONVNEXT->CONVNEXTV2, ConvNext->ConvNextV2 class ConvNextV2Model(ConvNextV2PreTrainedModel):     def __init__(self...

[View in documentation](modeling_convnextv2.py_docs.md)

### `ConvNextV2PreTrainedModel`

Occurrences: 5

Context: ...states=all_hidden_states)   @auto_docstring class ConvNextV2PreTrainedModel(PreTrainedModel):     config: ConvNextV2Config   ...

[View in documentation](modeling_convnextv2.py_docs.md)

### `ConvNextV2Stage`

Occurrences: 2

Context: ... ConvNeXT->ConvNeXTV2, ConvNext->ConvNextV2 class ConvNextV2Stage(nn.Module):     """ConvNeXTV2 stage, consisting o...

[View in documentation](modeling_convnextv2.py_docs.md)

### `DwConv`

Occurrences: 2

Context: ....      There are two equivalent implementations: [DwConv, LayerNorm (channels_first), Conv, GELU,1x1 Conv]...

[View in documentation](modeling_convnextv2.py_docs.md)

### `FloatTensor`

Occurrences: 5

Context: ...dim))      def forward(self, hidden_states: torch.FloatTensor) -> torch.FloatTensor:         # Compute and norm...

[View in documentation](modeling_convnextv2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...f-8 # Copyright 2023 Meta Platforms, Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_convnextv2.py_docs.md)

### `Image`

Occurrences: 2

Context: ...     >>> import torch         >>> from PIL import Image         >>> import requests          >>> url = "h...

[View in documentation](modeling_convnextv2.py_docs.md)

### `ImageClassifierOutputWithNoAttention`

Occurrences: 3

Context: ...    BaseModelOutputWithPoolingAndNoAttention,     ImageClassifierOutputWithNoAttention, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_convnextv2.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...ayer on top of the pooled features), e.g. for     ImageNet.     """ ) # Copied from transformers.models.conv...

[View in documentation](modeling_convnextv2.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...ConvNext->ConvNextV2 class ConvNextV2LayerNorm(nn.LayerNorm):     r"""LayerNorm that supports two data format...

[View in documentation](modeling_convnextv2.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...torch.FloatTensor] = None, labels: Optional[torch.LongTensor] = None, **kwargs     ) -> ImageClassifierOutputW...

[View in documentation](modeling_convnextv2.py_docs.md)

### `MaskFormer`

Occurrences: 1

Context: ...ackbone, to be used with frameworks like DETR and MaskFormer.     """ ) # Copied from transformers.models.conv...

[View in documentation](modeling_convnextv2.py_docs.md)

### `ModuleDict`

Occurrences: 1

Context: ...els_first")         self.hidden_states_norms = nn.ModuleDict(hidden_states_norms)          # initialize weight...

[View in documentation](modeling_convnextv2.py_docs.md)

### `ModuleList`

Occurrences: 4

Context: ...ide > 1:             self.downsampling_layer = nn.ModuleList(                 [                     ConvNextV2...

[View in documentation](modeling_convnextv2.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...nnels_last", "channels_first"]:             raise NotImplementedError(f"Unsupported data format: {data_format}")       ...

[View in documentation](modeling_convnextv2.py_docs.md)

### `Optional`

Occurrences: 8

Context: ..."PyTorch ConvNextV2 model."""  from typing import Optional  import torch from torch import nn  from ... impo...

[View in documentation](modeling_convnextv2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...tWithNoAttention, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_convnextv2.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...rmissions and # limitations under the License. """PyTorch ConvNextV2 model."""  from typing import Optional...

[View in documentation](modeling_convnextv2.py_docs.md)

### `SwinEmbeddings`

Occurrences: 1

Context: ...This class is comparable to (and inspired by) the SwinEmbeddings class     found in src/transformers/models/swin/m...

[View in documentation](modeling_convnextv2.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ..._channels != self.num_channels:             raise ValueError(                 "Make sure that the channel dime...

[View in documentation](modeling_convnextv2.py_docs.md)

### `__init__`

Occurrences: 20

Context: ...ied in main path of residual blocks)."""      def __init__(self, drop_prob: Optional[float] = None) -> None:...

[View in documentation](modeling_convnextv2.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...["ConvNextV2Layer"]      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_convnextv2.py_docs.md)

### `accepts_loss_kwargs`

Occurrences: 1

Context: ...ageClassification(ConvNextV2PreTrainedModel):     accepts_loss_kwargs = False      def __init__(self, config):         ...

[View in documentation](modeling_convnextv2.py_docs.md)

### `all_hidden_states`

Occurrences: 4

Context: ...     ) -> BaseModelOutputWithNoAttention:         all_hidden_states = [hidden_states] if output_hidden_states else No...

[View in documentation](modeling_convnextv2.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from ...utils.backbone_utils import Back...

[View in documentation](modeling_convnextv2.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...tils import auto_docstring, logging from ...utils.backbone_utils import BackboneMixin from ...utils.generic import...

[View in documentation](modeling_convnextv2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...reTrainedModel):     config: ConvNextV2Config     base_model_prefix = "convnextv2"     main_input_name = "pixel_value...

[View in documentation](modeling_convnextv2.py_docs.md)

### `batch_size`

Occurrences: 9

Context: .... channels_last corresponds to inputs with shape (batch_size, height,     width, channels) while channels_firs...

[View in documentation](modeling_convnextv2.py_docs.md)

### `can_return_tuple`

Occurrences: 4

Context: ...import BackboneMixin from ...utils.generic import can_return_tuple from .configuration_convnextv2 import ConvNextV2C...

[View in documentation](modeling_convnextv2.py_docs.md)

### `channels_first`

Occurrences: 8

Context: ...orts two data formats: channels_last (default) or channels_first.     The ordering of the dimensions in the inputs...

[View in documentation](modeling_convnextv2.py_docs.md)

### `channels_last`

Occurrences: 5

Context: ...    r"""LayerNorm that supports two data formats: channels_last (default) or channels_first.     The ordering of ...

[View in documentation](modeling_convnextv2.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...s.hidden_states,         )   @auto_docstring(     custom_intro="""     ConvNextV2 Model with an image classifica...

[View in documentation](modeling_convnextv2.py_docs.md)

### `data_format`

Occurrences: 9

Context: ...def __init__(self, normalized_shape, *, eps=1e-6, data_format="channels_last", **kwargs):         super().__ini...

[View in documentation](modeling_convnextv2.py_docs.md)

### `downsampling_layer`

Occurrences: 3

Context: ...s != out_channels or stride > 1:             self.downsampling_layer = nn.ModuleList(                 [               ...

[View in documentation](modeling_convnextv2.py_docs.md)

### `drop_path`

Occurrences: 10

Context: ...opied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_convnextv2.py_docs.md)

### `drop_path_rate`

Occurrences: 1

Context: ...t()             for x in torch.linspace(0, config.drop_path_rate, sum(config.depths), device="cpu").split(config.d...

[View in documentation](modeling_convnextv2.py_docs.md)

### `drop_path_rates`

Occurrences: 8

Context: ...depth (`int`): Number of residual blocks.         drop_path_rates(`list[float]`): Stochastic depth rates for each l...

[View in documentation](modeling_convnextv2.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...beit.drop_path def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_convnextv2.py_docs.md)

### `embedding_output`

Occurrences: 4

Context: ...rror("You have to specify pixel_values")          embedding_output = self.embeddings(pixel_values)         encoder_o...

[View in documentation](modeling_convnextv2.py_docs.md)

### `encoder_outputs`

Occurrences: 3

Context: ...ng_output = self.embeddings(pixel_values)         encoder_outputs: BaseModelOutputWithNoAttention = self.encoder(  ...

[View in documentation](modeling_convnextv2.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_convnextv2.py_docs.md)

### `feature_maps`

Occurrences: 4

Context: ...   hidden_states = outputs.hidden_states          feature_maps = []         for stage, hidden_state in zip(self....

[View in documentation](modeling_convnextv2.py_docs.md)

### `forward`

Occurrences: 12

Context: ...t__()         self.drop_prob = drop_prob      def forward(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modeling_convnextv2.py_docs.md)

### `found`

Occurrences: 1

Context: ...to (and inspired by) the SwinEmbeddings class     found in src/transformers/models/swin/modeling_swin.py....

[View in documentation](modeling_convnextv2.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ....raw)          >>> processor = AutoImageProcessor.from_pretrained("facebook/convnextv2-tiny-1k-224")         >>> mo...

[View in documentation](modeling_convnextv2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...nextv2 import ConvNextV2Config   logger = logging.get_logger(__name__)   # Copied from transformers.models.bei...

[View in documentation](modeling_convnextv2.py_docs.md)

### `global_features`

Occurrences: 3

Context: ...and normalize global spatial feature maps         global_features = torch.linalg.vector_norm(hidden_states, ord=2, ...

[View in documentation](modeling_convnextv2.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...ne(ConvNextV2PreTrainedModel, BackboneMixin):     has_attentions = False      def __init__(self, config):         ...

[View in documentation](modeling_convnextv2.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...ar(dim, 4 * dim)         self.act = ACT2FN[config.hidden_act]         self.grn = ConvNextV2GRN(4 * dim)       ...

[View in documentation](modeling_convnextv2.py_docs.md)

### `hidden_sizes`

Occurrences: 8

Context: ...n.Conv2d(             config.num_channels, config.hidden_sizes[0], kernel_size=config.patch_size, stride=config....

[View in documentation](modeling_convnextv2.py_docs.md)

### `hidden_state`

Occurrences: 4

Context: ...tes          feature_maps = []         for stage, hidden_state in zip(self.stage_names, hidden_states):         ...

[View in documentation](modeling_convnextv2.py_docs.md)

### `hidden_states`

Occurrences: 24

Context: ...self.drop_prob = drop_prob      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         return dr...

[View in documentation](modeling_convnextv2.py_docs.md)

### `hidden_states_norms`

Occurrences: 5

Context: ...er norms to hidden states of out_features         hidden_states_norms = {}         for stage, num_channels in zip(self....

[View in documentation](modeling_convnextv2.py_docs.md)

### `in_channels`

Occurrences: 6

Context: ...xtV2Config`]): Model configuration class.         in_channels (`int`): Number of input channels.         out_ch...

[View in documentation](modeling_convnextv2.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_convnextv2.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...vnextv2"     main_input_name = "pixel_values"     input_modalities = "image"     _no_split_modules = ["ConvNextV2Lay...

[View in documentation](modeling_convnextv2.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_convnextv2.py_docs.md)

### `kernel_size`

Occurrences: 5

Context: ...     config.num_channels, config.hidden_sizes[0], kernel_size=config.patch_size, stride=config.patch_size      ...

[View in documentation](modeling_convnextv2.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...s)          return BaseModelOutputWithNoAttention(last_hidden_state=hidden_states, hidden_states=all_hidden_states)  ...

[View in documentation](modeling_convnextv2.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...s] if output_hidden_states else None          for layer_module in self.stages:             hidden_states = layer...

[View in documentation](modeling_convnextv2.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ... nn.LayerNorm(config.hidden_sizes[-1], eps=config.layer_norm_eps)          # Initialize weights and apply final pr...

[View in documentation](modeling_convnextv2.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels=labels, pooled_logits=logits, config=self....

[View in documentation](modeling_convnextv2.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...V2Config     base_model_prefix = "convnextv2"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_convnextv2.py_docs.md)

### `modeling_beit`

Occurrences: 2

Context: ..._name__)   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop...

[View in documentation](modeling_convnextv2.py_docs.md)

### `modeling_convnext`

Occurrences: 7

Context: ...ates   # Copied from transformers.models.convnext.modeling_convnext.ConvNextLayerNorm with ConvNext->ConvNextV2 class...

[View in documentation](modeling_convnextv2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_outputs import (     BackboneOutput,     BaseModelOutputW...

[View in documentation](modeling_convnextv2.py_docs.md)

### `modeling_swin`

Occurrences: 1

Context: ...s class     found in src/transformers/models/swin/modeling_swin.py.     """      def __init__(self, config):     ...

[View in documentation](modeling_convnextv2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...  ImageClassifierOutputWithNoAttention, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_convnextv2.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...o_split_modules = ["ConvNextV2Layer"]      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_convnextv2.py_docs.md)

### `norm_features`

Occurrences: 2

Context: ..._states, ord=2, dim=(1, 2), keepdim=True)         norm_features = global_features / (global_features.mean(dim=-1,...

[View in documentation](modeling_convnextv2.py_docs.md)

### `normalized_shape`

Occurrences: 2

Context: ..., height, width).     """      def __init__(self, normalized_shape, *, eps=1e-6, data_format="channels_last", **kwar...

[View in documentation](modeling_convnextv2.py_docs.md)

### `num_channels`

Occurrences: 12

Context: ....patch_embeddings = nn.Conv2d(             config.num_channels, config.hidden_sizes[0], kernel_size=config.patch...

[View in documentation](modeling_convnextv2.py_docs.md)

### `num_features`

Occurrences: 1

Context: ....encoder = ConvNextV2Encoder(config)         self.num_features = [config.hidden_sizes[0]] + config.hidden_sizes ...

[View in documentation](modeling_convnextv2.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...):         super().__init__(config)          self.num_labels = config.num_labels         self.convnextv2 = Con...

[View in documentation](modeling_convnextv2.py_docs.md)

### `num_stages`

Occurrences: 1

Context: ...fig.hidden_sizes[0]         for i in range(config.num_stages):             out_chs = config.hidden_sizes[i]   ...

[View in documentation](modeling_convnextv2.py_docs.md)

### `out_channels`

Occurrences: 6

Context: ...annels (`int`): Number of input channels.         out_channels (`int`): Number of output channels.         depth...

[View in documentation](modeling_convnextv2.py_docs.md)

### `out_chs`

Occurrences: 3

Context: ...   for i in range(config.num_stages):             out_chs = config.hidden_sizes[i]             stage = Conv...

[View in documentation](modeling_convnextv2.py_docs.md)

### `out_features`

Occurrences: 2

Context: ...es          # Add layer norms to hidden states of out_features         hidden_states_norms = {}         for stag...

[View in documentation](modeling_convnextv2.py_docs.md)

### `output_hidden_states`

Occurrences: 14

Context: ...rward(         self, hidden_states: torch.Tensor, output_hidden_states: Optional[bool] = False     ) -> BaseModelOutputW...

[View in documentation](modeling_convnextv2.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ... config):         super().__init__()         self.patch_embeddings = nn.Conv2d(             config.num_channels, con...

[View in documentation](modeling_convnextv2.py_docs.md)

### `patch_size`

Occurrences: 2

Context: ...nnels, config.hidden_sizes[0], kernel_size=config.patch_size, stride=config.patch_size         )         self....

[View in documentation](modeling_convnextv2.py_docs.md)

### `pixel_values`

Occurrences: 12

Context: ...nels = config.num_channels      def forward(self, pixel_values: torch.FloatTensor) -> torch.Tensor:         num_...

[View in documentation](modeling_convnextv2.py_docs.md)

### `pooled_logits`

Occurrences: 1

Context: ...         loss = self.loss_function(labels=labels, pooled_logits=logits, config=self.config)          return Image...

[View in documentation](modeling_convnextv2.py_docs.md)

### `pooled_output`

Occurrences: 4

Context: ...l average pooling, (N, C, H, W) -> (N, C)         pooled_output = self.layernorm(last_hidden_state.mean([-2, -1])...

[View in documentation](modeling_convnextv2.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ... last_hidden_state=last_hidden_state,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_convnextv2.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      @can_return_tuple     @auto_docstring     ...

[View in documentation](modeling_convnextv2.py_docs.md)

### `prev_chs`

Occurrences: 3

Context: ...ice="cpu").split(config.depths)         ]         prev_chs = config.hidden_sizes[0]         for i in range(c...

[View in documentation](modeling_convnextv2.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_convnextv2.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_convnextv2.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...y-1k-224")          >>> inputs = processor(image, return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modeling_convnextv2.py_docs.md)

### `stage_names`

Occurrences: 1

Context: ... = []         for stage, hidden_state in zip(self.stage_names, hidden_states):             if stage in self.out...

[View in documentation](modeling_convnextv2.py_docs.md)

### `torch`

Occurrences: 29

Context: ...V2 model."""  from typing import Optional  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_convnextv2.py_docs.md)

### `transformers`

Occurrences: 11

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path...

[View in documentation](modeling_convnextv2.py_docs.md)

### `transformers.models.beit.modeling_beit.BeitDropPath`

Occurrences: 1

Context: ...* random_tensor     return output   # Copied from transformers.models.beit.modeling_beit.BeitDropPath with Beit->ConvNextV2 class ConvNextV2DropPath(nn...

[View in documentation](modeling_convnextv2.py_docs.md)

### `transformers.models.beit.modeling_beit.drop_path`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_convnextv2.py_docs.md)

### `transformers.models.convnext.modeling_convnext.ConvNextBackbone`

Occurrences: 1

Context: ...like DETR and MaskFormer.     """ ) # Copied from transformers.models.convnext.modeling_convnext.ConvNextBackbone with CONVNEXT->CONVNEXTV2,ConvNext->ConvNextV2,fa...

[View in documentation](modeling_convnextv2.py_docs.md)

### `transformers.models.convnext.modeling_convnext.ConvNextEmbeddings`

Occurrences: 1

Context: ...features)         return features   # Copied from transformers.models.convnext.modeling_convnext.ConvNextEmbeddings with ConvNext->ConvNextV2 class ConvNextV2Embeddi...

[View in documentation](modeling_convnextv2.py_docs.md)

### `transformers.models.convnext.modeling_convnext.ConvNextEncoder`

Occurrences: 1

Context: ...features)         return features   # Copied from transformers.models.convnext.modeling_convnext.ConvNextEncoder with ConvNext->ConvNextV2 class ConvNextV2Encoder...

[View in documentation](modeling_convnextv2.py_docs.md)

### `transformers.models.convnext.modeling_convnext.ConvNextForImageClassification`

Occurrences: 1

Context: ...), e.g. for     ImageNet.     """ ) # Copied from transformers.models.convnext.modeling_convnext.ConvNextForImageClassification with CONVNEXT->CONVNEXTV2,ConvNext->ConvNextV2,co...

[View in documentation](modeling_convnextv2.py_docs.md)

### `transformers.models.convnext.modeling_convnext.ConvNextLayerNorm`

Occurrences: 1

Context: ...tes          return hidden_states   # Copied from transformers.models.convnext.modeling_convnext.ConvNextLayerNorm with ConvNext->ConvNextV2 class ConvNextV2LayerNo...

[View in documentation](modeling_convnextv2.py_docs.md)

### `transformers.models.convnext.modeling_convnext.ConvNextModel`

Occurrences: 1

Context: ...ros_(module.bias)   @auto_docstring # Copied from transformers.models.convnext.modeling_convnext.ConvNextModel with CONVNEXT->CONVNEXTV2, ConvNext->ConvNextV2 c...

[View in documentation](modeling_convnextv2.py_docs.md)

### `transformers.models.convnext.modeling_convnext.ConvNextStage`

Occurrences: 1

Context: ...features)         return features   # Copied from transformers.models.convnext.modeling_convnext.ConvNextStage with ConvNeXT->ConvNeXTV2, ConvNext->ConvNextV2 c...

[View in documentation](modeling_convnextv2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...he License. """PyTorch ConvNextV2 model."""  from typing import Optional  import torch from torch import n...

[View in documentation](modeling_convnextv2.py_docs.md)

### `vector_norm`

Occurrences: 1

Context: ...ature maps         global_features = torch.linalg.vector_norm(hidden_states, ord=2, dim=(1, 2), keepdim=True)  ...

[View in documentation](modeling_convnextv2.py_docs.md)

