# Keywords: modeling_vitdet.py

**File**: `src/transformers/models/vitdet/modeling_vitdet.py`
**Keywords extracted**: 167

---

## Keyword Index

### `ACT2FN`

Occurrences: 4

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_vitdet.py_docs.md)

### `BackboneMixin`

Occurrences: 2

Context: ...ring, logging from ...utils.backbone_utils import BackboneMixin from .configuration_vitdet import VitDetConfig   ...

[View in documentation](modeling_vitdet.py_docs.md)

### `BackboneOutput`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BackboneOutput, BaseModelOutput from ...modeling_utils import Pr...

[View in documentation](modeling_vitdet.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...r from ...modeling_outputs import BackboneOutput, BaseModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_vitdet.py_docs.md)

### `BeitDropPath`

Occurrences: 1

Context: ...opied from transformers.models.beit.modeling_beit.BeitDropPath class VitDetDropPath(nn.Module):     """Drop path...

[View in documentation](modeling_vitdet.py_docs.md)

### `ConvNeXt`

Occurrences: 1

Context: ..., width).     https://github.com/facebookresearch/ConvNeXt/blob/d1fa8f6fef0a165b27399986cc2bdacc92777e40/mod...

[View in documentation](modeling_vitdet.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_vitdet.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...  Window size.      Returns:         `tuple(torch.FloatTensor)` comprising various elements:         - windows:...

[View in documentation](modeling_vitdet.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BackboneOutput, B...

[View in documentation](modeling_vitdet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 Meta AI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_vitdet.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...  class VitDetLayerNorm(nn.Module):     """     A LayerNorm variant, popularized by Transformers, that perfor...

[View in documentation](modeling_vitdet.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...         )             )          self.layer = nn.ModuleList(layers)         self.gradient_checkpointing = Fal...

[View in documentation](modeling_vitdet.py_docs.md)

### `Optional`

Occurrences: 9

Context: ...rt collections.abc import math from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_vitdet.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ut, BaseModelOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_vitdet.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch ViTDet backbone."""  import collections.abc impor...

[View in documentation](modeling_vitdet.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...if size * size != num_position:             raise ValueError("Absolute position embeddings must be a square nu...

[View in documentation](modeling_vitdet.py_docs.md)

### `VitDetAttention`

Occurrences: 3

Context: ...eys_height * keys_width)      return attn   class VitDetAttention(nn.Module):     """Multi-head Attention block wit...

[View in documentation](modeling_vitdet.py_docs.md)

### `VitDetBackbone`

Occurrences: 4

