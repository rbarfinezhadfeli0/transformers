# Keywords: modeling_eomt.py

**File**: `src/transformers/models/eomt/modeling_eomt.py`
**Keywords extracted**: 298

---

## Keyword Index

### `ACT2FN`

Occurrences: 4

Context: ...initialization as init from ...activations import ACT2FN from ...file_utils import ModelOutput, is_scipy_a...

[View in documentation](modeling_eomt.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...tCheckpointingLayer from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_eomt.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...tions.abc import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_eomt.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_eomt.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 1

Context: ...ies, _ = pred_logits.shape         criterion = nn.CrossEntropyLoss(weight=self.empty_weight)         idx = self._get...

[View in documentation](modeling_eomt.py_docs.md)

### `EomtAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class EomtAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_eomt.py_docs.md)

### `EomtConfig`

Occurrences: 12

Context: ...heck_model_inputs from .configuration_eomt import EomtConfig   if is_scipy_available():     from scipy.optimiz...

[View in documentation](modeling_eomt.py_docs.md)

### `EomtDropPath`

Occurrences: 2

Context: ...p_prob) * random_tensor     return output   class EomtDropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_eomt.py_docs.md)

### `EomtEmbeddings`

Occurrences: 3

Context: ...transpose(1, 2)         return embeddings   class EomtEmbeddings(nn.Module):     """     Construct the CLS token, ...

[View in documentation](modeling_eomt.py_docs.md)

### `EomtForUniversalSegmentation`

Occurrences: 2

Context: ...e/semantic/panoptic segmentation.     """ ) class EomtForUniversalSegmentation(EomtPreTrainedModel):     main_input_name = "pixe...

[View in documentation](modeling_eomt.py_docs.md)

### `EomtForUniversalSegmentationOutput`

Occurrences: 4

