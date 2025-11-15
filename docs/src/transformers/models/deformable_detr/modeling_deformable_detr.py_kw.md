# Keywords: modeling_deformable_detr.py

**File**: `src/transformers/models/deformable_detr/modeling_deformable_detr.py`
**Keywords extracted**: 380

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `AutoBackbone`

Occurrences: 2

Context: ... """     Convolutional backbone, using either the AutoBackbone API or one from the timm library.      nn.BatchNo...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `AutoImageProcessor`

Occurrences: 4

Context: ...   ```python         >>> from transformers import AutoImageProcessor, DeformableDetrModel         >>> from PIL import ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `BaseModelOutputWithCrossAttentions`

Occurrences: 1

Context: ...etrDecoder. This class adds two attributes to     BaseModelOutputWithCrossAttentions, namely:     - a stacked tensor of intermediate d...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `DeformableDetr`

Occurrences: 5

Context: ...tr.modeling_detr.DetrFrozenBatchNorm2d with Detr->DeformableDetr class DeformableDetrFrozenBatchNorm2d(nn.Module):...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `DeformableDetrConfig`

Occurrences: 11

Context: ...ckbone from .configuration_deformable_detr import DeformableDetrConfig   logger = logging.get_logger(__name__)   if is_t...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `DeformableDetrConvEncoder`

Occurrences: 3

Context: ...0:             replace_batch_norm(module)   class DeformableDetrConvEncoder(nn.Module):     """     Convolutional backbone, u...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `DeformableDetrConvModel`

Occurrences: 2

Context: ...etr.DetrConvModel with Detr->DeformableDetr class DeformableDetrConvModel(nn.Module):     """     This module adds 2D posit...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `DeformableDetrDecoder`

Occurrences: 3

Context: ...ustom_intro="""     Base class for outputs of the DeformableDetrDecoder. This class adds two attributes to     BaseModelO...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `DeformableDetrDecoderLayer`

Occurrences: 4

Context: ...= (attn_weights,)          return outputs   class DeformableDetrDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `DeformableDetrDecoderOutput`

Occurrences: 2

Context: ...of intermediate reference points.     """ ) class DeformableDetrDecoderOutput(ModelOutput):     r"""     intermediate_hidden_st...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `DeformableDetrEncoder`

Occurrences: 2

Context: ...         init.normal_(module.level_embed)   class DeformableDetrEncoder(DeformableDetrPreTrainedModel):     """     Trans...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `DeformableDetrEncoderLayer`

Occurrences: 4

Context: ...return attn_output, attn_weights_reshaped   class DeformableDetrEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `DeformableDetrForObjectDetection`

Occurrences: 5

Context: ...string(     custom_intro="""     Output type of [`DeformableDetrForObjectDetection`].     """ ) class DeformableDetrObjectDetectionO...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `DeformableDetrFrozenBatchNorm2d`

Occurrences: 4

Context: ...FrozenBatchNorm2d with Detr->DeformableDetr class DeformableDetrFrozenBatchNorm2d(nn.Module):     """     BatchNorm2d where the bat...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `DeformableDetrLearnedPositionEmbedding`

Occurrences: 3

Context: ....modeling_detr.DetrLearnedPositionEmbedding class DeformableDetrLearnedPositionEmbedding(nn.Module):     """     This module learns positi...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `DeformableDetrMLPPredictionHead`

Occurrences: 2

Context: ...ls.detr.modeling_detr.DetrMLPPredictionHead class DeformableDetrMLPPredictionHead(nn.Module):     """     Very simple multi-layer p...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `DeformableDetrModel`

Occurrences: 5

Context: ...without any specific head on top.     """ ) class DeformableDetrModel(DeformableDetrPreTrainedModel):     def __init__(...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `DeformableDetrModelOutput`

Occurrences: 3

Context: ...mable DETR encoder-decoder model.     """ ) class DeformableDetrModelOutput(ModelOutput):     r"""     init_reference_points ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `DeformableDetrMultiheadAttention`

Occurrences: 2

Context: ...         return output, attention_weights   class DeformableDetrMultiheadAttention(nn.Module):     """     Multi-headed attention fr...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `DeformableDetrMultiscaleDeformableAttention`

Occurrences: 5

Context: ...ng_type}")      return position_embedding   class DeformableDetrMultiscaleDeformableAttention(nn.Module):     """     Multiscale deformable att...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `DeformableDetrObjectDetectionOutput`

Occurrences: 3

Context: ...formableDetrForObjectDetection`].     """ ) class DeformableDetrObjectDetectionOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `DeformableDetrPreTrainedModel`

Occurrences: 6

Context: ...)          return outputs   @auto_docstring class DeformableDetrPreTrainedModel(PreTrainedModel):     config: DeformableDetrConfi...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `DeformableDetrProcessor`

Occurrences: 1

Context: ...garding         possible padding). You can use [`~DeformableDetrProcessor.post_process_object_detection`] to retrieve the  ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `DeformableDetrSinePositionEmbedding`

Occurrences: 2

Context: ...ture_map.dtype))          return out, pos   class DeformableDetrSinePositionEmbedding(nn.Module):     """     This is a more standard v...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `DetrConvEncoder`

Occurrences: 1

Context: ...opied from transformers.models.detr.modeling_detr.DetrConvEncoder.forward with Detr->DeformableDetr     def forward...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `DetrConvModel`

Occurrences: 1

Context: ...opied from transformers.models.detr.modeling_detr.DetrConvModel with Detr->DeformableDetr class DeformableDetrCon...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `DetrLearnedPositionEmbedding`

Occurrences: 1

Context: ...opied from transformers.models.detr.modeling_detr.DetrLearnedPositionEmbedding class DeformableDetrLearnedPositionEmbedding(nn.M...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `FloatTensor`

Occurrences: 91

Context: ...:     r"""     intermediate_hidden_states (`torch.FloatTensor` of shape `(batch_size, config.decoder_layers, nu...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ..._4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput f...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `GroupNorm`

Occurrences: 3

Context: ...model, kernel_size=1),                         nn.GroupNorm(32, config.d_model),                     )       ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 SenseTime and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `Image`

Occurrences: 4

Context: ..., DeformableDetrModel         >>> from PIL import Image         >>> import requests          >>> url = "h...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `LayerNorm`

Occurrences: 7

Context: ...         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropout = config.dro...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `LongTensor`

Occurrences: 12

Context: ...erence points.             spatial_shapes (`torch.LongTensor`, *optional*):                 Spatial shapes of ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `ModelOutput`

Occurrences: 6