Context: ... with frameworks like Mask R-CNN.     """ ) class VitDetBackbone(VitDetPreTrainedModel, BackboneMixin):     def __...

[View in documentation](modeling_vitdet.py_docs.md)

### `VitDetConfig`

Occurrences: 11

Context: ...t BackboneMixin from .configuration_vitdet import VitDetConfig   logger = logging.get_logger(__name__)   class V...

[View in documentation](modeling_vitdet.py_docs.md)

### `VitDetDropPath`

Occurrences: 2

Context: ...mers.models.beit.modeling_beit.BeitDropPath class VitDetDropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_vitdet.py_docs.md)

### `VitDetEmbeddings`

Occurrences: 6

Context: ...g   logger = logging.get_logger(__name__)   class VitDetEmbeddings(nn.Module):     """     This class turns `pixel_v...

[View in documentation](modeling_vitdet.py_docs.md)

### `VitDetEncoder`

Occurrences: 3

Context: ...tates,) + outputs          return outputs   class VitDetEncoder(nn.Module):     def __init__(self, config: VitDet...

[View in documentation](modeling_vitdet.py_docs.md)

### `VitDetLayer`

Occurrences: 2

Context: ..., :].contiguous()     return hidden_state   class VitDetLayer(GradientCheckpointingLayer):     """This correspo...

[View in documentation](modeling_vitdet.py_docs.md)

### `VitDetLayerNorm`

Occurrences: 4

Context: ...str:         return f"p={self.drop_prob}"   class VitDetLayerNorm(nn.Module):     """     A LayerNorm variant, popu...

[View in documentation](modeling_vitdet.py_docs.md)

### `VitDetMlp`

Occurrences: 2

Context: ...         out = x + out         return out   class VitDetMlp(nn.Module):     def __init__(self, config, in_fea...

[View in documentation](modeling_vitdet.py_docs.md)

### `VitDetModel`

Occurrences: 4

Context: ...zeros_(module.norm3.bias)   @auto_docstring class VitDetModel(VitDetPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_vitdet.py_docs.md)

### `VitDetPreTrainedModel`

Occurrences: 4

Context: ...elf_attentions,         )   @auto_docstring class VitDetPreTrainedModel(PreTrainedModel):     config: VitDetConfig     ba...

[View in documentation](modeling_vitdet.py_docs.md)

### `VitDetResBottleneckBlock`

Occurrences: 3

Context: ...self.bias[:, None, None]         return x   class VitDetResBottleneckBlock(nn.Module):     """     The standard bottleneck r...

[View in documentation](modeling_vitdet.py_docs.md)

### `__init__`

Occurrences: 20

Context: ...to be consumed by a Transformer.     """      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_vitdet.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ..._split_modules = []      @torch.no_grad()     def _init_weights(self, module: Union[nn.Linear, nn.Conv2d, nn.Laye...

[View in documentation](modeling_vitdet.py_docs.md)

### `abs_pos_embeddings`

Occurrences: 8

Context: ...patch_size)      def get_absolute_positions(self, abs_pos_embeddings, has_cls_token, height, width):         """      ...

[View in documentation](modeling_vitdet.py_docs.md)

### `add_decomposed_relative_positions`

Occurrences: 2

Context: ...urn rel_pos_resized[relative_coords.long()]   def add_decomposed_relative_positions(attn, queries, rel_pos_h, rel_pos_w, q_size, k_si...

[View in documentation](modeling_vitdet.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...,                 mode="bicubic",                 align_corners=False,             )              return new_abs_...

[View in documentation](modeling_vitdet.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...,     ) -> Union[tuple, BaseModelOutput]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_vitdet.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_vitdet.py_docs.md)

### `attention_probs`

Occurrences: 7

Context: ...t, width), (height, width)             )          attention_probs = attention_scores.softmax(dim=-1)          hidde...

[View in documentation](modeling_vitdet.py_docs.md)

### `attention_scores`

Occurrences: 4

Context: ...num_heads, height * width, -1).unbind(0)          attention_scores = (queries * self.scale) @ keys.transpose(-2, -1)...

[View in documentation](modeling_vitdet.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from ...utils.backbone_utils import Back...

[View in documentation](modeling_vitdet.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...tils import auto_docstring, logging from ...utils.backbone_utils import BackboneMixin from .configuration_vitdet i...

[View in documentation](modeling_vitdet.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...el(PreTrainedModel):     config: VitDetConfig     base_model_prefix = "vitdet"     main_input_name = "pixel_values"  ...

[View in documentation](modeling_vitdet.py_docs.md)

### `batch_size`

Occurrences: 28

Context: ...""     This class turns `pixel_values` of shape `(batch_size, num_channels, height, width)` into the initial  ...

[View in documentation](modeling_vitdet.py_docs.md)

### `bottleneck_channels`

Occurrences: 9

Context: ...__init__(self, config, in_channels, out_channels, bottleneck_channels):         """         Args:             config (`...

[View in documentation](modeling_vitdet.py_docs.md)

### `cls_token`

Occurrences: 1

Context: ...beddings. If needed, resize embeddings and remove cls_token dimension for the         original embeddings.   ...

[View in documentation](modeling_vitdet.py_docs.md)

### `collections.abc`

Occurrences: 3

Context: ...e License. """PyTorch ViTDet backbone."""  import collections.abc import math from typing import Optional, Union  i...

[View in documentation](modeling_vitdet.py_docs.md)

### `configuration_vitdet`

Occurrences: 1

Context: .....utils.backbone_utils import BackboneMixin from .configuration_vitdet import VitDetConfig   logger = logging.get_logger...

