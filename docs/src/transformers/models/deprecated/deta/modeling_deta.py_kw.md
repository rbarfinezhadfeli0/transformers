# Keywords: modeling_deta.py

**File**: `src/transformers/models/deprecated/deta/modeling_deta.py`
**Keywords extracted**: 538

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...nitialization as init from ....activations import ACT2FN from ....file_utils import (     ModelOutput,    ...

[View in documentation](modeling_deta.py_docs.md)

### `AutoImageProcessor`

Occurrences: 6

Context: ...             Pixel values can be obtained using [`AutoImageProcessor`]. See [`AutoImageProcessor.__call__`] for detail...

[View in documentation](modeling_deta.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...eckpointingLayer from ....modeling_outputs import BaseModelOutput from ....modeling_utils import PreTrainedModel fr...

[View in documentation](modeling_deta.py_docs.md)

### `BaseModelOutputWithCrossAttentions`

Occurrences: 1

Context: ...etaDecoder. This class adds two attributes to     BaseModelOutputWithCrossAttentions, namely:     - a stacked tensor of intermediate d...

[View in documentation](modeling_deta.py_docs.md)

### `DetaBackboneWithPositionalEncodings`

Occurrences: 3

Context: ...0:             replace_batch_norm(module)   class DetaBackboneWithPositionalEncodings(nn.Module):     """     Backbone model with posit...

[View in documentation](modeling_deta.py_docs.md)

### `DetaConfig`

Occurrences: 13

Context: ...ort load_backbone from .configuration_deta import DetaConfig   logger = logging.get_logger(__name__)   @use_ke...

[View in documentation](modeling_deta.py_docs.md)

### `DetaDecoder`

Occurrences: 3

Context: ...utput):     """     Base class for outputs of the DetaDecoder. This class adds two attributes to     BaseModelO...

[View in documentation](modeling_deta.py_docs.md)

### `DetaDecoderLayer`

Occurrences: 4

Context: ...= (attn_weights,)          return outputs   class DetaDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_deta.py_docs.md)

### `DetaDecoderOutput`

Occurrences: 2

Context: ...ozhang97/deta-swin-large-o365"   @dataclass class DetaDecoderOutput(ModelOutput):     """     Base class for outputs ...

[View in documentation](modeling_deta.py_docs.md)

### `DetaEncoder`

Occurrences: 2

Context: ...delOutput`] instead of a plain tuple. """   class DetaEncoder(DetaPreTrainedModel):     """     Transformer enc...

[View in documentation](modeling_deta.py_docs.md)

### `DetaEncoderLayer`

Occurrences: 4

Context: ...return attn_output, attn_weights_reshaped   class DetaEncoderLayer(nn.Module):     def __init__(self, config: DetaCo...

[View in documentation](modeling_deta.py_docs.md)

### `DetaForObjectDetection`

Occurrences: 6

Context: ...Output(ModelOutput):     """     Output type of [`DetaForObjectDetection`].      Args:         loss (`torch.FloatTensor` o...

[View in documentation](modeling_deta.py_docs.md)

### `DetaFrozenBatchNorm2d`

Occurrences: 4

Context: ...mp(min=eps)     return torch.log(x1 / x2)   class DetaFrozenBatchNorm2d(nn.Module):     """     BatchNorm2d where the bat...

[View in documentation](modeling_deta.py_docs.md)

### `DetaHungarianMatcher`

Occurrences: 3

Context: ...# First: create the matcher             matcher = DetaHungarianMatcher(                 class_cost=self.config.class_cos...

[View in documentation](modeling_deta.py_docs.md)

### `DetaLearnedPositionEmbedding`

Occurrences: 3

Context: ...3).permute(0, 3, 1, 2)         return pos   class DetaLearnedPositionEmbedding(nn.Module):     """     This module learns positi...

[View in documentation](modeling_deta.py_docs.md)

### `DetaLoss`

Occurrences: 2

Context: ..., "boxes", "cardinality"]             criterion = DetaLoss(                 matcher=matcher,                ...

[View in documentation](modeling_deta.py_docs.md)

### `DetaMLPPredictionHead`

Occurrences: 2

Context: ...del, config.num_labels)         self.bbox_embed = DetaMLPPredictionHead(             input_dim=config.d_model, hidden_dim...

[View in documentation](modeling_deta.py_docs.md)

### `DetaMatcher`

Occurrences: 3

Context: ...74d89b582/detectron2/modeling/matcher.py#L9 class DetaMatcher:     """     This class assigns to each predicted...

[View in documentation](modeling_deta.py_docs.md)

### `DetaModel`

Occurrences: 5

Context: ...n top.     """,     DETA_START_DOCSTRING, ) class DetaModel(DetaPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_deta.py_docs.md)

### `DetaModelOutput`

Occurrences: 4

Context: ...ple[torch.FloatTensor]] = None   @dataclass class DetaModelOutput(ModelOutput):     """     Base class for outputs ...

[View in documentation](modeling_deta.py_docs.md)

### `DetaMultiheadAttention`

Occurrences: 2

Context: ...         return output, attention_weights   class DetaMultiheadAttention(nn.Module):     """     Multi-headed attention fr...

[View in documentation](modeling_deta.py_docs.md)

### `DetaMultiscaleDeformableAttention`

Occurrences: 5

Context: ...eturn output.transpose(1, 2).contiguous()   class DetaMultiscaleDeformableAttention(nn.Module):     """     Multiscale deformable att...

[View in documentation](modeling_deta.py_docs.md)

### `DetaObjectDetectionOutput`

Occurrences: 4

Context: ...onal[torch.FloatTensor] = None   @dataclass class DetaObjectDetectionOutput(ModelOutput):     """     Output type of [`DetaFo...

[View in documentation](modeling_deta.py_docs.md)

### `DetaPreTrainedModel`

Occurrences: 6

Context: ...oss_attn_weights)          return outputs   class DetaPreTrainedModel(PreTrainedModel):     config: DetaConfig     base...

[View in documentation](modeling_deta.py_docs.md)

### `DetaProcessor`

Occurrences: 1

Context: ...ing             possible padding). You can use [`~DetaProcessor.post_process_object_detection`] to retrieve the  ...

[View in documentation](modeling_deta.py_docs.md)

### `DetaSinePositionEmbedding`

Occurrences: 2

Context: ...tion_embeddings)          return out, pos   class DetaSinePositionEmbedding(nn.Module):     """     This is a more standard v...

[View in documentation](modeling_deta.py_docs.md)

### `DetaStage1Assigner`

Occurrences: 2

Context: ...ign_first_stage:             self.stg1_assigner = DetaStage1Assigner()         if self.assign_second_stage:           ...

[View in documentation](modeling_deta.py_docs.md)

### `DetaStage2Assigner`

Occurrences: 2

Context: ...gn_second_stage:             self.stg2_assigner = DetaStage2Assigner(num_queries)      def loss_labels(self, outputs, ...

[View in documentation](modeling_deta.py_docs.md)

### `FloatTensor`

Occurrences: 127

Context: ...nts.      Args:         last_hidden_state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_s...

[View in documentation](modeling_deta.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...4d_attention_mask from ....modeling_layers import GradientCheckpointingLayer from ....modeling_outputs import BaseModelOutput ...

[View in documentation](modeling_deta.py_docs.md)

### `GroupNorm`

Occurrences: 3

Context: ...model, kernel_size=1),                         nn.GroupNorm(32, config.d_model),                     )       ...

[View in documentation](modeling_deta.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 SenseTime and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_deta.py_docs.md)

### `Image`

Occurrences: 4

Context: ...eProcessor, DetaModel         >>> from PIL import Image         >>> import requests          >>> url = "h...

[View in documentation](modeling_deta.py_docs.md)

### `KeyError`

Occurrences: 2

Context: ...    if "logits" not in outputs:             raise KeyError("No logits were found in the outputs")         so...

[View in documentation](modeling_deta.py_docs.md)

### `LayerNorm`

Occurrences: 8

Context: ...         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropout = config.dro...

[View in documentation](modeling_deta.py_docs.md)

### `LongTensor`

Occurrences: 13

Context: ...erence points.             spatial_shapes (`torch.LongTensor`, *optional*):                 Spatial shapes of ...

[View in documentation](modeling_deta.py_docs.md)

### `ModelOutput`

Occurrences: 7

Context: ...ns import ACT2FN from ....file_utils import (     ModelOutput,     add_start_docstrings,     add_start_docstrin...

[View in documentation](modeling_deta.py_docs.md)

### `ModuleList`

Occurrences: 8

Context: ... None   def _get_clones(module, N):     return nn.ModuleList([copy.deepcopy(module) for i in range(N)])   def ...

[View in documentation](modeling_deta.py_docs.md)

### `MultiScaleDeformableAttention`

Occurrences: 3

Context: ..._logger(__name__)   @use_kernel_forward_from_hub("MultiScaleDeformableAttention") class MultiScaleDeformableAttention(nn.Module):...

[View in documentation](modeling_deta.py_docs.md)

### `Optional`

Occurrences: 70

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch import torch.nn.functional a...

[View in documentation](modeling_deta.py_docs.md)

### `PartialState`

Occurrences: 3

Context: ...ccelerate_available():     from accelerate import PartialState     from accelerate.utils import reduce  if is_vi...

[View in documentation](modeling_deta.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ...rt BaseModelOutput from ....modeling_utils import PreTrainedModel from ....pytorch_utils import meshgrid from ....u...

[View in documentation](modeling_deta.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """PyTorch DETA model."""  import copy import math import wa...

[View in documentation](modeling_deta.py_docs.md)

### `ResNet`

Occurrences: 1

Context: ... feature maps of latter stages C_3 through C_5 in ResNet if `config.num_feature_levels > 1`, otherwise    ...

[View in documentation](modeling_deta.py_docs.md)

### `RetinaNet`

Occurrences: 1

Context: ...0.25, gamma: float = 2):     """     Loss used in RetinaNet for dense detection: https://huggingface.co/paper...

[View in documentation](modeling_deta.py_docs.md)

### `SenseTime`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 SenseTime and The HuggingFace Inc. team. All rights reserve...

[View in documentation](modeling_deta.py_docs.md)

### `Tensor`

Occurrences: 64

Context: ...import torch.nn.functional as F from torch import Tensor, nn  from .... import initialization as init from...

[View in documentation](modeling_deta.py_docs.md)

### `ValueError`

Occurrences: 22

Context: ...ot None and normalize is False:             raise ValueError("normalize should be True if scale is passed")   ...

[View in documentation](modeling_deta.py_docs.md)

### `__call__`

Occurrences: 2

