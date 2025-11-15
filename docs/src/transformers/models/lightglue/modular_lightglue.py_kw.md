# Keywords: modular_lightglue.py

**File**: `src/transformers/models/lightglue/modular_lightglue.py`
**Keywords extracted**: 241

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...lashAttentionKwargs from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modular_lightglue.py_docs.md)

### `AutoConfig`

Occurrences: 4

Context: ...n_return_tuple from ..auto import CONFIG_MAPPING, AutoConfig from ..auto.modeling_auto import AutoModelForKeyp...

[View in documentation](modular_lightglue.py_docs.md)

### `AutoModelForKeypointDetection`

Occurrences: 2

Context: ...PING, AutoConfig from ..auto.modeling_auto import AutoModelForKeypointDetection from ..clip.modeling_clip import CLIPMLP from ..c...

[View in documentation](modular_lightglue.py_docs.md)

### `BoolTensor`

Occurrences: 1

Context: ... are removed and at which layer.     mask (`torch.BoolTensor` of shape `(batch_size, num_keypoints)`):        ...

[View in documentation](modular_lightglue.py_docs.md)

### `CLIPMLP`

Occurrences: 2

Context: ...eypointDetection from ..clip.modeling_clip import CLIPMLP from ..cohere.modeling_cohere import apply_rotary...

