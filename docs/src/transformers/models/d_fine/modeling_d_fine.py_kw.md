# Keywords: modeling_d_fine.py

**File**: `src/transformers/models/d_fine/modeling_d_fine.py`
**Keywords extracted**: 449

---

## Keyword Index

### `ACT2CLS`

Occurrences: 4

Context: ...initialization as init from ...activations import ACT2CLS, ACT2FN from ...image_transforms import center_to...

[View in documentation](modeling_d_fine.py_docs.md)

### `AutoImageProcessor`

Occurrences: 4

Context: ...   ```python         >>> from transformers import AutoImageProcessor, DFineModel         >>> from PIL import Image    ...

[View in documentation](modeling_d_fine.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ..._to_center_format from ...modeling_outputs import BaseModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_d_fine.py_docs.md)

### `BaseModelOutputWithCrossAttentions`

Occurrences: 1

Context: ...ineDecoder. This class adds two attributes to     BaseModelOutputWithCrossAttentions, namely:     - a stacked tensor of intermediate d...

[View in documentation](modeling_d_fine.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ... introduced by the work "RepVGG: Making VGG-style ConvNets Great Again".     """      def __init__(self, con...

[View in documentation](modeling_d_fine.py_docs.md)

### `DFineCSPRepLayer`

Occurrences: 3

Context: ...onv2(x)         return self.activation(y)   class DFineCSPRepLayer(nn.Module):     """     Cross Stage Partial (CSP)...

[View in documentation](modeling_d_fine.py_docs.md)

### `DFineConfig`

Occurrences: 18

Context: ...t load_backbone from .configuration_d_fine import DFineConfig   def multi_scale_deformable_attention_v2(     va...

[View in documentation](modeling_d_fine.py_docs.md)

### `DFineConvEncoder`

Occurrences: 2

Context: ...0:             replace_batch_norm(module)   class DFineConvEncoder(nn.Module):     """     Convolutional backbone us...

[View in documentation](modeling_d_fine.py_docs.md)

### `DFineConvNormLayer`

Occurrences: 13

Context: ...res + quality_score         return scores   class DFineConvNormLayer(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_d_fine.py_docs.md)

### `DFineDecoder`

Occurrences: 4

Context: ...  if isinstance(module, (DFineForObjectDetection, DFineDecoder)):             if module.class_embed is not None:...

[View in documentation](modeling_d_fine.py_docs.md)

### `DFineDecoderLayer`

Occurrences: 4

Context: ...return attn_output, attn_weights_reshaped   class DFineDecoderLayer(nn.Module):     def __init__(self, config: DFineC...

[View in documentation](modeling_d_fine.py_docs.md)

### `DFineDecoderOutput`

Occurrences: 3

Context: ...of intermediate reference points.     """ ) class DFineDecoderOutput(ModelOutput):     r"""     intermediate_hidden_st...

[View in documentation](modeling_d_fine.py_docs.md)

### `DFineEncoder`

Occurrences: 3

Context: ...= (attn_weights,)          return outputs   class DFineEncoder(nn.Module):     def __init__(self, config: DFineC...

[View in documentation](modeling_d_fine.py_docs.md)

### `DFineEncoderLayer`

Occurrences: 2

Context: ...t_features)         return input_features   class DFineEncoderLayer(nn.Module):     def __init__(self, config: DFineC...

[View in documentation](modeling_d_fine.py_docs.md)

### `DFineForObjectDetection`

Occurrences: 6

Context: ...probability value.         if isinstance(module, (DFineForObjectDetection, DFineDecoder)):             if module.class_embe...

[View in documentation](modeling_d_fine.py_docs.md)

### `DFineFrozenBatchNorm2d`

Occurrences: 4

Context: ...oising_meta_values: Optional[dict] = None   class DFineFrozenBatchNorm2d(nn.Module):     """     BatchNorm2d where the bat...

[View in documentation](modeling_d_fine.py_docs.md)

### `DFineGate`

Occurrences: 3

Context: ...         return output, attention_weights   class DFineGate(nn.Module):     def __init__(self, d_model: int):...

[View in documentation](modeling_d_fine.py_docs.md)

### `DFineHybridEncoder`

Occurrences: 3

Context: ...t_modalities = "image"     _no_split_modules = [r"DFineHybridEncoder", r"DFineDecoderLayer"]      @torch.no_grad()    ...

[View in documentation](modeling_d_fine.py_docs.md)

### `DFineIntegral`

Occurrences: 2

Context: ...orm_(module.denoising_class_embed.weight)   class DFineIntegral(nn.Module):     """     A static layer that calcu...

[View in documentation](modeling_d_fine.py_docs.md)

### `DFineLQE`

Occurrences: 3

Context: ...le.gate.weight, 0)          if isinstance(module, DFineLQE):             init.constant_(module.reg_conf.laye...

[View in documentation](modeling_d_fine.py_docs.md)

### `DFineMLP`

Occurrences: 5

Context: ...= config.layer_scale         self.pre_bbox_head = DFineMLP(config.hidden_size, config.hidden_size, 4, 3)    ...

[View in documentation](modeling_d_fine.py_docs.md)

### `DFineMLPPredictionHead`

Occurrences: 3

Context: ...idx - 1)]         )         self.query_pos_head = DFineMLPPredictionHead(config, 4, 2 * config.d_model, config.d_model, nu...

[View in documentation](modeling_d_fine.py_docs.md)

### `DFineModel`

Occurrences: 6

Context: ...weights.bias, 0.0)          if isinstance(module, DFineModel):             prior_prob = self.config.initialize...

[View in documentation](modeling_d_fine.py_docs.md)

### `DFineModelOutput`

Occurrences: 3

Context: ...he RT-DETR encoder-decoder model.     """ ) class DFineModelOutput(ModelOutput):     r"""     last_hidden_state (`to...

[View in documentation](modeling_d_fine.py_docs.md)

### `DFineMultiheadAttention`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class DFineMultiheadAttention(nn.Module):     """     Multi-headed attention fr...

[View in documentation](modeling_d_fine.py_docs.md)

### `DFineMultiscaleDeformableAttention`

Occurrences: 3

