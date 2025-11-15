# Keywords: modeling_swin2sr.py

**File**: `src/transformers/models/swin2sr/modeling_swin2sr.py`
**Keywords extracted**: 243

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_swin2sr.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...t requests           >>> from transformers import AutoImageProcessor, Swin2SRForImageSuperResolution           >>> pro...

[View in documentation](modeling_swin2sr.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, ImageSuperResolutionOutput from ...modeling_util...

[View in documentation](modeling_swin2sr.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_swin2sr.py_docs.md)

### `FloatTensor`

Occurrences: 9

Context: ...delOutput):     last_hidden_state: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.F...

[View in documentation](modeling_swin2sr.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2022 Microsoft Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_swin2sr.py_docs.md)

### `Image`

Occurrences: 4

Context: ...lass Swin2SRPatchUnEmbeddings(nn.Module):     r"""Image to Patch Unembedding"""      def __init__(self, c...

[View in documentation](modeling_swin2sr.py_docs.md)

### `ImageSuperResolutionOutput`

Occurrences: 3

Context: ... from ...modeling_outputs import BaseModelOutput, ImageSuperResolutionOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_swin2sr.py_docs.md)

### `LayerNorm`

Occurrences: 7

Context: ...e, stride=patch_size)         self.layernorm = nn.LayerNorm(config.embed_dim) if normalize_patches else None ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...oatTensor] = None,         labels: Optional[torch.LongTensor] = None,         output_attentions: Optional[bool...

[View in documentation](modeling_swin2sr.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...ytorch_utils import meshgrid from ...utils import ModelOutput, auto_docstring, logging from .configuration_swin...

[View in documentation](modeling_swin2sr.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...g         self.dim = dim         self.layers = nn.ModuleList(             [                 Swin2SRLayer(     ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `NearestConvUpsampler`

Occurrences: 2

Context: ...lf.final_convolution(x)          return x   class NearestConvUpsampler(nn.Module):     def __init__(self, config, num_fe...

[View in documentation](modeling_swin2sr.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...         if labels is not None:             raise NotImplementedError("Training is not supported at the moment")       ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `Optional`

Occurrences: 24

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_swin2sr.py_docs.md)

### `PixelShuffle`

Occurrences: 3

Context: ...          self.add_module(f"pixelshuffle_{i}", nn.PixelShuffle(2))         elif scale == 3:             self.con...

[View in documentation](modeling_swin2sr.py_docs.md)

### `PixelShuffleAuxUpsampler`

Occurrences: 2

Context: ...e_output)))         return reconstruction   class PixelShuffleAuxUpsampler(nn.Module):     def __init__(self, config, num_fe...

[View in documentation](modeling_swin2sr.py_docs.md)

### `PixelShuffleUpsampler`

Occurrences: 2

Context: ...= self.pixel_shuffle(x)          return x   class PixelShuffleUpsampler(nn.Module):     def __init__(self, config, num_fe...

[View in documentation](modeling_swin2sr.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...perResolutionOutput from ...modeling_utils import PreTrainedModel from ...pytorch_utils import meshgrid from ...uti...

[View in documentation](modeling_swin2sr.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Swin2SR Transformer model."""  import collections...

[View in documentation](modeling_swin2sr.py_docs.md)

### `Swin2SRAttention`

Occurrences: 2

Context: ...swinv2.Swinv2Attention with Swinv2->Swin2SR class Swin2SRAttention(nn.Module):     def __init__(self, config, dim, n...

[View in documentation](modeling_swin2sr.py_docs.md)

### `Swin2SRConfig`

Occurrences: 2

Context: ...tring, logging from .configuration_swin2sr import Swin2SRConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_swin2sr.py_docs.md)

### `Swin2SRDropPath`

Occurrences: 2

Context: ...deling_swin.SwinDropPath with Swin->Swin2SR class Swin2SRDropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `Swin2SREmbeddings`

Occurrences: 2

Context: ...str:         return f"p={self.drop_prob}"   class Swin2SREmbeddings(nn.Module):     """     Construct the patch and o...

[View in documentation](modeling_swin2sr.py_docs.md)

### `Swin2SREncoder`

Occurrences: 2

Context: ..._outputs[1:]         return stage_outputs   class Swin2SREncoder(nn.Module):     def __init__(self, config, grid_s...

[View in documentation](modeling_swin2sr.py_docs.md)

### `Swin2SREncoderOutput`

Occurrences: 3

Context: ...ial hidden states and attentions.     """ ) class Swin2SREncoderOutput(ModelOutput):     last_hidden_state: Optional[tor...

[View in documentation](modeling_swin2sr.py_docs.md)

### `Swin2SRForImageSuperResolution`

Occurrences: 4

Context: ...super resolution and restoration.     """ ) class Swin2SRForImageSuperResolution(Swin2SRPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_swin2sr.py_docs.md)

### `Swin2SRIntermediate`

Occurrences: 2

Context: ...ng_swin.SwinIntermediate with Swin->Swin2SR class Swin2SRIntermediate(nn.Module):     def __init__(self, config, dim): ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `Swin2SRLayer`

Occurrences: 2

Context: ...ing_swinv2.Swinv2Layer with Swinv2->Swin2SR class Swin2SRLayer(nn.Module):     def __init__(         self, confi...

[View in documentation](modeling_swin2sr.py_docs.md)

### `Swin2SRModel`

Occurrences: 4

Context: ... attention mask is (precomputed for all layers in Swin2SRModel forward() function)             mask_shape = atte...

[View in documentation](modeling_swin2sr.py_docs.md)

### `Swin2SROutput`

Occurrences: 2

Context: ...modeling_swin.SwinOutput with Swin->Swin2SR class Swin2SROutput(nn.Module):     def __init__(self, config, dim): ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `Swin2SRPatchEmbeddings`

Occurrences: 3

Context: ...per().__init__()          self.patch_embeddings = Swin2SRPatchEmbeddings(config)         num_patches = self.patch_embeddin...

[View in documentation](modeling_swin2sr.py_docs.md)

### `Swin2SRPatchMerging`

Occurrences: 1

Context: ...nv2.Swinv2PatchMerging with Swinv2->Swin2SR class Swin2SRPatchMerging(nn.Module):     """     Patch Merging Layer.     ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `Swin2SRPatchUnEmbeddings`

Occurrences: 3

Context: ...     return embeddings, output_dimensions   class Swin2SRPatchUnEmbeddings(nn.Module):     r"""Image to Patch Unembedding"""...

[View in documentation](modeling_swin2sr.py_docs.md)

### `Swin2SRPreTrainedModel`

Occurrences: 4

Context: ...elf_attentions,         )   @auto_docstring class Swin2SRPreTrainedModel(PreTrainedModel):     config: Swin2SRConfig     b...

[View in documentation](modeling_swin2sr.py_docs.md)

### `Swin2SRSelfAttention`

Occurrences: 2

Context: ...v2.Swinv2SelfAttention with Swinv2->Swin2SR class Swin2SRSelfAttention(nn.Module):     def __init__(self, config, dim, n...

[View in documentation](modeling_swin2sr.py_docs.md)

### `Swin2SRSelfOutput`

Occurrences: 2

Context: ...ling_swin.SwinSelfOutput with Swin->Swin2SR class Swin2SRSelfOutput(nn.Module):     def __init__(self, config, dim): ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `Swin2SRStage`

Occurrences: 2

Context: ...yer_output,)         return layer_outputs   class Swin2SRStage(GradientCheckpointingLayer):     """     This cor...

[View in documentation](modeling_swin2sr.py_docs.md)

### `SwinDropPath`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinDropPath with Swin->Swin2SR class Swin2SRDropPath(nn.Modul...

[View in documentation](modeling_swin2sr.py_docs.md)

### `SwinIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinIntermediate with Swin->Swin2SR class Swin2SRIntermediate(nn.M...

[View in documentation](modeling_swin2sr.py_docs.md)

### `SwinOutput`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinOutput with Swin->Swin2SR class Swin2SROutput(nn.Module)...

[View in documentation](modeling_swin2sr.py_docs.md)

### `SwinSelfOutput`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinSelfOutput with Swin->Swin2SR class Swin2SRSelfOutput(nn.Mod...

[View in documentation](modeling_swin2sr.py_docs.md)

### `Upsample`

Occurrences: 5

Context: ...ons=encoder_outputs.attentions,         )   class Upsample(nn.Module):     """Upsample module.      Args:   ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `UpsampleOneStep`

Occurrences: 3

Context: ...idden_state)          return hidden_state   class UpsampleOneStep(nn.Module):     """UpsampleOneStep module (the di...

[View in documentation](modeling_swin2sr.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...       if dim % num_heads != 0:             raise ValueError(                 f"The hidden size ({dim}) is not...

[View in documentation](modeling_swin2sr.py_docs.md)

### `__init__`

Occurrences: 40

Context: ...ied in main path of residual blocks)."""      def __init__(self, drop_prob: Optional[float] = None) -> None:...

[View in documentation](modeling_swin2sr.py_docs.md)

### `_compute_window_shift`

Occurrences: 2

Context: ...resolution         window_size, shift_size = self._compute_window_shift(             (config.window_size, config.window_s...

[View in documentation](modeling_swin2sr.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_swin2sr.py_docs.md)

### `add_module`

Occurrences: 2

Context: ...ange(int(math.log2(scale))):                 self.add_module(f"convolution_{i}", nn.Conv2d(num_features, 4 * n...

[View in documentation](modeling_swin2sr.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...,                 mode="bicubic",                 align_corners=False,             )          outputs = self.swin...

[View in documentation](modeling_swin2sr.py_docs.md)

### `all_head_size`

Occurrences: 8

Context: ...ion_head_size = int(dim / num_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_swin2sr.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...utput]:         all_input_dimensions = ()         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_swin2sr.py_docs.md)

### `all_input_dimensions`

Occurrences: 2

Context: ... ) -> Union[tuple, Swin2SREncoderOutput]:         all_input_dimensions = ()         all_hidden_states = () if output_hid...

[View in documentation](modeling_swin2sr.py_docs.md)

### `all_self_attentions`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          if o...

[View in documentation](modeling_swin2sr.py_docs.md)

### `attention_head_size`

Occurrences: 5

Context: ...self.num_attention_heads = num_heads         self.attention_head_size = int(dim / num_heads)         self.all_head_size...

[View in documentation](modeling_swin2sr.py_docs.md)

### `attention_mask`

Occurrences: 7

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.FloatTensor] = None,         outp...

[View in documentation](modeling_swin2sr.py_docs.md)

### `attention_output`

Occurrences: 4

Context: ...tates, attention_mask, output_attentions)         attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `attention_outputs`

Occurrences: 3

Context: ...tn_mask.to(hidden_states_windows.device)          attention_outputs = self.attention(hidden_states_windows, attn_mask...

[View in documentation](modeling_swin2sr.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_swin2sr.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 2

Context: ...kv_bias)         self.dropout = nn.Dropout(config.attention_probs_dropout_prob)      def forward(         self,         hidden_s...

[View in documentation](modeling_swin2sr.py_docs.md)

### `attention_scores`

Occurrences: 12

Context: ... 2)         )          # cosine attention         attention_scores = nn.functional.normalize(query_layer, dim=-1) @ ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `attention_windows`

Occurrences: 9

Context: ... attention_output = attention_outputs[0]          attention_windows = attention_output.view(-1, self.window_size, sel...

[View in documentation](modeling_swin2sr.py_docs.md)

### `attn_mask`

Occurrences: 12

Context: ... self.window_size * self.window_size)             attn_mask = mask_windows.unsqueeze(1) - mask_windows.unsque...

[View in documentation](modeling_swin2sr.py_docs.md)

### `auto_docstring`

Occurrences: 7

Context: ...import meshgrid from ...utils import ModelOutput, auto_docstring, logging from .configuration_swin2sr import Swin2...

[View in documentation](modeling_swin2sr.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...l(PreTrainedModel):     config: Swin2SRConfig     base_model_prefix = "swin2sr"     main_input_name = "pixel_values" ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `batch_size`

Occurrences: 21

Context: ...titions the given input into windows.     """     batch_size, height, width, num_channels = input_feature.shap...

[View in documentation](modeling_swin2sr.py_docs.md)

### `collections.abc`

Occurrences: 6

Context: ... """PyTorch Swin2SR Transformer model."""  import collections.abc import math from dataclasses import dataclass fro...

[View in documentation](modeling_swin2sr.py_docs.md)

### `context_layer`

Occurrences: 8

Context: ...obs)          # Mask heads if we want to          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `continuous_position_bias_mlp`

Occurrences: 3

Context: ...te continuous relative position bias         self.continuous_position_bias_mlp = nn.Sequential(             nn.Linear(2, 512, bi...

[View in documentation](modeling_swin2sr.py_docs.md)

### `conv_after_aux`

Occurrences: 2

Context: ...tures, config.num_channels, 3, 1, 1)         self.conv_after_aux = nn.Sequential(nn.Conv2d(3, num_features, 3, 1, ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `conv_after_body`

Occurrences: 2

Context: ...d = Swin2SRPatchUnEmbeddings(config)         self.conv_after_body = nn.Conv2d(config.embed_dim, config.embed_dim, 3...

[View in documentation](modeling_swin2sr.py_docs.md)

### `conv_aux`

Occurrences: 2

Context: ...ivation = nn.LeakyReLU(inplace=True)         self.conv_aux = nn.Conv2d(num_features, config.num_channels, 3,...

[View in documentation](modeling_swin2sr.py_docs.md)

### `conv_before_upsample`

Occurrences: 6

Context: ...eatures):         super().__init__()         self.conv_before_upsample = nn.Conv2d(config.embed_dim, num_features, 3, 1,...

[View in documentation](modeling_swin2sr.py_docs.md)

### `conv_bicubic`

Occurrences: 2

Context: ...       self.upscale = config.upscale         self.conv_bicubic = nn.Conv2d(config.num_channels, num_features, 3,...

[View in documentation](modeling_swin2sr.py_docs.md)

### `conv_hr`

Occurrences: 2

Context: ...num_features, num_features, 3, 1, 1)         self.conv_hr = nn.Conv2d(num_features, num_features, 3, 1, 1) ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `coords_flatten`

Occurrences: 3

Context: ...rid([coords_h, coords_w], indexing="ij"))         coords_flatten = torch.flatten(coords, 1)         relative_coord...

[View in documentation](modeling_swin2sr.py_docs.md)

### `coords_h`

Occurrences: 2

Context: ...on index for each token inside the window         coords_h = torch.arange(self.window_size[0])         coord...

[View in documentation](modeling_swin2sr.py_docs.md)

### `coords_w`

Occurrences: 2

Context: ...rds_h = torch.arange(self.window_size[0])         coords_w = torch.arange(self.window_size[1])         coord...

[View in documentation](modeling_swin2sr.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Swin2SR encoder's outputs, with potential...

[View in documentation](modeling_swin2sr.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...llections.abc import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...odel."""  import collections.abc import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_swin2sr.py_docs.md)

### `drop_path`

Occurrences: 8

Context: ...opied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_swin2sr.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ...  self, config, dim, input_resolution, num_heads, drop_path_rate=0.0, shift_size=0, pretrained_window_size=0     )...

[View in documentation](modeling_swin2sr.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...beit.drop_path def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_swin2sr.py_docs.md)

### `embed_dim`

Occurrences: 17

Context: ....Parameter(torch.zeros(1, num_patches + 1, config.embed_dim))         else:             self.position_embeddi...

[View in documentation](modeling_swin2sr.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...gs = self.first_convolution(pixel_values)         embedding_output, input_dimensions = self.embeddings(embeddings)  ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...dimensions = self.embeddings(embeddings)          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_swin2sr.py_docs.md)

### `final_convolution`

Occurrences: 8

Context: ...sample(config.upscale, num_features)         self.final_convolution = nn.Conv2d(num_features, config.num_channels_out...

[View in documentation](modeling_swin2sr.py_docs.md)

### `first_convolution`

Occurrences: 2

Context: ...  self.img_range = config.img_range          self.first_convolution = nn.Conv2d(config.num_channels, config.embed_dim...

[View in documentation](modeling_swin2sr.py_docs.md)

### `forward`

Occurrences: 22

Context: ...t__()         self.drop_prob = drop_prob      def forward(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modeling_swin2sr.py_docs.md)

### `from`

Occurrences: 25

Context: ...mer model."""  import collections.abc import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_swin2sr.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...tion           >>> processor = AutoImageProcessor.from_pretrained("caidas/swin2SR-classical-sr-x2-64")          >>>...

[View in documentation](modeling_swin2sr.py_docs.md)

### `get_attn_mask`

Occurrences: 2

Context: ...]         return window_size, shift_size      def get_attn_mask(self, height, width, dtype):         if self.shif...

[View in documentation](modeling_swin2sr.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.patch_embed...

[View in documentation](modeling_swin2sr.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...n_swin2sr import Swin2SRConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_swin2sr.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...num_stages)             ]         )          self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_swin2sr.py_docs.md)

### `grid_size`

Occurrences: 4

Context: ...ncoder(nn.Module):     def __init__(self, config, grid_size):         super().__init__()         self.num_sta...

[View in documentation](modeling_swin2sr.py_docs.md)

### `height_pad`

Occurrences: 3

Context: ...aybe_pad(hidden_states, height, width)         _, height_pad, width_pad, _ = hidden_states.shape         # cyc...

[View in documentation](modeling_swin2sr.py_docs.md)

### `height_slice`

Occurrences: 2

Context: ...          )             count = 0             for height_slice in height_slices:                 for width_slice...

[View in documentation](modeling_swin2sr.py_docs.md)

### `height_slices`

Occurrences: 2

Context: ...s((1, height, width, 1), dtype=dtype)             height_slices = (                 slice(0, -self.window_size), ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `height_width`

Occurrences: 1

Context: ...rd(self, embeddings, x_size):         batch_size, height_width, num_channels = embeddings.shape         embeddin...

[View in documentation](modeling_swin2sr.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...ig.mlp_ratio * dim))         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_swin2sr.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 2

Context: ... = None          self.dropout = nn.Dropout(config.hidden_dropout_prob)         self.window_size = config.window_size   ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `hidden_state`

Occurrences: 10

Context: ...orted scales: 2^n and 3.")      def forward(self, hidden_state):         if (self.scale & (self.scale - 1)) == 0...

[View in documentation](modeling_swin2sr.py_docs.md)

### `hidden_states`

Occurrences: 75

Context: ...den_state: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_swin2sr.py_docs.md)

### `hidden_states_windows`

Occurrences: 5

Context: ...idden_states          # partition windows         hidden_states_windows = window_partition(shifted_hidden_states, self.wi...

[View in documentation](modeling_swin2sr.py_docs.md)

### `image_size`

Occurrences: 9

Context: ...)         num_channels = config.embed_dim         image_size, patch_size = config.image_size, config.patch_siz...

[View in documentation](modeling_swin2sr.py_docs.md)

### `img_mask`

Occurrences: 3

Context: ...ifted window multihead self attention             img_mask = torch.zeros((1, height, width, 1), dtype=dtype)...

[View in documentation](modeling_swin2sr.py_docs.md)

### `img_range`

Occurrences: 5

Context: ...fer("mean", mean, persistent=False)          self.img_range = config.img_range          self.first_convolutio...

[View in documentation](modeling_swin2sr.py_docs.md)

### `in_channels`

Occurrences: 3

Context: ...cale factor. Supported scales: 2^n and 3.         in_channels (int):             Channel number of intermediate...

[View in documentation](modeling_swin2sr.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_swin2sr.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...init.trunc_normal_(module.weight, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `input_dimensions`

Occurrences: 14

Context: ...   def forward(self, input_feature: torch.Tensor, input_dimensions: tuple[int, int]) -> torch.Tensor:         height...

[View in documentation](modeling_swin2sr.py_docs.md)

### `input_feature`

Occurrences: 27

Context: ...deling_swin.window_partition def window_partition(input_feature, window_size):     """     Partitions the given i...

[View in documentation](modeling_swin2sr.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...swin2sr"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_swin2sr.py_docs.md)

### `input_resolution`

Occurrences: 13

Context: ...  """     Patch Merging Layer.      Args:         input_resolution (`tuple[int]`):             Resolution of input f...

[View in documentation](modeling_swin2sr.py_docs.md)

### `input_tensor`

Occurrences: 1

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_swin2sr.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_swin2sr.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...ction = nn.Conv2d(num_channels, config.embed_dim, kernel_size=patch_size, stride=patch_size)         self.layer...

[View in documentation](modeling_swin2sr.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...e)             .transpose(1, 2)         )         key_layer = (             self.key(hidden_states)          ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ..."" ) class Swin2SREncoderOutput(ModelOutput):     last_hidden_state: Optional[torch.FloatTensor] = None     hidden_st...

[View in documentation](modeling_swin2sr.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...  height, width = input_dimensions         for i, layer_module in enumerate(self.layers):             layer_outp...

[View in documentation](modeling_swin2sr.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...f.layernorm_before = nn.LayerNorm(dim, eps=config.layer_norm_eps)         self.drop_path = Swin2SRDropPath(drop_pa...

[View in documentation](modeling_swin2sr.py_docs.md)

### `layer_output`

Occurrences: 7

Context: ...shortcut + self.drop_path(hidden_states)          layer_output = self.intermediate(hidden_states)         layer_...

[View in documentation](modeling_swin2sr.py_docs.md)

### `layer_outputs`

Occurrences: 9

Context: ...path(self.layernorm_after(layer_output))          layer_outputs = (layer_output, attention_outputs[1]) if output_...

[View in documentation](modeling_swin2sr.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ....output = Swin2SROutput(config, dim)         self.layernorm_after = nn.LayerNorm(dim, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ..., pretrained_window_size),         )         self.layernorm_before = nn.LayerNorm(dim, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `logit_scale`

Occurrences: 4

Context: ...window_size = pretrained_window_size         self.logit_scale = nn.Parameter(torch.log(10 * torch.ones((num_hea...

[View in documentation](modeling_swin2sr.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...in2SRConfig     base_model_prefix = "swin2sr"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `mask_shape`

Occurrences: 3

Context: ...s in Swin2SRModel forward() function)             mask_shape = attention_mask.shape[0]             attention_s...

[View in documentation](modeling_swin2sr.py_docs.md)

### `mask_windows`

Occurrences: 5

Context: ...count                     count += 1              mask_windows = window_partition(img_mask, self.window_size)   ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `masked_fill`

Occurrences: 2

Context: ...ws.unsqueeze(2)             attn_mask = attn_mask.masked_fill(attn_mask != 0, -100.0).masked_fill(attn_mask == ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `math`

Occurrences: 5

Context: ...nsformer model."""  import collections.abc import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_swin2sr.py_docs.md)

### `maybe_pad`

Occurrences: 4

Context: ...         self.norm = norm_layer(2 * dim)      def maybe_pad(self, input_feature, height, width):         shou...

[View in documentation](modeling_swin2sr.py_docs.md)

### `meshgrid`

Occurrences: 3

Context: ...port PreTrainedModel from ...pytorch_utils import meshgrid from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_swin2sr.py_docs.md)

### `mlp_ratio`

Occurrences: 2

Context: ...()         self.dense = nn.Linear(dim, int(config.mlp_ratio * dim))         if isinstance(config.hidden_act, ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `modeling_beit`

Occurrences: 1

Context: ... windows   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop...

[View in documentation](modeling_swin2sr.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_swin2sr.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ImageSuperResolutionOutpu...

[View in documentation](modeling_swin2sr.py_docs.md)

### `modeling_swin`

Occurrences: 6

Context: ...] = None   # Copied from transformers.models.swin.modeling_swin.window_partition def window_partition(input_featu...

[View in documentation](modeling_swin2sr.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...seModelOutput, ImageSuperResolutionOutput from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_swin2sr.py_docs.md)

### `modulo_pad_height`

Occurrences: 2

Context: ...    window_size = self.config.window_size         modulo_pad_height = (window_size - height % window_size) % window_s...

[View in documentation](modeling_swin2sr.py_docs.md)

### `modulo_pad_width`

Occurrences: 2

Context: ...ize - height % window_size) % window_size         modulo_pad_width = (window_size - width % window_size) % window_si...

[View in documentation](modeling_swin2sr.py_docs.md)

### `negative_slope`

Occurrences: 3

Context: ... dim // 4, 3, 1, 1),                 nn.LeakyReLU(negative_slope=0.2, inplace=True),                 nn.Conv2d(dim...

[View in documentation](modeling_swin2sr.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_swin2sr.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...upports_gradient_checkpointing = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_swin2sr.py_docs.md)

### `norm_layer`

Occurrences: 3

Context: ...`):             Number of input channels.         norm_layer (`nn.Module`, *optional*, defaults to `nn.LayerNo...

[View in documentation](modeling_swin2sr.py_docs.md)

### `normalize_patches`

Occurrences: 3

Context: ...ddings(nn.Module):     def __init__(self, config, normalize_patches=True):         super().__init__()         num_cha...

[View in documentation](modeling_swin2sr.py_docs.md)

### `num_attention_heads`

Occurrences: 10

Context: ... heads ({num_heads})"             )          self.num_attention_heads = num_heads         self.attention_head_size = in...

[View in documentation](modeling_swin2sr.py_docs.md)

### `num_channels`

Occurrences: 22

Context: ...o windows.     """     batch_size, height, width, num_channels = input_feature.shape     input_feature = input_f...

[View in documentation](modeling_swin2sr.py_docs.md)

### `num_channels_out`

Occurrences: 6

Context: ...g          if config.num_channels == 3 and config.num_channels_out == 3:             mean = torch.tensor([0.4488, 0....

[View in documentation](modeling_swin2sr.py_docs.md)

### `num_features`

Occurrences: 30

Context: ...cale factor. Supported scales: 2^n and 3.         num_features (`int`):             Channel number of intermedia...

[View in documentation](modeling_swin2sr.py_docs.md)

### `num_heads`

Occurrences: 18

Context: ...n(nn.Module):     def __init__(self, config, dim, num_heads, window_size, pretrained_window_size=[0, 0]):    ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `num_patches`

Occurrences: 4

Context: ...beddings = Swin2SRPatchEmbeddings(config)         num_patches = self.patch_embeddings.num_patches          if c...

[View in documentation](modeling_swin2sr.py_docs.md)

### `num_stages`

Occurrences: 2

Context: ...id_size):         super().__init__()         self.num_stages = len(config.depths)         self.config = config...

[View in documentation](modeling_swin2sr.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...hon          >>> import torch          >>> import numpy as np          >>> from PIL import Image         ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `out_channels`

Occurrences: 3

Context: ... Channel number of intermediate features.         out_channels (int):             Channel number of output featu...

[View in documentation](modeling_swin2sr.py_docs.md)

### `output_attentions`

Occurrences: 25

Context: ...mask: Optional[torch.FloatTensor] = None,         output_attentions: Optional[bool] = False,     ) -> tuple[torch.Ten...

[View in documentation](modeling_swin2sr.py_docs.md)

### `output_dimensions`

Occurrences: 9

Context: ...sor]) -> tuple[torch.Tensor]:         embeddings, output_dimensions = self.patch_embeddings(pixel_values)          if...

[View in documentation](modeling_swin2sr.py_docs.md)

### `output_hidden_states`

Occurrences: 14

Context: ...utput_attentions: Optional[bool] = False,         output_hidden_states: Optional[bool] = False,         return_dict: Opt...

[View in documentation](modeling_swin2sr.py_docs.md)

### `pad_and_normalize`

Occurrences: 2

Context: ... return self.embeddings.patch_embeddings      def pad_and_normalize(self, pixel_values):         _, _, height, width ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `pad_bottom`

Occurrences: 2

Context: ...th % self.window_size) % self.window_size         pad_bottom = (self.window_size - height % self.window_size) ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ..._pad(self, hidden_states, height, width):         pad_right = (self.window_size - width % self.window_size) %...

[View in documentation](modeling_swin2sr.py_docs.md)

### `pad_values`

Occurrences: 8

Context: ...idth % 2 == 1)         if should_pad:             pad_values = (0, 0, 0, width % 2, 0, height % 2)            ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ... // 4, dim, 3, 1, 1),             )          self.patch_embed = Swin2SRPatchEmbeddings(config, normalize_patche...

[View in documentation](modeling_swin2sr.py_docs.md)

### `patch_embeddings`

Occurrences: 5

Context: ...config):         super().__init__()          self.patch_embeddings = Swin2SRPatchEmbeddings(config)         num_patc...

[View in documentation](modeling_swin2sr.py_docs.md)

### `patch_size`

Occurrences: 11

Context: ...m_channels = config.embed_dim         image_size, patch_size = config.image_size, config.patch_size          i...

[View in documentation](modeling_swin2sr.py_docs.md)

### `patch_unembed`

Occurrences: 4

Context: ...gs(config, normalize_patches=False)          self.patch_unembed = Swin2SRPatchUnEmbeddings(config)      def forwa...

[View in documentation](modeling_swin2sr.py_docs.md)

### `patches_resolution`

Occurrences: 6

Context: ...c.Iterable) else (patch_size, patch_size)         patches_resolution = [image_size[0] // patch_size[0], image_size[1] ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `pixel_shuffle`

Occurrences: 2

Context: ... (scale**2) * out_channels, 3, 1, 1)         self.pixel_shuffle = nn.PixelShuffle(scale)      def forward(self, x...

[View in documentation](modeling_swin2sr.py_docs.md)

### `pixel_values`

Occurrences: 21

Context: ..._size = config.window_size      def forward(self, pixel_values: Optional[torch.FloatTensor]) -> tuple[torch.Tens...

[View in documentation](modeling_swin2sr.py_docs.md)

### `pixelshuffle_aux`

Occurrences: 3

Context: ...ig, num_features)         elif self.upsampler == "pixelshuffle_aux":             self.upsample = PixelShuffleAuxUpsa...

[View in documentation](modeling_swin2sr.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ... config.use_absolute_embeddings:             self.position_embeddings = nn.Parameter(torch.zeros(1, num_patches + 1, co...

[View in documentation](modeling_swin2sr.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_swin2sr.py_docs.md)

### `pretrained_window_size`

Occurrences: 22

Context: ...init__(self, config, dim, num_heads, window_size, pretrained_window_size=[0, 0]):         super().__init__()         if di...

[View in documentation](modeling_swin2sr.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import meshgrid from ...utils import ModelOutput,...

[View in documentation](modeling_swin2sr.py_docs.md)

### `qkv_bias`

Occurrences: 2

Context: ...lf.all_head_size, self.all_head_size, bias=config.qkv_bias)         self.key = nn.Linear(self.all_head_size,...

[View in documentation](modeling_swin2sr.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ..., dim, num_channels = hidden_states.shape         query_layer = (             self.query(hidden_states)        ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_swin2sr.py_docs.md)

### `register_buffer`

Occurrences: 3

Context: ...sition_bias_mlp.parameters()).dtype)         self.register_buffer("relative_coords_table", relative_coords_table, p...

[View in documentation](modeling_swin2sr.py_docs.md)

### `relative_coords`

Occurrences: 7

Context: ...coords_flatten = torch.flatten(coords, 1)         relative_coords = coords_flatten[:, :, None] - coords_flatten[:, ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `relative_coords_h`

Occurrences: 2

Context: ...   )          # get relative_coords_table         relative_coords_h = torch.arange(-(self.window_size[0] - 1), self.w...

[View in documentation](modeling_swin2sr.py_docs.md)

### `relative_coords_table`

Occurrences: 15

Context: ..., num_heads, bias=False)         )          # get relative_coords_table         relative_coords_h = torch.arange(-(self.w...

[View in documentation](modeling_swin2sr.py_docs.md)

### `relative_coords_w`

Occurrences: 2

Context: ...indow_size[0], dtype=torch.int64).float()         relative_coords_w = torch.arange(-(self.window_size[1] - 1), self.w...

[View in documentation](modeling_swin2sr.py_docs.md)

### `relative_position_bias`

Occurrences: 6

Context: ..._height*window_width,num_attention_heads]         relative_position_bias = relative_position_bias_table[self.relative_posi...

[View in documentation](modeling_swin2sr.py_docs.md)

### `relative_position_bias_table`

Occurrences: 2

Context: ...n_scores = attention_scores * logit_scale         relative_position_bias_table = self.continuous_position_bias_mlp(self.relative...

[View in documentation](modeling_swin2sr.py_docs.md)

### `relative_position_index`

Occurrences: 4

Context: ...s[:, :, 0] *= 2 * self.window_size[1] - 1         relative_position_index = relative_coords.sum(-1)         self.register_b...

[View in documentation](modeling_swin2sr.py_docs.md)

### `requests`

Occurrences: 2

Context: ...    >>> from PIL import Image          >>> import requests           >>> from transformers import AutoImageP...

[View in documentation](modeling_swin2sr.py_docs.md)

### `resi_connection`

Occurrences: 2

Context: ...depth)             ]         )          if config.resi_connection == "1conv":             self.conv = nn.Conv2d(dim...

[View in documentation](modeling_swin2sr.py_docs.md)

### `return_dict`

Occurrences: 16

Context: ...ut_hidden_states: Optional[bool] = False,         return_dict: Optional[bool] = True,     ) -> Union[tuple, Swi...

[View in documentation](modeling_swin2sr.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... the model          >>> inputs = processor(image, return_tensors="pt")           >>> # forward pass          >>> w...

[View in documentation](modeling_swin2sr.py_docs.md)

### `scale_factor`

Occurrences: 2

Context: ...(torch.nn.functional.interpolate(sequence_output, scale_factor=2, mode="nearest"))         )         sequence_ou...

[View in documentation](modeling_swin2sr.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...l] = False,     ) -> tuple[torch.Tensor]:         self_outputs = self.self(hidden_states, attention_mask, output...

[View in documentation](modeling_swin2sr.py_docs.md)

### `sequence_output`

Occurrences: 35

Context: ...      return_dict=return_dict,         )          sequence_output = encoder_outputs[0]         sequence_output = se...

[View in documentation](modeling_swin2sr.py_docs.md)

### `shift_size`

Occurrences: 20

Context: ... input_resolution, num_heads, drop_path_rate=0.0, shift_size=0, pretrained_window_size=0     ):         super(...

[View in documentation](modeling_swin2sr.py_docs.md)

### `shifted_hidden_states`

Occurrences: 3

Context: ...shift         if self.shift_size > 0:             shifted_hidden_states = torch.roll(hidden_states, shifts=(-self.shift_s...

[View in documentation](modeling_swin2sr.py_docs.md)

### `shifted_windows`

Occurrences: 3

Context: ....window_size, self.window_size, channels)         shifted_windows = window_reverse(attention_windows, self.window_s...

[View in documentation](modeling_swin2sr.py_docs.md)

### `should_pad`

Occurrences: 2

Context: ..._pad(self, input_feature, height, width):         should_pad = (height % 2 == 1) or (width % 2 == 1)         i...

[View in documentation](modeling_swin2sr.py_docs.md)

### `stage_idx`

Occurrences: 5

Context: ...size[1]),                     depth=config.depths[stage_idx],                     num_heads=config.num_heads[...

[View in documentation](modeling_swin2sr.py_docs.md)

### `stage_module`

Occurrences: 2

Context: ...hidden_states += (hidden_states,)          for i, stage_module in enumerate(self.stages):             layer_outp...

[View in documentation](modeling_swin2sr.py_docs.md)

### `stage_outputs`

Occurrences: 3

Context: ...hidden_states = hidden_states + residual          stage_outputs = (hidden_states, output_dimensions)          if ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_swin2sr.py_docs.md)

### `target_shift_size`

Occurrences: 2

Context: ...f _compute_window_shift(self, target_window_size, target_shift_size) -> tuple[tuple[int, int], tuple[int, int]]:     ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `target_window_size`

Occurrences: 2

Context: ...er_norm_eps)      def _compute_window_shift(self, target_window_size, target_shift_size) -> tuple[tuple[int, int], tup...

[View in documentation](modeling_swin2sr.py_docs.md)

### `torch`

Occurrences: 68

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_swin2sr.py_docs.md)

### `transformers`

Occurrences: 12

Context: ...[tuple[torch.FloatTensor]] = None   # Copied from transformers.models.swin.modeling_swin.window_partition def wi...

[View in documentation](modeling_swin2sr.py_docs.md)

### `transformers.models.beit.modeling_beit.drop_path`

Occurrences: 1

Context: ... num_channels)     return windows   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_swin2sr.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinDropPath`

Occurrences: 1

Context: ...* random_tensor     return output   # Copied from transformers.models.swin.modeling_swin.SwinDropPath with Swin->Swin2SR class Swin2SRDropPath(nn.Modul...

[View in documentation](modeling_swin2sr.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinIntermediate`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.swin.modeling_swin.SwinIntermediate with Swin->Swin2SR class Swin2SRIntermediate(nn.M...

[View in documentation](modeling_swin2sr.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.swin.modeling_swin.SwinOutput with Swin->Swin2SR class Swin2SROutput(nn.Module)...

[View in documentation](modeling_swin2sr.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinSelfOutput`

Occurrences: 1

Context: ...t_layer,)          return outputs   # Copied from transformers.models.swin.modeling_swin.SwinSelfOutput with Swin->Swin2SR class Swin2SRSelfOutput(nn.Mod...

[View in documentation](modeling_swin2sr.py_docs.md)

### `transformers.models.swin.modeling_swin.window_partition`

Occurrences: 1

Context: ...[tuple[torch.FloatTensor]] = None   # Copied from transformers.models.swin.modeling_swin.window_partition def window_partition(input_feature, window_size):...

[View in documentation](modeling_swin2sr.py_docs.md)

### `transformers.models.swin.modeling_swin.window_reverse`

Occurrences: 1

Context: ... num_channels)     return windows   # Copied from transformers.models.swin.modeling_swin.window_reverse def window_reverse(windows, window_size, height, ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `transformers.models.swinv2.modeling_swinv2.Swinv2Attention`

Occurrences: 1

Context: ...es)          return hidden_states   # Copied from transformers.models.swinv2.modeling_swinv2.Swinv2Attention with Swinv2->Swin2SR class Swin2SRAttention(nn.Mo...

[View in documentation](modeling_swin2sr.py_docs.md)

### `transformers.models.swinv2.modeling_swinv2.Swinv2Layer`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.swinv2.modeling_swinv2.Swinv2Layer with Swinv2->Swin2SR class Swin2SRLayer(nn.Module...

[View in documentation](modeling_swin2sr.py_docs.md)

### `transformers.models.swinv2.modeling_swinv2.Swinv2PatchMerging`

Occurrences: 1

Context: ...Ph*Pw C         return embeddings   # Copied from transformers.models.swinv2.modeling_swinv2.Swinv2PatchMerging with Swinv2->Swin2SR class Swin2SRPatchMerging(nn...

[View in documentation](modeling_swin2sr.py_docs.md)

### `transformers.models.swinv2.modeling_swinv2.Swinv2SelfAttention`

Occurrences: 1

Context: ...re)          return input_feature   # Copied from transformers.models.swinv2.modeling_swinv2.Swinv2SelfAttention with Swinv2->Swin2SR class Swin2SRSelfAttention(n...

[View in documentation](modeling_swin2sr.py_docs.md)

### `trunc_normal_`

Occurrences: 1

Context: ...module, (nn.Linear, nn.Conv2d)):             init.trunc_normal_(module.weight, std=self.config.initializer_range)...

[View in documentation](modeling_swin2sr.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...          # 2. normalize         mean = self.mean.type_as(pixel_values)         pixel_values = (pixel_value...

[View in documentation](modeling_swin2sr.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_swin2sr.py_docs.md)

### `use_absolute_embeddings`

Occurrences: 1

Context: ...f.patch_embeddings.num_patches          if config.use_absolute_embeddings:             self.position_embeddings = nn.Parame...

[View in documentation](modeling_swin2sr.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          _, _, height, width = pixel_values.shape...

[View in documentation](modeling_swin2sr.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...e)             .transpose(1, 2)         )         value_layer = (             self.value(hidden_states)        ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `was_padded`

Occurrences: 2

Context: ...     attention_windows = shifted_windows          was_padded = pad_values[3] > 0 or pad_values[5] > 0         ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `width_pad`

Occurrences: 3

Context: ...den_states, height, width)         _, height_pad, width_pad, _ = hidden_states.shape         # cyclic shift  ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `width_slice`

Occurrences: 2

Context: ...eight_slice in height_slices:                 for width_slice in width_slices:                     img_mask[:, ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `width_slices`

Occurrences: 2

Context: ...self.shift_size, None),             )             width_slices = (                 slice(0, -self.window_size), ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `window_height`

Occurrences: 5

Context: ...us()             .unsqueeze(0)         )  # [1, 2*window_height - 1, 2*window_width - 1, 2]         if pretrained...

[View in documentation](modeling_swin2sr.py_docs.md)

### `window_partition`

Occurrences: 4

Context: ...opied from transformers.models.swin.modeling_swin.window_partition def window_partition(input_feature, window_size):...

[View in documentation](modeling_swin2sr.py_docs.md)

### `window_reverse`

Occurrences: 3

Context: ...opied from transformers.models.swin.modeling_swin.window_reverse def window_reverse(windows, window_size, height, ...

[View in documentation](modeling_swin2sr.py_docs.md)

### `window_size`

Occurrences: 77

Context: ...dow_partition def window_partition(input_feature, window_size):     """     Partitions the given input into win...

[View in documentation](modeling_swin2sr.py_docs.md)

### `window_width`

Occurrences: 5

Context: ...queeze(0)         )  # [1, 2*window_height - 1, 2*window_width - 1, 2]         if pretrained_window_size[0] > 0:...

[View in documentation](modeling_swin2sr.py_docs.md)

### `x_size`

Occurrences: 3

Context: ...nfig.embed_dim      def forward(self, embeddings, x_size):         batch_size, height_width, num_channels ...

[View in documentation](modeling_swin2sr.py_docs.md)