[View in documentation](modeling_vitdet.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...puts.attentions,         )   @auto_docstring(     custom_intro="""     ViTDet backbone, to be used with framewor...

[View in documentation](modeling_vitdet.py_docs.md)

### `drop_path`

Occurrences: 6

Context: ...opied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_vitdet.py_docs.md)

### `drop_path_rate`

Occurrences: 7

Context: ...def __init__(         self, config: VitDetConfig, drop_path_rate: float = 0, window_size: int = 0, use_residual_bl...

[View in documentation](modeling_vitdet.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...beit.drop_path def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_vitdet.py_docs.md)

### `dropout_prob`

Occurrences: 1

Context: ...n_features)         self.drop = nn.Dropout(config.dropout_prob)      def forward(self, x: torch.Tensor) -> torch...

[View in documentation](modeling_vitdet.py_docs.md)

### `embedding_output`

Occurrences: 4

Context: ...rror("You have to specify pixel_values")          embedding_output = self.embeddings(pixel_values)          encoder_...

[View in documentation](modeling_vitdet.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...g_output = self.embeddings(pixel_values)          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_vitdet.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_vitdet.py_docs.md)

### `fan_out`

Occurrences: 1

Context: ...         init.kaiming_normal_(layer.weight, mode="fan_out", nonlinearity="relu")                 if layer.b...

[View in documentation](modeling_vitdet.py_docs.md)

### `feature_maps`

Occurrences: 9

Context: .....     outputs = model(pixel_values)          >>> feature_maps = outputs.feature_maps         >>> list(feature_m...

[View in documentation](modeling_vitdet.py_docs.md)

### `forward`

Occurrences: 10

Context: ...embeddings.reshape(1, height, width, -1)      def forward(self, pixel_values: torch.Tensor) -> torch.Tensor...

[View in documentation](modeling_vitdet.py_docs.md)

### `get_absolute_positions`

Occurrences: 2

Context: ...rnel_size=patch_size, stride=patch_size)      def get_absolute_positions(self, abs_pos_embeddings, has_cls_token, height, ...

[View in documentation](modeling_vitdet.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> VitDetEmbeddings:         return self.em...

[View in documentation](modeling_vitdet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ion_vitdet import VitDetConfig   logger = logging.get_logger(__name__)   class VitDetEmbeddings(nn.Module):   ...

[View in documentation](modeling_vitdet.py_docs.md)

### `get_rel_pos`

Occurrences: 3

Context: ...nal.interpolate's `size` needs to be dynamic. def get_rel_pos(q_size, k_size, rel_pos):     """     Get relativ...

[View in documentation](modeling_vitdet.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...  self.layer = nn.ModuleList(layers)         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_vitdet.py_docs.md)

### `has_cls_token`

Occurrences: 3

Context: ... get_absolute_positions(self, abs_pos_embeddings, has_cls_token, height, width):         """         Calculate ab...

[View in documentation](modeling_vitdet.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...heads          self.num_heads = num_heads         head_dim = dim // num_heads         self.scale = head_dim*...

[View in documentation](modeling_vitdet.py_docs.md)

### `height_width`

Occurrences: 3

Context: ...partition(windows, window_size, pad_height_width, height_width):     """     Window unpartition into original se...

[View in documentation](modeling_vitdet.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...eneck_channels)         self.act1 = ACT2FN[config.hidden_act]          self.conv2 = nn.Conv2d(bottleneck_chann...

[View in documentation](modeling_vitdet.py_docs.md)

### `hidden_features`

Occurrences: 4

Context: ...     def __init__(self, config, in_features: int, hidden_features: int) -> None:         super().__init__()        ...

[View in documentation](modeling_vitdet.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...age_size, config.patch_size         num_channels, hidden_size = config.num_channels, config.hidden_size        ...

[View in documentation](modeling_vitdet.py_docs.md)

### `hidden_state`

Occurrences: 33

Context: ...ut_size[1] - 1, head_dim))      def forward(self, hidden_state, output_attentions=False):         batch_size, he...

[View in documentation](modeling_vitdet.py_docs.md)

### `hidden_states`

Occurrences: 42

Context: ...m_channels, height, width)` into the initial     `hidden_states` (patch embeddings) to be consumed by a Transform...

[View in documentation](modeling_vitdet.py_docs.md)

### `image_size`

Occurrences: 19

Context: ...self, config):         super().__init__()         image_size, patch_size = config.pretrain_image_size, config....

[View in documentation](modeling_vitdet.py_docs.md)

### `in_channels`

Occurrences: 4

Context: ...3x3, 1x1.     """      def __init__(self, config, in_channels, out_channels, bottleneck_channels):         """ ...

[View in documentation](modeling_vitdet.py_docs.md)

### `in_features`

Occurrences: 4

Context: ...DetMlp(nn.Module):     def __init__(self, config, in_features: int, hidden_features: int) -> None:         supe...

[View in documentation](modeling_vitdet.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_vitdet.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ..._normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_vitdet.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ..."vitdet"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_vitdet.py_docs.md)

### `input_size`

Occurrences: 7

Context: ...on embeddings."""      def __init__(self, config, input_size=None):         """         Args:             conf...

[View in documentation](modeling_vitdet.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ... must be a square number.")          if torch.jit.is_tracing() or (size != height or size != width):          ...

[View in documentation](modeling_vitdet.py_docs.md)

### `k_coords`

Occurrences: 2

Context: ...(q_size)[:, None] * max(k_size / q_size, 1.0)     k_coords = torch.arange(k_size)[None, :] * max(q_size / k_...

[View in documentation](modeling_vitdet.py_docs.md)

### `k_size`

Occurrences: 11

Context: ...ize` needs to be dynamic. def get_rel_pos(q_size, k_size, rel_pos):     """     Get relative positional em...

[View in documentation](modeling_vitdet.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...module.conv2, module.conv3]:                 init.kaiming_normal_(layer.weight, mode="fan_out", nonlinearity="relu"...

[View in documentation](modeling_vitdet.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_vitdet.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...projection = nn.Conv2d(num_channels, hidden_size, kernel_size=patch_size, stride=patch_size)      def get_absol...

[View in documentation](modeling_vitdet.py_docs.md)

### `keys_height`

Occurrences: 5

Context: ...             Spatial sequence size of key k with (keys_height, keys_width).      Returns:         attn (Tensor)...

[View in documentation](modeling_vitdet.py_docs.md)

### `keys_width`

Occurrences: 5

Context: ...Spatial sequence size of key k with (keys_height, keys_width).      Returns:         attn (Tensor): attention ...

[View in documentation](modeling_vitdet.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_vitdet.py_docs.md)

### `last_hidden_states`

Occurrences: 2

Context: .....     outputs = model(pixel_values)          >>> last_hidden_states = outputs.last_hidden_state         >>> list(last...

[View in documentation](modeling_vitdet.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...() if output_attentions else None          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_vitdet.py_docs.md)

### `layer_norm_eps`

Occurrences: 2

Context: ...        self.norm1 = nn.LayerNorm(dim, eps=config.layer_norm_eps)         self.attention = VitDetAttention(       ...

[View in documentation](modeling_vitdet.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(hidden_states, output_attentions) ...

[View in documentation](modeling_vitdet.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...VitDetConfig     base_model_prefix = "vitdet"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_vitdet.py_docs.md)

### `math`

Occurrences: 2

Context: ...iTDet backbone."""  import collections.abc import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_vitdet.py_docs.md)