Context: ..._utils import meshgrid from ...utils import (     ModelOutput,     auto_docstring,     is_timm_available,     l...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `ModuleList`

Occurrences: 7

Context: ...dropout = config.dropout         self.layers = nn.ModuleList([DeformableDetrEncoderLayer(config) for _ in rang...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `MultiScaleDeformableAttention`

Occurrences: 3

Context: ..._logger(__name__)   @use_kernel_forward_from_hub("MultiScaleDeformableAttention") class MultiScaleDeformableAttention(nn.Module):...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ort BaseModelOutput from ...modeling_utils import PreTrainedModel from ...pytorch_utils import meshgrid from ...uti...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Deformable DETR model."""  import math import war...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `SenseTime`

Occurrences: 5

Context: ...# coding=utf-8 # Copyright 2022 SenseTime and The HuggingFace Inc. team. All rights reserve...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `Tensor`

Occurrences: 35

Context: ...import torch.nn.functional as F from torch import Tensor, nn  from ... import initialization as init from ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `ValueError`

Occurrences: 15

Context: ...config.model_type         else:             raise ValueError("Either `backbone` or `backbone_config` should be...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `__init__`

Occurrences: 28

Context: ...snet[18,34,50,101] produce nans.     """      def __init__(self, n):         super().__init__()         self...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...ecoderLayer",     ]      @torch.no_grad()     def _init_weights(self, module):         std = self.config.init_std...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `_load_from_state_dict`

Occurrences: 2

Context: ...ter_buffer("running_var", torch.ones(n))      def _load_from_state_dict(         self, state_dict, prefix, local_metadata...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 2

Context: ..._from_hub from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `_shape`

Occurrences: 4

Context: ....Linear(embed_dim, embed_dim, bias=bias)      def _shape(self, tensor: torch.Tensor, seq_len: int, batch_s...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `activation_dropout`

Occurrences: 6

Context: ...= ACT2FN[config.activation_function]         self.activation_dropout = config.activation_dropout         self.fc1 = nn...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `activation_fn`

Occurrences: 4

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `activation_function`

Occurrences: 2

Context: ...ropout         self.activation_fn = ACT2FN[config.activation_function]         self.activation_dropout = config.activat...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `add_cross_attention`

Occurrences: 1

Context: ...eturned when `output_attentions=True` and `config.add_cross_attention=True` is passed or when `config.output_attentions...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `adds`

Occurrences: 2

Context: ... outputs of the DeformableDetrDecoder. This class adds two attributes to     BaseModelOutputWithCrossAtt...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...            padding_mode="zeros",                 align_corners=False,             )             sampling_value_l...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None         for i...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_cross_attentions = () if (output_attentions and encoder_hidden_sta...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...= inputs_embeds          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `as_tensor`

Occurrences: 1

Context: ..._embed_flatten, 1)         spatial_shapes = torch.as_tensor(spatial_shapes_list, dtype=torch.long, device=sou...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `as_two_stage`

Occurrences: 1

Context: ...nsor` of shape `(batch_size, num_queries, 4)` is `as_two_stage` else `(batch_size, num_queries, 2)` or , *option...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...coder_attention_heads,             dropout=config.attention_dropout,         )         self.dropout = config.dropout ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `attention_mask`

Occurrences: 27

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         encoder_h...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `attention_weights`

Occurrences: 13

Context: ...nsor,         sampling_locations: Tensor,         attention_weights: Tensor,         im2col_step: int,     ):        ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `attn_output`

Occurrences: 13

Context: ... p=self.dropout, training=self.training)          attn_output = torch.bmm(attn_probs, value_states)          if...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `attn_probs`

Occurrences: 2

Context: ...            attn_weights_reshaped = None          attn_probs = nn.functional.dropout(attn_weights, p=self.drop...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `attn_weights`

Occurrences: 17

Context: ...         source_len = key_states.size(1)          attn_weights = torch.bmm(query_states, key_states.transpose(1,...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `attn_weights_reshaped`

Occurrences: 4

Context: ...nd have to be reused in the following             attn_weights_reshaped = attn_weights.view(batch_size, self.num_heads, t...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `auto_docstring`

Occurrences: 9

Context: ...hgrid from ...utils import (     ModelOutput,     auto_docstring,     is_timm_available,     logging,     requires...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `auxiliary_loss`

Occurrences: 1

Context: ...when auxiliary losses are activated (i.e. `config.auxiliary_loss` is set to `True`)         and labels are provide...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `auxiliary_outputs`

Occurrences: 8

Context: ...ieve the         unnormalized bounding boxes.     auxiliary_outputs (`list[Dict]`, *optional*):         Optional, onl...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `backbone_config`

Occurrences: 3

Context: ..._model_type = config.backbone         elif config.backbone_config is not None:             backbone_model_type = co...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `backbone_kwargs`

Occurrences: 1

Context: ..., ["timm"])             kwargs = getattr(config, "backbone_kwargs", {})             kwargs = {} if kwargs is None e...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `backbone_model_type`

Occurrences: 4

Context: ...kbone else self.model.channels         )          backbone_model_type = None         if config.backbone is not None:   ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...  logging,     requires_backends, ) from ...utils.backbone_utils import load_backbone from .configuration_deformab...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...ainedModel):     config: DeformableDetrConfig     base_model_prefix = "model"     main_input_name = "pixel_values"   ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `batch_size`

Occurrences: 102

Context: ... Tensor,         im2col_step: int,     ):         batch_size, _, num_heads, hidden_dim = value.shape         _...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `bbox_embed`

Occurrences: 13

Context: ...nement and two-stage Deformable DETR         self.bbox_embed = None         self.class_embed = None          #...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `build_position_encoding`

Occurrences: 3

Context: ...opied from transformers.models.detr.modeling_detr.build_position_encoding with Detr->DeformableDetr def build_position_enco...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `center_x`

Occurrences: 1

Context: ...oxes coordinates for all queries, represented as (center_x, center_y, width, height). These         values a...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `center_y`

Occurrences: 1

Context: ...inates for all queries, represented as (center_x, center_y, width, height). These         values are normali...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `clamp_value`

Occurrences: 3

Context: ...torch.isnan(hidden_states).any():                 clamp_value = torch.finfo(hidden_states.dtype).max - 1000    ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `class_embed`

Occurrences: 11

Context: ... DETR         self.bbox_embed = None         self.class_embed = None          # Initialize weights and apply fi...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `class_labels`

Occurrences: 1

Context: ...ining at least the             following 2 keys: 'class_labels' and 'boxes' (the class labels and bounding boxes...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `column_embeddings`

Occurrences: 3

Context: ...gs = nn.Embedding(50, embedding_dim)         self.column_embeddings = nn.Embedding(50, embedding_dim)      def forwar...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `configuration_deformable_detr`

Occurrences: 1

Context: .....utils.backbone_utils import load_backbone from .configuration_deformable_detr import DeformableDetrConfig   logger = logging.ge...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `conv_encoder`

Occurrences: 6

Context: ...lutional encoder.     """      def __init__(self, conv_encoder, position_embedding):         super().__init__() ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `create_model`

Occurrences: 2

Context: ..._)   if is_timm_available():     from timm import create_model   logger = logging.get_logger(__name__)   @use_ke...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `cross_attentions`

Occurrences: 9

Context: ...ference points of each layer of the decoder).     cross_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `cross_attn_weights`

Occurrences: 3

Context: ... hidden_states          # Cross-Attention         cross_attn_weights = None         hidden_states, cross_attn_weights ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `custom_intro`

Occurrences: 5

Context: ...2).contiguous()   @dataclass @auto_docstring(     custom_intro="""     Base class for outputs of the DeformableD...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `d_model`

Occurrences: 39

Context: ...d_position_encoding(config):     n_steps = config.d_model // 2     if config.position_embedding_type == "si...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...port math import warnings from dataclasses import dataclass from typing import Any, Optional, Union  import t...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ... DETR model."""  import math import warnings from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `decoder_attention_heads`

Occurrences: 2

Context: ..._dim=self.embed_dim,             num_heads=config.decoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `decoder_attention_mask`

Occurrences: 6

Context: ..._mask: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.FloatTensor] = None,         enco...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `decoder_attentions`

Occurrences: 5

Context: ...es: Optional[tuple[torch.FloatTensor]] = None     decoder_attentions: Optional[tuple[torch.FloatTensor]] = None     cr...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.decoder_ffn_dim)         self.fc2 = nn.Linear(config.decoder_ffn_...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `decoder_hidden_states`

Occurrences: 5

Context: ...ce_points: Optional[torch.FloatTensor] = None     decoder_hidden_states: Optional[tuple[torch.FloatTensor]] = None     de...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 6

Context: ...beds: Optional[torch.FloatTensor] = None,         decoder_inputs_embeds: Optional[torch.FloatTensor] = None,         outp...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...ermediate_reference_points = ()          for idx, decoder_layer in enumerate(self.layers):             num_coordi...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `decoder_layers`

Occurrences: 10

Context: ...`torch.FloatTensor` of shape `(batch_size, config.decoder_layers, num_queries, hidden_size)`):         Stacked int...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `decoder_n_points`

Occurrences: 1

Context: ...oder_attention_heads,             n_points=config.decoder_n_points,         )         self.encoder_attn_layer_norm =...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `decoder_outputs`