Context: ...eturn output.transpose(1, 2).contiguous()   class DFineMultiscaleDeformableAttention(nn.Module):     def __init__(self, config: DFineC...

[View in documentation](modeling_d_fine.py_docs.md)

### `DFineObjectDetectionOutput`

Occurrences: 3

Context: ...e of [`DFineForObjectDetection`].     """ ) class DFineObjectDetectionOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_d_fine.py_docs.md)

### `DFinePreTrainedModel`

Occurrences: 5

Context: ...)          return outputs   @auto_docstring class DFinePreTrainedModel(PreTrainedModel):     config: DFineConfig     bas...

[View in documentation](modeling_d_fine.py_docs.md)

### `DFineRepNCSPELAN4`

Occurrences: 3

Context: ...en_state_2)         return hidden_state_3   class DFineRepNCSPELAN4(nn.Module):     def __init__(self, config: DFineC...

[View in documentation](modeling_d_fine.py_docs.md)

### `DFineRepVggBlock`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class DFineRepVggBlock(nn.Module):     """     RepVGG architecture block...

[View in documentation](modeling_d_fine.py_docs.md)

### `DFineSCDown`

Occurrences: 2

Context: ..._features)         return merged_features   class DFineSCDown(nn.Module):     def __init__(self, config: DFineC...

[View in documentation](modeling_d_fine.py_docs.md)

### `FloatTensor`

Occurrences: 111

Context: ..."         Args:             hidden_states (`torch.FloatTensor`):                 Input to the layer of shape `(...

[View in documentation](modeling_d_fine.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Baidu Inc and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_d_fine.py_docs.md)

### `Image`

Occurrences: 2

Context: ...Processor, DFineModel         >>> from PIL import Image         >>> import requests          >>> url = "h...

[View in documentation](modeling_d_fine.py_docs.md)

### `LayerNorm`

Occurrences: 7

Context: ...(2 * d_model, 2 * d_model)         self.norm = nn.LayerNorm(d_model)      def forward(self, second_residual: ...

[View in documentation](modeling_d_fine.py_docs.md)

### `LongTensor`

Occurrences: 9

Context: ...erence points.             spatial_shapes (`torch.LongTensor`, *optional*):                 Spatial shapes.   ...

[View in documentation](modeling_d_fine.py_docs.md)

### `ModelOutput`

Occurrences: 6

Context: ..._compatible_method_lru_cache from ...utils import ModelOutput, auto_docstring, is_torchdynamo_compiling, torch_...

[View in documentation](modeling_d_fine.py_docs.md)

### `ModuleList`

Occurrences: 15

Context: ...dropout = config.dropout         self.layers = nn.ModuleList(             [DFineDecoderLayer(config) for _ in ...

[View in documentation](modeling_d_fine.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ort BaseModelOutput from ...modeling_utils import PreTrainedModel from ...pytorch_utils import compile_compatible_m...

[View in documentation](modeling_d_fine.py_docs.md)

### `Tensor`

Occurrences: 61

Context: ...import torch.nn.functional as F from torch import Tensor, nn  from ... import initialization as init from ...

[View in documentation](modeling_d_fine.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ..., 1]).sum() != sequence_length:             raise ValueError(                 "Make sure to align the spatial ...

[View in documentation](modeling_d_fine.py_docs.md)

### `__init__`

Occurrences: 42

Context: ...MultiscaleDeformableAttention(nn.Module):     def __init__(self, config: DFineConfig):         """         D...

[View in documentation](modeling_d_fine.py_docs.md)

### `_get_encoder_input`

Occurrences: 1

Context: ... None,             )          # Equivalent to def _get_encoder_input         # https://github.com/lyuwenyu/RT-DETR/blo...

[View in documentation](modeling_d_fine.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...DFineDecoderLayer"]      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_d_fine.py_docs.md)

### `_load_from_state_dict`

Occurrences: 2

Context: ...ter_buffer("running_var", torch.ones(n))      def _load_from_state_dict(         self, state_dict, prefix, local_metadata...

[View in documentation](modeling_d_fine.py_docs.md)

### `_reshape`

Occurrences: 4

Context: ....Linear(embed_dim, embed_dim, bias=bias)      def _reshape(self, tensor: torch.Tensor, seq_len: int, batch_s...

[View in documentation](modeling_d_fine.py_docs.md)

### `_set_aux_loss`

Occurrences: 1

Context: ...inal processing         self.post_init()      def _set_aux_loss(self, outputs_class, outputs_coord):         retu...

[View in documentation](modeling_d_fine.py_docs.md)

### `activation_dropout`

Occurrences: 6

Context: ...[config.decoder_activation_function]         self.activation_dropout = config.activation_dropout          self.self_at...

[View in documentation](modeling_d_fine.py_docs.md)

### `activation_fn`

Occurrences: 4

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.decoder_activation_function]     ...

[View in documentation](modeling_d_fine.py_docs.md)

### `activation_function`

Occurrences: 2

Context: ...  super().__init__()          activation = config.activation_function         hidden_channels = in_channels         sel...

[View in documentation](modeling_d_fine.py_docs.md)

### `add_cross_attention`

Occurrences: 1

Context: ...eturned when `output_attentions=True` and `config.add_cross_attention=True` is passed or when `config.output_attentions...

[View in documentation](modeling_d_fine.py_docs.md)

### `adds`

Occurrences: 2

Context: ...class for outputs of the DFineDecoder. This class adds two attributes to     BaseModelOutputWithCrossAtt...

[View in documentation](modeling_d_fine.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...g_grid_l_, mode="bilinear", padding_mode="zeros", align_corners=False             )         elif method == "discr...

[View in documentation](modeling_d_fine.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          # en...

[View in documentation](modeling_d_fine.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_cross_attentions = () if (output_attentions and encoder_hidden_sta...

[View in documentation](modeling_d_fine.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...= inputs_embeds          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_d_fine.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modeling_d_fine.py_docs.md)

### `anchor_image_size`

Occurrences: 4

Context: ...r output anchors and valid_mask         if config.anchor_image_size:             self.anchors, self.valid_mask = self...

[View in documentation](modeling_d_fine.py_docs.md)

### `as_two_stage`

Occurrences: 1

Context: ...nsor` of shape `(batch_size, num_queries, 4)` is `as_two_stage` else `(batch_size, num_queries, 2)` or , *option...

[View in documentation](modeling_d_fine.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...coder_attention_heads,             dropout=config.attention_dropout,         )         self.dropout = config.dropout ...

[View in documentation](modeling_d_fine.py_docs.md)

### `attention_mask`

Occurrences: 28

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         reference...

[View in documentation](modeling_d_fine.py_docs.md)

### `attention_weights`

Occurrences: 13

Context: ...apes: Tensor,     sampling_locations: Tensor,     attention_weights: Tensor,     num_points_list: list[int],     meth...

[View in documentation](modeling_d_fine.py_docs.md)

### `attn_mask`

Occurrences: 6

Context: ...g box queries with applied box noise.         - **attn_mask** (`torch.FloatTensor`) --            Attention m...

[View in documentation](modeling_d_fine.py_docs.md)

### `attn_output`

Occurrences: 13

Context: ... p=self.dropout, training=self.training)          attn_output = torch.bmm(attn_probs, value_states)          if...

[View in documentation](modeling_d_fine.py_docs.md)

### `attn_probs`

Occurrences: 2

Context: ...            attn_weights_reshaped = None          attn_probs = nn.functional.dropout(attn_weights, p=self.drop...

[View in documentation](modeling_d_fine.py_docs.md)

### `attn_weights`

Occurrences: 17

Context: ...         source_len = key_states.size(1)          attn_weights = torch.bmm(query_states, key_states.transpose(1,...

[View in documentation](modeling_d_fine.py_docs.md)

### `attn_weights_reshaped`

Occurrences: 4

Context: ...nd have to be reused in the following             attn_weights_reshaped = attn_weights.view(batch_size, self.num_heads, t...

[View in documentation](modeling_d_fine.py_docs.md)

### `auto_docstring`

Occurrences: 9

Context: ...ethod_lru_cache from ...utils import ModelOutput, auto_docstring, is_torchdynamo_compiling, torch_int from ...util...

[View in documentation](modeling_d_fine.py_docs.md)

### `auxiliary_loss`

Occurrences: 1

Context: ...when auxiliary losses are activated (i.e. `config.auxiliary_loss` is set to `True`)         and labels are provide...

[View in documentation](modeling_d_fine.py_docs.md)

### `auxiliary_outputs`

Occurrences: 8

Context: ...      unnormalized (absolute) bounding boxes.     auxiliary_outputs (`list[Dict]`, *optional*):         Optional, onl...

[View in documentation](modeling_d_fine.py_docs.md)

### `backbone_feature_map`

Occurrences: 2

Context: ...elf.lateral_convs, self.fpn_blocks)):             backbone_feature_map = hidden_states[self.num_fpn_stages - idx - 1]   ...

[View in documentation](modeling_d_fine.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...is_torchdynamo_compiling, torch_int from ...utils.backbone_utils import load_backbone from .configuration_d_fine i...

[View in documentation](modeling_d_fine.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del(PreTrainedModel):     config: DFineConfig     base_model_prefix = "d_fine"     main_input_name = "pixel_values"  ...

[View in documentation](modeling_d_fine.py_docs.md)

### `batch_norm_eps`

Occurrences: 5

Context: ...            nn.BatchNorm2d(config.d_model, config.batch_norm_eps),                 )             )         for _ i...

[View in documentation](modeling_d_fine.py_docs.md)

### `batch_size`

Occurrences: 107

Context: ...list[int],     method="default", ) -> Tensor:     batch_size, _, num_heads, hidden_dim = value.shape     _, nu...

[View in documentation](modeling_d_fine.py_docs.md)

### `bbox_embed`

Occurrences: 13

Context: ...onstant_(layer.bias, bias)              if module.bbox_embed is not None:                 for layer in module....

[View in documentation](modeling_d_fine.py_docs.md)

### `bottom_right_x`

Occurrences: 2

Context: ...tance[..., 1]) * (points[..., 3] / reg_scale)     bottom_right_x = points[..., 0] + (0.5 * reg_scale + distance[.....

[View in documentation](modeling_d_fine.py_docs.md)

### `bottom_right_y`

Occurrences: 2

Context: ...tance[..., 2]) * (points[..., 2] / reg_scale)     bottom_right_y = points[..., 1] + (0.5 * reg_scale + distance[.....

[View in documentation](modeling_d_fine.py_docs.md)

### `box_noise_scale`

Occurrences: 6

Context: ...ising_queries=100,     label_noise_ratio=0.5,     box_noise_scale=1.0, ):     """     Creates a contrastive denoisi...

[View in documentation](modeling_d_fine.py_docs.md)

### `build_2d_sincos_position_embedding`

Occurrences: 2

Context: ...mb_blocks=num_blocks))      @staticmethod     def build_2d_sincos_position_embedding(         width, height, embed_dim=256, temperatur...

[View in documentation](modeling_d_fine.py_docs.md)

### `center_to_corners_format`

Occurrences: 2

Context: ...t ACT2CLS, ACT2FN from ...image_transforms import center_to_corners_format, corners_to_center_format from ...modeling_output...

[View in documentation](modeling_d_fine.py_docs.md)

### `center_x`

Occurrences: 1

Context: ...oxes coordinates for all queries, represented as (center_x, center_y, width, height). These         values a...

[View in documentation](modeling_d_fine.py_docs.md)

### `center_y`

Occurrences: 1

Context: ...inates for all queries, represented as (center_x, center_y, width, height). These         values are normali...

[View in documentation](modeling_d_fine.py_docs.md)

### `clamp_value`

Occurrences: 3

Context: ...torch.isnan(hidden_states).any():                 clamp_value = torch.finfo(hidden_states.dtype).max - 1000    ...

[View in documentation](modeling_d_fine.py_docs.md)

### `class_embed`

Occurrences: 17

Context: ...tDetection, DFineDecoder)):             if module.class_embed is not None:                 for layer in module....

[View in documentation](modeling_d_fine.py_docs.md)

### `class_labels`

Occurrences: 5

Context: ...             The target objects, each containing 'class_labels' and 'boxes' for objects in an image.         num...

[View in documentation](modeling_d_fine.py_docs.md)

### `compile_compatible_method_lru_cache`

Occurrences: 2

Context: ...port PreTrainedModel from ...pytorch_utils import compile_compatible_method_lru_cache from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_d_fine.py_docs.md)

### `configuration_d_fine`

Occurrences: 1

Context: .....utils.backbone_utils import load_backbone from .configuration_d_fine import DFineConfig   def multi_scale_deformable_a...

[View in documentation](modeling_d_fine.py_docs.md)

### `conv_dim`

Occurrences: 3

Context: ...on * config.encoder_hidden_dim // 2)         self.conv_dim = conv3_dim // 2         self.conv1 = DFineConvNo...

[View in documentation](modeling_d_fine.py_docs.md)

### `corners_to_center_format`

Occurrences: 3

Context: ...image_transforms import center_to_corners_format, corners_to_center_format from ...modeling_outputs import BaseModelOutput f...

[View in documentation](modeling_d_fine.py_docs.md)

### `cross_attentions`

Occurrences: 9

Context: ...ference points of each layer of the decoder).     cross_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_d_fine.py_docs.md)

### `cross_attn_weights`

Occurrences: 3

Context: ... hidden_states          # Cross-Attention         cross_attn_weights = None         hidden_states = hidden_states if p...

[View in documentation](modeling_d_fine.py_docs.md)

### `custom_intro`

Occurrences: 5