### `max_rel_dist`

Occurrences: 4

Context: ...ings according to relative positions.     """     max_rel_dist = int(2 * max(q_size, k_size) - 1)     # Interpol...

[View in documentation](modeling_vitdet.py_docs.md)

### `mlp_ratio`

Occurrences: 1

Context: ...in_features=dim, hidden_features=int(dim * config.mlp_ratio))          self.window_size = window_size        ...

[View in documentation](modeling_vitdet.py_docs.md)

### `modeling_beit`

Occurrences: 2

Context: ... outputs   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop...

[View in documentation](modeling_vitdet.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_vitdet.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BackboneOutput, BaseModelOutput from ...mo...

[View in documentation](modeling_vitdet.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ts import BackboneOutput, BaseModelOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_vitdet.py_docs.md)

### `new_abs_pos_embeddings`

Occurrences: 2

Context: ...ays capture this path with jit.trace.             new_abs_pos_embeddings = nn.functional.interpolate(                 abs_...

[View in documentation](modeling_vitdet.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...ing = True     _no_split_modules = []      @torch.no_grad()     def _init_weights(self, module: Union[nn.Li...

[View in documentation](modeling_vitdet.py_docs.md)

### `normalized_shape`

Occurrences: 5

Context: .../convnext.py#L119     """      def __init__(self, normalized_shape, eps=1e-6):         super().__init__()         se...

