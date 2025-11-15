# Keywords: modeling_swinv2.py

**File**: `src/transformers/models/swinv2/modeling_swinv2.py`
**Keywords extracted**: 281

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_swinv2.py_docs.md)

### `AutoBackbone`

Occurrences: 2

Context: ... >>> from transformers import AutoImageProcessor, AutoBackbone         >>> import torch         >>> from PIL imp...

[View in documentation](modeling_swinv2.py_docs.md)

### `AutoImageProcessor`

Occurrences: 4

Context: ...   ```python         >>> from transformers import AutoImageProcessor, Swinv2ForMaskedImageModeling         >>> import ...

[View in documentation](modeling_swinv2.py_docs.md)

### `BackboneMixin`

Occurrences: 2

Context: ...ng, torch_int from ...utils.backbone_utils import BackboneMixin from .configuration_swinv2 import Swinv2Config   ...

[View in documentation](modeling_swinv2.py_docs.md)

### `BackboneOutput`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BackboneOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_swinv2.py_docs.md)

### `BoolTensor`

Occurrences: 5

Context: ...tTensor],         bool_masked_pos: Optional[torch.BoolTensor] = None,         interpolate_pos_encoding: bool =...

[View in documentation](modeling_swinv2.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_swinv2.py_docs.md)

### `FloatTensor`

Occurrences: 39

Context: ...    r"""     reshaped_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned when `output_hidden_state...