Context: ...(     custom_intro="""     Class for outputs of [`EomtForUniversalSegmentationOutput`].      This output can be directly passed to [`~...

[View in documentation](modeling_eomt.py_docs.md)

### `EomtHungarianMatcher`

Occurrences: 2

Context: ...rch/Eomt/blob/main/eomt/modeling/matcher.py class EomtHungarianMatcher(nn.Module):     """This class computes an assignm...

[View in documentation](modeling_eomt.py_docs.md)

### `EomtImageProcessor`

Occurrences: 4

Context: ...`].      This output can be directly passed to [`~EomtImageProcessor.post_process_semantic_segmentation`] or     [`~Eo...

[View in documentation](modeling_eomt.py_docs.md)

### `EomtLayer`

Occurrences: 4

Context: ...2         return self.weights_out(hidden)   class EomtLayer(GradientCheckpointingLayer):     """This correspo...

[View in documentation](modeling_eomt.py_docs.md)

### `EomtLayerNorm2d`

Occurrences: 2

Context: ...idden_states          return layer_output   class EomtLayerNorm2d(nn.LayerNorm):     def __init__(self, num_channel...

[View in documentation](modeling_eomt.py_docs.md)

### `EomtLayerScale`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class EomtLayerScale(nn.Module):     def __init__(self, config) -> Non...

[View in documentation](modeling_eomt.py_docs.md)

### `EomtLoss`

Occurrences: 2

Context: ...h/Eomt/blob/main/eomt/modeling/criterion.py class EomtLoss(nn.Module):     def __init__(self, config: EomtCo...

[View in documentation](modeling_eomt.py_docs.md)

### `EomtMLP`

Occurrences: 2

Context: ...str:         return f"p={self.drop_prob}"   class EomtMLP(nn.Module):     def __init__(self, config) -> Non...

[View in documentation](modeling_eomt.py_docs.md)

### `EomtMaskHead`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class EomtMaskHead(nn.Module):     def __init__(self, config: EomtCo...

[View in documentation](modeling_eomt.py_docs.md)

### `EomtMaskedAttentionDecoder`

Occurrences: 1

Context: ...gits from                 the inner layers of the EomtMaskedAttentionDecoder.          Returns:             losses (`dict[str,...

[View in documentation](modeling_eomt.py_docs.md)

### `EomtPatchEmbeddings`

Occurrences: 2

Context: ...rld_size, min=1)         return num_masks   class EomtPatchEmbeddings(nn.Module):     """     This class turns `pixel_v...

[View in documentation](modeling_eomt.py_docs.md)

### `EomtPreTrainedModel`

Occurrences: 3

Context: ...     return hidden_states   @auto_docstring class EomtPreTrainedModel(PreTrainedModel):     """     An abstract class t...

[View in documentation](modeling_eomt.py_docs.md)

### `EomtScaleBlock`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class EomtScaleBlock(nn.Module):     def __init__(self, config: EomtCo...

[View in documentation](modeling_eomt.py_docs.md)

### `EomtScaleLayer`

Occurrences: 2

Context: ...e(0, 3, 1, 2)         return hidden_state   class EomtScaleLayer(nn.Module):     def __init__(self, config: EomtCo...

[View in documentation](modeling_eomt.py_docs.md)

### `EomtSwiGLUFFN`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class EomtSwiGLUFFN(nn.Module):     def __init__(self, config) -> Non...

[View in documentation](modeling_eomt.py_docs.md)

### `FloatTensor`

Occurrences: 13

Context: ...els are present.     class_queries_logits (`torch.FloatTensor`):         A tensor of shape `(batch_size, num_qu...

[View in documentation](modeling_eomt.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ... requires_backends from ...modeling_layers import GradientCheckpointingLayer from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_eomt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...025 Mobile Perception Systems Lab at TU/e and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_eomt.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...      super().__init__()          self.norm1 = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_eomt.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ... fed to a model         class_labels (`list[torch.LongTensor]`, *optional*):             list of target class ...

[View in documentation](modeling_eomt.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...tivations import ACT2FN from ...file_utils import ModelOutput, is_scipy_available, requires_backends from ...mo...

[View in documentation](modeling_eomt.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...config.num_upscale_blocks         self.block = nn.ModuleList([EomtScaleLayer(config) for _ in range(self.num_b...

[View in documentation](modeling_eomt.py_docs.md)

### `Optional`

Occurrences: 17

Context: ...m dataclasses import dataclass from typing import Optional  import numpy as np import torch import torch.nn....

[View in documentation](modeling_eomt.py_docs.md)

### `PartialState`

Occurrences: 3

Context: ...ccelerate_available():     from accelerate import PartialState     from accelerate.utils import reduce   @datacl...

[View in documentation](modeling_eomt.py_docs.md)

### `PointRend`

Occurrences: 1

Context: ...om/facebookresearch/detectron2/blob/main/projects/PointRend/point_rend/point_features.py def sample_point(   ...

[View in documentation](modeling_eomt.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_eomt.py_docs.md)

### `Tensor`

Occurrences: 133

Context: ...import torch.nn.functional as F from torch import Tensor, nn  from ... import initialization as init from ...

[View in documentation](modeling_eomt.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, is_accelerate_available from ......

[View in documentation](modeling_eomt.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_eomt.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...t_mask == 0 and cost_dice == 0:             raise ValueError("All costs can't be 0")          self.num_points ...

[View in documentation](modeling_eomt.py_docs.md)

### `__init__`

Occurrences: 30

Context: ...nd thus treated as non-objects).     """      def __init__(         self, cost_class: float = 1.0, cost_mask...

[View in documentation](modeling_eomt.py_docs.md)

### `_disable_attention_mask`

Occurrences: 2

Context: ...ery tokens.                 attention_mask = self._disable_attention_mask(                     attention_mask,             ...

[View in documentation](modeling_eomt.py_docs.md)

### `_get_predictions_permutation_indices`

Occurrences: 3

Context: ...Loss(weight=self.empty_weight)         idx = self._get_predictions_permutation_indices(indices)  # shape of (batch_size, num_queries)   ...

[View in documentation](modeling_eomt.py_docs.md)

### `_get_targets_permutation_indices`

Occurrences: 2

Context: ...rmutation_indices(indices)         tgt_idx = self._get_targets_permutation_indices(indices)         # shape (batch_size * num_querie...

[View in documentation](modeling_eomt.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...omtAttention,     }      @torch.no_grad()     def _init_weights(self, module: nn.Module) -> None:         std = s...

[View in documentation](modeling_eomt.py_docs.md)

### `_max_by_axis`

Occurrences: 2

Context: ...   num_points=self.num_points,         )      def _max_by_axis(self, sizes: list[list[int]]) -> list[int]:      ...

[View in documentation](modeling_eomt.py_docs.md)

### `_pad_images_to_max_in_batch`

Occurrences: 2

Context: ..._tensor_list() in original implementation     def _pad_images_to_max_in_batch(self, tensors: list[Tensor]) -> tuple[Tensor, Ten...

[View in documentation](modeling_eomt.py_docs.md)

### `accelerate`

Occurrences: 2

Context: ...ssignment  if is_accelerate_available():     from accelerate import PartialState     from accelerate.utils imp...

[View in documentation](modeling_eomt.py_docs.md)

### `accelerate.utils`

Occurrences: 1

Context: ...     from accelerate import PartialState     from accelerate.utils import reduce   @dataclass @auto_docstring(     c...

[View in documentation](modeling_eomt.py_docs.md)

### `add_dim`

Occurrences: 4

Context: ...s: torch.Tensor, point_coordinates: torch.Tensor, add_dim=False, **kwargs ) -> torch.Tensor:     """     A ...

[View in documentation](modeling_eomt.py_docs.md)

### `align_corners`

Occurrences: 5

Context: ...k = sample_point(target_mask, target_coordinates, align_corners=False).squeeze(1)              pred_coordinates =...

[View in documentation](modeling_eomt.py_docs.md)

### `as_tensor`

Occurrences: 3

Context: ...or         matched_indices = [             (torch.as_tensor(i, dtype=torch.int64), torch.as_tensor(j, dtype=t...

[View in documentation](modeling_eomt.py_docs.md)

### `assigned_indices`

Occurrences: 2

Context: ...sing the hungarian algorithm in scipy             assigned_indices: tuple[np.array] = linear_sum_assignment(cost_mat...

[View in documentation](modeling_eomt.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...self.head_dim**-0.5         self.dropout = config.attention_dropout         self.is_causal = False          self.k_pr...

[View in documentation](modeling_eomt.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...um_heads, self.head_dim).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_eomt.py_docs.md)

### `attention_mask`

Occurrences: 19

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_eomt.py_docs.md)

### `attn_mask`

Occurrences: 4

Context: ...    @staticmethod     def _disable_attention_mask(attn_mask, prob, num_query_tokens, encoder_start_tokens, de...

[View in documentation](modeling_eomt.py_docs.md)

### `attn_mask_probs`

Occurrences: 3

Context: ...=self.weight_dict)          self.register_buffer("attn_mask_probs", torch.ones(config.num_blocks))          self.po...

[View in documentation](modeling_eomt.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_eomt.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     attn_weights = torch.matmul(query, key.transpose(-1, -2)) * sc...

[View in documentation](modeling_eomt.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, is_accelerate_available from ...utils.generic im...

[View in documentation](modeling_eomt.py_docs.md)

### `aux_outputs`

Occurrences: 3

Context: ...ary_predictions is not None:             for idx, aux_outputs in enumerate(auxiliary_predictions):             ...

[View in documentation](modeling_eomt.py_docs.md)

### `auxiliary_predictions`

Occurrences: 8

Context: ...        class_labels: list[torch.Tensor],         auxiliary_predictions: Optional[dict[str, torch.Tensor]] = None,     ) ...

[View in documentation](modeling_eomt.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...d     models.     """      config: EomtConfig     base_model_prefix = "eomt"     main_input_name = "pixel_values"    ...

[View in documentation](modeling_eomt.py_docs.md)

### `batch_indices`

Occurrences: 4

Context: ...  # Permute predictions following indices         batch_indices = torch.cat([torch.full_like(src, i) for i, (src,...

[View in documentation](modeling_eomt.py_docs.md)

### `batch_shape`

Occurrences: 3

Context: ...in tensors])         # compute final size         batch_shape = [len(tensors)] + max_size         batch_size, _...

[View in documentation](modeling_eomt.py_docs.md)

### `batch_size`

Occurrences: 39

Context: ...`torch.FloatTensor`):         A tensor of shape `(batch_size, num_queries, num_labels + 1)` representing the p...

[View in documentation](modeling_eomt.py_docs.md)

### `calculate_uncertainty`

Occurrences: 2

Context: ...  pred_masks,                 lambda logits: self.calculate_uncertainty(logits),                 self.num_points,        ...

[View in documentation](modeling_eomt.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...accelerate_available from ...utils.generic import check_model_inputs from .configuration_eomt import EomtConfig   if i...

[View in documentation](modeling_eomt.py_docs.md)

### `class_labels`

Occurrences: 24

Context: ...ensor,         mask_labels: torch.Tensor,         class_labels: torch.Tensor,     ) -> list[tuple[Tensor]]:     ...

[View in documentation](modeling_eomt.py_docs.md)

### `class_logits`

Occurrences: 2

Context: ...= logits[:, : self.config.num_queries, :]         class_logits = self.class_predictor(query_tokens)          pre...

[View in documentation](modeling_eomt.py_docs.md)

### `class_predictor`

Occurrences: 2

Context: ...lf.mask_head = EomtMaskHead(config)          self.class_predictor = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_eomt.py_docs.md)

### `class_queries_logits`

Occurrences: 27

Context: ...puted loss, returned when labels are present.     class_queries_logits (`torch.FloatTensor`):         A tensor of shape ...

[View in documentation](modeling_eomt.py_docs.md)

### `class_queries_logits_per_layer`

Occurrences: 4

Context: ...     """          masks_queries_logits_per_layer, class_queries_logits_per_layer = (), ()         attention_mask = None          i...

[View in documentation](modeling_eomt.py_docs.md)

### `class_weight`

Occurrences: 2

Context: ...mtHungarianMatcher(             cost_class=config.class_weight,             cost_dice=config.dice_weight,       ...

[View in documentation](modeling_eomt.py_docs.md)

### `cls_token`

Occurrences: 3

Context: ...self.patch_size = config.patch_size          self.cls_token = nn.Parameter(torch.randn(1, 1, config.hidden_si...

[View in documentation](modeling_eomt.py_docs.md)

### `cls_tokens`

Occurrences: 2

Context: ...ngs(pixel_values.to(dtype=target_dtype))          cls_tokens = self.cls_token.expand(batch_size, -1, -1)      ...

[View in documentation](modeling_eomt.py_docs.md)

### `collections.abc`

Occurrences: 4

Context: ...ions and # limitations under the License.  import collections.abc import math from collections.abc import Callable ...

[View in documentation](modeling_eomt.py_docs.md)

### `computes`

Occurrences: 1

Context: ...omtHungarianMatcher(nn.Module):     """This class computes an assignment between the labels and the predicti...

[View in documentation](modeling_eomt.py_docs.md)

### `configuration_eomt`

Occurrences: 1

Context: ... ...utils.generic import check_model_inputs from .configuration_eomt import EomtConfig   if is_scipy_available():     ...

[View in documentation](modeling_eomt.py_docs.md)

### `cost_class`

Occurrences: 9

Context: ...bjects).     """      def __init__(         self, cost_class: float = 1.0, cost_mask: float = 1.0, cost_dice: ...

[View in documentation](modeling_eomt.py_docs.md)

### `cost_dice`

Occurrences: 9

Context: ... cost_class: float = 1.0, cost_mask: float = 1.0, cost_dice: float = 1.0, num_points: int = 12544     ):     ...

[View in documentation](modeling_eomt.py_docs.md)

### `cost_mask`

Occurrences: 9

Context: ... __init__(         self, cost_class: float = 1.0, cost_mask: float = 1.0, cost_dice: float = 1.0, num_points:...

[View in documentation](modeling_eomt.py_docs.md)

### `cost_matrix`

Occurrences: 9

Context: ...mask)             # final cost matrix             cost_matrix = self.cost_mask * cost_mask + self.cost_class * ...

[View in documentation](modeling_eomt.py_docs.md)

### `cross_entropy`

Occurrences: 1

Context: ... **loss_mask** -- The loss computed using sigmoid cross_entropy loss on the predicted and ground truth           ...

[View in documentation](modeling_eomt.py_docs.md)

### `cross_entropy_loss`

Occurrences: 2

Context: ...rion = nn.BCEWithLogitsLoss(reduction="none")     cross_entropy_loss = criterion(inputs, labels)      loss = cross_ent...

[View in documentation](modeling_eomt.py_docs.md)

### `cross_entropy_loss_neg`

Occurrences: 2

Context: ... = criterion(inputs, torch.ones_like(inputs))     cross_entropy_loss_neg = criterion(inputs, torch.zeros_like(inputs))    ...

[View in documentation](modeling_eomt.py_docs.md)

### `cross_entropy_loss_pos`

Occurrences: 2

Context: ...rion = nn.BCEWithLogitsLoss(reduction="none")     cross_entropy_loss_pos = criterion(inputs, torch.ones_like(inputs))     ...

[View in documentation](modeling_eomt.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...s import reduce   @dataclass @auto_docstring(     custom_intro="""     Class for outputs of [`EomtForUniversalSe...

[View in documentation](modeling_eomt.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional  import numpy as np i...

[View in documentation](modeling_eomt.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Optional  imp...

[View in documentation](modeling_eomt.py_docs.md)

### `dice_loss`

Occurrences: 3

Context: ...""     A pair wise version of the dice loss, see `dice_loss` for usage.      Args:         inputs (`torch.Ten...

[View in documentation](modeling_eomt.py_docs.md)

### `dice_weight`

Occurrences: 2

Context: ...config.class_weight,             cost_dice=config.dice_weight,             cost_mask=config.mask_weight,       ...

[View in documentation](modeling_eomt.py_docs.md)

### `drop_path`

Occurrences: 5

Context: ...         return hidden_state * self.lambda1   def drop_path(input: torch.Tensor, drop_prob: float = 0.0, trai...

[View in documentation](modeling_eomt.py_docs.md)

### `drop_path_rate`

Occurrences: 2

Context: ...fig)         self.drop_path = EomtDropPath(config.drop_path_rate) if config.drop_path_rate > 0.0 else nn.Identity(...

[View in documentation](modeling_eomt.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...self.lambda1   def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_eomt.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...pout(embeddings)          return embeddings   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_eomt.py_docs.md)

### `elementwise_affine`

Occurrences: 1

Context: ...:         super().__init__(num_channels, eps=eps, elementwise_affine=affine)      def forward(self, hidden_state: torc...

[View in documentation](modeling_eomt.py_docs.md)

### `embed_dim`

Occurrences: 16

Context: ...nit__()         self.config = config         self.embed_dim = config.hidden_size         self.num_heads = con...

[View in documentation](modeling_eomt.py_docs.md)

### `empty_weight`

Occurrences: 5

Context: ...  self.eos_coef = config.no_object_weight         empty_weight = torch.ones(self.num_labels + 1)         empty_w...

[View in documentation](modeling_eomt.py_docs.md)

### `encoder_start_tokens`

Occurrences: 6

Context: ..._tokens = self.config.num_queries                 encoder_start_tokens = num_query_tokens + self.embeddings.num_prefix_t...

[View in documentation](modeling_eomt.py_docs.md)

### `eos_coef`

Occurrences: 2

Context: ... # Weight to apply to the null class         self.eos_coef = config.no_object_weight         empty_weight = ...

[View in documentation](modeling_eomt.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_eomt.py_docs.md)

### `fan_in`

Occurrences: 3

Context: ...      if module.bias is not None:                 fan_in, _ = torch.nn.init._calculate_fan_in_and_fan_out(...

[View in documentation](modeling_eomt.py_docs.md)

### `file_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...file_utils import ModelOutput, is_scipy_available, requires_...

[View in documentation](modeling_eomt.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...orch.full(             (batch_size, num_queries), fill_value=self.num_labels, dtype=torch.int64, device=pred_l...

[View in documentation](modeling_eomt.py_docs.md)

### `forward`

Occurrences: 16

Context: ...st_dice = cost_dice      @torch.no_grad()     def forward(         self,         masks_queries_logits: torc...

[View in documentation](modeling_eomt.py_docs.md)

### `from`

Occurrences: 25

Context: ...#           This file was automatically generated from src/transformers/models/eomt/modular_eomt.py. #  ...

[View in documentation](modeling_eomt.py_docs.md)

### `full_like`

Occurrences: 2

Context: ... indices         batch_indices = torch.cat([torch.full_like(src, i) for i, (src, _) in enumerate(indices)])  ...

[View in documentation](modeling_eomt.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...  patch_offsets=patch_offsets,         )      def get_input_embeddings(self):         return self.embeddings.patch_embed...

[View in documentation](modeling_eomt.py_docs.md)

### `get_loss`

Occurrences: 2

Context: ...loss *= weight          return loss_dict      def get_loss(self, loss_dict: dict[str, Tensor]) -> Tensor:   ...

[View in documentation](modeling_eomt.py_docs.md)

### `get_loss_dict`

Occurrences: 2

Context: ...g.num_blocks))          self.post_init()      def get_loss_dict(         self,         masks_queries_logits: Tens...

[View in documentation](modeling_eomt.py_docs.md)

### `get_num_masks`

Occurrences: 2

Context: ...r normalization purposes         num_masks = self.get_num_masks(class_labels, device=class_labels[0].device)     ...

[View in documentation](modeling_eomt.py_docs.md)

### `grid_height`

Occurrences: 1

Context: ...shape (batch_size, num_points, 2) or (batch_size, grid_height, grid_width,:         2)):             A tensor t...

[View in documentation](modeling_eomt.py_docs.md)

### `grid_sample`

Occurrences: 3

Context: ...    """     A wrapper around `torch.nn.functional.grid_sample` to support 3D point_coordinates tensors.      Ar...

[View in documentation](modeling_eomt.py_docs.md)

### `grid_size`

Occurrences: 3

Context: ...hidden_size, config.num_labels + 1)          self.grid_size = (config.image_size // config.patch_size, config...

[View in documentation](modeling_eomt.py_docs.md)

### `grid_width`

Occurrences: 1

Context: ...size, num_points, 2) or (batch_size, grid_height, grid_width,:         2)):             A tensor that contains...

[View in documentation](modeling_eomt.py_docs.md)

### `head_dim`

Occurrences: 6

Context: ...m_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_heads         if sel...

[View in documentation](modeling_eomt.py_docs.md)

### `height_and_width`

Occurrences: 3

Context: ...he computed loss between each pairs.     """      height_and_width = inputs.shape[1]      criterion = nn.BCEWithLogi...

[View in documentation](modeling_eomt.py_docs.md)

### `height_grid`

Occurrences: 1

Context: ...ls, num_points) or (batch_size, channels,         height_grid, width_grid):             A tensor that contains ...

[View in documentation](modeling_eomt.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...features, bias=True)         if isinstance(config.hidden_act, str):             self.activation = ACT2FN[confi...

[View in documentation](modeling_eomt.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 1

Context: ..._patches         self.dropout = nn.Dropout(config.hidden_dropout_prob)         self.num_prefix_tokens = 1 + config.num_...

[View in documentation](modeling_eomt.py_docs.md)

### `hidden_features`

Occurrences: 8

Context: ...tures = out_features = config.hidden_size         hidden_features = int(config.hidden_size * config.mlp_ratio)     ...

[View in documentation](modeling_eomt.py_docs.md)

### `hidden_size`

Occurrences: 35

Context: ...) of         shape `(batch_size, sequence_length, hidden_size)`. Hidden-states all layers of the model.     att...

[View in documentation](modeling_eomt.py_docs.md)

### `hidden_state`

Occurrences: 22

Context: ....ones(config.hidden_size))      def forward(self, hidden_state: torch.Tensor) -> torch.Tensor:         return hi...

[View in documentation](modeling_eomt.py_docs.md)

### `hidden_states`

Occurrences: 52

Context: ...states (final feature map) of the last layer.     hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_eomt.py_docs.md)

### `hidden_states_norm`

Occurrences: 2

Context: ...ch.Tensor] = None,     ) -> torch.Tensor:         hidden_states_norm = self.norm1(hidden_states)         self_attentio...

[View in documentation](modeling_eomt.py_docs.md)

### `https`

Occurrences: 3

Context: ...ional[list[torch.Tensor]] = None   # Adapted from https://github.com/facebookresearch/detectron2/blob/mai...

[View in documentation](modeling_eomt.py_docs.md)

### `image_size`

Occurrences: 13

Context: ...self, config):         super().__init__()         image_size, patch_size = config.image_size, config.patch_siz...

[View in documentation](modeling_eomt.py_docs.md)

### `importance_sample_ratio`

Occurrences: 6

Context: ...mple_ratio = config.oversample_ratio         self.importance_sample_ratio = config.importance_sample_ratio          self.ma...

[View in documentation](modeling_eomt.py_docs.md)

### `in_features`

Occurrences: 4

Context: ...nfig) -> None:         super().__init__()         in_features = out_features = config.hidden_size         hidde...

[View in documentation](modeling_eomt.py_docs.md)

### `index_i`

Occurrences: 3

Context: ... A list of size batch_size, containing tuples of (index_i, index_j)             where:                 - in...

[View in documentation](modeling_eomt.py_docs.md)

### `index_j`

Occurrences: 3

Context: ...f size batch_size, containing tuples of (index_i, index_j)             where:                 - index_i is ...

[View in documentation](modeling_eomt.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...s F from torch import Tensor, nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_eomt.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...le: nn.Module) -> None:         std = self.config.initializer_range         if isinstance(module, (nn.Linear, nn.Conv...

[View in documentation](modeling_eomt.py_docs.md)

### `input_features`

Occurrences: 3

Context: ...oint_rend/point_features.py def sample_point(     input_features: torch.Tensor, point_coordinates: torch.Tensor, a...

[View in documentation](modeling_eomt.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...= "eomt"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = F...

[View in documentation](modeling_eomt.py_docs.md)

### `interpolated_logits`

Occurrences: 6

Context: ...pe=torch.bool,                 )                  interpolated_logits = F.interpolate(masks_queries_logits, size=self.g...

[View in documentation](modeling_eomt.py_docs.md)

### `is_accelerate_available`

Occurrences: 3

Context: ....utils import TransformersKwargs, auto_docstring, is_accelerate_available from ...utils.generic import check_model_inputs f...

[View in documentation](modeling_eomt.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ...f.dropout = config.attention_dropout         self.is_causal = False          self.k_proj = nn.Linear(self.emb...

[View in documentation](modeling_eomt.py_docs.md)

### `is_scipy_available`

Occurrences: 2

Context: ...ort ACT2FN from ...file_utils import ModelOutput, is_scipy_available, requires_backends from ...modeling_layers import...

[View in documentation](modeling_eomt.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...pout         self.is_causal = False          self.k_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_eomt.py_docs.md)

### `kaiming_uniform_`

Occurrences: 1

Context: ...nn.Conv2d, nn.ConvTranspose2d)):             init.kaiming_uniform_(module.weight, a=math.sqrt(5))             if mod...

[View in documentation](modeling_eomt.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_eomt.py_docs.md)

### `kernel_size`

Occurrences: 3

Context: ...projection = nn.Conv2d(num_channels, hidden_size, kernel_size=patch_size, stride=patch_size)      def forward(s...

[View in documentation](modeling_eomt.py_docs.md)

### `labels`

Occurrences: 42

Context: ...ional*):         The computed loss, returned when labels are present.     class_queries_logits (`torch.Flo...

[View in documentation](modeling_eomt.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...ng the proposed masks for each         query.     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, num_c...

[View in documentation](modeling_eomt.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...= self.embeddings(pixel_values)          for idx, layer_module in enumerate(self.layers):             if idx == ...

[View in documentation](modeling_eomt.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ...tate.permute(0, 2, 3, 1)         hidden_state = F.layer_norm(hidden_state, self.normalized_shape, self.weight,...

[View in documentation](modeling_eomt.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...rm1 = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.attention = EomtAttention(config)  ...

[View in documentation](modeling_eomt.py_docs.md)

### `layer_output`

Occurrences: 8

Context: ...norm is also applied after self-attention         layer_output = self.norm2(hidden_states)         layer_output ...

[View in documentation](modeling_eomt.py_docs.md)

### `layerscale_value`

Occurrences: 2

Context: ...it__()         self.lambda1 = nn.Parameter(config.layerscale_value * torch.ones(config.hidden_size))      def forwar...

[View in documentation](modeling_eomt.py_docs.md)

### `linear_sum_assignment`

Occurrences: 2

Context: ...scipy_available():     from scipy.optimize import linear_sum_assignment  if is_accelerate_available():     from accelerat...

[View in documentation](modeling_eomt.py_docs.md)

### `loss_ce`

Occurrences: 2

Context: ..._transposed = pred_logits.transpose(1, 2)         loss_ce = criterion(pred_logits_transposed, target_classe...

[View in documentation](modeling_eomt.py_docs.md)

### `loss_cross_entropy`

Occurrences: 4

Context: ...or` containing the following key:             - **loss_cross_entropy** -- The loss computed using cross entropy on the...

[View in documentation](modeling_eomt.py_docs.md)

### `loss_dice`

Occurrences: 4

Context: ...round truth.               masks.             - **loss_dice** -- The loss computed using dice loss on the pre...

[View in documentation](modeling_eomt.py_docs.md)

### `loss_dict`

Occurrences: 11

Context: ...x_outputs["class_queries_logits"]                 loss_dict = self.forward(masks_queries_logits, class_querie...

[View in documentation](modeling_eomt.py_docs.md)

### `loss_key`

Occurrences: 2

Context: ...ight in self.weight_dict.items():             for loss_key, loss in loss_dict.items():                 if ke...

[View in documentation](modeling_eomt.py_docs.md)

### `loss_labels`

Occurrences: 2

Context: ...    return padded_tensors, padding_masks      def loss_labels(         self, class_queries_logits: Tensor, clas...

[View in documentation](modeling_eomt.py_docs.md)

### `loss_mask`

Occurrences: 4

Context: ...orch.Tensor` containing two keys:             - **loss_mask** -- The loss computed using sigmoid cross entrop...

[View in documentation](modeling_eomt.py_docs.md)

### `loss_masks`

Occurrences: 2

Context: ...entropy": loss_ce}         return losses      def loss_masks(         self,         masks_queries_logits: torc...

[View in documentation](modeling_eomt.py_docs.md)

### `loss_neg`

Occurrences: 2

Context: ...ntropy_loss_pos / height_and_width, labels.T)     loss_neg = torch.matmul(cross_entropy_loss_neg / height_an...

[View in documentation](modeling_eomt.py_docs.md)

### `loss_pos`

Occurrences: 2

Context: ... criterion(inputs, torch.zeros_like(inputs))      loss_pos = torch.matmul(cross_entropy_loss_pos / height_an...

[View in documentation](modeling_eomt.py_docs.md)

### `main_input_name`

Occurrences: 2

Context: ...ig: EomtConfig     base_model_prefix = "eomt"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_eomt.py_docs.md)

### `mask_head`

Occurrences: 2

Context: ...scale_block = EomtScaleBlock(config)         self.mask_head = EomtMaskHead(config)          self.class_predic...

[View in documentation](modeling_eomt.py_docs.md)

### `mask_labels`

Occurrences: 21

Context: ...      class_queries_logits: torch.Tensor,         mask_labels: torch.Tensor,         class_labels: torch.Tensor...

[View in documentation](modeling_eomt.py_docs.md)

### `mask_logits`

Occurrences: 2

Context: ...kens = self.upscale_block(prefix_tokens)          mask_logits = torch.einsum("bqc, bchw -> bqhw", query_tokens,...

[View in documentation](modeling_eomt.py_docs.md)

### `mask_weight`

Occurrences: 2

Context: ...=config.dice_weight,             cost_mask=config.mask_weight,             num_points=self.num_points,         ...

[View in documentation](modeling_eomt.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...          attention_mask = attention_mask.float().masked_fill(~attention_mask, -1e9)              hidden_states...

[View in documentation](modeling_eomt.py_docs.md)

### `masks_queries_logits`

Occurrences: 29

Context: ...needed because we incorporate the null class.     masks_queries_logits (`torch.FloatTensor`):         A tensor of shape ...

[View in documentation](modeling_eomt.py_docs.md)

### `masks_queries_logits_per_layer`

Occurrences: 4

Context: ...s for semantic segmentation.         """          masks_queries_logits_per_layer, class_queries_logits_per_layer = (), ()         ...

[View in documentation](modeling_eomt.py_docs.md)

### `matched_indices`

Occurrences: 3

Context: ...g the target masks.          Returns:             matched_indices (`list[tuple[Tensor]]`): A list of size batch_siz...

[View in documentation](modeling_eomt.py_docs.md)

### `math`

Occurrences: 3

Context: ...under the License.  import collections.abc import math from collections.abc import Callable from datacla...

[View in documentation](modeling_eomt.py_docs.md)

### `max_size`

Occurrences: 2

Context: ...      # get the maximum size in the batch         max_size = self._max_by_axis([list(tensor.shape) for tenso...

[View in documentation](modeling_eomt.py_docs.md)

### `mlp_ratio`

Occurrences: 2

Context: ...hidden_features = int(config.hidden_size * config.mlp_ratio)         self.fc1 = nn.Linear(in_features, hidden...

[View in documentation](modeling_eomt.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...ut, is_scipy_available, requires_backends from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_eomt.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_eomt.py_docs.md)

### `modular_eomt`

Occurrences: 2

Context: ...cally generated from src/transformers/models/eomt/modular_eomt.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_eomt.py_docs.md)

### `nan_to_num`

Occurrences: 1

Context: ...ch.tensor(-1e10))             cost_matrix = torch.nan_to_num(cost_matrix, 0)             # do the assignment u...

[View in documentation](modeling_eomt.py_docs.md)

### `nested_tensor_from_tensor_list`

Occurrences: 1

Context: ...], item)         return maxes      # Adapted from nested_tensor_from_tensor_list() in original implementation     def _pad_images_...

[View in documentation](modeling_eomt.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...sk         self.cost_dice = cost_dice      @torch.no_grad()     def forward(         self,         masks_qu...

[View in documentation](modeling_eomt.py_docs.md)

### `no_object`

Occurrences: 1

Context: ... efficiency reasons, the labels don't include the no_object. Because of this, in general, there are more     ...

[View in documentation](modeling_eomt.py_docs.md)

### `no_object_weight`

Occurrences: 1

Context: ... to the null class         self.eos_coef = config.no_object_weight         empty_weight = torch.ones(self.num_labels...

[View in documentation](modeling_eomt.py_docs.md)

### `norm_hidden_states`

Occurrences: 2

Context: ...ig.num_blocks] > 0             ):                 norm_hidden_states = self.layernorm(hidden_states)                 m...

[View in documentation](modeling_eomt.py_docs.md)

### `normalized_shape`

Occurrences: 1

Context: ...   hidden_state = F.layer_norm(hidden_state, self.normalized_shape, self.weight, self.bias, self.eps)         hidden...

[View in documentation](modeling_eomt.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...onfig.hidden_size         self.num_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.nu...

[View in documentation](modeling_eomt.py_docs.md)

### `num_blocks`

Occurrences: 7

Context: ...tConfig):         super().__init__()         self.num_blocks = config.num_upscale_blocks         self.block = ...

[View in documentation](modeling_eomt.py_docs.md)

### `num_boxes`

Occurrences: 5

Context: ...inates for P sampled points.         """          num_boxes = logits.shape[0]         num_points_sampled = in...

[View in documentation](modeling_eomt.py_docs.md)

### `num_channels`

Occurrences: 14

Context: ...state (`torch.FloatTensor` of shape `(batch_size, num_channels, height, width)`):         Last hidden states (fi...

[View in documentation](modeling_eomt.py_docs.md)

### `num_heads`

Occurrences: 10

Context: ...sor)` (one for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`. Self...

[View in documentation](modeling_eomt.py_docs.md)

### `num_hidden_layers`

Occurrences: 7

Context: ...config)         self.config = config         self.num_hidden_layers = config.num_hidden_layers         self.embedding...

[View in documentation](modeling_eomt.py_docs.md)

### `num_labels`

Occurrences: 16

Context: ...     A tensor of shape `(batch_size, num_queries, num_labels + 1)` representing the proposed classes for each ...

[View in documentation](modeling_eomt.py_docs.md)

### `num_masks`

Occurrences: 19

Context: ...s   def dice_loss(inputs: Tensor, labels: Tensor, num_masks: int) -> Tensor:     r"""     Compute the DICE lo...

[View in documentation](modeling_eomt.py_docs.md)

### `num_patches`

Occurrences: 7

Context: ...c.Iterable) else (patch_size, patch_size)         num_patches = (image_size[1] // patch_size[1]) * (image_size[...

[View in documentation](modeling_eomt.py_docs.md)

### `num_points`

Occurrences: 16

Context: ...coordinates (`torch.Tensor` of shape (batch_size, num_points, 2) or (batch_size, grid_height, grid_width,:    ...

[View in documentation](modeling_eomt.py_docs.md)

### `num_points_sampled`

Occurrences: 3

Context: ... """          num_boxes = logits.shape[0]         num_points_sampled = int(num_points * oversample_ratio)          # G...

[View in documentation](modeling_eomt.py_docs.md)

### `num_prefix_tokens`

Occurrences: 3

Context: ....Dropout(config.hidden_dropout_prob)         self.num_prefix_tokens = 1 + config.num_register_tokens  # 1 for [CLS]  ...

[View in documentation](modeling_eomt.py_docs.md)

### `num_processes`

Occurrences: 1

Context: ...asks)                 world_size = PartialState().num_processes          num_masks = torch.clamp(num_masks / worl...

[View in documentation](modeling_eomt.py_docs.md)

### `num_queries`

Occurrences: 24

Context: ...Tensor`):         A tensor of shape `(batch_size, num_queries, num_labels + 1)` representing the proposed class...

[View in documentation](modeling_eomt.py_docs.md)

### `num_query_tokens`

Occurrences: 8

Context: ...ts.size(1), -1                 )                  num_query_tokens = self.config.num_queries                 encoder...

[View in documentation](modeling_eomt.py_docs.md)

### `num_random_points`

Occurrences: 3

Context: ...int(importance_sample_ratio * num_points)         num_random_points = num_points - num_uncertain_points          idx ...

[View in documentation](modeling_eomt.py_docs.md)

### `num_register_tokens`

Occurrences: 2

Context: ...ister_tokens = nn.Parameter(torch.zeros(1, config.num_register_tokens, config.hidden_size))          self.patch_embeddi...

[View in documentation](modeling_eomt.py_docs.md)

### `num_target_boxes`

Occurrences: 4

Context: ...`torch.Tensor`):                 A tensor of dim `num_target_boxes` (where num_target_boxes is the number of ground-...

[View in documentation](modeling_eomt.py_docs.md)

### `num_uncertain_points`

Occurrences: 4

Context: ...ies = uncertainty_function(point_logits)          num_uncertain_points = int(importance_sample_ratio * num_points)      ...

[View in documentation](modeling_eomt.py_docs.md)

### `num_upscale_blocks`

Occurrences: 1

Context: ...per().__init__()         self.num_blocks = config.num_upscale_blocks         self.block = nn.ModuleList([EomtScaleLaye...

[View in documentation](modeling_eomt.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ort dataclass from typing import Optional  import numpy as np import torch import torch.nn.functional as ...

[View in documentation](modeling_eomt.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ... cross_entropy_loss_pos = criterion(inputs, torch.ones_like(inputs))     cross_entropy_loss_neg = criterion(i...

[View in documentation](modeling_eomt.py_docs.md)

### `out_features`

Occurrences: 4

Context: ...         super().__init__()         in_features = out_features = config.hidden_size         hidden_features = in...

[View in documentation](modeling_eomt.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...near(self.embed_dim, self.embed_dim)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_eomt.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...(torch.FloatTensor))`, *optional*, returned when `output_attentions=True` is passed or when `config.output_attentions...

[View in documentation](modeling_eomt.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modeling_eomt.py_docs.md)

### `oversample_ratio`

Occurrences: 6

Context: ...num_points = config.train_num_points         self.oversample_ratio = config.oversample_ratio         self.importance...

[View in documentation](modeling_eomt.py_docs.md)

### `padded_tensor`

Occurrences: 2

Context: ...o the size of the biggest one         for tensor, padded_tensor, padding_mask in zip(tensors, padded_tensors, pad...

[View in documentation](modeling_eomt.py_docs.md)

### `padded_tensors`

Occurrences: 3

Context: ....dtype         device = tensors[0].device         padded_tensors = torch.zeros(batch_shape, dtype=dtype, device=de...

[View in documentation](modeling_eomt.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...call, so it looses the flag             if module.padding_idx is not None and not getattr(module.weight, "_is_h...

[View in documentation](modeling_eomt.py_docs.md)

### `padding_mask`

Occurrences: 2

Context: ...he biggest one         for tensor, padded_tensor, padding_mask in zip(tensors, padded_tensors, padding_masks):  ...

[View in documentation](modeling_eomt.py_docs.md)

### `padding_masks`

Occurrences: 3

Context: ...(batch_shape, dtype=dtype, device=device)         padding_masks = torch.ones((batch_size, height, width), dtype=t...

[View in documentation](modeling_eomt.py_docs.md)

### `pair_wise_dice_loss`

Occurrences: 2

Context: ...tures.squeeze(3)      return point_features   def pair_wise_dice_loss(inputs: Tensor, labels: Tensor) -> Tensor:     ""...

[View in documentation](modeling_eomt.py_docs.md)

### `pair_wise_sigmoid_cross_entropy_loss`

Occurrences: 2

Context: ...or + 1) / (denominator + 1)     return loss   def pair_wise_sigmoid_cross_entropy_loss(inputs: torch.Tensor, labels: torch.Tensor) -> to...

[View in documentation](modeling_eomt.py_docs.md)

### `patch_embeddings`

Occurrences: 5

Context: ...gister_tokens, config.hidden_size))          self.patch_embeddings = EomtPatchEmbeddings(config)         num_patches...

[View in documentation](modeling_eomt.py_docs.md)

### `patch_offsets`

Occurrences: 6

Context: ... Attentions weights from transformer decoder.     patch_offsets (`list[torch.Tensor]`, *optional*):         list ...

[View in documentation](modeling_eomt.py_docs.md)

### `patch_size`

Occurrences: 17

Context: ...):         super().__init__()         image_size, patch_size = config.image_size, config.patch_size         nu...

[View in documentation](modeling_eomt.py_docs.md)

### `pixel_values`

Occurrences: 13

Context: ...eddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channels, height, wid...

[View in documentation](modeling_eomt.py_docs.md)

### `point_coordinates`

Occurrences: 23

Context: ...f sample_point(     input_features: torch.Tensor, point_coordinates: torch.Tensor, add_dim=False, **kwargs ) -> torch...

[View in documentation](modeling_eomt.py_docs.md)

### `point_features`

Occurrences: 6

Context: ...etectron2/blob/main/projects/PointRend/point_rend/point_features.py def sample_point(     input_features: torch.Te...

[View in documentation](modeling_eomt.py_docs.md)

### `point_labels`

Occurrences: 3

Context: ...portance_sample_ratio,             )              point_labels = sample_point(target_masks, point_coordinates, a...

[View in documentation](modeling_eomt.py_docs.md)

### `point_logits`

Occurrences: 5

Context: ...dinates, align_corners=False).squeeze(1)          point_logits = sample_point(pred_masks, point_coordinates, ali...

[View in documentation](modeling_eomt.py_docs.md)

### `point_rend`

Occurrences: 1

Context: ...kresearch/detectron2/blob/main/projects/PointRend/point_rend/point_features.py def sample_point(     input_fea...

[View in documentation](modeling_eomt.py_docs.md)

### `point_uncertainties`

Occurrences: 2

Context: ...e sampled prediction values of the points         point_uncertainties = uncertainty_function(point_logits)          num...

[View in documentation](modeling_eomt.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...g.num_register_tokens  # 1 for [CLS]         self.position_embeddings = nn.Embedding(num_patches, config.hidden_size)  ...

[View in documentation](modeling_eomt.py_docs.md)

### `position_ids`

Occurrences: 2

Context: ...config.hidden_size)         self.register_buffer("position_ids", torch.arange(num_patches).expand((1, -1)), pers...

[View in documentation](modeling_eomt.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...bs", torch.ones(config.num_blocks))          self.post_init()      def get_loss_dict(         self,         m...

[View in documentation](modeling_eomt.py_docs.md)

### `post_process_instance_segmentation`

Occurrences: 1

Context: ...antic_segmentation`] or     [`~EomtImageProcessor.post_process_instance_segmentation`] or     [`~EomtImageProcessor.post_process_panop...

[View in documentation](modeling_eomt.py_docs.md)

### `post_process_panoptic_segmentation`

Occurrences: 1

Context: ...tance_segmentation`] or     [`~EomtImageProcessor.post_process_panoptic_segmentation`] to compute final segmentation maps. Please, see...

[View in documentation](modeling_eomt.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 1

Context: ...t can be directly passed to [`~EomtImageProcessor.post_process_semantic_segmentation`] or     [`~EomtImageProcessor.post_process_insta...

[View in documentation](modeling_eomt.py_docs.md)

### `pred_coordinates`

Occurrences: 2

Context: ...tes, align_corners=False).squeeze(1)              pred_coordinates = point_coordinates.repeat(pred_mask.shape[0], 1,...

[View in documentation](modeling_eomt.py_docs.md)

### `pred_logits`

Occurrences: 4

Context: ...cted and ground truth labels.         """         pred_logits = class_queries_logits         batch_size, num_qu...

[View in documentation](modeling_eomt.py_docs.md)

### `pred_logits_transposed`

Occurrences: 2

Context: ... -> (batch_size, num_labels, num_queries)         pred_logits_transposed = pred_logits.transpose(1, 2)         loss_ce = c...

[View in documentation](modeling_eomt.py_docs.md)

### `pred_mask`

Occurrences: 10

Context: ...= class_queries_logits[i].softmax(-1)             pred_mask = masks_queries_logits[i]              # Compute ...

[View in documentation](modeling_eomt.py_docs.md)

### `pred_masks`

Occurrences: 6

Context: ...(batch_size * num_queries, height, width)         pred_masks = masks_queries_logits[src_idx]         # shape (...

[View in documentation](modeling_eomt.py_docs.md)

### `pred_probs`

Occurrences: 2

Context: ...]         for i in range(batch_size):             pred_probs = class_queries_logits[i].softmax(-1)            ...

[View in documentation](modeling_eomt.py_docs.md)

### `predict`

Occurrences: 3

Context: ...masks_queries_logits, class_queries_logits = self.predict(norm_hidden_states)                  masks_querie...

[View in documentation](modeling_eomt.py_docs.md)

### `predictions_indices`

Occurrences: 2

Context: ...) for i, (src, _) in enumerate(indices)])         predictions_indices = torch.cat([src for (src, _) in indices])       ...

[View in documentation](modeling_eomt.py_docs.md)

### `prefix_tokens`

Occurrences: 9

Context: ...its = self.class_predictor(query_tokens)          prefix_tokens = logits[:, self.config.num_queries + self.embedd...

[View in documentation](modeling_eomt.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_eomt.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...near(self.embed_dim, self.embed_dim)         self.q_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_eomt.py_docs.md)

### `query_tokens`

Occurrences: 5

Context: ... def predict(self, logits: torch.Tensor):         query_tokens = logits[:, : self.config.num_queries, :]        ...

[View in documentation](modeling_eomt.py_docs.md)

### `random_queries`

Occurrences: 2

Context: ...queries to disable based on the probs             random_queries = torch.rand(attn_mask.shape[0], num_query_tokens...

[View in documentation](modeling_eomt.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_eomt.py_docs.md)

### `reduce`

Occurrences: 2

Context: ...ort PartialState     from accelerate.utils import reduce   @dataclass @auto_docstring(     custom_intro=""...

[View in documentation](modeling_eomt.py_docs.md)

### `register_buffer`

Occurrences: 3

Context: ...    empty_weight[-1] = self.eos_coef         self.register_buffer("empty_weight", empty_weight)          # pointwis...

[View in documentation](modeling_eomt.py_docs.md)

### `register_tokens`

Occurrences: 5

Context: ...rch.randn(1, 1, config.hidden_size))         self.register_tokens = nn.Parameter(torch.zeros(1, config.num_register...

[View in documentation](modeling_eomt.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...ile_utils import ModelOutput, is_scipy_available, requires_backends from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_eomt.py_docs.md)

### `sample_point`

Occurrences: 6

Context: ...ojects/PointRend/point_rend/point_features.py def sample_point(     input_features: torch.Tensor, point_coordina...

[View in documentation](modeling_eomt.py_docs.md)

### `sample_points_using_uncertainty`

Occurrences: 2

Context: ...h.no_grad():             point_coordinates = self.sample_points_using_uncertainty(                 pred_masks,                 lamb...

[View in documentation](modeling_eomt.py_docs.md)

### `scipy.optimize`

Occurrences: 1

Context: ...rt EomtConfig   if is_scipy_available():     from scipy.optimize import linear_sum_assignment  if is_accelerate_av...

[View in documentation](modeling_eomt.py_docs.md)

### `self_attention_output`

Occurrences: 4

Context: ...n_states_norm = self.norm1(hidden_states)         self_attention_output, _ = self.attention(hidden_states_norm, attention...

[View in documentation](modeling_eomt.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...states` (patch embeddings) of shape `(batch_size, seq_length, hidden_size)` to be consumed by a     Transforme...

[View in documentation](modeling_eomt.py_docs.md)

### `sequence_length`

Occurrences: 3

Context: ...put of each stage) of         shape `(batch_size, sequence_length, hidden_size)`. Hidden-states all layers of the m...

[View in documentation](modeling_eomt.py_docs.md)

### `sequence_output`

Occurrences: 3

Context: ...er_module(hidden_states, attention_mask)          sequence_output = self.layernorm(hidden_states)          masks_qu...

[View in documentation](modeling_eomt.py_docs.md)

### `sigmoid_cross_entropy_loss`

Occurrences: 4

Context: ...pair wise version of the cross entropy loss, see `sigmoid_cross_entropy_loss` for usage.      Args:         inputs (`torch.Ten...

[View in documentation](modeling_eomt.py_docs.md)

### `src_idx`

Occurrences: 2

Context: ...d truth,               masks.         """         src_idx = self._get_predictions_permutation_indices(indic...

[View in documentation](modeling_eomt.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = False     _no_split_modules = ["EomtLayer"]    ...

[View in documentation](modeling_eomt.py_docs.md)

### `target_classes`

Occurrences: 4

Context: ...  )  # shape of (batch_size, num_queries)         target_classes = torch.full(             (batch_size, num_querie...

[View in documentation](modeling_eomt.py_docs.md)

### `target_classes_o`

Occurrences: 2

Context: ...es)  # shape of (batch_size, num_queries)         target_classes_o = torch.cat(             [target[j] for target, (...

[View in documentation](modeling_eomt.py_docs.md)

### `target_coordinates`

Occurrences: 2

Context: ..._points, 2, device=pred_mask.device)              target_coordinates = point_coordinates.repeat(target_mask.shape[0], ...

[View in documentation](modeling_eomt.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ... batch_size, _, _, _ = pixel_values.shape         target_dtype = self.patch_embeddings.projection.weight.dtype  ...

[View in documentation](modeling_eomt.py_docs.md)

### `target_indices`

Occurrences: 2

Context: ...) for i, (_, tgt) in enumerate(indices)])         target_indices = torch.cat([tgt for (_, tgt) in indices])       ...

[View in documentation](modeling_eomt.py_docs.md)

### `target_mask`

Occurrences: 8

Context: ...ass = -pred_probs[:, class_labels[i]]             target_mask = mask_labels[i].to(pred_mask)             target...

[View in documentation](modeling_eomt.py_docs.md)

### `target_masks`

Occurrences: 7

Context: ...k the targets to the num_labels dimension         target_masks, _ = self._pad_images_to_max_in_batch(mask_labels...

[View in documentation](modeling_eomt.py_docs.md)

### `tgt_idx`

Occurrences: 2

Context: ..._predictions_permutation_indices(indices)         tgt_idx = self._get_targets_permutation_indices(indices) ...

[View in documentation](modeling_eomt.py_docs.md)

### `torch`

Occurrences: 178

Context: ...typing import Optional  import numpy as np import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_eomt.py_docs.md)

### `torch.nn.functional`

Occurrences: 3

Context: ... Optional  import numpy as np import torch import torch.nn.functional as F from torch import Tensor, nn  from ... impor...

[View in documentation](modeling_eomt.py_docs.md)

### `train_num_points`

Occurrences: 1

Context: ... loss parameters         self.num_points = config.train_num_points         self.oversample_ratio = config.oversample...

[View in documentation](modeling_eomt.py_docs.md)

### `transformer`

Occurrences: 1

Context: ..._length)`. Self and Cross Attentions weights from transformer decoder.     patch_offsets (`list[torch.Tensor]`,...

[View in documentation](modeling_eomt.py_docs.md)

### `trunc_normal_`

Occurrences: 1

Context: ...nstance(module, EomtEmbeddings):             init.trunc_normal_(module.cls_token, mean=0.0, std=std)             ...

[View in documentation](modeling_eomt.py_docs.md)

### `turns`

Occurrences: 1

Context: ...atchEmbeddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channel...

[View in documentation](modeling_eomt.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional  import numpy as np import torch ...

[View in documentation](modeling_eomt.py_docs.md)

### `uncertainty_function`

Occurrences: 3

Context: ...      self,         logits: torch.Tensor,         uncertainty_function,         num_points: int,         oversample_rati...

[View in documentation](modeling_eomt.py_docs.md)

### `uncertainty_scores`

Occurrences: 2

Context: ...he highest uncertainty score.         """         uncertainty_scores = -(torch.abs(logits))         return uncertainty...

[View in documentation](modeling_eomt.py_docs.md)

### `upscale_block`

Occurrences: 2

Context: ...n range(config.num_hidden_layers)])          self.upscale_block = EomtScaleBlock(config)         self.mask_head =...

[View in documentation](modeling_eomt.py_docs.md)

### `use_auxiliary_loss`

Occurrences: 2

Context: ... torch.Tensor]`, *optional*):                 if `use_auxiliary_loss` was set to `true` in [`EomtConfig`], then it con...

[View in documentation](modeling_eomt.py_docs.md)

### `use_swiglu_ffn`

Occurrences: 1

Context: ...ze, eps=config.layer_norm_eps)          if config.use_swiglu_ffn:             self.mlp = EomtSwiGLUFFN(config)    ...

[View in documentation](modeling_eomt.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...near(self.embed_dim, self.embed_dim)         self.v_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_eomt.py_docs.md)

### `weight_dict`

Occurrences: 9

Context: ...dule):     def __init__(self, config: EomtConfig, weight_dict: dict[str, float]):         """         The Eomt ...

[View in documentation](modeling_eomt.py_docs.md)

### `weights_in`

Occurrences: 2

Context: ...den_features * 2 / 3) + 7) // 8 * 8          self.weights_in = nn.Linear(in_features, 2 * hidden_features, bia...

[View in documentation](modeling_eomt.py_docs.md)

### `weights_out`

Occurrences: 2

Context: ...res, 2 * hidden_features, bias=True)         self.weights_out = nn.Linear(hidden_features, out_features, bias=T...

[View in documentation](modeling_eomt.py_docs.md)

### `width_grid`

Occurrences: 1

Context: ...s) or (batch_size, channels,         height_grid, width_grid):             A tensor that contains features for...

[View in documentation](modeling_eomt.py_docs.md)

### `world_size`

Occurrences: 3

Context: ..._masks, dtype=torch.float, device=device)         world_size = 1         if is_accelerate_available():        ...

[View in documentation](modeling_eomt.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ... cross_entropy_loss_neg = criterion(inputs, torch.zeros_like(inputs))      loss_pos = torch.matmul(cross_entro...

[View in documentation](modeling_eomt.py_docs.md)