[View in documentation](modeling_vitdet.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...m = config.hidden_size         num_heads = config.num_attention_heads          self.num_heads = num_heads         head_...

[View in documentation](modeling_vitdet.py_docs.md)

### `num_channels`

Occurrences: 30

Context: ...class turns `pixel_values` of shape `(batch_size, num_channels, height, width)` into the initial     `hidden_sta...

[View in documentation](modeling_vitdet.py_docs.md)

### `num_embeddings`

Occurrences: 1

Context: ...nsor`):             Relative position embeddings (num_embeddings, num_channels).      Returns:         Extracted p...

[View in documentation](modeling_vitdet.py_docs.md)

### `num_features`

Occurrences: 1

Context: ...self.encoder = VitDetEncoder(config)         self.num_features = [config.hidden_size for _ in range(config.num_h...

[View in documentation](modeling_vitdet.py_docs.md)

### `num_heads`

Occurrences: 10

Context: ...nit__()          dim = config.hidden_size         num_heads = config.num_attention_heads          self.num_he...

[View in documentation](modeling_vitdet.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...      self.config = config         depth = config.num_hidden_layers          # stochastic depth decay rule         dr...

[View in documentation](modeling_vitdet.py_docs.md)

### `num_patches`

Occurrences: 4

Context: ...c.Iterable) else (patch_size, patch_size)         num_patches = (image_size[1] // patch_size[1]) * (image_size[...

[View in documentation](modeling_vitdet.py_docs.md)

### `num_position`

Occurrences: 4

Context: ...          Absolute positional embeddings with (1, num_position, num_channels).             has_cls_token (`bool`...

[View in documentation](modeling_vitdet.py_docs.md)

### `num_positions`

Occurrences: 2

Context: ...l embedding with pretrain image size.             num_positions = num_patches + 1             self.position_embed...

[View in documentation](modeling_vitdet.py_docs.md)

### `num_windows`

Occurrences: 2

Context: ...ndows: windows after partition with [batch_size * num_windows, window_size, window_size, num_channels].        ...

[View in documentation](modeling_vitdet.py_docs.md)

### `out_channels`

Occurrences: 5

Context: ... """      def __init__(self, config, in_channels, out_channels, bottleneck_channels):         """         Args: ...

[View in documentation](modeling_vitdet.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...mes, hidden_states):             if stage in self.out_features:                 feature_maps += (hidden_state,) ...

[View in documentation](modeling_vitdet.py_docs.md)

### `output_attentions`

Occurrences: 23

Context: ..., head_dim))      def forward(self, hidden_state, output_attentions=False):         batch_size, height, width, _ = hi...

[View in documentation](modeling_vitdet.py_docs.md)

### `output_hidden_states`

Occurrences: 19

Context: ...         output_attentions: bool = False,         output_hidden_states: bool = False,         return_dict: bool = True, ...

[View in documentation](modeling_vitdet.py_docs.md)

### `pad_height`

Occurrences: 4

Context: ...ht, width, num_channels = hidden_state.shape      pad_height = (window_size - height % window_size) % window_s...

[View in documentation](modeling_vitdet.py_docs.md)

### `pad_height_width`

Occurrences: 5

Context: ...h)   def window_unpartition(windows, window_size, pad_height_width, height_width):     """     Window unpartition in...

[View in documentation](modeling_vitdet.py_docs.md)

### `pad_width`

Occurrences: 4

Context: ...ow_size - height % window_size) % window_size     pad_width = (window_size - width % window_size) % window_si...

[View in documentation](modeling_vitdet.py_docs.md)

### `padded_height`

Occurrences: 10

Context: ...ndow_size, window_size, num_channels].         - (padded_height, padded_width): padded height and width before pa...

[View in documentation](modeling_vitdet.py_docs.md)

### `padded_width`

Occurrences: 10

Context: ...ow_size, num_channels].         - (padded_height, padded_width): padded height and width before partition     ""...

[View in documentation](modeling_vitdet.py_docs.md)

### `patch_size`

Occurrences: 22

Context: ...):         super().__init__()         image_size, patch_size = config.pretrain_image_size, config.patch_size  ...

[View in documentation](modeling_vitdet.py_docs.md)

### `pixel_values`

Occurrences: 15

Context: ...eddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channels, height, wid...

[View in documentation](modeling_vitdet.py_docs.md)

### `position_embeddings`

Occurrences: 5

Context: ... num_positions = num_patches + 1             self.position_embeddings = nn.Parameter(torch.zeros(1, num_positions, conf...

[View in documentation](modeling_vitdet.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> VitDetEm...

[View in documentation](modeling_vitdet.py_docs.md)

### `pretrain_image_size`

Occurrences: 1

Context: ..._init__()         image_size, patch_size = config.pretrain_image_size, config.patch_size         num_channels, hidden_s...

[View in documentation](modeling_vitdet.py_docs.md)

### `q_coords`

Occurrences: 2

Context: ...t length if shapes for q and k are different.     q_coords = torch.arange(q_size)[:, None] * max(k_size / q_...

[View in documentation](modeling_vitdet.py_docs.md)

### `q_size`

Occurrences: 10

Context: ...ate's `size` needs to be dynamic. def get_rel_pos(q_size, k_size, rel_pos):     """     Get relative posit...

[View in documentation](modeling_vitdet.py_docs.md)

### `qkv_bias`

Occurrences: 1

Context: ...   self.qkv = nn.Linear(dim, dim * 3, bias=config.qkv_bias)         self.proj = nn.Linear(dim, dim)         ...

[View in documentation](modeling_vitdet.py_docs.md)

### `queries_height`

Occurrences: 7

Context: ... q in the attention layer with shape (batch_size, queries_height * queries_width, num_channels).         rel_pos_h...

[View in documentation](modeling_vitdet.py_docs.md)

### `queries_width`

Occurrences: 7

Context: ...on layer with shape (batch_size, queries_height * queries_width, num_channels).         rel_pos_h (`torch.Tensor`...

[View in documentation](modeling_vitdet.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_vitdet.py_docs.md)

### `rel_pos`

Occurrences: 6

Context: ...ds to be dynamic. def get_rel_pos(q_size, k_size, rel_pos):     """     Get relative positional embeddings ...

[View in documentation](modeling_vitdet.py_docs.md)

### `rel_pos_h`

Occurrences: 6

Context: ... add_decomposed_relative_positions(attn, queries, rel_pos_h, rel_pos_w, q_size, k_size):     """     Calculat...

[View in documentation](modeling_vitdet.py_docs.md)

### `rel_pos_resized`

Occurrences: 5

Context: ...   # Interpolate rel position embeddings.         rel_pos_resized = nn.functional.interpolate(             rel_pos....

[View in documentation](modeling_vitdet.py_docs.md)

### `rel_pos_w`

Occurrences: 6

Context: ...osed_relative_positions(attn, queries, rel_pos_h, rel_pos_w, q_size, k_size):     """     Calculate decompose...

[View in documentation](modeling_vitdet.py_docs.md)

### `relative_coords`

Occurrences: 2

Context: ...(k_size)[None, :] * max(q_size / k_size, 1.0)     relative_coords = (q_coords - k_coords) + (k_size - 1) * max(q_si...

[View in documentation](modeling_vitdet.py_docs.md)

### `relative_height`

Occurrences: 4

Context: ...= q_size     keys_height, keys_width = k_size     relative_height = get_rel_pos(queries_height, keys_height, rel_po...

[View in documentation](modeling_vitdet.py_docs.md)

### `relative_weight`

Occurrences: 2

Context: ...insum("bhwc,hkc->bhwk", r_q, relative_height)     relative_weight = torch.einsum("bhwc,wkc->bhwk", r_q, relative_wi...

[View in documentation](modeling_vitdet.py_docs.md)

### `relative_width`

Occurrences: 2

Context: ...l_pos(queries_height, keys_height, rel_pos_h)     relative_width = get_rel_pos(queries_width, keys_width, rel_pos_...

[View in documentation](modeling_vitdet.py_docs.md)

### `residual_block_indices`

Occurrences: 1

Context: ...                   use_residual_block=i in config.residual_block_indices,                 )             )          self.la...

[View in documentation](modeling_vitdet.py_docs.md)

### `return_dict`

Occurrences: 17

Context: ...      output_hidden_states: bool = False,         return_dict: bool = True,     ) -> Union[tuple, BaseModelOutp...

[View in documentation](modeling_vitdet.py_docs.md)

### `script_if_tracing`

Occurrences: 1

Context: ... 3, 1, 2)          return embeddings   @torch.jit.script_if_tracing  # nn.functional.interpolate's `size` needs to be...

[View in documentation](modeling_vitdet.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...rtition(hidden_states, self.window_size)          self_attention_outputs = self.attention(             hidden_states,     ...

[View in documentation](modeling_vitdet.py_docs.md)

### `sequence_output`

Occurrences: 3

Context: ...       return_dict=return_dict,         )         sequence_output = encoder_outputs[0]          if not return_dict:...

[View in documentation](modeling_vitdet.py_docs.md)

### `stage_names`

Occurrences: 1

Context: ... = ()         for stage, hidden_state in zip(self.stage_names, hidden_states):             if stage in self.out...

[View in documentation](modeling_vitdet.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True     _no_split_modules = []      @torch.no_...

[View in documentation](modeling_vitdet.py_docs.md)

### `torch`

Occurrences: 47

Context: ...t math from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_vitdet.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...n_state,)          return outputs   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path...

[View in documentation](modeling_vitdet.py_docs.md)

### `transformers.models.beit.modeling_beit.BeitDropPath`

Occurrences: 1

Context: ...* random_tensor     return output   # Copied from transformers.models.beit.modeling_beit.BeitDropPath class VitDetDropPath(nn.Module):     """Drop path...

[View in documentation](modeling_vitdet.py_docs.md)

### `transformers.models.beit.modeling_beit.drop_path`

Occurrences: 1

Context: ...n_state,)          return outputs   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_vitdet.py_docs.md)

