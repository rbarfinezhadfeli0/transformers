# Keywords: modeling_superglue.py

**File**: `src/transformers/models/superglue/modeling_superglue.py`
**Keywords extracted**: 159

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoImageProcessor, AutoModel         >>> import torch         >>> f...

[View in documentation](modeling_superglue.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ... >>> from transformers import AutoImageProcessor, AutoModel         >>> import torch         >>> from PIL imp...

[View in documentation](modeling_superglue.py_docs.md)

### `AutoModelForKeypointDetection`

Occurrences: 2

Context: ...utput, auto_docstring, logging from ..auto import AutoModelForKeypointDetection   logger = logging.get_logger(__name__)   def con...

[View in documentation](modeling_superglue.py_docs.md)

### `DeTone`

Occurrences: 1

Context: ...matching points.      Paul-Edouard Sarlin, Daniel DeTone, Tomasz Malisiewicz, and Andrew     Rabinovich. S...

[View in documentation](modeling_superglue.py_docs.md)

### `FloatTensor`

Occurrences: 24

Context: ...ingOutput(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*):         Loss compu...

[View in documentation](modeling_superglue.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_superglue.py_docs.md)

### `Image`

Occurrences: 7

Context: ...x, y) format.         height (`int`):             Image height.         width (`int`):             Image ...

[View in documentation](modeling_superglue.py_docs.md)

### `IntTensor`

Occurrences: 2

Context: ...cted keypoints in a given image.     mask (`torch.IntTensor` of shape `(batch_size, num_keypoints)`):        ...

[View in documentation](modeling_superglue.py_docs.md)

### `KeypointMatchingOutput`

Occurrences: 3

Context: ...eypoint matching     information.     """ ) class KeypointMatchingOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_superglue.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...torch.FloatTensor,         labels: Optional[torch.LongTensor] = None,         output_attentions: Optional[bool...

[View in documentation](modeling_superglue.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...mport initialization as init from ...utils import ModelOutput, auto_docstring, logging from ..auto import AutoM...

[View in documentation](modeling_superglue.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ... encoder_channels[-1]))         self.encoder = nn.ModuleList(layers)      def forward(         self,         k...

[View in documentation](modeling_superglue.py_docs.md)

### `Optional`

Occurrences: 34

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from t...

[View in documentation](modeling_superglue.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ch from torch import nn  from transformers import PreTrainedModel from transformers.models.superglue.configuration_...

[View in documentation](modeling_superglue.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch SuperGlue model."""  import math from dataclasses...

[View in documentation](modeling_superglue.py_docs.md)

### `SuperGlue`

Occurrences: 5

Context: ...s and # limitations under the License. """PyTorch SuperGlue model."""  import math from dataclasses import da...

[View in documentation](modeling_superglue.py_docs.md)

### `SuperGlueAttention`

Occurrences: 2

Context: ... {     "eager": SuperGlueSelfAttention, }   class SuperGlueAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_superglue.py_docs.md)

### `SuperGlueAttentionalGNN`

Occurrences: 2