Context: ... [`AutoImageProcessor`]. See [`AutoImageProcessor.__call__`] for details.          pixel_mask (`torch.LongTe...

[View in documentation](modeling_deta.py_docs.md)

### `__init__`

Occurrences: 35

Context: ...snet[18,34,50,101] produce nans.     """      def __init__(self, n):         super().__init__()         self...

[View in documentation](modeling_deta.py_docs.md)

### `_get_clones`

Occurrences: 3

Context: ...oposals: Optional[torch.FloatTensor] = None   def _get_clones(module, N):     return nn.ModuleList([copy.deepco...

[View in documentation](modeling_deta.py_docs.md)

### `_get_source_permutation_idx`

Occurrences: 3

Context: ...ce_logits = outputs["logits"]          idx = self._get_source_permutation_idx(indices)         target_classes_o = torch.cat([t[...

[View in documentation](modeling_deta.py_docs.md)

### `_get_target_permutation_idx`

Occurrences: 1

Context: ...s])         return batch_idx, source_idx      def _get_target_permutation_idx(self, indices):         # permute targets followi...

[View in documentation](modeling_deta.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module):         std = self.config.init_std...

[View in documentation](modeling_deta.py_docs.md)

### `_load_from_state_dict`

Occurrences: 2

Context: ...ter_buffer("running_var", torch.ones(n))      def _load_from_state_dict(         self, state_dict, prefix, local_metadata...

[View in documentation](modeling_deta.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 2

Context: ...from_hub from ....modeling_attn_mask_utils import _prepare_4d_attention_mask from ....modeling_layers import GradientCheckpoin...

[View in documentation](modeling_deta.py_docs.md)

### `_reset_parameters`

Occurrences: 3

Context: ...els = config.disable_custom_kernels          self._reset_parameters()      def _reset_parameters(self):         init....

[View in documentation](modeling_deta.py_docs.md)

### `_sample_proposals`

Occurrences: 2

Context: ...ity_matches=True)         self.k = max_k      def _sample_proposals(self, matched_idxs: torch.Tensor, matched_labels:...

[View in documentation](modeling_deta.py_docs.md)

### `_set_aux_loss`

Occurrences: 2

Context: ...inal processing         self.post_init()      def _set_aux_loss(self, outputs_class, outputs_coord):         aux_...

[View in documentation](modeling_deta.py_docs.md)

### `_shape`

Occurrences: 4

Context: ....Linear(embed_dim, embed_dim, bias=bias)      def _shape(self, tensor: torch.Tensor, seq_len: int, batch_s...

[View in documentation](modeling_deta.py_docs.md)

### `_subsample_labels`

Occurrences: 2

Context: ...allow_low_quality_matches=True         )      def _subsample_labels(self, label):         """         Randomly sample...

[View in documentation](modeling_deta.py_docs.md)

### `_upcast`

Occurrences: 2

Context: ...j, dtype=torch.int64)) for i, j in indices]   def _upcast(t: Tensor) -> Tensor:     # Protects from numeric...

[View in documentation](modeling_deta.py_docs.md)

### `accelerate`

Occurrences: 2

Context: ...iguous()   if is_accelerate_available():     from accelerate import PartialState     from accelerate.utils imp...

[View in documentation](modeling_deta.py_docs.md)

### `accelerate.utils`

Occurrences: 1

Context: ...     from accelerate import PartialState     from accelerate.utils import reduce  if is_vision_available():     from...

[View in documentation](modeling_deta.py_docs.md)

### `activation_dropout`

Occurrences: 6

Context: ...= ACT2FN[config.activation_function]         self.activation_dropout = config.activation_dropout         self.fc1 = nn...

[View in documentation](modeling_deta.py_docs.md)

### `activation_fn`

Occurrences: 4

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_deta.py_docs.md)

### `activation_function`

Occurrences: 2

Context: ...ropout         self.activation_fn = ACT2FN[config.activation_function]         self.activation_dropout = config.activat...

[View in documentation](modeling_deta.py_docs.md)

### `add_cross_attention`

Occurrences: 1

Context: ...eturned when `output_attentions=True` and `config.add_cross_attention=True` is passed or when `config.output_attentions...

[View in documentation](modeling_deta.py_docs.md)

### `add_start_docstrings`

Occurrences: 3

Context: ...from ....file_utils import (     ModelOutput,     add_start_docstrings,     add_start_docstrings_to_model_forward,     i...

[View in documentation](modeling_deta.py_docs.md)

### `add_start_docstrings_to_model_forward`

Occurrences: 3

Context: ... (     ModelOutput,     add_start_docstrings,     add_start_docstrings_to_model_forward,     is_scipy_available,     is_vision_available,...

[View in documentation](modeling_deta.py_docs.md)

### `adds`

Occurrences: 1

Context: ... class for outputs of the DetaDecoder. This class adds two attributes to     BaseModelOutputWithCrossAtt...

[View in documentation](modeling_deta.py_docs.md)

### `align_corners`

Occurrences: 2

Context: ...            padding_mode="zeros",                 align_corners=False,             )             sampling_value_l...

[View in documentation](modeling_deta.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None         for i...

[View in documentation](modeling_deta.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_cross_attentions = () if (output_attentions and encoder_hidden_sta...

[View in documentation](modeling_deta.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...= inputs_embeds          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_deta.py_docs.md)

### `all_pr_inds`

Occurrences: 2

Context: ...lf._subsample_labels(matched_labels)              all_pr_inds = torch.arange(len(anchors), device=matched_label...

[View in documentation](modeling_deta.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modeling_deta.py_docs.md)

### `allow_low_quality_matches`

Occurrences: 7

Context: ...self, thresholds: list[float], labels: list[int], allow_low_quality_matches: bool = False):         """         Args:        ...

[View in documentation](modeling_deta.py_docs.md)

### `alpha_t`

Occurrences: 2

Context: ... ((1 - p_t) ** gamma)      if alpha >= 0:         alpha_t = alpha * targets + (1 - alpha) * (1 - targets)  ...

[View in documentation](modeling_deta.py_docs.md)

### `anchor_matcher`

Occurrences: 2

Context: ...= t_low         self.t_high = t_high         self.anchor_matcher = DetaMatcher(             thresholds=[t_low, t_h...

[View in documentation](modeling_deta.py_docs.md)

### `as_tensor`

Occurrences: 5

Context: ..._embed_flatten, 1)         spatial_shapes = torch.as_tensor(spatial_shapes, dtype=torch.long, device=source_f...

[View in documentation](modeling_deta.py_docs.md)

### `as_tuple`

Occurrences: 3

Context: ...quality_foreach_gt[:, None]).nonzero(             as_tuple=True         )         # If an anchor was labeled...

[View in documentation](modeling_deta.py_docs.md)

### `as_two_stage`

Occurrences: 1

Context: ...nsor` of shape `(batch_size, num_queries, 4)` is `as_two_stage` else `(batch_size, num_queries, 2)` or , *option...

[View in documentation](modeling_deta.py_docs.md)

### `assign_first_stage`

Occurrences: 10

Context: ...ints = nn.Linear(config.d_model, 2)          self.assign_first_stage = config.assign_first_stage         self.two_stag...

[View in documentation](modeling_deta.py_docs.md)

### `assign_second_stage`

Occurrences: 8

Context: ...e=self.config.assign_first_stage,                 assign_second_stage=self.config.assign_second_stage,             )   ...

[View in documentation](modeling_deta.py_docs.md)

### `assigns`

Occurrences: 1

Context: ...r.py#L9 class DetaMatcher:     """     This class assigns to each predicted "element" (e.g., a box) a groun...

[View in documentation](modeling_deta.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...coder_attention_heads,             dropout=config.attention_dropout,         )         self.dropout = config.dropout ...

[View in documentation](modeling_deta.py_docs.md)

### `attention_mask`

Occurrences: 27

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         encoder_h...

[View in documentation](modeling_deta.py_docs.md)

### `attention_weights`

Occurrences: 17

Context: ...nsor,         sampling_locations: Tensor,         attention_weights: Tensor,         im2col_step: int,     ):        ...

[View in documentation](modeling_deta.py_docs.md)

### `attn_output`

Occurrences: 13

Context: ... p=self.dropout, training=self.training)          attn_output = torch.bmm(attn_probs, value_states)          if...

[View in documentation](modeling_deta.py_docs.md)

### `attn_probs`

Occurrences: 2

Context: ...            attn_weights_reshaped = None          attn_probs = nn.functional.dropout(attn_weights, p=self.drop...

[View in documentation](modeling_deta.py_docs.md)

### `attn_weights`

Occurrences: 17

Context: ...         source_len = key_states.size(1)          attn_weights = torch.bmm(query_states, key_states.transpose(1,...

[View in documentation](modeling_deta.py_docs.md)

### `attn_weights_reshaped`

Occurrences: 4

Context: ...nd have to be reused in the following             attn_weights_reshaped = attn_weights.view(batch_size, self.num_heads, t...

[View in documentation](modeling_deta.py_docs.md)

### `aux_loss`

Occurrences: 2

Context: ...loss(self, outputs_class, outputs_coord):         aux_loss = [             {"logits": logits, "pred_boxes": ...

[View in documentation](modeling_deta.py_docs.md)

### `aux_weight_dict`

Occurrences: 4

Context: ...   if self.config.auxiliary_loss:                 aux_weight_dict = {}                 for i in range(self.config.d...

[View in documentation](modeling_deta.py_docs.md)

### `auxiliary_loss`

Occurrences: 3

Context: ...when auxiliary losses are activated (i.e. `config.auxiliary_loss` is set to `True`)             and labels are pro...

[View in documentation](modeling_deta.py_docs.md)

### `auxiliary_outputs`

Occurrences: 16

Context: ...             unnormalized bounding boxes.         auxiliary_outputs (`list[Dict]`, *optional*):             Optional,...

[View in documentation](modeling_deta.py_docs.md)

### `backbone_config`

Occurrences: 1

Context: ...annels          # TODO fix this         if config.backbone_config.model_type == "resnet":             for name, par...

[View in documentation](modeling_deta.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...ilable, logging, requires_backends from ....utils.backbone_utils import load_backbone from .configuration_deta imp...

[View in documentation](modeling_deta.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel(PreTrainedModel):     config: DetaConfig     base_model_prefix = "model"     main_input_name = "pixel_values"   ...

[View in documentation](modeling_deta.py_docs.md)

### `batch_idx`

Occurrences: 4

Context: ...  # permute predictions following indices         batch_idx = torch.cat([torch.full_like(source, i) for i, (s...

[View in documentation](modeling_deta.py_docs.md)

### `batch_size`

Occurrences: 145

Context: ... Tensor,         im2col_step: int,     ):         batch_size, _, num_heads, hidden_dim = value.shape         _...

[View in documentation](modeling_deta.py_docs.md)

### `batch_size_per_image`

Occurrences: 4

Context: ...0  # number > 91 to filter out later         self.batch_size_per_image = num_queries         self.proposal_matcher = Det...

[View in documentation](modeling_deta.py_docs.md)

### `batched_nms`

Occurrences: 2

Context: ...vailable():     from torchvision.ops.boxes import batched_nms  if is_scipy_available():     from scipy.optimize...

[View in documentation](modeling_deta.py_docs.md)

### `bbox_cost`

Occurrences: 10

Context: ...               class_cost=self.config.class_cost, bbox_cost=self.config.bbox_cost, giou_cost=self.config.giou...

[View in documentation](modeling_deta.py_docs.md)

### `bbox_embed`

Occurrences: 21

Context: ...nement and two-stage Deformable DETR         self.bbox_embed = None         self.class_embed = None          #...

[View in documentation](modeling_deta.py_docs.md)

### `bbox_loss_coefficient`

Occurrences: 1

Context: ...ht_dict = {"loss_ce": 1, "loss_bbox": self.config.bbox_loss_coefficient}             weight_dict["loss_giou"] = self.conf...

[View in documentation](modeling_deta.py_docs.md)

### `bg_label`

Occurrences: 11

Context: ...nsor, num_samples: int, positive_fraction: float, bg_label: int):     """     Return `num_samples` (or fewer...

[View in documentation](modeling_deta.py_docs.md)

### `bias_value`

Occurrences: 2

Context: ...rs=3         )          prior_prob = 0.01         bias_value = -math.log((1 - prior_prob) / prior_prob)       ...

[View in documentation](modeling_deta.py_docs.md)

### `bin_targets`

Occurrences: 5

Context: ... enc_outputs = outputs["enc_outputs"]             bin_targets = copy.deepcopy(targets)             for bt in bi...

[View in documentation](modeling_deta.py_docs.md)

### `binary_cross_entropy_with_logits`

Occurrences: 1

Context: ...ob = inputs.sigmoid()     ce_loss = nn.functional.binary_cross_entropy_with_logits(inputs, targets, reduction="none")     # add modu...

[View in documentation](modeling_deta.py_docs.md)

### `bottom_right`

Occurrences: 2

Context: ...torch.min(boxes1[:, None, :2], boxes2[:, :2])     bottom_right = torch.max(boxes1[:, None, 2:], boxes2[:, 2:])  ...

[View in documentation](modeling_deta.py_docs.md)

### `box_area`

Occurrences: 3

Context: ... in (torch.int32, torch.int64) else t.int()   def box_area(boxes: Tensor) -> Tensor:     """     Computes th...

[View in documentation](modeling_deta.py_docs.md)

### `box_embed`

Occurrences: 2

Context: ...,                 }             )             for box_embed in self.bbox_embed:                 init.constant...

[View in documentation](modeling_deta.py_docs.md)

### `box_iou`

Occurrences: 4

Context: ... boxes[:, 0]) * (boxes[:, 3] - boxes[:, 1])   def box_iou(boxes1, boxes2):     area1 = box_area(boxes1)    ...

[View in documentation](modeling_deta.py_docs.md)

### `build_position_encoding`

Occurrences: 2

Context: ...s_grad_(False)          self.position_embedding = build_position_encoding(config)      def forward(self, pixel_values: torc...

[View in documentation](modeling_deta.py_docs.md)

### `card_err`

Occurrences: 2

Context: ...rgmax(-1) != logits.shape[-1] - 1).sum(1)         card_err = nn.functional.l1_loss(card_pred.float(), target...

[View in documentation](modeling_deta.py_docs.md)

### `card_pred`

Occurrences: 2

Context: ...NOT "no-object" (which is the last class)         card_pred = (logits.argmax(-1) != logits.shape[-1] - 1).sum...

[View in documentation](modeling_deta.py_docs.md)

### `cardinality_error`

Occurrences: 1

Context: ...oat(), target_lengths.float())         losses = {"cardinality_error": card_err}         return losses      def loss_b...

[View in documentation](modeling_deta.py_docs.md)

### `ce_loss`

Occurrences: 2

Context: ...ss tensor     """     prob = inputs.sigmoid()     ce_loss = nn.functional.binary_cross_entropy_with_logits(...

[View in documentation](modeling_deta.py_docs.md)

### `center_to_corners_format`

Occurrences: 10

Context: ...():     from transformers.image_transforms import center_to_corners_format  if is_torchvision_available():     from torchvis...

[View in documentation](modeling_deta.py_docs.md)

### `center_x`

Occurrences: 2

Context: ...oxes coordinates for all queries, represented as (center_x, center_y, width, height). These             valu...

[View in documentation](modeling_deta.py_docs.md)

### `center_y`

Occurrences: 2

Context: ...inates for all queries, represented as (center_x, center_y, width, height). These             values are nor...

[View in documentation](modeling_deta.py_docs.md)

### `clamp_value`

Occurrences: 3

Context: ...torch.isnan(hidden_states).any():                 clamp_value = torch.finfo(hidden_states.dtype).max - 1000    ...

[View in documentation](modeling_deta.py_docs.md)

### `class`

Occurrences: 47

Context: ...forward_from_hub("MultiScaleDeformableAttention") class MultiScaleDeformableAttention(nn.Module):     def...

[View in documentation](modeling_deta.py_docs.md)

### `class_cost`

Occurrences: 10

Context: ...  matcher = DetaHungarianMatcher(                 class_cost=self.config.class_cost, bbox_cost=self.config.bbo...

[View in documentation](modeling_deta.py_docs.md)

### `class_embed`

Occurrences: 14

Context: ... DETR         self.bbox_embed = None         self.class_embed = None          # Initialize weights and apply fi...

[View in documentation](modeling_deta.py_docs.md)

### `class_labels`

Occurrences: 10

Context: ...ining at least the             following 2 keys: 'class_labels' and 'boxes' (the class labels and bounding boxes...

[View in documentation](modeling_deta.py_docs.md)

### `column_embeddings`

Occurrences: 3

Context: ...gs = nn.Embedding(50, embedding_dim)         self.column_embeddings = nn.Embedding(50, embedding_dim)      def forwar...

[View in documentation](modeling_deta.py_docs.md)

### `computes`

Occurrences: 2

Context: ...class DetaLoss(nn.Module):     """     This class computes the losses for `DetaForObjectDetection`. The proc...

[View in documentation](modeling_deta.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...ce_return_docstrings(output_type=DetaModelOutput, config_class=_CONFIG_FOR_DOC)     def forward(         self,  ...

[View in documentation](modeling_deta.py_docs.md)

### `configuration_deta`

Occurrences: 1

Context: .....utils.backbone_utils import load_backbone from .configuration_deta import DetaConfig   logger = logging.get_logger(_...

[View in documentation](modeling_deta.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](modeling_deta.py_docs.md)

### `cost_matrix`

Occurrences: 4

Context: ...arget_bbox))          # Final cost matrix         cost_matrix = self.bbox_cost * bbox_cost + self.class_cost * ...

[View in documentation](modeling_deta.py_docs.md)

### `cross_attentions`

Occurrences: 11

Context: ... in             the self-attention heads.         cross_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_deta.py_docs.md)

### `cross_attn_weights`

Occurrences: 3

Context: ... hidden_states          # Cross-Attention         cross_attn_weights = None         hidden_states, cross_attn_weights ...

[View in documentation](modeling_deta.py_docs.md)

### `d_model`

Occurrences: 42

Context: ...d_position_encoding(config):     n_steps = config.d_model // 2     if config.position_embedding_type == "si...

[View in documentation](modeling_deta.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...port math import warnings from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_deta.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ..."""  import copy import math import warnings from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_deta.py_docs.md)

### `decoder_attention_heads`

Occurrences: 2

Context: ..._dim=self.embed_dim,             num_heads=config.decoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_deta.py_docs.md)

### `decoder_attention_mask`

Occurrences: 5

Context: ...tion masks?](../glossary#attention-mask)          decoder_attention_mask (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_deta.py_docs.md)

### `decoder_attentions`

Occurrences: 7

Context: ...      plus the initial embedding outputs.         decoder_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_deta.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.decoder_ffn_dim)         self.fc2 = nn.Linear(config.decoder_ffn_...

[View in documentation](modeling_deta.py_docs.md)

### `decoder_hidden_states`

Occurrences: 7

Context: ...nce points of each layer of the decoder).         decoder_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_deta.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 5

Context: ...s a flattened representation of an image.         decoder_inputs_embeds (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_deta.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...ermediate_reference_points = ()          for idx, decoder_layer in enumerate(self.layers):             if referen...

[View in documentation](modeling_deta.py_docs.md)

### `decoder_layers`

Occurrences: 11

Context: ...`torch.FloatTensor` of shape `(batch_size, config.decoder_layers, num_queries, hidden_size)`):             Stacked...

[View in documentation](modeling_deta.py_docs.md)

### `decoder_n_points`

Occurrences: 1

Context: ...oder_attention_heads,             n_points=config.decoder_n_points,         )         self.encoder_attn_layer_norm =...

[View in documentation](modeling_deta.py_docs.md)

### `decoder_outputs`

Occurrences: 8

Context: ...init_reference_points = reference_points          decoder_outputs = self.decoder(             inputs_embeds=target,...

[View in documentation](modeling_deta.py_docs.md)

### `default_dtype`

Occurrences: 2

Context: ..._(self.sampling_offsets.weight.data, 0.0)         default_dtype = torch.get_default_dtype()         thetas = torc...

[View in documentation](modeling_deta.py_docs.md)

### `default_match_labels`

Occurrences: 2

Context: ...,0,-1,1] + set appropriate thresholds             default_match_labels = match_quality_matrix.new_full(                 ...

[View in documentation](modeling_deta.py_docs.md)

### `default_matches`

Occurrences: 2

Context: ...if match_quality_matrix.numel() == 0:             default_matches = match_quality_matrix.new_full((match_quality_ma...

[View in documentation](modeling_deta.py_docs.md)

### `delta_bbox`

Occurrences: 6

Context: ... coordinates (bbox regression branch)             delta_bbox = self.decoder.bbox_embed[-1](object_query_embedd...

[View in documentation](modeling_deta.py_docs.md)

### `dice_loss`

Occurrences: 1

Context: ...als,         )          return dict_outputs   def dice_loss(inputs, targets, num_boxes):     """     Compute ...

[View in documentation](modeling_deta.py_docs.md)

### `dict_outputs`

Occurrences: 2

Context: ...output              return tuple_outputs          dict_outputs = DetaObjectDetectionOutput(             loss=los...

[View in documentation](modeling_deta.py_docs.md)

### `dim_per_head`

Occurrences: 5

Context: ...g.d_model} and {num_heads}"             )         dim_per_head = config.d_model // num_heads         # check if ...

[View in documentation](modeling_deta.py_docs.md)

### `dim_t`

Occurrences: 9

Context: ... (x_embed[:, :, -1:] + eps) * self.scale          dim_t = torch.arange(self.embedding_dim, dtype=torch.in...

[View in documentation](modeling_deta.py_docs.md)

### `disable_custom_kernels`

Occurrences: 2

Context: ...ear(config.d_model, config.d_model)          self.disable_custom_kernels = config.disable_custom_kernels          self._re...

[View in documentation](modeling_deta.py_docs.md)

### `documentation`

Occurrences: 2

Context: ...ts from [`PreTrainedModel`]. Check the superclass documentation for the generic methods the     library implement...

[View in documentation](modeling_deta.py_docs.md)

### `embed_dim`

Occurrences: 35

Context: ...:             raise ValueError(                 f"embed_dim (d_model) must be divisible by num_heads, but got...

[View in documentation](modeling_deta.py_docs.md)

### `embedding_dim`

Occurrences: 8

Context: ...o work on images.     """      def __init__(self, embedding_dim=64, temperature=10000, normalize=False, scale=Non...

[View in documentation](modeling_deta.py_docs.md)

### `enc_output`

Occurrences: 10

Context: ...))          if config.two_stage:             self.enc_output = nn.Linear(config.d_model, config.d_model)      ...

[View in documentation](modeling_deta.py_docs.md)

### `enc_output_norm`

Occurrences: 2

Context: ...(config.d_model, config.d_model)             self.enc_output_norm = nn.LayerNorm(config.d_model)             self.p...

[View in documentation](modeling_deta.py_docs.md)

### `enc_outputs`

Occurrences: 10

Context: ...       )          if not return_dict:             enc_outputs = tuple(value for value in [enc_outputs_class, en...

[View in documentation](modeling_deta.py_docs.md)

### `enc_outputs_class`

Occurrences: 14

Context: ... in the             self-attention heads.         enc_outputs_class (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_deta.py_docs.md)

### `enc_outputs_coord`

Occurrences: 2

Context: ...        if self.config.two_stage:                 enc_outputs_coord = outputs.enc_outputs_coord_logits.sigmoid()     ...

[View in documentation](modeling_deta.py_docs.md)

### `enc_outputs_coord_logits`

Occurrences: 14

Context: ....             foreground and background).         enc_outputs_coord_logits (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_deta.py_docs.md)

### `encoded`

Occurrences: 1

Context: ...    """Generate the encoder output proposals from encoded enc_output.          Args:             enc_output...

[View in documentation](modeling_deta.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...             config,             num_heads=config.encoder_attention_heads,             n_points=config.encoder_n_points,   ...

[View in documentation](modeling_deta.py_docs.md)

### `encoder_attention_mask`

Occurrences: 12

Context: ...None,         encoder_hidden_states=None,         encoder_attention_mask=None,         position_embeddings: Optional[torch...

[View in documentation](modeling_deta.py_docs.md)

### `encoder_attentions`

Occurrences: 7

Context: ...layer plus the initial embedding outputs.         encoder_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_deta.py_docs.md)

### `encoder_attn`

Occurrences: 2

Context: ...embed_dim)         # cross-attention         self.encoder_attn = DetaMultiscaleDeformableAttention(             ...

[View in documentation](modeling_deta.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...s=config.decoder_n_points,         )         self.encoder_attn_layer_norm = nn.LayerNorm(self.embed_dim)         # feedforw...

[View in documentation](modeling_deta.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.encoder_ffn_dim)         self.fc2 = nn.Linear(config.encoder_ffn_...

[View in documentation](modeling_deta.py_docs.md)

### `encoder_hidden_states`

Occurrences: 22

Context: ...e last layer of the encoder of the model.         encoder_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_deta.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 7

Context: ...ted average in the cross-attention heads.         encoder_last_hidden_state (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_deta.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ... () if output_attentions else None         for i, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_deta.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of *config.encoder_layers* deformable attention layers. Each layer is a    ...

[View in documentation](modeling_deta.py_docs.md)

### `encoder_n_points`

Occurrences: 1

Context: ...oder_attention_heads,             n_points=config.encoder_n_points,         )         self.self_attn_layer_norm = nn...

[View in documentation](modeling_deta.py_docs.md)

### `encoder_outputs`

Occurrences: 22

Context: ...ault. Can be used to mask object queries.         encoder_outputs (`tuple(tuple(torch.FloatTensor)`, *optional*):  ...

[View in documentation](modeling_deta.py_docs.md)

### `encoder_states`

Occurrences: 7

Context: ...lid_ratios, device=inputs_embeds.device)          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_deta.py_docs.md)

### `error_msgs`

Occurrences: 2

Context: ..._metadata, strict, missing_keys, unexpected_keys, error_msgs     ):         num_batches_tracked_key = prefix +...

[View in documentation](modeling_deta.py_docs.md)

### `feature_map`

Occurrences: 6

Context: ...ngs         out = []         pos = []         for feature_map in features:             # downsample pixel_mask ...

[View in documentation](modeling_deta.py_docs.md)

### `feature_maps`

Occurrences: 1

Context: ... maps         features = self.model(pixel_values).feature_maps          # next, create position embeddings      ...

[View in documentation](modeling_deta.py_docs.md)

### `file_utils`

Occurrences: 4

Context: ... init from ....activations import ACT2FN from ....file_utils import (     ModelOutput,     add_start_docstring...

[View in documentation](modeling_deta.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...fig.encoder_ffn_dim, self.embed_dim)         self.final_layer_norm = nn.LayerNorm(self.embed_dim)      def forward( ...

[View in documentation](modeling_deta.py_docs.md)

### `focal_alpha`

Occurrences: 7

Context: ...m_classes=self.config.num_labels,                 focal_alpha=self.config.focal_alpha,                 losses=l...

[View in documentation](modeling_deta.py_docs.md)

### `forward`

Occurrences: 19

Context: ...MultiScaleDeformableAttention(nn.Module):     def forward(         self,         value: Tensor,         val...

[View in documentation](modeling_deta.py_docs.md)

### `freeze_backbone`

Occurrences: 1

Context: ...coder(self):         return self.encoder      def freeze_backbone(self):         for name, param in self.backbone.m...

[View in documentation](modeling_deta.py_docs.md)

### `from`

Occurrences: 41

Context: ...odel."""  import copy import math import warnings from dataclasses import dataclass from typing import O...

[View in documentation](modeling_deta.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...ion. Check out the             [`~PreTrainedModel.from_pretrained`] method to load the model weights. """  DETA_INP...

[View in documentation](modeling_deta.py_docs.md)

### `full_like`

Occurrences: 2

Context: ...wing indices         batch_idx = torch.cat([torch.full_like(source, i) for i, (source, _) in enumerate(indice...

[View in documentation](modeling_deta.py_docs.md)

### `gen_encoder_output_proposals`

Occurrences: 4

Context: ...its of proposal bounding boxes coordinates in the gen_encoder_output_proposals.     """      init_reference_points: Optional[tor...

[View in documentation](modeling_deta.py_docs.md)

### `generalized_box_iou`

Occurrences: 3

Context: ...          loss_giou = 1 - torch.diag(             generalized_box_iou(center_to_corners_format(source_boxes), center_to...

[View in documentation](modeling_deta.py_docs.md)

### `get_default_dtype`

Occurrences: 1

Context: ...s.weight.data, 0.0)         default_dtype = torch.get_default_dtype()         thetas = torch.arange(self.n_heads, dty...

[View in documentation](modeling_deta.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ..._num_proposals          self.post_init()      def get_encoder(self):         return self.encoder      def freez...

[View in documentation](modeling_deta.py_docs.md)

### `get_logger`

Occurrences: 2

Context: ...uration_deta import DetaConfig   logger = logging.get_logger(__name__)   @use_kernel_forward_from_hub("MultiSc...

[View in documentation](modeling_deta.py_docs.md)

### `get_loss`

Occurrences: 5

Context: ...       List of all the losses to be applied. See `get_loss` for a list of all available losses.     """     ...

[View in documentation](modeling_deta.py_docs.md)

### `get_proposal_pos_embed`

Occurrences: 2

Context: ..._height], -1)         return valid_ratio      def get_proposal_pos_embed(self, proposals):         """Get the position emb...

[View in documentation](modeling_deta.py_docs.md)

### `get_reference_points`

Occurrences: 2

Context: ...      self.post_init()      @staticmethod     def get_reference_points(spatial_shapes, valid_ratios, device):         ""...

[View in documentation](modeling_deta.py_docs.md)

### `get_valid_ratio`

Occurrences: 2

Context: ...:             param.requires_grad_(True)      def get_valid_ratio(self, mask, dtype=torch.float32):         """Get ...

[View in documentation](modeling_deta.py_docs.md)

### `giou_cost`

Occurrences: 10

Context: ...nfig.class_cost, bbox_cost=self.config.bbox_cost, giou_cost=self.config.giou_cost             )             #...

[View in documentation](modeling_deta.py_docs.md)

### `giou_loss_coefficient`

Occurrences: 1

Context: ...           weight_dict["loss_giou"] = self.config.giou_loss_coefficient             if self.config.auxiliary_loss:       ...

[View in documentation](modeling_deta.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ... _ in range(config.encoder_layers)])         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_deta.py_docs.md)

### `grid_init`

Occurrences: 6

Context: ...t_dtype) * (2.0 * math.pi / self.n_heads)         grid_init = torch.stack([thetas.cos(), thetas.sin()], -1)  ...

[View in documentation](modeling_deta.py_docs.md)

### `grid_sample`

Occurrences: 2

Context: ...nts             sampling_value_l_ = nn.functional.grid_sample(                 value_l_,                 sampli...

[View in documentation](modeling_deta.py_docs.md)

### `grid_x`

Occurrences: 2

Context: ...ask_flatten_[:, 0, :, 0], 1)              grid_y, grid_x = meshgrid(                 torch.linspace(0, hei...

[View in documentation](modeling_deta.py_docs.md)

### `grid_y`

Occurrences: 2

Context: ...h.sum(~mask_flatten_[:, 0, :, 0], 1)              grid_y, grid_x = meshgrid(                 torch.linspac...

[View in documentation](modeling_deta.py_docs.md)

### `gt_classes`

Occurrences: 10

Context: ...idxs: torch.Tensor, matched_labels: torch.Tensor, gt_classes: torch.Tensor):         """         Based on the ...

[View in documentation](modeling_deta.py_docs.md)

### `gt_inds`

Occurrences: 8

Context: ...os_idx, neg_idx   def sample_topk_per_gt(pr_inds, gt_inds, iou, k):     if len(gt_inds) == 0:         retur...

[View in documentation](modeling_deta.py_docs.md)

### `has_gt`

Occurrences: 2

Context: ...    background (num_classes).         """         has_gt = gt_classes.numel() > 0         # Get the corres...

[View in documentation](modeling_deta.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         if self.head_dim...

[View in documentation](modeling_deta.py_docs.md)

### `height_values`

Occurrences: 2

Context: ...arange(width, device=pixel_values.device)         height_values = torch.arange(height, device=pixel_values.device...

[View in documentation](modeling_deta.py_docs.md)

### `hidden_dim`

Occurrences: 19

Context: ...ep: int,     ):         batch_size, _, num_heads, hidden_dim = value.shape         _, num_queries, num_heads, ...

[View in documentation](modeling_deta.py_docs.md)

### `hidden_size`

Occurrences: 25

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_size)`):             Sequence of hidden-states at the ...

[View in documentation](modeling_deta.py_docs.md)

### `hidden_states`

Occurrences: 116

Context: ...nce points of each layer of the decoder).         hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_deta.py_docs.md)

### `hidden_states_original`

Occurrences: 2

Context: ...  if position_embeddings is not None:             hidden_states_original = hidden_states             hidden_states = self....

[View in documentation](modeling_deta.py_docs.md)

### `high_threshold`

Occurrences: 1

Context: ... maximum match quality lower than                 high_threshold. See `set_low_quality_matches_` for more details....

[View in documentation](modeling_deta.py_docs.md)

### `highest_iou_gt_id`

Occurrences: 2

Context: ...              iou             )  # proposal_id -> highest_iou_gt_id, proposal_id -> [1 if iou > 0.6, 0 ow]           ...

[View in documentation](modeling_deta.py_docs.md)

### `highest_quality_foreach_gt`

Occurrences: 2

Context: ...diction with which it has highest quality         highest_quality_foreach_gt, _ = match_quality_matrix.max(dim=1)         # Fi...

[View in documentation](modeling_deta.py_docs.md)

### `https`

Occurrences: 9

Context: ...   This model is also a PyTorch [torch.nn.Module](https://pytorch.org/docs/stable/nn.html#torch.nn.Module...

[View in documentation](modeling_deta.py_docs.md)

### `hub_kernels`

Occurrences: 1

Context: ...eplace_return_docstrings, ) from ....integrations.hub_kernels import use_kernel_forward_from_hub from ....model...

[View in documentation](modeling_deta.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...(requests.get(url, stream=True).raw)          >>> image_processor = AutoImageProcessor.from_pretrained("jozhang97/d...

[View in documentation](modeling_deta.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...  if is_vision_available():     from transformers.image_transforms import center_to_corners_format  if is_torchvisio...

[View in documentation](modeling_deta.py_docs.md)

### `in_channels`

Occurrences: 4

Context: ...or _ in range(num_backbone_outs):                 in_channels = intermediate_channel_sizes[_]                 i...

[View in documentation](modeling_deta.py_docs.md)

### `index_i`

Occurrences: 3

Context: ... list of size `batch_size`, containing tuples of (index_i, index_j) where:             - index_i is the ind...

[View in documentation](modeling_deta.py_docs.md)

### `index_j`

Occurrences: 3

Context: ...size `batch_size`, containing tuples of (index_i, index_j) where:             - index_i is the indices of t...

[View in documentation](modeling_deta.py_docs.md)

### `init_reference`

Occurrences: 5

Context: ...den_states if return_dict else outputs[2]         init_reference = outputs.init_reference_points if return_dict el...

[View in documentation](modeling_deta.py_docs.md)

### `init_reference_points`

Occurrences: 12

Context: ...le DETR encoder-decoder model.      Args:         init_reference_points (`torch.FloatTensor` of shape  `(batch_size, num_...

[View in documentation](modeling_deta.py_docs.md)

### `init_std`

Occurrences: 1

Context: ..._weights(self, module):         std = self.config.init_std          if isinstance(module, DetaLearnedPositio...

[View in documentation](modeling_deta.py_docs.md)

### `initialization`

Occurrences: 2

Context: ... F from torch import Tensor, nn  from .... import initialization as init from ....activations import ACT2FN from ....

[View in documentation](modeling_deta.py_docs.md)

### `input_dim`

Occurrences: 3

Context: ...f.bbox_embed = DetaMLPPredictionHead(             input_dim=config.d_model, hidden_dim=config.d_model, output...

[View in documentation](modeling_deta.py_docs.md)

### `input_proj`

Occurrences: 5

Context: ...    in_channels = config.d_model             self.input_proj = nn.ModuleList(input_proj_list)         else:   ...

[View in documentation](modeling_deta.py_docs.md)

### `input_proj_list`

Occurrences: 4

Context: ...uts = len(intermediate_channel_sizes)             input_proj_list = []             for _ in range(num_backbone_outs...

[View in documentation](modeling_deta.py_docs.md)

### `inputs_embeds`

Occurrences: 15

Context: ...ed in the cross-attention of the decoder.         inputs_embeds (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_deta.py_docs.md)

### `inter_references`

Occurrences: 2

Context: ...nce_points if return_dict else outputs[0]         inter_references = outputs.intermediate_reference_points if return...

[View in documentation](modeling_deta.py_docs.md)

### `intermediate_channel_sizes`

Occurrences: 6

Context: ...kbone)         self.model = backbone         self.intermediate_channel_sizes = self.model.channels          # TODO fix this   ...

[View in documentation](modeling_deta.py_docs.md)

### `intermediate_hidden_states`

Occurrences: 12

Context: ...he output of the last layer of the model.         intermediate_hidden_states (`torch.FloatTensor` of shape `(batch_size, confi...

[View in documentation](modeling_deta.py_docs.md)

### `intermediate_reference_points`

Occurrences: 18

Context: ...es (output of each layer of the decoder).         intermediate_reference_points (`torch.FloatTensor` of shape `(batch_size, confi...

[View in documentation](modeling_deta.py_docs.md)

### `inverse_sigmoid`

Occurrences: 4

Context: ...([copy.deepcopy(module) for i in range(N)])   def inverse_sigmoid(x, eps=1e-5):     x = x.clamp(min=0, max=1)     x...

[View in documentation](modeling_deta.py_docs.md)

### `is_accelerate_available`

Occurrences: 3

Context: ...torch_utils import meshgrid from ....utils import is_accelerate_available, is_torchvision_available, logging, requires_back...

[View in documentation](modeling_deta.py_docs.md)

### `is_floating_point`

Occurrences: 1

Context: ... upcasting to the equivalent higher type     if t.is_floating_point():         return t if t.dtype in (torch.float32,...

[View in documentation](modeling_deta.py_docs.md)

### `is_level_ordered`

Occurrences: 3

Context: ...= topk // len(spatial_shapes)                     is_level_ordered = (                         level_ids[keep_inds][...

[View in documentation](modeling_deta.py_docs.md)

### `is_scipy_available`

Occurrences: 2

Context: ...s,     add_start_docstrings_to_model_forward,     is_scipy_available,     is_vision_available,     replace_return_docs...

[View in documentation](modeling_deta.py_docs.md)

### `is_torchvision_available`

Occurrences: 2

Context: ...id from ....utils import is_accelerate_available, is_torchvision_available, logging, requires_backends from ....utils.backbo...

[View in documentation](modeling_deta.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ngs_to_model_forward,     is_scipy_available,     is_vision_available,     replace_return_docstrings, ) from ....integr...

[View in documentation](modeling_deta.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ... self.scaling = self.head_dim**-0.5          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_deta.py_docs.md)

### `keep_inds`

Occurrences: 6

Context: ...s], 0.9                     )                     keep_inds = pre_nms_inds[post_nms_inds]                    ...

[View in documentation](modeling_deta.py_docs.md)

### `keep_inds_mask`

Occurrences: 8

Context: ..., None]                     )                     keep_inds_mask = is_level_ordered & (is_level_ordered.cumsum(1) ...

[View in documentation](modeling_deta.py_docs.md)

### `keep_inds_topk`

Occurrences: 2

Context: ...p_inds_mask[pad_inds] = True                      keep_inds_topk = keep_inds[keep_inds_mask]                     t...

[View in documentation](modeling_deta.py_docs.md)

### `kernel_size`

Occurrences: 3

Context: ...           nn.Conv2d(in_channels, config.d_model, kernel_size=1),                         nn.GroupNorm(32, conf...

[View in documentation](modeling_deta.py_docs.md)

### `key_states`

Occurrences: 5

Context: ...self.q_proj(hidden_states) * self.scaling         key_states = self._shape(self.k_proj(hidden_states), -1, bat...

[View in documentation](modeling_deta.py_docs.md)

### `l_dict`

Occurrences: 8

Context: ...     for loss in self.losses:                     l_dict = self.get_loss(loss, auxiliary_outputs, targets,...

[View in documentation](modeling_deta.py_docs.md)

### `labels`

Occurrences: 42

Context: ...nsor` of shape `(1,)`, *optional*, returned when `labels` are provided)):             Total loss as a line...

[View in documentation](modeling_deta.py_docs.md)

### `last_hidden_state`

Occurrences: 17

Context: ...intermediate reference points.      Args:         last_hidden_state (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_deta.py_docs.md)

### `last_hidden_states`

Occurrences: 2

Context: ...       >>> outputs = model(**inputs)          >>> last_hidden_states = outputs.last_hidden_state         >>> list(last...

[View in documentation](modeling_deta.py_docs.md)

### `layer_outputs`

Occurrences: 7

Context: ...s = encoder_states + (hidden_states,)             layer_outputs = encoder_layer(                 hidden_states,  ...

[View in documentation](modeling_deta.py_docs.md)

### `left_top`

Occurrences: 2

Context: ...ox_area(boxes1)     area2 = box_area(boxes2)      left_top = torch.max(boxes1[:, None, :2], boxes2[:, :2])  ...

[View in documentation](modeling_deta.py_docs.md)

### `level_embed`

Occurrences: 4

Context: ...nce_points.bias, 0.0)         if hasattr(module, "level_embed"):             init.normal_(module.level_embed)  ...

[View in documentation](modeling_deta.py_docs.md)

### `level_id`

Occurrences: 6

Context: ... - 1         sampling_value_list = []         for level_id, (height, width) in enumerate(value_spatial_shape...

[View in documentation](modeling_deta.py_docs.md)

### `level_ids`

Occurrences: 10

Context: ...]         proposals = []         _cur = 0         level_ids = []         for level, (height, width) in enumer...

[View in documentation](modeling_deta.py_docs.md)

### `level_start_index`

Occurrences: 25

Context: ...or,         value_spatial_shapes: Tensor,         level_start_index: Tensor,         sampling_locations: Tensor,     ...

[View in documentation](modeling_deta.py_docs.md)

### `linear_sum_assignment`

Occurrences: 2

Context: ...scipy_available():     from scipy.optimize import linear_sum_assignment  logger = logging.get_logger(__name__)  _CONFIG_F...

[View in documentation](modeling_deta.py_docs.md)

### `load_backbone`

Occurrences: 2

Context: ...res_backends from ....utils.backbone_utils import load_backbone from .configuration_deta import DetaConfig   logg...

[View in documentation](modeling_deta.py_docs.md)

### `local_metadata`

Occurrences: 2

Context: ...rom_state_dict(         self, state_dict, prefix, local_metadata, strict, missing_keys, unexpected_keys, error_msg...

[View in documentation](modeling_deta.py_docs.md)

### `logits`

Occurrences: 30

Context: ...he individual losses. Useful for logging.         logits (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_deta.py_docs.md)

### `loss_bbox`

Occurrences: 4

Context: ... losses             weight_dict = {"loss_ce": 1, "loss_bbox": self.config.bbox_loss_coefficient}             ...

[View in documentation](modeling_deta.py_docs.md)

### `loss_boxes`

Occurrences: 2

Context: ..._error": card_err}         return losses      def loss_boxes(self, outputs, targets, indices, num_boxes):     ...

[View in documentation](modeling_deta.py_docs.md)

### `loss_cardinality`

Occurrences: 2

Context: ...      return losses      @torch.no_grad()     def loss_cardinality(self, outputs, targets, indices, num_boxes):     ...

[View in documentation](modeling_deta.py_docs.md)

### `loss_ce`

Occurrences: 4

Context: ...of the various losses             weight_dict = {"loss_ce": 1, "loss_bbox": self.config.bbox_loss_coefficie...

[View in documentation](modeling_deta.py_docs.md)

### `loss_dict`

Occurrences: 9

Context: ...zed             scale-invariant IoU loss.         loss_dict (`Dict`, *optional*):             A dictionary co...

[View in documentation](modeling_deta.py_docs.md)

### `loss_giou`

Occurrences: 4

Context: ...g.bbox_loss_coefficient}             weight_dict["loss_giou"] = self.config.giou_loss_coefficient            ...

[View in documentation](modeling_deta.py_docs.md)

### `loss_labels`

Occurrences: 2

Context: ...signer = DetaStage2Assigner(num_queries)      def loss_labels(self, outputs, targets, indices, num_boxes):     ...

[View in documentation](modeling_deta.py_docs.md)

### `loss_map`

Occurrences: 3

Context: ...s, outputs, targets, indices, num_boxes):         loss_map = {             "labels": self.loss_labels,      ...

[View in documentation](modeling_deta.py_docs.md)

### `low_high`

Occurrences: 2

Context: ...hresholds[:-1], self.thresholds[1:]):             low_high = (matched_vals >= low) & (matched_vals < high)  ...

[View in documentation](modeling_deta.py_docs.md)

### `lvl_mask`

Occurrences: 2

Context: ...nge(len(spatial_shapes)):                         lvl_mask = level_ids == lvl                         pre_nm...

[View in documentation](modeling_deta.py_docs.md)

### `lvl_pos_embed`

Occurrences: 2

Context: ... pos_embed.flatten(2).transpose(1, 2)             lvl_pos_embed = pos_embed + self.level_embed[level].view(1, 1, ...

[View in documentation](modeling_deta.py_docs.md)

### `lvl_pos_embed_flatten`

Occurrences: 6

Context: ...en = [mask.flatten(1) for mask in masks]          lvl_pos_embed_flatten = []         for level, pos_embed in enumerate(po...

[View in documentation](modeling_deta.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...g: DetaConfig     base_model_prefix = "model"     main_input_name = "pixel_values"     _no_split_modules = [r"DetaB...

[View in documentation](modeling_deta.py_docs.md)

### `mask_flatten`

Occurrences: 7

Context: ...2).transpose(1, 2) for source in sources]         mask_flatten = [mask.flatten(1) for mask in masks]          lv...

[View in documentation](modeling_deta.py_docs.md)

### `mask_flatten_`

Occurrences: 3

Context: ... width) in enumerate(spatial_shapes):             mask_flatten_ = padding_mask[:, _cur : (_cur + height * width)]...

[View in documentation](modeling_deta.py_docs.md)

### `masked_fill`

Occurrences: 5

Context: ...vert the attention_mask             value = value.masked_fill(~attention_mask[..., None], float(0))         val...

[View in documentation](modeling_deta.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...os_like(attention_mask, dtype=attn_weights.dtype).masked_fill_(                     attention_mask, -torch.inf  ...

[View in documentation](modeling_deta.py_docs.md)

### `match_labels`

Occurrences: 7

Context: ...         ground-truth index in [0, M)             match_labels (Tensor[int8]): a vector of length N, where pred_...

[View in documentation](modeling_deta.py_docs.md)

### `match_quality_matrix`

Occurrences: 16

Context: ...ments.      The matching is determined by the MxN match_quality_matrix, that characterizes how well each (ground-truth, ...

[View in documentation](modeling_deta.py_docs.md)

### `matched_idxs`

Occurrences: 9

Context: ...  self.k = max_k      def _sample_proposals(self, matched_idxs: torch.Tensor, matched_labels: torch.Tensor, gt_c...

[View in documentation](modeling_deta.py_docs.md)

### `matched_labels`

Occurrences: 11

Context: ...ample_proposals(self, matched_idxs: torch.Tensor, matched_labels: torch.Tensor, gt_classes: torch.Tensor):        ...

[View in documentation](modeling_deta.py_docs.md)

### `matched_vals`

Occurrences: 3

Context: ...ind best gt candidate for each prediction         matched_vals, matches = match_quality_matrix.max(dim=0)       ...

[View in documentation](modeling_deta.py_docs.md)

### `matcher`

Occurrences: 15

Context: ...bels is not None:             # First: create the matcher             matcher = DetaHungarianMatcher(      ...

[View in documentation](modeling_deta.py_docs.md)

### `math`

Occurrences: 5

Context: ...se. """PyTorch DETA model."""  import copy import math import warnings from dataclasses import dataclass...

[View in documentation](modeling_deta.py_docs.md)

### `max_k`

Occurrences: 4

Context: ...r(nn.Module):     def __init__(self, num_queries, max_k=4):         super().__init__()         self.posit...

[View in documentation](modeling_deta.py_docs.md)

### `meshgrid`

Occurrences: 3

Context: ...ort PreTrainedModel from ....pytorch_utils import meshgrid from ....utils import is_accelerate_available, is...

[View in documentation](modeling_deta.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ...self, state_dict, prefix, local_metadata, strict, missing_keys, unexpected_keys, error_msgs     ):         num_b...

[View in documentation](modeling_deta.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...# TODO fix this         if config.backbone_config.model_type == "resnet":             for name, parameter in s...

[View in documentation](modeling_deta.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...rnels import use_kernel_forward_from_hub from ....modeling_attn_mask_utils import _prepare_4d_attention_mask from ....modeli...

[View in documentation](modeling_deta.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ..._utils import _prepare_4d_attention_mask from ....modeling_layers import GradientCheckpointingLayer from ....modeli...

[View in documentation](modeling_deta.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...layers import GradientCheckpointingLayer from ....modeling_outputs import BaseModelOutput from ....modeling_utils im...

[View in documentation](modeling_deta.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ....modeling_outputs import BaseModelOutput from ....modeling_utils import PreTrainedModel from ....pytorch_utils imp...

[View in documentation](modeling_deta.py_docs.md)

### `multi_scale_deformable_attention`

Occurrences: 1

Context: ...ding_type}")      return position_embedding   def multi_scale_deformable_attention(     value: Tensor, value_spatial_shapes: Tensor,...

[View in documentation](modeling_deta.py_docs.md)

### `n_heads`

Occurrences: 10

Context: ...n_levels = config.num_feature_levels         self.n_heads = num_heads         self.n_points = n_points     ...

[View in documentation](modeling_deta.py_docs.md)

### `n_levels`

Occurrences: 8

Context: ...       self.d_model = config.d_model         self.n_levels = config.num_feature_levels         self.n_heads ...

[View in documentation](modeling_deta.py_docs.md)

### `n_points`

Occurrences: 14

Context: ..._init__(self, config: DetaConfig, num_heads: int, n_points: int):         super().__init__()          self.a...

[View in documentation](modeling_deta.py_docs.md)

### `n_steps`

Occurrences: 3

Context: ...rn pos   def build_position_encoding(config):     n_steps = config.d_model // 2     if config.position_embe...

[View in documentation](modeling_deta.py_docs.md)

### `named_children`

Occurrences: 1

Context: ...input model     """     for name, module in model.named_children():         if isinstance(module, nn.BatchNorm2d):...

[View in documentation](modeling_deta.py_docs.md)

### `named_parameters`

Occurrences: 3

Context: ...t":             for name, parameter in self.model.named_parameters():                 if "stages.1" not in name and ...

[View in documentation](modeling_deta.py_docs.md)

### `nb_target_boxes`

Occurrences: 2

Context: ...class_labels" containing a tensor         of dim [nb_target_boxes]         """         if "logits" not in outputs: ...

[View in documentation](modeling_deta.py_docs.md)

### `neg_cost_class`

Occurrences: 2

Context: ...         alpha = 0.25         gamma = 2.0         neg_cost_class = (1 - alpha) * (out_prob**gamma) * (-(1 - out_pr...

[View in documentation](modeling_deta.py_docs.md)

### `neg_idx`

Occurrences: 5

Context: ..."negative") class.      Returns:         pos_idx, neg_idx (Tensor):             1D vector of indices. The t...

[View in documentation](modeling_deta.py_docs.md)

### `new_full`

Occurrences: 3

Context: ...           default_matches = match_quality_matrix.new_full((match_quality_matrix.size(1),), 0, dtype=torch.i...

[View in documentation](modeling_deta.py_docs.md)

### `new_module`

Occurrences: 6

Context: ...f isinstance(module, nn.BatchNorm2d):             new_module = DetaFrozenBatchNorm2d(module.num_features)     ...

[View in documentation](modeling_deta.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ... height * width             level_ids.append(grid.new_ones(height * width, dtype=torch.long) * level)       ...

[View in documentation](modeling_deta.py_docs.md)

### `new_reference_points`

Occurrences: 8

Context: ...erence_points.shape[-1] == 4:                     new_reference_points = tmp + inverse_sigmoid(reference_points)        ...

[View in documentation](modeling_deta.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...    level_start_index = torch.cat((spatial_shapes.new_zeros((1,)), spatial_shapes.prod(1).cumsum(0)[:-1]))   ...

[View in documentation](modeling_deta.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...ckbone = load_backbone(config)         with torch.no_grad():             replace_batch_norm(backbone)      ...

[View in documentation](modeling_deta.py_docs.md)

### `no_object`

Occurrences: 1

Context: ...efficiency reasons, the targets don't include the no_object. Because of this, in general, there are more     ...

[View in documentation](modeling_deta.py_docs.md)

### `num_backbone_outs`

Occurrences: 3

Context: ...    if config.num_feature_levels > 1:             num_backbone_outs = len(intermediate_channel_sizes)             inp...

[View in documentation](modeling_deta.py_docs.md)

### `num_batches_tracked`

Occurrences: 1

Context: ...   ):         num_batches_tracked_key = prefix + "num_batches_tracked"         if num_batches_tracked_key in state_dict...

[View in documentation](modeling_deta.py_docs.md)

### `num_batches_tracked_key`

Occurrences: 3

Context: ..._keys, unexpected_keys, error_msgs     ):         num_batches_tracked_key = prefix + "num_batches_tracked"         if num_b...

[View in documentation](modeling_deta.py_docs.md)

### `num_boxes`

Occurrences: 22

Context: ...urn dict_outputs   def dice_loss(inputs, targets, num_boxes):     """     Compute the DICE loss, similar to g...

[View in documentation](modeling_deta.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...alues (`torch.FloatTensor` of shape `(batch_size, num_channels, height, width)`):             Pixel values. Padd...

[View in documentation](modeling_deta.py_docs.md)

### `num_classes`

Occurrences: 14

Context: ....FloatTensor` of shape `(batch_size, num_queries, num_classes + 1)`):             Classification logits (includ...

[View in documentation](modeling_deta.py_docs.md)

### `num_coordinates`

Occurrences: 3

Context: ...m_queries, n_heads, n_levels, n_points, 2         num_coordinates = reference_points.shape[-1]         if num_coord...

[View in documentation](modeling_deta.py_docs.md)

### `num_feature_levels`

Occurrences: 17

Context: ...atter stages C_3 through C_5 in ResNet if `config.num_feature_levels > 1`, otherwise         outputs feature maps of C...

[View in documentation](modeling_deta.py_docs.md)

### `num_features`

Occurrences: 1

Context: ...        new_module = DetaFrozenBatchNorm2d(module.num_features)              if module.weight.device != torch.de...

[View in documentation](modeling_deta.py_docs.md)

### `num_heads`

Occurrences: 70

Context: ...  im2col_step: int,     ):         batch_size, _, num_heads, hidden_dim = value.shape         _, num_queries,...

[View in documentation](modeling_deta.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...r` of shape `(batch_size, sequence_length, config.num_labels)`, *optional*, returned when `config.with_box_ref...

[View in documentation](modeling_deta.py_docs.md)

### `num_layers`

Occurrences: 6

Context: ...d_model, hidden_dim=config.d_model, output_dim=4, num_layers=3         )          prior_prob = 0.01         bi...

[View in documentation](modeling_deta.py_docs.md)

### `num_levels`

Occurrences: 10

Context: ... = value.shape         _, num_queries, num_heads, num_levels, num_points, _ = sampling_locations.shape        ...

[View in documentation](modeling_deta.py_docs.md)

### `num_neg`

Occurrences: 4

Context: ...     num_pos = min(positive.numel(), num_pos)     num_neg = num_samples - num_pos     # protect against not...

[View in documentation](modeling_deta.py_docs.md)

### `num_negatives`

Occurrences: 1

Context: ...e number of negatives sampled is             `min(num_negatives, num_samples - num_positives_sampled)`. In order ...

[View in documentation](modeling_deta.py_docs.md)

### `num_points`

Occurrences: 18

Context: ...pe         _, num_queries, num_heads, num_levels, num_points, _ = sampling_locations.shape         value_list ...

[View in documentation](modeling_deta.py_docs.md)

### `num_pos`

Occurrences: 5

Context: ...abels == bg_label).nonzero(as_tuple=True)[0]      num_pos = int(num_samples * positive_fraction)     # prot...

[View in documentation](modeling_deta.py_docs.md)

### `num_pos_feats`

Occurrences: 3

Context: ... position embedding of the proposals."""          num_pos_feats = self.config.d_model // 2         temperature = ...

[View in documentation](modeling_deta.py_docs.md)

### `num_positives`

Occurrences: 1

Context: ...ampled labels with values > 0             is `min(num_positives, int(positive_fraction * num_samples))`. The numb...

[View in documentation](modeling_deta.py_docs.md)

### `num_positives_sampled`

Occurrences: 1

Context: ... is             `min(num_negatives, num_samples - num_positives_sampled)`. In order words, if there are not enough       ...

[View in documentation](modeling_deta.py_docs.md)

### `num_pred`

Occurrences: 5

Context: ...x_embed is for region proposal generation         num_pred = (config.decoder_layers + 1) if config.two_stage...

[View in documentation](modeling_deta.py_docs.md)

### `num_processes`

Occurrences: 1

Context: ...oxes)                 world_size = PartialState().num_processes         num_boxes = torch.clamp(num_boxes / world...

[View in documentation](modeling_deta.py_docs.md)

### `num_queries`

Occurrences: 70

Context: ..._, num_heads, hidden_dim = value.shape         _, num_queries, num_heads, num_levels, num_points, _ = sampling_...

[View in documentation](modeling_deta.py_docs.md)

### `num_samples`

Occurrences: 9

Context: ....py#L9 def subsample_labels(labels: torch.Tensor, num_samples: int, positive_fraction: float, bg_label: int):  ...

[View in documentation](modeling_deta.py_docs.md)

### `num_target_boxes`

Occurrences: 4

Context: ...                 * "class_labels": Tensor of dim [num_target_boxes] (where num_target_boxes is the number of        ...

[View in documentation](modeling_deta.py_docs.md)

### `num_to_add`

Occurrences: 2

Context: ...p_inds_mask.sum() < topk:                         num_to_add = topk - keep_inds_mask.sum()                    ...

[View in documentation](modeling_deta.py_docs.md)

### `number_of_boxes`

Occurrences: 1

Context: ...gs:         boxes (`torch.FloatTensor` of shape `(number_of_boxes, 4)`):             Boxes for which the area will ...

[View in documentation](modeling_deta.py_docs.md)

### `numerical`

Occurrences: 1

Context: ..._upcast(t: Tensor) -> Tensor:     # Protects from numerical overflows in multiplications by upcasting to the ...

[View in documentation](modeling_deta.py_docs.md)

### `object_query`

Occurrences: 9

Context: ...eature map and bbox prediction.                 - object_query (Tensor[batch_size, sequence_length, hidden_size]...

[View in documentation](modeling_deta.py_docs.md)

### `object_query_embedding`

Occurrences: 4

Context: ...one         if self.config.two_stage:             object_query_embedding, output_proposals, level_ids = self.gen_encoder_o...

[View in documentation](modeling_deta.py_docs.md)

### `offset_normalizer`

Occurrences: 2

Context: ...[-1]         if num_coordinates == 2:             offset_normalizer = torch.stack([spatial_shapes[..., 1], spatial_sh...

[View in documentation](modeling_deta.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...) + 0.5) / scale             width_height = torch.ones_like(grid) * 0.05 * (2.0**level)             proposal ...

[View in documentation](modeling_deta.py_docs.md)

### `out_bbox`

Occurrences: 3

Context: ...# [batch_size * num_queries, num_classes]         out_bbox = outputs["pred_boxes"].flatten(0, 1)  # [batch_s...

[View in documentation](modeling_deta.py_docs.md)

### `out_prob`

Occurrences: 5

Context: ...n to compute the cost matrices in a batch         out_prob = outputs["logits"].flatten(0, 1).sigmoid()  # [b...

[View in documentation](modeling_deta.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_deta.py_docs.md)

### `output_attentions`

Occurrences: 65

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_attentions=True` is passed or when `config.output_attentions...

[View in documentation](modeling_deta.py_docs.md)

### `output_dim`

Occurrences: 3

Context: ...ut_dim=config.d_model, hidden_dim=config.d_model, output_dim=4, num_layers=3         )          prior_prob = 0...

[View in documentation](modeling_deta.py_docs.md)

### `output_hidden_states`

Occurrences: 41

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modeling_deta.py_docs.md)

### `output_proj`

Occurrences: 4

Context: ...near(config.d_model, config.d_model)         self.output_proj = nn.Linear(config.d_model, config.d_model)      ...

[View in documentation](modeling_deta.py_docs.md)

### `output_proposals`

Occurrences: 24

Context: ...ing boxes coordinates in the first stage.         output_proposals (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_deta.py_docs.md)

### `output_proposals_valid`

Occurrences: 3

Context: ...utput_proposals = torch.cat(proposals, 1)         output_proposals_valid = ((output_proposals > 0.01) & (output_proposals ...

[View in documentation](modeling_deta.py_docs.md)

### `output_type`

Occurrences: 2

Context: ..._INPUTS_DOCSTRING)     @replace_return_docstrings(output_type=DetaModelOutput, config_class=_CONFIG_FOR_DOC)   ...

[View in documentation](modeling_deta.py_docs.md)

### `outputs_class`

Occurrences: 7

Context: ...    self.post_init()      def _set_aux_loss(self, outputs_class, outputs_coord):         aux_loss = [            ...

[View in documentation](modeling_deta.py_docs.md)

### `outputs_classes`

Occurrences: 3

Context: ...# class logits + predicted bounding boxes         outputs_classes = []         outputs_coords = []          for lev...

[View in documentation](modeling_deta.py_docs.md)

### `outputs_coord`

Occurrences: 7

Context: ...nit()      def _set_aux_loss(self, outputs_class, outputs_coord):         aux_loss = [             {"logits": log...

[View in documentation](modeling_deta.py_docs.md)

### `outputs_coord_logits`

Occurrences: 3

Context: ...     if reference.shape[-1] == 4:                 outputs_coord_logits = delta_bbox + reference             elif referen...

[View in documentation](modeling_deta.py_docs.md)

### `outputs_coords`

Occurrences: 3

Context: ...unding boxes         outputs_classes = []         outputs_coords = []          for level in range(hidden_states.sh...

[View in documentation](modeling_deta.py_docs.md)

### `outputs_loss`

Occurrences: 7

Context: ...e losses, based on outputs and labels             outputs_loss = {}             outputs_loss["logits"] = logits ...

[View in documentation](modeling_deta.py_docs.md)

### `outputs_without_aux`

Occurrences: 3

Context: ... applied, see each loss' doc.         """         outputs_without_aux = {k: v for k, v in outputs.items() if k not in (...

[View in documentation](modeling_deta.py_docs.md)

### `pad_inds`

Occurrences: 2

Context: ...pk - keep_inds_mask.sum()                         pad_inds = (~keep_inds_mask).nonzero()[:num_to_add]       ...

[View in documentation](modeling_deta.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...call, so it looses the flag             if module.padding_idx is not None and not getattr(module.weight, "_is_h...

[View in documentation](modeling_deta.py_docs.md)

### `padding_mask`

Occurrences: 5

Context: ...ef gen_encoder_output_proposals(self, enc_output, padding_mask, spatial_shapes):         """Generate the encoder...

[View in documentation](modeling_deta.py_docs.md)

### `padding_mode`

Occurrences: 2

Context: ...                 mode="bilinear",                 padding_mode="zeros",                 align_corners=False,    ...

[View in documentation](modeling_deta.py_docs.md)

### `pix_trans`

Occurrences: 2

Context: ...nn.LayerNorm(config.d_model * 2)             self.pix_trans = nn.Linear(config.d_model, config.d_model)      ...

[View in documentation](modeling_deta.py_docs.md)

### `pix_trans_norm`

Occurrences: 2

Context: ...(config.d_model, config.d_model)             self.pix_trans_norm = nn.LayerNorm(config.d_model)         else:     ...

[View in documentation](modeling_deta.py_docs.md)

### `pixel_mask`

Occurrences: 18

Context: ...    def forward(self, pixel_values: torch.Tensor, pixel_mask: torch.Tensor):         """         Outputs featu...

[View in documentation](modeling_deta.py_docs.md)

### `pixel_values`

Occurrences: 20

Context: ..._position_encoding(config)      def forward(self, pixel_values: torch.Tensor, pixel_mask: torch.Tensor):        ...

[View in documentation](modeling_deta.py_docs.md)

### `pos_cost_class`

Occurrences: 2

Context: ...**gamma) * (-(1 - out_prob + 1e-8).log())         pos_cost_class = alpha * ((1 - out_prob) ** gamma) * (-(out_prob...

[View in documentation](modeling_deta.py_docs.md)

### `pos_embed`

Occurrences: 4

Context: ...    lvl_pos_embed_flatten = []         for level, pos_embed in enumerate(position_embeddings_list):          ...

[View in documentation](modeling_deta.py_docs.md)

### `pos_gt_inds`

Occurrences: 10

Context: ...[sampled_gt_classes != self.bg_label]             pos_gt_inds = matched_idxs[pos_pr_inds]             pos_pr_in...

[View in documentation](modeling_deta.py_docs.md)

### `pos_idx`

Occurrences: 5

Context: ...kground ("negative") class.      Returns:         pos_idx, neg_idx (Tensor):             1D vector of indic...

[View in documentation](modeling_deta.py_docs.md)

### `pos_l`

Occurrences: 2

Context: ...rce.shape[-2:]).to(torch.bool)[0]                 pos_l = self.backbone.position_embedding(source, mask)....

[View in documentation](modeling_deta.py_docs.md)

### `pos_pr_inds`

Occurrences: 12

Context: ...gets[b]["class_labels"]             )             pos_pr_inds = sampled_idxs[sampled_gt_classes != self.bg_labe...

[View in documentation](modeling_deta.py_docs.md)

### `pos_trans`

Occurrences: 2

Context: ...m = nn.LayerNorm(config.d_model)             self.pos_trans = nn.Linear(config.d_model * 2, config.d_model * ...

[View in documentation](modeling_deta.py_docs.md)

### `pos_trans_norm`

Occurrences: 2

Context: ...d_model * 2, config.d_model * 2)             self.pos_trans_norm = nn.LayerNorm(config.d_model * 2)             se...

[View in documentation](modeling_deta.py_docs.md)

### `pos_trans_out`

Occurrences: 2

Context: ...t_reference_points = reference_points             pos_trans_out = self.pos_trans_norm(self.pos_trans(self.get_pro...

[View in documentation](modeling_deta.py_docs.md)

### `pos_x`

Occurrences: 5

Context: ...ding_mode="floor") / self.embedding_dim)          pos_x = x_embed[:, :, :, None] / dim_t         pos_y = ...

[View in documentation](modeling_deta.py_docs.md)

### `pos_y`

Occurrences: 5

Context: ...   pos_x = x_embed[:, :, :, None] / dim_t         pos_y = y_embed[:, :, :, None] / dim_t         pos_x = ...

[View in documentation](modeling_deta.py_docs.md)

### `position_embedding`

Occurrences: 6

Context: ...    parameter.requires_grad_(False)          self.position_embedding = build_position_encoding(config)      def forwar...

[View in documentation](modeling_deta.py_docs.md)

### `position_embedding_type`

Occurrences: 3

Context: ...:     n_steps = config.d_model // 2     if config.position_embedding_type == "sine":         # TODO find a better way of ex...

[View in documentation](modeling_deta.py_docs.md)

### `position_embeddings`

Occurrences: 35

Context: ...ure_map.shape[-2:]).to(torch.bool)[0]             position_embeddings = self.position_embedding(feature_map, mask).to(f...

[View in documentation](modeling_deta.py_docs.md)

### `position_embeddings_list`

Occurrences: 3

Context: ...    # which is a list of tuples         features, position_embeddings_list = self.backbone(pixel_values, pixel_mask)        ...

[View in documentation](modeling_deta.py_docs.md)

### `positive_fraction`

Occurrences: 9

Context: ...le_labels(labels: torch.Tensor, num_samples: int, positive_fraction: float, bg_label: int):     """     Return `num_s...

[View in documentation](modeling_deta.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      @staticmethod     def get_reference_points...

[View in documentation](modeling_deta.py_docs.md)

### `post_nms_inds`

Occurrences: 2

Context: ...        # nms on topk indices                     post_nms_inds = batched_nms(                         prop_boxes...

[View in documentation](modeling_deta.py_docs.md)

### `post_process_object_detection`

Occurrences: 2

Context: ...  possible padding). You can use [`~DetaProcessor.post_process_object_detection`] to retrieve the             unnormalized boundi...

[View in documentation](modeling_deta.py_docs.md)

### `postprocess_indices`

Occurrences: 4

Context: ...inds]             pos_pr_inds, pos_gt_inds = self.postprocess_indices(pos_pr_inds, pos_gt_inds, iou)             indice...

[View in documentation](modeling_deta.py_docs.md)

### `pr_inds`

Occurrences: 6

Context: ... return pos_idx, neg_idx   def sample_topk_per_gt(pr_inds, gt_inds, iou, k):     if len(gt_inds) == 0:     ...

[View in documentation](modeling_deta.py_docs.md)

### `pre_nms_inds`

Occurrences: 8

Context: ...          pre_nms_topk = 1000                     pre_nms_inds = []                     for lvl in range(len(spa...

[View in documentation](modeling_deta.py_docs.md)

### `pre_nms_topk`

Occurrences: 2

Context: ...     # pre-nms per-level topk                     pre_nms_topk = 1000                     pre_nms_inds = []     ...

[View in documentation](modeling_deta.py_docs.md)

### `pred_boxes`

Occurrences: 18

Context: ...ts (including no-object) for all queries.         pred_boxes (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_deta.py_docs.md)

### `pred_inds_with_highest_quality`

Occurrences: 2

Context: ... the use of         # `torch.nonzero`.         _, pred_inds_with_highest_quality = (match_quality_matrix == highest_quality_foreac...

[View in documentation](modeling_deta.py_docs.md)

### `pred_labels`

Occurrences: 1

Context: ...abels (Tensor[int8]): a vector of length N, where pred_labels[i] indicates                 whether a prediction...

[View in documentation](modeling_deta.py_docs.md)

### `prediction`

Occurrences: 10

Context: ...a negative log-likehood (cross-entropy) for class prediction and a             bounding box loss. The latter i...

[View in documentation](modeling_deta.py_docs.md)

### `prior_prob`

Occurrences: 3

Context: ...el, output_dim=4, num_layers=3         )          prior_prob = 0.01         bias_value = -math.log((1 - prior_...

[View in documentation](modeling_deta.py_docs.md)

### `proj_shape`

Occurrences: 4

Context: ...hidden_states_original), -1, batch_size)          proj_shape = (batch_size * self.num_heads, -1, self.head_dim...

[View in documentation](modeling_deta.py_docs.md)

### `prop_boxes_b`

Occurrences: 2

Context: ...  for b in range(batch_size):                     prop_boxes_b = proposal_boxes[b]                     prop_logi...

[View in documentation](modeling_deta.py_docs.md)

### `prop_logits_b`

Occurrences: 3

Context: ...p_boxes_b = proposal_boxes[b]                     prop_logits_b = proposal_logit[b]                      # pre-nm...

[View in documentation](modeling_deta.py_docs.md)

### `proposal_boxes`

Occurrences: 2

Context: ...      if self.assign_first_stage:                 proposal_boxes = center_to_corners_format(enc_outputs_coord_logi...

[View in documentation](modeling_deta.py_docs.md)

### `proposal_generator`

Occurrences: 1

Context: ...3cb2a5cc8f58e8ada9ae14cb41052/detectron2/modeling/proposal_generator/rpn.py#L181 class DetaStage1Assigner(nn.Module): ...

[View in documentation](modeling_deta.py_docs.md)

### `proposal_id`

Occurrences: 4

Context: ...sal_matcher(                 iou             )  # proposal_id -> highest_iou_gt_id, proposal_id -> [1 if iou > ...

[View in documentation](modeling_deta.py_docs.md)

### `proposal_ids`

Occurrences: 1

Context: ...   ) = self._sample_proposals(  # list of sampled proposal_ids, sampled_id -> [0, num_classes)+[bg_label]       ...

[View in documentation](modeling_deta.py_docs.md)

### `proposal_logit`

Occurrences: 3

Context: ...  topk = self.two_stage_num_proposals             proposal_logit = enc_outputs_class[..., 0]              if self....

[View in documentation](modeling_deta.py_docs.md)

### `proposal_matcher`

Occurrences: 2

Context: ...f.batch_size_per_image = num_queries         self.proposal_matcher = DetaMatcher(thresholds=[0.6], labels=[0, 1], al...

[View in documentation](modeling_deta.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ......modeling_utils import PreTrainedModel from ....pytorch_utils import meshgrid from ....utils import is_accelera...

[View in documentation](modeling_deta.py_docs.md)

### `q_per_l`

Occurrences: 2

Context: ... top Q/L indices for L levels                     q_per_l = topk // len(spatial_shapes)                    ...

[View in documentation](modeling_deta.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_deta.py_docs.md)

### `query_embed`

Occurrences: 6

Context: ...posal_pos_embed(topk_coords_logits)))             query_embed, target = torch.split(pos_trans_out, num_channels...

[View in documentation](modeling_deta.py_docs.md)

### `query_embeds`

Occurrences: 3

Context: ...t.append(pos_l)          # Create queries         query_embeds = None         if not self.config.two_stage:     ...

[View in documentation](modeling_deta.py_docs.md)

### `query_position_embeddings`

Occurrences: 2

Context: ...        if not config.two_stage:             self.query_position_embeddings = nn.Embedding(config.num_queries, config.d_model...

[View in documentation](modeling_deta.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...)          # get queries, keys and values         query_states = self.q_proj(hidden_states) * self.scaling      ...

[View in documentation](modeling_deta.py_docs.md)

### `reduce`

Occurrences: 3

Context: ...ort PartialState     from accelerate.utils import reduce  if is_vision_available():     from transformers....

[View in documentation](modeling_deta.py_docs.md)

### `ref_x`

Occurrences: 4

Context: ... in enumerate(spatial_shapes):             ref_y, ref_x = meshgrid(                 torch.linspace(0.5, h...

[View in documentation](modeling_deta.py_docs.md)

### `ref_y`

Occurrences: 4

Context: ... width) in enumerate(spatial_shapes):             ref_y, ref_x = meshgrid(                 torch.linspace...

[View in documentation](modeling_deta.py_docs.md)

### `reference_points`

Occurrences: 48

Context: ...mbeddings: Optional[torch.Tensor] = None,         reference_points=None,         spatial_shapes=None,         level_...

[View in documentation](modeling_deta.py_docs.md)

### `reference_points_input`

Occurrences: 3

Context: ... reference_points.shape[-1] == 4:                 reference_points_input = (                     reference_points[:, :, No...

[View in documentation](modeling_deta.py_docs.md)

### `reference_points_list`

Occurrences: 3

Context: ...ries, num_feature_levels, 2)`         """         reference_points_list = []         for level, (height, width) in enumer...

[View in documentation](modeling_deta.py_docs.md)

### `register_buffer`

Occurrences: 4

Context: ...self, n):         super().__init__()         self.register_buffer("weight", torch.ones(n))         self.register_bu...

[View in documentation](modeling_deta.py_docs.md)

### `replace_batch_norm`

Occurrences: 3

Context: ...ean * scale         return x * scale + bias   def replace_batch_norm(model):     r"""     Recursively replace all `tor...

[View in documentation](modeling_deta.py_docs.md)

### `replace_return_docstrings`

Occurrences: 3

Context: ... is_scipy_available,     is_vision_available,     replace_return_docstrings, ) from ....integrations.hub_kernels import use_k...

[View in documentation](modeling_deta.py_docs.md)

### `requests`

Occurrences: 4

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_deta.py_docs.md)

### `requires_backends`

Occurrences: 3

Context: ...ate_available, is_torchvision_available, logging, requires_backends from ....utils.backbone_utils import load_backbon...

[View in documentation](modeling_deta.py_docs.md)

### `requires_grad_`

Occurrences: 3

Context: ...ges.3" not in name:                     parameter.requires_grad_(False)          self.position_embedding = build_p...

[View in documentation](modeling_deta.py_docs.md)

### `return_cost_matrix`

Occurrences: 2

Context: ...ed_idxs]      def forward(self, outputs, targets, return_cost_matrix=False):         # COCO categories are from 1 to 9...

[View in documentation](modeling_deta.py_docs.md)

### `return_counts`

Occurrences: 1

Context: ...for each gt     gt_inds2, counts = gt_inds.unique(return_counts=True)     scores, pr_inds2 = iou[gt_inds2].topk(k...

[View in documentation](modeling_deta.py_docs.md)

### `return_dict`

Occurrences: 34

Context: ...rned tensors for             more detail.         return_dict (`bool`, *optional*):             Whether or not ...

[View in documentation](modeling_deta.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...       >>> inputs = image_processor(images=image, return_tensors="pt")          >>> outputs = model(**inputs)     ...

[View in documentation](modeling_deta.py_docs.md)

### `right_bottom`

Occurrences: 2

Context: ...oxes1[:, None, :2], boxes2[:, :2])  # [N,M,2]     right_bottom = torch.min(boxes1[:, None, 2:], boxes2[:, 2:])  ...

[View in documentation](modeling_deta.py_docs.md)

### `roi_heads`

Occurrences: 2

Context: ...3cb2a5cc8f58e8ada9ae14cb41052/detectron2/modeling/roi_heads/roi_heads.py#L123 class DetaStage2Assigner(nn.Mod...

[View in documentation](modeling_deta.py_docs.md)

### `rounding_mode`

Occurrences: 2

Context: ..._t = self.temperature ** (2 * torch.div(dim_t, 2, rounding_mode="floor") / self.embedding_dim)          pos_x = x...

[View in documentation](modeling_deta.py_docs.md)

### `row_embeddings`

Occurrences: 3

Context: ...dim=256):         super().__init__()         self.row_embeddings = nn.Embedding(50, embedding_dim)         self.co...

[View in documentation](modeling_deta.py_docs.md)

### `running_mean`

Occurrences: 6

Context: ...s", torch.zeros(n))         self.register_buffer("running_mean", torch.zeros(n))         self.register_buffer("r...

[View in documentation](modeling_deta.py_docs.md)

### `running_var`

Occurrences: 6

Context: ...n", torch.zeros(n))         self.register_buffer("running_var", torch.ones(n))      def _load_from_state_dict( ...

[View in documentation](modeling_deta.py_docs.md)

### `sample_topk_per_gt`

Occurrences: 3

Context: ...negative[perm2]     return pos_idx, neg_idx   def sample_topk_per_gt(pr_inds, gt_inds, iou, k):     if len(gt_inds) ==...

[View in documentation](modeling_deta.py_docs.md)

### `sampled_bg_idxs`

Occurrences: 2

Context: ...d_idxs) + self.bg_label          sampled_fg_idxs, sampled_bg_idxs = subsample_labels(             gt_classes, self....

[View in documentation](modeling_deta.py_docs.md)

### `sampled_fg_idxs`

Occurrences: 2

Context: ...zeros_like(matched_idxs) + self.bg_label          sampled_fg_idxs, sampled_bg_idxs = subsample_labels(             ...

[View in documentation](modeling_deta.py_docs.md)

### `sampled_gt_classes`

Occurrences: 2

Context: ...  (                 sampled_idxs,                 sampled_gt_classes,             ) = self._sample_proposals(  # list ...

[View in documentation](modeling_deta.py_docs.md)

### `sampled_id`

Occurrences: 1

Context: ...ample_proposals(  # list of sampled proposal_ids, sampled_id -> [0, num_classes)+[bg_label]                 ma...

[View in documentation](modeling_deta.py_docs.md)

### `sampled_idxs`

Occurrences: 5

Context: ...sitive_fraction, self.bg_label         )          sampled_idxs = torch.cat([sampled_fg_idxs, sampled_bg_idxs], d...

[View in documentation](modeling_deta.py_docs.md)

### `sampling_grid_l_`

Occurrences: 4

Context: ...num_heads, num_queries, num_points, 2             sampling_grid_l_ = sampling_grids[:, :, :, level_id].transpose(1, ...

[View in documentation](modeling_deta.py_docs.md)

### `sampling_grids`

Occurrences: 4

Context: ...t, width in value_spatial_shapes], dim=1)         sampling_grids = 2 * sampling_locations - 1         sampling_val...

[View in documentation](modeling_deta.py_docs.md)

### `sampling_locations`

Occurrences: 9

Context: ...ensor,         level_start_index: Tensor,         sampling_locations: Tensor,         attention_weights: Tensor,      ...

[View in documentation](modeling_deta.py_docs.md)

### `sampling_offsets`

Occurrences: 7

Context: ...ds         self.n_points = n_points          self.sampling_offsets = nn.Linear(config.d_model, num_heads * self.n_le...

[View in documentation](modeling_deta.py_docs.md)

### `sampling_value_l_`

Occurrences: 4

Context: ..., hidden_dim, num_queries, num_points             sampling_value_l_ = nn.functional.grid_sample(                 valu...

[View in documentation](modeling_deta.py_docs.md)

### `sampling_value_list`

Occurrences: 6

Context: ...mpling_grids = 2 * sampling_locations - 1         sampling_value_list = []         for level_id, (height, width) in enu...

[View in documentation](modeling_deta.py_docs.md)

### `scipy.optimize`

Occurrences: 1

Context: ...rt batched_nms  if is_scipy_available():     from scipy.optimize import linear_sum_assignment  logger = logging.ge...

[View in documentation](modeling_deta.py_docs.md)

### `second_residual`

Occurrences: 2

Context: ...self.self_attn_layer_norm(hidden_states)          second_residual = hidden_states          # Cross-Attention       ...

[View in documentation](modeling_deta.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...     self.embed_dim = config.d_model         self.self_attn = DetaMultiscaleDeformableAttention(             ...

[View in documentation](modeling_deta.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ...s=config.encoder_n_points,         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropo...

[View in documentation](modeling_deta.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_deta.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...bias)      def _shape(self, tensor: torch.Tensor, seq_len: int, batch_size: int):         return tensor.vie...

[View in documentation](modeling_deta.py_docs.md)

### `sequence_length`

Occurrences: 35

Context: ...state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):             Sequence of hidden-s...

[View in documentation](modeling_deta.py_docs.md)

### `set_low_quality_matches_`

Occurrences: 4

Context: ...y lower than                 high_threshold. See `set_low_quality_matches_` for more details.              For example,     ...

[View in documentation](modeling_deta.py_docs.md)

### `sigmoid_focal_loss`

Occurrences: 2

Context: ...ator + 1)     return loss.sum() / num_boxes   def sigmoid_focal_loss(inputs, targets, num_boxes, alpha: float = 0.25, ...

[View in documentation](modeling_deta.py_docs.md)

### `source_boxes`

Occurrences: 3

Context: ...self._get_source_permutation_idx(indices)         source_boxes = outputs["pred_boxes"][idx]         target_boxes...

[View in documentation](modeling_deta.py_docs.md)

### `source_flatten`

Occurrences: 6

Context: ...(source.shape[2:]) for source in sources]         source_flatten = [source.flatten(2).transpose(1, 2) for source i...

[View in documentation](modeling_deta.py_docs.md)

### `source_idx`

Occurrences: 2

Context: ...or i, (source, _) in enumerate(indices)])         source_idx = torch.cat([source for (source, _) in indices]) ...

[View in documentation](modeling_deta.py_docs.md)

### `source_len`

Occurrences: 10

Context: ..._states = value_states.view(*proj_shape)          source_len = key_states.size(1)          attn_weights = torc...

[View in documentation](modeling_deta.py_docs.md)

### `source_logits`

Occurrences: 11

Context: ...or("No logits were found in the outputs")         source_logits = outputs["logits"]          idx = self._get_sour...

[View in documentation](modeling_deta.py_docs.md)

### `source_seq_len`

Occurrences: 1

Context: ...size, seq_len] -> [batch_size, 1, target_seq_len, source_seq_len]             attention_mask = _prepare_4d_attenti...

[View in documentation](modeling_deta.py_docs.md)

### `spatial_shapes`

Occurrences: 44

Context: ...r] = None,         reference_points=None,         spatial_shapes=None,         level_start_index=None,         out...

[View in documentation](modeling_deta.py_docs.md)

### `state_dict`

Occurrences: 4

Context: ...n))      def _load_from_state_dict(         self, state_dict, prefix, local_metadata, strict, missing_keys, un...

[View in documentation](modeling_deta.py_docs.md)

### `subsample_labels`

Occurrences: 3

Context: ...e14cb41052/detectron2/modeling/sampling.py#L9 def subsample_labels(labels: torch.Tensor, num_samples: int, positive_...

[View in documentation](modeling_deta.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...s", r"DetaEncoderLayer", r"DetaDecoderLayer"]     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_deta.py_docs.md)

### `t_high`

Occurrences: 4

Context: ...ner(nn.Module):     def __init__(self, t_low=0.3, t_high=0.7, max_k=4):         super().__init__()        ...

[View in documentation](modeling_deta.py_docs.md)

### `t_low`

Occurrences: 4

Context: ...Stage1Assigner(nn.Module):     def __init__(self, t_low=0.3, t_high=0.7, max_k=4):         super().__init...

[View in documentation](modeling_deta.py_docs.md)

### `target_bbox`

Occurrences: 3

Context: ...cat([v["class_labels"] for v in targets])         target_bbox = torch.cat([v["boxes"] for v in targets])       ...

[View in documentation](modeling_deta.py_docs.md)

### `target_boxes`

Occurrences: 3

Context: ...source_boxes = outputs["pred_boxes"][idx]         target_boxes = torch.cat([t["boxes"][i] for t, (_, i) in zip(t...

[View in documentation](modeling_deta.py_docs.md)

### `target_classes`

Occurrences: 3

Context: ... for t, (_, J) in zip(targets, indices)])         target_classes = torch.full(             source_logits.shape[:2]...

[View in documentation](modeling_deta.py_docs.md)

### `target_classes_o`

Occurrences: 2

Context: ...self._get_source_permutation_idx(indices)         target_classes_o = torch.cat([t["class_labels"][J] for t, (_, J) i...

[View in documentation](modeling_deta.py_docs.md)

### `target_classes_onehot`

Occurrences: 5

Context: ...  target_classes[idx] = target_classes_o          target_classes_onehot = torch.zeros(             [source_logits.shape[0...

[View in documentation](modeling_deta.py_docs.md)

### `target_ids`

Occurrences: 3

Context: ...# Also concat the target labels and boxes         target_ids = torch.cat([v["class_labels"] for v in targets])...

[View in documentation](modeling_deta.py_docs.md)

### `target_idx`

Occurrences: 2

Context: ...or i, (_, target) in enumerate(indices)])         target_idx = torch.cat([target for (_, target) in indices]) ...

[View in documentation](modeling_deta.py_docs.md)

### `target_len`

Occurrences: 15

Context: ...e: Batch x Time x Channel"""          batch_size, target_len, embed_dim = hidden_states.size()         # add p...

[View in documentation](modeling_deta.py_docs.md)

### `target_lengths`

Occurrences: 2

Context: ...["logits"]         device = logits.device         target_lengths = torch.as_tensor([len(v["class_labels"]) for v i...

[View in documentation](modeling_deta.py_docs.md)

### `target_seq_len`

Occurrences: 1

Context: ...       # [batch_size, seq_len] -> [batch_size, 1, target_seq_len, source_seq_len]             attention_mask = _pr...

[View in documentation](modeling_deta.py_docs.md)

### `target_sizes`

Occurrences: 3

Context: ...l VOC format (xmin, ymin, xmax, ymax)         >>> target_sizes = torch.tensor([image.size[::-1]])         >>> re...

[View in documentation](modeling_deta.py_docs.md)

### `top_left`

Occurrences: 2

Context: ...}")     iou, union = box_iou(boxes1, boxes2)      top_left = torch.min(boxes1[:, None, :2], boxes2[:, :2])  ...

[View in documentation](modeling_deta.py_docs.md)

### `topk_coords_logits`

Occurrences: 5

Context: ...tputs_class[..., 0], topk, dim=1)[1]              topk_coords_logits = torch.gather(                 enc_outputs_coord...

[View in documentation](modeling_deta.py_docs.md)

### `topk_feats`

Occurrences: 2

Context: ...(pos_trans_out, num_channels, dim=2)              topk_feats = torch.stack(                 [object_query_embe...

[View in documentation](modeling_deta.py_docs.md)

### `topk_proposals`

Occurrences: 7

Context: ...ts.sigmoid().float()).clamp(0, 1)                 topk_proposals = []                 for b in range(batch_size): ...

[View in documentation](modeling_deta.py_docs.md)

### `torch`

Occurrences: 317

Context: ...aclass from typing import Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_deta.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F from torch import Tensor, nn  from .... impo...

[View in documentation](modeling_deta.py_docs.md)

### `torchvision.misc.ops`

Occurrences: 1

Context: ...affine parameters are fixed.      Copy-paste from torchvision.misc.ops with added eps before rqsrt, without which any ot...

[View in documentation](modeling_deta.py_docs.md)

### `torchvision.ops.boxes`

Occurrences: 1

Context: ...s_format  if is_torchvision_available():     from torchvision.ops.boxes import batched_nms  if is_scipy_available():     ...

[View in documentation](modeling_deta.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...import reduce  if is_vision_available():     from transformers.image_transforms import center_to_corners_format ...

[View in documentation](modeling_deta.py_docs.md)

### `transformers.image_transforms`

Occurrences: 1

Context: ...import reduce  if is_vision_available():     from transformers.image_transforms import center_to_corners_format  if is_torchvisio...

[View in documentation](modeling_deta.py_docs.md)

### `tuple_outputs`

Occurrences: 4

Context: ...s_coord_logits] if value is not None)             tuple_outputs = (init_reference_points,) + decoder_outputs + en...

[View in documentation](modeling_deta.py_docs.md)

### `two_stage`

Occurrences: 16

Context: ...ed when `config.with_box_refine=True` and `config.two_stage=True`):             Predicted bounding boxes scor...

[View in documentation](modeling_deta.py_docs.md)

### `two_stage_num_proposals`

Occurrences: 8

Context: ...icted bounding boxes scores where the top `config.two_stage_num_proposals` scoring bounding boxes are             picked as...

[View in documentation](modeling_deta.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t warnings from dataclasses import dataclass from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_deta.py_docs.md)

### `unexpected_keys`

Occurrences: 2

Context: ...ct, prefix, local_metadata, strict, missing_keys, unexpected_keys, error_msgs     ):         num_batches_tracked_ke...

[View in documentation](modeling_deta.py_docs.md)

### `unfreeze_backbone`

Occurrences: 1

Context: ...             param.requires_grad_(False)      def unfreeze_backbone(self):         for name, param in self.backbone.m...

[View in documentation](modeling_deta.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...rings, ) from ....integrations.hub_kernels import use_kernel_forward_from_hub from ....modeling_attn_mask_utils import _prepare...

[View in documentation](modeling_deta.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          hidden_states = inputs_embeds         hi...

[View in documentation](modeling_deta.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_deta.py_docs.md)

### `valid_height`

Occurrences: 4

Context: ...""          _, height, width = mask.shape         valid_height = torch.sum(mask[:, :, 0], 1)         valid_width...

[View in documentation](modeling_deta.py_docs.md)

### `valid_ratio`

Occurrences: 2

Context: ...tio_width = valid_width.to(dtype) / width         valid_ratio = torch.stack([valid_ratio_width, valid_ratio_hei...

[View in documentation](modeling_deta.py_docs.md)

### `valid_ratio_height`

Occurrences: 2

Context: ...valid_width = torch.sum(mask[:, 0, :], 1)         valid_ratio_height = valid_height.to(dtype) / height         valid_r...

[View in documentation](modeling_deta.py_docs.md)

### `valid_ratio_width`

Occurrences: 2

Context: ..._height = valid_height.to(dtype) / height         valid_ratio_width = valid_width.to(dtype) / width         valid_rat...

[View in documentation](modeling_deta.py_docs.md)

### `valid_ratios`

Occurrences: 23

Context: ...thod     def get_reference_points(spatial_shapes, valid_ratios, device):         """         Get reference point...

[View in documentation](modeling_deta.py_docs.md)

### `valid_width`

Occurrences: 4

Context: ...alid_height = torch.sum(mask[:, :, 0], 1)         valid_width = torch.sum(mask[:, 0, :], 1)         valid_ratio...

[View in documentation](modeling_deta.py_docs.md)

### `value_l_`

Occurrences: 4

Context: ...*num_heads, hidden_dim, height, width             value_l_ = (                 value_list[level_id]         ...

[View in documentation](modeling_deta.py_docs.md)

### `value_list`

Occurrences: 4

Context: ... num_points, _ = sampling_locations.shape         value_list = value.split([height * width for height, width i...

[View in documentation](modeling_deta.py_docs.md)

### `value_proj`

Occurrences: 4

Context: ...um_heads * self.n_levels * n_points)         self.value_proj = nn.Linear(config.d_model, config.d_model)      ...

[View in documentation](modeling_deta.py_docs.md)

### `value_spatial_shapes`

Occurrences: 6

Context: ...ard(         self,         value: Tensor,         value_spatial_shapes: Tensor,         level_start_index: Tensor,      ...

[View in documentation](modeling_deta.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...lf.k_proj(hidden_states), -1, batch_size)         value_states = self._shape(self.v_proj(hidden_states_original)...

[View in documentation](modeling_deta.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...ch DETA model."""  import copy import math import warnings from dataclasses import dataclass from typing imp...

[View in documentation](modeling_deta.py_docs.md)

### `weight_dict`

Occurrences: 7

Context: ... a weighted sum of the various losses             weight_dict = {"loss_ce": 1, "loss_bbox": self.config.bbox_lo...

[View in documentation](modeling_deta.py_docs.md)

### `width_height`

Occurrences: 8

Context: ...atch_size, -1, -1, -1) + 0.5) / scale             width_height = torch.ones_like(grid) * 0.05 * (2.0**level)    ...

[View in documentation](modeling_deta.py_docs.md)

### `width_values`

Occurrences: 2

Context: ...  height, width = pixel_values.shape[-2:]         width_values = torch.arange(width, device=pixel_values.device)...

[View in documentation](modeling_deta.py_docs.md)

### `with`

Occurrences: 43

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modeling_deta.py_docs.md)

### `with_box_refine`

Occurrences: 5

Context: ...g.num_labels)`, *optional*, returned when `config.with_box_refine=True` and `config.two_stage=True`):             P...

[View in documentation](modeling_deta.py_docs.md)

### `with_pos_embed`

Occurrences: 4

Context: ...nstant_(self.output_proj.bias.data, 0.0)      def with_pos_embed(self, tensor: torch.Tensor, position_embeddings: ...

[View in documentation](modeling_deta.py_docs.md)

### `world_size`

Occurrences: 3

Context: ...we have initialized the distributed state         world_size = 1         if is_accelerate_available():        ...

[View in documentation](modeling_deta.py_docs.md)

### `x_emb`

Occurrences: 2

Context: ...range(height, device=pixel_values.device)         x_emb = self.column_embeddings(width_values)         y_...

[View in documentation](modeling_deta.py_docs.md)

### `x_embed`

Occurrences: 5

Context: ...pixel_mask.cumsum(1, dtype=torch.float32)         x_embed = pixel_mask.cumsum(2, dtype=torch.float32)      ...

[View in documentation](modeling_deta.py_docs.md)

### `xavier_uniform_`

Occurrences: 3

Context: ...lf.attention_weights.bias.data, 0.0)         init.xavier_uniform_(self.value_proj.weight.data)         init.constan...

[View in documentation](modeling_deta.py_docs.md)

### `y_emb`

Occurrences: 2

Context: ...mb = self.column_embeddings(width_values)         y_emb = self.row_embeddings(height_values)         pos ...

[View in documentation](modeling_deta.py_docs.md)

### `y_embed`

Occurrences: 5

Context: ...aise ValueError("No pixel mask provided")         y_embed = pixel_mask.cumsum(1, dtype=torch.float32)      ...

[View in documentation](modeling_deta.py_docs.md)

### `zeros_like`

Occurrences: 3

Context: ...orch.bool:                 attention_mask = torch.zeros_like(attention_mask, dtype=attn_weights.dtype).masked_...

[View in documentation](modeling_deta.py_docs.md)