Occurrences: 8

Context: ...init_reference_points = reference_points          decoder_outputs = self.decoder(             inputs_embeds=target,...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `default_dtype`

Occurrences: 2

Context: ...(module.sampling_offsets.weight, 0.0)             default_dtype = torch.get_default_dtype()             thetas = ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `delta_bbox`

Occurrences: 6

Context: ... coordinates (bbox regression branch)             delta_bbox = self.decoder.bbox_embed[-1](object_query_embedd...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `dict_outputs`

Occurrences: 2

Context: ...output              return tuple_outputs          dict_outputs = DeformableDetrObjectDetectionOutput(           ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `dim_per_head`

Occurrences: 5

Context: ...g.d_model} and {num_heads}"             )         dim_per_head = config.d_model // num_heads         # check if ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `dim_t`

Occurrences: 9

Context: ... (x_embed[:, :, -1:] + eps) * self.scale          dim_t = torch.arange(self.embedding_dim, dtype=pixel_va...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `disable_custom_kernels`

Occurrences: 2

Context: ...ear(config.d_model, config.d_model)          self.disable_custom_kernels = config.disable_custom_kernels      def with_pos...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `embed_dim`

Occurrences: 35

Context: ...:             raise ValueError(                 f"embed_dim (d_model) must be divisible by num_heads, but got...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `embedding_dim`

Occurrences: 8

Context: ...o work on images.     """      def __init__(self, embedding_dim=64, temperature=10000, normalize=False, scale=Non...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `enc_output`

Occurrences: 12

Context: ...))          if config.two_stage:             self.enc_output = nn.Linear(config.d_model, config.d_model)      ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `enc_output_norm`

Occurrences: 2

Context: ...(config.d_model, config.d_model)             self.enc_output_norm = nn.LayerNorm(config.d_model)             self.p...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `enc_outputs`

Occurrences: 2

Context: ...       )          if not return_dict:             enc_outputs = tuple(value for value in [enc_outputs_class, en...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `enc_outputs_class`

Occurrences: 12

Context: ...ference points of each layer of the decoder).     enc_outputs_class (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `enc_outputs_coord_logits`

Occurrences: 12

Context: ...ion (i.e.         foreground and background).     enc_outputs_coord_logits (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `encoded`

Occurrences: 1

Context: ...    """Generate the encoder output proposals from encoded enc_output.          Args:             enc_output...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...             config,             num_heads=config.encoder_attention_heads,             n_points=config.encoder_n_points,   ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `encoder_attention_mask`

Occurrences: 11

Context: ...None,         encoder_hidden_states=None,         encoder_attention_mask=None,         position_embeddings: Optional[torch...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `encoder_attentions`

Occurrences: 5

Context: ...es: Optional[tuple[torch.FloatTensor]] = None     encoder_attentions: Optional[tuple[torch.FloatTensor]] = None     en...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `encoder_attn`

Occurrences: 2

Context: ...embed_dim)         # cross-attention         self.encoder_attn = DeformableDetrMultiscaleDeformableAttention(   ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...s=config.decoder_n_points,         )         self.encoder_attn_layer_norm = nn.LayerNorm(self.embed_dim)         # feedforw...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.encoder_ffn_dim)         self.fc2 = nn.Linear(config.encoder_ffn_...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `encoder_hidden_states`

Occurrences: 19

Context: ...den_state: Optional[torch.FloatTensor] = None     encoder_hidden_states: Optional[tuple[torch.FloatTensor]] = None     en...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 5

Context: ...ns: Optional[tuple[torch.FloatTensor]] = None     encoder_last_hidden_state: Optional[torch.FloatTensor] = None     encoder_h...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ... () if output_attentions else None         for i, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of *config.encoder_layers* deformable attention layers. Each layer is a    ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `encoder_n_points`

Occurrences: 1

Context: ...oder_attention_heads,             n_points=config.encoder_n_points,         )         self.self_attn_layer_norm = nn...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `encoder_outputs`

Occurrences: 21

Context: ...mask: Optional[torch.FloatTensor] = None,         encoder_outputs: Optional[torch.FloatTensor] = None,         inpu...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `encoder_states`

Occurrences: 7

Context: ...lid_ratios, device=inputs_embeds.device)          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `error_msgs`

Occurrences: 2

Context: ..._metadata, strict, missing_keys, unexpected_keys, error_msgs     ):         num_batches_tracked_key = prefix +...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `feature_info`

Occurrences: 1

Context: ...rmediate_channel_sizes = (             self.model.feature_info.channels() if config.use_timm_backbone else self....

[View in documentation](modeling_deformable_detr.py_docs.md)

### `feature_map`

Occurrences: 8

Context: ...alues).feature_maps          out = []         for feature_map in features:             # downsample pixel_mask ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `feature_maps`

Occurrences: 1

Context: ...g.use_timm_backbone else self.model(pixel_values).feature_maps          out = []         for feature_map in feat...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `features_only`

Occurrences: 1

Context: ...d=config.use_pretrained_backbone,                 features_only=True,                 out_indices=out_indices,   ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `file_utils`

Occurrences: 2

Context: ...*):                 Whether or not to return a [`~file_utils.ModelOutput`] instead of a plain tuple.         "...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...fig.encoder_ffn_dim, self.embed_dim)         self.final_layer_norm = nn.LayerNorm(self.embed_dim)      def forward( ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `forward`

Occurrences: 17