[View in documentation](modeling_swinv2.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ... retrieve the final output instead.",             FutureWarning,         )         return self.reconstruction   @...

[View in documentation](modeling_swinv2.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BackboneOutput fr...

[View in documentation](modeling_swinv2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2022 Microsoft Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_swinv2.py_docs.md)

### `Image`

Occurrences: 4

Context: ...     >>> import torch         >>> from PIL import Image         >>> import requests          >>> url = "h...

[View in documentation](modeling_swinv2.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...nal hidden state     of the [CLS] token) e.g. for ImageNet.      <Tip>          Note that it's possible to f...

[View in documentation](modeling_swinv2.py_docs.md)

### `LayerNorm`

Occurrences: 8

Context: ...osition_embeddings = None          self.norm = nn.LayerNorm(config.embed_dim)         self.dropout = nn.Dropo...

[View in documentation](modeling_swinv2.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...oatTensor] = None,         labels: Optional[torch.LongTensor] = None,         output_attentions: Optional[bool...

[View in documentation](modeling_swinv2.py_docs.md)

### `MaskFormer`

Occurrences: 1

Context: ...ackbone, to be used with frameworks like DETR and MaskFormer.     """ ) class Swinv2Backbone(Swinv2PreTrainedM...

[View in documentation](modeling_swinv2.py_docs.md)

### `ModelOutput`

Occurrences: 5

Context: ...ytorch_utils import meshgrid from ...utils import ModelOutput, auto_docstring, logging, torch_int from ...utils...

[View in documentation](modeling_swinv2.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...    blocks.append(block)         self.blocks = nn.ModuleList(blocks)          # patch merging layer         if...

[View in documentation](modeling_swinv2.py_docs.md)

### `Optional`

Occurrences: 52

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import Tensor, nn...

[View in documentation](modeling_swinv2.py_docs.md)

### `PixelShuffle`

Occurrences: 1

Context: ...nels, kernel_size=1             ),             nn.PixelShuffle(config.encoder_stride),         )          # Init...

[View in documentation](modeling_swinv2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...port BackboneOutput from ...modeling_utils import PreTrainedModel from ...pytorch_utils import meshgrid from ...uti...

[View in documentation](modeling_swinv2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Swinv2 Transformer model."""  import collections....

[View in documentation](modeling_swinv2.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...egression if config.num_labels==1) scores (before SoftMax).     reshaped_hidden_states (`tuple(torch.FloatT...

[View in documentation](modeling_swinv2.py_docs.md)

### `SwinDropPath`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinDropPath with Swin->Swinv2 class Swinv2DropPath(nn.Module)...

[View in documentation](modeling_swinv2.py_docs.md)

### `SwinEmbeddings`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinEmbeddings with Swin->Swinv2 class Swinv2Embeddings(nn.Modul...

[View in documentation](modeling_swinv2.py_docs.md)

### `SwinEncoderOutput`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinEncoderOutput with Swin->Swinv2 class Swinv2EncoderOutput(Model...

[View in documentation](modeling_swinv2.py_docs.md)

### `SwinForImageClassification`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinForImageClassification with SWIN->SWINV2,Swin->Swinv2,swin->swinv2 class...

[View in documentation](modeling_swinv2.py_docs.md)

### `SwinForMaskedImageModeling`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinForMaskedImageModeling with swin->swinv2, base-simmim-window6-192->tiny-...

[View in documentation](modeling_swinv2.py_docs.md)

### `SwinImageClassifierOutput`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinImageClassifierOutput with Swin->Swinv2 class Swinv2ImageClassifierOutp...

[View in documentation](modeling_swinv2.py_docs.md)

### `SwinIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinIntermediate with Swin->Swinv2 class Swinv2Intermediate(nn.Mod...

[View in documentation](modeling_swinv2.py_docs.md)

### `SwinMaskedImageModelingOutput`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinMaskedImageModelingOutput with Swin->Swinv2 class Swinv2MaskedImageModeling...

[View in documentation](modeling_swinv2.py_docs.md)

### `SwinModel`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinModel with SWIN->SWINV2,Swin->Swinv2 class Swinv2Model(...

[View in documentation](modeling_swinv2.py_docs.md)

### `SwinModelOutput`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinModelOutput with Swin->Swinv2 class Swinv2ModelOutput(ModelOu...

[View in documentation](modeling_swinv2.py_docs.md)

### `SwinOutput`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinOutput with Swin->Swinv2 class Swinv2Output(nn.Module): ...

[View in documentation](modeling_swinv2.py_docs.md)

### `SwinPatchEmbeddings`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinPatchEmbeddings with Swin->Swinv2 class Swinv2PatchEmbeddings(nn....

[View in documentation](modeling_swinv2.py_docs.md)

### `SwinSelfOutput`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinSelfOutput with Swin->Swinv2 class Swinv2SelfOutput(nn.Modul...

[View in documentation](modeling_swinv2.py_docs.md)

### `Swinv2Attention`

Occurrences: 2

Context: ...den_states)          return hidden_states   class Swinv2Attention(nn.Module):     def __init__(self, config, dim, n...

[View in documentation](modeling_swinv2.py_docs.md)

### `Swinv2Backbone`

Occurrences: 2

Context: ...meworks like DETR and MaskFormer.     """ ) class Swinv2Backbone(Swinv2PreTrainedModel, BackboneMixin):     def __...

[View in documentation](modeling_swinv2.py_docs.md)

### `Swinv2Config`

Occurrences: 2

Context: ...t BackboneMixin from .configuration_swinv2 import Swinv2Config   logger = logging.get_logger(__name__)   # drop_...

[View in documentation](modeling_swinv2.py_docs.md)

### `Swinv2DropPath`

Occurrences: 3

Context: ...th, Swinv2PatchEmbeddings, Swinv2PatchMerging and Swinv2DropPath are from https://github.com/rwightman/pytorch-ima...

[View in documentation](modeling_swinv2.py_docs.md)

### `Swinv2Embeddings`

Occurrences: 4

Context: ...eling_swin.SwinEmbeddings with Swin->Swinv2 class Swinv2Embeddings(nn.Module):     """     Construct the patch and p...

[View in documentation](modeling_swinv2.py_docs.md)

### `Swinv2Encoder`

Occurrences: 3

Context: ..._outputs[1:]         return stage_outputs   class Swinv2Encoder(nn.Module):     def __init__(self, config, grid_s...

[View in documentation](modeling_swinv2.py_docs.md)

### `Swinv2EncoderOutput`

Occurrences: 3

Context: ...ng_swin.SwinEncoderOutput with Swin->Swinv2 class Swinv2EncoderOutput(ModelOutput):     r"""     reshaped_hidden_states...

[View in documentation](modeling_swinv2.py_docs.md)

### `Swinv2ForImageClassification`

Occurrences: 2

Context: ...with SWIN->SWINV2,Swin->Swinv2,swin->swinv2 class Swinv2ForImageClassification(Swinv2PreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_swinv2.py_docs.md)

### `Swinv2ForMaskedImageModeling`

Occurrences: 4

Context: ...dow8-256,SWIN->SWINV2,Swin->Swinv2,192->256 class Swinv2ForMaskedImageModeling(Swinv2PreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_swinv2.py_docs.md)

### `Swinv2ImageClassifierOutput`

Occurrences: 3

Context: ...SwinImageClassifierOutput with Swin->Swinv2 class Swinv2ImageClassifierOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_swinv2.py_docs.md)

### `Swinv2Intermediate`

Occurrences: 2

Context: ...ing_swin.SwinIntermediate with Swin->Swinv2 class Swinv2Intermediate(nn.Module):     def __init__(self, config, dim): ...

[View in documentation](modeling_swinv2.py_docs.md)

### `Swinv2Layer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class Swinv2Layer(nn.Module):     def __init__(         self, confi...

[View in documentation](modeling_swinv2.py_docs.md)

### `Swinv2MaskedImageModelingOutput`

Occurrences: 3

Context: ...MaskedImageModelingOutput with Swin->Swinv2 class Swinv2MaskedImageModelingOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_swinv2.py_docs.md)

### `Swinv2Model`

Occurrences: 5

Context: ... attention mask is (precomputed for all layers in Swinv2Model forward() function)             mask_shape = atte...

[View in documentation](modeling_swinv2.py_docs.md)

### `Swinv2ModelOutput`

Occurrences: 3

Context: ...ling_swin.SwinModelOutput with Swin->Swinv2 class Swinv2ModelOutput(ModelOutput):     r"""     pooler_output (`torch....

[View in documentation](modeling_swinv2.py_docs.md)

### `Swinv2Output`

Occurrences: 2

Context: ....modeling_swin.SwinOutput with Swin->Swinv2 class Swinv2Output(nn.Module):     def __init__(self, config, dim): ...

[View in documentation](modeling_swinv2.py_docs.md)

### `Swinv2PatchEmbeddings`

Occurrences: 3

Context: ...ger = logging.get_logger(__name__)   # drop_path, Swinv2PatchEmbeddings, Swinv2PatchMerging and Swinv2DropPath are from h...

[View in documentation](modeling_swinv2.py_docs.md)

### `Swinv2PatchMerging`

Occurrences: 3

Context: ...r(__name__)   # drop_path, Swinv2PatchEmbeddings, Swinv2PatchMerging and Swinv2DropPath are from https://github.com/rw...

[View in documentation](modeling_swinv2.py_docs.md)

### `Swinv2PreTrainedModel`

Occurrences: 6

Context: ..._hidden_states,         )   @auto_docstring class Swinv2PreTrainedModel(PreTrainedModel):     config: Swinv2Config     ba...

[View in documentation](modeling_swinv2.py_docs.md)

### `Swinv2SelfAttention`

Occurrences: 3

Context: ...ut_feature)          return input_feature   class Swinv2SelfAttention(nn.Module):     def __init__(self, config, dim, n...

[View in documentation](modeling_swinv2.py_docs.md)

### `Swinv2SelfOutput`

Occurrences: 2

Context: ...eling_swin.SwinSelfOutput with Swin->Swinv2 class Swinv2SelfOutput(nn.Module):     def __init__(self, config, dim): ...

[View in documentation](modeling_swinv2.py_docs.md)

### `Swinv2Stage`

Occurrences: 3

Context: ...yer_output,)         return layer_outputs   class Swinv2Stage(GradientCheckpointingLayer):     def __init__(   ...

[View in documentation](modeling_swinv2.py_docs.md)

### `Tensor`

Occurrences: 29

Context: ...t Optional, Union  import torch from torch import Tensor, nn  from ... import initialization as init from ...

[View in documentation](modeling_swinv2.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...       if dim % num_heads != 0:             raise ValueError(                 f"The hidden size ({dim}) is not...

[View in documentation](modeling_swinv2.py_docs.md)

### `__init__`

Occurrences: 32

Context: ...ied in main path of residual blocks)."""      def __init__(self, drop_prob: Optional[float] = None) -> None:...

[View in documentation](modeling_swinv2.py_docs.md)

### `_compute_window_shift`

Occurrences: 2

Context: ...resolution         window_size, shift_size = self._compute_window_shift(             (config.window_size, config.window_s...

[View in documentation](modeling_swinv2.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...s = ["Swinv2Stage"]      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_swinv2.py_docs.md)

### `add_pooling_layer`

Occurrences: 5

Context: ...h_size, hidden_size)`, *optional*, returned when `add_pooling_layer=True` is passed):         Average pooling of the ...

[View in documentation](modeling_swinv2.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modeling_swinv2.py_docs.md)

### `all_head_size`

Occurrences: 8

Context: ...ion_head_size = int(dim / num_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_swinv2.py_docs.md)

### `all_hidden_states`

Occurrences: 6

Context: ...  ) -> Union[tuple, Swinv2EncoderOutput]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_swinv2.py_docs.md)

### `all_reshaped_hidden_states`

Occurrences: 6

Context: ...es = () if output_hidden_states else None         all_reshaped_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_swinv2.py_docs.md)

### `all_self_attentions`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          if o...

[View in documentation](modeling_swinv2.py_docs.md)

### `attention_head_size`

Occurrences: 5

Context: ...self.num_attention_heads = num_heads         self.attention_head_size = int(dim / num_heads)         self.all_head_size...

[View in documentation](modeling_swinv2.py_docs.md)

### `attention_mask`

Occurrences: 7

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.FloatTensor] = None,         outp...

[View in documentation](modeling_swinv2.py_docs.md)

### `attention_output`

Occurrences: 4

Context: ...tates, attention_mask, output_attentions)         attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_swinv2.py_docs.md)

