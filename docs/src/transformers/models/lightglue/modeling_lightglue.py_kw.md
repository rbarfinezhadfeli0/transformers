# Keywords: modeling_lightglue.py

**File**: `src/transformers/models/lightglue/modeling_lightglue.py`
**Keywords extracted**: 219

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...n import pad_sequence  from ...activations import ACT2FN from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_lightglue.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...lashAttentionKwargs from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_lightglue.py_docs.md)

### `AutoModelForKeypointDetection`

Occurrences: 2

Context: ...can_return_tuple from ..auto.modeling_auto import AutoModelForKeypointDetection from .configuration_lightglue import LightGlueCon...

[View in documentation](modeling_lightglue.py_docs.md)

### `BoolTensor`

Occurrences: 1

Context: ... are removed and at which layer.     mask (`torch.BoolTensor` of shape `(batch_size, num_keypoints)`):        ...

[View in documentation](modeling_lightglue.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...ns under the License. from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_lightglue.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...2FN from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_lightglue.py_docs.md)

### `FloatTensor`

Occurrences: 16

Context: ...ingOutput(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*):         Loss compu...

[View in documentation](modeling_lightglue.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_lightglue.py_docs.md)

### `IntTensor`

Occurrences: 2

Context: ...ted keypoints in a given image.     prune (`torch.IntTensor` of shape `(batch_size, num_keypoints)`):        ...

[View in documentation](modeling_lightglue.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ... config.hidden_size)         self.layer_norm = nn.LayerNorm(config.intermediate_size, elementwise_affine=True...

[View in documentation](modeling_lightglue.py_docs.md)

### `LightGlue`

Occurrences: 5

Context: ...   custom_intro="""     Base class for outputs of LightGlue keypoint matching models. Due to the nature of ke...

[View in documentation](modeling_lightglue.py_docs.md)

### `LightGlueAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class LightGlueAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_lightglue.py_docs.md)

### `LightGlueConfig`

Occurrences: 9

Context: ...intDetection from .configuration_lightglue import LightGlueConfig   @dataclass @auto_docstring(     custom_intro=""...

[View in documentation](modeling_lightglue.py_docs.md)

### `LightGlueForKeypointMatching`

Occurrences: 2

Context: ... outputting the matching of them.     """ ) class LightGlueForKeypointMatching(LightGluePreTrainedModel):     """     LightGlue ...

[View in documentation](modeling_lightglue.py_docs.md)

### `LightGlueKeypointMatchingOutput`

Occurrences: 3

Context: ...eypoint     matching information.     """ ) class LightGlueKeypointMatchingOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_lightglue.py_docs.md)

### `LightGlueMLP`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class LightGlueMLP(nn.Module):     def __init__(self, config: LightG...

[View in documentation](modeling_lightglue.py_docs.md)

### `LightGlueMatchAssignmentLayer`

Occurrences: 2