Context: ...MultiScaleDeformableAttention(nn.Module):     def forward(         self,         value: Tensor,         val...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `freeze_backbone`

Occurrences: 1

Context: ...coder(self):         return self.encoder      def freeze_backbone(self):         for name, param in self.backbone.c...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `from`

Occurrences: 34

Context: ...mable DETR model."""  import math import warnings from dataclasses import dataclass from typing import A...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("SenseTime/deformable-detr")         >>> model = ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `gen_encoder_output_proposals`

Occurrences: 2

Context: ...)), dim=4).flatten(2)         return pos      def gen_encoder_output_proposals(self, enc_output, padding_mask, spatial_shapes): ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `get_default_dtype`

Occurrences: 1

Context: ...ts.weight, 0.0)             default_dtype = torch.get_default_dtype()             thetas = torch.arange(module.n_head...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ...ig.d_model, 2)          self.post_init()      def get_encoder(self):         return self.encoder      def freez...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `get_logger`

Occurrences: 2

Context: ...tr import DeformableDetrConfig   logger = logging.get_logger(__name__)   if is_timm_available():     from timm...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `get_proposal_pos_embed`

Occurrences: 2

Context: ..._height], -1)         return valid_ratio      def get_proposal_pos_embed(self, proposals):         """Get the position emb...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `get_reference_points`

Occurrences: 2

Context: ...      self.post_init()      @staticmethod     def get_reference_points(spatial_shapes, valid_ratios, device):         ""...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `get_valid_ratio`

Occurrences: 2

Context: ...:             param.requires_grad_(True)      def get_valid_ratio(self, mask, dtype=torch.float32):         """Get ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.gradient_checkpointing = False          self.dropout = config.dropout   ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `grid_init`

Occurrences: 6

Context: ...ath.pi / module.n_heads             )             grid_init = torch.stack([thetas.cos(), thetas.sin()], -1)  ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `grid_sample`

Occurrences: 1

Context: ...nts             sampling_value_l_ = nn.functional.grid_sample(                 value_l_,                 sampli...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `grid_x`

Occurrences: 2

Context: ...ask_flatten_[:, 0, :, 0], 1)              grid_y, grid_x = meshgrid(                 torch.linspace(      ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `grid_y`

Occurrences: 2

Context: ...h.sum(~mask_flatten_[:, 0, :, 0], 1)              grid_y, grid_x = meshgrid(                 torch.linspac...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         if self.head_dim...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `height_values`

Occurrences: 2

Context: ...arange(width, device=pixel_values.device)         height_values = torch.arange(height, device=pixel_values.device...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `hidden_dim`

Occurrences: 11

Context: ...ep: int,     ):         batch_size, _, num_heads, hidden_dim = value.shape         _, num_queries, num_heads, ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `hidden_size`

Occurrences: 18

Context: ...`(batch_size, config.decoder_layers, num_queries, hidden_size)`):         Stacked intermediate hidden states (o...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `hidden_states`

Occurrences: 113

Context: ...ce_points: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `hidden_states_original`

Occurrences: 2

Context: ...  if position_embeddings is not None:             hidden_states_original = hidden_states             hidden_states = self....

[View in documentation](modeling_deformable_detr.py_docs.md)

### `https`

Occurrences: 2

Context: ...# TODO: valid_ratios could be useless here. check https://github.com/fundamentalvision/Deformable-DETR/is...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...(requests.get(url, stream=True).raw)          >>> image_processor = AutoImageProcessor.from_pretrained("SenseTime/d...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `in_channels`

Occurrences: 4

Context: ...or _ in range(num_backbone_outs):                 in_channels = backbone.intermediate_channel_sizes[_]         ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `in_chans`

Occurrences: 2

Context: ...else (4,))             num_channels = kwargs.pop("in_chans", config.num_channels)             if config.dila...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `init_reference`

Occurrences: 2

Context: ...den_states if return_dict else outputs[2]         init_reference = outputs.init_reference_points if return_dict el...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `init_reference_points`

Occurrences: 12

Context: ...ormableDetrModelOutput(ModelOutput):     r"""     init_reference_points (`torch.FloatTensor` of shape  `(batch_size, num_...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `init_std`

Occurrences: 1

Context: ..._weights(self, module):         std = self.config.init_std          if isinstance(module, DeformableDetrLear...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...s F from torch import Tensor, nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_deformable_detr.py_docs.md)

### `input_dim`

Occurrences: 3

Context: ...r/models/detr.py      """      def __init__(self, input_dim, hidden_dim, output_dim, num_layers):         sup...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... "model"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `input_proj`

Occurrences: 5

Context: ...    in_channels = config.d_model             self.input_proj = nn.ModuleList(input_proj_list)         else:   ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `input_proj_list`

Occurrences: 4

Context: ...(backbone.intermediate_channel_sizes)             input_proj_list = []             for _ in range(num_backbone_outs...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `inputs_embeds`

Occurrences: 16

Context: ...ce_points      def forward(         self,         inputs_embeds=None,         attention_mask=None,         positi...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `inter_references`

Occurrences: 2

Context: ...nce_points if return_dict else outputs[0]         inter_references = outputs.intermediate_reference_points if return...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `intermediate_channel_sizes`

Occurrences: 4

Context: ...kbone)         self.model = backbone         self.intermediate_channel_sizes = (             self.model.feature_info.channels(...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `intermediate_hidden_states`

Occurrences: 12

Context: ...mableDetrDecoderOutput(ModelOutput):     r"""     intermediate_hidden_states (`torch.FloatTensor` of shape `(batch_size, confi...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `intermediate_reference_points`

Occurrences: 18

Context: ...states (output of each layer of the decoder).     intermediate_reference_points (`torch.FloatTensor` of shape `(batch_size, confi...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `inverse_sigmoid`

Occurrences: 4

Context: ..._logits: Optional[torch.FloatTensor] = None   def inverse_sigmoid(x, eps=1e-5):     x = x.clamp(min=0, max=1)     x...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `is_timm_available`

Occurrences: 2

Context: ...import (     ModelOutput,     auto_docstring,     is_timm_available,     logging,     requires_backends, ) from ...ut...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ... self.scaling = self.head_dim**-0.5          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `kernel_size`

Occurrences: 3

Context: ...           nn.Conv2d(in_channels, config.d_model, kernel_size=1),                         nn.GroupNorm(32, conf...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `key_states`

Occurrences: 5

Context: ...self.q_proj(hidden_states) * self.scaling         key_states = self._shape(self.k_proj(hidden_states), -1, bat...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `labels`

Occurrences: 9

Context: ...nsor` of shape `(1,)`, *optional*, returned when `labels` are provided)):         Total loss as a linear c...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `last_hidden_state`

Occurrences: 14

Context: ...verage in the cross-attention heads.     """      last_hidden_state: Optional[torch.FloatTensor] = None     intermedi...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `last_hidden_states`

Occurrences: 2

Context: ...       >>> outputs = model(**inputs)          >>> last_hidden_states = outputs.last_hidden_state         >>> list(last...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `layer_outputs`

Occurrences: 7

Context: ...s = encoder_states + (hidden_states,)             layer_outputs = encoder_layer(                 hidden_states,  ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `level_embed`

Occurrences: 4

Context: ...nce_points.bias, 0.0)         if hasattr(module, "level_embed"):             init.normal_(module.level_embed)  ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `level_id`

Occurrences: 3

Context: ... - 1         sampling_value_list = []         for level_id, (height, width) in enumerate(value_spatial_shape...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `level_start_index`

Occurrences: 24

Context: ...  value_spatial_shapes_list: list[tuple],         level_start_index: Tensor,         sampling_locations: Tensor,     ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `load_backbone`

Occurrences: 2

Context: ...s_backends, ) from ...utils.backbone_utils import load_backbone from .configuration_deformable_detr import Deform...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `local_metadata`

Occurrences: 2

Context: ...rom_state_dict(         self, state_dict, prefix, local_metadata, strict, missing_keys, unexpected_keys, error_msg...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `logits`

Occurrences: 12

Context: ...ng the individual losses. Useful for logging.     logits (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `loss_dict`

Occurrences: 7

Context: ...generalized         scale-invariant IoU loss.     loss_dict (`Dict`, *optional*):         A dictionary contai...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...        loss, loss_dict, auxiliary_outputs = self.loss_function(                 logits,                 labels, ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `lvl_pos_embed`

Occurrences: 2

Context: ... pos_embed.flatten(2).transpose(1, 2)             lvl_pos_embed = pos_embed + self.level_embed[level].view(1, 1, ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `lvl_pos_embed_flatten`

Occurrences: 6

Context: ...ce_flatten = []         mask_flatten = []         lvl_pos_embed_flatten = []         spatial_shapes_list = []         for...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...bleDetrConfig     base_model_prefix = "model"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `mask_flatten`

Occurrences: 8

Context: ...y flattening)         source_flatten = []         mask_flatten = []         lvl_pos_embed_flatten = []         s...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `mask_flatten_`

Occurrences: 3

Context: ... width) in enumerate(spatial_shapes):             mask_flatten_ = padding_mask[:, _cur : (_cur + height * width)]...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `masked_fill`

Occurrences: 5

Context: ...vert the attention_mask             value = value.masked_fill(~attention_mask[..., None], float(0))         val...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...os_like(attention_mask, dtype=attn_weights.dtype).masked_fill_(                     attention_mask, -torch.inf  ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `math`

Occurrences: 4

Context: ...nse. """PyTorch Deformable DETR model."""  import math import warnings from dataclasses import dataclass...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `meshgrid`

Occurrences: 3

Context: ...port PreTrainedModel from ...pytorch_utils import meshgrid from ...utils import (     ModelOutput,     auto_...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ...self, state_dict, prefix, local_metadata, strict, missing_keys, unexpected_keys, error_msgs     ):         num_b...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...     backbone_model_type = config.backbone_config.model_type         else:             raise ValueError("Eithe...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modelin...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `modeling_detr`

Occurrences: 7

Context: ...x1 / x2)   # Copied from transformers.models.detr.modeling_detr.DetrFrozenBatchNorm2d with Detr->DeformableDetr c...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...k_utils import _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput from ...modeling_utils imp...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: .....modeling_outputs import BaseModelOutput from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `n_heads`

Occurrences: 10

Context: ...n_levels = config.num_feature_levels         self.n_heads = num_heads         self.n_points = n_points     ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `n_levels`

Occurrences: 8

Context: ...       self.d_model = config.d_model         self.n_levels = config.num_feature_levels         self.n_heads ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `n_points`

Occurrences: 14

Context: ...lf, config: DeformableDetrConfig, num_heads: int, n_points: int):         super().__init__()          self.a...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `n_steps`

Occurrences: 3

Context: ...ableDetr def build_position_encoding(config):     n_steps = config.d_model // 2     if config.position_embe...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `named_children`

Occurrences: 1

Context: ...input model     """     for name, module in model.named_children():         if isinstance(module, nn.BatchNorm2d):...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `named_parameters`

Occurrences: 3

Context: ...pe:             for name, parameter in self.model.named_parameters():                 if config.use_timm_backbone:  ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `new_module`

Occurrences: 6

Context: ...f isinstance(module, nn.BatchNorm2d):             new_module = DeformableDetrFrozenBatchNorm2d(module.num_feat...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `new_reference_points`

Occurrences: 8

Context: ...     if num_coordinates == 4:                     new_reference_points = tmp + inverse_sigmoid(reference_points)        ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...    level_start_index = torch.cat((spatial_shapes.new_zeros((1,)), spatial_shapes.prod(1).cumsum(0)[:-1]))   ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...atch norm by frozen batch norm         with torch.no_grad():             replace_batch_norm(backbone)      ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `num_backbone_outs`

Occurrences: 3

Context: ...    if config.num_feature_levels > 1:             num_backbone_outs = len(backbone.intermediate_channel_sizes)       ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `num_batches_tracked`

Occurrences: 1

Context: ...   ):         num_batches_tracked_key = prefix + "num_batches_tracked"         if num_batches_tracked_key in state_dict...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `num_batches_tracked_key`

Occurrences: 3

Context: ..._keys, unexpected_keys, error_msgs     ):         num_batches_tracked_key = prefix + "num_batches_tracked"         if num_b...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...fig.num_feature_levels > 1 else (4,))             num_channels = kwargs.pop("in_chans", config.num_channels)    ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ....FloatTensor` of shape `(batch_size, num_queries, num_classes + 1)`):         Classification logits (including ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `num_coordinates`

Occurrences: 8

Context: ...m_queries, n_heads, n_levels, n_points, 2         num_coordinates = reference_points.shape[-1]         if num_coord...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `num_feature_levels`

Occurrences: 16

Context: ...s = kwargs.pop("out_indices", (2, 3, 4) if config.num_feature_levels > 1 else (4,))             num_channels = kwargs....

[View in documentation](modeling_deformable_detr.py_docs.md)

### `num_features`

Occurrences: 1

Context: ...w_module = DeformableDetrFrozenBatchNorm2d(module.num_features)              if module.weight.device != torch.de...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `num_heads`

Occurrences: 47

Context: ...  im2col_step: int,     ):         batch_size, _, num_heads, hidden_dim = value.shape         _, num_queries,...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `num_labels`

Occurrences: 3

Context: ...r` of shape `(batch_size, sequence_length, config.num_labels)`, *optional*, returned when `config.with_box_ref...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `num_layers`

Occurrences: 6

Context: ...__init__(self, input_dim, hidden_dim, output_dim, num_layers):         super().__init__()         self.num_lay...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `num_levels`

Occurrences: 5

Context: ... = value.shape         _, num_queries, num_heads, num_levels, num_points, _ = sampling_locations.shape        ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `num_points`

Occurrences: 9

Context: ...pe         _, num_queries, num_heads, num_levels, num_points, _ = sampling_locations.shape         value_list ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `num_pos_feats`

Occurrences: 3

Context: ... position embedding of the proposals."""          num_pos_feats = self.config.d_model // 2         temperature = ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `num_pred`

Occurrences: 3

Context: ...x_embed is for region proposal generation         num_pred = (config.decoder_layers + 1) if config.two_stage...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `num_queries`

Occurrences: 40

Context: ..._, num_heads, hidden_dim = value.shape         _, num_queries, num_heads, num_levels, num_points, _ = sampling_...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `object_query`

Occurrences: 9

Context: ...eature map and bbox prediction.                 - object_query (Tensor[batch_size, sequence_length, hidden_size]...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `object_query_embedding`

Occurrences: 3

Context: ...one         if self.config.two_stage:             object_query_embedding, output_proposals = self.gen_encoder_output_propo...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `offset_normalizer`

Occurrences: 2

Context: ...[-1]         if num_coordinates == 2:             offset_normalizer = torch.stack([spatial_shapes[..., 1], spatial_sh...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...) + 0.5) / scale             width_height = torch.ones_like(grid) * 0.05 * (2.0**level)             proposal ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `out_indices`

Occurrences: 4

Context: ... if kwargs is None else kwargs.copy()             out_indices = kwargs.pop("out_indices", (2, 3, 4) if config.n...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `output_attentions`

Occurrences: 49

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_attentions=True` and `config.add_cross_attention=True` is pa...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `output_dim`

