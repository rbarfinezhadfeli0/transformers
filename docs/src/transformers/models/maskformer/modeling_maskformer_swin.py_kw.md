# Keywords: modeling_maskformer_swin.py

**File**: `src/transformers/models/maskformer/modeling_maskformer_swin.py`
**Keywords extracted**: 235

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...file_utils import ModelOutput from ...mod...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `BackboneMixin`

Occurrences: 2

Context: ...ng, torch_int from ...utils.backbone_utils import BackboneMixin from .configuration_maskformer_swin import MaskFo...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `BackboneOutput`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BackboneOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `FloatTensor`

Occurrences: 11

Context: ...(ModelOutput):     r"""     pooler_output (`torch.FloatTensor` of shape `(batch_size, hidden_size)`):         L...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...import ModelOutput from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BackboneOutput fr...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...f-8 # Copyright 2022 Meta Platforms, Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `LayerNorm`

Occurrences: 8

Context: ...osition_embeddings = None          self.norm = nn.LayerNorm(config.embed_dim)         self.dropout = nn.Dropo...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `MaskFormer`

Occurrences: 3

Context: ...missions and # limitations under the License.  """MaskFormer Swin Transformer. The reason Swin Transformer is ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `MaskFormerSwin`

Occurrences: 10

Context: ...swin.modeling_swin.SwinPatchEmbeddings with Swin->MaskFormerSwin class MaskFormerSwinPatchEmbeddings(nn.Module):  ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `MaskFormerSwinAttention`

Occurrences: 2

Context: ...win.SwinAttention with Swin->MaskFormerSwin class MaskFormerSwinAttention(nn.Module):     def __init__(self, config, dim, n...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `MaskFormerSwinBackbone`

Occurrences: 2

Context: ...ons=encoder_outputs.attentions,         )   class MaskFormerSwinBackbone(MaskFormerSwinPreTrainedModel, BackboneMixin):   ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `MaskFormerSwinBaseModelOutput`

Occurrences: 2

Context: ... Class for SwinEncoder's outputs.     """ ) class MaskFormerSwinBaseModelOutput(ModelOutput):     r"""     hidden_states_spatial_...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `MaskFormerSwinConfig`

Occurrences: 4

Context: ...eMixin from .configuration_maskformer_swin import MaskFormerSwinConfig   @dataclass @auto_docstring(     custom_intro=""...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `MaskFormerSwinDropPath`

Occurrences: 2

Context: ...swin.SwinDropPath with Swin->MaskFormerSwin class MaskFormerSwinDropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `MaskFormerSwinEmbeddings`

Occurrences: 3

Context: ...p_prob) * random_tensor     return output   class MaskFormerSwinEmbeddings(nn.Module):     """     Construct the patch and p...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `MaskFormerSwinEncoder`

Occurrences: 2

Context: ...tes, output_dimensions, all_hidden_states   class MaskFormerSwinEncoder(nn.Module):     # Copied from transformers.models...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `MaskFormerSwinIntermediate`

Occurrences: 2

Context: ....SwinIntermediate with Swin->MaskFormerSwin class MaskFormerSwinIntermediate(nn.Module):     def __init__(self, config, dim): ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `MaskFormerSwinLayer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class MaskFormerSwinLayer(nn.Module):     def __init__(self, config, dim, i...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `MaskFormerSwinModel`

Occurrences: 6

Context: ...uto_docstring(     custom_intro="""     Class for MaskFormerSwinModel's outputs that also contains the spatial dimensio...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `MaskFormerSwinModelOutputWithPooling`

Occurrences: 2

