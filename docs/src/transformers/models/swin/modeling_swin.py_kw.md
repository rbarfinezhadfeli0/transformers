# Keywords: modeling_swin.py

**File**: `src/transformers/models/swin/modeling_swin.py`
**Keywords extracted**: 247

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_swin.py_docs.md)

### `AutoBackbone`

Occurrences: 2

Context: ... >>> from transformers import AutoImageProcessor, AutoBackbone         >>> import torch         >>> from PIL imp...

[View in documentation](modeling_swin.py_docs.md)

### `AutoImageProcessor`

Occurrences: 4

Context: ...   ```python         >>> from transformers import AutoImageProcessor, SwinForMaskedImageModeling         >>> import to...

[View in documentation](modeling_swin.py_docs.md)

### `BackboneMixin`

Occurrences: 2

Context: ...ng, torch_int from ...utils.backbone_utils import BackboneMixin from .configuration_swin import SwinConfig   logg...

[View in documentation](modeling_swin.py_docs.md)

### `BackboneOutput`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BackboneOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_swin.py_docs.md)

### `BeitDropPath`

Occurrences: 1

Context: ...opied from transformers.models.beit.modeling_beit.BeitDropPath with Beit->Swin class SwinDropPath(nn.Module):   ...

[View in documentation](modeling_swin.py_docs.md)

### `BoolTensor`

Occurrences: 5

Context: ...tTensor],         bool_masked_pos: Optional[torch.BoolTensor] = None,         interpolate_pos_encoding: bool =...

[View in documentation](modeling_swin.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_swin.py_docs.md)

### `FloatTensor`

Occurrences: 39

Context: ...    r"""     reshaped_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned when `output_hidden_state...