Occurrences: 3

Context: ...""      def __init__(self, input_dim, hidden_dim, output_dim, num_layers):         super().__init__()         ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `output_hidden_states`

Occurrences: 30

Context: ...ios=None,         output_attentions=None,         output_hidden_states=None,         return_dict=None,     ):         r"...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `output_proj`

Occurrences: 4

Context: ...near(config.d_model, config.d_model)         self.output_proj = nn.Linear(config.d_model, config.d_model)      ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `output_proposals`

Occurrences: 14

Context: ...(without the need of a decoder)                 - output_proposals (Tensor[batch_size, sequence_length, 4]): Normali...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `output_proposals_valid`

Occurrences: 3

Context: ...utput_proposals = torch.cat(proposals, 1)         output_proposals_valid = ((output_proposals > 0.01) & (output_proposals ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `output_stride`

Occurrences: 2

Context: ...      if config.dilation:                 kwargs["output_stride"] = kwargs.get("output_stride", 16)             b...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `outputs_class`

Occurrences: 5

Context: ...eference = inverse_sigmoid(reference)             outputs_class = self.class_embed[level](hidden_states[:, level]...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `outputs_classes`

Occurrences: 3

Context: ...# class logits + predicted bounding boxes         outputs_classes = []         outputs_coords = []          for lev...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `outputs_coord`

Occurrences: 5

Context: ...or 2, but got {reference.shape[-1]}")             outputs_coord = outputs_coord_logits.sigmoid()             outp...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `outputs_coord_logits`

Occurrences: 3

Context: ...     if reference.shape[-1] == 4:                 outputs_coord_logits = delta_bbox + reference             elif referen...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `outputs_coords`

Occurrences: 3

Context: ...unding boxes         outputs_classes = []         outputs_coords = []          for level in range(hidden_states.sh...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...call, so it looses the flag             if module.padding_idx is not None and not getattr(module.weight, "_is_h...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `padding_mask`

Occurrences: 5

Context: ...ef gen_encoder_output_proposals(self, enc_output, padding_mask, spatial_shapes):         """Generate the encoder...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `padding_mode`

Occurrences: 1

Context: ...                 mode="bilinear",                 padding_mode="zeros",                 align_corners=False,    ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `pixel_mask`

Occurrences: 21

Context: ...    def forward(self, pixel_values: torch.Tensor, pixel_mask: torch.Tensor):         # send pixel_values throu...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `pixel_values`

Occurrences: 27

Context: ...d with Detr->DeformableDetr     def forward(self, pixel_values: torch.Tensor, pixel_mask: torch.Tensor):        ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `pos_embed`

Occurrences: 4

Context: ...hapes_list = []         for level, (source, mask, pos_embed) in enumerate(zip(sources, masks, position_embedd...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `pos_l`

Occurrences: 2

Context: ...  torch.bool                 )[0]                 pos_l = self.backbone.position_embedding(source, mask)....

[View in documentation](modeling_deformable_detr.py_docs.md)

### `pos_trans`

Occurrences: 2

Context: ...m = nn.LayerNorm(config.d_model)             self.pos_trans = nn.Linear(config.d_model * 2, config.d_model * ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `pos_trans_norm`

Occurrences: 2

Context: ...d_model * 2, config.d_model * 2)             self.pos_trans_norm = nn.LayerNorm(config.d_model * 2)         else: ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `pos_trans_out`

Occurrences: 2

Context: ...t_reference_points = reference_points             pos_trans_out = self.pos_trans_norm(self.pos_trans(self.get_pro...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `pos_x`

Occurrences: 5

Context: ...ding_mode="floor") / self.embedding_dim)          pos_x = x_embed[:, :, :, None] / dim_t         pos_y = ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `pos_y`

Occurrences: 5

Context: ...   pos_x = x_embed[:, :, :, None] / dim_t         pos_y = y_embed[:, :, :, None] / dim_t         pos_x = ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `position_embedding`

Occurrences: 8

Context: ...er.     """      def __init__(self, conv_encoder, position_embedding):         super().__init__()         self.conv_en...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `position_embedding_type`

Occurrences: 3

Context: ...:     n_steps = config.d_model // 2     if config.position_embedding_type == "sine":         # TODO find a better way of ex...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `position_embeddings`

Occurrences: 34

Context: ...   def with_pos_embed(self, tensor: torch.Tensor, position_embeddings: Optional[Tensor]):         return tensor if posi...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `position_embeddings_list`

Occurrences: 3

Context: ...    # which is a list of tuples         features, position_embeddings_list = self.backbone(pixel_values, pixel_mask)        ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      @staticmethod     def get_reference_points...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `post_process_object_detection`

Occurrences: 2

Context: ... padding). You can use [`~DeformableDetrProcessor.post_process_object_detection`] to retrieve the         unnormalized bounding b...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `pred_boxes`

Occurrences: 9

Context: ...logits (including no-object) for all queries.     pred_boxes (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `prediction`

Occurrences: 2

Context: ...a negative log-likehood (cross-entropy) for class prediction and a         bounding box loss. The latter is de...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `proj_shape`

Occurrences: 4

Context: ...hidden_states_original), -1, batch_size)          proj_shape = (batch_size * self.num_heads, -1, self.head_dim...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import meshgrid from ...utils import (     ModelO...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `query_embed`

Occurrences: 6

Context: ...posal_pos_embed(topk_coords_logits)))             query_embed, target = torch.split(pos_trans_out, num_channels...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `query_embeds`

Occurrences: 3

Context: ...t.append(pos_l)          # Create queries         query_embeds = None         if not self.config.two_stage:     ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `query_position_embeddings`

Occurrences: 2

Context: ...        if not config.two_stage:             self.query_position_embeddings = nn.Embedding(config.num_queries, config.d_model...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...)          # get queries, keys and values         query_states = self.q_proj(hidden_states) * self.scaling      ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `ref_x`

Occurrences: 4

Context: ... in enumerate(spatial_shapes):             ref_y, ref_x = meshgrid(                 torch.linspace(0.5, h...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `ref_y`

Occurrences: 4

Context: ... width) in enumerate(spatial_shapes):             ref_y, ref_x = meshgrid(                 torch.linspace...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `reference_points`

Occurrences: 47

Context: ...mbeddings: Optional[torch.Tensor] = None,         reference_points=None,         spatial_shapes=None,         spatia...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `reference_points_input`

Occurrences: 3

Context: ...         if num_coordinates == 4:                 reference_points_input = (                     reference_points[:, :, No...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `reference_points_list`

Occurrences: 3

Context: ...ries, num_feature_levels, 2)`         """         reference_points_list = []         for level, (height, width) in enumer...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `register_buffer`

Occurrences: 4

Context: ...self, n):         super().__init__()         self.register_buffer("weight", torch.ones(n))         self.register_bu...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `replace_batch_norm`

Occurrences: 4

Context: ...opied from transformers.models.detr.modeling_detr.replace_batch_norm with Detr->DeformableDetr def replace_batch_norm(...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `requests`

Occurrences: 4

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...ocstring,     is_timm_available,     logging,     requires_backends, ) from ...utils.backbone_utils import load_backb...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `requires_grad_`

Occurrences: 4

Context: ...4" not in name:                         parameter.requires_grad_(False)                 else:                     ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `return_dict`

Occurrences: 33

Context: ...=None,         output_hidden_states=None,         return_dict=None,     ):         r"""         Args:          ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...       >>> inputs = image_processor(images=image, return_tensors="pt")          >>> outputs = model(**inputs)     ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `rounding_mode`

Occurrences: 2

Context: ..._t = self.temperature ** (2 * torch.div(dim_t, 2, rounding_mode="floor") / self.embedding_dim)          pos_x = x...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `row_embeddings`

Occurrences: 3

Context: ...dim=256):         super().__init__()         self.row_embeddings = nn.Embedding(50, embedding_dim)         self.co...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `running_mean`

Occurrences: 6

Context: ...s", torch.zeros(n))         self.register_buffer("running_mean", torch.zeros(n))         self.register_buffer("r...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `running_var`

Occurrences: 6

Context: ...n", torch.zeros(n))         self.register_buffer("running_var", torch.ones(n))      def _load_from_state_dict( ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `sampling_grid_l_`

Occurrences: 2

Context: ...num_heads, num_queries, num_points, 2             sampling_grid_l_ = sampling_grids[:, :, :, level_id].transpose(1, ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `sampling_grids`

Occurrences: 2

Context: ...dth in value_spatial_shapes_list], dim=1)         sampling_grids = 2 * sampling_locations - 1         sampling_val...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `sampling_locations`

Occurrences: 6

Context: ...uple],         level_start_index: Tensor,         sampling_locations: Tensor,         attention_weights: Tensor,      ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `sampling_offsets`

Occurrences: 7

Context: ...ds         self.n_points = n_points          self.sampling_offsets = nn.Linear(config.d_model, num_heads * self.n_le...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `sampling_value_l_`

Occurrences: 2

Context: ..., hidden_dim, num_queries, num_points             sampling_value_l_ = nn.functional.grid_sample(                 valu...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `sampling_value_list`

Occurrences: 3

Context: ...mpling_grids = 2 * sampling_locations - 1         sampling_value_list = []         for level_id, (height, width) in enu...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `second_residual`

Occurrences: 2

Context: ...self.self_attn_layer_norm(hidden_states)          second_residual = hidden_states          # Cross-Attention       ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...     self.embed_dim = config.d_model         self.self_attn = DeformableDetrMultiscaleDeformableAttention(   ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ...s=config.encoder_n_points,         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropo...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...bias)      def _shape(self, tensor: torch.Tensor, seq_len: int, batch_size: int):         return tensor.vie...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `sequence_length`

Occurrences: 24

Context: ...or` of shape `(batch_size, config.decoder_layers, sequence_length, hidden_size)`):         Stacked intermediate ref...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `source_flatten`

Occurrences: 8

Context: ... # Prepare encoder inputs (by flattening)         source_flatten = []         mask_flatten = []         lvl_pos_em...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `source_len`

Occurrences: 10

Context: ..._states = value_states.view(*proj_shape)          source_len = key_states.size(1)          attn_weights = torc...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `source_seq_len`

Occurrences: 1

Context: ...size, seq_len] -> [batch_size, 1, target_seq_len, source_seq_len]             attention_mask = _prepare_4d_attenti...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `spatial_shape`

Occurrences: 2

Context: ...hannels, height, width = source.shape             spatial_shape = (height, width)             spatial_shapes_list...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `spatial_shapes`

Occurrences: 34

Context: ...r] = None,         reference_points=None,         spatial_shapes=None,         spatial_shapes_list=None,         l...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `spatial_shapes_list`

Occurrences: 23

Context: ...points=None,         spatial_shapes=None,         spatial_shapes_list=None,         level_start_index=None,         out...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `spatial_shapes_tuple`

Occurrences: 2

Context: ... p=self.dropout, training=self.training)          spatial_shapes_tuple = tuple(spatial_shapes_list)         reference_po...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `state_dict`

Occurrences: 4

Context: ...n))      def _load_from_state_dict(         self, state_dict, prefix, local_metadata, strict, missing_keys, un...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True     _no_split_modules = [         r"Deform...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `target_len`

Occurrences: 15

Context: ...e: Batch x Time x Channel"""          batch_size, target_len, embed_dim = hidden_states.size()         # add p...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `target_seq_len`

Occurrences: 1

Context: ...       # [batch_size, seq_len] -> [batch_size, 1, target_seq_len, source_seq_len]             attention_mask = _pr...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `target_sizes`

Occurrences: 3

Context: ...l VOC format (xmin, ymin, xmax, ymax)         >>> target_sizes = torch.tensor([image.size[::-1]])         >>> re...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `timm`

Occurrences: 4

Context: ...gger(__name__)   if is_timm_available():     from timm import create_model   logger = logging.get_logger...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `topk_coords_logits`

Occurrences: 5

Context: ...utputs_class[..., 0], topk, dim=1)[1]             topk_coords_logits = torch.gather(                 enc_outputs_coord...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `topk_proposals`

Occurrences: 2

Context: ...= self.config.two_stage_num_proposals             topk_proposals = torch.topk(enc_outputs_class[..., 0], topk, dim...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `torch`

Occurrences: 205

Context: ...s from typing import Any, Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ... import Any, Optional, Union  import torch import torch.nn.functional as F from torch import Tensor, nn  from ... impor...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `torchvision.misc.ops`

Occurrences: 1

Context: ...affine parameters are fixed.      Copy-paste from torchvision.misc.ops with added eps before rqsrt, without which any ot...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `total_elements`

Occurrences: 2

Context: ...e_length, _ = encoder_hidden_states.shape         total_elements = sum(height * width for height, width in spatial...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...ps)     return torch.log(x1 / x2)   # Copied from transformers.models.detr.modeling_detr.DetrFrozenBatchNorm2d w...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrConvEncoder.forward`

Occurrences: 1

Context: ...arameter.requires_grad_(False)      # Copied from transformers.models.detr.modeling_detr.DetrConvEncoder.forward with Detr->DeformableDetr     def forward(self, p...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrConvModel`

Occurrences: 1

Context: ...re_map, mask))         return out   # Copied from transformers.models.detr.modeling_detr.DetrConvModel with Detr->DeformableDetr class DeformableDetrCon...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrFrozenBatchNorm2d`

Occurrences: 1

Context: ...ps)     return torch.log(x1 / x2)   # Copied from transformers.models.detr.modeling_detr.DetrFrozenBatchNorm2d with Detr->DeformableDetr class DeformableDetrFro...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrLearnedPositionEmbedding`

Occurrences: 1

Context: ...te(0, 3, 1, 2)         return pos   # Copied from transformers.models.detr.modeling_detr.DetrLearnedPositionEmbedding class DeformableDetrLearnedPositionEmbedding(nn.M...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrMLPPredictionHead`

Occurrences: 1

Context: ...c_outputs_coord_logits,         )   # Copied from transformers.models.detr.modeling_detr.DetrMLPPredictionHead class DeformableDetrMLPPredictionHead(nn.Module):...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `transformers.models.detr.modeling_detr.build_position_encoding`

Occurrences: 1

Context: ...e[0], 1, 1, 1)         return pos   # Copied from transformers.models.detr.modeling_detr.build_position_encoding with Detr->DeformableDetr def build_position_enco...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `transformers.models.detr.modeling_detr.replace_batch_norm`

Occurrences: 1

Context: ...e         return x * scale + bias   # Copied from transformers.models.detr.modeling_detr.replace_batch_norm with Detr->DeformableDetr def replace_batch_norm(...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `tuple_outputs`

Occurrences: 4

Context: ...s_coord_logits] if value is not None)             tuple_outputs = (init_reference_points,) + decoder_outputs + en...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `two_stage`

Occurrences: 11

Context: ...ed when `config.with_box_refine=True` and `config.two_stage=True`):         Predicted bounding boxes scores w...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `two_stage_num_proposals`

Occurrences: 4

Context: ...icted bounding boxes scores where the top `config.two_stage_num_proposals` scoring bounding boxes are         picked as reg...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t warnings from dataclasses import dataclass from typing import Any, Optional, Union  import torch import ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `unexpected_keys`

Occurrences: 2

Context: ...ct, prefix, local_metadata, strict, missing_keys, unexpected_keys, error_msgs     ):         num_batches_tracked_ke...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `unfreeze_backbone`

Occurrences: 1

Context: ...             param.requires_grad_(False)      def unfreeze_backbone(self):         for name, param in self.backbone.c...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...vations import ACT2FN from ...integrations import use_kernel_forward_from_hub from ...modeling_attn_mask_utils import _prepare_...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 1

Context: ...onfig.backbone,                 pretrained=config.use_pretrained_backbone,                 features_only=True,             ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          hidden_states = inputs_embeds         hi...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `use_timm_backbone`

Occurrences: 4

Context: ...instead of the AutoBackbone API         if config.use_timm_backbone:             # We default to values which were pr...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `valid_height`

Occurrences: 4

Context: ...""          _, height, width = mask.shape         valid_height = torch.sum(mask[:, :, 0], 1)         valid_width...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `valid_ratio`

Occurrences: 2

Context: ...tio_width = valid_width.to(dtype) / width         valid_ratio = torch.stack([valid_ratio_width, valid_ratio_hei...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `valid_ratio_height`

Occurrences: 2

Context: ...valid_width = torch.sum(mask[:, 0, :], 1)         valid_ratio_height = valid_height.to(dtype) / height         valid_r...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `valid_ratio_width`

Occurrences: 2

Context: ..._height = valid_height.to(dtype) / height         valid_ratio_width = valid_width.to(dtype) / width         valid_rat...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `valid_ratios`

Occurrences: 23

Context: ...thod     def get_reference_points(spatial_shapes, valid_ratios, device):         """         Get reference point...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `valid_width`

Occurrences: 4

Context: ...alid_height = torch.sum(mask[:, :, 0], 1)         valid_width = torch.sum(mask[:, 0, :], 1)         valid_ratio...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `value_l_`

Occurrences: 2

Context: ...*num_heads, hidden_dim, height, width             value_l_ = (                 value_list[level_id]         ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `value_list`

Occurrences: 2

Context: ... num_points, _ = sampling_locations.shape         value_list = value.split([height * width for height, width i...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `value_proj`

Occurrences: 4

Context: ...um_heads * self.n_levels * n_points)         self.value_proj = nn.Linear(config.d_model, config.d_model)      ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `value_spatial_shapes`

Occurrences: 1

Context: ...ard(         self,         value: Tensor,         value_spatial_shapes: Tensor,         value_spatial_shapes_list: list[...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `value_spatial_shapes_list`

Occurrences: 3

Context: ...or,         value_spatial_shapes: Tensor,         value_spatial_shapes_list: list[tuple],         level_start_index: Tensor, ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...lf.k_proj(hidden_states), -1, batch_size)         value_states = self._shape(self.v_proj(hidden_states_original)...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...rch Deformable DETR model."""  import math import warnings from dataclasses import dataclass from typing imp...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `width_height`

Occurrences: 2

Context: ...atch_size, -1, -1, -1) + 0.5) / scale             width_height = torch.ones_like(grid) * 0.05 * (2.0**level)    ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `width_values`

Occurrences: 2

Context: ...  height, width = pixel_values.shape[-2:]         width_values = torch.arange(width, device=pixel_values.device)...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `with_box_refine`

Occurrences: 5

Context: ...g.num_labels)`, *optional*, returned when `config.with_box_refine=True` and `config.two_stage=True`):         Predi...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `with_pos_embed`

Occurrences: 4

Context: ..._kernels = config.disable_custom_kernels      def with_pos_embed(self, tensor: torch.Tensor, position_embeddings: ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `x_emb`

Occurrences: 2

Context: ...range(height, device=pixel_values.device)         x_emb = self.column_embeddings(width_values)         y_...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `x_embed`

Occurrences: 5

Context: ..._mask.cumsum(1, dtype=pixel_values.dtype)         x_embed = pixel_mask.cumsum(2, dtype=pixel_values.dtype) ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `xavier_uniform_`

Occurrences: 3

Context: ...ule.attention_weights.bias, 0.0)             init.xavier_uniform_(module.value_proj.weight)             init.consta...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `y_emb`

Occurrences: 2

Context: ...mb = self.column_embeddings(width_values)         y_emb = self.row_embeddings(height_values)         pos ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `y_embed`

Occurrences: 5

Context: ...aise ValueError("No pixel mask provided")         y_embed = pixel_mask.cumsum(1, dtype=pixel_values.dtype) ...

[View in documentation](modeling_deformable_detr.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...orch.bool:                 attention_mask = torch.zeros_like(attention_mask, dtype=attn_weights.dtype).masked_...

[View in documentation](modeling_deformable_detr.py_docs.md)