### `attention_outputs`

Occurrences: 3

Context: ...tn_mask.to(hidden_states_windows.device)          attention_outputs = self.attention(hidden_states_windows, attn_mask...

[View in documentation](modeling_swinv2.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_swinv2.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 2

Context: ...kv_bias)         self.dropout = nn.Dropout(config.attention_probs_dropout_prob)      def forward(         self,         hidden_s...

[View in documentation](modeling_swinv2.py_docs.md)

### `attention_scores`

Occurrences: 12

Context: ... 2)         )          # cosine attention         attention_scores = nn.functional.normalize(query_layer, dim=-1) @ ...

[View in documentation](modeling_swinv2.py_docs.md)

### `attention_windows`

Occurrences: 9

Context: ... attention_output = attention_outputs[0]          attention_windows = attention_output.view(-1, self.window_size, sel...

[View in documentation](modeling_swinv2.py_docs.md)

### `attn_mask`

Occurrences: 12

Context: ... self.window_size * self.window_size)             attn_mask = mask_windows.unsqueeze(1) - mask_windows.unsque...

[View in documentation](modeling_swinv2.py_docs.md)

### `auto_docstring`

Occurrences: 14

Context: ...import meshgrid from ...utils import ModelOutput, auto_docstring, logging, torch_int from ...utils.backbone_utils ...