[View in documentation](modeling_swin.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ... retrieve the final output instead.",             FutureWarning,         )         return self.reconstruction   @...

[View in documentation](modeling_swin.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BackboneOutput fr...

[View in documentation](modeling_swin.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2022 Microsoft Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_swin.py_docs.md)

### `Image`

Occurrences: 4

Context: ...     >>> import torch         >>> from PIL import Image         >>> import requests          >>> url = "h...

[View in documentation](modeling_swin.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...nal hidden state of     the [CLS] token) e.g. for ImageNet.      <Tip>          Note that it's possible to f...

[View in documentation](modeling_swin.py_docs.md)

### `LayerNorm`

Occurrences: 8

Context: ...osition_embeddings = None          self.norm = nn.LayerNorm(config.embed_dim)         self.dropout = nn.Dropo...

[View in documentation](modeling_swin.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...oatTensor] = None,         labels: Optional[torch.LongTensor] = None,         output_attentions: Optional[bool...

[View in documentation](modeling_swin.py_docs.md)

### `MaskFormer`

Occurrences: 1

Context: ...ackbone, to be used with frameworks like DETR and MaskFormer.     """ ) class SwinBackbone(SwinPreTrainedModel...

[View in documentation](modeling_swin.py_docs.md)

### `ModelOutput`

Occurrences: 5

Context: ...ytorch_utils import meshgrid from ...utils import ModelOutput, auto_docstring, logging, torch_int from ...utils...

[View in documentation](modeling_swin.py_docs.md)

### `ModuleDict`

Occurrences: 1

Context: ...m_channels)         self.hidden_states_norms = nn.ModuleDict(hidden_states_norms)          # Initialize weight...

[View in documentation](modeling_swin.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...g         self.dim = dim         self.blocks = nn.ModuleList(             [                 SwinLayer(        ...

[View in documentation](modeling_swin.py_docs.md)

### `Optional`

Occurrences: 55

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_swin.py_docs.md)

### `PixelShuffle`

Occurrences: 1

Context: ...nels, kernel_size=1             ),             nn.PixelShuffle(config.encoder_stride),         )          # Init...

[View in documentation](modeling_swin.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...port BackboneOutput from ...modeling_utils import PreTrainedModel from ...pytorch_utils import meshgrid from ...uti...

[View in documentation](modeling_swin.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Swin Transformer model."""  import collections.ab...

[View in documentation](modeling_swin.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...egression if config.num_labels==1) scores (before SoftMax).     reshaped_hidden_states (`tuple(torch.FloatT...

[View in documentation](modeling_swin.py_docs.md)

### `SwinAttention`

Occurrences: 2

Context: ...den_states)          return hidden_states   class SwinAttention(nn.Module):     def __init__(self, config, dim, n...

[View in documentation](modeling_swin.py_docs.md)

### `SwinBackbone`

Occurrences: 2

Context: ...meworks like DETR and MaskFormer.     """ ) class SwinBackbone(SwinPreTrainedModel, BackboneMixin):     def __in...

[View in documentation](modeling_swin.py_docs.md)

### `SwinConfig`

Occurrences: 3

Context: ...ort BackboneMixin from .configuration_swin import SwinConfig   logger = logging.get_logger(__name__)   # drop_...

[View in documentation](modeling_swin.py_docs.md)

### `SwinDropPath`

Occurrences: 3

Context: ...p_path, SwinPatchEmbeddings, SwinPatchMerging and SwinDropPath are from the timm library.   @dataclass @auto_doc...

[View in documentation](modeling_swin.py_docs.md)

### `SwinEmbeddings`

Occurrences: 4

Context: ..., width, num_channels)     return windows   class SwinEmbeddings(nn.Module):     """     Construct the patch and p...

[View in documentation](modeling_swin.py_docs.md)

### `SwinEncoder`

Occurrences: 3

Context: ..._outputs[1:]         return stage_outputs   class SwinEncoder(nn.Module):     def __init__(self, config, grid_s...

[View in documentation](modeling_swin.py_docs.md)

### `SwinEncoderOutput`

Occurrences: 3

Context: ...ial hidden states and attentions.     """ ) class SwinEncoderOutput(ModelOutput):     r"""     reshaped_hidden_states...

[View in documentation](modeling_swin.py_docs.md)

### `SwinForImageClassification`

Occurrences: 2

Context: ...he higher resolution.      </Tip>     """ ) class SwinForImageClassification(SwinPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_swin.py_docs.md)

### `SwinForMaskedImageModeling`

Occurrences: 4

Context: ...h/image-pretraining).      </Tip>     """ ) class SwinForMaskedImageModeling(SwinPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_swin.py_docs.md)

### `SwinImageClassifierOutput`

Occurrences: 3

Context: ...outputs for image classification.     """ ) class SwinImageClassifierOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_swin.py_docs.md)

### `SwinIntermediate`

Occurrences: 2

Context: ... if we output them         return outputs   class SwinIntermediate(nn.Module):     def __init__(self, config, dim): ...

[View in documentation](modeling_swin.py_docs.md)

### `SwinLayer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class SwinLayer(nn.Module):     def __init__(self, config, dim, i...

[View in documentation](modeling_swin.py_docs.md)

### `SwinMaskedImageModelingOutput`

Occurrences: 3

Context: ... Swin masked image model outputs.     """ ) class SwinMaskedImageModelingOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_swin.py_docs.md)

### `SwinModel`

Occurrences: 5

Context: ... attention mask is (precomputed for all layers in SwinModel forward() function)             mask_shape = atte...

[View in documentation](modeling_swin.py_docs.md)

### `SwinModelOutput`

Occurrences: 3

Context: ...ooling of the last hidden states.     """ ) class SwinModelOutput(ModelOutput):     r"""     pooler_output (`torch....

[View in documentation](modeling_swin.py_docs.md)

### `SwinOutput`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class SwinOutput(nn.Module):     def __init__(self, config, dim): ...

[View in documentation](modeling_swin.py_docs.md)

### `SwinPatchEmbeddings`

Occurrences: 3

Context: ...ger = logging.get_logger(__name__)   # drop_path, SwinPatchEmbeddings, SwinPatchMerging and SwinDropPath are from the t...

[View in documentation](modeling_swin.py_docs.md)

### `SwinPatchMerging`

Occurrences: 3

Context: ...ger(__name__)   # drop_path, SwinPatchEmbeddings, SwinPatchMerging and SwinDropPath are from the timm library.   @da...

[View in documentation](modeling_swin.py_docs.md)

### `SwinPreTrainedModel`

Occurrences: 6

Context: ..._hidden_states,         )   @auto_docstring class SwinPreTrainedModel(PreTrainedModel):     config: SwinConfig     base...

[View in documentation](modeling_swin.py_docs.md)

### `SwinSelfAttention`

Occurrences: 3

Context: ...str:         return f"p={self.drop_prob}"   class SwinSelfAttention(nn.Module):     def __init__(self, config, dim, n...

[View in documentation](modeling_swin.py_docs.md)

### `SwinSelfOutput`

Occurrences: 2

Context: ... (context_layer,)          return outputs   class SwinSelfOutput(nn.Module):     def __init__(self, config, dim): ...

[View in documentation](modeling_swin.py_docs.md)

### `SwinStage`

Occurrences: 3

Context: ...yer_output,)         return layer_outputs   class SwinStage(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_swin.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...       if dim % num_heads != 0:             raise ValueError(                 f"The hidden size ({dim}) is not...

[View in documentation](modeling_swin.py_docs.md)

### `__init__`

Occurrences: 32

Context: ...Optionally, also the mask token.     """      def __init__(self, config, use_mask_token=False):         supe...

[View in documentation](modeling_swin.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...les = ["SwinStage"]      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_swin.py_docs.md)

### `add_pooling_layer`

Occurrences: 5

Context: ...h_size, hidden_size)`, *optional*, returned when `add_pooling_layer=True` is passed):         Average pooling of the ...

[View in documentation](modeling_swin.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modeling_swin.py_docs.md)

### `all_head_size`

Occurrences: 8

Context: ...ion_head_size = int(dim / num_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_swin.py_docs.md)

### `all_hidden_states`

Occurrences: 6

Context: ...    ) -> Union[tuple, SwinEncoderOutput]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_swin.py_docs.md)

### `all_reshaped_hidden_states`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_reshaped_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_swin.py_docs.md)

### `all_self_attentions`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          if o...

[View in documentation](modeling_swin.py_docs.md)

### `always_partition`

Occurrences: 7

Context: ...utput_attentions: Optional[bool] = False,         always_partition: Optional[bool] = False,     ) -> tuple[torch.Ten...

[View in documentation](modeling_swin.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...self.num_attention_heads = num_heads         self.attention_head_size = int(dim / num_heads)         self.all_head_size...

[View in documentation](modeling_swin.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.FloatTensor] = None,         outp...

[View in documentation](modeling_swin.py_docs.md)

### `attention_output`

Occurrences: 4

Context: ...tates, attention_mask, output_attentions)         attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_swin.py_docs.md)

### `attention_outputs`

Occurrences: 3

Context: ...e=hidden_states_windows.device         )          attention_outputs = self.attention(hidden_states_windows, attn_mask...

[View in documentation](modeling_swin.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_swin.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 2

Context: ...v_bias)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)      def forward(         self,         hidden_s...

[View in documentation](modeling_swin.py_docs.md)

### `attention_scores`

Occurrences: 12

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_swin.py_docs.md)

### `attention_windows`

Occurrences: 9

Context: ... attention_output = attention_outputs[0]          attention_windows = attention_output.view(-1, self.window_size, sel...

[View in documentation](modeling_swin.py_docs.md)

### `attn_mask`

Occurrences: 9

Context: ... self.window_size * self.window_size)             attn_mask = mask_windows.unsqueeze(1) - mask_windows.unsque...

[View in documentation](modeling_swin.py_docs.md)

### `auto_docstring`

Occurrences: 13

Context: ...import meshgrid from ...utils import ModelOutput, auto_docstring, logging, torch_int from ...utils.backbone_utils ...

[View in documentation](modeling_swin.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ... auto_docstring, logging, torch_int from ...utils.backbone_utils import BackboneMixin from .configuration_swin imp...

[View in documentation](modeling_swin.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel(PreTrainedModel):     config: SwinConfig     base_model_prefix = "swin"     main_input_name = "pixel_values"    ...

[View in documentation](modeling_swin.py_docs.md)

### `batch_size`

Occurrences: 44

Context: ... for the output of each stage) of         shape `(batch_size, hidden_size, height, width)`.          Hidden-st...

[View in documentation](modeling_swin.py_docs.md)

### `bool_masked_pos`

Occurrences: 19

Context: ...nsor` of shape `(1,)`, *optional*, returned when `bool_masked_pos` is provided):         Masked image modeling (MLM...

[View in documentation](modeling_swin.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 2

Context: ..._size=0):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.shi...

[View in documentation](modeling_swin.py_docs.md)

### `class_pos_embed`

Occurrences: 2

Context: ...         return self.position_embeddings          class_pos_embed = self.position_embeddings[:, :1]         patch_p...

[View in documentation](modeling_swin.py_docs.md)

### `collections.abc`

Occurrences: 4

Context: ...se. """PyTorch Swin Transformer model."""  import collections.abc import math import warnings from dataclasses impo...

[View in documentation](modeling_swin.py_docs.md)

### `configuration_swin`

Occurrences: 1

Context: .....utils.backbone_utils import BackboneMixin from .configuration_swin import SwinConfig   logger = logging.get_logger(_...

[View in documentation](modeling_swin.py_docs.md)

### `context_layer`

Occurrences: 8

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_swin.py_docs.md)

### `coords_flatten`

Occurrences: 3

Context: ...rid([coords_h, coords_w], indexing="ij"))         coords_flatten = torch.flatten(coords, 1)         relative_coord...

[View in documentation](modeling_swin.py_docs.md)

### `coords_h`

Occurrences: 2

Context: ...on index for each token inside the window         coords_h = torch.arange(self.window_size[0])         coord...

[View in documentation](modeling_swin.py_docs.md)

### `coords_w`

Occurrences: 2

Context: ...rds_h = torch.arange(self.window_size[0])         coords_w = torch.arange(self.window_size[1])         coord...

[View in documentation](modeling_swin.py_docs.md)

### `custom_intro`

Occurrences: 7

Context: ...e timm library.   @dataclass @auto_docstring(     custom_intro="""     Swin encoder's outputs, with potential hi...

[View in documentation](modeling_swin.py_docs.md)

### `dataclass`

Occurrences: 5

Context: ...port math import warnings from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_swin.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ... collections.abc import math import warnings from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_swin.py_docs.md)

### `drop_path`

Occurrences: 9

Context: ...onfig   logger = logging.get_logger(__name__)   # drop_path, SwinPatchEmbeddings, SwinPatchMerging and SwinDr...

[View in documentation](modeling_swin.py_docs.md)

### `drop_path_rate`

Occurrences: 5

Context: ..._(self, config, dim, input_resolution, num_heads, drop_path_rate=0.0, shift_size=0):         super().__init__()   ...

[View in documentation](modeling_swin.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...beit.drop_path def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_swin.py_docs.md)

### `embed_dim`

Occurrences: 9

Context: ...ask_token = nn.Parameter(torch.zeros(1, 1, config.embed_dim)) if use_mask_token else None          if config....

[View in documentation](modeling_swin.py_docs.md)

### `embedding_output`

Occurrences: 4

Context: ...rror("You have to specify pixel_values")          embedding_output, input_dimensions = self.embeddings(             ...

[View in documentation](modeling_swin.py_docs.md)

### `encoder_outputs`

Occurrences: 6

Context: ...oding=interpolate_pos_encoding         )          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_swin.py_docs.md)

### `encoder_stride`

Occurrences: 2

Context: ...    in_channels=num_features, out_channels=config.encoder_stride**2 * config.num_channels, kernel_size=1          ...

[View in documentation](modeling_swin.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_swin.py_docs.md)

### `feature_maps`

Occurrences: 8

Context: ...        >>> outputs = model(**inputs)         >>> feature_maps = outputs.feature_maps         >>> list(feature_m...

[View in documentation](modeling_swin.py_docs.md)

### `forward`

Occurrences: 18

Context: ...lass_pos_embed, patch_pos_embed), dim=1)      def forward(         self,         pixel_values: Optional[tor...

[View in documentation](modeling_swin.py_docs.md)

### `from`

Occurrences: 22

Context: ...mport collections.abc import math import warnings from dataclasses import dataclass from typing import O...

[View in documentation](modeling_swin.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("microsoft/swin-base-simmim-window6-192")        ...

[View in documentation](modeling_swin.py_docs.md)

### `get_attn_mask`

Occurrences: 2

Context: ...else min(input_resolution)             )      def get_attn_mask(self, height, width, dtype, device):         if s...

[View in documentation](modeling_swin.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.patch_embed...

[View in documentation](modeling_swin.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...uration_swin import SwinConfig   logger = logging.get_logger(__name__)   # drop_path, SwinPatchEmbeddings, Swi...

[View in documentation](modeling_swin.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...num_layers)             ]         )          self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_swin.py_docs.md)

### `grid_size`

Occurrences: 5

Context: ...s         self.patch_grid = self.patch_embeddings.grid_size         self.mask_token = nn.Parameter(torch.zero...

[View in documentation](modeling_swin.py_docs.md)

### `height_downsampled`

Occurrences: 2

Context: ...      if self.downsample is not None:             height_downsampled, width_downsampled = (height + 1) // 2, (width + ...

[View in documentation](modeling_swin.py_docs.md)

### `height_pad`

Occurrences: 3

Context: ...ybe_pad(hidden_states, height, width)          _, height_pad, width_pad, _ = hidden_states.shape         # cyc...

[View in documentation](modeling_swin.py_docs.md)

### `height_slice`

Occurrences: 2

Context: ...          )             count = 0             for height_slice in height_slices:                 for width_slice...

[View in documentation](modeling_swin.py_docs.md)

### `height_slices`

Occurrences: 2

Context: ...idth, 1), dtype=dtype, device=device)             height_slices = (                 slice(0, -self.window_size), ...

[View in documentation](modeling_swin.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...ig.mlp_ratio * dim))         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_swin.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 2

Context: ...bed_dim)         self.dropout = nn.Dropout(config.hidden_dropout_prob)         self.patch_size = config.patch_size     ...

[View in documentation](modeling_swin.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ..., dim, num_channels = hidden_states.shape         hidden_shape = (batch_size, dim, -1, self.attention_head_size)...

[View in documentation](modeling_swin.py_docs.md)

### `hidden_size`

Occurrences: 14

Context: ...put of each stage) of         shape `(batch_size, hidden_size, height, width)`.          Hidden-states of the m...

[View in documentation](modeling_swin.py_docs.md)

### `hidden_state`

Occurrences: 13

Context: ...tes          feature_maps = ()         for stage, hidden_state in zip(self.stage_names, hidden_states):         ...

[View in documentation](modeling_swin.py_docs.md)

### `hidden_states`

Occurrences: 83

Context: ...den_state: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor, ...]] = None  ...

[View in documentation](modeling_swin.py_docs.md)

### `hidden_states_before_downsampling`

Occurrences: 7

Context: ...        hidden_states = layer_outputs[0]          hidden_states_before_downsampling = hidden_states         if self.downsample is not...

[View in documentation](modeling_swin.py_docs.md)

### `hidden_states_norms`

Occurrences: 5

Context: ...er norms to hidden states of out_features         hidden_states_norms = {}         for stage, num_channels in zip(self....

[View in documentation](modeling_swin.py_docs.md)

### `hidden_states_windows`

Occurrences: 5

Context: ...idden_states          # partition windows         hidden_states_windows = window_partition(shifted_hidden_states, self.wi...

[View in documentation](modeling_swin.py_docs.md)

### `i_layer`

Occurrences: 9

Context: ...                    dim=int(config.embed_dim * 2**i_layer),                     input_resolution=(grid_size...

[View in documentation](modeling_swin.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...(requests.get(url, stream=True).raw)          >>> image_processor = AutoImageProcessor.from_pretrained("microsoft/s...

[View in documentation](modeling_swin.py_docs.md)

### `image_size`

Occurrences: 15

Context: ...self, config):         super().__init__()         image_size, patch_size = config.image_size, config.patch_siz...

[View in documentation](modeling_swin.py_docs.md)

### `img_mask`

Occurrences: 3

Context: ...# calculate attention mask for SW-MSA             img_mask = torch.zeros((1, height, width, 1), dtype=dtype,...

[View in documentation](modeling_swin.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...equential(             nn.Conv2d(                 in_channels=num_features, out_channels=config.encoder_stride*...

[View in documentation](modeling_swin.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_swin.py_docs.md)

### `input_dimensions`

Occurrences: 18

Context: ...   def forward(self, input_feature: torch.Tensor, input_dimensions: tuple[int, int]) -> torch.Tensor:         height...

[View in documentation](modeling_swin.py_docs.md)

### `input_feature`

Occurrences: 27

Context: ....FloatTensor, ...]] = None   def window_partition(input_feature, window_size):     """     Partitions the given i...

[View in documentation](modeling_swin.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...= "swin"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_swin.py_docs.md)

### `input_resolution`

Occurrences: 16

Context: ...  """     Patch Merging Layer.      Args:         input_resolution (`tuple[int]`):             Resolution of input f...

[View in documentation](modeling_swin.py_docs.md)

### `input_tensor`

Occurrences: 1

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_swin.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_swin.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 15

Context: ...ransformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding     def interpolate_pos_encoding(self, embeddings...

[View in documentation](modeling_swin.py_docs.md)

### `is_tracing`

Occurrences: 2

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_swin.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_swin.py_docs.md)

### `kernel_size`

Occurrences: 2

Context: ...projection = nn.Conv2d(num_channels, hidden_size, kernel_size=patch_size, stride=patch_size)      def maybe_pad...

[View in documentation](modeling_swin.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...tates).view(hidden_shape).transpose(1, 2)         key_layer = self.key(hidden_states).view(hidden_shape).tran...

[View in documentation](modeling_swin.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...     include the spatial dimensions.     """      last_hidden_state: Optional[torch.FloatTensor] = None     hidden_st...

[View in documentation](modeling_swin.py_docs.md)

### `layer_module`

Occurrences: 4

Context: ...  height, width = input_dimensions         for i, layer_module in enumerate(self.blocks):             layer_outp...

[View in documentation](modeling_swin.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...f.layernorm_before = nn.LayerNorm(dim, eps=config.layer_norm_eps)         self.attention = SwinAttention(config, d...

[View in documentation](modeling_swin.py_docs.md)

### `layer_output`

Occurrences: 7

Context: ...tcut + self.drop_path(attention_windows)          layer_output = self.layernorm_after(hidden_states)         lay...

[View in documentation](modeling_swin.py_docs.md)

### `layer_outputs`

Occurrences: 10

Context: ...idden_states + self.output(layer_output)          layer_outputs = (layer_output, attention_outputs[1]) if output_...

[View in documentation](modeling_swin.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...p_path_rate > 0.0 else nn.Identity()         self.layernorm_after = nn.LayerNorm(dim, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_swin.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ....input_resolution = input_resolution         self.layernorm_before = nn.LayerNorm(dim, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_swin.py_docs.md)

### `logits`

Occurrences: 9

Context: ....FloatTensor, ...]] = None      @property     def logits(self):         warnings.warn(             "logits...

[View in documentation](modeling_swin.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modeling_swin.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...ig: SwinConfig     base_model_prefix = "swin"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_swin.py_docs.md)

### `mask_shape`

Occurrences: 3

Context: ...yers in SwinModel forward() function)             mask_shape = attention_mask.shape[0]             attention_s...

[View in documentation](modeling_swin.py_docs.md)

### `mask_token`

Occurrences: 4

Context: ...id = self.patch_embeddings.grid_size         self.mask_token = nn.Parameter(torch.zeros(1, 1, config.embed_dim...

[View in documentation](modeling_swin.py_docs.md)

### `mask_tokens`

Occurrences: 4

Context: ...      if bool_masked_pos is not None:             mask_tokens = self.mask_token.expand(batch_size, seq_len, -1)...

[View in documentation](modeling_swin.py_docs.md)

### `mask_windows`

Occurrences: 5

Context: ...count                     count += 1              mask_windows = window_partition(img_mask, self.window_size)   ...

[View in documentation](modeling_swin.py_docs.md)

### `masked_fill`

Occurrences: 2

Context: ...ws.unsqueeze(2)             attn_mask = attn_mask.masked_fill(attn_mask != 0, -100.0).masked_fill(attn_mask == ...

[View in documentation](modeling_swin.py_docs.md)

### `masked_im_loss`

Occurrences: 5

Context: ...l_values = self.decoder(sequence_output)          masked_im_loss = None         if bool_masked_pos is not None:   ...

[View in documentation](modeling_swin.py_docs.md)

### `math`

Occurrences: 3

Context: ...nsformer model."""  import collections.abc import math import warnings from dataclasses import dataclass...

[View in documentation](modeling_swin.py_docs.md)

### `maybe_pad`

Occurrences: 6

Context: ...rnel_size=patch_size, stride=patch_size)      def maybe_pad(self, pixel_values, height, width):         if wi...

[View in documentation](modeling_swin.py_docs.md)

### `meshgrid`

Occurrences: 2

Context: ...port PreTrainedModel from ...pytorch_utils import meshgrid from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_swin.py_docs.md)

### `mlp_ratio`

Occurrences: 2

Context: ...()         self.dense = nn.Linear(dim, int(config.mlp_ratio * dim))         if isinstance(config.hidden_act, ...

[View in documentation](modeling_swin.py_docs.md)

### `modeling_beit`

Occurrences: 2

Context: ..._feature   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop...

[View in documentation](modeling_swin.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_swin.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BackboneOutput from ...modeling_utils impo...

[View in documentation](modeling_swin.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ......modeling_outputs import BackboneOutput from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_swin.py_docs.md)

### `modeling_vit`

Occurrences: 1

Context: ...config      # Copied from transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding     def in...

[View in documentation](modeling_swin.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_swin.py_docs.md)

### `new_height`

Occurrences: 2

Context: ... 1:]          dim = embeddings.shape[-1]          new_height = height // self.patch_size         new_width = w...

[View in documentation](modeling_swin.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...   new_height = height // self.patch_size         new_width = width // self.patch_size          sqrt_num_posi...

[View in documentation](modeling_swin.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...    _no_split_modules = ["SwinStage"]      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_swin.py_docs.md)

### `norm_layer`

Occurrences: 4

Context: ...`):             Number of input channels.         norm_layer (`nn.Module`, *optional*, defaults to `nn.LayerNo...

[View in documentation](modeling_swin.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ... heads ({num_heads})"             )          self.num_attention_heads = num_heads         self.attention_head_size = in...

[View in documentation](modeling_swin.py_docs.md)

### `num_channels`

Occurrences: 34

Context: ...ction (`torch.FloatTensor` of shape `(batch_size, num_channels, height, width)`):         Reconstructed pixel va...

[View in documentation](modeling_swin.py_docs.md)

### `num_features`

Occurrences: 6

Context: ...self.num_layers = len(config.depths)         self.num_features = int(config.embed_dim * 2 ** (self.num_layers - ...

[View in documentation](modeling_swin.py_docs.md)

### `num_heads`

Occurrences: 15

Context: ...n(nn.Module):     def __init__(self, config, dim, num_heads, window_size):         super().__init__()        ...

[View in documentation](modeling_swin.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...:         Classification (or regression if config.num_labels==1) loss.     logits (`torch.FloatTensor` of shap...

[View in documentation](modeling_swin.py_docs.md)

### `num_layers`

Occurrences: 6

Context: ...id_size):         super().__init__()         self.num_layers = len(config.depths)         self.config = config...

[View in documentation](modeling_swin.py_docs.md)

### `num_patches`

Occurrences: 13

Context: ..._embeddings = SwinPatchEmbeddings(config)         num_patches = self.patch_embeddings.num_patches         self....

[View in documentation](modeling_swin.py_docs.md)

### `num_positions`

Occurrences: 3

Context: ...    num_patches = embeddings.shape[1] - 1         num_positions = self.position_embeddings.shape[1] - 1          ...

[View in documentation](modeling_swin.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...Conv2d(                 in_channels=num_features, out_channels=config.encoder_stride**2 * config.num_channels, k...

[View in documentation](modeling_swin.py_docs.md)

### `out_features`

Occurrences: 3

Context: ...d)          # Add layer norms to hidden states of out_features         hidden_states_norms = {}         for stag...

[View in documentation](modeling_swin.py_docs.md)

### `output_attentions`

Occurrences: 35

Context: ...mask: Optional[torch.FloatTensor] = None,         output_attentions: Optional[bool] = False,     ) -> tuple[torch.Ten...

[View in documentation](modeling_swin.py_docs.md)

### `output_dimensions`

Occurrences: 12

Context: ...t, width = pixel_values.shape         embeddings, output_dimensions = self.patch_embeddings(pixel_values)         emb...

[View in documentation](modeling_swin.py_docs.md)

### `output_hidden_states`

Occurrences: 35

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modeling_swin.py_docs.md)

### `output_hidden_states_before_downsampling`

Occurrences: 4

Context: ...ut_hidden_states: Optional[bool] = False,         output_hidden_states_before_downsampling: Optional[bool] = False,         always_partition...

[View in documentation](modeling_swin.py_docs.md)

### `pad_bottom`

Occurrences: 2

Context: ...th % self.window_size) % self.window_size         pad_bottom = (self.window_size - height % self.window_size) ...

[View in documentation](modeling_swin.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ..._pad(self, hidden_states, height, width):         pad_right = (self.window_size - width % self.window_size) %...

[View in documentation](modeling_swin.py_docs.md)

### `pad_values`

Occurrences: 12

Context: ...  if width % self.patch_size[1] != 0:             pad_values = (0, self.patch_size[1] - width % self.patch_siz...

[View in documentation](modeling_swin.py_docs.md)

### `patch_embeddings`

Occurrences: 6

Context: ...=False):         super().__init__()          self.patch_embeddings = SwinPatchEmbeddings(config)         num_patches...

[View in documentation](modeling_swin.py_docs.md)

### `patch_grid`

Occurrences: 3

Context: ... = self.patch_embeddings.num_patches         self.patch_grid = self.patch_embeddings.grid_size         self.ma...

[View in documentation](modeling_swin.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...s_embed = self.position_embeddings[:, :1]         patch_pos_embed = self.position_embeddings[:, 1:]          dim = ...

[View in documentation](modeling_swin.py_docs.md)

### `patch_size`

Occurrences: 30

Context: ....Dropout(config.hidden_dropout_prob)         self.patch_size = config.patch_size         self.config = config ...

[View in documentation](modeling_swin.py_docs.md)

### `pixel_values`

Occurrences: 30

Context: ...), dim=1)      def forward(         self,         pixel_values: Optional[torch.FloatTensor],         bool_masked...

[View in documentation](modeling_swin.py_docs.md)

### `pooled_output`

Occurrences: 8

Context: ...output = self.layernorm(sequence_output)          pooled_output = None         if self.pooler is not None:       ...

[View in documentation](modeling_swin.py_docs.md)

### `pooler_output`

Occurrences: 3

Context: ... class SwinModelOutput(ModelOutput):     r"""     pooler_output (`torch.FloatTensor` of shape `(batch_size, hidde...

[View in documentation](modeling_swin.py_docs.md)

### `position_embeddings`

Occurrences: 10

Context: ... config.use_absolute_embeddings:             self.position_embeddings = nn.Parameter(torch.zeros(1, num_patches + 1, co...

[View in documentation](modeling_swin.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_swin.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import meshgrid from ...utils import ModelOutput,...

[View in documentation](modeling_swin.py_docs.md)

### `qkv_bias`

Occurrences: 3

Context: ...lf.all_head_size, self.all_head_size, bias=config.qkv_bias)         self.key = nn.Linear(self.all_head_size,...

[View in documentation](modeling_swin.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...size, dim, -1, self.attention_head_size)          query_layer = self.query(hidden_states).view(hidden_shape).tr...

[View in documentation](modeling_swin.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_swin.py_docs.md)

### `reconstructed_pixel_values`

Occurrences: 6

Context: ...ool_masked_pos=bool_masked_pos)         >>> loss, reconstructed_pixel_values = outputs.loss, outputs.reconstruction         >>...

[View in documentation](modeling_swin.py_docs.md)

### `reconstruction_loss`

Occurrences: 2

Context: ...          .contiguous()             )             reconstruction_loss = nn.functional.l1_loss(pixel_values, reconstruct...

[View in documentation](modeling_swin.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...tion_index = relative_coords.sum(-1)         self.register_buffer("relative_position_index", relative_position_inde...

[View in documentation](modeling_swin.py_docs.md)

### `relative_coords`

Occurrences: 7

Context: ...coords_flatten = torch.flatten(coords, 1)         relative_coords = coords_flatten[:, :, None] - coords_flatten[:, ...

[View in documentation](modeling_swin.py_docs.md)

### `relative_position_bias`

Occurrences: 6

Context: ...es / math.sqrt(self.attention_head_size)          relative_position_bias = self.relative_position_bias_table[self.relative...

[View in documentation](modeling_swin.py_docs.md)

### `relative_position_bias_table`

Occurrences: 3

Context: ...window_size, window_size)         )          self.relative_position_bias_table = nn.Parameter(             torch.zeros((2 * self...

[View in documentation](modeling_swin.py_docs.md)

### `relative_position_index`

Occurrences: 4

Context: ...s[:, :, 0] *= 2 * self.window_size[1] - 1         relative_position_index = relative_coords.sum(-1)         self.register_b...

[View in documentation](modeling_swin.py_docs.md)

### `repeat_interleave`

Occurrences: 2

Context: ...         mask = (                 bool_masked_pos.repeat_interleave(self.config.patch_size, 1)                 .repea...

[View in documentation](modeling_swin.py_docs.md)

### `requests`

Occurrences: 4

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_swin.py_docs.md)

### `reshaped_hidden_state`

Occurrences: 12

Context: ...     # rearrange b (h w) c -> b c h w             reshaped_hidden_state = hidden_states.view(batch_size, *input_dimension...

[View in documentation](modeling_swin.py_docs.md)

### `reshaped_hidden_states`

Occurrences: 16

Context: ...lass SwinEncoderOutput(ModelOutput):     r"""     reshaped_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_swin.py_docs.md)

### `return_dict`

Occurrences: 29

Context: ...always_partition: Optional[bool] = False,         return_dict: Optional[bool] = True,     ) -> Union[tuple, Swi...

[View in documentation](modeling_swin.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ... >>> pixel_values = image_processor(images=image, return_tensors="pt").pixel_values         >>> # create random bo...

[View in documentation](modeling_swin.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...l] = False,     ) -> tuple[torch.Tensor]:         self_outputs = self.self(hidden_states, attention_mask, output...

[View in documentation](modeling_swin.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...dings = self.norm(embeddings)         batch_size, seq_len, _ = embeddings.size()          if bool_masked_po...

[View in documentation](modeling_swin.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...states` (patch embeddings) of shape `(batch_size, seq_length, hidden_size)` to be consumed by a     Transforme...

[View in documentation](modeling_swin.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...transpose(1, 2)         batch_size, num_channels, sequence_length = sequence_output.shape         height = width = ...

[View in documentation](modeling_swin.py_docs.md)

### `sequence_output`

Occurrences: 13

Context: ...      return_dict=return_dict,         )          sequence_output = encoder_outputs[0]         sequence_output = se...

[View in documentation](modeling_swin.py_docs.md)

### `set_shift_and_window_size`

Occurrences: 2

Context: ...   self.output = SwinOutput(config, dim)      def set_shift_and_window_size(self, input_resolution):         if min(input_res...

[View in documentation](modeling_swin.py_docs.md)

### `shift_size`

Occurrences: 16

Context: ... input_resolution, num_heads, drop_path_rate=0.0, shift_size=0):         super().__init__()         self.chunk...

[View in documentation](modeling_swin.py_docs.md)

### `shifted_hidden_states`

Occurrences: 3

Context: ...shift         if self.shift_size > 0:             shifted_hidden_states = torch.roll(hidden_states, shifts=(-self.shift_s...

[View in documentation](modeling_swin.py_docs.md)

### `shifted_windows`

Occurrences: 3

Context: ....window_size, self.window_size, channels)         shifted_windows = window_reverse(attention_windows, self.window_s...

[View in documentation](modeling_swin.py_docs.md)

### `should_pad`

Occurrences: 2

Context: ..._pad(self, input_feature, height, width):         should_pad = (height % 2 == 1) or (width % 2 == 1)         i...

[View in documentation](modeling_swin.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...    new_width = width // self.patch_size          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_swin.py_docs.md)

### `stage_names`

Occurrences: 1

Context: ... = ()         for stage, hidden_state in zip(self.stage_names, hidden_states):             if stage in self.out...

[View in documentation](modeling_swin.py_docs.md)

### `stage_outputs`

Occurrences: 3

Context: ...ensions = (height, width, height, width)          stage_outputs = (hidden_states, hidden_states_before_downsampli...

[View in documentation](modeling_swin.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True     _no_split_modules = ["SwinStage"]     ...

[View in documentation](modeling_swin.py_docs.md)

### `torch`

Occurrences: 102

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_swin.py_docs.md)

### `torch_int`

Occurrences: 3

Context: ...tils import ModelOutput, auto_docstring, logging, torch_int from ...utils.backbone_utils import BackboneMixin...

[View in documentation](modeling_swin.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...e         self.config = config      # Copied from transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate...

[View in documentation](modeling_swin.py_docs.md)

### `transformers.models.beit.modeling_beit.BeitDropPath`

Occurrences: 1

Context: ...* random_tensor     return output   # Copied from transformers.models.beit.modeling_beit.BeitDropPath with Beit->Swin class SwinDropPath(nn.Module):   ...

[View in documentation](modeling_swin.py_docs.md)

### `transformers.models.beit.modeling_beit.drop_path`

Occurrences: 1

Context: ...re)          return input_feature   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_swin.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding`

Occurrences: 1

Context: ...e         self.config = config      # Copied from transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding     def interpolate_pos_encoding(self, embeddings...

[View in documentation](modeling_swin.py_docs.md)

### `turns`

Occurrences: 1

Context: ...atchEmbeddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channel...

[View in documentation](modeling_swin.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...             mask = bool_masked_pos.unsqueeze(-1).type_as(mask_tokens)             embeddings = embeddings ...

[View in documentation](modeling_swin.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t warnings from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_swin.py_docs.md)

### `use_absolute_embeddings`

Occurrences: 1

Context: ...)) if use_mask_token else None          if config.use_absolute_embeddings:             self.position_embeddings = nn.Parame...

[View in documentation](modeling_swin.py_docs.md)

### `use_mask_token`

Occurrences: 7

Context: ...sk token.     """      def __init__(self, config, use_mask_token=False):         super().__init__()          self....

[View in documentation](modeling_swin.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if pixel_values is None:             rai...

[View in documentation](modeling_swin.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_layer = self.value(hidden_states).view(hidden_shape).tr...

[View in documentation](modeling_swin.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modeling_swin.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...el."""  import collections.abc import math import warnings from dataclasses import dataclass from typing imp...

[View in documentation](modeling_swin.py_docs.md)

### `was_padded`

Occurrences: 2

Context: ...     attention_windows = shifted_windows          was_padded = pad_values[3] > 0 or pad_values[5] > 0         ...

[View in documentation](modeling_swin.py_docs.md)

### `width_downsampled`

Occurrences: 2

Context: ...mple is not None:             height_downsampled, width_downsampled = (height + 1) // 2, (width + 1) // 2            ...

[View in documentation](modeling_swin.py_docs.md)

### `width_pad`

Occurrences: 3

Context: ...en_states, height, width)          _, height_pad, width_pad, _ = hidden_states.shape         # cyclic shift  ...

[View in documentation](modeling_swin.py_docs.md)

### `width_slice`

Occurrences: 2

Context: ...eight_slice in height_slices:                 for width_slice in width_slices:                     img_mask[:, ...

[View in documentation](modeling_swin.py_docs.md)

### `width_slices`

Occurrences: 2

Context: ...self.shift_size, None),             )             width_slices = (                 slice(0, -self.window_size), ...

[View in documentation](modeling_swin.py_docs.md)

### `window_partition`

Occurrences: 3

Context: ...ional[tuple[torch.FloatTensor, ...]] = None   def window_partition(input_feature, window_size):     """     Partitio...

[View in documentation](modeling_swin.py_docs.md)

### `window_reverse`

Occurrences: 2

Context: ...ndow_size, num_channels)     return windows   def window_reverse(windows, window_size, height, width):     """    ...

[View in documentation](modeling_swin.py_docs.md)

### `window_size`

Occurrences: 57

Context: .....]] = None   def window_partition(input_feature, window_size):     """     Partitions the given input into win...

[View in documentation](modeling_swin.py_docs.md)