[View in documentation](modular_lightglue.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 5

Context: ...eneric import can_return_tuple from ..auto import CONFIG_MAPPING, AutoConfig from ..auto.modeling_auto import Auto...

[View in documentation](modular_lightglue.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...ns under the License. from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modular_lightglue.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...fig from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_lightglue.py_docs.md)

### `FloatTensor`

Occurrences: 16

Context: ...ingOutput(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*):         Loss compu...

[View in documentation](modular_lightglue.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modular_lightglue.py_docs.md)

### `IntTensor`

Occurrences: 2

Context: ...ted keypoints in a given image.     prune (`torch.IntTensor` of shape `(batch_size, num_keypoints)`):        ...

[View in documentation](modular_lightglue.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...g.intermediate_size)         self.layer_norm = nn.LayerNorm(config.intermediate_size, elementwise_affine=True...

[View in documentation](modular_lightglue.py_docs.md)

### `LightGlue`

Occurrences: 10

Context: ...ypointMatching`]. It is used to     instantiate a LightGlue model according to the specified arguments, defin...

[View in documentation](modular_lightglue.py_docs.md)

### `LightGlueAttention`

Occurrences: 3

Context: ... else (embeddings,)         return output   class LightGlueAttention(LlamaAttention):     def __init__(self, config: L...

[View in documentation](modular_lightglue.py_docs.md)

### `LightGlueConfig`

Occurrences: 12

Context: ...g   logger = logging.get_logger(__name__)   class LightGlueConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_lightglue.py_docs.md)

### `LightGlueForKeypointMatching`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`LightGlueForKeypointMatching`]. It is used to     instantiate a LightGlue mode...

[View in documentation](modular_lightglue.py_docs.md)

### `LightGlueImageProcessor`

Occurrences: 2

Context: ...(SuperGlueImageProcessorKwargs):     pass   class LightGlueImageProcessor(SuperGlueImageProcessor):     def post_process_ke...

[View in documentation](modular_lightglue.py_docs.md)

### `LightGlueImageProcessorFast`

Occurrences: 2

Context: ...atching(outputs, target_sizes, threshold)   class LightGlueImageProcessorFast(SuperGlueImageProcessorFast):     def post_proces...

[View in documentation](modular_lightglue.py_docs.md)

### `LightGlueImageProcessorKwargs`

Occurrences: 1

Context: ...Optional[tuple[torch.FloatTensor]] = None   class LightGlueImageProcessorKwargs(SuperGlueImageProcessorKwargs):     pass   class ...

[View in documentation](modular_lightglue.py_docs.md)

### `LightGlueKeypointMatchingOutput`

Occurrences: 5

Context: ...eypoint     matching information.     """ ) class LightGlueKeypointMatchingOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modular_lightglue.py_docs.md)

### `LightGlueMLP`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class LightGlueMLP(CLIPMLP):     def __init__(self, config: LightGlu...

[View in documentation](modular_lightglue.py_docs.md)

### `LightGlueMatchAssignmentLayer`

Occurrences: 2

Context: ...chability1.squeeze(-1))     return scores   class LightGlueMatchAssignmentLayer(nn.Module):     def __init__(self, config: LightG...

[View in documentation](modular_lightglue.py_docs.md)

### `LightGluePositionalEncoder`

Occurrences: 2

Context: ...atching(outputs, target_sizes, threshold)   class LightGluePositionalEncoder(nn.Module):     def __init__(self, config: LightG...

[View in documentation](modular_lightglue.py_docs.md)

### `LightGluePreTrainedModel`

Occurrences: 3

Context: ...(-1)         return token   @auto_docstring class LightGluePreTrainedModel(PreTrainedModel):     """     An abstract class t...

[View in documentation](modular_lightglue.py_docs.md)

### `LightGlueTokenConfidenceLayer`

Occurrences: 2

Context: ...).squeeze(-1)         return matchability   class LightGlueTokenConfidenceLayer(nn.Module):     def __init__(self, config: LightG...

[View in documentation](modular_lightglue.py_docs.md)

### `LightGlueTransformerLayer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class LightGlueTransformerLayer(nn.Module):     def __init__(self, config: LightG...

[View in documentation](modular_lightglue.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ...rotary_pos_emb from ..llama.modeling_llama import LlamaAttention, eager_attention_forward from ..superglue.image_p...

[View in documentation](modular_lightglue.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...torch.FloatTensor,         labels: Optional[torch.LongTensor] = None,         output_attentions: Optional[bool...

[View in documentation](modular_lightglue.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import ModelOutput, TensorType, auto_docstring, logging from ...util...

[View in documentation](modular_lightglue.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...der(config)          self.transformer_layers = nn.ModuleList(             [LightGlueTransformerLayer(config, l...

[View in documentation](modular_lightglue.py_docs.md)

### `Optional`

Occurrences: 26

Context: ...m dataclasses import dataclass from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modular_lightglue.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ... pad_sequence  from ...configuration_utils import PreTrainedConfig from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_lightglue.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_lightglue.py_docs.md)

### `SuperGlue`

Occurrences: 1

Context: ...tector such as     SuperPoint. It is based on the SuperGlue architecture and is designed to be lightweight an...

[View in documentation](modular_lightglue.py_docs.md)

### `SuperGlueImageProcessor`

Occurrences: 2

Context: ...superglue.image_processing_superglue import (     SuperGlueImageProcessor,     SuperGlueImageProcessorKwargs, ) from ..supe...

[View in documentation](modular_lightglue.py_docs.md)

### `SuperGlueImageProcessorFast`

Occurrences: 2

Context: ....superglue.image_processing_superglue_fast import SuperGlueImageProcessorFast from ..superpoint import SuperPointConfig   logge...

[View in documentation](modular_lightglue.py_docs.md)

### `SuperGlueImageProcessorKwargs`

Occurrences: 2

Context: ...perglue import (     SuperGlueImageProcessor,     SuperGlueImageProcessorKwargs, ) from ..superglue.image_processing_superglue_fa...

[View in documentation](modular_lightglue.py_docs.md)

### `SuperPoint`

Occurrences: 4

Context: ...to trust remote code when using other models than SuperPoint as keypoint detector.      Examples:         ```p...

[View in documentation](modular_lightglue.py_docs.md)

### `SuperPointConfig`

Occurrences: 3

Context: ...erGlueImageProcessorFast from ..superpoint import SuperPointConfig   logger = logging.get_logger(__name__)   class L...

[View in documentation](modular_lightglue.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...s import Unpack from ...utils import ModelOutput, TensorType, auto_docstring, logging from ...utils.generic im...

[View in documentation](modular_lightglue.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, TensorType, aut...

[View in documentation](modular_lightglue.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...dim % num_attention_heads != 0:             raise ValueError("descriptor_dim % num_heads is different from zer...

[View in documentation](modular_lightglue.py_docs.md)

### `__init__`

Occurrences: 16

Context: ...{"keypoint_detector_config": AutoConfig}      def __init__(         self,         keypoint_detector_config: ...

[View in documentation](modular_lightglue.py_docs.md)

### `_concat_early_stopped_outputs`

Occurrences: 2

Context: ...runed_indices, pruned_mask, prune_output      def _concat_early_stopped_outputs(         self,         early_stops_indices,      ...

[View in documentation](modular_lightglue.py_docs.md)

### `_do_final_keypoint_pruning`

Occurrences: 2

Context: ...nts_iterations, matches, matching_scores      def _do_final_keypoint_pruning(         self,         indices: torch.Tensor,    ...

[View in documentation](modular_lightglue.py_docs.md)

### `_do_layer_keypoint_pruning`

Occurrences: 2

Context: ...reshold(layer_index)         return keep      def _do_layer_keypoint_pruning(         self,         descriptors: torch.Tensor,...

[View in documentation](modular_lightglue.py_docs.md)

### `_get_confidence_threshold`

Occurrences: 3

Context: ... 1)]         )          self.post_init()      def _get_confidence_threshold(self, layer_index: int) -> float:         """scal...

[View in documentation](modular_lightglue.py_docs.md)

### `_get_early_stopped_image_pairs`

Occurrences: 2

Context: ...ed_descriptors, keypoint_encoding_output      def _get_early_stopped_image_pairs(         self, keypoint_confidences: torch.Tensor...

[View in documentation](modular_lightglue.py_docs.md)

### `_get_keypoint_matching`

Occurrences: 3

Context: ...bool)         return early_stopped_pairs      def _get_keypoint_matching(self, descriptors, mask, layer_index, early_stops...

[View in documentation](modular_lightglue.py_docs.md)

### `_get_pruning_mask`

Occurrences: 2

Context: ...         return matches, matching_scores      def _get_pruning_mask(self, confidences: torch.Tensor, scores: torch.Te...

[View in documentation](modular_lightglue.py_docs.md)

### `_keypoint_processing`

Occurrences: 2

Context: ...         return np.clip(threshold, 0, 1)      def _keypoint_processing(         self, descriptors: torch.Tensor, keypoin...

[View in documentation](modular_lightglue.py_docs.md)

### `_match_image_pair`

Occurrences: 2

Context: ...       return _matches, _matching_scores      def _match_image_pair(         self,         keypoints: torch.Tensor,  ...

[View in documentation](modular_lightglue.py_docs.md)

### `absolute_keypoints`

Occurrences: 6

Context: ...  mask = mask.reshape(batch_size, 2, -1)          absolute_keypoints = keypoints.clone()         absolute_keypoints[:,...

[View in documentation](modular_lightglue.py_docs.md)

### `activation_fn`

Occurrences: 1

Context: ..._norm(hidden_states)         hidden_states = self.activation_fn(hidden_states)         hidden_states = self.fc2(h...

[View in documentation](modular_lightglue.py_docs.md)

### `all_attentions`

Occurrences: 9

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          if o...

[View in documentation](modular_lightglue.py_docs.md)

### `all_hidden_states`

Occurrences: 11

Context: ...Tensor]], Optional[tuple[torch.Tensor]]]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modular_lightglue.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...port CLIPMLP from ..cohere.modeling_cohere import apply_rotary_pos_emb from ..llama.modeling_llama import LlamaAttention...

[View in documentation](modular_lightglue.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         attention_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_lightglue.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ...function to be used in the hidden layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_lightglue.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ..._emb(query_states, key_states, cos, sin)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_lightglue.py_docs.md)

### `attention_mask`

Occurrences: 8

Context: ...uple[torch.Tensor, torch.Tensor]] = None,         attention_mask: Optional[torch.Tensor] = None,         encoder_h...

[View in documentation](modular_lightglue.py_docs.md)

### `attention_output`

Occurrences: 2

Context: ...ors.shape          # Self attention block         attention_output, self_attentions = self.self_attention(          ...

[View in documentation](modular_lightglue.py_docs.md)

### `attn_implementation`

Occurrences: 2

Context: ...(                     **keypoint_detector_config, attn_implementation="eager"                 )          if keypoint_de...

[View in documentation](modular_lightglue.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_lightglue.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_lightglue.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...ack from ...utils import ModelOutput, TensorType, auto_docstring, logging from ...utils.generic import can_return_...

[View in documentation](modular_lightglue.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ... models.     """      config: LightGlueConfig     base_model_prefix = "lightglue"     main_input_name = "pixel_values...

[View in documentation](modular_lightglue.py_docs.md)

### `batch_first`

Occurrences: 4

Context: ..._mask = (             pad_sequence(pruned_tensor, batch_first=True)             for pruned_tensor in [pruned_de...

[View in documentation](modular_lightglue.py_docs.md)

### `batch_size`

Occurrences: 58

Context: ...ning.     matches (`torch.FloatTensor` of shape `(batch_size, 2, num_matches)`):         Index of keypoint mat...

[View in documentation](modular_lightglue.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...o_docstring, logging from ...utils.generic import can_return_tuple from ..auto import CONFIG_MAPPING, AutoConfig fro...

[View in documentation](modular_lightglue.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modular_lightglue.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...m torch.nn.utils.rnn import pad_sequence  from ...configuration_utils import PreTrainedConfig from ...modeling_flash_at...

[View in documentation](modular_lightglue.py_docs.md)

### `cross_attention`

Occurrences: 2

Context: ...self.self_mlp = LightGlueMLP(config)         self.cross_attention = LightGlueAttention(config, layer_idx)         s...

[View in documentation](modular_lightglue.py_docs.md)

### `cross_attention_hidden_states`

Occurrences: 2

Context: ...tes          if output_hidden_states:             cross_attention_hidden_states = (cross_intermediate_states, cross_output_states...

[View in documentation](modular_lightglue.py_docs.md)

### `cross_attention_output`

Occurrences: 2

Context: ...       )          # Cross attention block         cross_attention_output, cross_attentions = self.cross_attention(        ...

[View in documentation](modular_lightglue.py_docs.md)

### `cross_attentions`

Occurrences: 2

Context: ...s attention block         cross_attention_output, cross_attentions = self.cross_attention(             self_attentio...

[View in documentation](modular_lightglue.py_docs.md)

### `cross_intermediate_states`

Occurrences: 3

Context: ...t_attentions=output_attentions,         )         cross_intermediate_states = torch.cat([self_attention_descriptors, cross_at...

[View in documentation](modular_lightglue.py_docs.md)

### `cross_mlp`

Occurrences: 2

Context: ...ightGlueAttention(config, layer_idx)         self.cross_mlp = LightGlueMLP(config)      def forward(         ...

[View in documentation](modular_lightglue.py_docs.md)

### `cross_output_states`

Occurrences: 3

Context: ...riptors, cross_attention_output], dim=-1)         cross_output_states = self.cross_mlp(cross_intermediate_states)      ...

[View in documentation](modular_lightglue.py_docs.md)

### `current_attention_mask`

Occurrences: 2

Context: ... if is_cross_attention else hidden_states         current_attention_mask = encoder_attention_mask if is_cross_attention el...

[View in documentation](modular_lightglue.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...ntion = encoder_hidden_states is not None         current_states = encoder_hidden_states if is_cross_attention els...

[View in documentation](modular_lightglue.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...nit__(**kwargs)   @dataclass @auto_docstring(     custom_intro="""     Base class for outputs of LightGlue keypo...

[View in documentation](modular_lightglue.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import numpy ...

[View in documentation](modular_lightglue.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...icense. from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modular_lightglue.py_docs.md)

### `depth_confidence`

Occurrences: 8

Context: ...ult to             `num_attention_heads`.         depth_confidence (`float`, *optional*, defaults to 0.95):         ...

[View in documentation](modular_lightglue.py_docs.md)

### `descriptor_decoder_dim`

Occurrences: 1

Context: ..._descriptor_dim = config.keypoint_detector_config.descriptor_decoder_dim         self.descriptor_dim = config.descriptor_d...

[View in documentation](modular_lightglue.py_docs.md)

### `descriptor_dim`

Occurrences: 31

Context: ...t or dictionary of the keypoint detector.         descriptor_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_lightglue.py_docs.md)

### `descriptors_matchability`

Occurrences: 2

Context: ...     batch_size, _, _ = descriptors.shape         descriptors_matchability = self.match_assignment_layers[layer_index].get_m...

[View in documentation](modular_lightglue.py_docs.md)

### `do_early_stop`

Occurrences: 3

Context: ...# keypoints is above a certain threshold.         do_early_stop = self.depth_confidence > 0         # Keypoint pr...

[View in documentation](modular_lightglue.py_docs.md)

### `do_keypoint_pruning`

Occurrences: 5

Context: ...e keypoints is below a certain threshold.         do_keypoint_pruning = self.width_confidence > 0          early_stops_...

[View in documentation](modular_lightglue.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...rom ..llama.modeling_llama import LlamaAttention, eager_attention_forward from ..superglue.image_processing_superglue impor...

[View in documentation](modular_lightglue.py_docs.md)

### `early_stopped_image_indices`

Occurrences: 2

Context: ...ed_pairs.repeat_interleave(2)                     early_stopped_image_indices = image_indices[early_stops]                     ...

[View in documentation](modular_lightglue.py_docs.md)

### `early_stopped_matches`

Occurrences: 2

Context: ... = image_indices[early_stops]                     early_stopped_matches, early_stopped_matching_scores = self._get_keypoi...

[View in documentation](modular_lightglue.py_docs.md)

### `early_stopped_matching_scores`

Occurrences: 2

Context: ...stops]                     early_stopped_matches, early_stopped_matching_scores = self._get_keypoint_matching(                   ...

[View in documentation](modular_lightglue.py_docs.md)

### `early_stopped_pairs`

Occurrences: 9

Context: ...hold).float().sum(dim=1) / num_points             early_stopped_pairs = ratio_confident > self.depth_confidence        ...

[View in documentation](modular_lightglue.py_docs.md)

### `early_stops`

Occurrences: 12

Context: ...nt_matching(self, descriptors, mask, layer_index, early_stops=None):         if early_stops is not None:       ...

[View in documentation](modular_lightglue.py_docs.md)

### `early_stops_indices`

Occurrences: 11

Context: ...ncat_early_stopped_outputs(         self,         early_stops_indices,         final_pruned_keypoints_indices,         ...

[View in documentation](modular_lightglue.py_docs.md)

### `elementwise_affine`

Occurrences: 1

Context: ...yer_norm = nn.LayerNorm(config.intermediate_size, elementwise_affine=True)      def forward(self, hidden_states: torch...

[View in documentation](modular_lightglue.py_docs.md)

### `encoder_attention_mask`

Occurrences: 5

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modular_lightglue.py_docs.md)

### `encoder_hidden_states`

Occurrences: 6

Context: ...tion_mask: Optional[torch.Tensor] = None,         encoder_hidden_states: Optional[torch.Tensor] = None,         encoder_a...

[View in documentation](modular_lightglue.py_docs.md)

### `extended_attention_mask`

Occurrences: 3

Context: ...             if mask is not None:                 extended_attention_mask = self.get_extended_attention_mask(mask, input_sh...

[View in documentation](modular_lightglue.py_docs.md)

### `filter_threshold`

Occurrences: 7

Context: ...confidence threshold used to prune points         filter_threshold (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](modular_lightglue.py_docs.md)

### `final_projection`

Occurrences: 2

Context: ...scriptor_dim = config.descriptor_dim         self.final_projection = nn.Linear(self.descriptor_dim, self.descriptor_...

[View in documentation](modular_lightglue.py_docs.md)

### `final_pruned_keypoints_indices`

Occurrences: 11

Context: ...       self,         early_stops_indices,         final_pruned_keypoints_indices,         final_pruned_keypoints_iterations,      ...

[View in documentation](modular_lightglue.py_docs.md)

### `final_pruned_keypoints_iterations`

Occurrences: 14

Context: ...,         final_pruned_keypoints_indices,         final_pruned_keypoints_iterations,         matches,         matching_scores,     ):...

[View in documentation](modular_lightglue.py_docs.md)

### `forward`

Occurrences: 13

Context: ...ig.num_attention_heads // 2, bias=False)      def forward(         self, keypoints: torch.Tensor, output_hi...

[View in documentation](modular_lightglue.py_docs.md)

### `from`

Occurrences: 33

Context: ... permissions and # limitations under the License. from collections.abc import Callable from dataclasses ...

[View in documentation](modular_lightglue.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...keypoint_detector = AutoModelForKeypointDetection.from_config(             config.keypoint_detector_config, tru...

[View in documentation](modular_lightglue.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...            keypoint_detector_config = AutoConfig.from_pretrained(                     keypoint_detector_config["_n...

[View in documentation](modular_lightglue.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...e:                 extended_attention_mask = self.get_extended_attention_mask(mask, input_shape)             else:             ...

[View in documentation](modular_lightglue.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rpoint import SuperPointConfig   logger = logging.get_logger(__name__)   class LightGlueConfig(PreTrainedConfi...

[View in documentation](modular_lightglue.py_docs.md)

### `get_matchability`

Occurrences: 2

Context: ...0, matchability_1)         return scores      def get_matchability(self, descriptors: torch.Tensor) -> torch.Tensor:...

[View in documentation](modular_lightglue.py_docs.md)

### `get_matches_from_scores`

Occurrences: 2

Context: ...flash_attn = True     _supports_sdpa = True   def get_matches_from_scores(scores: torch.Tensor, threshold: float) -> tuple[...

[View in documentation](modular_lightglue.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ...1]         hidden_shape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_state...

[View in documentation](modular_lightglue.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](modular_lightglue.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_lightglue.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...r_config = keypoint_detector_config          self.hidden_size = descriptor_dim         self.intermediate_size =...

[View in documentation](modular_lightglue.py_docs.md)

### `hidden_states`

Occurrences: 22

Context: ...ne are keypoint matching         information.     hidden_states (`Tuple[torch.FloatTensor, ...]`, *optional*):   ...

[View in documentation](modular_lightglue.py_docs.md)

### `image`

Occurrences: 9

Context: ...umber of keypoints is not fixed and can vary from image to image, which makes batching non-trivial. In th...

[View in documentation](modular_lightglue.py_docs.md)

### `image_indices`

Occurrences: 4

Context: ...s, self.keypoint_detector_descriptor_dim)         image_indices = torch.arange(batch_size * 2, device=device)    ...

[View in documentation](modular_lightglue.py_docs.md)

### `image_pairs`

Occurrences: 1

Context: ...tes)          # Reshape hidden_states to group by image_pairs :         #   (batch_size, num_keypoints, descrip...

[View in documentation](modular_lightglue.py_docs.md)

### `image_processing_superglue`

Occurrences: 1

Context: ...tention, eager_attention_forward from ..superglue.image_processing_superglue import (     SuperGlueImageProcessor,     SuperGl...

[View in documentation](modular_lightglue.py_docs.md)

### `image_processing_superglue_fast`

Occurrences: 1

Context: ...SuperGlueImageProcessorKwargs, ) from ..superglue.image_processing_superglue_fast import SuperGlueImageProcessorFast from ..superpo...

[View in documentation](modular_lightglue.py_docs.md)

### `image_shape`

Occurrences: 1

Context: ...     Normalize keypoints locations based on image image_shape      Args:         keypoints (`torch.Tensor` of s...

[View in documentation](modular_lightglue.py_docs.md)

### `initial_num_keypoints`

Occurrences: 7

Context: ... device = keypoints.device         batch_size, _, initial_num_keypoints, _ = keypoints.shape         num_points_per_pair ...

[View in documentation](modular_lightglue.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...nfidence threshold used to filter matches         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_lightglue.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...ghtglue"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = F...

[View in documentation](modular_lightglue.py_docs.md)

### `input_projection`

Occurrences: 3

Context: ...eypoint_detector_descriptor_dim:             self.input_projection = nn.Linear(self.keypoint_detector_descriptor_dim...

[View in documentation](modular_lightglue.py_docs.md)

### `input_shape`

Occurrences: 6

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_lightglue.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...   self.hidden_size = descriptor_dim         self.intermediate_size = descriptor_dim * 2         self.hidden_act = hi...

[View in documentation](modular_lightglue.py_docs.md)

### `intermediate_states`

Occurrences: 3

Context: ...t_attentions=output_attentions,         )         intermediate_states = torch.cat([descriptors, attention_output], dim=...

[View in documentation](modular_lightglue.py_docs.md)

### `is_cross_attention`

Occurrences: 3

Context: ...ates).view(hidden_shape).transpose(1, 2)          is_cross_attention = encoder_hidden_states is not None         curre...

[View in documentation](modular_lightglue.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...on else attention_mask          key_states = self.k_proj(current_states).view(hidden_shape).transpose(1, 2...

[View in documentation](modular_lightglue.py_docs.md)

### `key_states`

Occurrences: 4

Context: ...f is_cross_attention else attention_mask          key_states = self.k_proj(current_states).view(hidden_shape)....

[View in documentation](modular_lightglue.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](modular_lightglue.py_docs.md)

### `keypoint_confidences`

Occurrences: 13

Context: ...def _get_early_stopped_image_pairs(         self, keypoint_confidences: torch.Tensor, layer_index: int, mask: torch.Tens...

[View in documentation](modular_lightglue.py_docs.md)

### `keypoint_detections`

Occurrences: 2

Context: ...(batch_size * 2, channels, height, width)         keypoint_detections = self.keypoint_detector(pixel_values)          k...

[View in documentation](modular_lightglue.py_docs.md)

### `keypoint_detector`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.keypoint_detector = AutoModelForKeypointDetection.from_config(     ...

[View in documentation](modular_lightglue.py_docs.md)

### `keypoint_detector_config`

Occurrences: 18

Context: ...Config`] for more information.      Args:         keypoint_detector_config (`Union[AutoConfig, dict]`,  *optional*, defaults...

[View in documentation](modular_lightglue.py_docs.md)

### `keypoint_detector_descriptor_dim`

Occurrences: 5

Context: ...=config.trust_remote_code         )          self.keypoint_detector_descriptor_dim = config.keypoint_detector_config.descriptor_deco...

[View in documentation](modular_lightglue.py_docs.md)

### `keypoint_encoding_output`

Occurrences: 4

Context: ...tors = self.input_projection(descriptors)         keypoint_encoding_output = self.positional_encoder(keypoints, output_hidde...

[View in documentation](modular_lightglue.py_docs.md)

### `layer_idx`

Occurrences: 5

Context: ...:     def __init__(self, config: LightGlueConfig, layer_idx: int):         super().__init__()         del sel...

[View in documentation](modular_lightglue.py_docs.md)

### `layer_index`

Occurrences: 19

Context: ...t_init()      def _get_confidence_threshold(self, layer_index: int) -> float:         """scaled confidence thre...

[View in documentation](modular_lightglue.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...iate_size, config.intermediate_size)         self.layer_norm = nn.LayerNorm(config.intermediate_size, elementw...

[View in documentation](modular_lightglue.py_docs.md)

### `layer_output`

Occurrences: 2

Context: ..._shape[-2]), device=keypoints.device)             layer_output = self.transformer_layers[layer_index](          ...

[View in documentation](modular_lightglue.py_docs.md)

### `lightglue_superpoint`

Occurrences: 2

Context: ...nfiguration to that of the LightGlue     [ETH-CVG/lightglue_superpoint](https://huggingface.co/ETH-CVG/lightglue_superpo...

[View in documentation](modular_lightglue.py_docs.md)

### `log_softmax`

Occurrences: 2

Context: ...ity1).transpose(1, 2)     scores0 = nn.functional.log_softmax(similarity, 2)     scores1 = nn.functional.log_so...

[View in documentation](modular_lightglue.py_docs.md)

### `logits`

Occurrences: 1

Context: ...sor:     """create the log assignment matrix from logits and similarity"""     batch_size, num_keypoints_0...

[View in documentation](modular_lightglue.py_docs.md)

### `m_descriptors`

Occurrences: 8

Context: ...nal projection and similarity computation         m_descriptors = self.final_projection(descriptors)         m_de...

[View in documentation](modular_lightglue.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...lueConfig     base_model_prefix = "lightglue"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modular_lightglue.py_docs.md)

### `masked_fill`

Occurrences: 3

Context: ...mask0 * mask1             similarity = similarity.masked_fill(mask == 0, torch.finfo(similarity.dtype).min)    ...

[View in documentation](modular_lightglue.py_docs.md)

### `match_assignment_layers`

Occurrences: 3

Context: ...config.num_hidden_layers)]         )         self.match_assignment_layers = nn.ModuleList(             [LightGlueMatchAssig...

[View in documentation](modular_lightglue.py_docs.md)

### `matching_scores`

Occurrences: 32

Context: ... indicate which values in the keypoints, matches, matching_scores and prune tensors are keypoint     matching infor...

[View in documentation](modular_lightglue.py_docs.md)

### `model_type`

Occurrences: 5

Context: ...iguration = model.config         ```     """      model_type = "lightglue"     sub_configs = {"keypoint_detect...

[View in documentation](modular_lightglue.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...uto import CONFIG_MAPPING, AutoConfig from ..auto.modeling_auto import AutoModelForKeypointDetection from ..clip....

[View in documentation](modular_lightglue.py_docs.md)

### `modeling_clip`

Occurrences: 1

Context: ... import AutoModelForKeypointDetection from ..clip.modeling_clip import CLIPMLP from ..cohere.modeling_cohere impo...

[View in documentation](modular_lightglue.py_docs.md)

### `modeling_cohere`

Occurrences: 1

Context: .....clip.modeling_clip import CLIPMLP from ..cohere.modeling_cohere import apply_rotary_pos_emb from ..llama.modeling...

[View in documentation](modular_lightglue.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_util...

[View in documentation](modular_lightglue.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...g_cohere import apply_rotary_pos_emb from ..llama.modeling_llama import LlamaAttention, eager_attention_forward fr...

[View in documentation](modular_lightglue.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modular_lightglue.py_docs.md)

### `new_full`

Occurrences: 2

Context: ...s(), 2).transpose(-1, -2)     scores = similarity.new_full((batch_size, num_keypoints_0 + 1, num_keypoints_1...

[View in documentation](modular_lightglue.py_docs.md)

### `new_tensor`

Occurrences: 1

Context: ...ding     max0 = max0.values.exp()     zero = max0.new_tensor(0)     matching_scores0 = torch.where(mutual0, ma...

[View in documentation](modular_lightglue.py_docs.md)

### `new_zeros`

Occurrences: 2

Context: ..., -1, dtype=torch.int),                 keypoints.new_zeros(shape),                 keypoints.new_zeros(shape...

[View in documentation](modular_lightglue.py_docs.md)

### `normalize_keypoints`

Occurrences: 2

Context: ...2, -1)      return matches, matching_scores   def normalize_keypoints(keypoints: torch.Tensor, height: int, width: int)...

[View in documentation](modular_lightglue.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...umber of self and cross attention layers.         num_attention_heads (`int`, *optional*, defaults to 4):             T...

[View in documentation](modular_lightglue.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...e output of each stage) of shape `(batch_size, 2, num_channels,         num_keypoints)` returned when `output_hi...

[View in documentation](modular_lightglue.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...0:             raise ValueError("descriptor_dim % num_heads is different from zero")          self.descriptor...

[View in documentation](modular_lightglue.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...        The dimension of the descriptors.         num_hidden_layers (`int`, *optional*, defaults to 9):             T...

[View in documentation](modular_lightglue.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...ber of heads in the multi-head attention.         num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](modular_lightglue.py_docs.md)

### `num_keypoints`

Occurrences: 31

Context: ...oints (`torch.FloatTensor` of shape `(batch_size, num_keypoints, 2)`):         Absolute (x, y) coordinates of pre...

[View in documentation](modular_lightglue.py_docs.md)

### `num_layers`

Occurrences: 7

Context: ...scriptor_dim = config.descriptor_dim         self.num_layers = config.num_hidden_layers         self.filter_th...

[View in documentation](modular_lightglue.py_docs.md)

### `num_matches`

Occurrences: 2

Context: ...es (`torch.FloatTensor` of shape `(batch_size, 2, num_matches)`):         Index of keypoint matched in the othe...

[View in documentation](modular_lightglue.py_docs.md)

### `num_points`

Occurrences: 3

Context: ...rch.Tensor, layer_index: int, mask: torch.Tensor, num_points: torch.Tensor     ) -> torch.Tensor:         """e...

[View in documentation](modular_lightglue.py_docs.md)

### `num_points_per_pair`

Occurrences: 4

Context: ...nitial_num_keypoints, _ = keypoints.shape         num_points_per_pair = torch.sum(mask.reshape(batch_size, -1), dim=1) ...

[View in documentation](modular_lightglue.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...aclass from typing import Optional, Union  import numpy as np import torch from torch import nn from torc...

[View in documentation](modular_lightglue.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...hape, -1).contiguous()         attn_output = self.o_proj(attn_output)         return attn_output, attn_wei...

[View in documentation](modular_lightglue.py_docs.md)

### `ones_like`

Occurrences: 2

Context: ..., -1)         pruned_keypoints_iterations = torch.ones_like(pruned_keypoints_indices)          for layer_inde...

[View in documentation](modular_lightglue.py_docs.md)

### `order_indices`

Occurrences: 2

Context: ...orch.arange(early_stops_indices.shape[0])         order_indices = early_stops_indices[ids]         early_stops_in...

[View in documentation](modular_lightglue.py_docs.md)

### `output_attentions`

Occurrences: 21

Context: ...keypoints,         num_keypoints)` returned when `output_attentions=True` is passed or when         `config.output_at...

[View in documentation](modular_lightglue.py_docs.md)

### `output_hidden_states`

Occurrences: 26

Context: ..._channels,         num_keypoints)` returned when `output_hidden_states=True` is passed or when         `config.output_hi...

[View in documentation](modular_lightglue.py_docs.md)

### `output_states`

Occurrences: 3

Context: ...([descriptors, attention_output], dim=-1)         output_states = self.self_mlp(intermediate_states)         self...

[View in documentation](modular_lightglue.py_docs.md)

### `pad_sequence`

Occurrences: 5

Context: ...om torch import nn from torch.nn.utils.rnn import pad_sequence  from ...configuration_utils import PreTrainedCon...

[View in documentation](modular_lightglue.py_docs.md)

### `padding_value`

Occurrences: 3

Context: ... = pad_sequence(pruned_indices, batch_first=True, padding_value=-1)          return pruned_descriptors, pruned_ke...

[View in documentation](modular_lightglue.py_docs.md)

### `pixel_values`

Occurrences: 10

Context: ...model_prefix = "lightglue"     main_input_name = "pixel_values"     input_modalities = "image"     supports_grad...

[View in documentation](modular_lightglue.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modular_lightglue.py_docs.md)

### `positional_encoder`

Occurrences: 2

Context: ...lf.input_projection = nn.Identity()          self.positional_encoder = LightGluePositionalEncoder(config)          sel...

[View in documentation](modular_lightglue.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...g.num_hidden_layers - 1)]         )          self.post_init()      def _get_confidence_threshold(self, layer_...

[View in documentation](modular_lightglue.py_docs.md)

### `post_process_keypoint_matching`

Occurrences: 4

Context: ...eImageProcessor(SuperGlueImageProcessor):     def post_process_keypoint_matching(         self,         outputs: LightGlueKeypoint...

[View in documentation](modular_lightglue.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, T...

[View in documentation](modular_lightglue.py_docs.md)

### `projected_descriptors`

Occurrences: 2

Context: ...ptors = descriptors.detach().contiguous()         projected_descriptors = self.input_projection(descriptors)         keyp...

[View in documentation](modular_lightglue.py_docs.md)

### `projected_keypoints`

Occurrences: 3

Context: ...sor], tuple[torch.Tensor, torch.Tensor]]:         projected_keypoints = self.projector(keypoints)         embeddings = ...

[View in documentation](modular_lightglue.py_docs.md)

### `prune_output`

Occurrences: 3

Context: ...ch.Tensor,         indices: torch.Tensor,         prune_output: torch.Tensor,         keypoint_confidences: torc...

[View in documentation](modular_lightglue.py_docs.md)

### `pruned_descriptors`

Occurrences: 4

Context: ... corresponding descriptors and keypoints.         pruned_descriptors, pruned_keypoints_0, pruned_keypoints_1, pruned_m...

[View in documentation](modular_lightglue.py_docs.md)

### `pruned_indices`

Occurrences: 5

Context: ...ned_keypoints_0, pruned_keypoints_1, pruned_mask, pruned_indices = (             [t[mask] for t, mask in zip(tenso...

[View in documentation](modular_lightglue.py_docs.md)

### `pruned_keypoints`

Occurrences: 2

Context: ...runed_keypoints_1, pruned_mask]         )         pruned_keypoints = (pruned_keypoints_0, pruned_keypoints_1)       ...

[View in documentation](modular_lightglue.py_docs.md)

### `pruned_keypoints_indices`

Occurrences: 7

Context: ...  final_pruned_keypoints_iterations = []          pruned_keypoints_indices = torch.arange(0, initial_num_keypoints, device=d...

[View in documentation](modular_lightglue.py_docs.md)

### `pruned_keypoints_iterations`

Occurrences: 6

Context: ...device=device).expand(batch_size * 2, -1)         pruned_keypoints_iterations = torch.ones_like(pruned_keypoints_indices)      ...

[View in documentation](modular_lightglue.py_docs.md)

### `pruned_keypoints_mask`

Occurrences: 5

Context: ...ayer_index].get_matchability(descriptors)         pruned_keypoints_mask = self._get_pruning_mask(keypoint_confidences, de...

[View in documentation](modular_lightglue.py_docs.md)

### `pruned_mask`

Occurrences: 4

Context: ...criptors, pruned_keypoints_0, pruned_keypoints_1, pruned_mask, pruned_indices = (             [t[mask] for t, m...

[View in documentation](modular_lightglue.py_docs.md)

### `pruned_tensor`

Occurrences: 2

Context: ...oints_1, pruned_mask = (             pad_sequence(pruned_tensor, batch_first=True)             for pruned_tensor ...

[View in documentation](modular_lightglue.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ..., -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).transpose(1, 2)...

[View in documentation](modular_lightglue.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_lightglue.py_docs.md)

### `ratio_confident`

Occurrences: 2

Context: ...get_confidence_threshold(layer_index)             ratio_confident = 1.0 - (keypoint_confidences < threshold).float(...

[View in documentation](modular_lightglue.py_docs.md)

### `repeat_interleave`

Occurrences: 2

Context: ...ypoints)         embeddings = projected_keypoints.repeat_interleave(2, dim=-1)         cosines = torch.cos(embeddings...

[View in documentation](modular_lightglue.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ...int):         super().__init__()         del self.rotary_emb      def forward(         self,         hidden_st...

[View in documentation](modular_lightglue.py_docs.md)

### `self_attention`

Occurrences: 2

Context: ...dx: int):         super().__init__()         self.self_attention = LightGlueAttention(config, layer_idx)         s...

[View in documentation](modular_lightglue.py_docs.md)

### `self_attention_descriptors`

Occurrences: 6

Context: ...ates = self.self_mlp(intermediate_states)         self_attention_descriptors = descriptors + output_states          if output_...

[View in documentation](modular_lightglue.py_docs.md)

### `self_attention_hidden_states`

Occurrences: 2

Context: ...tes          if output_hidden_states:             self_attention_hidden_states = (intermediate_states, output_states)          #...

[View in documentation](modular_lightglue.py_docs.md)

### `self_attentions`

Occurrences: 2

Context: ... # Self attention block         attention_output, self_attentions = self.self_attention(             descriptors,  ...

[View in documentation](modular_lightglue.py_docs.md)

### `self_mlp`

Occurrences: 2

Context: ...ightGlueAttention(config, layer_idx)         self.self_mlp = LightGlueMLP(config)         self.cross_attenti...

[View in documentation](modular_lightglue.py_docs.md)

### `sigmoid_log_double_softmax`

Occurrences: 2

Context: ...criptors, all_hidden_states, all_attentions   def sigmoid_log_double_softmax(     similarity: torch.Tensor, matchability0: tor...

[View in documentation](modular_lightglue.py_docs.md)

### `similarity`

Occurrences: 13

Context: ..._attentions   def sigmoid_log_double_softmax(     similarity: torch.Tensor, matchability0: torch.Tensor, match...

[View in documentation](modular_lightglue.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...    ```     """      model_type = "lightglue"     sub_configs = {"keypoint_detector_config": AutoConfig}      d...

[View in documentation](modular_lightglue.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = False     _supports_flash_attn = True     _supp...

[View in documentation](modular_lightglue.py_docs.md)

### `target_sizes`

Occurrences: 4

Context: ...outputs: LightGlueKeypointMatchingOutput,         target_sizes: Union[TensorType, list[tuple]],         threshol...

[View in documentation](modular_lightglue.py_docs.md)

### `token_confidence`

Occurrences: 2

Context: ...config.num_hidden_layers)]         )         self.token_confidence = nn.ModuleList(             [LightGlueTokenConfi...

[View in documentation](modular_lightglue.py_docs.md)

### `torch`

Occurrences: 128

Context: ...import Optional, Union  import numpy as np import torch from torch import nn from torch.nn.utils.rnn impo...

[View in documentation](modular_lightglue.py_docs.md)

### `torch.nn.utils.rnn`

Occurrences: 1

Context: ...umpy as np import torch from torch import nn from torch.nn.utils.rnn import pad_sequence  from ...configuration_utils ...

[View in documentation](modular_lightglue.py_docs.md)

### `transformer_layers`

Occurrences: 2

Context: ... LightGluePositionalEncoder(config)          self.transformer_layers = nn.ModuleList(             [LightGlueTransforme...

[View in documentation](modular_lightglue.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...     Examples:         ```python         >>> from transformers import LightGlueConfig, LightGlueForKeypointMatch...

[View in documentation](modular_lightglue.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         hid...

[View in documentation](modular_lightglue.py_docs.md)

### `trust_remote_code`

Occurrences: 9

Context: ... projection layers during self-attention.         trust_remote_code (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_lightglue.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import numpy as np import...

[View in documentation](modular_lightglue.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...hape).transpose(1, 2)         value_states = self.v_proj(current_states).view(hidden_shape).transpose(1, 2...

[View in documentation](modular_lightglue.py_docs.md)

### `value_states`

Occurrences: 2

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_states = self.v_proj(current_states).view(hidden_shape)....

[View in documentation](modular_lightglue.py_docs.md)

### `width_confidence`

Occurrences: 8

Context: ... threshold used to perform early stopping         width_confidence (`float`, *optional*, defaults to 0.99):         ...

[View in documentation](modular_lightglue.py_docs.md)

### `zero`

Occurrences: 4

Context: ...ror("descriptor_dim % num_heads is different from zero")          self.descriptor_dim = descriptor_dim  ...

[View in documentation](modular_lightglue.py_docs.md)

