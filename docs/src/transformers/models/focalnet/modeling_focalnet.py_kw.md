# Keywords: modeling_focalnet.py

**File**: `src/transformers/models/focalnet/modeling_focalnet.py`
**Keywords extracted**: 185

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_focalnet.py_docs.md)

### `AutoBackbone`

Occurrences: 2

Context: ... >>> from transformers import AutoImageProcessor, AutoBackbone         >>> import torch         >>> from PIL imp...

[View in documentation](modeling_focalnet.py_docs.md)

### `AutoImageProcessor`

Occurrences: 4

Context: ...   ```python         >>> from transformers import AutoImageProcessor, FocalNetConfig, FocalNetForMaskedImageModeling  ...

[View in documentation](modeling_focalnet.py_docs.md)

### `BackboneMixin`

Occurrences: 2

Context: ...ring, logging from ...utils.backbone_utils import BackboneMixin from .configuration_focalnet import FocalNetConfi...

[View in documentation](modeling_focalnet.py_docs.md)

### `BackboneOutput`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BackboneOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_focalnet.py_docs.md)

### `BeitDropPath`

Occurrences: 1

Context: ...opied from transformers.models.beit.modeling_beit.BeitDropPath with Beit->FocalNet class FocalNetDropPath(nn.Mod...

[View in documentation](modeling_focalnet.py_docs.md)

### `BoolTensor`

Occurrences: 5

Context: ...rch.FloatTensor], bool_masked_pos: Optional[torch.BoolTensor] = None     ) -> tuple[torch.Tensor]:         emb...

[View in documentation](modeling_focalnet.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_focalnet.py_docs.md)

### `FloatTensor`

Occurrences: 33

Context: ...    r"""     reshaped_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned when `output_hidden_state...

[View in documentation](modeling_focalnet.py_docs.md)

### `FocalNet`

Occurrences: 10

Context: ...s and # limitations under the License. """PyTorch FocalNet model."""  import collections.abc import math fro...

[View in documentation](modeling_focalnet.py_docs.md)

### `FocalNetBackbone`

Occurrences: 2

Context: ...d with frameworks like X-Decoder.     """ ) class FocalNetBackbone(FocalNetPreTrainedModel, BackboneMixin):     has_...

[View in documentation](modeling_focalnet.py_docs.md)

### `FocalNetConfig`

Occurrences: 6

Context: ...BackboneMixin from .configuration_focalnet import FocalNetConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_focalnet.py_docs.md)

### `FocalNetDropPath`

Occurrences: 2

Context: ...eling_beit.BeitDropPath with Beit->FocalNet class FocalNetDropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_focalnet.py_docs.md)

### `FocalNetEmbeddings`

Occurrences: 3

Context: ...Optional[tuple[torch.FloatTensor]] = None   class FocalNetEmbeddings(nn.Module):     """     Construct the patch embed...

[View in documentation](modeling_focalnet.py_docs.md)

### `FocalNetEncoder`

Occurrences: 2

Context: ...dimensions)          return stage_outputs   class FocalNetEncoder(nn.Module):     def __init__(self, config, grid_s...

[View in documentation](modeling_focalnet.py_docs.md)

### `FocalNetEncoderOutput`

Occurrences: 3

Context: ...ts, with potential hidden states.     """ ) class FocalNetEncoderOutput(ModelOutput):     r"""     reshaped_hidden_states...

[View in documentation](modeling_focalnet.py_docs.md)

### `FocalNetForImageClassification`

Occurrences: 2

Context: ...ed output) e.g. for     ImageNet.     """ ) class FocalNetForImageClassification(FocalNetPreTrainedModel):     # Copied from trans...

[View in documentation](modeling_focalnet.py_docs.md)

### `FocalNetForMaskedImageModeling`

Occurrences: 4

Context: ...h/image-pretraining).      </Tip>     """ ) class FocalNetForMaskedImageModeling(FocalNetPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_focalnet.py_docs.md)

### `FocalNetImageClassifierOutput`

Occurrences: 3

Context: ...outputs for image classification.     """ ) class FocalNetImageClassifierOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_focalnet.py_docs.md)

### `FocalNetLayer`

Occurrences: 3

Context: ...hidden_state)         return hidden_state   class FocalNetLayer(nn.Module):     r"""Focal Modulation Network laye...