Context: ...idden_state, all_hidden_states, attention   class SuperGlueAttentionalGNN(nn.Module):     def __init__(self, config: SuperG...

[View in documentation](modeling_superglue.py_docs.md)

### `SuperGlueAttentionalPropagation`

Occurrences: 2

Context: ... if we output them         return outputs   class SuperGlueAttentionalPropagation(nn.Module):     def __init__(self, config: SuperG...

[View in documentation](modeling_superglue.py_docs.md)

### `SuperGlueConfig`

Occurrences: 9

Context: ...s.models.superglue.configuration_superglue import SuperGlueConfig  from ... import initialization as init from ...u...

[View in documentation](modeling_superglue.py_docs.md)

### `SuperGlueFinalProjection`

Occurrences: 2

Context: ...iptors, all_hidden_states, all_attentions   class SuperGlueFinalProjection(nn.Module):     def __init__(self, config: SuperG...

[View in documentation](modeling_superglue.py_docs.md)

### `SuperGlueForKeypointMatching`

Occurrences: 2

Context: ... outputting the matching of them.     """ ) class SuperGlueForKeypointMatching(SuperGluePreTrainedModel):     """SuperGlue featu...

[View in documentation](modeling_superglue.py_docs.md)

### `SuperGlueKeypointEncoder`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class SuperGlueKeypointEncoder(nn.Module):     def __init__(self, config: SuperG...

[View in documentation](modeling_superglue.py_docs.md)

### `SuperGlueModel`

Occurrences: 1

Context: ... attention mask is (precomputed for all layers in SuperGlueModel forward() function)             attention_scores ...

[View in documentation](modeling_superglue.py_docs.md)

### `SuperGlueMultiLayerPerceptron`

Occurrences: 3

Context: ...Optional[tuple[torch.FloatTensor]] = None   class SuperGlueMultiLayerPerceptron(nn.Module):     def __init__(self, config: SuperG...

[View in documentation](modeling_superglue.py_docs.md)

### `SuperGluePreTrainedModel`

Occurrences: 3

Context: ...f.final_proj(descriptors)   @auto_docstring class SuperGluePreTrainedModel(PreTrainedModel):     config: SuperGlueConfig    ...

[View in documentation](modeling_superglue.py_docs.md)

### `SuperGluePretrainedNetwork`

Occurrences: 2

Context: ...          >>> url = "https://github.com/magicleap/SuperGluePretrainedNetwork/blob/master/assets/phototourism_sample_images/lon...

[View in documentation](modeling_superglue.py_docs.md)

### `SuperGlueSelfAttention`

Occurrences: 2

Context: ...   return hidden_state, all_hidden_states   class SuperGlueSelfAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_superglue.py_docs.md)

### `SuperGlueSelfOutput`

Occurrences: 2

Context: ... outputs + (None,)         return outputs   class SuperGlueSelfOutput(nn.Module):     def __init__(self, config: SuperG...

[View in documentation](modeling_superglue.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_superglue.py_docs.md)

### `__init__`

Occurrences: 18

Context: ...SuperGlueMultiLayerPerceptron(nn.Module):     def __init__(self, config: SuperGlueConfig, in_channels: int, ...

[View in documentation](modeling_superglue.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...odalities = "image"      @torch.no_grad()     def _init_weights(self, module: nn.Module) -> None:         """Init...

[View in documentation](modeling_superglue.py_docs.md)

### `_match_image_pair`

Occurrences: 2

Context: ...e", bin_score)          self.post_init()      def _match_image_pair(         self,         keypoints: torch.Tensor,  ...

[View in documentation](modeling_superglue.py_docs.md)

### `absolute_keypoints`

Occurrences: 6

Context: ...  mask = mask.reshape(batch_size, 2, -1)          absolute_keypoints = keypoints.clone()         absolute_keypoints[:,...

[View in documentation](modeling_superglue.py_docs.md)

### `all_attentions`

Occurrences: 12

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          batc...

[View in documentation](modeling_superglue.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_superglue.py_docs.md)

### `all_hidden_states`

Occurrences: 26

Context: ...e = torch.cat([keypoints, scores], dim=2)         all_hidden_states = () if output_hidden_states else None         fo...

[View in documentation](modeling_superglue.py_docs.md)

### `arange_like`

Occurrences: 3

Context: ...M+N     return log_optimal_transport_matrix   def arange_like(x, dim: int) -> torch.Tensor:     return x.new_on...

[View in documentation](modeling_superglue.py_docs.md)

### `attention_head_size`

Occurrences: 6

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_superglue.py_docs.md)

### `attention_mask`

Occurrences: 12

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.FloatTensor] = None,         enco...

[View in documentation](modeling_superglue.py_docs.md)

### `attention_output`

Occurrences: 2

Context: ...t_attentions=output_attentions,         )         attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_superglue.py_docs.md)

### `attention_outputs`

Occurrences: 3

Context: ...Tensor]], Optional[tuple[torch.Tensor]]]:         attention_outputs = self.attention(             descriptors,       ...

[View in documentation](modeling_superglue.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_superglue.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)          self.is_decoder = config.is_decoder    ...

[View in documentation](modeling_superglue.py_docs.md)

### `attention_scores`

Occurrences: 6

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_superglue.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...ization as init from ...utils import ModelOutput, auto_docstring, logging from ..auto import AutoModelForKeypointD...

[View in documentation](modeling_superglue.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...PreTrainedModel):     config: SuperGlueConfig     base_model_prefix = "superglue"     main_input_name = "pixel_values...

[View in documentation](modeling_superglue.py_docs.md)

### `batch_norm`

Occurrences: 2

Context: ...nn.Linear(in_channels, out_channels)         self.batch_norm = nn.BatchNorm1d(out_channels)         self.activ...

[View in documentation](modeling_superglue.py_docs.md)

### `batch_size`

Occurrences: 57

Context: ...rgs:         keypoints (`torch.Tensor` of shape `(batch_size, num_keypoints, 2)`):             Keypoints locat...

[View in documentation](modeling_superglue.py_docs.md)

### `bin_score`

Occurrences: 6

Context: ..._init_weights(module)         if hasattr(module, "bin_score"):             init.ones_(module.bin_score)   @au...

[View in documentation](modeling_superglue.py_docs.md)

### `concat_pairs`

Occurrences: 1

Context: ...ion   logger = logging.get_logger(__name__)   def concat_pairs(tensor_tuple0: tuple[torch.Tensor], tensor_tuple1...

[View in documentation](modeling_superglue.py_docs.md)

### `configuration_superglue`

Occurrences: 1

Context: ...reTrainedModel from transformers.models.superglue.configuration_superglue import SuperGlueConfig  from ... import initializ...

[View in documentation](modeling_superglue.py_docs.md)

### `context_layer`

Occurrences: 8

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_superglue.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...ntion = encoder_hidden_states is not None         current_states = encoder_hidden_states if is_cross_attention els...

[View in documentation](modeling_superglue.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...).cumsum(0) - 1   @dataclass @auto_docstring(     custom_intro="""     Base class for outputs of keypoint matchi...

[View in documentation](modeling_superglue.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...ue model."""  import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_superglue.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ... """PyTorch SuperGlue model."""  import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_superglue.py_docs.md)

### `descriptor_dim`

Occurrences: 3

Context: ...riptors (`torch.Tensor` of shape `(batch_size, 2, descriptor_dim, num_keypoints)`):                 Descriptors of...

[View in documentation](modeling_superglue.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_superglue.py_docs.md)

### `encoded_keypoints`

Occurrences: 3

Context: ...lize_keypoints(keypoints, height, width)          encoded_keypoints = self.keypoint_encoder(keypoints, scores, output...

[View in documentation](modeling_superglue.py_docs.md)

### `encoder_attention_mask`

Occurrences: 12

Context: ...ates: Optional[torch.FloatTensor] = None,         encoder_attention_mask: Optional[torch.FloatTensor] = None,         outp...

[View in documentation](modeling_superglue.py_docs.md)

### `encoder_channels`

Occurrences: 6

Context: ...nates and 1 for the score of the keypoint         encoder_channels = [3] + layer_sizes + [hidden_size]          laye...

[View in documentation](modeling_superglue.py_docs.md)

### `encoder_hidden_states`

Occurrences: 13

Context: ...mask: Optional[torch.FloatTensor] = None,         encoder_hidden_states: Optional[torch.FloatTensor] = None,         enco...

[View in documentation](modeling_superglue.py_docs.md)

### `extended_attention_mask`

Occurrences: 3

Context: ...     input_shape = descriptors.size()             extended_attention_mask = self.get_extended_attention_mask(mask, input_sh...

[View in documentation](modeling_superglue.py_docs.md)

### `final_descriptors`

Occurrences: 3

Context: ...h_size, 2, num_keypoints, descriptor_dim)         final_descriptors = projected_descriptors.reshape(batch_size, 2, nu...

[View in documentation](modeling_superglue.py_docs.md)

### `final_proj`

Occurrences: 2

Context: ...    hidden_size = config.hidden_size         self.final_proj = nn.Linear(hidden_size, hidden_size, bias=True) ...

[View in documentation](modeling_superglue.py_docs.md)

### `final_projection`

Occurrences: 2

Context: ...nn = SuperGlueAttentionalGNN(config)         self.final_projection = SuperGlueFinalProjection(config)          bin_s...

[View in documentation](modeling_superglue.py_docs.md)

### `forward`

Occurrences: 10

Context: ...els)         self.activation = nn.ReLU()      def forward(self, hidden_state: torch.Tensor) -> torch.Tensor...

[View in documentation](modeling_superglue.py_docs.md)

### `from`

Occurrences: 13

Context: ...ense. """PyTorch SuperGlue model."""  import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_superglue.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...keypoint_detector = AutoModelForKeypointDetection.from_config(config.keypoint_detector_config)          self.ke...

[View in documentation](modeling_superglue.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...age2]          >>> processor = AutoImageProcessor.from_pretrained("magic-leap-community/superglue_outdoor")        ...

[View in documentation](modeling_superglue.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...size()             extended_attention_mask = self.get_extended_attention_mask(mask, input_shape)         else:             exte...

[View in documentation](modeling_superglue.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... AutoModelForKeypointDetection   logger = logging.get_logger(__name__)   def concat_pairs(tensor_tuple0: tuple...

[View in documentation](modeling_superglue.py_docs.md)

### `gnn_layer`

Occurrences: 2

Context: ...= all_hidden_states + (descriptors,)          for gnn_layer, layer_type in zip(self.layers, self.layers_types...

[View in documentation](modeling_superglue.py_docs.md)

### `gnn_layers_types`

Occurrences: 1

Context: ...ig.hidden_size         self.layers_types = config.gnn_layers_types         self.layers = nn.ModuleList([SuperGlueAtt...

[View in documentation](modeling_superglue.py_docs.md)

### `gnn_outputs`

Occurrences: 8

Context: ...         else None                 )              gnn_outputs = gnn_layer(                 descriptors,        ...

[View in documentation](modeling_superglue.py_docs.md)

### `hidden_size`

Occurrences: 28

Context: ...yer_sizes = config.keypoint_encoder_sizes         hidden_size = config.hidden_size         # 3 here consists of...

[View in documentation](modeling_superglue.py_docs.md)

### `hidden_state`

Occurrences: 22

Context: ...elf.activation = nn.ReLU()      def forward(self, hidden_state: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_superglue.py_docs.md)

### `hidden_states`

Occurrences: 17

Context: ...ing_scores are keypoint matching information.     hidden_states (`tuple[torch.FloatTensor, ...]`, *optional*):   ...

[View in documentation](modeling_superglue.py_docs.md)

### `image`

Occurrences: 11

Context: ...   """     Normalize keypoints locations based on image image_shape      Args:         keypoints (`torch....

[View in documentation](modeling_superglue.py_docs.md)

### `image_shape`

Occurrences: 1

Context: ...     Normalize keypoints locations based on image image_shape      Args:         keypoints (`torch.Tensor` of s...

[View in documentation](modeling_superglue.py_docs.md)

### `in_channels`

Occurrences: 2

Context: ...:     def __init__(self, config: SuperGlueConfig, in_channels: int, out_channels: int) -> None:         super()...

[View in documentation](modeling_superglue.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...superglue import SuperGlueConfig  from ... import initialization as init from ...utils import ModelOutput, auto_do...

[View in documentation](modeling_superglue.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...perglue"     main_input_name = "pixel_values"     input_modalities = "image"      @torch.no_grad()     def _init_wei...

[View in documentation](modeling_superglue.py_docs.md)

### `input_shape`

Occurrences: 2

Context: ...n_state          if mask is not None:             input_shape = descriptors.size()             extended_attenti...

[View in documentation](modeling_superglue.py_docs.md)

### `is_cross_attention`

Occurrences: 3

Context: ...der's padding tokens are not attended to.         is_cross_attention = encoder_hidden_states is not None         curre...

[View in documentation](modeling_superglue.py_docs.md)

### `is_decoder`

Occurrences: 3

Context: ...onfig.attention_probs_dropout_prob)          self.is_decoder = config.is_decoder      def forward(         sel...

[View in documentation](modeling_superglue.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...      batch_size = hidden_states.shape[0]         key_layer = (             self.key(current_states)         ...

[View in documentation](modeling_superglue.py_docs.md)

### `keypoint_detections`

Occurrences: 2

Context: ...(batch_size * 2, channels, height, width)         keypoint_detections = self.keypoint_detector(pixel_values)          k...

[View in documentation](modeling_superglue.py_docs.md)

### `keypoint_detector`

Occurrences: 2

Context: ...e:         super().__init__(config)          self.keypoint_detector = AutoModelForKeypointDetection.from_config(confi...

[View in documentation](modeling_superglue.py_docs.md)

### `keypoint_detector_config`

Occurrences: 1

Context: ... AutoModelForKeypointDetection.from_config(config.keypoint_detector_config)          self.keypoint_encoder = SuperGlueKeypoi...

[View in documentation](modeling_superglue.py_docs.md)

### `keypoint_encoder`

Occurrences: 2

Context: ...ig(config.keypoint_detector_config)          self.keypoint_encoder = SuperGlueKeypointEncoder(config)         self.g...

[View in documentation](modeling_superglue.py_docs.md)

### `keypoint_encoder_sizes`

Occurrences: 1

Context: ...  super().__init__()         layer_sizes = config.keypoint_encoder_sizes         hidden_size = config.hidden_size         ...

[View in documentation](modeling_superglue.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...tput_hidden_states=output_hidden_states)          last_hidden_state = encoded_keypoints[0]          # Keypoint MLP en...

[View in documentation](modeling_superglue.py_docs.md)

### `layer_sizes`

Occurrences: 2

Context: ...nfig) -> None:         super().__init__()         layer_sizes = config.keypoint_encoder_sizes         hidden_si...

[View in documentation](modeling_superglue.py_docs.md)

### `layer_type`

Occurrences: 2

Context: ...n_states + (descriptors,)          for gnn_layer, layer_type in zip(self.layers, self.layers_types):          ...

[View in documentation](modeling_superglue.py_docs.md)

### `layers_types`

Occurrences: 3

Context: ...elf.hidden_size = config.hidden_size         self.layers_types = config.gnn_layers_types         self.layers = n...

[View in documentation](modeling_superglue.py_docs.md)

### `log_cost_matrix`

Occurrences: 6

Context: ...ng[:, None, :]   def log_sinkhorn_iterations(     log_cost_matrix: torch.Tensor,     log_source_distribution: torch...

[View in documentation](modeling_superglue.py_docs.md)

### `log_normalization`

Occurrences: 6

Context: ....cat([target_reg_param, reg_param], -1)], 1)      log_normalization = -(num_rows_tensor + num_columns_tensor).log()  ...

[View in documentation](modeling_superglue.py_docs.md)

### `log_optimal_transport`

Occurrences: 2

Context: ...g.unsqueeze(2) + log_v_scaling.unsqueeze(1)   def log_optimal_transport(scores: torch.Tensor, reg_param: torch.Tensor, it...

[View in documentation](modeling_superglue.py_docs.md)

### `log_optimal_transport_matrix`

Occurrences: 5

Context: ...ber of Sinkhorn iterations.      Returns:         log_optimal_transport_matrix: (`torch.Tensor` of shape `(batch_size, num_rows,...

[View in documentation](modeling_superglue.py_docs.md)

### `log_sinkhorn_iterations`

Occurrences: 2

Context: ...- center[:, None, :]) / scaling[:, None, :]   def log_sinkhorn_iterations(     log_cost_matrix: torch.Tensor,     log_sourc...

[View in documentation](modeling_superglue.py_docs.md)

### `log_source_distribution`

Occurrences: 8

Context: ...terations(     log_cost_matrix: torch.Tensor,     log_source_distribution: torch.Tensor,     log_target_distribution: torch...

[View in documentation](modeling_superglue.py_docs.md)

### `log_target_distribution`

Occurrences: 8

Context: ...r,     log_source_distribution: torch.Tensor,     log_target_distribution: torch.Tensor,     num_iterations: int, ) -> torc...

[View in documentation](modeling_superglue.py_docs.md)

### `log_u_scaling`

Occurrences: 4

Context: ...the optimal         transport matrix.     """     log_u_scaling = torch.zeros_like(log_source_distribution)     l...

[View in documentation](modeling_superglue.py_docs.md)

### `log_v_scaling`

Occurrences: 4

Context: ...g = torch.zeros_like(log_source_distribution)     log_v_scaling = torch.zeros_like(log_target_distribution)     f...

[View in documentation](modeling_superglue.py_docs.md)

### `logical_and`

Occurrences: 1

Context: ... mask[:, 1].unsqueeze(1)             mask = torch.logical_and(mask0, mask1)             scores = scores.masked_...

[View in documentation](modeling_superglue.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...lueConfig     base_model_prefix = "superglue"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_superglue.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...cal_and(mask0, mask1)             scores = scores.masked_fill(mask == 0, torch.finfo(scores.dtype).min)        ...

[View in documentation](modeling_superglue.py_docs.md)

### `match_threshold`

Occurrences: 2

Context: ...sholding matrix based on mutual exclusivity and a match_threshold      The correspondence ids use -1 to indicate no...

[View in documentation](modeling_superglue.py_docs.md)

### `matching_scores`

Occurrences: 12

Context: ...dicate which values in the keypoints, matches and matching_scores tensors are keypoint matching     information.   ...

[View in documentation](modeling_superglue.py_docs.md)

### `matching_threshold`

Occurrences: 1

Context: ...res0 = torch.where(matching_scores0 > self.config.matching_threshold, matching_scores0, zero)         matching_scores1...

[View in documentation](modeling_superglue.py_docs.md)

### `math`

Occurrences: 2

Context: ...e License. """PyTorch SuperGlue model."""  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_superglue.py_docs.md)

### `mlp_channels`

Occurrences: 6

Context: ...lf.attention = SuperGlueAttention(config)         mlp_channels = [hidden_size * 2, hidden_size * 2, hidden_size]...

[View in documentation](modeling_superglue.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_superglue.py_docs.md)

### `new_full`

Occurrences: 1

Context: ...1]             return (                 keypoints.new_full(shape, -1, dtype=torch.int),                 keyp...

[View in documentation](modeling_superglue.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...e_like(x, dim: int) -> torch.Tensor:     return x.new_ones(x.shape[dim]).cumsum(0) - 1   @dataclass @auto_do...

[View in documentation](modeling_superglue.py_docs.md)

### `new_tensor`

Occurrences: 4

Context: ...um_columns = scores.shape     one_tensor = scores.new_tensor(1)     num_rows_tensor, num_columns_tensor = (num...

[View in documentation](modeling_superglue.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ..., -1, dtype=torch.int),                 keypoints.new_zeros(shape),                 all_hidden_states,       ...

[View in documentation](modeling_superglue.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...alues"     input_modalities = "image"      @torch.no_grad()     def _init_weights(self, module: nn.Module) ...

[View in documentation](modeling_superglue.py_docs.md)

### `normalize_keypoints`

Occurrences: 2

Context: ...nsor1 in zip(tensor_tuple0, tensor_tuple1))   def normalize_keypoints(keypoints: torch.Tensor, height: int, width: int)...

[View in documentation](modeling_superglue.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_superglue.py_docs.md)

### `num_channels`

Occurrences: 3

Context: ...e output of each stage) of shape `(batch_size, 2, num_channels,         num_keypoints)`, returned when `output_h...

[View in documentation](modeling_superglue.py_docs.md)

### `num_columns`

Occurrences: 9

Context: ... (`torch.Tensor` of shape `(batch_size, num_rows, num_columns)`):             Logarithm of the cost matrix.    ...

[View in documentation](modeling_superglue.py_docs.md)

### `num_columns_tensor`

Occurrences: 3

Context: ...ensor = scores.new_tensor(1)     num_rows_tensor, num_columns_tensor = (num_rows * one_tensor).to(scores), (num_column...

[View in documentation](modeling_superglue.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...r` (one for each layer) of shape `(batch_size, 2, num_heads, num_keypoints,         num_keypoints)`, returned...

[View in documentation](modeling_superglue.py_docs.md)

### `num_iterations`

Occurrences: 3

Context: ...r,     log_target_distribution: torch.Tensor,     num_iterations: int, ) -> torch.Tensor:     """     Perform Sink...

[View in documentation](modeling_superglue.py_docs.md)

### `num_keypoints`

Occurrences: 36

Context: ... keypoints (`torch.Tensor` of shape `(batch_size, num_keypoints, 2)`):             Keypoints locations in (x, y) ...

[View in documentation](modeling_superglue.py_docs.md)

### `num_matches`

Occurrences: 2

Context: ...es (`torch.FloatTensor` of shape `(batch_size, 2, num_matches)`):         Index of keypoint matched in the othe...

[View in documentation](modeling_superglue.py_docs.md)

### `num_rows`

Occurrences: 9

Context: ...ost_matrix (`torch.Tensor` of shape `(batch_size, num_rows, num_columns)`):             Logarithm of the cos...

[View in documentation](modeling_superglue.py_docs.md)

### `num_rows_tensor`

Occurrences: 3

Context: ...s.shape     one_tensor = scores.new_tensor(1)     num_rows_tensor, num_columns_tensor = (num_rows * one_tensor).to(...

[View in documentation](modeling_superglue.py_docs.md)

### `one_tensor`

Occurrences: 3

Context: ...ch_size, num_rows, num_columns = scores.shape     one_tensor = scores.new_tensor(1)     num_rows_tensor, num_c...

[View in documentation](modeling_superglue.py_docs.md)

### `out_channels`

Occurrences: 3

Context: ...(self, config: SuperGlueConfig, in_channels: int, out_channels: int) -> None:         super().__init__()        ...

[View in documentation](modeling_superglue.py_docs.md)

### `output_attentions`

Occurrences: 29

Context: ...eypoints,         num_keypoints)`, returned when `output_attentions=True` is passed or when `config.output_attentions...

[View in documentation](modeling_superglue.py_docs.md)

### `output_hidden_states`

Occurrences: 30

Context: ...channels,         num_keypoints)`, returned when `output_hidden_states=True` is passed or when         `config.output_hi...

[View in documentation](modeling_superglue.py_docs.md)

### `phototourism_sample_images`

Occurrences: 2

Context: ...eap/SuperGluePretrainedNetwork/blob/master/assets/phototourism_sample_images/london_bridge_78916675_4568141288.jpg?raw=true"  ...

[View in documentation](modeling_superglue.py_docs.md)

### `pixel_values`

Occurrences: 11

Context: ...model_prefix = "superglue"     main_input_name = "pixel_values"     input_modalities = "image"      @torch.no_gr...

[View in documentation](modeling_superglue.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...r_parameter("bin_score", bin_score)          self.post_init()      def _match_image_pair(         self,      ...

[View in documentation](modeling_superglue.py_docs.md)

### `projected_descriptors`

Occurrences: 3

Context: ...tputs[0]          # Final MLP projection.         projected_descriptors = self.final_projection(descriptors)          # (...

[View in documentation](modeling_superglue.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...e)             .transpose(1, 2)         )         query_layer = (             self.query(hidden_states)        ...

[View in documentation](modeling_superglue.py_docs.md)

### `reg_param`

Occurrences: 7

Context: ...  def log_optimal_transport(scores: torch.Tensor, reg_param: torch.Tensor, iterations: int) -> torch.Tensor: ...

[View in documentation](modeling_superglue.py_docs.md)

### `register_parameter`

Occurrences: 1

Context: ...orch.nn.Parameter(torch.tensor(1.0))         self.register_parameter("bin_score", bin_score)          self.post_init()...

[View in documentation](modeling_superglue.py_docs.md)

### `requests`

Occurrences: 3

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "https://github.com/magicleap/...

[View in documentation](modeling_superglue.py_docs.md)

### `return_dict`

Occurrences: 5

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple, Key...

[View in documentation](modeling_superglue.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...rad():         >>>     inputs = processor(images, return_tensors="pt")         >>>     outputs = model(**inputs)  ...

[View in documentation](modeling_superglue.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...l] = False,     ) -> tuple[torch.Tensor]:         self_outputs = self.self(             hidden_states,          ...

[View in documentation](modeling_superglue.py_docs.md)

### `sinkhorn_iterations`

Occurrences: 1

Context: ...rt(scores, self.bin_score, iterations=self.config.sinkhorn_iterations)          # Get the matches with score above "mat...

[View in documentation](modeling_superglue.py_docs.md)

### `source_reg_param`

Occurrences: 2

Context: ...ores), (num_columns * one_tensor).to(scores)      source_reg_param = reg_param.expand(batch_size, num_rows, 1)     t...

[View in documentation](modeling_superglue.py_docs.md)

### `superglue_outdoor`

Occurrences: 2

Context: ...geProcessor.from_pretrained("magic-leap-community/superglue_outdoor")         >>> model = AutoModel.from_pretrained("...

[View in documentation](modeling_superglue.py_docs.md)

### `target_reg_param`

Occurrences: 2

Context: ...m = reg_param.expand(batch_size, num_rows, 1)     target_reg_param = reg_param.expand(batch_size, 1, num_columns)   ...

[View in documentation](modeling_superglue.py_docs.md)

### `torch`

Occurrences: 122

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from transformers import Pr...

[View in documentation](modeling_superglue.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...l, Union  import torch from torch import nn  from transformers import PreTrainedModel from transformers.models.s...

[View in documentation](modeling_superglue.py_docs.md)

### `transformers.models.superglue.configuration_superglue`

Occurrences: 1

Context: ...nn  from transformers import PreTrainedModel from transformers.models.superglue.configuration_superglue import SuperGlueConfig  from ... import initializ...

[View in documentation](modeling_superglue.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_superglue.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if pixel_values.ndim != 5 or pixel_value...

[View in documentation](modeling_superglue.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...e)             .transpose(1, 2)         )         value_layer = (             self.value(current_states)       ...

[View in documentation](modeling_superglue.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ...ansport matrix.     """     log_u_scaling = torch.zeros_like(log_source_distribution)     log_v_scaling = torc...

[View in documentation](modeling_superglue.py_docs.md)