Context: ... dimensions of the hidden states.     """ ) class MaskFormerSwinModelOutputWithPooling(ModelOutput):     r"""     pooler_output (`torch....

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `MaskFormerSwinOutput`

Occurrences: 2

Context: ...g_swin.SwinOutput with Swin->MaskFormerSwin class MaskFormerSwinOutput(nn.Module):     def __init__(self, config, dim): ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `MaskFormerSwinPatchEmbeddings`

Occurrences: 2

Context: ...per().__init__()          self.patch_embeddings = MaskFormerSwinPatchEmbeddings(config)         num_patches = self.patch_embeddin...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `MaskFormerSwinPatchMerging`

Occurrences: 2

Context: ....models.swin.modeling_swin.SwinPatchMerging class MaskFormerSwinPatchMerging(nn.Module):     """     Patch Merging Layer.     ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `MaskFormerSwinPreTrainedModel`

Occurrences: 4

Context: ...elf_attentions,         )   @auto_docstring class MaskFormerSwinPreTrainedModel(PreTrainedModel):     config: MaskFormerSwinConfi...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `MaskFormerSwinSelfAttention`

Occurrences: 3

Context: ...SwinSelfAttention with Swin->MaskFormerSwin class MaskFormerSwinSelfAttention(nn.Module):     def __init__(self, config, dim, n...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `MaskFormerSwinSelfOutput`

Occurrences: 2

Context: ...in.SwinSelfOutput with Swin->MaskFormerSwin class MaskFormerSwinSelfOutput(nn.Module):     def __init__(self, config, dim): ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `MaskFormerSwinStage`

Occurrences: 3

Context: ...utput,) + outputs          return outputs   class MaskFormerSwinStage(GradientCheckpointingLayer):     # Copied from tr...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ...tivations import ACT2FN from ...file_utils import ModelOutput from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...g         self.dim = dim         self.blocks = nn.ModuleList(             [                 MaskFormerSwinLaye...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `Optional`

Occurrences: 17

Context: ...m dataclasses import dataclass from typing import Optional  import torch from torch import Tensor, nn  from ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...port BackboneOutput from ...modeling_utils import PreTrainedModel from ...pytorch_utils import meshgrid from ...uti...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `SwinAttention`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinAttention with Swin->MaskFormerSwin class MaskFormerSwinAtt...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `SwinDropPath`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinDropPath with Swin->MaskFormerSwin class MaskFormerSwinDro...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `SwinEncoder`

Occurrences: 2

Context: ...uto_docstring(     custom_intro="""     Class for SwinEncoder's outputs.     """ ) class MaskFormerSwinBaseMode...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `SwinIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinIntermediate with Swin->MaskFormerSwin class MaskFormerSwinInt...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `SwinOutput`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinOutput with Swin->MaskFormerSwin class MaskFormerSwinOut...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `SwinPatchEmbeddings`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinPatchEmbeddings with Swin->MaskFormerSwin class MaskFormerSwinPat...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `SwinPatchMerging`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinPatchMerging class MaskFormerSwinPatchMerging(nn.Module):     ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `SwinSelfAttention`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinSelfAttention with Swin->MaskFormerSwin class MaskFormerSwinSel...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `SwinSelfOutput`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinSelfOutput with Swin->MaskFormerSwin class MaskFormerSwinSel...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `SwinStage`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinStage.__init__ with Swin->MaskFormerSwin     def __init...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `Tensor`

Occurrences: 22

Context: ...g import Optional  import torch from torch import Tensor, nn  from ... import initialization as init from ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...       if dim % num_heads != 0:             raise ValueError(                 f"The hidden size ({dim}) is not...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `__init__`

Occurrences: 30

Context: ...e patch and position embeddings.     """      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...skFormerSwinStage"]      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `add_pooling_layer`

Occurrences: 2

Context: ...nPreTrainedModel):     def __init__(self, config, add_pooling_layer=True):         super().__init__(config)         s...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `all_head_size`

Occurrences: 8

Context: ...ion_head_size = int(dim / num_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `all_hidden_states`

Occurrences: 11

Context: ...tions=False, output_hidden_states=False):         all_hidden_states = () if output_hidden_states else None          h...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `all_input_dimensions`

Occurrences: 3

Context: ...es = () if output_hidden_states else None         all_input_dimensions = ()         all_self_attentions = () if output_a...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...se None         all_input_dimensions = ()         all_self_attentions = () if output_attentions else None          if o...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...self.num_attention_heads = num_heads         self.attention_head_size = int(dim / num_heads)         self.all_head_size...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.FloatTensor] = None,         outp...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `attention_output`

Occurrences: 4

Context: ...tates, attention_mask, output_attentions)         attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 2

Context: ...v_bias)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)      def forward(         self,         hidden_s...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `attention_scores`

Occurrences: 12

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `attention_windows`

Occurrences: 9

Context: ...ttentions if we output attention weights          attention_windows = attention_output.view(-1, self.window_size, sel...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `attn_mask`

Occurrences: 12

Context: ... self.window_size * self.window_size)             attn_mask = mask_windows.unsqueeze(1) - mask_windows.unsque...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `auto_docstring`

Occurrences: 4

Context: ...ytorch_utils import meshgrid from ...utils import auto_docstring, torch_int from ...utils.backbone_utils import Ba...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...ls import auto_docstring, torch_int from ...utils.backbone_utils import BackboneMixin from .configuration_maskform...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...ainedModel):     config: MaskFormerSwinConfig     base_model_prefix = "model"     main_input_name = "pixel_values"   ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `batch_size`

Occurrences: 24

Context: ...    pooler_output (`torch.FloatTensor` of shape `(batch_size, hidden_size)`):         Last layer hidden-state ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `block_hidden_states`

Occurrences: 2

Context: ...all_hidden_states + (hidden_states,)              block_hidden_states = block_module(hidden_states, input_dimensions, o...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `block_module`

Occurrences: 2

Context: ...  height, width = input_dimensions         for i, block_module in enumerate(self.blocks):             if output_...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `class_pos_embed`

Occurrences: 2

Context: ...         return self.position_embeddings          class_pos_embed = self.position_embeddings[:, :1]         patch_p...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `collections.abc`

Occurrences: 4

Context: ...ent from the default Swin Transformer."""  import collections.abc import math from dataclasses import dataclass fro...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `configuration_maskformer_swin`

Occurrences: 1

Context: .....utils.backbone_utils import BackboneMixin from .configuration_maskformer_swin import MaskFormerSwinConfig   @dataclass @auto_do...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `context_layer`

Occurrences: 8

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `coords_flatten`

Occurrences: 3

Context: ...rid([coords_h, coords_w], indexing="ij"))         coords_flatten = torch.flatten(coords, 1)         relative_coord...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `coords_h`

Occurrences: 2

Context: ...on index for each token inside the window         coords_h = torch.arange(self.window_size[0])         coord...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `coords_w`

Occurrences: 2

Context: ...rds_h = torch.arange(self.window_size[0])         coords_w = torch.arange(self.window_size[1])         coord...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...ormerSwinConfig   @dataclass @auto_docstring(     custom_intro="""     Class for MaskFormerSwinModel's outputs t...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...llections.abc import math from dataclasses import dataclass from typing import Optional  import torch from to...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rmer."""  import collections.abc import math from dataclasses import dataclass from typing import Optional  imp...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `drop_path`

Occurrences: 8

Context: ...opied from transformers.models.swin.modeling_swin.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `drop_path_rate`

Occurrences: 5

Context: ..._(self, config, dim, input_resolution, num_heads, drop_path_rate=0.0, shift_size=0):         super().__init__()   ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...swin.drop_path def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `embed_dim`

Occurrences: 7

Context: ....Parameter(torch.zeros(1, num_patches + 1, config.embed_dim))         else:             self.position_embeddi...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...rror("You have to specify pixel_values")          embedding_output, input_dimensions = self.embeddings(             ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `encoder_outputs`

Occurrences: 7

Context: ...oding=interpolate_pos_encoding         )          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `feature_maps`

Occurrences: 5

Context: ... outputs.hidden_states_spatial_dimensions         feature_maps = ()         for i, (hidden_state, stage, (height...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `file_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...file_utils import ModelOutput from ...modeling_layers import...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `forward`

Occurrences: 17

Context: ...atial size cannot be inferred before the         `forward` method.     """      last_hidden_state: Optional...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `from`

Occurrences: 31

Context: ...en states before downsampling, which is different from the default Swin Transformer."""  import collecti...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `get_attn_mask`

Occurrences: 2

Context: ...tput = MaskFormerSwinOutput(config, dim)      def get_attn_mask(self, input_resolution):         if self.shift_si...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...ayer else None          self.post_init()      def get_input_embeddings(self):         return self.embeddings.patch_embed...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...num_layers)             ]         )          self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `grid_size`

Occurrences: 5

Context: ...s         self.patch_grid = self.patch_embeddings.grid_size          if config.use_absolute_embeddings:      ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `height_downsampled`

Occurrences: 2

Context: ...      if self.downsample is not None:             height_downsampled, width_downsampled = (height + 1) // 2, (width + ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `height_pad`

Occurrences: 3

Context: ...ybe_pad(hidden_states, height, width)          _, height_pad, width_pad, _ = hidden_states.shape         # cyc...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `height_slice`

Occurrences: 2

Context: ...          )             count = 0             for height_slice in height_slices:                 for width_slice...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `height_slices`

Occurrences: 2

Context: ... = torch.zeros((1, height, width, 1))             height_slices = (                 slice(0, -self.window_size), ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...ig.mlp_ratio * dim))         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 2

Context: ...bed_dim)         self.dropout = nn.Dropout(config.hidden_dropout_prob)         self.patch_size = config.patch_size     ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ..., dim, num_channels = hidden_states.shape         hidden_shape = (batch_size, dim, -1, self.attention_head_size)...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...utput (`torch.FloatTensor` of shape `(batch_size, hidden_size)`):         Last layer hidden-state after a mean ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `hidden_state`

Occurrences: 4

Context: ...A tuple containing the spatial dimension of each `hidden_state` needed to reshape the `hidden_states` to        ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `hidden_state_norm`

Occurrences: 3

Context: ...den_state_unpolled = hidden_state[-1]             hidden_state_norm = norm(hidden_state_unpolled)             # the p...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `hidden_state_permuted`

Occurrences: 2

Context: ...     # reshape "b (h w) d -> b d h w"             hidden_state_permuted = (                 hidden_state_norm.permute(0, ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `hidden_state_unpolled`

Occurrences: 2

Context: ...block output but before patch merging             hidden_state_unpolled = hidden_state[-1]             hidden_state_norm ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `hidden_states`

Occurrences: 77

Context: ...ion of each `hidden_state` needed to reshape the `hidden_states` to         `batch, channels, height, width`. Due...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `hidden_states_norms`

Occurrences: 2

Context: ... for i in range(len(config.depths))]         self.hidden_states_norms = nn.ModuleList(             [nn.LayerNorm(num_ch...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `hidden_states_spatial_dimensions`

Occurrences: 10

Context: ... hidden-state after a mean pooling operation.     hidden_states_spatial_dimensions (`tuple(tuple(int, int))`, *optional*):         A...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `hidden_states_windows`

Occurrences: 5

Context: ...idden_states          # partition windows         hidden_states_windows = window_partition(shifted_hidden_states, self.wi...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `i_layer`

Occurrences: 9

Context: ...                    dim=int(config.embed_dim * 2**i_layer),                     input_resolution=(grid_size...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `image_size`

Occurrences: 13

Context: ...self, config):         super().__init__()         image_size, patch_size = config.image_size, config.patch_siz...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `img_mask`

Occurrences: 3

Context: ...     height, width = input_resolution             img_mask = torch.zeros((1, height, width, 1))             ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...rch from torch import Tensor, nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `input_dimensions`

Occurrences: 15

Context: ...   def forward(self, input_feature: torch.Tensor, input_dimensions: tuple[int, int]) -> torch.Tensor:         height...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `input_feature`

Occurrences: 27

Context: ...deling_swin.window_partition def window_partition(input_feature, window_size):     """     Partitions the given i...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... "model"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `input_resolution`

Occurrences: 14

Context: ...  """     Patch Merging Layer.      Args:         input_resolution (`tuple[int]`):             Resolution of input f...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `input_tensor`

Occurrences: 1

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 8

Context: ...ransformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding     def interpolate_pos_encoding(self, embeddings...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...projection = nn.Conv2d(num_channels, hidden_size, kernel_size=patch_size, stride=patch_size)      def maybe_pad...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...tates).view(hidden_shape).transpose(1, 2)         key_layer = self.key(hidden_states).view(hidden_shape).tran...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...before the         `forward` method.     """      last_hidden_state: Optional[torch.FloatTensor] = None     pooler_ou...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `layer_all_hidden_states`

Occurrences: 3

Context: ...          layer_hidden_states, output_dimensions, layer_all_hidden_states = layer_module(                 hidden_states,   ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `layer_hidden_states`

Occurrences: 2

Context: ...yer_module in enumerate(self.layers):             layer_hidden_states, output_dimensions, layer_all_hidden_states = lay...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ..._hidden_states + (hidden_states,)          for i, layer_module in enumerate(self.layers):             layer_hidd...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...f.layernorm_before = nn.LayerNorm(dim, eps=config.layer_norm_eps)         self.attention = MaskFormerSwinAttention...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `layer_output`

Occurrences: 6

Context: ...tcut + self.drop_path(attention_windows)          layer_output = self.layernorm_after(hidden_states)         lay...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...p_path_rate > 0.0 else nn.Identity()         self.layernorm_after = nn.LayerNorm(dim, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ....input_resolution = input_resolution         self.layernorm_before = nn.LayerNorm(dim, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...merSwinConfig     base_model_prefix = "model"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `mask_shape`

Occurrences: 3

Context: ...skFormerSwinModel forward() function)             mask_shape = attention_mask.shape[0]             attention_s...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `mask_windows`

Occurrences: 5

Context: ...count                     count += 1              mask_windows = window_partition(img_mask, self.window_size)   ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `masked_fill`

Occurrences: 2

Context: ...ws.unsqueeze(2)             attn_mask = attn_mask.masked_fill(attn_mask != 0, -100.0).masked_fill(attn_mask == ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `math`

Occurrences: 2

Context: ...in Transformer."""  import collections.abc import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `maybe_pad`

Occurrences: 6

Context: ...rnel_size=patch_size, stride=patch_size)      def maybe_pad(self, pixel_values, height, width):         if wi...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `meshgrid`

Occurrences: 2

Context: ...port PreTrainedModel from ...pytorch_utils import meshgrid from ...utils import auto_docstring, torch_int fr...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `mlp_ratio`

Occurrences: 2

Context: ...()         self.dense = nn.Linear(dim, int(config.mlp_ratio * dim))         if isinstance(config.hidden_act, ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...2FN from ...file_utils import ModelOutput from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BackboneOutput from ...modeling_utils impo...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `modeling_swin`

Occurrences: 13

Context: ...] = None   # Copied from transformers.models.swin.modeling_swin.window_partition def window_partition(input_featu...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ......modeling_outputs import BackboneOutput from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `modeling_vit`

Occurrences: 1

Context: ...h_size      # Copied from transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding     def in...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `new_height`

Occurrences: 2

Context: ... 1:]          dim = embeddings.shape[-1]          new_height = height // self.patch_size         new_width = w...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...   new_height = height // self.patch_size         new_width = width // self.patch_size          sqrt_num_posi...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...lit_modules = ["MaskFormerSwinStage"]      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `norm_layer`

Occurrences: 4

Context: ...`):             Number of input channels.         norm_layer (`nn.Module`, *optional*, defaults to `nn.LayerNo...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ... heads ({num_heads})"             )          self.num_attention_heads = num_heads         self.attention_head_size = in...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `num_channels`

Occurrences: 26

Context: ...o windows.     """     batch_size, height, width, num_channels = input_feature.shape     input_feature = input_f...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `num_features`

Occurrences: 4

Context: ...self.num_layers = len(config.depths)         self.num_features = int(config.embed_dim * 2 ** (self.num_layers - ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `num_heads`

Occurrences: 15

Context: ...n(nn.Module):     def __init__(self, config, dim, num_heads, window_size):         super().__init__()        ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `num_layers`

Occurrences: 5

Context: ...id_size):         super().__init__()         self.num_layers = len(config.depths)         self.config = config...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `num_patches`

Occurrences: 8

Context: ...s = MaskFormerSwinPatchEmbeddings(config)         num_patches = self.patch_embeddings.num_patches         self....

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `num_positions`

Occurrences: 3

Context: ...    num_patches = embeddings.shape[1] - 1         num_positions = self.position_embeddings.shape[1] - 1          ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `out_features`

Occurrences: 3

Context: ...FormerSwinModel(config)         if "stem" in self.out_features:             raise ValueError("This backbone does...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `output_attentions`

Occurrences: 28

Context: ...mask: Optional[torch.FloatTensor] = None,         output_attentions: Optional[bool] = False,     ) -> tuple[torch.Ten...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `output_dimensions`

Occurrences: 10

Context: ...t, width = pixel_values.shape         embeddings, output_dimensions = self.patch_embeddings(pixel_values)         emb...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `output_hidden_states`

Occurrences: 24

Context: ...tates, input_dimensions, output_attentions=False, output_hidden_states=False):         all_hidden_states = () if output_...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `pad_bottom`

Occurrences: 2

Context: ...th % self.window_size) % self.window_size         pad_bottom = (self.window_size - height % self.window_size) ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `pad_left`

Occurrences: 2

Context: ..._pad(self, hidden_states, height, width):         pad_left = pad_top = 0         pad_right = (self.window_si...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ...t, width):         pad_left = pad_top = 0         pad_right = (self.window_size - width % self.window_size) %...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `pad_top`

Occurrences: 2

Context: ...hidden_states, height, width):         pad_left = pad_top = 0         pad_right = (self.window_size - width...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `pad_values`

Occurrences: 12

Context: ...  if width % self.patch_size[1] != 0:             pad_values = (0, self.patch_size[1] - width % self.patch_siz...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `patch_embeddings`

Occurrences: 5

Context: ...config):         super().__init__()          self.patch_embeddings = MaskFormerSwinPatchEmbeddings(config)         n...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `patch_grid`

Occurrences: 2

Context: ... = self.patch_embeddings.num_patches         self.patch_grid = self.patch_embeddings.grid_size          if con...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...s_embed = self.position_embeddings[:, :1]         patch_pos_embed = self.position_embeddings[:, 1:]          dim = ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `patch_size`

Occurrences: 26

Context: ....Dropout(config.hidden_dropout_prob)         self.patch_size = config.patch_size      # Copied from transforme...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `pixel_values`

Occurrences: 22

Context: ..., patch_pos_embed), dim=1)      def forward(self, pixel_values, interpolate_pos_encoding):         _, num_channe...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `pooled_output`

Occurrences: 6

Context: ...output = self.layernorm(sequence_output)          pooled_output = None         if self.pooler is not None:       ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `pooler_output`

Occurrences: 3

Context: ...ModelOutputWithPooling(ModelOutput):     r"""     pooler_output (`torch.FloatTensor` of shape `(batch_size, hidde...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `position_embeddings`

Occurrences: 10

Context: ... config.use_absolute_embeddings:             self.position_embeddings = nn.Parameter(torch.zeros(1, num_patches + 1, co...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...d(1) if add_pooling_layer else None          self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import meshgrid from ...utils import auto_docstri...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `qkv_bias`

Occurrences: 3

Context: ...lf.all_head_size, self.all_head_size, bias=config.qkv_bias)         self.key = nn.Linear(self.all_head_size,...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...size, dim, -1, self.attention_head_size)          query_layer = self.query(hidden_states).view(hidden_shape).tr...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...tion_index = relative_coords.sum(-1)         self.register_buffer("relative_position_index", relative_position_inde...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `relative_coords`

Occurrences: 7

Context: ...coords_flatten = torch.flatten(coords, 1)         relative_coords = coords_flatten[:, :, None] - coords_flatten[:, ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `relative_position_bias`

Occurrences: 6

Context: ...es / math.sqrt(self.attention_head_size)          relative_position_bias = self.relative_position_bias_table[self.relative...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `relative_position_bias_table`

Occurrences: 3

Context: ...window_size, window_size)         )          self.relative_position_bias_table = nn.Parameter(             torch.zeros((2 * self...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `relative_position_index`

Occurrences: 4

Context: ...s[:, :, 0] *= 2 * self.window_size[1] - 1         relative_position_index = relative_coords.sum(-1)         self.register_b...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `return_dict`

Occurrences: 16

Context: ...alse,         output_hidden_states=False,         return_dict=True,     ):         all_hidden_states = () if ou...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...tn_mask.to(hidden_states_windows.device)          self_attention_outputs = self.attention(hidden_states_windows, attn_mask...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...l] = False,     ) -> tuple[torch.Tensor]:         self_outputs = self.self(hidden_states, attention_mask, output...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...states` (patch embeddings) of shape `(batch_size, seq_length, hidden_size)` to be consumed by a     Transforme...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...asses reshapes `hidden_states` from (`batch_size, sequence_length, hidden_size)` to (`batch_size,     num_channels,...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `sequence_output`

Occurrences: 6

Context: ...      return_dict=return_dict,         )          sequence_output = encoder_outputs.last_hidden_state if return_dic...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `shift_size`

Occurrences: 15

Context: ... input_resolution, num_heads, drop_path_rate=0.0, shift_size=0):         super().__init__()         self.shift...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `shifted_hidden_states`

Occurrences: 3

Context: ...shift         if self.shift_size > 0:             shifted_hidden_states = torch.roll(hidden_states, shifts=(-self.shift_s...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `shifted_windows`

Occurrences: 3

Context: ....window_size, self.window_size, channels)         shifted_windows = window_reverse(             attention_windows, ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `should_pad`

Occurrences: 2

Context: ..._pad(self, input_feature, height, width):         should_pad = (height % 2 == 1) or (width % 2 == 1)         i...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `spatial_dimensions`

Occurrences: 2

Context: ...ach stage, including after the embeddings         spatial_dimensions: tuple[tuple[int, int]] = outputs.hidden_states_s...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...    new_width = width // self.patch_size          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `stage_names`

Occurrences: 1

Context: ...in enumerate(             zip(hidden_states, self.stage_names[1:], spatial_dimensions)         ):             n...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True     _no_split_modules = ["MaskFormerSwinSt...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `torch`

Occurrences: 52

Context: ...ort dataclass from typing import Optional  import torch from torch import Tensor, nn  from ... import ini...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ...ort meshgrid from ...utils import auto_docstring, torch_int from ...utils.backbone_utils import BackboneMixin...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinAttention`

Occurrences: 1

Context: ...es)          return hidden_states   # Copied from transformers.models.swin.modeling_swin.SwinAttention with Swin->MaskFormerSwin class MaskFormerSwinAtt...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinDropPath`

Occurrences: 1

Context: ...re)          return input_feature   # Copied from transformers.models.swin.modeling_swin.SwinDropPath with Swin->MaskFormerSwin class MaskFormerSwinDro...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinEncoder.__init__`

Occurrences: 1

Context: ...skFormerSwinEncoder(nn.Module):     # Copied from transformers.models.swin.modeling_swin.SwinEncoder.__init__ with Swin->MaskFormerSwin     def __init__(self, ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinIntermediate`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.swin.modeling_swin.SwinIntermediate with Swin->MaskFormerSwin class MaskFormerSwinInt...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.swin.modeling_swin.SwinOutput with Swin->MaskFormerSwin class MaskFormerSwinOut...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinPatchEmbeddings`

Occurrences: 1

Context: ...urn embeddings, output_dimensions   # Copied from transformers.models.swin.modeling_swin.SwinPatchEmbeddings with Swin->MaskFormerSwin class MaskFormerSwinPat...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinPatchMerging`

Occurrences: 1

Context: ...urn embeddings, output_dimensions   # Copied from transformers.models.swin.modeling_swin.SwinPatchMerging class MaskFormerSwinPatchMerging(nn.Module):     ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinSelfAttention`

Occurrences: 1

Context: ...     return f"p={self.drop_prob}"   # Copied from transformers.models.swin.modeling_swin.SwinSelfAttention with Swin->MaskFormerSwin class MaskFormerSwinSel...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinSelfOutput`

Occurrences: 1

Context: ...t_layer,)          return outputs   # Copied from transformers.models.swin.modeling_swin.SwinSelfOutput with Swin->MaskFormerSwin class MaskFormerSwinSel...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinStage.__init__`

Occurrences: 1

Context: ...ge(GradientCheckpointingLayer):     # Copied from transformers.models.swin.modeling_swin.SwinStage.__init__ with Swin->MaskFormerSwin     def __init__(self, ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.drop_path`

Occurrences: 1

Context: ... num_channels)     return windows   # Copied from transformers.models.swin.modeling_swin.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.window_partition`

Occurrences: 1

Context: ...[tuple[torch.FloatTensor]] = None   # Copied from transformers.models.swin.modeling_swin.window_partition def window_partition(input_feature, window_size):...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.window_reverse`

Occurrences: 1

Context: ... num_channels)     return windows   # Copied from transformers.models.swin.modeling_swin.window_reverse def window_reverse(windows, window_size, height, ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding`

Occurrences: 1

Context: ...patch_size = config.patch_size      # Copied from transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding     def interpolate_pos_encoding(self, embeddings...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `turns`

Occurrences: 1

Context: ...atchEmbeddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channel...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional  import torch from torch import T...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `use_absolute_embeddings`

Occurrences: 1

Context: ...elf.patch_embeddings.grid_size          if config.use_absolute_embeddings:             self.position_embeddings = nn.Parame...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if pixel_values is None:             rai...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_layer = self.value(hidden_states).view(hidden_shape).tr...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `was_padded`

Occurrences: 2

Context: ...     attention_windows = shifted_windows          was_padded = pad_values[3] > 0 or pad_values[5] > 0         ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `width_downsampled`

Occurrences: 2

Context: ...mple is not None:             height_downsampled, width_downsampled = (height + 1) // 2, (width + 1) // 2            ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `width_pad`

Occurrences: 3

Context: ...en_states, height, width)          _, height_pad, width_pad, _ = hidden_states.shape         # cyclic shift  ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `width_slice`

Occurrences: 2

Context: ...eight_slice in height_slices:                 for width_slice in width_slices:                     img_mask[:, ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `width_slices`

Occurrences: 2

Context: ...self.shift_size, None),             )             width_slices = (                 slice(0, -self.window_size), ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `window_partition`

Occurrences: 4

Context: ...opied from transformers.models.swin.modeling_swin.window_partition def window_partition(input_feature, window_size):...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `window_reverse`

Occurrences: 3

Context: ...opied from transformers.models.swin.modeling_swin.window_reverse def window_reverse(windows, window_size, height, ...

[View in documentation](modeling_maskformer_swin.py_docs.md)

### `window_size`

Occurrences: 54

Context: ...dow_partition def window_partition(input_feature, window_size):     """     Partitions the given input into win...

[View in documentation](modeling_maskformer_swin.py_docs.md)