[View in documentation](modeling_focalnet.py_docs.md)

### `FocalNetMaskedImageModelingOutput`

Occurrences: 3

Context: ...alNet masked image model outputs.     """ ) class FocalNetMaskedImageModelingOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_focalnet.py_docs.md)

### `FocalNetMlp`

Occurrences: 2

Context: ...ction_dropout(x_out)         return x_out   class FocalNetMlp(nn.Module):     def __init__(self, config, in_fea...

[View in documentation](modeling_focalnet.py_docs.md)

### `FocalNetModel`

Occurrences: 5

Context: ....config.layerscale_value)   @auto_docstring class FocalNetModel(FocalNetPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_focalnet.py_docs.md)

### `FocalNetModelOutput`

Occurrences: 3

Context: ...ooling of the last hidden states.     """ ) class FocalNetModelOutput(ModelOutput):     r"""     pooler_output (`torch....

[View in documentation](modeling_focalnet.py_docs.md)

### `FocalNetModulation`

Occurrences: 2

Context: ...str:         return f"p={self.drop_prob}"   class FocalNetModulation(nn.Module):     def __init__(self, config, index,...

[View in documentation](modeling_focalnet.py_docs.md)

### `FocalNetPatchEmbeddings`

Occurrences: 3

Context: ...per().__init__()          self.patch_embeddings = FocalNetPatchEmbeddings(             config=config,             image_siz...

[View in documentation](modeling_focalnet.py_docs.md)

### `FocalNetPreTrainedModel`

Occurrences: 6

Context: ..._hidden_states,         )   @auto_docstring class FocalNetPreTrainedModel(PreTrainedModel):     config: FocalNetConfig     ...

[View in documentation](modeling_focalnet.py_docs.md)

### `FocalNetStage`

Occurrences: 3

Context: ...))         )          return hidden_state   class FocalNetStage(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_focalnet.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BackboneOutput fr...

[View in documentation](modeling_focalnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2023 Microsoft Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_focalnet.py_docs.md)

### `Image`

Occurrences: 4

Context: ...     >>> import torch         >>> from PIL import Image         >>> import requests          >>> url = "h...

[View in documentation](modeling_focalnet.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...r layer on top of the pooled output) e.g. for     ImageNet.     """ ) class FocalNetForImageClassification(F...

[View in documentation](modeling_focalnet.py_docs.md)

### `LayerNorm`

Occurrences: 6

Context: ... use_mask_token else None          self.norm = nn.LayerNorm(config.embed_dim, eps=config.layer_norm_eps)     ...

[View in documentation](modeling_focalnet.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...oatTensor] = None,         labels: Optional[torch.LongTensor] = None,         output_hidden_states: Optional[b...

[View in documentation](modeling_focalnet.py_docs.md)

### `ModelOutput`

Occurrences: 5

Context: ...utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging from ...utils.backbone_u...

[View in documentation](modeling_focalnet.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...rojection_dropout)         self.focal_layers = nn.ModuleList()          self.kernel_sizes = []         for k i...

[View in documentation](modeling_focalnet.py_docs.md)

### `Optional`

Occurrences: 37

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_focalnet.py_docs.md)

### `PixelShuffle`

Occurrences: 1

Context: ...nels, kernel_size=1             ),             nn.PixelShuffle(config.encoder_stride),         )          # Init...