[View in documentation](modeling_swinv2.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ... auto_docstring, logging, torch_int from ...utils.backbone_utils import BackboneMixin from .configuration_swinv2 i...

[View in documentation](modeling_swinv2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...el(PreTrainedModel):     config: Swinv2Config     base_model_prefix = "swinv2"     main_input_name = "pixel_values"  ...

[View in documentation](modeling_swinv2.py_docs.md)

### `batch_size`

Occurrences: 43

Context: ... for the output of each stage) of         shape `(batch_size, hidden_size, height, width)`.          Hidden-st...

[View in documentation](modeling_swinv2.py_docs.md)

### `bool_masked_pos`

Occurrences: 19

Context: ...nsor` of shape `(1,)`, *optional*, returned when `bool_masked_pos` is provided):         Masked image modeling (MLM...

[View in documentation](modeling_swinv2.py_docs.md)

### `class_pos_embed`

Occurrences: 2

Context: ...         return self.position_embeddings          class_pos_embed = self.position_embeddings[:, :1]         patch_p...

[View in documentation](modeling_swinv2.py_docs.md)

### `collections.abc`

Occurrences: 6

Context: .... """PyTorch Swinv2 Transformer model."""  import collections.abc import math import warnings from dataclasses impo...

[View in documentation](modeling_swinv2.py_docs.md)

### `context_layer`

Occurrences: 8

Context: ...obs)          # Mask heads if we want to          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_swinv2.py_docs.md)

### `continuous_position_bias_mlp`

Occurrences: 3

Context: ...te continuous relative position bias         self.continuous_position_bias_mlp = nn.Sequential(             nn.Linear(2, 512, bi...

[View in documentation](modeling_swinv2.py_docs.md)

### `coords_flatten`

Occurrences: 3

Context: ...rid([coords_h, coords_w], indexing="ij"))         coords_flatten = torch.flatten(coords, 1)         relative_coord...

[View in documentation](modeling_swinv2.py_docs.md)

### `coords_h`

Occurrences: 2

Context: ...on index for each token inside the window         coords_h = torch.arange(self.window_size[0])         coord...

[View in documentation](modeling_swinv2.py_docs.md)

### `coords_w`

Occurrences: 2

Context: ...rds_h = torch.arange(self.window_size[0])         coords_w = torch.arange(self.window_size[1])         coord...

[View in documentation](modeling_swinv2.py_docs.md)

### `custom_intro`

Occurrences: 7

Context: ...nsformer_v2.py.   @dataclass @auto_docstring(     custom_intro="""     Swinv2 encoder's outputs, with potential ...

[View in documentation](modeling_swinv2.py_docs.md)

### `dataclass`

Occurrences: 5

Context: ...port math import warnings from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_swinv2.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ... collections.abc import math import warnings from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_swinv2.py_docs.md)

### `drop_path`

Occurrences: 10

Context: ...onfig   logger = logging.get_logger(__name__)   # drop_path, Swinv2PatchEmbeddings, Swinv2PatchMerging and Sw...

[View in documentation](modeling_swinv2.py_docs.md)

### `drop_path_rate`

Occurrences: 5

Context: ...  self, config, dim, input_resolution, num_heads, drop_path_rate=0.0, shift_size=0, pretrained_window_size=0     )...

[View in documentation](modeling_swinv2.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...swin.drop_path def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_swinv2.py_docs.md)

### `embed_dim`

Occurrences: 9

Context: ...ask_token = nn.Parameter(torch.zeros(1, 1, config.embed_dim)) if use_mask_token else None          if config....

[View in documentation](modeling_swinv2.py_docs.md)

### `embedding_output`

Occurrences: 4

Context: ...rror("You have to specify pixel_values")          embedding_output, input_dimensions = self.embeddings(             ...

[View in documentation](modeling_swinv2.py_docs.md)

### `encoder_outputs`

Occurrences: 6

Context: ...oding=interpolate_pos_encoding         )          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_swinv2.py_docs.md)

### `encoder_stride`

Occurrences: 2

Context: ...    in_channels=num_features, out_channels=config.encoder_stride**2 * config.num_channels, kernel_size=1          ...

[View in documentation](modeling_swinv2.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_swinv2.py_docs.md)

### `feature_maps`

Occurrences: 8

Context: ...        >>> outputs = model(**inputs)         >>> feature_maps = outputs.feature_maps         >>> list(feature_m...

[View in documentation](modeling_swinv2.py_docs.md)

### `forward`

Occurrences: 18

Context: ...t__()         self.drop_prob = drop_prob      def forward(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modeling_swinv2.py_docs.md)

### `from`

Occurrences: 36

Context: ...mport collections.abc import math import warnings from dataclasses import dataclass from typing import O...

[View in documentation](modeling_swinv2.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("microsoft/swinv2-tiny-patch4-window8-256")      ...

[View in documentation](modeling_swinv2.py_docs.md)

### `get_attn_mask`

Occurrences: 2

Context: ...]         return window_size, shift_size      def get_attn_mask(self, height, width, dtype):         if self.shif...

[View in documentation](modeling_swinv2.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.patch_embed...

[View in documentation](modeling_swinv2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ion_swinv2 import Swinv2Config   logger = logging.get_logger(__name__)   # drop_path, Swinv2PatchEmbeddings, S...

[View in documentation](modeling_swinv2.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...self.layers = nn.ModuleList(layers)          self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_swinv2.py_docs.md)

### `grid_size`

Occurrences: 5

Context: ...s         self.patch_grid = self.patch_embeddings.grid_size         self.mask_token = nn.Parameter(torch.zero...

[View in documentation](modeling_swinv2.py_docs.md)

### `height_downsampled`

Occurrences: 2

Context: ...      if self.downsample is not None:             height_downsampled, width_downsampled = (height + 1) // 2, (width + ...

[View in documentation](modeling_swinv2.py_docs.md)

### `height_pad`

Occurrences: 3

Context: ...aybe_pad(hidden_states, height, width)         _, height_pad, width_pad, _ = hidden_states.shape         # cyc...

[View in documentation](modeling_swinv2.py_docs.md)

### `height_slice`

Occurrences: 2

Context: ...          )             count = 0             for height_slice in height_slices:                 for width_slice...

[View in documentation](modeling_swinv2.py_docs.md)

### `height_slices`

Occurrences: 2

Context: ...s((1, height, width, 1), dtype=dtype)             height_slices = (                 slice(0, -self.window_size), ...

[View in documentation](modeling_swinv2.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...ig.mlp_ratio * dim))         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_swinv2.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 2

Context: ...bed_dim)         self.dropout = nn.Dropout(config.hidden_dropout_prob)         self.patch_size = config.patch_size     ...

[View in documentation](modeling_swinv2.py_docs.md)

### `hidden_size`

Occurrences: 14

Context: ...put of each stage) of         shape `(batch_size, hidden_size, height, width)`.          Hidden-states of the m...

[View in documentation](modeling_swinv2.py_docs.md)

### `hidden_state`

Occurrences: 2

Context: ...-1]          feature_maps = ()         for stage, hidden_state in zip(self.stage_names, hidden_states):         ...

[View in documentation](modeling_swinv2.py_docs.md)

### `hidden_states`

Occurrences: 82

Context: ...den_state: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor, ...]] = None  ...

[View in documentation](modeling_swinv2.py_docs.md)

### `hidden_states_before_downsampling`

Occurrences: 7

Context: ...        hidden_states = layer_outputs[0]          hidden_states_before_downsampling = hidden_states         if self.downsample is not...

[View in documentation](modeling_swinv2.py_docs.md)

### `hidden_states_windows`

Occurrences: 5

Context: ...idden_states          # partition windows         hidden_states_windows = window_partition(shifted_hidden_states, self.wi...

[View in documentation](modeling_swinv2.py_docs.md)

### `https`

Occurrences: 5

Context: ...s, Swinv2PatchMerging and Swinv2DropPath are from https://github.com/rwightman/pytorch-image-models/blob/...

[View in documentation](modeling_swinv2.py_docs.md)

### `i_layer`

Occurrences: 10

Context: ..., device="cpu")]          layers = []         for i_layer in range(self.num_layers):             stage = Sw...

[View in documentation](modeling_swinv2.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...(requests.get(url, stream=True).raw)          >>> image_processor = AutoImageProcessor.from_pretrained("microsoft/s...

[View in documentation](modeling_swinv2.py_docs.md)

### `image_size`

Occurrences: 15

Context: ...self, config):         super().__init__()         image_size, patch_size = config.image_size, config.patch_siz...

[View in documentation](modeling_swinv2.py_docs.md)

### `img_mask`

Occurrences: 3

Context: ...ifted window multihead self attention             img_mask = torch.zeros((1, height, width, 1), dtype=dtype)...

[View in documentation](modeling_swinv2.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...equential(             nn.Conv2d(                 in_channels=num_features, out_channels=config.encoder_stride*...

[View in documentation](modeling_swinv2.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...rch from torch import Tensor, nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_swinv2.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_swinv2.py_docs.md)

### `input_dimensions`

Occurrences: 17

Context: ...   def forward(self, input_feature: torch.Tensor, input_dimensions: tuple[int, int]) -> torch.Tensor:         height...

[View in documentation](modeling_swinv2.py_docs.md)

### `input_feature`

Occurrences: 27

Context: ...deling_swin.window_partition def window_partition(input_feature, window_size):     """     Partitions the given i...

[View in documentation](modeling_swinv2.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ..."swinv2"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_swinv2.py_docs.md)

### `input_resolution`

Occurrences: 14

Context: ...  """     Patch Merging Layer.      Args:         input_resolution (`tuple[int]`):             Resolution of input f...

[View in documentation](modeling_swinv2.py_docs.md)

### `input_tensor`

Occurrences: 1

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_swinv2.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_swinv2.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 15

Context: ...ransformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding     def interpolate_pos_encoding(self, embeddings...

[View in documentation](modeling_swinv2.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_swinv2.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_swinv2.py_docs.md)

### `kernel_size`

Occurrences: 2

Context: ...projection = nn.Conv2d(num_channels, hidden_size, kernel_size=patch_size, stride=patch_size)      def maybe_pad...

[View in documentation](modeling_swinv2.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...e)             .transpose(1, 2)         )         key_layer = (             self.key(hidden_states)          ...

[View in documentation](modeling_swinv2.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...     include the spatial dimensions.     """      last_hidden_state: Optional[torch.FloatTensor] = None     hidden_st...

[View in documentation](modeling_swinv2.py_docs.md)

### `layer_module`

Occurrences: 4

Context: ...  height, width = input_dimensions         for i, layer_module in enumerate(self.blocks):             layer_outp...

[View in documentation](modeling_swinv2.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...f.layernorm_before = nn.LayerNorm(dim, eps=config.layer_norm_eps)         self.drop_path = Swinv2DropPath(drop_pat...

[View in documentation](modeling_swinv2.py_docs.md)

### `layer_output`

Occurrences: 7

Context: ...shortcut + self.drop_path(hidden_states)          layer_output = self.intermediate(hidden_states)         layer_...

[View in documentation](modeling_swinv2.py_docs.md)

### `layer_outputs`

Occurrences: 10

Context: ...path(self.layernorm_after(layer_output))          layer_outputs = (layer_output, attention_outputs[1]) if output_...

[View in documentation](modeling_swinv2.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...f.output = Swinv2Output(config, dim)         self.layernorm_after = nn.LayerNorm(dim, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_swinv2.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ..., pretrained_window_size),         )         self.layernorm_before = nn.LayerNorm(dim, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_swinv2.py_docs.md)

### `logit_scale`

Occurrences: 5

Context: ...window_size = pretrained_window_size         self.logit_scale = nn.Parameter(torch.log(10 * torch.ones((num_hea...

[View in documentation](modeling_swinv2.py_docs.md)

### `logits`

Occurrences: 9

Context: ....FloatTensor, ...]] = None      @property     def logits(self):         warnings.warn(             "logits...

[View in documentation](modeling_swinv2.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modeling_swinv2.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...Swinv2Config     base_model_prefix = "swinv2"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_swinv2.py_docs.md)

### `mask_shape`

Occurrences: 3

Context: ...rs in Swinv2Model forward() function)             mask_shape = attention_mask.shape[0]             attention_s...

[View in documentation](modeling_swinv2.py_docs.md)

### `mask_token`

Occurrences: 4

Context: ...id = self.patch_embeddings.grid_size         self.mask_token = nn.Parameter(torch.zeros(1, 1, config.embed_dim...

[View in documentation](modeling_swinv2.py_docs.md)

### `mask_tokens`

Occurrences: 4

Context: ...      if bool_masked_pos is not None:             mask_tokens = self.mask_token.expand(batch_size, seq_len, -1)...

[View in documentation](modeling_swinv2.py_docs.md)

### `mask_windows`

Occurrences: 5

Context: ...count                     count += 1              mask_windows = window_partition(img_mask, self.window_size)   ...

[View in documentation](modeling_swinv2.py_docs.md)

### `masked_fill`

Occurrences: 2

Context: ...ws.unsqueeze(2)             attn_mask = attn_mask.masked_fill(attn_mask != 0, -100.0).masked_fill(attn_mask == ...

[View in documentation](modeling_swinv2.py_docs.md)

### `masked_im_loss`

Occurrences: 5

Context: ...l_values = self.decoder(sequence_output)          masked_im_loss = None         if bool_masked_pos is not None:   ...

[View in documentation](modeling_swinv2.py_docs.md)

### `math`

Occurrences: 5

Context: ...nsformer model."""  import collections.abc import math import warnings from dataclasses import dataclass...

[View in documentation](modeling_swinv2.py_docs.md)

### `maybe_pad`

Occurrences: 6

Context: ...rnel_size=patch_size, stride=patch_size)      def maybe_pad(self, pixel_values, height, width):         if wi...

[View in documentation](modeling_swinv2.py_docs.md)

### `meshgrid`

Occurrences: 3

Context: ...port PreTrainedModel from ...pytorch_utils import meshgrid from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_swinv2.py_docs.md)

### `mlp_ratio`

Occurrences: 2

Context: ...()         self.dense = nn.Linear(dim, int(config.mlp_ratio * dim))         if isinstance(config.hidden_act, ...

[View in documentation](modeling_swinv2.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_swinv2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BackboneOutput from ...modeling_utils impo...

[View in documentation](modeling_swinv2.py_docs.md)

### `modeling_swin`

Occurrences: 16

Context: ...     """ ) # Copied from transformers.models.swin.modeling_swin.SwinEncoderOutput with Swin->Swinv2 class Swinv2E...

[View in documentation](modeling_swinv2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ......modeling_outputs import BackboneOutput from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_swinv2.py_docs.md)

### `modeling_vit`

Occurrences: 1

Context: ...config      # Copied from transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding     def in...

[View in documentation](modeling_swinv2.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_swinv2.py_docs.md)

### `new_height`

Occurrences: 2

Context: ... 1:]          dim = embeddings.shape[-1]          new_height = height // self.patch_size         new_width = w...

[View in documentation](modeling_swinv2.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...   new_height = height // self.patch_size         new_width = width // self.patch_size          sqrt_num_posi...

[View in documentation](modeling_swinv2.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...  _no_split_modules = ["Swinv2Stage"]      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_swinv2.py_docs.md)

### `norm_layer`

Occurrences: 4

Context: ...`):             Number of input channels.         norm_layer (`nn.Module`, *optional*, defaults to `nn.LayerNo...

[View in documentation](modeling_swinv2.py_docs.md)

### `num_attention_heads`

Occurrences: 10

Context: ... heads ({num_heads})"             )          self.num_attention_heads = num_heads         self.attention_head_size = in...

[View in documentation](modeling_swinv2.py_docs.md)

### `num_channels`

Occurrences: 29

Context: ...ction (`torch.FloatTensor` of shape `(batch_size, num_channels, height, width)`):         Reconstructed pixel va...

[View in documentation](modeling_swinv2.py_docs.md)

### `num_features`

Occurrences: 6

Context: ...self.num_layers = len(config.depths)         self.num_features = int(config.embed_dim * 2 ** (self.num_layers - ...

[View in documentation](modeling_swinv2.py_docs.md)

### `num_heads`

Occurrences: 18

Context: ...n(nn.Module):     def __init__(self, config, dim, num_heads, window_size, pretrained_window_size=[0, 0]):    ...

[View in documentation](modeling_swinv2.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...:         Classification (or regression if config.num_labels==1) loss.     logits (`torch.FloatTensor` of shap...

[View in documentation](modeling_swinv2.py_docs.md)

### `num_layers`

Occurrences: 6

Context: ..., 0, 0)):         super().__init__()         self.num_layers = len(config.depths)         self.config = config...

[View in documentation](modeling_swinv2.py_docs.md)

### `num_patches`

Occurrences: 13

Context: ...mbeddings = Swinv2PatchEmbeddings(config)         num_patches = self.patch_embeddings.num_patches         self....

[View in documentation](modeling_swinv2.py_docs.md)

### `num_positions`

Occurrences: 3

Context: ...    num_patches = embeddings.shape[1] - 1         num_positions = self.position_embeddings.shape[1] - 1          ...

[View in documentation](modeling_swinv2.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...Conv2d(                 in_channels=num_features, out_channels=config.encoder_stride**2 * config.num_channels, k...

[View in documentation](modeling_swinv2.py_docs.md)

### `out_features`

Occurrences: 2

Context: ....     "microsoft/swinv2-tiny-patch4-window8-256", out_features=["stage1", "stage2", "stage3", "stage4"]         ...

[View in documentation](modeling_swinv2.py_docs.md)

### `output_attentions`

Occurrences: 36

Context: ...mask: Optional[torch.FloatTensor] = None,         output_attentions: Optional[bool] = False,     ) -> tuple[torch.Ten...

[View in documentation](modeling_swinv2.py_docs.md)

### `output_dimensions`

Occurrences: 12

Context: ...t, width = pixel_values.shape         embeddings, output_dimensions = self.patch_embeddings(pixel_values)         emb...

[View in documentation](modeling_swinv2.py_docs.md)

### `output_hidden_states`

Occurrences: 35

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modeling_swinv2.py_docs.md)

### `output_hidden_states_before_downsampling`

Occurrences: 4

Context: ...ut_hidden_states: Optional[bool] = False,         output_hidden_states_before_downsampling: Optional[bool] = False,         return_dict: Opt...

[View in documentation](modeling_swinv2.py_docs.md)

### `pad_bottom`

Occurrences: 2

Context: ...th % self.window_size) % self.window_size         pad_bottom = (self.window_size - height % self.window_size) ...

[View in documentation](modeling_swinv2.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ..._pad(self, hidden_states, height, width):         pad_right = (self.window_size - width % self.window_size) %...

[View in documentation](modeling_swinv2.py_docs.md)

### `pad_values`

Occurrences: 12

Context: ...  if width % self.patch_size[1] != 0:             pad_values = (0, self.patch_size[1] - width % self.patch_siz...

[View in documentation](modeling_swinv2.py_docs.md)

### `patch_embeddings`

Occurrences: 6

Context: ...=False):         super().__init__()          self.patch_embeddings = Swinv2PatchEmbeddings(config)         num_patch...

[View in documentation](modeling_swinv2.py_docs.md)

### `patch_grid`

Occurrences: 3

Context: ... = self.patch_embeddings.num_patches         self.patch_grid = self.patch_embeddings.grid_size         self.ma...

[View in documentation](modeling_swinv2.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...s_embed = self.position_embeddings[:, :1]         patch_pos_embed = self.position_embeddings[:, 1:]          dim = ...

[View in documentation](modeling_swinv2.py_docs.md)

### `patch_size`

Occurrences: 30

Context: ....Dropout(config.hidden_dropout_prob)         self.patch_size = config.patch_size         self.config = config ...

[View in documentation](modeling_swinv2.py_docs.md)

### `pixel_values`

Occurrences: 30

Context: ...), dim=1)      def forward(         self,         pixel_values: Optional[torch.FloatTensor],         bool_masked...

[View in documentation](modeling_swinv2.py_docs.md)

### `pooled_output`

Occurrences: 8

Context: ...output = self.layernorm(sequence_output)          pooled_output = None         if self.pooler is not None:       ...

[View in documentation](modeling_swinv2.py_docs.md)

### `pooler_output`

Occurrences: 3

Context: ...lass Swinv2ModelOutput(ModelOutput):     r"""     pooler_output (`torch.FloatTensor` of shape `(batch_size, hidde...

[View in documentation](modeling_swinv2.py_docs.md)

### `position_embeddings`

Occurrences: 10

Context: ... config.use_absolute_embeddings:             self.position_embeddings = nn.Parameter(torch.zeros(1, num_patches + 1, co...

[View in documentation](modeling_swinv2.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_swinv2.py_docs.md)

### `pretrained_window_size`

Occurrences: 22

Context: ...init__(self, config, dim, num_heads, window_size, pretrained_window_size=[0, 0]):         super().__init__()         if di...

[View in documentation](modeling_swinv2.py_docs.md)

### `pretrained_window_sizes`

Occurrences: 5

Context: ...odule):     def __init__(self, config, grid_size, pretrained_window_sizes=(0, 0, 0, 0)):         super().__init__()        ...

[View in documentation](modeling_swinv2.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import meshgrid from ...utils import ModelOutput,...

[View in documentation](modeling_swinv2.py_docs.md)

### `qkv_bias`

Occurrences: 2

Context: ...lf.all_head_size, self.all_head_size, bias=config.qkv_bias)         self.key = nn.Linear(self.all_head_size,...

[View in documentation](modeling_swinv2.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ..., dim, num_channels = hidden_states.shape         query_layer = (             self.query(hidden_states)        ...

[View in documentation](modeling_swinv2.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_swinv2.py_docs.md)

### `reconstructed_pixel_values`

Occurrences: 6

Context: ...ool_masked_pos=bool_masked_pos)         >>> loss, reconstructed_pixel_values = outputs.loss, outputs.reconstruction         >>...

[View in documentation](modeling_swinv2.py_docs.md)

### `reconstruction_loss`

Occurrences: 2

Context: ...          .contiguous()             )             reconstruction_loss = nn.functional.l1_loss(pixel_values, reconstruct...

[View in documentation](modeling_swinv2.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...sition_bias_mlp.parameters()).dtype)         self.register_buffer("relative_coords_table", relative_coords_table, p...

[View in documentation](modeling_swinv2.py_docs.md)

### `relative_coords`

Occurrences: 7

Context: ...coords_flatten = torch.flatten(coords, 1)         relative_coords = coords_flatten[:, :, None] - coords_flatten[:, ...

[View in documentation](modeling_swinv2.py_docs.md)

### `relative_coords_h`

Occurrences: 2

Context: ...   )          # get relative_coords_table         relative_coords_h = torch.arange(-(self.window_size[0] - 1), self.w...

[View in documentation](modeling_swinv2.py_docs.md)

### `relative_coords_table`

Occurrences: 15

Context: ..., num_heads, bias=False)         )          # get relative_coords_table         relative_coords_h = torch.arange(-(self.w...

[View in documentation](modeling_swinv2.py_docs.md)

### `relative_coords_w`

Occurrences: 2

Context: ...indow_size[0], dtype=torch.int64).float()         relative_coords_w = torch.arange(-(self.window_size[1] - 1), self.w...

[View in documentation](modeling_swinv2.py_docs.md)

### `relative_position_bias`

Occurrences: 6

Context: ..._height*window_width,num_attention_heads]         relative_position_bias = relative_position_bias_table[self.relative_posi...

[View in documentation](modeling_swinv2.py_docs.md)

### `relative_position_bias_table`

Occurrences: 2

Context: ...n_scores = attention_scores * logit_scale         relative_position_bias_table = self.continuous_position_bias_mlp(self.relative...

[View in documentation](modeling_swinv2.py_docs.md)

### `relative_position_index`

Occurrences: 4

Context: ...s[:, :, 0] *= 2 * self.window_size[1] - 1         relative_position_index = relative_coords.sum(-1)         self.register_b...

[View in documentation](modeling_swinv2.py_docs.md)

### `repeat_interleave`

Occurrences: 2

Context: ...         mask = (                 bool_masked_pos.repeat_interleave(self.config.patch_size, 1)                 .repea...

[View in documentation](modeling_swinv2.py_docs.md)

### `requests`

Occurrences: 4

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_swinv2.py_docs.md)

### `reshaped_hidden_state`

Occurrences: 12

Context: ...     # rearrange b (h w) c -> b c h w             reshaped_hidden_state = hidden_states.view(batch_size, *input_dimension...

[View in documentation](modeling_swinv2.py_docs.md)

### `reshaped_hidden_states`

Occurrences: 16

Context: ...ss Swinv2EncoderOutput(ModelOutput):     r"""     reshaped_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_swinv2.py_docs.md)

### `return_dict`

Occurrences: 31

Context: ...ore_downsampling: Optional[bool] = False,         return_dict: Optional[bool] = True,     ) -> Union[tuple, Swi...

[View in documentation](modeling_swinv2.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ... >>> pixel_values = image_processor(images=image, return_tensors="pt").pixel_values         >>> # create random bo...

[View in documentation](modeling_swinv2.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...l] = False,     ) -> tuple[torch.Tensor]:         self_outputs = self.self(hidden_states, attention_mask, output...

[View in documentation](modeling_swinv2.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...dings = self.norm(embeddings)         batch_size, seq_len, _ = embeddings.size()          if bool_masked_po...

[View in documentation](modeling_swinv2.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...states` (patch embeddings) of shape `(batch_size, seq_length, hidden_size)` to be consumed by a     Transforme...

[View in documentation](modeling_swinv2.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...transpose(1, 2)         batch_size, num_channels, sequence_length = sequence_output.shape         height = width = ...

[View in documentation](modeling_swinv2.py_docs.md)

### `sequence_output`

Occurrences: 13

Context: ...      return_dict=return_dict,         )          sequence_output = encoder_outputs[0]         sequence_output = se...

[View in documentation](modeling_swinv2.py_docs.md)

### `shift_size`

Occurrences: 20

Context: ... input_resolution, num_heads, drop_path_rate=0.0, shift_size=0, pretrained_window_size=0     ):         super(...

[View in documentation](modeling_swinv2.py_docs.md)

### `shifted_hidden_states`

Occurrences: 3

Context: ...shift         if self.shift_size > 0:             shifted_hidden_states = torch.roll(hidden_states, shifts=(-self.shift_s...

[View in documentation](modeling_swinv2.py_docs.md)

### `shifted_windows`

Occurrences: 3

Context: ....window_size, self.window_size, channels)         shifted_windows = window_reverse(attention_windows, self.window_s...

[View in documentation](modeling_swinv2.py_docs.md)

### `should_pad`

Occurrences: 2

Context: ..._pad(self, input_feature, height, width):         should_pad = (height % 2 == 1) or (width % 2 == 1)         i...

[View in documentation](modeling_swinv2.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...    new_width = width // self.patch_size          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_swinv2.py_docs.md)

### `stage_names`

Occurrences: 1

Context: ... = ()         for stage, hidden_state in zip(self.stage_names, hidden_states):             if stage in self.out...

[View in documentation](modeling_swinv2.py_docs.md)

### `stage_outputs`

Occurrences: 3

Context: ...ensions = (height, width, height, width)          stage_outputs = (hidden_states, hidden_states_before_downsampli...

[View in documentation](modeling_swinv2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True     _no_split_modules = ["Swinv2Stage"]   ...

[View in documentation](modeling_swinv2.py_docs.md)

### `target_shift_size`

Occurrences: 2

Context: ...f _compute_window_shift(self, target_window_size, target_shift_size) -> tuple[tuple[int, int], tuple[int, int]]:     ...

[View in documentation](modeling_swinv2.py_docs.md)

### `target_window_size`

Occurrences: 2

Context: ...er_norm_eps)      def _compute_window_shift(self, target_window_size, target_shift_size) -> tuple[tuple[int, int], tup...

[View in documentation](modeling_swinv2.py_docs.md)

### `torch`

Occurrences: 108

Context: ...aclass from typing import Optional, Union  import torch from torch import Tensor, nn  from ... import ini...

[View in documentation](modeling_swinv2.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ...tils import ModelOutput, auto_docstring, logging, torch_int from ...utils.backbone_utils import BackboneMixin...

[View in documentation](modeling_swinv2.py_docs.md)

### `transformers`

Occurrences: 20

Context: ...en states and attentions.     """ ) # Copied from transformers.models.swin.modeling_swin.SwinEncoderOutput with ...

[View in documentation](modeling_swinv2.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinDropPath`

Occurrences: 1

Context: ...* random_tensor     return output   # Copied from transformers.models.swin.modeling_swin.SwinDropPath with Swin->Swinv2 class Swinv2DropPath(nn.Module)...

[View in documentation](modeling_swinv2.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinEmbeddings`

Occurrences: 1

Context: ...     return f"p={self.drop_prob}"   # Copied from transformers.models.swin.modeling_swin.SwinEmbeddings with Swin->Swinv2 class Swinv2Embeddings(nn.Modul...

[View in documentation](modeling_swinv2.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinEncoderOutput`

Occurrences: 1

Context: ...en states and attentions.     """ ) # Copied from transformers.models.swin.modeling_swin.SwinEncoderOutput with Swin->Swinv2 class Swinv2EncoderOutput(Model...

[View in documentation](modeling_swinv2.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinForImageClassification`

Occurrences: 1

Context: ...r resolution.      </Tip>     """ ) # Copied from transformers.models.swin.modeling_swin.SwinForImageClassification with SWIN->SWINV2,Swin->Swinv2,swin->swinv2 class...

[View in documentation](modeling_swinv2.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinForMaskedImageModeling`

Occurrences: 1

Context: ...raining).          </Tip>     """ ) # Copied from transformers.models.swin.modeling_swin.SwinForMaskedImageModeling with swin->swinv2, base-simmim-window6-192->tiny-...

[View in documentation](modeling_swinv2.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinImageClassifierOutput`

Occurrences: 1

Context: ...for image classification.     """ ) # Copied from transformers.models.swin.modeling_swin.SwinImageClassifierOutput with Swin->Swinv2 class Swinv2ImageClassifierOutp...

[View in documentation](modeling_swinv2.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinIntermediate`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.swin.modeling_swin.SwinIntermediate with Swin->Swinv2 class Swinv2Intermediate(nn.Mod...

[View in documentation](modeling_swinv2.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinMaskedImageModelingOutput`

Occurrences: 1

Context: ...sked image model outputs.     """ ) # Copied from transformers.models.swin.modeling_swin.SwinMaskedImageModelingOutput with Swin->Swinv2 class Swinv2MaskedImageModeling...

[View in documentation](modeling_swinv2.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinModel`

Occurrences: 1

Context: ...le, math.log(10))   @auto_docstring # Copied from transformers.models.swin.modeling_swin.SwinModel with SWIN->SWINV2,Swin->Swinv2 class Swinv2Model(...

[View in documentation](modeling_swinv2.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinModelOutput`

Occurrences: 1

Context: ...f the last hidden states.     """ ) # Copied from transformers.models.swin.modeling_swin.SwinModelOutput with Swin->Swinv2 class Swinv2ModelOutput(ModelOu...

[View in documentation](modeling_swinv2.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.swin.modeling_swin.SwinOutput with Swin->Swinv2 class Swinv2Output(nn.Module): ...

[View in documentation](modeling_swinv2.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinPatchEmbeddings`

Occurrences: 1

Context: ...urn embeddings, output_dimensions   # Copied from transformers.models.swin.modeling_swin.SwinPatchEmbeddings with Swin->Swinv2 class Swinv2PatchEmbeddings(nn....

[View in documentation](modeling_swinv2.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinSelfOutput`

Occurrences: 1

Context: ...t_layer,)          return outputs   # Copied from transformers.models.swin.modeling_swin.SwinSelfOutput with Swin->Swinv2 class Swinv2SelfOutput(nn.Modul...

[View in documentation](modeling_swinv2.py_docs.md)

### `transformers.models.swin.modeling_swin.drop_path`

Occurrences: 1

Context: ... num_channels)     return windows   # Copied from transformers.models.swin.modeling_swin.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_swinv2.py_docs.md)

### `transformers.models.swin.modeling_swin.window_partition`

Occurrences: 1

Context: ...e[torch.FloatTensor, ...]] = None   # Copied from transformers.models.swin.modeling_swin.window_partition def window_partition(input_feature, window_size):...

[View in documentation](modeling_swinv2.py_docs.md)

### `transformers.models.swin.modeling_swin.window_reverse`

Occurrences: 1

Context: ... num_channels)     return windows   # Copied from transformers.models.swin.modeling_swin.window_reverse def window_reverse(windows, window_size, height, ...

[View in documentation](modeling_swinv2.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding`

Occurrences: 1

Context: ...e         self.config = config      # Copied from transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding     def interpolate_pos_encoding(self, embeddings...

[View in documentation](modeling_swinv2.py_docs.md)

### `turns`

Occurrences: 1

Context: ...atchEmbeddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channel...

[View in documentation](modeling_swinv2.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...             mask = bool_masked_pos.unsqueeze(-1).type_as(mask_tokens)             embeddings = embeddings ...

[View in documentation](modeling_swinv2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t warnings from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_swinv2.py_docs.md)

### `use_absolute_embeddings`

Occurrences: 1

Context: ...)) if use_mask_token else None          if config.use_absolute_embeddings:             self.position_embeddings = nn.Parame...

[View in documentation](modeling_swinv2.py_docs.md)

### `use_mask_token`

Occurrences: 7

Context: ...sk token.     """      def __init__(self, config, use_mask_token=False):         super().__init__()          self....

[View in documentation](modeling_swinv2.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if pixel_values is None:             rai...

[View in documentation](modeling_swinv2.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...e)             .transpose(1, 2)         )         value_layer = (             self.value(hidden_states)        ...

[View in documentation](modeling_swinv2.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modeling_swinv2.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...el."""  import collections.abc import math import warnings from dataclasses import dataclass from typing imp...

[View in documentation](modeling_swinv2.py_docs.md)

### `was_padded`

Occurrences: 2

Context: ...     attention_windows = shifted_windows          was_padded = pad_values[3] > 0 or pad_values[5] > 0         ...

[View in documentation](modeling_swinv2.py_docs.md)

### `width_downsampled`

Occurrences: 2

Context: ...mple is not None:             height_downsampled, width_downsampled = (height + 1) // 2, (width + 1) // 2            ...

[View in documentation](modeling_swinv2.py_docs.md)

### `width_pad`

Occurrences: 3

Context: ...den_states, height, width)         _, height_pad, width_pad, _ = hidden_states.shape         # cyclic shift  ...

[View in documentation](modeling_swinv2.py_docs.md)

### `width_slice`

Occurrences: 2

Context: ...eight_slice in height_slices:                 for width_slice in width_slices:                     img_mask[:, ...

[View in documentation](modeling_swinv2.py_docs.md)

### `width_slices`

Occurrences: 2

Context: ...self.shift_size, None),             )             width_slices = (                 slice(0, -self.window_size), ...

[View in documentation](modeling_swinv2.py_docs.md)

### `window_height`

Occurrences: 5

Context: ...us()             .unsqueeze(0)         )  # [1, 2*window_height - 1, 2*window_width - 1, 2]         if pretrained...

[View in documentation](modeling_swinv2.py_docs.md)

### `window_partition`

Occurrences: 4

Context: ...opied from transformers.models.swin.modeling_swin.window_partition def window_partition(input_feature, window_size):...

[View in documentation](modeling_swinv2.py_docs.md)

### `window_reverse`

Occurrences: 3

Context: ...opied from transformers.models.swin.modeling_swin.window_reverse def window_reverse(windows, window_size, height, ...

[View in documentation](modeling_swinv2.py_docs.md)

### `window_size`

Occurrences: 67

Context: ...dow_partition def window_partition(input_feature, window_size):     """     Partitions the given input into win...

[View in documentation](modeling_swinv2.py_docs.md)

### `window_width`

Occurrences: 5

Context: ...queeze(0)         )  # [1, 2*window_height - 1, 2*window_width - 1, 2]         if pretrained_window_size[0] > 0:...

[View in documentation](modeling_swinv2.py_docs.md)

