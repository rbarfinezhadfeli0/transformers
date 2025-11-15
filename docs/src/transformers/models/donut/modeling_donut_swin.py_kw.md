# Keywords: modeling_donut_swin.py

**File**: `src/transformers/models/donut/modeling_donut_swin.py`
**Keywords extracted**: 247

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_donut_swin.py_docs.md)

### `BoolTensor`

Occurrences: 3

Context: ...tTensor],         bool_masked_pos: Optional[torch.BoolTensor] = None,         interpolate_pos_encoding: bool =...

[View in documentation](modeling_donut_swin.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_donut_swin.py_docs.md)

### `DonutSwin`

Occurrences: 17

Context: ...taclass @auto_docstring(     custom_intro="""     DonutSwin encoder's outputs, with potential hidden states a...

[View in documentation](modeling_donut_swin.py_docs.md)

### `DonutSwinAttention`

Occurrences: 2

Context: ...ing_swin.SwinAttention with Swin->DonutSwin class DonutSwinAttention(nn.Module):     def __init__(self, config, dim, n...

[View in documentation](modeling_donut_swin.py_docs.md)

### `DonutSwinConfig`

Occurrences: 2

Context: ..., torch_int from .configuration_donut_swin import DonutSwinConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_donut_swin.py_docs.md)

### `DonutSwinDropPath`

Occurrences: 2

Context: ...mers.models.swin.modeling_swin.SwinDropPath class DonutSwinDropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `DonutSwinEmbeddings`

Occurrences: 3

Context: ...ng_swin.SwinEmbeddings with Swin->DonutSwin class DonutSwinEmbeddings(nn.Module):     """     Construct the patch and p...

[View in documentation](modeling_donut_swin.py_docs.md)

### `DonutSwinEncoder`

Occurrences: 2

Context: ...eling_swin.SwinEncoder with Swin->DonutSwin class DonutSwinEncoder(nn.Module):     def __init__(self, config, grid_s...

[View in documentation](modeling_donut_swin.py_docs.md)

### `DonutSwinEncoderOutput`

Occurrences: 3

Context: ...swin.SwinEncoderOutput with Swin->DonutSwin class DonutSwinEncoderOutput(ModelOutput):     r"""     reshaped_hidden_states...

[View in documentation](modeling_donut_swin.py_docs.md)

### `DonutSwinForImageClassification`

Occurrences: 2

Context: ...sification with Swin->DonutSwin,swin->donut class DonutSwinForImageClassification(DonutSwinPreTrainedModel):     def __init__(self,...

[View in documentation](modeling_donut_swin.py_docs.md)

### `DonutSwinImageClassifierOutput`

Occurrences: 3

Context: ...nImageClassifierOutput with Swin->DonutSwin class DonutSwinImageClassifierOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_donut_swin.py_docs.md)

### `DonutSwinIntermediate`

Occurrences: 2

Context: ....models.swin.modeling_swin.SwinIntermediate class DonutSwinIntermediate(nn.Module):     def __init__(self, config, dim): ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `DonutSwinLayer`

Occurrences: 2

Context: ...odeling_swin.SwinLayer with Swin->DonutSwin class DonutSwinLayer(nn.Module):     def __init__(self, config, dim, i...

[View in documentation](modeling_donut_swin.py_docs.md)

### `DonutSwinModel`

Occurrences: 4

Context: ... attention mask is (precomputed for all layers in DonutSwinModel forward() function)             mask_shape = atte...

[View in documentation](modeling_donut_swin.py_docs.md)

### `DonutSwinModelOutput`

Occurrences: 3

Context: ...g_swin.SwinModelOutput with Swin->DonutSwin class DonutSwinModelOutput(ModelOutput):     r"""     pooler_output (`torch....

[View in documentation](modeling_donut_swin.py_docs.md)

### `DonutSwinOutput`

Occurrences: 2

Context: ...ormers.models.swin.modeling_swin.SwinOutput class DonutSwinOutput(nn.Module):     def __init__(self, config, dim): ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `DonutSwinPatchEmbeddings`

Occurrences: 2

Context: ...per().__init__()          self.patch_embeddings = DonutSwinPatchEmbeddings(config)         num_patches = self.patch_embeddin...

[View in documentation](modeling_donut_swin.py_docs.md)

### `DonutSwinPatchMerging`

Occurrences: 2

Context: ....models.swin.modeling_swin.SwinPatchMerging class DonutSwinPatchMerging(nn.Module):     """     Patch Merging Layer.     ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `DonutSwinPreTrainedModel`

Occurrences: 4

Context: ...ainedModel with Swin->DonutSwin,swin->donut class DonutSwinPreTrainedModel(PreTrainedModel):     config: DonutSwinConfig    ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `DonutSwinSelfAttention`

Occurrences: 3

Context: ...swin.SwinSelfAttention with Swin->DonutSwin class DonutSwinSelfAttention(nn.Module):     def __init__(self, config, dim, n...

[View in documentation](modeling_donut_swin.py_docs.md)

### `DonutSwinSelfOutput`

Occurrences: 2

Context: ...rs.models.swin.modeling_swin.SwinSelfOutput class DonutSwinSelfOutput(nn.Module):     def __init__(self, config, dim): ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `DonutSwinStage`

Occurrences: 3

Context: ...odeling_swin.SwinStage with Swin->DonutSwin class DonutSwinStage(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_donut_swin.py_docs.md)

### `FloatTensor`

Occurrences: 29

Context: ...    r"""     reshaped_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned when `output_hidden_state...

[View in documentation](modeling_donut_swin.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_donut_swin.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_donut_swin.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...nal hidden state of     the [CLS] token) e.g. for ImageNet.      <Tip>          Note that it's possible to f...

[View in documentation](modeling_donut_swin.py_docs.md)

### `LayerNorm`

Occurrences: 6

Context: ...osition_embeddings = None          self.norm = nn.LayerNorm(config.embed_dim)         self.dropout = nn.Dropo...

[View in documentation](modeling_donut_swin.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...oatTensor] = None,         labels: Optional[torch.LongTensor] = None,         output_attentions: Optional[bool...

[View in documentation](modeling_donut_swin.py_docs.md)

### `ModelOutput`

Occurrences: 4

Context: ...ytorch_utils import meshgrid from ...utils import ModelOutput, auto_docstring, logging, torch_int from .configu...

[View in documentation](modeling_donut_swin.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...g         self.dim = dim         self.blocks = nn.ModuleList(             [                 DonutSwinLayer(   ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `Optional`

Occurrences: 42

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_donut_swin.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...tCheckpointingLayer from ...modeling_utils import PreTrainedModel from ...pytorch_utils import meshgrid from ...uti...

[View in documentation](modeling_donut_swin.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Donut Swin Transformer model.  This implementatio...

[View in documentation](modeling_donut_swin.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...egression if config.num_labels==1) scores (before SoftMax).     reshaped_hidden_states (`tuple(torch.FloatT...

[View in documentation](modeling_donut_swin.py_docs.md)

### `SwinAttention`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinAttention with Swin->DonutSwin class DonutSwinAttention(nn....

[View in documentation](modeling_donut_swin.py_docs.md)

### `SwinDropPath`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinDropPath class DonutSwinDropPath(nn.Module):     """Drop p...

[View in documentation](modeling_donut_swin.py_docs.md)

### `SwinEmbeddings`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinEmbeddings with Swin->DonutSwin class DonutSwinEmbeddings(nn...

[View in documentation](modeling_donut_swin.py_docs.md)

### `SwinEncoder`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinEncoder with Swin->DonutSwin class DonutSwinEncoder(nn.Mo...

[View in documentation](modeling_donut_swin.py_docs.md)

### `SwinEncoderOutput`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinEncoderOutput with Swin->DonutSwin class DonutSwinEncoderOutput...

[View in documentation](modeling_donut_swin.py_docs.md)

### `SwinForImageClassification`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinForImageClassification with Swin->DonutSwin,swin->donut class DonutSwinF...

[View in documentation](modeling_donut_swin.py_docs.md)

### `SwinImageClassifierOutput`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinImageClassifierOutput with Swin->DonutSwin class DonutSwinImageClassifi...

[View in documentation](modeling_donut_swin.py_docs.md)

### `SwinIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinIntermediate class DonutSwinIntermediate(nn.Module):     def _...

[View in documentation](modeling_donut_swin.py_docs.md)

### `SwinLayer`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinLayer with Swin->DonutSwin class DonutSwinLayer(nn.Modu...

[View in documentation](modeling_donut_swin.py_docs.md)

### `SwinModelOutput`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinModelOutput with Swin->DonutSwin class DonutSwinModelOutput(M...

[View in documentation](modeling_donut_swin.py_docs.md)

### `SwinOutput`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinOutput class DonutSwinOutput(nn.Module):     def __init_...

[View in documentation](modeling_donut_swin.py_docs.md)

### `SwinPatchEmbeddings`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinPatchEmbeddings with Swin->DonutSwin class DonutSwinPatchEmbeddin...

[View in documentation](modeling_donut_swin.py_docs.md)

### `SwinPatchMerging`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinPatchMerging class DonutSwinPatchMerging(nn.Module):     """  ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `SwinPreTrainedModel`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinPreTrainedModel with Swin->DonutSwin,swin->donut class DonutSwinP...

[View in documentation](modeling_donut_swin.py_docs.md)

### `SwinSelfAttention`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinSelfAttention with Swin->DonutSwin class DonutSwinSelfAttention...

[View in documentation](modeling_donut_swin.py_docs.md)

### `SwinSelfOutput`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinSelfOutput class DonutSwinSelfOutput(nn.Module):     def __i...

[View in documentation](modeling_donut_swin.py_docs.md)

### `SwinStage`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinStage with Swin->DonutSwin class DonutSwinStage(Gradien...

[View in documentation](modeling_donut_swin.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...       if dim % num_heads != 0:             raise ValueError(                 f"The hidden size ({dim}) is not...

[View in documentation](modeling_donut_swin.py_docs.md)

### `__init__`

Occurrences: 28

Context: ...Optionally, also the mask token.     """      def __init__(self, config, use_mask_token=False):         supe...

[View in documentation](modeling_donut_swin.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ... ["DonutSwinStage"]      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_donut_swin.py_docs.md)

### `add_pooling_layer`

Occurrences: 4

Context: ...h_size, hidden_size)`, *optional*, returned when `add_pooling_layer=True` is passed):         Average pooling of the ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modeling_donut_swin.py_docs.md)

### `all_head_size`

Occurrences: 8

Context: ...ion_head_size = int(dim / num_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_donut_swin.py_docs.md)

### `all_hidden_states`

Occurrences: 6

Context: ... -> Union[tuple, DonutSwinEncoderOutput]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_donut_swin.py_docs.md)

### `all_reshaped_hidden_states`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_reshaped_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_donut_swin.py_docs.md)

### `all_self_attentions`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          if o...

[View in documentation](modeling_donut_swin.py_docs.md)

### `always_partition`

Occurrences: 6

Context: ...utput_attentions: Optional[bool] = False,         always_partition: Optional[bool] = False,     ) -> tuple[torch.Ten...

[View in documentation](modeling_donut_swin.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...self.num_attention_heads = num_heads         self.attention_head_size = int(dim / num_heads)         self.all_head_size...

[View in documentation](modeling_donut_swin.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.FloatTensor] = None,         outp...

[View in documentation](modeling_donut_swin.py_docs.md)

### `attention_output`

Occurrences: 4

Context: ...tates, attention_mask, output_attentions)         attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `attention_outputs`

Occurrences: 3

Context: ...e=hidden_states_windows.device         )          attention_outputs = self.attention(hidden_states_windows, attn_mask...

[View in documentation](modeling_donut_swin.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_donut_swin.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 2

Context: ...v_bias)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)      def forward(         self,         hidden_s...

[View in documentation](modeling_donut_swin.py_docs.md)

### `attention_scores`

Occurrences: 12

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_donut_swin.py_docs.md)

### `attention_windows`

Occurrences: 9

Context: ... attention_output = attention_outputs[0]          attention_windows = attention_output.view(-1, self.window_size, sel...

[View in documentation](modeling_donut_swin.py_docs.md)

### `attn_mask`

Occurrences: 9

Context: ... self.window_size * self.window_size)             attn_mask = mask_windows.unsqueeze(1) - mask_windows.unsque...

[View in documentation](modeling_donut_swin.py_docs.md)

### `auto_docstring`

Occurrences: 9

Context: ...import meshgrid from ...utils import ModelOutput, auto_docstring, logging, torch_int from .configuration_donut_swi...

[View in documentation](modeling_donut_swin.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...PreTrainedModel):     config: DonutSwinConfig     base_model_prefix = "donut"     main_input_name = "pixel_values"   ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `batch_size`

Occurrences: 34

Context: ... for the output of each stage) of         shape `(batch_size, hidden_size, height, width)`.          Hidden-st...

[View in documentation](modeling_donut_swin.py_docs.md)

### `bool_masked_pos`

Occurrences: 7

Context: ...ixel_values: Optional[torch.FloatTensor],         bool_masked_pos: Optional[torch.BoolTensor] = None,         inter...

[View in documentation](modeling_donut_swin.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 2

Context: ..._size=0):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.shi...

[View in documentation](modeling_donut_swin.py_docs.md)

### `class_pos_embed`

Occurrences: 2

Context: ...         return self.position_embeddings          class_pos_embed = self.position_embeddings[:, :1]         patch_p...

[View in documentation](modeling_donut_swin.py_docs.md)

### `collections.abc`

Occurrences: 4

Context: ...orm on top of the final hidden states."""  import collections.abc import math from dataclasses import dataclass fro...

[View in documentation](modeling_donut_swin.py_docs.md)

### `configuration_donut_swin`

Occurrences: 1

Context: ...lOutput, auto_docstring, logging, torch_int from .configuration_donut_swin import DonutSwinConfig   logger = logging.get_log...

[View in documentation](modeling_donut_swin.py_docs.md)

### `context_layer`

Occurrences: 8

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `coords_flatten`

Occurrences: 3

Context: ...rid([coords_h, coords_w], indexing="ij"))         coords_flatten = torch.flatten(coords, 1)         relative_coord...

[View in documentation](modeling_donut_swin.py_docs.md)

### `coords_h`

Occurrences: 2

Context: ...on index for each token inside the window         coords_h = torch.arange(self.window_size[0])         coord...

[View in documentation](modeling_donut_swin.py_docs.md)

### `coords_w`

Occurrences: 2

Context: ...rds_h = torch.arange(self.window_size[0])         coords_w = torch.arange(self.window_size[1])         coord...

[View in documentation](modeling_donut_swin.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     DonutSwin encoder's outputs, with potenti...

[View in documentation](modeling_donut_swin.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...llections.abc import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ates."""  import collections.abc import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_donut_swin.py_docs.md)

### `drop_path`

Occurrences: 8

Context: ...opied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_donut_swin.py_docs.md)

### `drop_path_rate`

Occurrences: 5

Context: ..._(self, config, dim, input_resolution, num_heads, drop_path_rate=0.0, shift_size=0):         super().__init__()   ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...beit.drop_path def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_donut_swin.py_docs.md)

### `embed_dim`

Occurrences: 6

Context: ...ask_token = nn.Parameter(torch.zeros(1, 1, config.embed_dim)) if use_mask_token else None          if config....

[View in documentation](modeling_donut_swin.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...rror("You have to specify pixel_values")          embedding_output, input_dimensions = self.embeddings(             ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `encoder_outputs`

Occurrences: 6

Context: ...oding=interpolate_pos_encoding         )          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_donut_swin.py_docs.md)

### `forward`

Occurrences: 16

Context: ...lass_pos_embed, patch_pos_embed), dim=1)      def forward(         self,         pixel_values: Optional[tor...

[View in documentation](modeling_donut_swin.py_docs.md)

### `from`

Occurrences: 33

Context: ...en states."""  import collections.abc import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_donut_swin.py_docs.md)

### `get_attn_mask`

Occurrences: 2

Context: ...else min(input_resolution)             )      def get_attn_mask(self, height, width, dtype, device):         if s...

[View in documentation](modeling_donut_swin.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.patch_embed...

[View in documentation](modeling_donut_swin.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ut_swin import DonutSwinConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_donut_swin.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...num_layers)             ]         )          self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_donut_swin.py_docs.md)

### `grid_size`

Occurrences: 5

Context: ...s         self.patch_grid = self.patch_embeddings.grid_size         self.mask_token = nn.Parameter(torch.zero...

[View in documentation](modeling_donut_swin.py_docs.md)

### `height_downsampled`

Occurrences: 2

Context: ...      if self.downsample is not None:             height_downsampled, width_downsampled = (height + 1) // 2, (width + ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `height_pad`

Occurrences: 3

Context: ...ybe_pad(hidden_states, height, width)          _, height_pad, width_pad, _ = hidden_states.shape         # cyc...

[View in documentation](modeling_donut_swin.py_docs.md)

### `height_slice`

Occurrences: 2

Context: ...          )             count = 0             for height_slice in height_slices:                 for width_slice...

[View in documentation](modeling_donut_swin.py_docs.md)

### `height_slices`

Occurrences: 2

Context: ...idth, 1), dtype=dtype, device=device)             height_slices = (                 slice(0, -self.window_size), ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...ig.mlp_ratio * dim))         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_donut_swin.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 2

Context: ...bed_dim)         self.dropout = nn.Dropout(config.hidden_dropout_prob)         self.patch_size = config.patch_size     ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ..., dim, num_channels = hidden_states.shape         hidden_shape = (batch_size, dim, -1, self.attention_head_size)...

[View in documentation](modeling_donut_swin.py_docs.md)

### `hidden_size`

Occurrences: 13

Context: ...put of each stage) of         shape `(batch_size, hidden_size, height, width)`.          Hidden-states of the m...

[View in documentation](modeling_donut_swin.py_docs.md)

### `hidden_states`

Occurrences: 75

Context: ...den_state: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor, ...]] = None  ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `hidden_states_before_downsampling`

Occurrences: 7

Context: ...        hidden_states = layer_outputs[0]          hidden_states_before_downsampling = hidden_states         if self.downsample is not...

[View in documentation](modeling_donut_swin.py_docs.md)

### `hidden_states_windows`

Occurrences: 5

Context: ...idden_states          # partition windows         hidden_states_windows = window_partition(shifted_hidden_states, self.wi...

[View in documentation](modeling_donut_swin.py_docs.md)

### `i_layer`

Occurrences: 9

Context: ...                    dim=int(config.embed_dim * 2**i_layer),                     input_resolution=(grid_size...

[View in documentation](modeling_donut_swin.py_docs.md)

### `image_size`

Occurrences: 13

Context: ...self, config):         super().__init__()         image_size, patch_size = config.image_size, config.patch_siz...

[View in documentation](modeling_donut_swin.py_docs.md)

### `img_mask`

Occurrences: 3

Context: ...# calculate attention mask for SW-MSA             img_mask = torch.zeros((1, height, width, 1), dtype=dtype,...

[View in documentation](modeling_donut_swin.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_donut_swin.py_docs.md)

### `input_dimensions`

Occurrences: 16

Context: ...   def forward(self, input_feature: torch.Tensor, input_dimensions: tuple[int, int]) -> torch.Tensor:         height...

[View in documentation](modeling_donut_swin.py_docs.md)

### `input_feature`

Occurrences: 27

Context: ...deling_swin.window_partition def window_partition(input_feature, window_size):     """     Partitions the given i...

[View in documentation](modeling_donut_swin.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... "donut"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_donut_swin.py_docs.md)

### `input_resolution`

Occurrences: 16

Context: ...  """     Patch Merging Layer.      Args:         input_resolution (`tuple[int]`):             Resolution of input f...

[View in documentation](modeling_donut_swin.py_docs.md)

### `input_tensor`

Occurrences: 1

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_donut_swin.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 12

Context: ...ransformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding     def interpolate_pos_encoding(self, embeddings...

[View in documentation](modeling_donut_swin.py_docs.md)

### `is_tracing`

Occurrences: 2

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_donut_swin.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...projection = nn.Conv2d(num_channels, hidden_size, kernel_size=patch_size, stride=patch_size)      def maybe_pad...

[View in documentation](modeling_donut_swin.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...tates).view(hidden_shape).transpose(1, 2)         key_layer = self.key(hidden_states).view(hidden_shape).tran...

[View in documentation](modeling_donut_swin.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...     include the spatial dimensions.     """      last_hidden_state: Optional[torch.FloatTensor] = None     hidden_st...

[View in documentation](modeling_donut_swin.py_docs.md)

### `layer_module`

Occurrences: 4

Context: ...  height, width = input_dimensions         for i, layer_module in enumerate(self.blocks):             layer_outp...

[View in documentation](modeling_donut_swin.py_docs.md)

### `layer_norm_eps`

Occurrences: 2

Context: ...f.layernorm_before = nn.LayerNorm(dim, eps=config.layer_norm_eps)         self.attention = DonutSwinAttention(conf...

[View in documentation](modeling_donut_swin.py_docs.md)

### `layer_output`

Occurrences: 7

Context: ...tcut + self.drop_path(attention_windows)          layer_output = self.layernorm_after(hidden_states)         lay...

[View in documentation](modeling_donut_swin.py_docs.md)

### `layer_outputs`

Occurrences: 10

Context: ...idden_states + self.output(layer_output)          layer_outputs = (layer_output, attention_outputs[1]) if output_...

[View in documentation](modeling_donut_swin.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...p_path_rate > 0.0 else nn.Identity()         self.layernorm_after = nn.LayerNorm(dim, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ....input_resolution = input_resolution         self.layernorm_before = nn.LayerNorm(dim, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modeling_donut_swin.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...nutSwinConfig     base_model_prefix = "donut"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `mask_shape`

Occurrences: 3

Context: ...in DonutSwinModel forward() function)             mask_shape = attention_mask.shape[0]             attention_s...

[View in documentation](modeling_donut_swin.py_docs.md)

### `mask_token`

Occurrences: 4

Context: ...id = self.patch_embeddings.grid_size         self.mask_token = nn.Parameter(torch.zeros(1, 1, config.embed_dim...

[View in documentation](modeling_donut_swin.py_docs.md)

### `mask_tokens`

Occurrences: 4

Context: ...      if bool_masked_pos is not None:             mask_tokens = self.mask_token.expand(batch_size, seq_len, -1)...

[View in documentation](modeling_donut_swin.py_docs.md)

### `mask_windows`

Occurrences: 5

Context: ...count                     count += 1              mask_windows = window_partition(img_mask, self.window_size)   ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `masked_fill`

Occurrences: 2

Context: ...ws.unsqueeze(2)             attn_mask = attn_mask.masked_fill(attn_mask != 0, -100.0).masked_fill(attn_mask == ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `math`

Occurrences: 2

Context: ... hidden states."""  import collections.abc import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_donut_swin.py_docs.md)

### `maybe_pad`

Occurrences: 6

Context: ...rnel_size=patch_size, stride=patch_size)      def maybe_pad(self, pixel_values, height, width):         if wi...

[View in documentation](modeling_donut_swin.py_docs.md)

### `meshgrid`

Occurrences: 2

Context: ...port PreTrainedModel from ...pytorch_utils import meshgrid from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_donut_swin.py_docs.md)

### `mlp_ratio`

Occurrences: 2

Context: ...()         self.dense = nn.Linear(dim, int(config.mlp_ratio * dim))         if isinstance(config.hidden_act, ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `modeling_beit`

Occurrences: 1

Context: ..._feature   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop...

[View in documentation](modeling_donut_swin.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_donut_swin.py_docs.md)

### `modeling_swin`

Occurrences: 19

Context: ...     """ ) # Copied from transformers.models.swin.modeling_swin.SwinEncoderOutput with Swin->DonutSwin class Donu...

[View in documentation](modeling_donut_swin.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_donut_swin.py_docs.md)

### `modeling_vit`

Occurrences: 1

Context: ...config      # Copied from transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding     def in...

[View in documentation](modeling_donut_swin.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_donut_swin.py_docs.md)

### `new_height`

Occurrences: 2

Context: ... 1:]          dim = embeddings.shape[-1]          new_height = height // self.patch_size         new_width = w...

[View in documentation](modeling_donut_swin.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...   new_height = height // self.patch_size         new_width = width // self.patch_size          sqrt_num_posi...

[View in documentation](modeling_donut_swin.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...no_split_modules = ["DonutSwinStage"]      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_donut_swin.py_docs.md)

### `norm_layer`

Occurrences: 4

Context: ...`):             Number of input channels.         norm_layer (`nn.Module`, *optional*, defaults to `nn.LayerNo...

[View in documentation](modeling_donut_swin.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ... heads ({num_heads})"             )          self.num_attention_heads = num_heads         self.attention_head_size = in...

[View in documentation](modeling_donut_swin.py_docs.md)

### `num_channels`

Occurrences: 23

Context: ...o windows.     """     batch_size, height, width, num_channels = input_feature.shape     input_feature = input_f...

[View in documentation](modeling_donut_swin.py_docs.md)

### `num_features`

Occurrences: 2

Context: ...self.num_layers = len(config.depths)         self.num_features = int(config.embed_dim * 2 ** (self.num_layers - ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `num_heads`

Occurrences: 15

Context: ...n(nn.Module):     def __init__(self, config, dim, num_heads, window_size):         super().__init__()        ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...:         Classification (or regression if config.num_labels==1) loss.     logits (`torch.FloatTensor` of shap...

[View in documentation](modeling_donut_swin.py_docs.md)

### `num_layers`

Occurrences: 5

Context: ...id_size):         super().__init__()         self.num_layers = len(config.depths)         self.config = config...

[View in documentation](modeling_donut_swin.py_docs.md)

### `num_patches`

Occurrences: 9

Context: ...ddings = DonutSwinPatchEmbeddings(config)         num_patches = self.patch_embeddings.num_patches         self....

[View in documentation](modeling_donut_swin.py_docs.md)

### `num_positions`

Occurrences: 3

Context: ...    num_patches = embeddings.shape[1] - 1         num_positions = self.position_embeddings.shape[1] - 1          ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `output_attentions`

Occurrences: 25

Context: ...mask: Optional[torch.FloatTensor] = None,         output_attentions: Optional[bool] = False,     ) -> tuple[torch.Ten...

[View in documentation](modeling_donut_swin.py_docs.md)

### `output_dimensions`

Occurrences: 12

Context: ...t, width = pixel_values.shape         embeddings, output_dimensions = self.patch_embeddings(pixel_values)         emb...

[View in documentation](modeling_donut_swin.py_docs.md)

### `output_hidden_states`

Occurrences: 22

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modeling_donut_swin.py_docs.md)

### `output_hidden_states_before_downsampling`

Occurrences: 3

Context: ...ut_hidden_states: Optional[bool] = False,         output_hidden_states_before_downsampling: Optional[bool] = False,         always_partition...

[View in documentation](modeling_donut_swin.py_docs.md)

### `pad_bottom`

Occurrences: 2

Context: ...th % self.window_size) % self.window_size         pad_bottom = (self.window_size - height % self.window_size) ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ..._pad(self, hidden_states, height, width):         pad_right = (self.window_size - width % self.window_size) %...

[View in documentation](modeling_donut_swin.py_docs.md)

### `pad_values`

Occurrences: 12

Context: ...  if width % self.patch_size[1] != 0:             pad_values = (0, self.patch_size[1] - width % self.patch_siz...

[View in documentation](modeling_donut_swin.py_docs.md)

### `patch_embeddings`

Occurrences: 5

Context: ...=False):         super().__init__()          self.patch_embeddings = DonutSwinPatchEmbeddings(config)         num_pa...

[View in documentation](modeling_donut_swin.py_docs.md)

### `patch_grid`

Occurrences: 2

Context: ... = self.patch_embeddings.num_patches         self.patch_grid = self.patch_embeddings.grid_size         self.ma...

[View in documentation](modeling_donut_swin.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...s_embed = self.position_embeddings[:, :1]         patch_pos_embed = self.position_embeddings[:, 1:]          dim = ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `patch_size`

Occurrences: 26

Context: ....Dropout(config.hidden_dropout_prob)         self.patch_size = config.patch_size         self.config = config ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `pixel_values`

Occurrences: 22

Context: ...), dim=1)      def forward(         self,         pixel_values: Optional[torch.FloatTensor],         bool_masked...

[View in documentation](modeling_donut_swin.py_docs.md)

### `pooled_output`

Occurrences: 8

Context: ...    sequence_output = encoder_outputs[0]          pooled_output = None         if self.pooler is not None:       ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `pooler_output`

Occurrences: 3

Context: ...s DonutSwinModelOutput(ModelOutput):     r"""     pooler_output (`torch.FloatTensor` of shape `(batch_size, hidde...

[View in documentation](modeling_donut_swin.py_docs.md)

### `position_embeddings`

Occurrences: 10

Context: ... config.use_absolute_embeddings:             self.position_embeddings = nn.Parameter(torch.zeros(1, num_patches + 1, co...

[View in documentation](modeling_donut_swin.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_donut_swin.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import meshgrid from ...utils import ModelOutput,...

[View in documentation](modeling_donut_swin.py_docs.md)

### `qkv_bias`

Occurrences: 3

Context: ...lf.all_head_size, self.all_head_size, bias=config.qkv_bias)         self.key = nn.Linear(self.all_head_size,...

[View in documentation](modeling_donut_swin.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...size, dim, -1, self.attention_head_size)          query_layer = self.query(hidden_states).view(hidden_shape).tr...

[View in documentation](modeling_donut_swin.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_donut_swin.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...tion_index = relative_coords.sum(-1)         self.register_buffer("relative_position_index", relative_position_inde...

[View in documentation](modeling_donut_swin.py_docs.md)

### `relative_coords`

Occurrences: 7

Context: ...coords_flatten = torch.flatten(coords, 1)         relative_coords = coords_flatten[:, :, None] - coords_flatten[:, ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `relative_position_bias`

Occurrences: 6

Context: ...es / math.sqrt(self.attention_head_size)          relative_position_bias = self.relative_position_bias_table[self.relative...

[View in documentation](modeling_donut_swin.py_docs.md)

### `relative_position_bias_table`

Occurrences: 3

Context: ...window_size, window_size)         )          self.relative_position_bias_table = nn.Parameter(             torch.zeros((2 * self...

[View in documentation](modeling_donut_swin.py_docs.md)

### `relative_position_index`

Occurrences: 4

Context: ...s[:, :, 0] *= 2 * self.window_size[1] - 1         relative_position_index = relative_coords.sum(-1)         self.register_b...

[View in documentation](modeling_donut_swin.py_docs.md)

### `reshaped_hidden_state`

Occurrences: 12

Context: ...     # rearrange b (h w) c -> b c h w             reshaped_hidden_state = hidden_states.view(batch_size, *input_dimension...

[View in documentation](modeling_donut_swin.py_docs.md)

### `reshaped_hidden_states`

Occurrences: 11

Context: ...DonutSwinEncoderOutput(ModelOutput):     r"""     reshaped_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_donut_swin.py_docs.md)

### `return_dict`

Occurrences: 16

Context: ...always_partition: Optional[bool] = False,         return_dict: Optional[bool] = True,     ) -> Union[tuple, Don...

[View in documentation](modeling_donut_swin.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...l] = False,     ) -> tuple[torch.Tensor]:         self_outputs = self.self(hidden_states, attention_mask, output...

[View in documentation](modeling_donut_swin.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...dings = self.norm(embeddings)         batch_size, seq_len, _ = embeddings.size()          if bool_masked_po...

[View in documentation](modeling_donut_swin.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...states` (patch embeddings) of shape `(batch_size, seq_length, hidden_size)` to be consumed by a     Transforme...

[View in documentation](modeling_donut_swin.py_docs.md)

### `sequence_output`

Occurrences: 4

Context: ...      return_dict=return_dict,         )          sequence_output = encoder_outputs[0]          pooled_output = Non...

[View in documentation](modeling_donut_swin.py_docs.md)

### `set_shift_and_window_size`

Occurrences: 2

Context: ...lf.output = DonutSwinOutput(config, dim)      def set_shift_and_window_size(self, input_resolution):         if min(input_res...

[View in documentation](modeling_donut_swin.py_docs.md)

### `shift_size`

Occurrences: 16

Context: ... input_resolution, num_heads, drop_path_rate=0.0, shift_size=0):         super().__init__()         self.chunk...

[View in documentation](modeling_donut_swin.py_docs.md)

### `shifted_hidden_states`

Occurrences: 3

Context: ...shift         if self.shift_size > 0:             shifted_hidden_states = torch.roll(hidden_states, shifts=(-self.shift_s...

[View in documentation](modeling_donut_swin.py_docs.md)

### `shifted_windows`

Occurrences: 3

Context: ....window_size, self.window_size, channels)         shifted_windows = window_reverse(attention_windows, self.window_s...

[View in documentation](modeling_donut_swin.py_docs.md)

### `should_pad`

Occurrences: 2

Context: ..._pad(self, input_feature, height, width):         should_pad = (height % 2 == 1) or (width % 2 == 1)         i...

[View in documentation](modeling_donut_swin.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...    new_width = width // self.patch_size          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_donut_swin.py_docs.md)

### `stage_outputs`

Occurrences: 3

Context: ...ensions = (height, width, height, width)          stage_outputs = (hidden_states, hidden_states_before_downsampli...

[View in documentation](modeling_donut_swin.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True     _no_split_modules = ["DonutSwinStage"]...

[View in documentation](modeling_donut_swin.py_docs.md)

### `torch`

Occurrences: 86

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_donut_swin.py_docs.md)

### `torch_int`

Occurrences: 3

Context: ...tils import ModelOutput, auto_docstring, logging, torch_int from .configuration_donut_swin import DonutSwinCo...

[View in documentation](modeling_donut_swin.py_docs.md)

### `transformers.models.beit.modeling_beit.drop_path`

Occurrences: 1

Context: ...re)          return input_feature   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_donut_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinAttention`

Occurrences: 1

Context: ...es)          return hidden_states   # Copied from transformers.models.swin.modeling_swin.SwinAttention with Swin->DonutSwin class DonutSwinAttention(nn....

[View in documentation](modeling_donut_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinDropPath`

Occurrences: 1

Context: ...* random_tensor     return output   # Copied from transformers.models.swin.modeling_swin.SwinDropPath class DonutSwinDropPath(nn.Module):     """Drop p...

[View in documentation](modeling_donut_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinEmbeddings`

Occurrences: 1

Context: ... num_channels)     return windows   # Copied from transformers.models.swin.modeling_swin.SwinEmbeddings with Swin->DonutSwin class DonutSwinEmbeddings(nn...

[View in documentation](modeling_donut_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinEncoder`

Occurrences: 1

Context: ...[1:]         return stage_outputs   # Copied from transformers.models.swin.modeling_swin.SwinEncoder with Swin->DonutSwin class DonutSwinEncoder(nn.Mo...

[View in documentation](modeling_donut_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinEncoderOutput`

Occurrences: 1

Context: ...en states and attentions.     """ ) # Copied from transformers.models.swin.modeling_swin.SwinEncoderOutput with Swin->DonutSwin class DonutSwinEncoderOutput...

[View in documentation](modeling_donut_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinForImageClassification`

Occurrences: 1

Context: ...r resolution.      </Tip>     """ ) # Copied from transformers.models.swin.modeling_swin.SwinForImageClassification with Swin->DonutSwin,swin->donut class DonutSwinF...

[View in documentation](modeling_donut_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinImageClassifierOutput`

Occurrences: 1

Context: ...for image classification.     """ ) # Copied from transformers.models.swin.modeling_swin.SwinImageClassifierOutput with Swin->DonutSwin class DonutSwinImageClassifi...

[View in documentation](modeling_donut_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinIntermediate`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.swin.modeling_swin.SwinIntermediate class DonutSwinIntermediate(nn.Module):     def _...

[View in documentation](modeling_donut_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinLayer`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.swin.modeling_swin.SwinLayer with Swin->DonutSwin class DonutSwinLayer(nn.Modu...

[View in documentation](modeling_donut_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinModelOutput`

Occurrences: 1

Context: ...f the last hidden states.     """ ) # Copied from transformers.models.swin.modeling_swin.SwinModelOutput with Swin->DonutSwin class DonutSwinModelOutput(M...

[View in documentation](modeling_donut_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.swin.modeling_swin.SwinOutput class DonutSwinOutput(nn.Module):     def __init_...

[View in documentation](modeling_donut_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinPatchEmbeddings`

Occurrences: 1

Context: ...urn embeddings, output_dimensions   # Copied from transformers.models.swin.modeling_swin.SwinPatchEmbeddings with Swin->DonutSwin class DonutSwinPatchEmbeddin...

[View in documentation](modeling_donut_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinPatchMerging`

Occurrences: 1

Context: ...urn embeddings, output_dimensions   # Copied from transformers.models.swin.modeling_swin.SwinPatchMerging class DonutSwinPatchMerging(nn.Module):     """  ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinPreTrainedModel`

Occurrences: 1

Context: ...states,         )   @auto_docstring # Copied from transformers.models.swin.modeling_swin.SwinPreTrainedModel with Swin->DonutSwin,swin->donut class DonutSwinP...

[View in documentation](modeling_donut_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinSelfAttention`

Occurrences: 1

Context: ...     return f"p={self.drop_prob}"   # Copied from transformers.models.swin.modeling_swin.SwinSelfAttention with Swin->DonutSwin class DonutSwinSelfAttention...

[View in documentation](modeling_donut_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinSelfOutput`

Occurrences: 1

Context: ...t_layer,)          return outputs   # Copied from transformers.models.swin.modeling_swin.SwinSelfOutput class DonutSwinSelfOutput(nn.Module):     def __i...

[View in documentation](modeling_donut_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinStage`

Occurrences: 1

Context: ...ut,)         return layer_outputs   # Copied from transformers.models.swin.modeling_swin.SwinStage with Swin->DonutSwin class DonutSwinStage(Gradien...

[View in documentation](modeling_donut_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.window_partition`

Occurrences: 1

Context: ...e[torch.FloatTensor, ...]] = None   # Copied from transformers.models.swin.modeling_swin.window_partition def window_partition(input_feature, window_size):...

[View in documentation](modeling_donut_swin.py_docs.md)

### `transformers.models.swin.modeling_swin.window_reverse`

Occurrences: 1

Context: ... num_channels)     return windows   # Copied from transformers.models.swin.modeling_swin.window_reverse def window_reverse(windows, window_size, height, ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding`

Occurrences: 1

Context: ...e         self.config = config      # Copied from transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding     def interpolate_pos_encoding(self, embeddings...

[View in documentation](modeling_donut_swin.py_docs.md)

### `turns`

Occurrences: 1

Context: ...atchEmbeddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channel...

[View in documentation](modeling_donut_swin.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...             mask = bool_masked_pos.unsqueeze(-1).type_as(mask_tokens)             embeddings = embeddings ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_donut_swin.py_docs.md)

### `use_absolute_embeddings`

Occurrences: 1

Context: ...)) if use_mask_token else None          if config.use_absolute_embeddings:             self.position_embeddings = nn.Parame...

[View in documentation](modeling_donut_swin.py_docs.md)

### `use_mask_token`

Occurrences: 6

Context: ...sk token.     """      def __init__(self, config, use_mask_token=False):         super().__init__()          self....

[View in documentation](modeling_donut_swin.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if pixel_values is None:             rai...

[View in documentation](modeling_donut_swin.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_layer = self.value(hidden_states).view(hidden_shape).tr...

[View in documentation](modeling_donut_swin.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modeling_donut_swin.py_docs.md)

### `was_padded`

Occurrences: 2

Context: ...     attention_windows = shifted_windows          was_padded = pad_values[3] > 0 or pad_values[5] > 0         ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `width_downsampled`

Occurrences: 2

Context: ...mple is not None:             height_downsampled, width_downsampled = (height + 1) // 2, (width + 1) // 2            ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `width_pad`

Occurrences: 3

Context: ...en_states, height, width)          _, height_pad, width_pad, _ = hidden_states.shape         # cyclic shift  ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `width_slice`

Occurrences: 2

Context: ...eight_slice in height_slices:                 for width_slice in width_slices:                     img_mask[:, ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `width_slices`

Occurrences: 2

Context: ...self.shift_size, None),             )             width_slices = (                 slice(0, -self.window_size), ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `window_partition`

Occurrences: 4

Context: ...opied from transformers.models.swin.modeling_swin.window_partition def window_partition(input_feature, window_size):...

[View in documentation](modeling_donut_swin.py_docs.md)

### `window_reverse`

Occurrences: 3

Context: ...opied from transformers.models.swin.modeling_swin.window_reverse def window_reverse(windows, window_size, height, ...

[View in documentation](modeling_donut_swin.py_docs.md)

### `window_size`

Occurrences: 57

Context: ...dow_partition def window_partition(input_feature, window_size):     """     Partitions the given input into win...

[View in documentation](modeling_donut_swin.py_docs.md)