[View in documentation](modeling_focalnet.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...port BackboneOutput from ...modeling_utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_focalnet.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch FocalNet model."""  import collections.abc import...

[View in documentation](modeling_focalnet.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...egression if config.num_labels==1) scores (before SoftMax).     reshaped_hidden_states (`tuple(torch.FloatT...

[View in documentation](modeling_focalnet.py_docs.md)

### `SwinForImageClassification`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinForImageClassification.__init__ with Swin->FocalNet, swin->focalnet     ...

[View in documentation](modeling_focalnet.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ..._channels != self.num_channels:             raise ValueError(                 "Make sure that the channel dime...

[View in documentation](modeling_focalnet.py_docs.md)

### `__init__`

Occurrences: 25

Context: ...Optionally, also the mask token.     """      def __init__(self, config, use_mask_token=False):         supe...

[View in documentation](modeling_focalnet.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...= ["FocalNetStage"]      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_focalnet.py_docs.md)

### `add_norm`

Occurrences: 3

Context: ...         num_channels,         embed_dim,         add_norm=False,         use_conv_embed=False,         is_s...

[View in documentation](modeling_focalnet.py_docs.md)

### `add_pooling_layer`

Occurrences: 5

Context: ...h_size, hidden_size)`, *optional*, returned when `add_pooling_layer=True` is passed):         Average pooling of the ...

[View in documentation](modeling_focalnet.py_docs.md)

### `all_hidden_states`

Occurrences: 6

Context: ...) -> Union[tuple, FocalNetEncoderOutput]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_focalnet.py_docs.md)

### `all_reshaped_hidden_states`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_reshaped_hidden_states = () if output_hidden_states else None          i...

[View in documentation](modeling_focalnet.py_docs.md)

### `auto_docstring`

Occurrences: 14

Context: ...PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging from ...utils.backbone_utils import Back...

[View in documentation](modeling_focalnet.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...odelOutput, auto_docstring, logging from ...utils.backbone_utils import BackboneMixin from .configuration_focalnet...

[View in documentation](modeling_focalnet.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...(PreTrainedModel):     config: FocalNetConfig     base_model_prefix = "focalnet"     main_input_name = "pixel_values"...

[View in documentation](modeling_focalnet.py_docs.md)

### `batch_size`

Occurrences: 26

Context: ... for the output of each stage) of         shape `(batch_size, hidden_size, height, width)`.          Hidden-st...

[View in documentation](modeling_focalnet.py_docs.md)

### `bool_masked_pos`

Occurrences: 19

Context: ...nsor` of shape `(1,)`, *optional*, returned when `bool_masked_pos` is provided):         Masked image modeling (MLM...

[View in documentation](modeling_focalnet.py_docs.md)

### `collections.abc`

Occurrences: 3

Context: ...he License. """PyTorch FocalNet model."""  import collections.abc import math from dataclasses import dataclass fro...

[View in documentation](modeling_focalnet.py_docs.md)

### `configuration_focalnet`

Occurrences: 1

Context: .....utils.backbone_utils import BackboneMixin from .configuration_focalnet import FocalNetConfig   logger = logging.get_logg...

[View in documentation](modeling_focalnet.py_docs.md)

### `ctx_all`

Occurrences: 8

Context: ...l + 1), 1)          # context aggregation         ctx_all = 0         for level in range(self.focal_level):...

[View in documentation](modeling_focalnet.py_docs.md)

### `ctx_global`

Occurrences: 2