Context: ...rn pred_corners   @dataclass @auto_docstring(     custom_intro="""     Base class for outputs of the DFineDecode...

[View in documentation](modeling_d_fine.py_docs.md)

### `d_fine`

Occurrences: 2

Context: ...omatically generated from src/transformers/models/d_fine/modular_d_fine.py. #               Do NOT edit th...

[View in documentation](modeling_d_fine.py_docs.md)

### `d_model`

Occurrences: 39

Context: ...      """         super().__init__()         self.d_model = config.d_model         self.n_heads = config.de...

[View in documentation](modeling_d_fine.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ... the License. import math from dataclasses import dataclass from typing import Any, Optional, Union  import t...

[View in documentation](modeling_d_fine.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...# limitations under the License. import math from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_d_fine.py_docs.md)

### `decoder_activation_function`

Occurrences: 1

Context: ...ropout         self.activation_fn = ACT2FN[config.decoder_activation_function]         self.activation_dropout = config.activat...

[View in documentation](modeling_d_fine.py_docs.md)

### `decoder_attention_heads`

Occurrences: 3

Context: ...el = config.d_model         self.n_heads = config.decoder_attention_heads         self.n_levels = config.num_feature_levels...

[View in documentation](modeling_d_fine.py_docs.md)

### `decoder_attentions`

Occurrences: 5

Context: ...es: Optional[tuple[torch.FloatTensor]] = None     decoder_attentions: Optional[tuple[torch.FloatTensor]] = None     cr...

[View in documentation](modeling_d_fine.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(config.d_model, config.decoder_ffn_dim)         self.fc2 = nn.Linear(config.decoder_ffn_...

[View in documentation](modeling_d_fine.py_docs.md)

### `decoder_hidden_states`

Occurrences: 5

Context: ...ce_points: Optional[torch.FloatTensor] = None     decoder_hidden_states: Optional[tuple[torch.FloatTensor]] = None     de...

[View in documentation](modeling_d_fine.py_docs.md)

### `decoder_in_channels`

Occurrences: 6

Context: ...nnel_sizes         num_backbone_outs = len(config.decoder_in_channels)         encoder_input_proj_list = []         for...

[View in documentation](modeling_d_fine.py_docs.md)

### `decoder_input_proj`

Occurrences: 10

Context: ...      self.decoder = DFineDecoder(config)         decoder_input_proj = []         in_channels = config.decoder_in_chan...

[View in documentation](modeling_d_fine.py_docs.md)

### `decoder_input_proj_list`

Occurrences: 3

Context: ...ne_outs = len(config.decoder_in_channels)         decoder_input_proj_list = []         for _ in range(num_backbone_outs):  ...

[View in documentation](modeling_d_fine.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 5

Context: ...beds: Optional[torch.FloatTensor] = None,         decoder_inputs_embeds: Optional[torch.FloatTensor] = None,         labe...

[View in documentation](modeling_d_fine.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...ach = F.sigmoid(reference_points)          for i, decoder_layer in enumerate(self.layers):             ref_points...

[View in documentation](modeling_d_fine.py_docs.md)

### `decoder_layers`

Occurrences: 21

Context: ...`torch.FloatTensor` of shape `(batch_size, config.decoder_layers, num_queries, hidden_size)`):         Stacked int...

[View in documentation](modeling_d_fine.py_docs.md)

### `decoder_method`

Occurrences: 3

Context: ..._scale = config.decoder_offset_scale         self.decoder_method = config.decoder_method         self.n_points = c...

[View in documentation](modeling_d_fine.py_docs.md)

### `decoder_n_points`

Occurrences: 1

Context: ...fig.decoder_method         self.n_points = config.decoder_n_points          if isinstance(self.n_points, list):     ...

[View in documentation](modeling_d_fine.py_docs.md)

### `decoder_offset_scale`

Occurrences: 1

Context: ...feature_levels         self.offset_scale = config.decoder_offset_scale         self.decoder_method = config.decoder_meth...

[View in documentation](modeling_d_fine.py_docs.md)

### `decoder_outputs`

Occurrences: 11

Context: ..._points_unact.detach()          # decoder         decoder_outputs = self.decoder(             inputs_embeds=target,...

[View in documentation](modeling_d_fine.py_docs.md)

### `default_dtype`

Occurrences: 2

Context: ...(module.sampling_offsets.weight, 0.0)             default_dtype = torch.get_default_dtype()             thetas = ...

[View in documentation](modeling_d_fine.py_docs.md)

### `denoise_positive_idx`

Occurrences: 4

Context: ... = positive_gt_mask.squeeze(-1) * pad_gt_mask     denoise_positive_idx = torch.nonzero(positive_gt_mask)[:, 1]     denoi...

[View in documentation](modeling_d_fine.py_docs.md)

### `denoising_bbox_unact`

Occurrences: 4

Context: ...                 denoising_class,                 denoising_bbox_unact,                 attention_mask,                 ...

[View in documentation](modeling_d_fine.py_docs.md)

### `denoising_class`

Occurrences: 4

Context: ...labels is not None:             (                 denoising_class,                 denoising_bbox_unact,           ...

[View in documentation](modeling_d_fine.py_docs.md)

### `denoising_class_embed`

Occurrences: 4

Context: ...ght_embedding.weight)         if hasattr(module, "denoising_class_embed") and self.config.num_denoising > 0:             ...

[View in documentation](modeling_d_fine.py_docs.md)

### `denoising_meta_values`

Occurrences: 18

Context: ...ounding boxes coordinates in the first stage.     denoising_meta_values (`dict`):         Extra dictionary for the denois...

[View in documentation](modeling_d_fine.py_docs.md)

### `depth_mult`

Occurrences: 2

Context: ..._layer)             num_blocks = round(3 * config.depth_mult)             fpn_layer = DFineRepNCSPELAN4(config...

[View in documentation](modeling_d_fine.py_docs.md)

### `distance2bbox`

Occurrences: 2

Context: ...es = torch.cat(values, 0)     return values   def distance2bbox(points, distance: torch.Tensor, reg_scale: float)...

[View in documentation](modeling_d_fine.py_docs.md)

### `dn_num_group`

Occurrences: 1

Context: ..."dn_positive_idx": denoise_positive_idx,         "dn_num_group": num_groups_denoising_queries,         "dn_num_s...

[View in documentation](modeling_d_fine.py_docs.md)

### `dn_num_split`

Occurrences: 1

Context: ...um_group": num_groups_denoising_queries,         "dn_num_split": [num_denoising_queries, num_queries],     }    ...

[View in documentation](modeling_d_fine.py_docs.md)

### `dn_outputs`

Occurrences: 2

Context: ...   if value is not None             )             dn_outputs = tuple(value if value is not None else None for ...

[View in documentation](modeling_d_fine.py_docs.md)

### `dn_positive_idx`

Occurrences: 1

Context: ...torch.inf      denoising_meta_values = {         "dn_positive_idx": denoise_positive_idx,         "dn_num_group": n...

[View in documentation](modeling_d_fine.py_docs.md)

### `downsample_conv`

Occurrences: 2

Context: ...re_maps = [fpn_feature_maps[0]]         for idx, (downsample_conv, pan_block) in enumerate(zip(self.downsample_conv...

[View in documentation](modeling_d_fine.py_docs.md)

### `downsample_convs`

Occurrences: 3

Context: ...(fpn_layer)          # bottom-up pan         self.downsample_convs = nn.ModuleList()         self.pan_blocks = nn.Mo...

[View in documentation](modeling_d_fine.py_docs.md)

### `downsampled_feature_map`

Occurrences: 2

Context: ...ature_map = fpn_feature_maps[idx + 1]             downsampled_feature_map = downsample_conv(top_pan_feature_map)           ...

[View in documentation](modeling_d_fine.py_docs.md)

### `embed_dim`

Occurrences: 26

Context: ...     """      def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: fl...

[View in documentation](modeling_d_fine.py_docs.md)

### `enc_bbox_head`

Occurrences: 2

Context: ...r(config.d_model, config.num_labels)         self.enc_bbox_head = DFineMLPPredictionHead(config, config.d_model, ...

[View in documentation](modeling_d_fine.py_docs.md)

### `enc_ind`

Occurrences: 6

Context: ...elf.config.encoder_layers > 0:             for i, enc_ind in enumerate(self.encode_proj_layers):           ...

[View in documentation](modeling_d_fine.py_docs.md)

### `enc_output`

Occurrences: 2

Context: ...fig.d_model)          # encoder head         self.enc_output = nn.Sequential(             nn.Linear(config.d_m...

[View in documentation](modeling_d_fine.py_docs.md)

### `enc_outputs`

Occurrences: 2

Context: ...       )          if not return_dict:             enc_outputs = tuple(                 value                 fo...

[View in documentation](modeling_d_fine.py_docs.md)

### `enc_outputs_class`

Occurrences: 13

Context: ...nding boxes coordinates in the encoder stage.     enc_outputs_class (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_d_fine.py_docs.md)

### `enc_outputs_coord_logits`

Occurrences: 12

Context: ...ion (i.e.         foreground and background).     enc_outputs_coord_logits (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_d_fine.py_docs.md)

### `enc_score_head`

Occurrences: 4

Context: ...or_prob))             init.xavier_uniform_(module.enc_score_head.weight)             init.constant_(module.enc_sco...

[View in documentation](modeling_d_fine.py_docs.md)

### `enc_topk_bboxes`

Occurrences: 15

Context: ...ion (i.e.         foreground and background).     enc_topk_bboxes (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_d_fine.py_docs.md)

### `enc_topk_logits`

Occurrences: 15

Context: ... points sent through the Transformer decoder.     enc_topk_logits (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_d_fine.py_docs.md)

### `encode_proj_layers`

Occurrences: 4

Context: ...dden_dim = config.encoder_hidden_dim         self.encode_proj_layers = config.encode_proj_layers         self.position...

[View in documentation](modeling_d_fine.py_docs.md)

### `encoder_activation_function`

Occurrences: 1

Context: ...ropout         self.activation_fn = ACT2FN[config.encoder_activation_function]         self.activation_dropout = config.activat...

[View in documentation](modeling_d_fine.py_docs.md)

### `encoder_attention_mask`

Occurrences: 8

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_d_fine.py_docs.md)

### `encoder_attentions`

Occurrences: 5

Context: ...es: Optional[tuple[torch.FloatTensor]] = None     encoder_attentions: Optional[tuple[torch.FloatTensor]] = None     in...

[View in documentation](modeling_d_fine.py_docs.md)

### `encoder_attn`

Occurrences: 2

Context: ...attention module with d-fine version         self.encoder_attn = DFineMultiscaleDeformableAttention(config=confi...

[View in documentation](modeling_d_fine.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 2

Context: ...fc1 = nn.Linear(config.encoder_hidden_dim, config.encoder_ffn_dim)         self.fc2 = nn.Linear(config.encoder_ffn_...

[View in documentation](modeling_d_fine.py_docs.md)

### `encoder_hidden_dim`

Occurrences: 23

Context: ...                    nn.Conv2d(in_channels, config.encoder_hidden_dim, kernel_size=1, bias=False),                     ...

[View in documentation](modeling_d_fine.py_docs.md)

### `encoder_hidden_states`

Occurrences: 19

Context: ...r] = None,         reference_points=None,         encoder_hidden_states=None,         spatial_shapes=None,         spatia...

[View in documentation](modeling_d_fine.py_docs.md)

### `encoder_in_channels`

Occurrences: 1

Context: ...config = config         self.in_channels = config.encoder_in_channels         self.num_fpn_stages = len(self.in_channel...

[View in documentation](modeling_d_fine.py_docs.md)

### `encoder_input_proj`

Occurrences: 2

Context: ...im),                 )             )         self.encoder_input_proj = nn.ModuleList(encoder_input_proj_list)         ...

[View in documentation](modeling_d_fine.py_docs.md)

### `encoder_input_proj_list`

Occurrences: 3

Context: ...ne_outs = len(config.decoder_in_channels)         encoder_input_proj_list = []         for _ in range(num_backbone_outs):  ...

[View in documentation](modeling_d_fine.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 5

Context: ...ns: Optional[tuple[torch.FloatTensor]] = None     encoder_last_hidden_state: Optional[torch.FloatTensor] = None     encoder_h...

[View in documentation](modeling_d_fine.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ...([DFineEncoderLayer(config) for _ in range(config.encoder_layers)])      def forward(self, src, src_mask=None, pos...

[View in documentation](modeling_d_fine.py_docs.md)

### `encoder_outputs`

Occurrences: 21

Context: ..._mask: Optional[torch.LongTensor] = None,         encoder_outputs: Optional[torch.FloatTensor] = None,         inpu...

[View in documentation](modeling_d_fine.py_docs.md)

### `encoder_states`

Occurrences: 7

Context: ...t          hidden_states = inputs_embeds          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_d_fine.py_docs.md)

### `error_msgs`

Occurrences: 2

Context: ..._metadata, strict, missing_keys, unexpected_keys, error_msgs     ):         num_batches_tracked_key = prefix +...

[View in documentation](modeling_d_fine.py_docs.md)

### `eval_idx`

Occurrences: 12

Context: ...g):         super().__init__(config)         self.eval_idx = config.eval_idx if config.eval_idx >= 0 else co...

[View in documentation](modeling_d_fine.py_docs.md)

### `eval_size`

Occurrences: 3

Context: ...nfig.positional_encoding_temperature         self.eval_size = config.eval_size         self.out_channels = [s...

[View in documentation](modeling_d_fine.py_docs.md)

### `feat_strides`

Occurrences: 4

Context: ...ize[1] / s)]                 for s in self.config.feat_strides             ]         anchors = []         for le...

[View in documentation](modeling_d_fine.py_docs.md)

### `feature_map`

Occurrences: 4

Context: ...alues).feature_maps          out = []         for feature_map in features:             # downsample pixel_mask ...

[View in documentation](modeling_d_fine.py_docs.md)

### `feature_maps`

Occurrences: 1

Context: ... maps         features = self.model(pixel_values).feature_maps          out = []         for feature_map in feat...

[View in documentation](modeling_d_fine.py_docs.md)

### `file_utils`

Occurrences: 2

Context: ...*):                 Whether or not to return a [`~file_utils.ModelOutput`] instead of a plain tuple.         "...

[View in documentation](modeling_d_fine.py_docs.md)

### `final_layer_norm`

Occurrences: 5

Context: ...fig.decoder_ffn_dim, config.d_model)         self.final_layer_norm = nn.LayerNorm(config.d_model, eps=config.layer_n...

[View in documentation](modeling_d_fine.py_docs.md)

### `forward`

Occurrences: 22

Context: ...re = multi_scale_deformable_attention_v2      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modeling_d_fine.py_docs.md)

### `fpn_block`

Occurrences: 2

Context: ...idden_states[-1]]         for idx, (lateral_conv, fpn_block) in enumerate(zip(self.lateral_convs, self.fpn_bl...

[View in documentation](modeling_d_fine.py_docs.md)

### `fpn_blocks`

Occurrences: 3

Context: ...self.lateral_convs = nn.ModuleList()         self.fpn_blocks = nn.ModuleList()         for _ in range(len(self...

[View in documentation](modeling_d_fine.py_docs.md)

### `fpn_feature_map`

Occurrences: 2

Context: ...an_feature_map = pan_feature_maps[-1]             fpn_feature_map = fpn_feature_maps[idx + 1]             downsampl...

[View in documentation](modeling_d_fine.py_docs.md)

### `fpn_feature_maps`

Occurrences: 7

Context: ...states[enc_ind],)          # top-down FPN         fpn_feature_maps = [hidden_states[-1]]         for idx, (lateral_c...

[View in documentation](modeling_d_fine.py_docs.md)

### `fpn_layer`

Occurrences: 2

Context: ...blocks = round(3 * config.depth_mult)             fpn_layer = DFineRepNCSPELAN4(config, numb_blocks=num_block...

[View in documentation](modeling_d_fine.py_docs.md)

### `freeze_backbone`

Occurrences: 1

Context: ...coder(self):         return self.encoder      def freeze_backbone(self):         for param in self.backbone.paramet...

[View in documentation](modeling_d_fine.py_docs.md)

### `freeze_backbone_batch_norms`

Occurrences: 1

Context: ...ckbone = load_backbone(config)          if config.freeze_backbone_batch_norms:             # replace batch norm by frozen batch...

[View in documentation](modeling_d_fine.py_docs.md)

### `from`

Occurrences: 26

Context: ...#           This file was automatically generated from src/transformers/models/d_fine/modular_d_fine.py....

[View in documentation](modeling_d_fine.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("PekingU/DFine_r50vd")         >>> model = DFineM...

[View in documentation](modeling_d_fine.py_docs.md)

### `fused_feature_map`

Occurrences: 4

Context: ...ap, scale_factor=2.0, mode="nearest")             fused_feature_map = torch.concat([top_fpn_feature_map, backbone_fea...

[View in documentation](modeling_d_fine.py_docs.md)

### `gate_input`

Occurrences: 2

Context: ...en_states: torch.Tensor) -> torch.Tensor:         gate_input = torch.cat([second_residual, hidden_states], dim...

[View in documentation](modeling_d_fine.py_docs.md)

### `generate_anchors`

Occurrences: 4

Context: ...             self.anchors, self.valid_mask = self.generate_anchors(dtype=self.dtype)         num_backbone_outs = len...

[View in documentation](modeling_d_fine.py_docs.md)

### `get_contrastive_denoising_training_group`

Occurrences: 2

Context: ...end((feature_map, mask))         return out   def get_contrastive_denoising_training_group(     targets,     num_classes,     num_queries,  ...

[View in documentation](modeling_d_fine.py_docs.md)

### `get_default_dtype`

Occurrences: 1

Context: ...ts.weight, 0.0)             default_dtype = torch.get_default_dtype()             thetas = torch.arange(module.n_head...

[View in documentation](modeling_d_fine.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ...er_input_proj)          self.post_init()      def get_encoder(self):         return self.encoder      def freez...

[View in documentation](modeling_d_fine.py_docs.md)

### `grid_h`

Occurrences: 4

Context: ...orch_int(width), device=device).to(dtype)         grid_h = torch.arange(torch_int(height), device=device)....

[View in documentation](modeling_d_fine.py_docs.md)

### `grid_init`

Occurrences: 8

Context: ...ath.pi / module.n_heads             )             grid_init = torch.stack([thetas.cos(), thetas.sin()], -1)  ...

[View in documentation](modeling_d_fine.py_docs.md)

### `grid_sample`

Occurrences: 1

Context: ...t":             sampling_value_l_ = nn.functional.grid_sample(                 value_l_, sampling_grid_l_, mode...

[View in documentation](modeling_d_fine.py_docs.md)

### `grid_size`

Occurrences: 2

Context: ...  def generate_anchors(self, spatial_shapes=None, grid_size=0.05, device="cpu", dtype=torch.float32):        ...

[View in documentation](modeling_d_fine.py_docs.md)

### `grid_w`

Occurrences: 4

Context: ... device="cpu", dtype=torch.float32     ):         grid_w = torch.arange(torch_int(width), device=device).t...

[View in documentation](modeling_d_fine.py_docs.md)

### `grid_x`

Occurrences: 2

Context: ...in enumerate(spatial_shapes):             grid_y, grid_x = torch.meshgrid(                 torch.arange(en...

[View in documentation](modeling_d_fine.py_docs.md)

### `grid_xy`

Occurrences: 7

Context: ...         indexing="ij",             )             grid_xy = torch.stack([grid_x, grid_y], -1)             g...

[View in documentation](modeling_d_fine.py_docs.md)

### `grid_y`

Occurrences: 2

Context: ... width) in enumerate(spatial_shapes):             grid_y, grid_x = torch.meshgrid(                 torch.a...

[View in documentation](modeling_d_fine.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         if self.head_dim...

[View in documentation](modeling_d_fine.py_docs.md)

### `hidden_channels`

Occurrences: 10

Context: ...  activation = config.activation_function         hidden_channels = in_channels         self.conv1 = DFineConvNormL...

[View in documentation](modeling_d_fine.py_docs.md)

### `hidden_dim`

Occurrences: 11

Context: ...ault", ) -> Tensor:     batch_size, _, num_heads, hidden_dim = value.shape     _, num_queries, num_heads, num_...

[View in documentation](modeling_d_fine.py_docs.md)

### `hidden_dims`

Occurrences: 3

Context: ...__()         self.num_layers = num_layers         hidden_dims = [hidden_dim] * (num_layers - 1)         input_d...

[View in documentation](modeling_d_fine.py_docs.md)

### `hidden_expansion`

Occurrences: 1

Context: ...r_hidden_dim * 2         conv4_dim = round(config.hidden_expansion * config.encoder_hidden_dim // 2)         self.co...

[View in documentation](modeling_d_fine.py_docs.md)

### `hidden_size`

Occurrences: 20

Context: ...`(batch_size, config.decoder_layers, num_queries, hidden_size)`):         Stacked intermediate hidden states (o...

[View in documentation](modeling_d_fine.py_docs.md)

### `hidden_state`

Occurrences: 11

Context: ...else ACT2CLS[activation]()      def forward(self, hidden_state):         hidden_state = self.conv(hidden_state) ...

[View in documentation](modeling_d_fine.py_docs.md)

### `hidden_states`

Occurrences: 105

Context: ...ention_v2      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_d_fine.py_docs.md)

### `hidden_states_original`

Occurrences: 2

Context: ...  if position_embeddings is not None:             hidden_states_original = hidden_states             hidden_states = self....

[View in documentation](modeling_d_fine.py_docs.md)

### `https`

Occurrences: 6

Context: ...d by DFineFrozenBatchNorm2d as defined above.     https://github.com/lyuwenyu/RT-DETR/blob/main/DFine_pyt...

[View in documentation](modeling_d_fine.py_docs.md)

### `idx_block_end`

Occurrences: 4

Context: ...     idx_block_start = max_gt_num * 2 * i         idx_block_end = max_gt_num * 2 * (i + 1)         attn_mask[idx_...

[View in documentation](modeling_d_fine.py_docs.md)

### `idx_block_start`

Occurrences: 4

Context: ...i in range(num_groups_denoising_queries):         idx_block_start = max_gt_num * 2 * i         idx_block_end = max_...

[View in documentation](modeling_d_fine.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...(requests.get(url, stream=True).raw)          >>> image_processor = AutoImageProcessor.from_pretrained("PekingU/DFi...

[View in documentation](modeling_d_fine.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...rom ...activations import ACT2CLS, ACT2FN from ...image_transforms import center_to_corners_format, corners_to_cente...

[View in documentation](modeling_d_fine.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...   >>> import torch         >>> from transformers.image_utils import load_image         >>> from transformers i...

[View in documentation](modeling_d_fine.py_docs.md)

### `in_channels`

Occurrences: 21

Context: ...   for _ in range(num_backbone_outs):             in_channels = intermediate_channel_sizes[_]             encod...

[View in documentation](modeling_d_fine.py_docs.md)

### `in_dim`

Occurrences: 2

Context: ...im]         self.layers = nn.ModuleList(nn.Linear(in_dim, out_dim) for in_dim, out_dim in zip(input_dims, ...

[View in documentation](modeling_d_fine.py_docs.md)

### `init_reference_points`

Occurrences: 11

Context: ...ence points used for the first decoder layer.     init_reference_points (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_d_fine.py_docs.md)

### `initial_reference_points`

Occurrences: 21

Context: ...dicted corners of each layer of the decoder).     initial_reference_points (`torch.FloatTensor` of shape `(batch_size, confi...

[View in documentation](modeling_d_fine.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...s F from torch import Tensor, nn  from ... import initialization as init from ...activations import ACT2CLS, ACT2F...

[View in documentation](modeling_d_fine.py_docs.md)

### `initializer_bias_prior_prob`

Occurrences: 2

Context: ...bed:                     prior_prob = self.config.initializer_bias_prior_prob or 1 / (self.config.num_labels + 1)              ...

[View in documentation](modeling_d_fine.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_d_fine.py_docs.md)

### `input_dim`

Occurrences: 4

Context: ....py#L453      """      def __init__(self, config, input_dim, d_model, output_dim, num_layers):         super(...

[View in documentation](modeling_d_fine.py_docs.md)

### `input_dims`

Occurrences: 2

Context: ...en_dims = [hidden_dim] * (num_layers - 1)         input_dims = [input_dim] + hidden_dims         output_dims =...

[View in documentation](modeling_d_fine.py_docs.md)

### `input_features`

Occurrences: 8

Context: ...dim, 1, 1, activation=act)      def forward(self, input_features: torch.Tensor) -> torch.Tensor:         # Split i...

[View in documentation](modeling_d_fine.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ..."d_fine"     main_input_name = "pixel_values"     input_modalities = "image"     _no_split_modules = [r"DFineHybridE...

[View in documentation](modeling_d_fine.py_docs.md)

### `input_query_bbox`

Occurrences: 13

Context: ...ass queries with applied label noise.         - **input_query_bbox** (`torch.FloatTensor`) --           Bounding box...

[View in documentation](modeling_d_fine.py_docs.md)

### `input_query_class`

Occurrences: 12

Context: ... `tuple` comprising various elements:         - **input_query_class** (`torch.FloatTensor`) --           Class querie...

[View in documentation](modeling_d_fine.py_docs.md)

### `inputs_embeds`

Occurrences: 13

Context: ...,         reference_points: torch.Tensor,         inputs_embeds: torch.Tensor,         spatial_shapes,         le...

[View in documentation](modeling_d_fine.py_docs.md)

### `inter_ref_bbox`

Occurrences: 3

Context: ...t_detach) + pred_corners_undetach                 inter_ref_bbox = distance2bbox(                     ref_points_i...

[View in documentation](modeling_d_fine.py_docs.md)

### `intermediate_channel_sizes`

Occurrences: 4

Context: ...kbone)         self.model = backbone         self.intermediate_channel_sizes = self.model.channels      def forward(self, pixe...

[View in documentation](modeling_d_fine.py_docs.md)

### `intermediate_hidden_states`

Occurrences: 11

Context: ...ass DFineDecoderOutput(ModelOutput):     r"""     intermediate_hidden_states (`torch.FloatTensor` of shape `(batch_size, confi...

[View in documentation](modeling_d_fine.py_docs.md)

### `intermediate_logits`

Occurrences: 19

Context: ...states (output of each layer of the decoder).     intermediate_logits (`torch.FloatTensor` of shape `(batch_size, confi...

[View in documentation](modeling_d_fine.py_docs.md)

### `intermediate_predicted_corners`

Occurrences: 18

Context: ...ference points of each layer of the decoder).     intermediate_predicted_corners (`torch.FloatTensor` of shape `(batch_size, confi...

[View in documentation](modeling_d_fine.py_docs.md)

### `intermediate_reference_points`

Occurrences: 19

Context: ...logits (logits of each layer of the decoder).     intermediate_reference_points (`torch.FloatTensor` of shape `(batch_size, confi...

[View in documentation](modeling_d_fine.py_docs.md)

### `inverse_sigmoid`

Occurrences: 3

Context: ...: Optional[tuple[torch.FloatTensor]] = None   def inverse_sigmoid(x, eps=1e-5):     x = x.clamp(min=0, max=1)     x...

[View in documentation](modeling_d_fine.py_docs.md)

### `is_torchdynamo_compiling`

Occurrences: 2

Context: ...from ...utils import ModelOutput, auto_docstring, is_torchdynamo_compiling, torch_int from ...utils.backbone_utils import lo...

[View in documentation](modeling_d_fine.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ... self.scaling = self.head_dim**-0.5          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_d_fine.py_docs.md)

### `kernel_size`

Occurrences: 10

Context: ...nn.Conv2d(in_channels, config.encoder_hidden_dim, kernel_size=1, bias=False),                     nn.BatchNorm2...

[View in documentation](modeling_d_fine.py_docs.md)

### `key_states`

Occurrences: 5

Context: ...self.q_proj(hidden_states) * self.scaling         key_states = self._reshape(self.k_proj(hidden_states), -1, b...

[View in documentation](modeling_d_fine.py_docs.md)

### `known_bbox`

Occurrences: 4

Context: ...query_class)      if box_noise_scale > 0:         known_bbox = center_to_corners_format(input_query_bbox)     ...

[View in documentation](modeling_d_fine.py_docs.md)

### `label_noise_ratio`

Occurrences: 6

Context: ...  class_embed,     num_denoising_queries=100,     label_noise_ratio=0.5,     box_noise_scale=1.0, ):     """     Crea...

[View in documentation](modeling_d_fine.py_docs.md)

### `labels`

Occurrences: 17

Context: ...roup using ground-truth samples. It adds noise to labels and boxes.      Args:         targets (`list[dict...

[View in documentation](modeling_d_fine.py_docs.md)

### `last_hidden_state`

Occurrences: 14

Context: ...verage in the cross-attention heads.     """      last_hidden_state: Optional[torch.FloatTensor] = None     intermedi...

[View in documentation](modeling_d_fine.py_docs.md)

### `last_hidden_states`

Occurrences: 2

Context: ...       >>> outputs = model(**inputs)          >>> last_hidden_states = outputs.last_hidden_state         >>> list(last...

[View in documentation](modeling_d_fine.py_docs.md)

### `lateral_conv`

Occurrences: 2

Context: ...ture_maps = [hidden_states[-1]]         for idx, (lateral_conv, fpn_block) in enumerate(zip(self.lateral_convs, ...

[View in documentation](modeling_d_fine.py_docs.md)

### `lateral_convs`

Occurrences: 3

Context: ...oj_layers))])         # top-down fpn         self.lateral_convs = nn.ModuleList()         self.fpn_blocks = nn.Mo...

[View in documentation](modeling_d_fine.py_docs.md)

### `lateral_layer`

Occurrences: 2

Context: ...ge(len(self.in_channels) - 1, 0, -1):             lateral_layer = DFineConvNormLayer(config, self.encoder_hidden_...

[View in documentation](modeling_d_fine.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...er_norm = nn.LayerNorm(config.d_model, eps=config.layer_norm_eps)          # override the encoder attention module...

[View in documentation](modeling_d_fine.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...                pos_embed = None                  layer_outputs = self.encoder[i](                     src_flatte...

[View in documentation](modeling_d_fine.py_docs.md)

### `layer_scale`

Occurrences: 3

Context: ...       self.d_model = config.d_model         self.layer_scale = config.layer_scale         self.pre_bbox_head =...

[View in documentation](modeling_d_fine.py_docs.md)

### `learn_initial_query`

Occurrences: 3

Context: ...sattr(module, "weight_embedding") and self.config.learn_initial_query:             init.xavier_uniform_(module.weight_e...

[View in documentation](modeling_d_fine.py_docs.md)

### `left_values`

Occurrences: 2

Context: ...upper_bound1 + 1) ** (2 / (max_num_bins - 2))     left_values = [-((step) ** i) + 1 for i in range(max_num_bins...

[View in documentation](modeling_d_fine.py_docs.md)

### `level_id`

Occurrences: 5

Context: ...ist, dim=-2)     sampling_value_list = []     for level_id, (height, width) in enumerate(value_spatial_shape...

[View in documentation](modeling_d_fine.py_docs.md)

### `level_start_index`

Occurrences: 8

Context: ...al*):                 Spatial shapes.             level_start_index (`torch.LongTensor`, *optional*):                ...

[View in documentation](modeling_d_fine.py_docs.md)

### `load_backbone`

Occurrences: 2

Context: ...ng, torch_int from ...utils.backbone_utils import load_backbone from .configuration_d_fine import DFineConfig   d...

[View in documentation](modeling_d_fine.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...         >>> from transformers.image_utils import load_image         >>> from transformers import AutoImagePro...

[View in documentation](modeling_d_fine.py_docs.md)

### `local_metadata`

Occurrences: 2

Context: ...rom_state_dict(         self, state_dict, prefix, local_metadata, strict, missing_keys, unexpected_keys, error_msg...

[View in documentation](modeling_d_fine.py_docs.md)

### `logits`

Occurrences: 23

Context: ...onfig.num_labels)`):         Stacked intermediate logits (logits of each layer of the decoder).     interm...

[View in documentation](modeling_d_fine.py_docs.md)

### `loss_dict`

Occurrences: 7

Context: ...generalized         scale-invariant IoU loss.     loss_dict (`Dict`, *optional*):         A dictionary contai...

[View in documentation](modeling_d_fine.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...        loss, loss_dict, auxiliary_outputs = self.loss_function(                 logits,                 labels, ...

[View in documentation](modeling_d_fine.py_docs.md)

### `lqe_hidden_dim`

Occurrences: 1

Context: ...= DFineMLP(4 * (self.top_prob_values + 1), config.lqe_hidden_dim, 1, config.lqe_layers)      def forward(self, sco...

[View in documentation](modeling_d_fine.py_docs.md)

### `lqe_layers`

Occurrences: 3

Context: ...r([config.up]), requires_grad=False)         self.lqe_layers = nn.ModuleList([DFineLQE(config) for _ in range(...

[View in documentation](modeling_d_fine.py_docs.md)

### `lru_cache`

Occurrences: 1

Context: ...e to make it hashable and make sure             # lru_cache is working for generate_anchors()             spa...

[View in documentation](modeling_d_fine.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ... DFineConfig     base_model_prefix = "d_fine"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_d_fine.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...ntion_mask is not None:             value = value.masked_fill(~attention_mask[..., None], float(0))          sa...

[View in documentation](modeling_d_fine.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...os_like(attention_mask, dtype=attn_weights.dtype).masked_fill_(                     attention_mask, -torch.inf  ...

[View in documentation](modeling_d_fine.py_docs.md)

### `math`

Occurrences: 5

Context: ...sions and # limitations under the License. import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_d_fine.py_docs.md)

### `max_gt_num`

Occurrences: 11

Context: ...  device = targets[0]["class_labels"].device      max_gt_num = max(num_ground_truths)     if max_gt_num == 0: ...

[View in documentation](modeling_d_fine.py_docs.md)

### `max_num`

Occurrences: 1

Context: ...else num_groups_denoising_queries     # pad gt to max_num of a batch     batch_size = len(num_ground_truths...

[View in documentation](modeling_d_fine.py_docs.md)

### `max_num_bins`

Occurrences: 18

Context: ...on-uniform Weighting Function.      Args:         max_num_bins (int): Max number of the discrete bins. Default i...

[View in documentation](modeling_d_fine.py_docs.md)

### `memory_mask`

Occurrences: 1

Context: ...one,         encoder_attention_mask=None,         memory_mask=None,         output_attentions=None,         ret...

[View in documentation](modeling_d_fine.py_docs.md)

### `merged_features`

Occurrences: 4

Context: ...split_features.extend([branch1, branch2])         merged_features = torch.cat(split_features, 1)         merged_fea...

[View in documentation](modeling_d_fine.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ...self, state_dict, prefix, local_metadata, strict, missing_keys, unexpected_keys, error_msgs     ):         num_b...

[View in documentation](modeling_d_fine.py_docs.md)

### `modeling_d_fine_resnet`

Occurrences: 1

Context: ...le):     """     Convolutional backbone using the modeling_d_fine_resnet.py.      nn.BatchNorm2d layers are replaced by DF...

[View in documentation](modeling_d_fine.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._corners_format, corners_to_center_format from ...modeling_outputs import BaseModelOutput from ...modeling_utils imp...

[View in documentation](modeling_d_fine.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: .....modeling_outputs import BaseModelOutput from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_d_fine.py_docs.md)

### `modular_d_fine`

Occurrences: 2

Context: ...lly generated from src/transformers/models/d_fine/modular_d_fine.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_d_fine.py_docs.md)

### `ms_deformable_attn_core`

Occurrences: 2

Context: ...ar(self.d_model, self.total_points)          self.ms_deformable_attn_core = multi_scale_deformable_attention_v2      def fo...

[View in documentation](modeling_d_fine.py_docs.md)

### `multi_scale_deformable_attention_v2`

Occurrences: 2

Context: ...om .configuration_d_fine import DFineConfig   def multi_scale_deformable_attention_v2(     value: Tensor,     value_spatial_shapes: Ten...

[View in documentation](modeling_d_fine.py_docs.md)

### `n_heads`

Occurrences: 9

Context: ...       self.d_model = config.d_model         self.n_heads = config.decoder_attention_heads         self.n_l...

[View in documentation](modeling_d_fine.py_docs.md)

### `n_levels`

Occurrences: 4

Context: ...ads = config.decoder_attention_heads         self.n_levels = config.num_feature_levels         self.offset_s...

[View in documentation](modeling_d_fine.py_docs.md)

### `n_points`

Occurrences: 4

Context: ...coder_method = config.decoder_method         self.n_points = config.decoder_n_points          if isinstance(...

[View in documentation](modeling_d_fine.py_docs.md)

### `named_children`

Occurrences: 1

Context: ...input model     """     for name, module in model.named_children():         if isinstance(module, nn.BatchNorm2d):...

[View in documentation](modeling_d_fine.py_docs.md)

### `negative_gt_mask`

Occurrences: 7

Context: ...ng_queries])     # positive and negative mask     negative_gt_mask = torch.zeros([batch_size, max_gt_num * 2, 1], de...

[View in documentation](modeling_d_fine.py_docs.md)

### `new_fpn_feature_map`

Occurrences: 2

Context: ...re_map, backbone_feature_map], dim=1)             new_fpn_feature_map = fpn_block(fused_feature_map)             fpn_fe...

[View in documentation](modeling_d_fine.py_docs.md)

### `new_label`

Occurrences: 2

Context: ....5)         # randomly put a new one here         new_label = torch.randint_like(mask, 0, num_classes, dtype=...

[View in documentation](modeling_d_fine.py_docs.md)

### `new_module`

Occurrences: 6

Context: ...f isinstance(module, nn.BatchNorm2d):             new_module = DFineFrozenBatchNorm2d(module.num_features)    ...

[View in documentation](modeling_d_fine.py_docs.md)

### `new_pan_feature_map`

Occurrences: 2

Context: ...feature_map, fpn_feature_map], dim=1)             new_pan_feature_map = pan_block(fused_feature_map)             pan_fe...

[View in documentation](modeling_d_fine.py_docs.md)

### `new_reference_points`

Occurrences: 3

Context: ...s with inverse sigmoid refinement                 new_reference_points = F.sigmoid(self.pre_bbox_head(output[0]) + inver...

[View in documentation](modeling_d_fine.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...    level_start_index = torch.cat((spatial_shapes.new_zeros((1,)), spatial_shapes.prod(1).cumsum(0)[:-1]))   ...

[View in documentation](modeling_d_fine.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...HybridEncoder", r"DFineDecoderLayer"]      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_d_fine.py_docs.md)

### `normalize_before`

Occurrences: 6

Context: ...eConfig):         super().__init__()         self.normalize_before = config.normalize_before          # self-attenti...

[View in documentation](modeling_d_fine.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ....encoder_hidden_dim,             num_heads=config.num_attention_heads,             dropout=config.dropout,         )   ...

[View in documentation](modeling_d_fine.py_docs.md)

### `num_backbone_outs`

Occurrences: 7

Context: ... self.backbone.intermediate_channel_sizes         num_backbone_outs = len(config.decoder_in_channels)         encoder...

[View in documentation](modeling_d_fine.py_docs.md)

### `num_batches_tracked`

Occurrences: 1

Context: ...   ):         num_batches_tracked_key = prefix + "num_batches_tracked"         if num_batches_tracked_key in state_dict...

[View in documentation](modeling_d_fine.py_docs.md)

### `num_batches_tracked_key`

Occurrences: 3

Context: ..._keys, unexpected_keys, error_msgs     ):         num_batches_tracked_key = prefix + "num_batches_tracked"         if num_b...

[View in documentation](modeling_d_fine.py_docs.md)

### `num_blocks`

Occurrences: 8

Context: ...DFineConfig, in_channels: int, out_channels: int, num_blocks: int, expansion: float = 1.0     ):         super...

[View in documentation](modeling_d_fine.py_docs.md)

### `num_boxes`

Occurrences: 6

Context: ...points (`torch.Tensor`):             (batch_size, num_boxes, 4) or (num_boxes, 4) format, representing [x_cen...

[View in documentation](modeling_d_fine.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ... self.config.use_return_dict          batch_size, num_channels, height, width = pixel_values.shape         devic...

[View in documentation](modeling_d_fine.py_docs.md)

### `num_classes`

Occurrences: 6

Context: ...astive_denoising_training_group(     targets,     num_classes,     num_queries,     class_embed,     num_denois...

[View in documentation](modeling_d_fine.py_docs.md)

### `num_denoising`

Occurrences: 4

Context: ...(module, "denoising_class_embed") and self.config.num_denoising > 0:             init.xavier_uniform_(module.deno...

[View in documentation](modeling_d_fine.py_docs.md)

### `num_denoising_queries`

Occurrences: 11

Context: ...um_classes,     num_queries,     class_embed,     num_denoising_queries=100,     label_noise_ratio=0.5,     box_noise_sca...

[View in documentation](modeling_d_fine.py_docs.md)

### `num_feature_levels`

Occurrences: 11

Context: ...er_attention_heads         self.n_levels = config.num_feature_levels         self.offset_scale = config.decoder_offset...

[View in documentation](modeling_d_fine.py_docs.md)

### `num_features`

Occurrences: 1

Context: ...       new_module = DFineFrozenBatchNorm2d(module.num_features)              if module.weight.device != torch.de...

[View in documentation](modeling_d_fine.py_docs.md)

### `num_fpn_stages`

Occurrences: 2

Context: ...hannels = config.encoder_in_channels         self.num_fpn_stages = len(self.in_channels) - 1         self.feat_str...

[View in documentation](modeling_d_fine.py_docs.md)

### `num_ground_truths`

Occurrences: 5

Context: ... <= 0:         return None, None, None, None      num_ground_truths = [len(t["class_labels"]) for t in targets]     d...

[View in documentation](modeling_d_fine.py_docs.md)

### `num_groups_denoising_queries`

Occurrences: 12

Context: ... == 0:         return None, None, None, None      num_groups_denoising_queries = num_denoising_queries // max_gt_num     num_gro...

[View in documentation](modeling_d_fine.py_docs.md)

### `num_gt`

Occurrences: 5

Context: ...=device)      for i in range(batch_size):         num_gt = num_ground_truths[i]         if num_gt > 0:    ...

[View in documentation](modeling_d_fine.py_docs.md)

### `num_head`

Occurrences: 1

Context: ...elf.integral = DFineIntegral(config)         self.num_head = config.decoder_attention_heads         self.up ...

[View in documentation](modeling_d_fine.py_docs.md)

### `num_heads`

Occurrences: 40

Context: ...method="default", ) -> Tensor:     batch_size, _, num_heads, hidden_dim = value.shape     _, num_queries, num...

[View in documentation](modeling_d_fine.py_docs.md)

### `num_labels`

Occurrences: 14

Context: ...g.initializer_bias_prior_prob or 1 / (self.config.num_labels + 1)                     bias = float(-math.log((...

[View in documentation](modeling_d_fine.py_docs.md)

### `num_layers`

Occurrences: 12

Context: ...ad(config, 4, 2 * config.d_model, config.d_model, num_layers=2)          # hack implementation for iterative b...

[View in documentation](modeling_d_fine.py_docs.md)

### `num_levels`

Occurrences: 4

Context: ..._dim = value.shape     _, num_queries, num_heads, num_levels, num_points = sampling_locations.shape     value_...

[View in documentation](modeling_d_fine.py_docs.md)

### `num_points`

Occurrences: 8

Context: ....shape     _, num_queries, num_heads, num_levels, num_points = sampling_locations.shape     value_list = (    ...

[View in documentation](modeling_d_fine.py_docs.md)

### `num_points_list`

Occurrences: 16

Context: ...tions: Tensor,     attention_weights: Tensor,     num_points_list: list[int],     method="default", ) -> Tensor:   ...

[View in documentation](modeling_d_fine.py_docs.md)

### `num_points_scale`

Occurrences: 6

Context: ...   self.num_points_list = num_points_list         num_points_scale = [1 / n for n in self.num_points_list for _ in r...

[View in documentation](modeling_d_fine.py_docs.md)

### `num_pred`

Occurrences: 2

Context: ...(config.layer_scale * config.hidden_size)         num_pred = config.decoder_layers         self.class_embed ...

[View in documentation](modeling_d_fine.py_docs.md)

### `num_queries`

Occurrences: 48

Context: ...ze, _, num_heads, hidden_dim = value.shape     _, num_queries, num_heads, num_levels, num_points = sampling_loc...

[View in documentation](modeling_d_fine.py_docs.md)

### `numb_blocks`

Occurrences: 5

Context: ...t__(self, config: DFineConfig, act: str = "silu", numb_blocks: int = 3):         super().__init__()         con...

[View in documentation](modeling_d_fine.py_docs.md)

### `offset_normalizer`

Occurrences: 4

Context: ...  if reference_points.shape[-1] == 2:             offset_normalizer = torch.tensor(spatial_shapes)             offset...

[View in documentation](modeling_d_fine.py_docs.md)

### `offset_scale`

Occurrences: 2

Context: ...n_levels = config.num_feature_levels         self.offset_scale = config.decoder_offset_scale         self.decode...

[View in documentation](modeling_d_fine.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ... grid_xy[..., 1] /= height             wh = torch.ones_like(grid_xy) * grid_size * (2.0**level)             a...

[View in documentation](modeling_d_fine.py_docs.md)

### `out_channels`

Occurrences: 11

Context: ...g: DFineConfig,         in_channels: int,         out_channels: int,         kernel_size: int,         stride: i...

[View in documentation](modeling_d_fine.py_docs.md)

### `out_dim`

Occurrences: 2

Context: ...    self.layers = nn.ModuleList(nn.Linear(in_dim, out_dim) for in_dim, out_dim in zip(input_dims, output_di...

[View in documentation](modeling_d_fine.py_docs.md)

### `out_h`

Occurrences: 3

Context: ...grid_w.flatten()[..., None] @ omega[None]         out_h = grid_h.flatten()[..., None] @ omega[None]      ...

[View in documentation](modeling_d_fine.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_d_fine.py_docs.md)

### `out_strides`

Occurrences: 1

Context: ...idden_dim for _ in self.in_channels]         self.out_strides = self.feat_strides          # encoder transforme...

[View in documentation](modeling_d_fine.py_docs.md)

### `out_w`

Occurrences: 3

Context: ...      omega = 1.0 / (temperature**omega)          out_w = grid_w.flatten()[..., None] @ omega[None]      ...

[View in documentation](modeling_d_fine.py_docs.md)

### `output_attentions`

Occurrences: 55

Context: ...mbeddings: Optional[torch.Tensor] = None,         output_attentions: bool = False,     ) -> tuple[torch.Tensor, Optio...

[View in documentation](modeling_d_fine.py_docs.md)

### `output_detach`

Occurrences: 3

Context: ...()         initial_reference_points = ()          output_detach = pred_corners_undetach = 0          project = we...

[View in documentation](modeling_d_fine.py_docs.md)

### `output_dim`

Occurrences: 4

Context: ...   def __init__(self, config, input_dim, d_model, output_dim, num_layers):         super().__init__()         ...

[View in documentation](modeling_d_fine.py_docs.md)

### `output_dims`

Occurrences: 2

Context: ...   input_dims = [input_dim] + hidden_dims         output_dims = hidden_dims + [output_dim]         self.layers ...

[View in documentation](modeling_d_fine.py_docs.md)

### `output_hidden_states`

Occurrences: 35

Context: ...x=None,         spatial_shapes_list=None,         output_hidden_states=None,         encoder_attention_mask=None,       ...

[View in documentation](modeling_d_fine.py_docs.md)

### `output_memory`

Occurrences: 5

Context: ...o(source_flatten.dtype) * source_flatten          output_memory = self.enc_output(memory)          enc_outputs_cl...

[View in documentation](modeling_d_fine.py_docs.md)

### `outputs_class`

Occurrences: 5

Context: ...    self.post_init()      def _set_aux_loss(self, outputs_class, outputs_coord):         return [{"logits": a, "p...

[View in documentation](modeling_d_fine.py_docs.md)

### `outputs_coord`

Occurrences: 5

Context: ...nit()      def _set_aux_loss(self, outputs_class, outputs_coord):         return [{"logits": a, "pred_boxes": b} ...

[View in documentation](modeling_d_fine.py_docs.md)

### `pad_gt_mask`

Occurrences: 6

Context: ...s([batch_size, max_gt_num, 4], device=device)     pad_gt_mask = torch.zeros([batch_size, max_gt_num], dtype=tor...

[View in documentation](modeling_d_fine.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ...           config.num_labels + 1, config.d_model, padding_idx=config.num_labels             )          # decode...

[View in documentation](modeling_d_fine.py_docs.md)

### `padding_mode`

Occurrences: 1

Context: ...     value_l_, sampling_grid_l_, mode="bilinear", padding_mode="zeros", align_corners=False             )       ...

[View in documentation](modeling_d_fine.py_docs.md)

### `pan_block`

Occurrences: 2

Context: ...ature_maps[0]]         for idx, (downsample_conv, pan_block) in enumerate(zip(self.downsample_convs, self.pan...

[View in documentation](modeling_d_fine.py_docs.md)

### `pan_blocks`

Occurrences: 3

Context: ...f.downsample_convs = nn.ModuleList()         self.pan_blocks = nn.ModuleList()         for _ in range(len(self...

[View in documentation](modeling_d_fine.py_docs.md)

### `pan_feature_maps`

Occurrences: 5

Context: ...e_maps.reverse()          # bottom-up PAN         pan_feature_maps = [fpn_feature_maps[0]]         for idx, (downsam...

[View in documentation](modeling_d_fine.py_docs.md)

### `pixel_mask`

Occurrences: 10

Context: ...    def forward(self, pixel_values: torch.Tensor, pixel_mask: torch.Tensor):         # send pixel_values throu...

[View in documentation](modeling_d_fine.py_docs.md)

### `pixel_values`

Occurrences: 11

Context: ...se_model_prefix = "d_fine"     main_input_name = "pixel_values"     input_modalities = "image"     _no_split_mod...

[View in documentation](modeling_d_fine.py_docs.md)

### `pos_dim`

Occurrences: 3

Context: ... by 4 for 2D sin-cos position embedding")         pos_dim = embed_dim // 4         omega = torch.arange(pos...

[View in documentation](modeling_d_fine.py_docs.md)

### `pos_embed`

Occurrences: 6

Context: ...ers)])      def forward(self, src, src_mask=None, pos_embed=None, output_attentions: bool = False) -> torch.T...

[View in documentation](modeling_d_fine.py_docs.md)

### `position_embeddings`

Occurrences: 21

Context: ...   def with_pos_embed(self, tensor: torch.Tensor, position_embeddings: Optional[Tensor]):         return tensor if posi...

[View in documentation](modeling_d_fine.py_docs.md)

### `positional_encoding_temperature`

Occurrences: 3

Context: ...j_layers = config.encode_proj_layers         self.positional_encoding_temperature = config.positional_encoding_temperature         ...

[View in documentation](modeling_d_fine.py_docs.md)

### `positive_gt_mask`

Occurrences: 4

Context: ...sk.tile([1, num_groups_denoising_queries, 1])     positive_gt_mask = 1 - negative_gt_mask     # contrastive denoisin...

[View in documentation](modeling_d_fine.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      def forward(         self,         encoder...

[View in documentation](modeling_d_fine.py_docs.md)

### `post_process_object_detection`

Occurrences: 2

Context: ...ible padding). You can use [`~DFineImageProcessor.post_process_object_detection`] to retrieve the         unnormalized (absolute)...

[View in documentation](modeling_d_fine.py_docs.md)

### `pre_bbox_head`

Occurrences: 2

Context: ...elf.layer_scale = config.layer_scale         self.pre_bbox_head = DFineMLP(config.hidden_size, config.hidden_size...

[View in documentation](modeling_d_fine.py_docs.md)

### `pred_boxes`

Occurrences: 11

Context: ...logits (including no-object) for all queries.     pred_boxes (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_d_fine.py_docs.md)

### `pred_corners`

Occurrences: 18

Context: ...bins = config.max_num_bins      def forward(self, pred_corners: torch.Tensor, project: torch.Tensor) -> torch.Te...

[View in documentation](modeling_d_fine.py_docs.md)

### `pred_corners_undetach`

Occurrences: 3

Context: ...al_reference_points = ()          output_detach = pred_corners_undetach = 0          project = weighting_function(self.ma...

[View in documentation](modeling_d_fine.py_docs.md)

### `predicted_corners`

Occurrences: 3

Context: ...nce_points if return_dict else outputs[3]         predicted_corners = outputs.intermediate_predicted_corners if retur...

[View in documentation](modeling_d_fine.py_docs.md)

### `prediction`

Occurrences: 1

Context: ...a negative log-likehood (cross-entropy) for class prediction and a         bounding box loss. The latter is de...

[View in documentation](modeling_d_fine.py_docs.md)

### `prior_prob`

Occurrences: 6

Context: ... layer in module.class_embed:                     prior_prob = self.config.initializer_bias_prior_prob or 1 / ...

[View in documentation](modeling_d_fine.py_docs.md)

### `prob_topk`

Occurrences: 3

Context: ...ength, 4, self.max_num_bins + 1), dim=-1)         prob_topk, _ = prob.topk(self.top_prob_values, dim=-1)     ...

[View in documentation](modeling_d_fine.py_docs.md)

### `proj_feats`

Occurrences: 2

Context: ... self.backbone(pixel_values, pixel_mask)          proj_feats = [self.encoder_input_proj[level](source) for lev...

[View in documentation](modeling_d_fine.py_docs.md)

### `proj_shape`

Occurrences: 4

Context: ...hidden_states_original), -1, batch_size)          proj_shape = (batch_size * self.num_heads, -1, self.head_dim...

[View in documentation](modeling_d_fine.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import compile_compatible_method_lru_cache from ....

[View in documentation](modeling_d_fine.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_d_fine.py_docs.md)

### `quality_score`

Occurrences: 2

Context: ...topk.mean(dim=-1, keepdim=True)], dim=-1)         quality_score = self.reg_conf(stat.reshape(batch_size, length, ...

[View in documentation](modeling_d_fine.py_docs.md)

### `query_pos_embed`

Occurrences: 2

Context: ...nput = ref_points_detach.unsqueeze(2)             query_pos_embed = self.query_pos_head(ref_points_detach).clamp(mi...

[View in documentation](modeling_d_fine.py_docs.md)

### `query_pos_head`

Occurrences: 2

Context: ...yers - self.eval_idx - 1)]         )         self.query_pos_head = DFineMLPPredictionHead(config, 4, 2 * config.d_...

[View in documentation](modeling_d_fine.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...)          # get queries, keys and values         query_states = self.q_proj(hidden_states) * self.scaling      ...

[View in documentation](modeling_d_fine.py_docs.md)

### `rand_like`

Occurrences: 2

Context: ...   if label_noise_ratio > 0:         mask = torch.rand_like(input_query_class, dtype=torch.float) < (label_no...

[View in documentation](modeling_d_fine.py_docs.md)

### `rand_part`

Occurrences: 6

Context: ..._like(input_query_bbox, 0, 2) * 2.0 - 1.0         rand_part = torch.rand_like(input_query_bbox)         rand_...

[View in documentation](modeling_d_fine.py_docs.md)

### `rand_sign`

Occurrences: 2

Context: ..., 2:] * 0.5, [1, 1, 2]) * box_noise_scale         rand_sign = torch.randint_like(input_query_bbox, 0, 2) * 2....

[View in documentation](modeling_d_fine.py_docs.md)

### `randint_like`

Occurrences: 2

Context: ...omly put a new one here         new_label = torch.randint_like(mask, 0, num_classes, dtype=input_query_class.dty...

[View in documentation](modeling_d_fine.py_docs.md)

### `ref_points_detach`

Occurrences: 5

Context: ...lf.max_num_bins, self.up, self.reg_scale)         ref_points_detach = F.sigmoid(reference_points)          for i, dec...

[View in documentation](modeling_d_fine.py_docs.md)

### `ref_points_initial`

Occurrences: 3

Context: ...verse_sigmoid(ref_points_detach))                 ref_points_initial = new_reference_points.detach()              # Re...

[View in documentation](modeling_d_fine.py_docs.md)

### `ref_points_input`

Occurrences: 2

Context: ...oder_layer in enumerate(self.layers):             ref_points_input = ref_points_detach.unsqueeze(2)             quer...

[View in documentation](modeling_d_fine.py_docs.md)

### `reference_points`

Occurrences: 18

Context: ...tion_mask: Optional[torch.Tensor] = None,         reference_points=None,         encoder_hidden_states=None,        ...

[View in documentation](modeling_d_fine.py_docs.md)

### `reference_points_unact`

Occurrences: 5

Context: ....values, self.config.num_queries, dim=1)          reference_points_unact = enc_outputs_coord_logits.gather(             di...

[View in documentation](modeling_d_fine.py_docs.md)

### `reg_conf`

Occurrences: 4

Context: ...ule, DFineLQE):             init.constant_(module.reg_conf.layers[-1].bias, 0)             init.constant_(mo...

[View in documentation](modeling_d_fine.py_docs.md)

### `reg_scale`

Occurrences: 23

Context: ...ers[-1].bias, 0)              if hasattr(module, "reg_scale"):                 init.constant_(module.reg_scal...

[View in documentation](modeling_d_fine.py_docs.md)

### `register_buffer`

Occurrences: 5

Context: ...f.num_points_list for _ in range(n)]         self.register_buffer("num_points_scale", torch.tensor(num_points_scale...

[View in documentation](modeling_d_fine.py_docs.md)

### `replace_batch_norm`

Occurrences: 3

Context: ...ean * scale         return x * scale + bias   def replace_batch_norm(model):     r"""     Recursively replace all `tor...

[View in documentation](modeling_d_fine.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_d_fine.py_docs.md)

### `requires_grad`

Occurrences: 2

Context: ... = nn.Parameter(torch.tensor([config.reg_scale]), requires_grad=False)         self.max_num_bins = config.max_num...

[View in documentation](modeling_d_fine.py_docs.md)

### `requires_grad_`

Occurrences: 2

Context: ... in self.backbone.parameters():             param.requires_grad_(False)      def unfreeze_backbone(self):         ...

[View in documentation](modeling_d_fine.py_docs.md)

### `return_dict`

Occurrences: 37

Context: ...ask=None,         output_attentions=None,         return_dict=None,     ) -> DFineDecoderOutput:         r"""  ...

[View in documentation](modeling_d_fine.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...       >>> inputs = image_processor(images=image, return_tensors="pt")          >>> outputs = model(**inputs)     ...

[View in documentation](modeling_d_fine.py_docs.md)

### `right_values`

Occurrences: 2

Context: ...for i in range(max_num_bins // 2 - 1, 0, -1)]     right_values = [(step) ** i - 1 for i in range(1, max_num_bins...

[View in documentation](modeling_d_fine.py_docs.md)

### `running_mean`

Occurrences: 6

Context: ...s", torch.zeros(n))         self.register_buffer("running_mean", torch.zeros(n))         self.register_buffer("r...

[View in documentation](modeling_d_fine.py_docs.md)

### `running_var`

Occurrences: 6

Context: ...n", torch.zeros(n))         self.register_buffer("running_var", torch.ones(n))      def _load_from_state_dict( ...

[View in documentation](modeling_d_fine.py_docs.md)

### `sampling_coord`

Occurrences: 10

Context: ... )         elif method == "discrete":             sampling_coord = (sampling_grid_l_ * torch.tensor([[width, heigh...

[View in documentation](modeling_d_fine.py_docs.md)

### `sampling_coord_x`

Occurrences: 2

Context: ...rate clamping for x and y coordinates             sampling_coord_x = sampling_coord[..., 0].clamp(0, width - 1)     ...

[View in documentation](modeling_d_fine.py_docs.md)

### `sampling_coord_y`

Occurrences: 2

Context: ...ing_coord[..., 0].clamp(0, width - 1)             sampling_coord_y = sampling_coord[..., 1].clamp(0, height - 1)    ...

[View in documentation](modeling_d_fine.py_docs.md)

### `sampling_grid_l_`

Occurrences: 3

Context: ...ize*num_heads, num_queries, num_points, 2         sampling_grid_l_ = sampling_grids[level_id]         # batch_size*n...

[View in documentation](modeling_d_fine.py_docs.md)

### `sampling_grids`

Occurrences: 7

Context: ...80, 8, 12, 2]     if method == "default":         sampling_grids = 2 * sampling_locations - 1     elif method == "...

[View in documentation](modeling_d_fine.py_docs.md)

### `sampling_idx`

Occurrences: 2

Context: ...eries * num_points_list[level_id], 2)             sampling_idx = (                 torch.arange(sampling_coord.s...

[View in documentation](modeling_d_fine.py_docs.md)

### `sampling_locations`

Occurrences: 7

Context: ...ue: Tensor,     value_spatial_shapes: Tensor,     sampling_locations: Tensor,     attention_weights: Tensor,     num_p...

[View in documentation](modeling_d_fine.py_docs.md)

### `sampling_offsets`

Occurrences: 11

Context: ...dth in value_spatial_shapes], dim=-1)     )     # sampling_offsets [8, 480, 8, 12, 2]     if method == "default":   ...

[View in documentation](modeling_d_fine.py_docs.md)

### `sampling_value_l_`

Occurrences: 5

Context: ...oints         if method == "default":             sampling_value_l_ = nn.functional.grid_sample(                 valu...

[View in documentation](modeling_d_fine.py_docs.md)

### `sampling_value_list`

Occurrences: 3

Context: ...sampling_grids.split(num_points_list, dim=-2)     sampling_value_list = []     for level_id, (height, width) in enumera...

[View in documentation](modeling_d_fine.py_docs.md)

### `scale_factor`

Occurrences: 1

Context: ..._feature_map = F.interpolate(top_fpn_feature_map, scale_factor=2.0, mode="nearest")             fused_feature_ma...

[View in documentation](modeling_d_fine.py_docs.md)

### `scaled_dim`

Occurrences: 3

Context: ...x         self.model = DFineModel(config)         scaled_dim = round(config.layer_scale * config.hidden_size) ...

[View in documentation](modeling_d_fine.py_docs.md)

### `second_residual`

Occurrences: 3

Context: ...rm = nn.LayerNorm(d_model)      def forward(self, second_residual: torch.Tensor, hidden_states: torch.Tensor) -> to...

[View in documentation](modeling_d_fine.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ....__init__()         # self-attention         self.self_attn = DFineMultiheadAttention(             embed_dim=...

[View in documentation](modeling_d_fine.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 5

Context: ...dropout = config.activation_dropout          self.self_attn_layer_norm = nn.LayerNorm(config.d_model, eps=config.layer_n...

[View in documentation](modeling_d_fine.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...        # Self Attention         hidden_states_2, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_d_fine.py_docs.md)

### `seq_len`

Occurrences: 7

Context: ...as)      def _reshape(self, tensor: torch.Tensor, seq_len: int, batch_size: int):         return tensor.vie...

[View in documentation](modeling_d_fine.py_docs.md)

### `sequence_length`

Occurrences: 24

Context: ...ries, _ = hidden_states.shape         batch_size, sequence_length, _ = encoder_hidden_states.shape          if not ...

[View in documentation](modeling_d_fine.py_docs.md)

### `source_flatten`

Occurrences: 10

Context: ... # Prepare encoder inputs (by flattening)         source_flatten = []         spatial_shapes_list = []         spa...

[View in documentation](modeling_d_fine.py_docs.md)

### `source_len`

Occurrences: 11

Context: ..._states = value_states.view(*proj_shape)          source_len = key_states.size(1)          attn_weights = torc...

[View in documentation](modeling_d_fine.py_docs.md)

### `source_seq_len`

Occurrences: 1

Context: ..._len, seq_len] -> [batch_size, 1, target_seq_len, source_seq_len]             attention_mask = attention_mask.expa...

[View in documentation](modeling_d_fine.py_docs.md)

### `spatial_shapes`

Occurrences: 26

Context: ...None,         encoder_hidden_states=None,         spatial_shapes=None,         spatial_shapes_list=None,     ) -> ...

[View in documentation](modeling_d_fine.py_docs.md)

### `spatial_shapes_list`

Occurrences: 13

Context: ...states=None,         spatial_shapes=None,         spatial_shapes_list=None,     ) -> tuple[torch.Tensor, torch.Tensor]:...

[View in documentation](modeling_d_fine.py_docs.md)

### `spatial_shapes_tuple`

Occurrences: 2

Context: ...che is working for generate_anchors()             spatial_shapes_tuple = tuple(spatial_shapes_list)             anchors,...

[View in documentation](modeling_d_fine.py_docs.md)

### `split_features`

Occurrences: 4

Context: ...into two branches after first convolution         split_features = list(self.conv1(input_features).split((self.con...

[View in documentation](modeling_d_fine.py_docs.md)

### `src_flatten`

Occurrences: 4

Context: ...to [batch, height*width, channel]                 src_flatten = hidden_states[enc_ind].flatten(2).permute(0, 2,...

[View in documentation](modeling_d_fine.py_docs.md)

### `src_mask`

Occurrences: 2

Context: ...fig.encoder_layers)])      def forward(self, src, src_mask=None, pos_embed=None, output_attentions: bool = F...

[View in documentation](modeling_d_fine.py_docs.md)

### `stat_features`

Occurrences: 5

Context: ... self.act = ACT2CLS[act]()      def forward(self, stat_features: torch.Tensor) -> torch.Tensor:         for i, la...

[View in documentation](modeling_d_fine.py_docs.md)

### `state_dict`

Occurrences: 4

Context: ...n))      def _load_from_state_dict(         self, state_dict, prefix, local_metadata, strict, missing_keys, un...

[View in documentation](modeling_d_fine.py_docs.md)

### `target_len`

Occurrences: 16

Context: ...e: Batch x Time x Channel"""          batch_size, target_len, embed_dim = hidden_states.size()         # add p...

[View in documentation](modeling_d_fine.py_docs.md)

### `target_seq_len`

Occurrences: 1

Context: ...          # [seq_len, seq_len] -> [batch_size, 1, target_seq_len, source_seq_len]             attention_mask = att...

[View in documentation](modeling_d_fine.py_docs.md)

### `target_size`

Occurrences: 3

Context: ...query_class = class_embed(input_query_class)      target_size = num_denoising_queries + num_queries     attn_ma...

[View in documentation](modeling_d_fine.py_docs.md)

### `target_sizes`

Occurrences: 3

Context: ...l VOC format (xmin, ymin, xmax, ymax)         >>> target_sizes = torch.tensor([image.size[::-1]])         >>> re...

[View in documentation](modeling_d_fine.py_docs.md)

### `top_fpn_feature_map`

Occurrences: 7

Context: ...states[self.num_fpn_stages - idx - 1]             top_fpn_feature_map = fpn_feature_maps[-1]             # apply latera...

[View in documentation](modeling_d_fine.py_docs.md)

### `top_left_x`

Occurrences: 2

Context: ...eight]     """     reg_scale = abs(reg_scale)     top_left_x = points[..., 0] - (0.5 * reg_scale + distance[.....

[View in documentation](modeling_d_fine.py_docs.md)

### `top_left_y`

Occurrences: 2

Context: ...tance[..., 0]) * (points[..., 2] / reg_scale)     top_left_y = points[..., 1] - (0.5 * reg_scale + distance[.....

[View in documentation](modeling_d_fine.py_docs.md)

### `top_pan_feature_map`

Occurrences: 2

Context: ....downsample_convs, self.pan_blocks)):             top_pan_feature_map = pan_feature_maps[-1]             fpn_feature_ma...

[View in documentation](modeling_d_fine.py_docs.md)

### `top_prob_values`

Occurrences: 4

Context: ...eConfig):         super().__init__()         self.top_prob_values = config.top_prob_values         self.max_num_bin...

[View in documentation](modeling_d_fine.py_docs.md)

### `topk_ind`

Occurrences: 4

Context: ...nc_bbox_head(output_memory) + anchors          _, topk_ind = torch.topk(enc_outputs_class.max(-1).values, se...

[View in documentation](modeling_d_fine.py_docs.md)

### `torch`

Occurrences: 273

Context: ...s from typing import Any, Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_d_fine.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ... import Any, Optional, Union  import torch import torch.nn.functional as F from torch import Tensor, nn  from ... impor...

[View in documentation](modeling_d_fine.py_docs.md)

### `torch_int`

Occurrences: 4

Context: ...Output, auto_docstring, is_torchdynamo_compiling, torch_int from ...utils.backbone_utils import load_backbone...

[View in documentation](modeling_d_fine.py_docs.md)

### `torchvision.misc.ops`

Occurrences: 1

Context: ...affine parameters are fixed.      Copy-paste from torchvision.misc.ops with added eps before rqsrt, without which any ot...

[View in documentation](modeling_d_fine.py_docs.md)

### `total_points`

Occurrences: 3

Context: ...points_scale, dtype=torch.float32))          self.total_points = self.n_heads * sum(self.num_points_list)       ...

[View in documentation](modeling_d_fine.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...   This file was automatically generated from src/transformers/models/d_fine/modular_d_fine.py. #               ...

[View in documentation](modeling_d_fine.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...`python         >>> import torch         >>> from transformers.image_utils import load_image         >>> from transformers i...

[View in documentation](modeling_d_fine.py_docs.md)

### `tuple_outputs`

Occurrences: 2

Context: ...for value in [denoising_meta_values])             tuple_outputs = decoder_outputs + encoder_outputs + (init_refer...

[View in documentation](modeling_d_fine.py_docs.md)

### `two_stage`

Occurrences: 6

Context: ...ed when `config.with_box_refine=True` and `config.two_stage=True`):         Predicted bounding boxes scores w...

[View in documentation](modeling_d_fine.py_docs.md)

### `two_stage_num_proposals`

Occurrences: 3

Context: ...icted bounding boxes scores where the top `config.two_stage_num_proposals` scoring bounding boxes are         picked as reg...

[View in documentation](modeling_d_fine.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Any, Optional, Union  import torch import ...

[View in documentation](modeling_d_fine.py_docs.md)

### `unexpected_keys`

Occurrences: 2

Context: ...ct, prefix, local_metadata, strict, missing_keys, unexpected_keys, error_msgs     ):         num_batches_tracked_ke...

[View in documentation](modeling_d_fine.py_docs.md)

### `unfreeze_backbone`

Occurrences: 1

Context: ...             param.requires_grad_(False)      def unfreeze_backbone(self):         for param in self.backbone.paramet...

[View in documentation](modeling_d_fine.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if inputs_embeds is not None:           ...

[View in documentation](modeling_d_fine.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_d_fine.py_docs.md)

### `valid_mask`

Occurrences: 12

Context: ...ers=3)          # init encoder output anchors and valid_mask         if config.anchor_image_size:             ...

[View in documentation](modeling_d_fine.py_docs.md)

### `valid_ratios`

Occurrences: 3

Context: ...vel. In range `[0, sequence_length]`.             valid_ratios (`torch.FloatTensor` of shape `(batch_size, num_f...

[View in documentation](modeling_d_fine.py_docs.md)

### `value_l_`

Occurrences: 3

Context: ...size*num_heads, hidden_dim, height, width         value_l_ = value_list[level_id].reshape(batch_size * num_h...

[View in documentation](modeling_d_fine.py_docs.md)

### `value_list`

Occurrences: 2

Context: ...levels, num_points = sampling_locations.shape     value_list = (         value.permute(0, 2, 3, 1)         .fl...

[View in documentation](modeling_d_fine.py_docs.md)

### `value_spatial_shapes`

Occurrences: 3

Context: ...e_deformable_attention_v2(     value: Tensor,     value_spatial_shapes: Tensor,     sampling_locations: Tensor,     atte...

[View in documentation](modeling_d_fine.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...lf.k_proj(hidden_states), -1, batch_size)         value_states = self._reshape(self.v_proj(hidden_states_origina...

[View in documentation](modeling_d_fine.py_docs.md)

### `weight_embedding`

Occurrences: 4

Context: ....zeros_(module.bias)          if hasattr(module, "weight_embedding") and self.config.learn_initial_query:           ...

[View in documentation](modeling_d_fine.py_docs.md)

### `weighting_function`

Occurrences: 2

Context: ...lamp(min=eps)     return torch.log(x1 / x2)   def weighting_function(max_num_bins: int, up: torch.Tensor, reg_scale: i...

[View in documentation](modeling_d_fine.py_docs.md)

### `with_box_refine`

Occurrences: 6

Context: ...g.num_labels)`, *optional*, returned when `config.with_box_refine=True` and `config.two_stage=True`):         Predi...

[View in documentation](modeling_d_fine.py_docs.md)

### `with_pos_embed`

Occurrences: 2

Context: ...f.head_dim).transpose(1, 2).contiguous()      def with_pos_embed(self, tensor: torch.Tensor, position_embeddings: ...

[View in documentation](modeling_d_fine.py_docs.md)

### `x_center`

Occurrences: 2

Context: ...boxes, 4) or (num_boxes, 4) format, representing [x_center, y_center, width, height]         distance (`torc...

[View in documentation](modeling_d_fine.py_docs.md)

### `xavier_uniform_`

Occurrences: 4

Context: ...ior_prob) / prior_prob))                     init.xavier_uniform_(layer.weight)                     init.constant_(...

[View in documentation](modeling_d_fine.py_docs.md)

### `y_center`

Occurrences: 2

Context: ...or (num_boxes, 4) format, representing [x_center, y_center, width, height]         distance (`torch.Tensor`)...

[View in documentation](modeling_d_fine.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ...orch.bool:                 attention_mask = torch.zeros_like(attention_mask, dtype=attn_weights.dtype).masked_...

[View in documentation](modeling_d_fine.py_docs.md)