### `trunc_normal_`

Occurrences: 4

Context: ...module, (nn.Linear, nn.Conv2d)):             init.trunc_normal_(module.weight, mean=0.0, std=self.config.initiali...

[View in documentation](modeling_vitdet.py_docs.md)

### `turns`

Occurrences: 1

Context: ...tDetEmbeddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channel...

[View in documentation](modeling_vitdet.py_docs.md)

### `typing`

Occurrences: 1

Context: ...bone."""  import collections.abc import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_vitdet.py_docs.md)

### `use_absolute_position_embeddings`

Occurrences: 1

Context: ...self.num_patches = num_patches          if config.use_absolute_position_embeddings:             # Initialize absolute positional emb...

[View in documentation](modeling_vitdet.py_docs.md)

### `use_relative_position_embeddings`

Occurrences: 5

Context: ...    self.proj = nn.Linear(dim, dim)          self.use_relative_position_embeddings = config.use_relative_position_embeddings        ...

[View in documentation](modeling_vitdet.py_docs.md)

### `use_residual_block`

Occurrences: 6

Context: ... drop_path_rate: float = 0, window_size: int = 0, use_residual_block: bool = False     ) -> None:         super().__in...

[View in documentation](modeling_vitdet.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if pixel_values is None:             rai...

[View in documentation](modeling_vitdet.py_docs.md)

### `window_block_indices`

Occurrences: 1

Context: ...    window_size=config.window_size if i in config.window_block_indices else 0,                     use_residual_block=i ...

[View in documentation](modeling_vitdet.py_docs.md)

### `window_partition`

Occurrences: 2

Context: ...         x = self.drop(x)          return x   def window_partition(hidden_state, window_size):     """     Partition...

[View in documentation](modeling_vitdet.py_docs.md)

### `window_size`

Occurrences: 38

Context: ...    return x   def window_partition(hidden_state, window_size):     """     Partition into non-overlapping wind...

[View in documentation](modeling_vitdet.py_docs.md)

### `window_unpartition`

Occurrences: 2

Context: ...turn windows, (padded_height, padded_width)   def window_unpartition(windows, window_size, pad_height_width, height_wi...

[View in documentation](modeling_vitdet.py_docs.md)