Context: ...x_all + ctx * gates[:, level : level + 1]         ctx_global = self.activation(ctx.mean(2, keepdim=True).mean(...

[View in documentation](modeling_focalnet.py_docs.md)

### `custom_intro`

Occurrences: 7

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     FocalNet encoder's outputs, with potentia...

[View in documentation](modeling_focalnet.py_docs.md)

### `dataclass`

Occurrences: 5

Context: ...llections.abc import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_focalnet.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...odel."""  import collections.abc import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_focalnet.py_docs.md)

### `drop_path`

Occurrences: 15

Context: ...opied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_focalnet.py_docs.md)

### `drop_path_rate`

Occurrences: 1

Context: ...dpr = [x.item() for x in torch.linspace(0, config.drop_path_rate, sum(config.depths), device="cpu")]         drop_...

[View in documentation](modeling_focalnet.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...beit.drop_path def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_focalnet.py_docs.md)

### `embed_dim`

Occurrences: 16

Context: ...    num_channels=config.num_channels,             embed_dim=config.embed_dim,             use_conv_embed=conf...

[View in documentation](modeling_focalnet.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...rror("You have to specify pixel_values")          embedding_output, input_dimensions = self.embeddings(pixel_values,...

[View in documentation](modeling_focalnet.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...values, bool_masked_pos=bool_masked_pos)          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_focalnet.py_docs.md)

### `encoder_stride`

Occurrences: 2

Context: ...    in_channels=num_features, out_channels=config.encoder_stride**2 * config.num_channels, kernel_size=1          ...

[View in documentation](modeling_focalnet.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_focalnet.py_docs.md)

### `feature_maps`

Occurrences: 5

Context: ..._states = outputs.reshaped_hidden_states          feature_maps = ()         for idx, stage in enumerate(self.sta...

[View in documentation](modeling_focalnet.py_docs.md)

### `focal_factor`

Occurrences: 4

Context: ...dule):     def __init__(self, config, index, dim, focal_factor=2, bias=True, projection_dropout=0.0):         su...

[View in documentation](modeling_focalnet.py_docs.md)

### `focal_layers`

Occurrences: 3

Context: ...out = nn.Dropout(projection_dropout)         self.focal_layers = nn.ModuleList()          self.kernel_sizes = []...

[View in documentation](modeling_focalnet.py_docs.md)

### `focal_level`

Occurrences: 7

Context: ...window = config.focal_windows[index]         self.focal_level = config.focal_levels[index]         self.focal_f...

[View in documentation](modeling_focalnet.py_docs.md)

### `focal_levels`

Occurrences: 1

Context: ..._windows[index]         self.focal_level = config.focal_levels[index]         self.focal_factor = focal_factor  ...

[View in documentation](modeling_focalnet.py_docs.md)

### `focal_window`

Occurrences: 2

Context: ...).__init__()          self.dim = dim         self.focal_window = config.focal_windows[index]         self.focal_...

[View in documentation](modeling_focalnet.py_docs.md)

### `focal_windows`

Occurrences: 1

Context: ...self.dim = dim         self.focal_window = config.focal_windows[index]         self.focal_level = config.focal_le...

[View in documentation](modeling_focalnet.py_docs.md)

### `forward`

Occurrences: 12

Context: ...= nn.Dropout(config.hidden_dropout_prob)      def forward(         self, pixel_values: Optional[torch.Float...

[View in documentation](modeling_focalnet.py_docs.md)

### `from`

Occurrences: 18

Context: ...Net model."""  import collections.abc import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_focalnet.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("microsoft/focalnet-base-simmim-window6-192")    ...

[View in documentation](modeling_focalnet.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.patch_embed...

[View in documentation](modeling_focalnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...focalnet import FocalNetConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_focalnet.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...num_stages)             ]         )          self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_focalnet.py_docs.md)

### `grid_size`

Occurrences: 5