Context: ...chability1.squeeze(-1))     return scores   class LightGlueMatchAssignmentLayer(nn.Module):     def __init__(self, config: LightG...

[View in documentation](modeling_lightglue.py_docs.md)

### `LightGluePositionalEncoder`

Occurrences: 2

Context: ...Optional[tuple[torch.FloatTensor]] = None   class LightGluePositionalEncoder(nn.Module):     def __init__(self, config: LightG...

[View in documentation](modeling_lightglue.py_docs.md)

### `LightGluePreTrainedModel`

Occurrences: 3

Context: ...(-1)         return token   @auto_docstring class LightGluePreTrainedModel(PreTrainedModel):     """     An abstract class t...

[View in documentation](modeling_lightglue.py_docs.md)

### `LightGlueTokenConfidenceLayer`

Occurrences: 2

Context: ...).squeeze(-1)         return matchability   class LightGlueTokenConfidenceLayer(nn.Module):     def __init__(self, config: LightG...

[View in documentation](modeling_lightglue.py_docs.md)

### `LightGlueTransformerLayer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class LightGlueTransformerLayer(nn.Module):     def __init__(self, config: LightG...

[View in documentation](modeling_lightglue.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...torch.FloatTensor,         labels: Optional[torch.LongTensor] = None,         output_attentions: Optional[bool...

[View in documentation](modeling_lightglue.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring from ...utils...

[View in documentation](modeling_lightglue.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...der(config)          self.transformer_layers = nn.ModuleList(             [LightGlueTransformerLayer(config, l...

[View in documentation](modeling_lightglue.py_docs.md)

### `Optional`

Occurrences: 27

Context: ...m dataclasses import dataclass from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modeling_lightglue.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_lightglue.py_docs.md)

### `SuperGlue`

Occurrences: 1

Context: ...tector such as     SuperPoint. It is based on the SuperGlue architecture and is designed to be lightweight an...

[View in documentation](modeling_lightglue.py_docs.md)

### `SuperPoint`

Occurrences: 1

Context: ...g detections from a keypoint detector such as     SuperPoint. It is based on the SuperGlue architecture and is...

[View in documentation](modeling_lightglue.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...s import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring from ...utils.generic import can_...

[View in documentation](modeling_lightglue.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, TransformersKwa...

[View in documentation](modeling_lightglue.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...         if labels is not None:             raise ValueError("LightGlue is not trainable, no labels should be ...

[View in documentation](modeling_lightglue.py_docs.md)

### `__init__`

Occurrences: 14

Context: ...ss LightGluePositionalEncoder(nn.Module):     def __init__(self, config: LightGlueConfig):         super()._...

[View in documentation](modeling_lightglue.py_docs.md)

### `_concat_early_stopped_outputs`

Occurrences: 2

Context: ...runed_indices, pruned_mask, prune_output      def _concat_early_stopped_outputs(         self,         early_stops_indices,      ...

[View in documentation](modeling_lightglue.py_docs.md)

### `_do_final_keypoint_pruning`

Occurrences: 2

Context: ...nts_iterations, matches, matching_scores      def _do_final_keypoint_pruning(         self,         indices: torch.Tensor,    ...

[View in documentation](modeling_lightglue.py_docs.md)

### `_do_layer_keypoint_pruning`

Occurrences: 2

Context: ...reshold(layer_index)         return keep      def _do_layer_keypoint_pruning(         self,         descriptors: torch.Tensor,...

[View in documentation](modeling_lightglue.py_docs.md)

### `_get_confidence_threshold`

Occurrences: 3

Context: ... 1)]         )          self.post_init()      def _get_confidence_threshold(self, layer_index: int) -> float:         """scal...

[View in documentation](modeling_lightglue.py_docs.md)

### `_get_early_stopped_image_pairs`

Occurrences: 2

Context: ...ed_descriptors, keypoint_encoding_output      def _get_early_stopped_image_pairs(         self, keypoint_confidences: torch.Tensor...

[View in documentation](modeling_lightglue.py_docs.md)

### `_get_keypoint_matching`

Occurrences: 3

Context: ...bool)         return early_stopped_pairs      def _get_keypoint_matching(self, descriptors, mask, layer_index, early_stops...

[View in documentation](modeling_lightglue.py_docs.md)

### `_get_pruning_mask`

Occurrences: 2

Context: ...         return matches, matching_scores      def _get_pruning_mask(self, confidences: torch.Tensor, scores: torch.Te...

[View in documentation](modeling_lightglue.py_docs.md)

### `_keypoint_processing`

Occurrences: 2

Context: ...         return np.clip(threshold, 0, 1)      def _keypoint_processing(         self, descriptors: torch.Tensor, keypoin...

[View in documentation](modeling_lightglue.py_docs.md)

### `_match_image_pair`

Occurrences: 2

Context: ...       return _matches, _matching_scores      def _match_image_pair(         self,         keypoints: torch.Tensor,  ...

[View in documentation](modeling_lightglue.py_docs.md)

### `absolute_keypoints`

Occurrences: 6

Context: ...  mask = mask.reshape(batch_size, 2, -1)          absolute_keypoints = keypoints.clone()         absolute_keypoints[:,...

[View in documentation](modeling_lightglue.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...nit__()         self.config = config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn...

[View in documentation](modeling_lightglue.py_docs.md)

### `all_attentions`

Occurrences: 9

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          if o...

[View in documentation](modeling_lightglue.py_docs.md)

### `all_hidden_states`

Occurrences: 11

Context: ...Tensor]], Optional[tuple[torch.Tensor]]]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_lightglue.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ..., x1], dim=-1).flatten(-2)     return rot_x   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_lightglue.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ....num_attention_heads * self.head_dim, bias=config.attention_bias         )         self.k_proj = nn.Linear(       ...

[View in documentation](modeling_lightglue.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...  self.scaling = self.head_dim**-0.5         self.attention_dropout = config.attention_dropout         self.is_causal...

[View in documentation](modeling_lightglue.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ..._emb(query_states, key_states, cos, sin)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_lightglue.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_lightglue.py_docs.md)

### `attention_output`

Occurrences: 2

Context: ...ors.shape          # Self attention block         attention_output, self_attentions = self.self_attention(          ...

[View in documentation](modeling_lightglue.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_lightglue.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_lightglue.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ... ...utils import ModelOutput, TransformersKwargs, auto_docstring from ...utils.generic import can_return_tuple fro...

[View in documentation](modeling_lightglue.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ... models.     """      config: LightGlueConfig     base_model_prefix = "lightglue"     main_input_name = "pixel_values...

[View in documentation](modeling_lightglue.py_docs.md)

### `batch_first`

Occurrences: 4

Context: ..._mask = (             pad_sequence(pruned_tensor, batch_first=True)             for pruned_tensor in [pruned_de...

[View in documentation](modeling_lightglue.py_docs.md)

### `batch_size`

Occurrences: 61

Context: ...ning.     matches (`torch.FloatTensor` of shape `(batch_size, 2, num_matches)`):         Index of keypoint mat...

[View in documentation](modeling_lightglue.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...args, auto_docstring from ...utils.generic import can_return_tuple from ..auto.modeling_auto import AutoModelForKeyp...

[View in documentation](modeling_lightglue.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_lightglue.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_lightglue.py_docs.md)

### `configuration_lightglue`

Occurrences: 1

Context: ...g_auto import AutoModelForKeypointDetection from .configuration_lightglue import LightGlueConfig   @dataclass @auto_docstri...

[View in documentation](modeling_lightglue.py_docs.md)

### `cross_attention`

Occurrences: 2

Context: ...self.self_mlp = LightGlueMLP(config)         self.cross_attention = LightGlueAttention(config, layer_idx)         s...

[View in documentation](modeling_lightglue.py_docs.md)

### `cross_attention_hidden_states`

Occurrences: 2

Context: ...tes          if output_hidden_states:             cross_attention_hidden_states = (cross_intermediate_states, cross_output_states...

[View in documentation](modeling_lightglue.py_docs.md)

### `cross_attention_output`

Occurrences: 2

Context: ...       )          # Cross attention block         cross_attention_output, cross_attentions = self.cross_attention(        ...

[View in documentation](modeling_lightglue.py_docs.md)

### `cross_attentions`

Occurrences: 2

Context: ...s attention block         cross_attention_output, cross_attentions = self.cross_attention(             self_attentio...

[View in documentation](modeling_lightglue.py_docs.md)

### `cross_intermediate_states`

Occurrences: 3

Context: ...t_attentions=output_attentions,         )         cross_intermediate_states = torch.cat([self_attention_descriptors, cross_at...

[View in documentation](modeling_lightglue.py_docs.md)

### `cross_mlp`

Occurrences: 2

Context: ...ightGlueAttention(config, layer_idx)         self.cross_mlp = LightGlueMLP(config)      def forward(         ...

[View in documentation](modeling_lightglue.py_docs.md)

### `cross_output_states`

Occurrences: 3

Context: ...riptors, cross_attention_output], dim=-1)         cross_output_states = self.cross_mlp(cross_intermediate_states)      ...

[View in documentation](modeling_lightglue.py_docs.md)

### `current_attention_mask`

Occurrences: 2

Context: ... if is_cross_attention else hidden_states         current_attention_mask = encoder_attention_mask if is_cross_attention el...

[View in documentation](modeling_lightglue.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...ntion = encoder_hidden_states is not None         current_states = encoder_hidden_states if is_cross_attention els...

[View in documentation](modeling_lightglue.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...LightGlueConfig   @dataclass @auto_docstring(     custom_intro="""     Base class for outputs of LightGlue keypo...

[View in documentation](modeling_lightglue.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import numpy ...

[View in documentation](modeling_lightglue.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...icense. from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_lightglue.py_docs.md)

### `depth_confidence`

Occurrences: 4

Context: ..._threshold = config.filter_threshold         self.depth_confidence = config.depth_confidence         self.width_conf...

[View in documentation](modeling_lightglue.py_docs.md)

### `descriptor_decoder_dim`

Occurrences: 1

Context: ..._descriptor_dim = config.keypoint_detector_config.descriptor_decoder_dim         self.descriptor_dim = config.descriptor_d...

[View in documentation](modeling_lightglue.py_docs.md)

### `descriptor_dim`

Occurrences: 23

Context: ...__()         self.projector = nn.Linear(2, config.descriptor_dim // config.num_attention_heads // 2, bias=False)  ...

[View in documentation](modeling_lightglue.py_docs.md)

### `descriptors_matchability`

Occurrences: 2

Context: ...     batch_size, _, _ = descriptors.shape         descriptors_matchability = self.match_assignment_layers[layer_index].get_m...

[View in documentation](modeling_lightglue.py_docs.md)

### `do_early_stop`

Occurrences: 3

Context: ...# keypoints is above a certain threshold.         do_early_stop = self.depth_confidence > 0         # Keypoint pr...

[View in documentation](modeling_lightglue.py_docs.md)

### `do_keypoint_pruning`

Occurrences: 5

Context: ...e keypoints is below a certain threshold.         do_keypoint_pruning = self.width_confidence > 0          early_stops_...

[View in documentation](modeling_lightglue.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_lightglue.py_docs.md)

### `early_stopped_image_indices`

Occurrences: 2

Context: ...ed_pairs.repeat_interleave(2)                     early_stopped_image_indices = image_indices[early_stops]                     ...

[View in documentation](modeling_lightglue.py_docs.md)

### `early_stopped_matches`

Occurrences: 2

Context: ... = image_indices[early_stops]                     early_stopped_matches, early_stopped_matching_scores = self._get_keypoi...

[View in documentation](modeling_lightglue.py_docs.md)

### `early_stopped_matching_scores`

Occurrences: 2

Context: ...stops]                     early_stopped_matches, early_stopped_matching_scores = self._get_keypoint_matching(                   ...

[View in documentation](modeling_lightglue.py_docs.md)

### `early_stopped_pairs`

Occurrences: 9

Context: ...hold).float().sum(dim=1) / num_points             early_stopped_pairs = ratio_confident > self.depth_confidence        ...

[View in documentation](modeling_lightglue.py_docs.md)

### `early_stops`

Occurrences: 12

Context: ...nt_matching(self, descriptors, mask, layer_index, early_stops=None):         if early_stops is not None:       ...

[View in documentation](modeling_lightglue.py_docs.md)

### `early_stops_indices`

Occurrences: 11

Context: ...ncat_early_stopped_outputs(         self,         early_stops_indices,         final_pruned_keypoints_indices,         ...

[View in documentation](modeling_lightglue.py_docs.md)

### `elementwise_affine`

Occurrences: 1

Context: ...yer_norm = nn.LayerNorm(config.intermediate_size, elementwise_affine=True)      def forward(self, hidden_states: torch...

[View in documentation](modeling_lightglue.py_docs.md)

### `encoder_attention_mask`

Occurrences: 5

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modeling_lightglue.py_docs.md)

### `encoder_hidden_states`

Occurrences: 6

Context: ...tion_mask: Optional[torch.Tensor] = None,         encoder_hidden_states: Optional[torch.Tensor] = None,         encoder_a...

[View in documentation](modeling_lightglue.py_docs.md)

### `extended_attention_mask`

Occurrences: 3

Context: ...             if mask is not None:                 extended_attention_mask = self.get_extended_attention_mask(mask, input_sh...

[View in documentation](modeling_lightglue.py_docs.md)

### `filter_threshold`

Occurrences: 3

Context: ...um_layers = config.num_hidden_layers         self.filter_threshold = config.filter_threshold         self.depth_conf...

[View in documentation](modeling_lightglue.py_docs.md)

### `final_projection`

Occurrences: 2

Context: ...scriptor_dim = config.descriptor_dim         self.final_projection = nn.Linear(self.descriptor_dim, self.descriptor_...

[View in documentation](modeling_lightglue.py_docs.md)

### `final_pruned_keypoints_indices`

Occurrences: 11

Context: ...       self,         early_stops_indices,         final_pruned_keypoints_indices,         final_pruned_keypoints_iterations,      ...

[View in documentation](modeling_lightglue.py_docs.md)

### `final_pruned_keypoints_iterations`

Occurrences: 14

Context: ...,         final_pruned_keypoints_indices,         final_pruned_keypoints_iterations,         matches,         matching_scores,     ):...

[View in documentation](modeling_lightglue.py_docs.md)

### `forward`

Occurrences: 13

Context: ...ig.num_attention_heads // 2, bias=False)      def forward(         self, keypoints: torch.Tensor, output_hi...

[View in documentation](modeling_lightglue.py_docs.md)

### `from`

Occurrences: 27

Context: ...#           This file was automatically generated from src/transformers/models/lightglue/modular_lightgl...

[View in documentation](modeling_lightglue.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...keypoint_detector = AutoModelForKeypointDetection.from_config(             config.keypoint_detector_config, tru...

[View in documentation](modeling_lightglue.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...e:                 extended_attention_mask = self.get_extended_attention_mask(mask, input_shape)             else:             ...

[View in documentation](modeling_lightglue.py_docs.md)

### `get_matchability`

Occurrences: 2

Context: ...0, matchability_1)         return scores      def get_matchability(self, descriptors: torch.Tensor) -> torch.Tensor:...

[View in documentation](modeling_lightglue.py_docs.md)

### `get_matches_from_scores`

Occurrences: 2

Context: ...flash_attn = True     _supports_sdpa = True   def get_matches_from_scores(scores: torch.Tensor, threshold: float) -> tuple[...

[View in documentation](modeling_lightglue.py_docs.md)

### `head_dim`

Occurrences: 16

Context: ...osition_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the shape [ba...

[View in documentation](modeling_lightglue.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn.Linear(config.intermediate...

[View in documentation](modeling_lightglue.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_lightglue.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...elf.head_dim = getattr(config, "head_dim", config.hidden_size // config.num_attention_heads)         self.num_k...

[View in documentation](modeling_lightglue.py_docs.md)

### `hidden_states`

Occurrences: 28

Context: ...ne are keypoint matching         information.     hidden_states (`Tuple[torch.FloatTensor, ...]`, *optional*):   ...

[View in documentation](modeling_lightglue.py_docs.md)

### `image`

Occurrences: 9

Context: ...umber of keypoints is not fixed and can vary from image to image, which makes batching non-trivial. In th...

[View in documentation](modeling_lightglue.py_docs.md)

### `image_indices`

Occurrences: 4

Context: ...s, self.keypoint_detector_descriptor_dim)         image_indices = torch.arange(batch_size * 2, device=device)    ...

[View in documentation](modeling_lightglue.py_docs.md)

### `image_pairs`

Occurrences: 1

Context: ...tes)          # Reshape hidden_states to group by image_pairs :         #   (batch_size, num_keypoints, descrip...

[View in documentation](modeling_lightglue.py_docs.md)

### `image_shape`

Occurrences: 1

Context: ...     Normalize keypoints locations based on image image_shape      Args:         keypoints (`torch.Tensor` of s...

[View in documentation](modeling_lightglue.py_docs.md)

### `initial_num_keypoints`

Occurrences: 7

Context: ... device = keypoints.device         batch_size, _, initial_num_keypoints, _ = keypoints.shape         num_points_per_pair ...

[View in documentation](modeling_lightglue.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...ghtglue"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = F...

[View in documentation](modeling_lightglue.py_docs.md)

### `input_projection`

Occurrences: 3

Context: ...eypoint_detector_descriptor_dim:             self.input_projection = nn.Linear(self.keypoint_detector_descriptor_dim...

[View in documentation](modeling_lightglue.py_docs.md)

### `input_shape`

Occurrences: 6

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_lightglue.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...g.hidden_act]         self.fc1 = nn.Linear(config.intermediate_size, config.intermediate_size)         self.fc2 = nn....

[View in documentation](modeling_lightglue.py_docs.md)

### `intermediate_states`

Occurrences: 3

Context: ...t_attentions=output_attentions,         )         intermediate_states = torch.cat([descriptors, attention_output], dim=...

[View in documentation](modeling_lightglue.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...n_dropout = config.attention_dropout         self.is_causal = True          self.q_proj = nn.Linear(         ...

[View in documentation](modeling_lightglue.py_docs.md)

### `is_cross_attention`

Occurrences: 3

Context: ...ates).view(hidden_shape).transpose(1, 2)          is_cross_attention = encoder_hidden_states is not None         curre...

[View in documentation](modeling_lightglue.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_lightglue.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.k_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_lightglue.py_docs.md)

### `key_states`

Occurrences: 7

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_lightglue.py_docs.md)

### `keypoint_confidences`

Occurrences: 13

Context: ...def _get_early_stopped_image_pairs(         self, keypoint_confidences: torch.Tensor, layer_index: int, mask: torch.Tens...

[View in documentation](modeling_lightglue.py_docs.md)

### `keypoint_detections`

Occurrences: 2

Context: ...(batch_size * 2, channels, height, width)         keypoint_detections = self.keypoint_detector(pixel_values)          k...

[View in documentation](modeling_lightglue.py_docs.md)

### `keypoint_detector`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.keypoint_detector = AutoModelForKeypointDetection.from_config(     ...

[View in documentation](modeling_lightglue.py_docs.md)

### `keypoint_detector_config`

Occurrences: 2

Context: ...KeypointDetection.from_config(             config.keypoint_detector_config, trust_remote_code=config.trust_remote_code      ...

[View in documentation](modeling_lightglue.py_docs.md)

### `keypoint_detector_descriptor_dim`

Occurrences: 5

Context: ...=config.trust_remote_code         )          self.keypoint_detector_descriptor_dim = config.keypoint_detector_config.descriptor_deco...

[View in documentation](modeling_lightglue.py_docs.md)

### `keypoint_encoding_output`

Occurrences: 4

Context: ...tors = self.input_projection(descriptors)         keypoint_encoding_output = self.positional_encoder(keypoints, output_hidde...

[View in documentation](modeling_lightglue.py_docs.md)

### `layer_idx`

Occurrences: 7

Context: ...      def __init__(self, config: LightGlueConfig, layer_idx: int):         super().__init__()         self.co...

[View in documentation](modeling_lightglue.py_docs.md)

### `layer_index`

Occurrences: 19

Context: ...t_init()      def _get_confidence_threshold(self, layer_index: int) -> float:         """scaled confidence thre...

[View in documentation](modeling_lightglue.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...termediate_size, config.hidden_size)         self.layer_norm = nn.LayerNorm(config.intermediate_size, elementw...

[View in documentation](modeling_lightglue.py_docs.md)

### `layer_output`

Occurrences: 2

Context: ..._shape[-2]), device=keypoints.device)             layer_output = self.transformer_layers[layer_index](          ...

[View in documentation](modeling_lightglue.py_docs.md)

### `log_softmax`

Occurrences: 2

Context: ...ity1).transpose(1, 2)     scores0 = nn.functional.log_softmax(similarity, 2)     scores1 = nn.functional.log_so...

[View in documentation](modeling_lightglue.py_docs.md)

### `logits`

Occurrences: 1

Context: ...sor:     """create the log assignment matrix from logits and similarity"""     batch_size, num_keypoints_0...

[View in documentation](modeling_lightglue.py_docs.md)

### `m_descriptors`

Occurrences: 8

Context: ...nal projection and similarity computation         m_descriptors = self.final_projection(descriptors)         m_de...

[View in documentation](modeling_lightglue.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...lueConfig     base_model_prefix = "lightglue"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_lightglue.py_docs.md)

### `masked_fill`

Occurrences: 3

Context: ...mask0 * mask1             similarity = similarity.masked_fill(mask == 0, torch.finfo(similarity.dtype).min)    ...

[View in documentation](modeling_lightglue.py_docs.md)

### `match_assignment_layers`

Occurrences: 3

Context: ...config.num_hidden_layers)]         )         self.match_assignment_layers = nn.ModuleList(             [LightGlueMatchAssig...

[View in documentation](modeling_lightglue.py_docs.md)

### `matching_scores`

Occurrences: 32

Context: ... indicate which values in the keypoints, matches, matching_scores and prune tensors are keypoint     matching infor...

[View in documentation](modeling_lightglue.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...utils.generic import can_return_tuple from ..auto.modeling_auto import AutoModelForKeypointDetection from .config...

[View in documentation](modeling_lightglue.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...quence  from ...activations import ACT2FN from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_util...

[View in documentation](modeling_lightglue.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_lightglue.py_docs.md)

### `modular_lightglue`

Occurrences: 2

Context: ... generated from src/transformers/models/lightglue/modular_lightglue.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_lightglue.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...ype)   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_lightglue.py_docs.md)

### `new_full`

Occurrences: 2

Context: ...s(), 2).transpose(-1, -2)     scores = similarity.new_full((batch_size, num_keypoints_0 + 1, num_keypoints_1...

[View in documentation](modeling_lightglue.py_docs.md)

### `new_tensor`

Occurrences: 1

Context: ...ding     max0 = max0.values.exp()     zero = max0.new_tensor(0)     matching_scores0 = torch.where(mutual0, ma...

[View in documentation](modeling_lightglue.py_docs.md)

### `new_zeros`

Occurrences: 2

Context: ..., -1, dtype=torch.int),                 keypoints.new_zeros(shape),                 keypoints.new_zeros(shape...

[View in documentation](modeling_lightglue.py_docs.md)

### `normalize_keypoints`

Occurrences: 2

Context: ...2, -1)      return matches, matching_scores   def normalize_keypoints(keypoints: torch.Tensor, height: int, width: int)...

[View in documentation](modeling_lightglue.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...or = nn.Linear(2, config.descriptor_dim // config.num_attention_heads // 2, bias=False)      def forward(         self,...

[View in documentation](modeling_lightglue.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...e output of each stage) of shape `(batch_size, 2, num_channels,         num_keypoints)` returned when `output_hi...

[View in documentation](modeling_lightglue.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...r` (one for each layer) of shape `(batch_size, 2, num_heads, num_keypoints,         num_keypoints)` returned ...

[View in documentation](modeling_lightglue.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...g.descriptor_dim         self.num_layers = config.num_hidden_layers         self.filter_threshold = config.filter_thr...

[View in documentation](modeling_lightglue.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_lightglue.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_lightglue.py_docs.md)

### `num_keypoints`

Occurrences: 31

Context: ...oints (`torch.FloatTensor` of shape `(batch_size, num_keypoints, 2)`):         Absolute (x, y) coordinates of pre...

[View in documentation](modeling_lightglue.py_docs.md)

### `num_layers`

Occurrences: 7

Context: ...scriptor_dim = config.descriptor_dim         self.num_layers = config.num_hidden_layers         self.filter_th...

[View in documentation](modeling_lightglue.py_docs.md)

### `num_matches`

Occurrences: 2

Context: ...es (`torch.FloatTensor` of shape `(batch_size, 2, num_matches)`):         Index of keypoint matched in the othe...

[View in documentation](modeling_lightglue.py_docs.md)

### `num_points`

Occurrences: 3

Context: ...rch.Tensor, layer_index: int, mask: torch.Tensor, num_points: torch.Tensor     ) -> torch.Tensor:         """e...

[View in documentation](modeling_lightglue.py_docs.md)

### `num_points_per_pair`

Occurrences: 4

Context: ...nitial_num_keypoints, _ = keypoints.shape         num_points_per_pair = torch.sum(mask.reshape(batch_size, -1), dim=1) ...

[View in documentation](modeling_lightglue.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...aclass from typing import Optional, Union  import numpy as np import torch from torch import nn from torc...

[View in documentation](modeling_lightglue.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.o_proj = nn.Linear(             config.num_attention_hea...

[View in documentation](modeling_lightglue.py_docs.md)

### `ones_like`

Occurrences: 2

Context: ..., -1)         pruned_keypoints_iterations = torch.ones_like(pruned_keypoints_indices)          for layer_inde...

[View in documentation](modeling_lightglue.py_docs.md)

### `order_indices`

Occurrences: 2

Context: ...orch.arange(early_stops_indices.shape[0])         order_indices = early_stops_indices[ids]         early_stops_in...

[View in documentation](modeling_lightglue.py_docs.md)

### `output_attentions`

Occurrences: 21

Context: ...keypoints,         num_keypoints)` returned when `output_attentions=True` is passed or when         `config.output_at...

[View in documentation](modeling_lightglue.py_docs.md)

### `output_hidden_states`

Occurrences: 26

Context: ..._channels,         num_keypoints)` returned when `output_hidden_states=True` is passed or when         `config.output_hi...

[View in documentation](modeling_lightglue.py_docs.md)

### `output_states`

Occurrences: 3

Context: ...([descriptors, attention_output], dim=-1)         output_states = self.self_mlp(intermediate_states)         self...

[View in documentation](modeling_lightglue.py_docs.md)

### `pad_sequence`

Occurrences: 5

Context: ...om torch import nn from torch.nn.utils.rnn import pad_sequence  from ...activations import ACT2FN from ...modeli...

[View in documentation](modeling_lightglue.py_docs.md)

### `padding_value`

Occurrences: 3

Context: ... = pad_sequence(pruned_indices, batch_first=True, padding_value=-1)          return pruned_descriptors, pruned_ke...

[View in documentation](modeling_lightglue.py_docs.md)

### `pixel_values`

Occurrences: 10

Context: ...model_prefix = "lightglue"     main_input_name = "pixel_values"     input_modalities = "image"     supports_grad...

[View in documentation](modeling_lightglue.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modeling_lightglue.py_docs.md)

### `position_ids`

Occurrences: 8

Context: ... rot_x   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Pos...

[View in documentation](modeling_lightglue.py_docs.md)

### `positional_encoder`

Occurrences: 2

Context: ...lf.input_projection = nn.Identity()          self.positional_encoder = LightGluePositionalEncoder(config)          sel...

[View in documentation](modeling_lightglue.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...g.num_hidden_layers - 1)]         )          self.post_init()      def _get_confidence_threshold(self, layer_...

[View in documentation](modeling_lightglue.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, T...

[View in documentation](modeling_lightglue.py_docs.md)

### `projected_descriptors`

Occurrences: 2

Context: ...ptors = descriptors.detach().contiguous()         projected_descriptors = self.input_projection(descriptors)         keyp...

[View in documentation](modeling_lightglue.py_docs.md)

### `projected_keypoints`

Occurrences: 3

Context: ...sor], tuple[torch.Tensor, torch.Tensor]]:         projected_keypoints = self.projector(keypoints)         embeddings = ...

[View in documentation](modeling_lightglue.py_docs.md)

### `prune_output`

Occurrences: 3

Context: ...ch.Tensor,         indices: torch.Tensor,         prune_output: torch.Tensor,         keypoint_confidences: torc...

[View in documentation](modeling_lightglue.py_docs.md)

### `pruned_descriptors`

Occurrences: 4

Context: ... corresponding descriptors and keypoints.         pruned_descriptors, pruned_keypoints_0, pruned_keypoints_1, pruned_m...

[View in documentation](modeling_lightglue.py_docs.md)

### `pruned_indices`

Occurrences: 5

Context: ...ned_keypoints_0, pruned_keypoints_1, pruned_mask, pruned_indices = (             [t[mask] for t, mask in zip(tenso...

[View in documentation](modeling_lightglue.py_docs.md)

### `pruned_keypoints`

Occurrences: 2

Context: ...runed_keypoints_1, pruned_mask]         )         pruned_keypoints = (pruned_keypoints_0, pruned_keypoints_1)       ...

[View in documentation](modeling_lightglue.py_docs.md)

### `pruned_keypoints_indices`

Occurrences: 7

Context: ...  final_pruned_keypoints_iterations = []          pruned_keypoints_indices = torch.arange(0, initial_num_keypoints, device=d...

[View in documentation](modeling_lightglue.py_docs.md)

### `pruned_keypoints_iterations`

Occurrences: 6

Context: ...device=device).expand(batch_size * 2, -1)         pruned_keypoints_iterations = torch.ones_like(pruned_keypoints_indices)      ...

[View in documentation](modeling_lightglue.py_docs.md)

### `pruned_keypoints_mask`

Occurrences: 5

Context: ...ayer_index].get_matchability(descriptors)         pruned_keypoints_mask = self._get_pruning_mask(keypoint_confidences, de...

[View in documentation](modeling_lightglue.py_docs.md)

### `pruned_mask`

Occurrences: 4

Context: ...criptors, pruned_keypoints_0, pruned_keypoints_1, pruned_mask, pruned_indices = (             [t[mask] for t, m...

[View in documentation](modeling_lightglue.py_docs.md)

### `pruned_tensor`

Occurrences: 2

Context: ...oints_1, pruned_mask = (             pad_sequence(pruned_tensor, batch_first=True)             for pruned_tensor ...

[View in documentation](modeling_lightglue.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_lightglue.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...opout         self.is_causal = True          self.q_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_lightglue.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modeling_lightglue.py_docs.md)

### `ratio_confident`

Occurrences: 2

Context: ...get_confidence_threshold(layer_index)             ratio_confident = 1.0 - (keypoint_confidences < threshold).float(...

[View in documentation](modeling_lightglue.py_docs.md)

### `repeat_interleave`

Occurrences: 3

Context: ...ypoints)         embeddings = projected_keypoints.repeat_interleave(2, dim=-1)         cosines = torch.cos(embeddings...

[View in documentation](modeling_lightglue.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ...ed.to(dtype=dtype), k_embed.to(dtype=dtype)   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_lightglue.py_docs.md)

### `rot_x`

Occurrences: 2

Context: ...a.     x1 = x[..., ::2]     x2 = x[..., 1::2]     rot_x = torch.stack([-x2, x1], dim=-1).flatten(-2)     ...

[View in documentation](modeling_lightglue.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...es else (embeddings,)         return output   def rotate_half(x):     # Split and rotate. Note that this functi...

[View in documentation](modeling_lightglue.py_docs.md)

### `self_attention`

Occurrences: 2

Context: ...dx: int):         super().__init__()         self.self_attention = LightGlueAttention(config, layer_idx)         s...

[View in documentation](modeling_lightglue.py_docs.md)

### `self_attention_descriptors`

Occurrences: 6

Context: ...ates = self.self_mlp(intermediate_states)         self_attention_descriptors = descriptors + output_states          if output_...

[View in documentation](modeling_lightglue.py_docs.md)

### `self_attention_hidden_states`

Occurrences: 2

Context: ...tes          if output_hidden_states:             self_attention_hidden_states = (intermediate_states, output_states)          #...

[View in documentation](modeling_lightglue.py_docs.md)

### `self_attentions`

Occurrences: 2

Context: ... # Self attention block         attention_output, self_attentions = self.self_attention(             descriptors,  ...

[View in documentation](modeling_lightglue.py_docs.md)

### `self_mlp`

Occurrences: 2

Context: ...ightGlueAttention(config, layer_idx)         self.self_mlp = LightGlueMLP(config)         self.cross_attenti...

[View in documentation](modeling_lightglue.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the...

[View in documentation](modeling_lightglue.py_docs.md)

### `sigmoid_log_double_softmax`

Occurrences: 2

Context: ...criptors, all_hidden_states, all_attentions   def sigmoid_log_double_softmax(     similarity: torch.Tensor, matchability0: tor...

[View in documentation](modeling_lightglue.py_docs.md)

### `similarity`

Occurrences: 13

Context: ..._attentions   def sigmoid_log_double_softmax(     similarity: torch.Tensor, matchability0: torch.Tensor, match...

[View in documentation](modeling_lightglue.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = False     _supports_flash_attn = True     _supp...

[View in documentation](modeling_lightglue.py_docs.md)

### `token_confidence`

Occurrences: 2

Context: ...config.num_hidden_layers)]         )         self.token_confidence = nn.ModuleList(             [LightGlueTokenConfi...

[View in documentation](modeling_lightglue.py_docs.md)

### `torch`

Occurrences: 143

Context: ...import Optional, Union  import numpy as np import torch from torch import nn from torch.nn.utils.rnn impo...

[View in documentation](modeling_lightglue.py_docs.md)

### `torch.nn.utils.rnn`

Occurrences: 1

Context: ...umpy as np import torch from torch import nn from torch.nn.utils.rnn import pad_sequence  from ...activations import A...

[View in documentation](modeling_lightglue.py_docs.md)

### `transformer_layers`

Occurrences: 2

Context: ... LightGluePositionalEncoder(config)          self.transformer_layers = nn.ModuleList(             [LightGlueTransforme...

[View in documentation](modeling_lightglue.py_docs.md)

### `trust_remote_code`

Occurrences: 2

Context: ...fig(             config.keypoint_detector_config, trust_remote_code=config.trust_remote_code         )          self....

[View in documentation](modeling_lightglue.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_lightglue.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_lightglue.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.v_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_lightglue.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_lightglue.py_docs.md)

### `width_confidence`

Occurrences: 4

Context: ...confidence = config.depth_confidence         self.width_confidence = config.width_confidence          if self.descri...

[View in documentation](modeling_lightglue.py_docs.md)