Context: ...)         self.patch_grid = self.patch_embeddings.grid_size         self.mask_token = nn.Parameter(torch.zero...

[View in documentation](modeling_focalnet.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...bone(FocalNetPreTrainedModel, BackboneMixin):     has_attentions = False      def __init__(self, config: FocalNetC...

[View in documentation](modeling_focalnet.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...features)         self.activation = ACT2FN[config.hidden_act]         self.fc2 = nn.Linear(hidden_features, ou...

[View in documentation](modeling_focalnet.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 2

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)      def forward(         self, pixel_values: Op...

[View in documentation](modeling_focalnet.py_docs.md)

### `hidden_features`

Occurrences: 6

Context: ...ule):     def __init__(self, config, in_features, hidden_features=None, out_features=None, drop=0.0):         super...

[View in documentation](modeling_focalnet.py_docs.md)

### `hidden_size`

Occurrences: 11

Context: ...put of each stage) of         shape `(batch_size, hidden_size, height, width)`.          Hidden-states of the m...

[View in documentation](modeling_focalnet.py_docs.md)

### `hidden_sizes`

Occurrences: 1

Context: ...  self.num_features = [config.embed_dim] + config.hidden_sizes         self.focalnet = FocalNetModel(config)    ...

[View in documentation](modeling_focalnet.py_docs.md)

### `hidden_state`

Occurrences: 36

Context: ...eps=config.layer_norm_eps)      def forward(self, hidden_state):         """         Args:             hidden_st...

[View in documentation](modeling_focalnet.py_docs.md)

### `hidden_states`

Occurrences: 38

Context: ...den_state: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     re...

[View in documentation](modeling_focalnet.py_docs.md)

### `hidden_states_before_downsampling`

Occurrences: 7

Context: ..._module(hidden_states, input_dimensions)          hidden_states_before_downsampling = hidden_states         if self.downsample is not...

[View in documentation](modeling_focalnet.py_docs.md)

### `i_layer`

Occurrences: 4

Context: ...         config=config,                     index=i_layer,                     input_resolution=(grid_size[...

[View in documentation](modeling_focalnet.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...(requests.get(url, stream=True).raw)          >>> image_processor = AutoImageProcessor.from_pretrained("microsoft/f...

[View in documentation](modeling_focalnet.py_docs.md)

### `image_size`

Occurrences: 17

Context: ...mbeddings(             config=config,             image_size=config.image_size,             patch_size=config....

[View in documentation](modeling_focalnet.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...equential(             nn.Conv2d(                 in_channels=num_features, out_channels=config.encoder_stride*...

[View in documentation](modeling_focalnet.py_docs.md)

### `in_features`

Occurrences: 5

Context: ...NetMlp(nn.Module):     def __init__(self, config, in_features, hidden_features=None, out_features=None, drop=0....

[View in documentation](modeling_focalnet.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_focalnet.py_docs.md)

### `input_dimensions`

Occurrences: 13

Context: ...s_grad=True)      def forward(self, hidden_state, input_dimensions):         height, width = input_dimensions       ...

[View in documentation](modeling_focalnet.py_docs.md)

### `input_resolution`

Occurrences: 9

Context: ...`):             Number of input channels.         input_resolution (`tuple[int]`):             Input resolution.    ...

[View in documentation](modeling_focalnet.py_docs.md)

### `is_stem`

Occurrences: 4

Context: ...use_conv_embed=config.use_conv_embed,             is_stem=True,         )         self.patch_grid = self.pa...

[View in documentation](modeling_focalnet.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_focalnet.py_docs.md)

### `kernel_size`

Occurrences: 12

Context: ...fferently             if is_stem:                 kernel_size = 7                 padding = 2                 s...

[View in documentation](modeling_focalnet.py_docs.md)

### `kernel_sizes`

Occurrences: 2

Context: ...self.focal_layers = nn.ModuleList()          self.kernel_sizes = []         for k in range(self.focal_level):   ...

[View in documentation](modeling_focalnet.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...     include the spatial dimensions.     """      last_hidden_state: Optional[torch.FloatTensor] = None     hidden_st...

[View in documentation](modeling_focalnet.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...     height, width = input_dimensions         for layer_module in self.layers:             hidden_states = layer...

[View in documentation](modeling_focalnet.py_docs.md)

### `layer_norm_eps`

Occurrences: 6

Context: ....norm = nn.LayerNorm(config.embed_dim, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_focalnet.py_docs.md)

### `layerscale_value`

Occurrences: 4

Context: ...e:             self.gamma_1 = nn.Parameter(config.layerscale_value * torch.ones(dim), requires_grad=True)           ...

[View in documentation](modeling_focalnet.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modeling_focalnet.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...lNetConfig     base_model_prefix = "focalnet"     main_input_name = "pixel_values"     supports_gradient_checkpoint...

[View in documentation](modeling_focalnet.py_docs.md)

### `mask_token`

Occurrences: 4

Context: ...id = self.patch_embeddings.grid_size         self.mask_token = nn.Parameter(torch.zeros(1, 1, config.embed_dim...

[View in documentation](modeling_focalnet.py_docs.md)

### `mask_tokens`

Occurrences: 4

Context: ...      if bool_masked_pos is not None:             mask_tokens = self.mask_token.expand(batch_size, seq_len, -1)...

[View in documentation](modeling_focalnet.py_docs.md)

### `masked_im_loss`

Occurrences: 5

Context: ...l_values = self.decoder(sequence_output)          masked_im_loss = None         if bool_masked_pos is not None:   ...

[View in documentation](modeling_focalnet.py_docs.md)

### `math`

Occurrences: 2

Context: ...FocalNet model."""  import collections.abc import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_focalnet.py_docs.md)

### `maybe_pad`

Occurrences: 2

Context: ...      else:             self.norm = None      def maybe_pad(self, pixel_values, height, width):         if wi...

[View in documentation](modeling_focalnet.py_docs.md)

### `mlp_hidden_dim`

Occurrences: 2

Context: ...LayerNorm(dim, eps=config.layer_norm_eps)         mlp_hidden_dim = int(dim * config.mlp_ratio)         self.mlp = ...

[View in documentation](modeling_focalnet.py_docs.md)

### `mlp_ratio`

Occurrences: 1

Context: ...rm_eps)         mlp_hidden_dim = int(dim * config.mlp_ratio)         self.mlp = FocalNetMlp(config=config, in...

[View in documentation](modeling_focalnet.py_docs.md)

### `modeling_beit`

Occurrences: 2

Context: ...mensions   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop...

[View in documentation](modeling_focalnet.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_focalnet.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BackboneOutput from ...modeling_utils impo...

[View in documentation](modeling_focalnet.py_docs.md)

### `modeling_swin`

Occurrences: 1

Context: ...odel):     # Copied from transformers.models.swin.modeling_swin.SwinForImageClassification.__init__ with Swin->Fo...

[View in documentation](modeling_focalnet.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ......modeling_outputs import BackboneOutput from ...modeling_utils import PreTrainedModel from ...utils import Model...

[View in documentation](modeling_focalnet.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ..._no_split_modules = ["FocalNetStage"]      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_focalnet.py_docs.md)

### `normalize_modulator`

Occurrences: 3

Context: ...fig.use_post_layernorm_in_modulation         self.normalize_modulator = config.normalize_modulator          self.projec...

[View in documentation](modeling_focalnet.py_docs.md)

### `num_channels`

Occurrences: 24

Context: ...ction (`torch.FloatTensor` of shape `(batch_size, num_channels, height, width)`):         Reconstructed pixel va...

[View in documentation](modeling_focalnet.py_docs.md)

### `num_features`

Occurrences: 6

Context: ...self.num_stages = len(config.depths)         self.num_features = int(config.embed_dim * 2 ** (self.num_stages - ...

[View in documentation](modeling_focalnet.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...:         Classification (or regression if config.num_labels==1) loss.     logits (`torch.FloatTensor` of shap...

[View in documentation](modeling_focalnet.py_docs.md)

### `num_patches`

Occurrences: 8

Context: ...c.Iterable) else (patch_size, patch_size)         num_patches = (image_size[1] // patch_size[1]) * (image_size[...

[View in documentation](modeling_focalnet.py_docs.md)

### `num_stages`

Occurrences: 10

Context: ...it__()          self.config = config         self.num_stages = len(config.depths)          embed_dim = [config...

[View in documentation](modeling_focalnet.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...Conv2d(                 in_channels=num_features, out_channels=config.encoder_stride**2 * config.num_channels, k...

[View in documentation](modeling_focalnet.py_docs.md)

### `out_dim`

Occurrences: 2

Context: ...m_stages)]         dim = embed_dim[index]         out_dim = embed_dim[index + 1] if (index < self.num_stage...

[View in documentation](modeling_focalnet.py_docs.md)

### `out_features`

Occurrences: 5

Context: ...(self, config, in_features, hidden_features=None, out_features=None, drop=0.0):         super().__init__()      ...

[View in documentation](modeling_focalnet.py_docs.md)

### `output_dimensions`

Occurrences: 12

Context: ...    ) -> tuple[torch.Tensor]:         embeddings, output_dimensions = self.patch_embeddings(pixel_values)         emb...

[View in documentation](modeling_focalnet.py_docs.md)

### `output_hidden_states`

Occurrences: 35

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modeling_focalnet.py_docs.md)

### `output_hidden_states_before_downsampling`

Occurrences: 3

Context: ...ut_hidden_states: Optional[bool] = False,         output_hidden_states_before_downsampling: Optional[bool] = False,         return_dict: Opt...

[View in documentation](modeling_focalnet.py_docs.md)

### `pad_values`

Occurrences: 4

Context: ...  if width % self.patch_size[1] != 0:             pad_values = (0, self.patch_size[1] - width % self.patch_siz...

[View in documentation](modeling_focalnet.py_docs.md)

### `patch_embeddings`

Occurrences: 4

Context: ...=False):         super().__init__()          self.patch_embeddings = FocalNetPatchEmbeddings(             config=con...

[View in documentation](modeling_focalnet.py_docs.md)

### `patch_grid`

Occurrences: 2

Context: ...             is_stem=True,         )         self.patch_grid = self.patch_embeddings.grid_size         self.ma...

[View in documentation](modeling_focalnet.py_docs.md)

### `patch_size`

Occurrences: 28

Context: ...        image_size=config.image_size,             patch_size=config.patch_size,             num_channels=confi...

[View in documentation](modeling_focalnet.py_docs.md)

### `pixel_values`

Occurrences: 28

Context: ...den_dropout_prob)      def forward(         self, pixel_values: Optional[torch.FloatTensor], bool_masked_pos: Op...

[View in documentation](modeling_focalnet.py_docs.md)

### `pooled_output`

Occurrences: 8

Context: ...output = self.layernorm(sequence_output)          pooled_output = None         if self.pooler is not None:       ...

[View in documentation](modeling_focalnet.py_docs.md)

### `pooler_output`

Occurrences: 3

Context: ...ss FocalNetModelOutput(ModelOutput):     r"""     pooler_output (`torch.FloatTensor` of shape `(batch_size, hidde...

[View in documentation](modeling_focalnet.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_focalnet.py_docs.md)

### `projection_context`

Occurrences: 2

Context: ...+ (self.focal_level + 1), bias=bias)         self.projection_context = nn.Conv2d(dim, dim, kernel_size=1, stride=1, bi...

[View in documentation](modeling_focalnet.py_docs.md)

### `projection_dropout`

Occurrences: 5

Context: ...f, config, index, dim, focal_factor=2, bias=True, projection_dropout=0.0):         super().__init__()          self.di...

[View in documentation](modeling_focalnet.py_docs.md)

### `projection_in`

Occurrences: 2

Context: ...ulator = config.normalize_modulator          self.projection_in = nn.Linear(dim, 2 * dim + (self.focal_level + 1)...

[View in documentation](modeling_focalnet.py_docs.md)

### `projection_out`

Occurrences: 2

Context: ...         self.activation = nn.GELU()         self.projection_out = nn.Linear(dim, dim)         self.projection_dro...

[View in documentation](modeling_focalnet.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_focalnet.py_docs.md)

### `reconstructed_pixel_values`

Occurrences: 6

Context: ...ool_masked_pos=bool_masked_pos)         >>> loss, reconstructed_pixel_values = outputs.loss, outputs.logits         >>> list(r...

[View in documentation](modeling_focalnet.py_docs.md)

### `reconstruction_loss`

Occurrences: 2

Context: ...          .contiguous()             )             reconstruction_loss = nn.functional.l1_loss(pixel_values, reconstruct...

[View in documentation](modeling_focalnet.py_docs.md)

### `repeat_interleave`

Occurrences: 2

Context: ...         mask = (                 bool_masked_pos.repeat_interleave(self.config.patch_size, 1)                 .repea...

[View in documentation](modeling_focalnet.py_docs.md)

### `requests`

Occurrences: 4

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_focalnet.py_docs.md)

### `requires_grad`

Occurrences: 2

Context: ...ameter(config.layerscale_value * torch.ones(dim), requires_grad=True)             self.gamma_2 = nn.Parameter(con...

[View in documentation](modeling_focalnet.py_docs.md)

### `reshaped_hidden_state`

Occurrences: 12

Context: ...     # rearrange b (h w) c -> b c h w             reshaped_hidden_state = hidden_states.view(batch_size, *input_dimension...

[View in documentation](modeling_focalnet.py_docs.md)

### `reshaped_hidden_states`

Occurrences: 16

Context: ... FocalNetEncoderOutput(ModelOutput):     r"""     reshaped_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_focalnet.py_docs.md)

### `return_dict`

Occurrences: 29

Context: ...ore_downsampling: Optional[bool] = False,         return_dict: Optional[bool] = True,     ) -> Union[tuple, Foc...

[View in documentation](modeling_focalnet.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ... >>> pixel_values = image_processor(images=image, return_tensors="pt").pixel_values         >>> # create random bo...

[View in documentation](modeling_focalnet.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...dings = self.norm(embeddings)         batch_size, seq_len, _ = embeddings.size()          if bool_masked_po...

[View in documentation](modeling_focalnet.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...transpose(1, 2)         batch_size, num_channels, sequence_length = sequence_output.shape         height = width = ...

[View in documentation](modeling_focalnet.py_docs.md)

### `sequence_output`

Occurrences: 13

Context: ...      return_dict=return_dict,         )          sequence_output = encoder_outputs[0]         sequence_output = se...

[View in documentation](modeling_focalnet.py_docs.md)

### `stage_module`

Occurrences: 2

Context: ...tates += (reshaped_hidden_state,)          for i, stage_module in enumerate(self.stages):             stage_outp...

[View in documentation](modeling_focalnet.py_docs.md)

### `stage_names`

Occurrences: 1

Context: ...aps = ()         for idx, stage in enumerate(self.stage_names):             if stage in self.out_features:     ...

[View in documentation](modeling_focalnet.py_docs.md)

### `stage_outputs`

Occurrences: 6

Context: ...ensions = (height, width, height, width)          stage_outputs = (hidden_states, hidden_states_before_downsampli...

[View in documentation](modeling_focalnet.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...ocalnet"     main_input_name = "pixel_values"     supports_gradient_checkpointing = True     _no_split_modules = ["FocalNetStage"] ...

[View in documentation](modeling_focalnet.py_docs.md)

### `torch`

Occurrences: 63

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_focalnet.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...urn embeddings, output_dimensions   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path...

[View in documentation](modeling_focalnet.py_docs.md)

### `transformers.models.beit.modeling_beit.BeitDropPath`

Occurrences: 1

Context: ...* random_tensor     return output   # Copied from transformers.models.beit.modeling_beit.BeitDropPath with Beit->FocalNet class FocalNetDropPath(nn.Mod...

[View in documentation](modeling_focalnet.py_docs.md)

### `transformers.models.beit.modeling_beit.drop_path`

Occurrences: 1

Context: ...urn embeddings, output_dimensions   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_focalnet.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinForImageClassification.__init__`

Occurrences: 1

Context: ...ation(FocalNetPreTrainedModel):     # Copied from transformers.models.swin.modeling_swin.SwinForImageClassification.__init__ with Swin->FocalNet, swin->focalnet     def __ini...

[View in documentation](modeling_focalnet.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...             mask = bool_masked_pos.unsqueeze(-1).type_as(mask_tokens)             embeddings = embeddings ...

[View in documentation](modeling_focalnet.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_focalnet.py_docs.md)

### `use_conv_embed`

Occurrences: 6

Context: ...          embed_dim=config.embed_dim,             use_conv_embed=config.use_conv_embed,             is_stem=True, ...

[View in documentation](modeling_focalnet.py_docs.md)

### `use_layerscale`

Occurrences: 2

Context: ... 1.0         self.gamma_2 = 1.0         if config.use_layerscale:             self.gamma_1 = nn.Parameter(config.l...

[View in documentation](modeling_focalnet.py_docs.md)

### `use_mask_token`

Occurrences: 7

Context: ...sk token.     """      def __init__(self, config, use_mask_token=False):         super().__init__()          self....

[View in documentation](modeling_focalnet.py_docs.md)

### `use_post_layernorm`

Occurrences: 5

Context: ...lf.drop = config.hidden_dropout_prob         self.use_post_layernorm = config.use_post_layernorm          self.norm1 =...

[View in documentation](modeling_focalnet.py_docs.md)

### `use_post_layernorm_in_modulation`

Occurrences: 4

Context: ...    self.focal_factor = focal_factor         self.use_post_layernorm_in_modulation = config.use_post_layernorm_in_modulation        ...

[View in documentation](modeling_focalnet.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if pixel_values is None:             rai...

[View in documentation](modeling_focalnet.py_docs.md)

### `x_out`

Occurrences: 10

Context: ...ulator = self.projection_context(ctx_all)         x_out = q * modulator         x_out = x_out.permute(0, ...

[View in documentation](modeling_focalnet.py_docs.md)

