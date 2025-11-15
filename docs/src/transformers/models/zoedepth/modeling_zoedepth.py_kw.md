# Keywords: modeling_zoedepth.py

**File**: `src/transformers/models/zoedepth/modeling_zoedepth.py`
**Keywords extracted**: 243

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ... from torch import nn  from ...activations import ACT2FN from ...modeling_outputs import DepthEstimatorOut...

[View in documentation](modeling_zoedepth.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoImageProcessor, ZoeDepthForDepthEstimation         >>> import to...

[View in documentation](modeling_zoedepth.py_docs.md)

### `DepthEstimatorOutput`

Occurrences: 3

Context: ...ons import ACT2FN from ...modeling_outputs import DepthEstimatorOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_zoedepth.py_docs.md)

### `FloatTensor`

Occurrences: 11

Context: ...torOutput(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `labe...

[View in documentation](modeling_zoedepth.py_docs.md)

### `GroundingDino`

Occurrences: 1

Context: ...ounding_dino.GroundingDinoMultiheadAttention with GroundingDino->ZoeDepth class ZoeDepthMultiheadAttention(nn.Mod...

[View in documentation](modeling_zoedepth.py_docs.md)

### `GroundingDinoMultiheadAttention`

Occurrences: 1

Context: ...ers.models.grounding_dino.modeling_grounding_dino.GroundingDinoMultiheadAttention with GroundingDino->ZoeDepth class ZoeDepthMultih...

[View in documentation](modeling_zoedepth.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... coding=utf-8 # Copyright 2024 Intel Labs and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_zoedepth.py_docs.md)

### `Image`

Occurrences: 3

Context: ...>> import numpy as np         >>> from PIL import Image         >>> import requests          >>> url = "h...

[View in documentation](modeling_zoedepth.py_docs.md)

### `IndexError`

Occurrences: 1

Context: ...e"] == bin_configurations_name][0]         except IndexError:             raise ValueError(f"bin_configuration...

[View in documentation](modeling_zoedepth.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...diate_size, hidden_size)          self.norm1 = nn.LayerNorm(hidden_size)         self.norm2 = nn.LayerNorm(hi...

[View in documentation](modeling_zoedepth.py_docs.md)

### `LogBinomialSoftmax`

Occurrences: 2

Context: ...log(k) - (n - k) * torch.log(n - k + eps)   class LogBinomialSoftmax(nn.Module):     def __init__(self, n_classes=256,...

[View in documentation](modeling_zoedepth.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...torch.FloatTensor,         labels: Optional[torch.LongTensor] = None,         output_attentions: Optional[bool...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging from ...utils.backbone_u...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ModuleDict`

Occurrences: 5

Context: ...or each bin configuration         # Create a map (ModuleDict) of 'name' -> seed_bin_regressor         self.see...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ModuleList`

Occurrences: 10

Context: ...pe = config.readout_type         self.layers = nn.ModuleList()          for neck_hidden_size, factor in zip(co...

[View in documentation](modeling_zoedepth.py_docs.md)

### `MultiheadAttention`

Occurrences: 1

Context: ...n.Module):     """Equivalent implementation of nn.MultiheadAttention with `batch_first=True`."""      # Ignore copy   ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...         if labels is not None:             raise NotImplementedError("Training is not implemented yet")          retur...

[View in documentation](modeling_zoedepth.py_docs.md)

### `Optional`

Occurrences: 16

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_zoedepth.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...epthEstimatorOutput from ...modeling_utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_zoedepth.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch ZoeDepth model."""  import math from dataclasses ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ReLu`

Occurrences: 1

Context: ... # we need the features here (after second conv + ReLu)         features = hidden_states         hidden_...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ResidualConvUnit`

Occurrences: 1

Context: ...eDepthPreActResidualLayer(nn.Module):     """     ResidualConvUnit, pre-activate residual unit.      Args:         c...

[View in documentation](modeling_zoedepth.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...(hidden_states, (tuple, list)):             raise TypeError("hidden_states should be a tuple or list of tenso...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...self.config.neck_hidden_sizes):             raise ValueError("The number of hidden states should be equal to t...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ZoeDepth`

Occurrences: 13

Context: ...s and # limitations under the License. """PyTorch ZoeDepth model."""  import math from dataclasses import da...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ZoeDepthAttractorLayer`

Occurrences: 3

Context: ... return dx.div(1 + alpha * dx.pow(gamma))   class ZoeDepthAttractorLayer(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ZoeDepthAttractorLayerUnnormed`

Occurrences: 3

Context: ...      return bin_new_centers, bin_centers   class ZoeDepthAttractorLayerUnnormed(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ZoeDepthConditionalLogBinomialSoftmax`

Occurrences: 3

Context: ...  return self.act(y / temperature, dim=1)   class ZoeDepthConditionalLogBinomialSoftmax(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ZoeDepthConfig`

Occurrences: 9

Context: ...load_backbone from .configuration_zoedepth import ZoeDepthConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ZoeDepthDepthEstimatorOutput`

Occurrences: 2

Context: ...omain logits (ZoeDepth specific).     """ ) class ZoeDepthDepthEstimatorOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ZoeDepthFeatureFusionLayer`

Occurrences: 2

Context: ...ck_hidden_sizes)):             self.layers.append(ZoeDepthFeatureFusionLayer(config))      def forward(self, hidden_states):  ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ZoeDepthFeatureFusionStage`

Occurrences: 3

Context: ...pt.DPTFeatureFusionStage with DPT->ZoeDepth class ZoeDepthFeatureFusionStage(nn.Module):     def __init__(self, config: ZoeDep...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ZoeDepthForDepthEstimation`

Occurrences: 4

Context: ... depth estimation head(s) on top.     """ ) class ZoeDepthForDepthEstimation(ZoeDepthPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ZoeDepthMLPClassifier`

Occurrences: 2

Context: ...i](embeddings)          return embeddings   class ZoeDepthMLPClassifier(nn.Module):     def __init__(self, in_features, o...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ZoeDepthMetricDepthEstimationHead`

Occurrences: 2

Context: ...=True)          return out, domain_logits   class ZoeDepthMetricDepthEstimationHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ZoeDepthModel`

Occurrences: 1

Context: ... attention mask is (precomputed for all layers in ZoeDepthModel forward() function)             attention_scores ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ZoeDepthMultiheadAttention`

Occurrences: 2

Context: ...iheadAttention with GroundingDino->ZoeDepth class ZoeDepthMultiheadAttention(nn.Module):     """Equivalent implementation of n...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ZoeDepthMultipleMetricDepthEstimationHeads`

Occurrences: 2

Context: ...dden_state)          return domain_logits   class ZoeDepthMultipleMetricDepthEstimationHeads(nn.Module):     """     Multiple metric depth est...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ZoeDepthNeck`

Occurrences: 3

Context: ...idden_state)          return hidden_state   class ZoeDepthNeck(nn.Module):     """     ZoeDepthNeck. A neck is a...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ZoeDepthPatchTransformerEncoder`

Occurrences: 2

Context: ... src = self.norm2(src)         return src   class ZoeDepthPatchTransformerEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ZoeDepthPreActResidualLayer`

Occurrences: 3

Context: ...t.DPTPreActResidualLayer with DPT->ZoeDepth class ZoeDepthPreActResidualLayer(nn.Module):     """     ResidualConvUnit, pre-act...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ZoeDepthPreTrainedModel`

Occurrences: 3

Context: ..., it's done int the backend @auto_docstring class ZoeDepthPreTrainedModel(PreTrainedModel):     config: ZoeDepthConfig     ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ZoeDepthProjector`

Occurrences: 5

Context: ...      return bin_new_centers, bin_centers   class ZoeDepthProjector(nn.Module):     def __init__(self, in_features, o...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ZoeDepthReassembleLayer`

Occurrences: 2

Context: ...assemble_factors):             self.layers.append(ZoeDepthReassembleLayer(config, channels=neck_hidden_size, factor=factor)...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ZoeDepthReassembleStage`

Occurrences: 3

Context: ...nal[tuple[torch.FloatTensor, ...]] = None   class ZoeDepthReassembleStage(nn.Module):     """     This class reassembles th...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ZoeDepthRelativeDepthEstimationHead`

Occurrences: 2

Context: ...res)          return output, features[-1]   class ZoeDepthRelativeDepthEstimationHead(nn.Module):     """     Relative depth estimation...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ZoeDepthSeedBinRegressor`

Occurrences: 3

Context: ...ial_transform(probabilities, temperature)   class ZoeDepthSeedBinRegressor(nn.Module):     def __init__(self, config, n_bins...

[View in documentation](modeling_zoedepth.py_docs.md)

### `ZoeDepthTransformerEncoderLayer`

Occurrences: 2

Context: ... (context_layer,)          return outputs   class ZoeDepthTransformerEncoderLayer(nn.Module):     def __init__(self, config, dropou...

[View in documentation](modeling_zoedepth.py_docs.md)

### `__init__`

Occurrences: 41

Context: ...defining the model architecture.     """      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `add_projection`

Occurrences: 1

Context: ...         self.projection = None         if config.add_projection:             self.projection = nn.Conv2d(256, 256...

[View in documentation](modeling_zoedepth.py_docs.md)

### `align_corner`

Occurrences: 1

Context: ... *optional*, defaults to `True`):             The align_corner setting for bilinear upsample.     """      def _...

[View in documentation](modeling_zoedepth.py_docs.md)

### `align_corners`

Occurrences: 17

Context: ...on class defining the model architecture.         align_corners (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...t(hidden_size / num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_zoedepth.py_docs.md)

### `attention_head_size`

Occurrences: 6

Context: ...ttention_heads = num_attention_heads         self.attention_head_size = int(hidden_size / num_attention_heads)         ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...rch.Tensor,         values: torch.Tensor,         attention_mask: Optional[torch.FloatTensor] = None,         outp...

[View in documentation](modeling_zoedepth.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_zoedepth.py_docs.md)

### `attention_scores`

Occurrences: 6

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_zoedepth.py_docs.md)

### `attractor_alpha`

Occurrences: 3

Context: ...  super().__init__()          self.alpha = config.attractor_alpha         self.gemma = config.attractor_gamma      ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `attractor_gamma`

Occurrences: 1

Context: ...onfig.attractor_alpha         self.gemma = config.attractor_gamma         self.kind = config.attractor_kind        ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `attractor_kind`

Occurrences: 2

Context: ...config.attractor_gamma         self.kind = config.attractor_kind          self.n_attractors = n_attractors        ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `attractor_type`

Occurrences: 1

Context: ...inear", align_corners=True)          # note: only attractor_type = "exp" is supported here, since no checkpoints w...

[View in documentation](modeling_zoedepth.py_docs.md)

### `attractors_normed`

Occurrences: 3

Context: ...o maintain compatibility with the weights         attractors_normed = attractors[:, :, 0, ...]  # batch_size, batch_s...

[View in documentation](modeling_zoedepth.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging from ...utils.backbone_utils import load...

[View in documentation](modeling_zoedepth.py_docs.md)

### `backbone_config`

Occurrences: 2

Context: ...hical backbone (e.g. ViT, BEiT)         if config.backbone_config is not None and config.backbone_config.model_type...

[View in documentation](modeling_zoedepth.py_docs.md)

### `backbone_hidden_size`

Occurrences: 3

Context: ... nn.ModuleList()             hidden_size = config.backbone_hidden_size             for _ in config.neck_hidden_sizes:   ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...odelOutput, auto_docstring, logging from ...utils.backbone_utils import load_backbone from .configuration_zoedepth...

[View in documentation](modeling_zoedepth.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...(PreTrainedModel):     config: ZoeDepthConfig     base_model_prefix = "zoedepth"     main_input_name = "pixel_values"...

[View in documentation](modeling_zoedepth.py_docs.md)

### `batch_first`

Occurrences: 1

Context: ...ent implementation of nn.MultiheadAttention with `batch_first=True`."""      # Ignore copy     def __init__(sel...

[View in documentation](modeling_zoedepth.py_docs.md)

### `batch_norm_eps`

Occurrences: 2

Context: ...BatchNorm2d(config.fusion_hidden_size, eps=config.batch_norm_eps)             self.batch_norm2 = nn.BatchNorm2d(co...

[View in documentation](modeling_zoedepth.py_docs.md)

### `batch_size`

Occurrences: 46

Context: ...    domain_logits (`torch.FloatTensor` of shape `(batch_size, num_domains)`):         Logits for each domain (...

[View in documentation](modeling_zoedepth.py_docs.md)

### `bin_centers`

Occurrences: 39

Context: ... = self.act1(x)         x = self.conv2(x)         bin_centers = self.act2(x)          if self.bin_centers_type ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `bin_centers_type`

Occurrences: 16

Context: ...eatures = config.bottleneck_features         self.bin_centers_type = config.bin_centers_type         self.min_depth ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `bin_configuration`

Occurrences: 4

Context: ...elf, config):         super().__init__()          bin_configuration = config.bin_configurations[0]         n_bins = b...

[View in documentation](modeling_zoedepth.py_docs.md)

### `bin_configurations`

Occurrences: 9

Context: ...n_attractors = config.num_attractors         self.bin_configurations = config.bin_configurations         self.bin_cent...

[View in documentation](modeling_zoedepth.py_docs.md)

### `bin_configurations_name`

Occurrences: 7

Context: ...configuration in self.bin_configurations]         bin_configurations_name = names[torch.argmax(domain_vote, dim=-1).squeeze...

[View in documentation](modeling_zoedepth.py_docs.md)

### `bin_configurationss`

Occurrences: 1

Context: ...tions_name {bin_configurations_name} not found in bin_configurationss")          min_depth = conf["min_depth"]         ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `bin_edges`

Occurrences: 3

Context: ...ch_size, num_channels, height, width)             bin_edges = torch.cumsum(bin_widths, dim=1)              bi...

[View in documentation](modeling_zoedepth.py_docs.md)

### `bin_embedding`

Occurrences: 12

Context: ...jectors, attractors, feature_blocks):             bin_embedding = projector(feature)             bin, bin_centers...

[View in documentation](modeling_zoedepth.py_docs.md)

### `bin_embedding_dim`

Occurrences: 15

Context: ...tor points         in_features = mlp_dim = config.bin_embedding_dim         self.conv1 = nn.Conv2d(in_features, mlp_d...

[View in documentation](modeling_zoedepth.py_docs.md)

### `bin_new_centers`

Occurrences: 6

Context: ...   delta_c = delta_c / self.n_attractors          bin_new_centers = bin_centers + delta_c         bin_centers = (se...

[View in documentation](modeling_zoedepth.py_docs.md)

### `bin_width`

Occurrences: 1

Context: ...d(self, x):         """         Returns tensor of bin_width vectors (centers). One vector b for every pixel  ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `bin_widths`

Occurrences: 4

Context: ...ch_size, num_channels, height, width)             bin_widths = (self.max_depth - self.min_depth) * bin_widths_...

[View in documentation](modeling_zoedepth.py_docs.md)

### `bin_widths_normed`

Occurrences: 3

Context: ...     bin_centers = bin_centers + 1e-3             bin_widths_normed = bin_centers / bin_centers.sum(dim=1, keepdim=Tr...

[View in documentation](modeling_zoedepth.py_docs.md)

### `bottleneck_factor`

Occurrences: 4

Context: ...    condition_dim,         n_classes=256,         bottleneck_factor=2,     ):         """Per-pixel MLP followed by a ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `bottleneck_features`

Occurrences: 12

Context: ...r().__init__()          self.in_features = config.bottleneck_features         self.bin_centers_type = config.bin_center...

[View in documentation](modeling_zoedepth.py_docs.md)

### `cls_token`

Occurrences: 3

Context: ...states = torch.cat(hidden_states, dim=0)          cls_token, hidden_states = hidden_states[:, 0], hidden_stat...

[View in documentation](modeling_zoedepth.py_docs.md)

### `condition_dim`

Occurrences: 4

Context: ...elf,         config,         in_features,         condition_dim,         n_classes=256,         bottleneck_factor...

[View in documentation](modeling_zoedepth.py_docs.md)

### `condition_feature`

Occurrences: 3

Context: ...rch.softmax)      def forward(self, main_feature, condition_feature):         """         Args:             main_feat...

[View in documentation](modeling_zoedepth.py_docs.md)

### `conditional_log_binomial`

Occurrences: 6

Context: ... binomial for each bin configuration         self.conditional_log_binomial = nn.ModuleDict(             {                 co...

[View in documentation](modeling_zoedepth.py_docs.md)

### `configuration_zoedepth`

Occurrences: 1

Context: .....utils.backbone_utils import load_backbone from .configuration_zoedepth import ZoeDepthConfig   logger = logging.get_logg...

[View in documentation](modeling_zoedepth.py_docs.md)

### `context_layer`

Occurrences: 10

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Extension of `DepthEstimatorOutput` to in...

[View in documentation](modeling_zoedepth.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...th model."""  import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: .... """PyTorch ZoeDepth model."""  import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_zoedepth.py_docs.md)

### `defining`

Occurrences: 4

Context: ...hConfig]`):             Model configuration class defining the model architecture.     """      def __init__...

[View in documentation](modeling_zoedepth.py_docs.md)

### `delta_c`

Occurrences: 12

Context: ...(batch_size, num_bins, height, width)             delta_c = func(inv_attractor(attractors_normed.unsqueeze(...

[View in documentation](modeling_zoedepth.py_docs.md)

### `different`

Occurrences: 2

Context: ..."""Feature fusion layer, merges feature maps from different stages.      Args:         config (`[ZoeDepthConf...

[View in documentation](modeling_zoedepth.py_docs.md)

### `div_term`

Occurrences: 2

Context: ... dtype=dtype, device=device).unsqueeze(0)         div_term = torch.exp(index * (-torch.log(torch.tensor(1000...

[View in documentation](modeling_zoedepth.py_docs.md)

### `domain_logits`

Occurrences: 12

Context: ...(or regression if config.num_labels==1) loss.     domain_logits (`torch.FloatTensor` of shape `(batch_size, num_d...

[View in documentation](modeling_zoedepth.py_docs.md)

### `domain_vote`

Occurrences: 2

Context: ...n_logits = self.mlp_classifier(embedding)         domain_vote = torch.softmax(domain_logits.sum(dim=0, keepdim=...

[View in documentation](modeling_zoedepth.py_docs.md)

### `embedding_dim`

Occurrences: 7

Context: ...al_encoding_1d(self, batch_size, sequence_length, embedding_dim, device="cpu", dtype=torch.float32):         """G...

[View in documentation](modeling_zoedepth.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...             readout = cls_token.unsqueeze(dim=1).expand_as(hidden_states)             # concatenate the read...

[View in documentation](modeling_zoedepth.py_docs.md)

### `feature_blocks`

Occurrences: 5

Context: ...def forward(self, outconv_activation, bottleneck, feature_blocks, relative_depth):         x = self.conv2(bottlene...

[View in documentation](modeling_zoedepth.py_docs.md)

### `feature_maps`

Occurrences: 1

Context: ...entions         )         hidden_states = outputs.feature_maps          _, _, height, width = pixel_values.shape...

[View in documentation](modeling_zoedepth.py_docs.md)

### `forward`

Occurrences: 24

Context: ...FN[config.hidden_act])                 )      def forward(self, hidden_states: list[torch.Tensor], patch_he...

[View in documentation](modeling_zoedepth.py_docs.md)

### `forward_with_filtered_kwargs`

Occurrences: 1

Context: ...utput_attentions          outputs = self.backbone.forward_with_filtered_kwargs(             pixel_values, output_hidden_states=o...

[View in documentation](modeling_zoedepth.py_docs.md)

### `from`

Occurrences: 25

Context: ...cense. """PyTorch ZoeDepth model."""  import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_zoedepth.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("Intel/zoedepth-nyu-kitti")         >>> model = Z...

[View in documentation](modeling_zoedepth.py_docs.md)

### `fused_hidden_state`

Occurrences: 6

Context: ...s[::-1]          fused_hidden_states = []         fused_hidden_state = None         for hidden_state, layer in zip(hid...

[View in documentation](modeling_zoedepth.py_docs.md)

### `fused_hidden_states`

Occurrences: 3

Context: ...     hidden_states = hidden_states[::-1]          fused_hidden_states = []         fused_hidden_state = None         fo...

[View in documentation](modeling_zoedepth.py_docs.md)

### `fusion_hidden_size`

Occurrences: 12

Context: ...self.convolution1 = nn.Conv2d(             config.fusion_hidden_size,             config.fusion_hidden_size,          ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `fusion_stage`

Occurrences: 2

Context: ...ng=1, bias=False))          # fusion         self.fusion_stage = ZoeDepthFeatureFusionStage(config)      def for...

[View in documentation](modeling_zoedepth.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...zoedepth import ZoeDepthConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_zoedepth.py_docs.md)

### `grounding_dino`

Occurrences: 1

Context: ... hidden_state   # Copied from transformers.models.grounding_dino.modeling_grounding_dino.GroundingDinoMultiheadAtt...

[View in documentation](modeling_zoedepth.py_docs.md)

### `head_in_index`

Occurrences: 3

Context: ...config):         super().__init__()          self.head_in_index = config.head_in_index          self.projection =...

[View in documentation](modeling_zoedepth.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...near(2 * hidden_size, hidden_size), ACT2FN[config.hidden_act])                 )      def forward(self, hidden...

[View in documentation](modeling_zoedepth.py_docs.md)

### `hidden_features`

Occurrences: 3

Context: ...res) -> None:         super().__init__()          hidden_features = in_features         self.linear1 = nn.Linear(in...

[View in documentation](modeling_zoedepth.py_docs.md)

### `hidden_size`

Occurrences: 28

Context: ...lf.readout_projects = nn.ModuleList()             hidden_size = config.backbone_hidden_size             for _ i...

[View in documentation](modeling_zoedepth.py_docs.md)

### `hidden_state`

Occurrences: 60

Context: ...eeze(-1)          out = []         for stage_idx, hidden_state in enumerate(hidden_states.split(batch_size, dim=...

[View in documentation](modeling_zoedepth.py_docs.md)

### `hidden_states`

Occurrences: 64

Context: ...in_logits: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor, ...]] = None  ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...(requests.get(url, stream=True).raw)          >>> image_processor = AutoImageProcessor.from_pretrained("Intel/zoede...

[View in documentation](modeling_zoedepth.py_docs.md)

### `in_channels`

Occurrences: 3

Context: ...e_hidden_size         self.projection = nn.Conv2d(in_channels=hidden_size, out_channels=channels, kernel_size=1...

[View in documentation](modeling_zoedepth.py_docs.md)

### `in_features`

Occurrences: 21

Context: ...f __init__(         self,         config,         in_features,         condition_dim,         n_classes=256,   ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...oedepth"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_zoedepth.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...ze = config.patch_transformer_hidden_size         intermediate_size = config.patch_transformer_intermediate_size     ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `inv_attractor`

Occurrences: 5

Context: ... bin_centers, bin_centers   @torch.jit.script def inv_attractor(dx, alpha: float = 300, gamma: int = 2):     """I...

[View in documentation](modeling_zoedepth.py_docs.md)

### `k_idx`

Occurrences: 4

Context: ...     self.act = act         self.register_buffer("k_idx", torch.arange(0, n_classes).view(1, -1, 1, 1), p...

[View in documentation](modeling_zoedepth.py_docs.md)

### `kernel_size`

Occurrences: 16

Context: ...d(in_channels=hidden_size, out_channels=channels, kernel_size=1)          # up/down sampling depending on facto...

[View in documentation](modeling_zoedepth.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...e)             .transpose(1, 2)         )         key_layer = (             self.key(keys).view(batch_size, -...

[View in documentation](modeling_zoedepth.py_docs.md)

### `last_in`

Occurrences: 4

Context: ...n_configurations             }         )          last_in = config.num_relative_features         # conditio...

[View in documentation](modeling_zoedepth.py_docs.md)

### `load_backbone`

Occurrences: 2

Context: ...ring, logging from ...utils.backbone_utils import load_backbone from .configuration_zoedepth import ZoeDepthConfi...

[View in documentation](modeling_zoedepth.py_docs.md)

### `log_binom`

Occurrences: 2

Context: ...)          return predicted_depth, features   def log_binom(n, k, eps=1e-7):     """log(nCk) using stirling a...

[View in documentation](modeling_zoedepth.py_docs.md)

### `log_binomial_transform`

Occurrences: 2

Context: ...     self.min_temp = config.min_temp         self.log_binomial_transform = LogBinomialSoftmax(n_classes, act=torch.softmax...

[View in documentation](modeling_zoedepth.py_docs.md)

### `main_feature`

Occurrences: 3

Context: ...lasses, act=torch.softmax)      def forward(self, main_feature, condition_feature):         """         Args:   ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...epthConfig     base_model_prefix = "zoedepth"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `math`

Occurrences: 2

Context: ...he License. """PyTorch ZoeDepth model."""  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_zoedepth.py_docs.md)

### `max_depth`

Occurrences: 31

Context: ..., config, n_bins=16, mlp_dim=256, min_depth=1e-3, max_depth=10):         """Bin center regressor network.    ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `max_temp`

Occurrences: 3

Context: ...        )          self.p_eps = 1e-4         self.max_temp = config.max_temp         self.min_temp = config....

[View in documentation](modeling_zoedepth.py_docs.md)

### `memory_efficient`

Occurrences: 8

Context: ...    min_depth=1e-3,         max_depth=10,         memory_efficient=False,     ):         """         Attractor layer...

[View in documentation](modeling_zoedepth.py_docs.md)

### `metric_depth`

Occurrences: 6

Context: ..._states)          out = [features] + out          metric_depth, domain_logits = self.metric_head(             ou...

[View in documentation](modeling_zoedepth.py_docs.md)

### `metric_head`

Occurrences: 2

Context: ...RelativeDepthEstimationHead(config)          self.metric_head = (             ZoeDepthMultipleMetricDepthEstima...

[View in documentation](modeling_zoedepth.py_docs.md)

### `min_depth`

Occurrences: 35

Context: ...ef __init__(self, config, n_bins=16, mlp_dim=256, min_depth=1e-3, max_depth=10):         """Bin center regres...

[View in documentation](modeling_zoedepth.py_docs.md)

### `min_temp`

Occurrences: 4

Context: ...     self.max_temp = config.max_temp         self.min_temp = config.min_temp         self.log_binomial_trans...

[View in documentation](modeling_zoedepth.py_docs.md)

### `mlp_classifier`

Occurrences: 2

Context: ...der(config)         # MLP classifier         self.mlp_classifier = ZoeDepthMLPClassifier(in_features=128, out_feat...

[View in documentation](modeling_zoedepth.py_docs.md)

### `mlp_dim`

Occurrences: 17

Context: ...odule):     def __init__(self, config, n_bins=16, mlp_dim=256, min_depth=1e-3, max_depth=10):         """Bi...

[View in documentation](modeling_zoedepth.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...one_config is not None and config.backbone_config.model_type == "swinv2":             self.reassemble_stage = ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `modeling_dpt`

Occurrences: 6

Context: ...ing=1)      # Copied from transformers.models.dpt.modeling_dpt.DPTReassembleLayer.forward with DPT->ZoeDepth    ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `modeling_grounding_dino`

Occurrences: 1

Context: ... # Copied from transformers.models.grounding_dino.modeling_grounding_dino.GroundingDinoMultiheadAttention with GroundingDin...

[View in documentation](modeling_zoedepth.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...ort nn  from ...activations import ACT2FN from ...modeling_outputs import DepthEstimatorOutput from ...modeling_util...

[View in documentation](modeling_zoedepth.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...eling_outputs import DepthEstimatorOutput from ...modeling_utils import PreTrainedModel from ...utils import Model...

[View in documentation](modeling_zoedepth.py_docs.md)

### `n_attractors`

Occurrences: 19

Context: ...    self,         config,         n_bins,         n_attractors=16,         min_depth=1e-3,         max_depth=10,...

[View in documentation](modeling_zoedepth.py_docs.md)

### `n_bins`

Occurrences: 20

Context: ...ressor(nn.Module):     def __init__(self, config, n_bins=16, mlp_dim=256, min_depth=1e-3, max_depth=10):  ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `n_classes`

Occurrences: 9

Context: ...inomialSoftmax(nn.Module):     def __init__(self, n_classes=256, act=torch.softmax):         """Compute log b...

[View in documentation](modeling_zoedepth.py_docs.md)

### `neck_hidden_size`

Occurrences: 2

Context: ...       self.layers = nn.ModuleList()          for neck_hidden_size, factor in zip(config.neck_hidden_sizes, config.r...

[View in documentation](modeling_zoedepth.py_docs.md)

### `neck_hidden_sizes`

Occurrences: 6

Context: ...mension of the hidden states according to `config.neck_hidden_sizes`.     3. Resizing the spatial dimensions (height,...

[View in documentation](modeling_zoedepth.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_zoedepth.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...age, return_tensors="pt")          >>> with torch.no_grad():         ...     outputs = model(**inputs)     ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ...# Ignore copy     def __init__(self, hidden_size, num_attention_heads, dropout):         super().__init__()         if ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `num_attractors`

Occurrences: 4

Context: ...tractors, 2, height, width)         # batch_size, num_attractors, 2, height, width         # note: original repo h...

[View in documentation](modeling_zoedepth.py_docs.md)

### `num_bins`

Occurrences: 4

Context: ....sum}[self.kind]             # shape (batch_size, num_bins, height, width)             delta_c = func(inv_at...

[View in documentation](modeling_zoedepth.py_docs.md)

### `num_channels`

Occurrences: 17

Context: ... reshape hidden_states to (batch_size*num_stages, num_channels, height, width)         total_batch_size, sequenc...

[View in documentation](modeling_zoedepth.py_docs.md)

### `num_domains`

Occurrences: 1

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, num_domains)`):         Logits for each domain (e.g. NYU and ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...:         Classification (or regression if config.num_labels==1) loss.     domain_logits (`torch.FloatTensor` ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `num_patch_transformer_layers`

Occurrences: 1

Context: ...sformerEncoderLayer(config) for _ in range(config.num_patch_transformer_layers)]         )          self.embedding_convPxP = nn....

[View in documentation](modeling_zoedepth.py_docs.md)

### `num_relative_features`

Occurrences: 4

Context: ...     self.conv2 = nn.Conv2d(features // 2, config.num_relative_features, kernel_size=3, stride=1, padding=1)         self...

[View in documentation](modeling_zoedepth.py_docs.md)

### `num_stages`

Occurrences: 4

Context: ...along batch dimension         # shape (batch_size*num_stages, sequence_length + 1, hidden_size)         hidden...

[View in documentation](modeling_zoedepth.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...ation         >>> import torch         >>> import numpy as np         >>> from PIL import Image         >...

[View in documentation](modeling_zoedepth.py_docs.md)

### `one_minus_probabilities`

Occurrences: 2

Context: ...batch_size, num_channels, height, width)          one_minus_probabilities = torch.clamp(1 - probabilities, eps, 1)         ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...f.projection = nn.Conv2d(in_channels=hidden_size, out_channels=channels, kernel_size=1)          # up/down sampl...

[View in documentation](modeling_zoedepth.py_docs.md)

### `out_features`

Occurrences: 10

Context: ...r(nn.Module):     def __init__(self, in_features, out_features, mlp_dim=128):         """Projector MLP.         ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ar(hidden_size, self.all_head_size)          self.out_proj = nn.Linear(hidden_size, hidden_size)          se...

[View in documentation](modeling_zoedepth.py_docs.md)

### `outconv_activation`

Occurrences: 5

Context: ...ns             }         )      def forward(self, outconv_activation, bottleneck, feature_blocks, relative_depth):    ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `output_attentions`

Occurrences: 9

Context: ...mask: Optional[torch.FloatTensor] = None,         output_attentions: Optional[bool] = False,     ) -> tuple[torch.Ten...

[View in documentation](modeling_zoedepth.py_docs.md)

### `output_hidden_states`

Occurrences: 7

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_zoedepth.py_docs.md)

### `p_eps`

Occurrences: 3

Context: ...           nn.Softplus(),         )          self.p_eps = 1e-4         self.max_temp = config.max_temp   ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `patch_height`

Occurrences: 7

Context: ... forward(self, hidden_states: list[torch.Tensor], patch_height, patch_width) -> list[torch.Tensor]:         """ ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `patch_size`

Occurrences: 8

Context: ..."hidden_size") and hasattr(self.backbone.config, "patch_size"):             config.backbone_hidden_size = self...

[View in documentation](modeling_zoedepth.py_docs.md)

### `patch_transformer`

Occurrences: 2

Context: ...sformer classifier on the bottleneck         self.patch_transformer = ZoeDepthPatchTransformerEncoder(config)        ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `patch_transformer_hidden_size`

Occurrences: 2

Context: ... super().__init__()          hidden_size = config.patch_transformer_hidden_size         intermediate_size = config.patch_transfor...

[View in documentation](modeling_zoedepth.py_docs.md)

### `patch_transformer_intermediate_size`

Occurrences: 1

Context: ...er_hidden_size         intermediate_size = config.patch_transformer_intermediate_size         num_attention_heads = config.patch_transf...

[View in documentation](modeling_zoedepth.py_docs.md)

### `patch_transformer_num_attention_heads`

Occurrences: 1

Context: ...mediate_size         num_attention_heads = config.patch_transformer_num_attention_heads          self.self_attn = ZoeDepthMultiheadAttent...

[View in documentation](modeling_zoedepth.py_docs.md)

### `patch_width`

Occurrences: 7

Context: ... hidden_states: list[torch.Tensor], patch_height, patch_width) -> list[torch.Tensor]:         """         Args:...

[View in documentation](modeling_zoedepth.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ..._model_prefix = "zoedepth"     main_input_name = "pixel_values"     input_modalities = "image"     supports_grad...

[View in documentation](modeling_zoedepth.py_docs.md)

### `pos_encoding`

Occurrences: 7

Context: ...0000.0, device=device)) / embedding_dim))         pos_encoding = position * div_term         pos_encoding = torc...

[View in documentation](modeling_zoedepth.py_docs.md)

### `positional_encoding_1d`

Occurrences: 2

Context: ...el_size=1, stride=1, padding=0         )      def positional_encoding_1d(self, batch_size, sequence_length, embedding_dim,...

[View in documentation](modeling_zoedepth.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_zoedepth.py_docs.md)

### `post_process_depth_estimation`

Occurrences: 1

Context: ...      >>> post_processed_output = image_processor.post_process_depth_estimation(         ...     outputs,         ...     source_...

[View in documentation](modeling_zoedepth.py_docs.md)

### `post_processed_output`

Occurrences: 2

Context: ...   >>> # interpolate to original size         >>> post_processed_output = image_processor.post_process_depth_estimation( ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `predicted_depth`

Occurrences: 8

Context: ...     loss: Optional[torch.FloatTensor] = None     predicted_depth: Optional[torch.FloatTensor] = None     domain_lo...

[View in documentation](modeling_zoedepth.py_docs.md)

### `prev_bin`

Occurrences: 14

Context: ...= nn.ReLU(inplace=True)      def forward(self, x, prev_bin, prev_bin_embedding=None, interpolate=True):     ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `prev_bin_embedding`

Occurrences: 18

Context: ...inplace=True)      def forward(self, x, prev_bin, prev_bin_embedding=None, interpolate=True):         """         The ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `prev_num_bins`

Occurrences: 1

Context: ...   prev_bin (`torch.Tensor` of shape (batch_size, prev_num_bins, height, width)`):                 Previous bin c...

[View in documentation](modeling_zoedepth.py_docs.md)

### `prev_number_of_bins`

Occurrences: 1

Context: ...  prev_bin (`torch.Tensor` of shape `(batch_size, prev_number_of_bins, height, width)`):                 Previous bin c...

[View in documentation](modeling_zoedepth.py_docs.md)

### `probabilities_and_temperature`

Occurrences: 3

Context: ...put log binomial distribution         """         probabilities_and_temperature = self.mlp(torch.concat((main_feature, condition_...

[View in documentation](modeling_zoedepth.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...batch_size, seq_length, _ = queries.shape         query_layer = (             self.query(queries)             ....

[View in documentation](modeling_zoedepth.py_docs.md)

### `readout_projects`

Occurrences: 3

Context: ...onfig.readout_type == "project":             self.readout_projects = nn.ModuleList()             hidden_size = confi...

[View in documentation](modeling_zoedepth.py_docs.md)

### `readout_type`

Occurrences: 7

Context: ...readout ([CLS]) token according to        `config.readout_type`.     2. Project the channel dimension of the hid...

[View in documentation](modeling_zoedepth.py_docs.md)

### `reassemble_factors`

Occurrences: 1

Context: ...e, factor in zip(config.neck_hidden_sizes, config.reassemble_factors):             self.layers.append(ZoeDepthReassemb...

[View in documentation](modeling_zoedepth.py_docs.md)

### `reassemble_stage`

Occurrences: 4

Context: ...e_config.model_type == "swinv2":             self.reassemble_stage = None         else:             self.reassemble_...

[View in documentation](modeling_zoedepth.py_docs.md)

### `reassembles`

Occurrences: 1

Context: ...eassembleStage(nn.Module):     """     This class reassembles the hidden states of the backbone into image-like...

[View in documentation](modeling_zoedepth.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...k = n_classes         self.act = act         self.register_buffer("k_idx", torch.arange(0, n_classes).view(1, -1, 1...

[View in documentation](modeling_zoedepth.py_docs.md)

### `relative_conditioning`

Occurrences: 4

Context: ...t interpolate relative depth to last size         relative_conditioning = relative_depth.unsqueeze(1)         relative_co...

[View in documentation](modeling_zoedepth.py_docs.md)

### `relative_depth`

Occurrences: 6

Context: ..., outconv_activation, bottleneck, feature_blocks, relative_depth):         x = self.conv2(bottleneck)          # P...

[View in documentation](modeling_zoedepth.py_docs.md)

### `relative_head`

Occurrences: 2

Context: ...    self.neck = ZoeDepthNeck(config)         self.relative_head = ZoeDepthRelativeDepthEstimationHead(config)    ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_zoedepth.py_docs.md)

### `return_dict`

Occurrences: 5

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple[torc...

[View in documentation](modeling_zoedepth.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...       >>> inputs = image_processor(images=image, return_tensors="pt")          >>> with torch.no_grad():         ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `scale_factor`

Occurrences: 2

Context: ...functional.interpolate(             hidden_state, scale_factor=2, mode="bilinear", align_corners=self.align_corn...

[View in documentation](modeling_zoedepth.py_docs.md)

### `seed_bin_centers`

Occurrences: 6

Context: ...in_regressors[bin_configurations_name]         _, seed_bin_centers = seed_bin_regressor(x)         if self.bin_cente...

[View in documentation](modeling_zoedepth.py_docs.md)

### `seed_bin_regressor`

Occurrences: 5

Context: ...         # Create a map (ModuleDict) of 'name' -> seed_bin_regressor         self.seed_bin_regressors = nn.ModuleDict(...

[View in documentation](modeling_zoedepth.py_docs.md)

### `seed_bin_regressors`

Occurrences: 2

Context: ...ict) of 'name' -> seed_bin_regressor         self.seed_bin_regressors = nn.ModuleDict(             {                 co...

[View in documentation](modeling_zoedepth.py_docs.md)

### `seed_projector`

Occurrences: 4

Context: ...figurations             }         )          self.seed_projector = ZoeDepthProjector(             in_features=bott...

[View in documentation](modeling_zoedepth.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...tch_transformer_num_attention_heads          self.self_attn = ZoeDepthMultiheadAttention(hidden_size, num_att...

[View in documentation](modeling_zoedepth.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...    ) -> tuple[torch.Tensor]:         batch_size, seq_length, _ = queries.shape         query_layer = (       ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `sequence_length`

Occurrences: 11

Context: ...[torch.FloatTensor]`, each of shape `(batch_size, sequence_length + 1, hidden_size)`):                 List of hidd...

[View in documentation](modeling_zoedepth.py_docs.md)

### `source_sizes`

Occurrences: 1

Context: ...imation(         ...     outputs,         ...     source_sizes=[(image.height, image.width)],         ... )     ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `src_mask`

Occurrences: 2

Context: ...  def forward(         self,         src,         src_mask: Optional[torch.Tensor] = None,     ):         qu...

[View in documentation](modeling_zoedepth.py_docs.md)

### `stage_idx`

Occurrences: 3

Context: ...token.unsqueeze(-1)          out = []         for stage_idx, hidden_state in enumerate(hidden_states.split(ba...

[View in documentation](modeling_zoedepth.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True   @auto_docstring(     custom_intro="""   ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `torch`

Occurrences: 99

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ...activations import ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `total_batch_size`

Occurrences: 2

Context: ...*num_stages, num_channels, height, width)         total_batch_size, sequence_length, num_channels = hidden_states.sh...

[View in documentation](modeling_zoedepth.py_docs.md)

### `transformer_encoder`

Occurrences: 2

Context: ...annels = config.bottleneck_features          self.transformer_encoder = nn.ModuleList(             [ZoeDepthTransformer...

[View in documentation](modeling_zoedepth.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...de=int(1 / factor), padding=1)      # Copied from transformers.models.dpt.modeling_dpt.DPTReassembleLayer.forwar...

[View in documentation](modeling_zoedepth.py_docs.md)

### `transformers.models.dpt.modeling_dpt.DPTFeatureFusionLayer`

Occurrences: 1

Context: ...   return hidden_state + residual   # Copied from transformers.models.dpt.modeling_dpt.DPTFeatureFusionLayer with DPT->ZoeDepth class ZoeDepthFeatureFusionLay...

[View in documentation](modeling_zoedepth.py_docs.md)

### `transformers.models.dpt.modeling_dpt.DPTFeatureFusionStage`

Occurrences: 1

Context: ...tate)         return hidden_state   # Copied from transformers.models.dpt.modeling_dpt.DPTFeatureFusionStage with DPT->ZoeDepth class ZoeDepthFeatureFusionSta...

[View in documentation](modeling_zoedepth.py_docs.md)

### `transformers.models.dpt.modeling_dpt.DPTNeck.__init__`

Occurrences: 1

Context: ...g (dict): config dict.     """      # Copied from transformers.models.dpt.modeling_dpt.DPTNeck.__init__ with DPT->ZoeDepth     def __init__(self, config:...

[View in documentation](modeling_zoedepth.py_docs.md)

### `transformers.models.dpt.modeling_dpt.DPTPreActResidualLayer`

Occurrences: 1

Context: ...       return fused_hidden_states   # Copied from transformers.models.dpt.modeling_dpt.DPTPreActResidualLayer with DPT->ZoeDepth class ZoeDepthPreActResidualLa...

[View in documentation](modeling_zoedepth.py_docs.md)

### `transformers.models.dpt.modeling_dpt.DPTPreTrainedModel`

Occurrences: 1

Context: ...True)          return out, None   # Modified from transformers.models.dpt.modeling_dpt.DPTPreTrainedModel with DPT->ZoeDepth,dpt->zoedepth # avoiding sdpa ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `transformers.models.dpt.modeling_dpt.DPTReassembleLayer.forward`

Occurrences: 1

Context: ...de=int(1 / factor), padding=1)      # Copied from transformers.models.dpt.modeling_dpt.DPTReassembleLayer.forward with DPT->ZoeDepth     def forward(self, hidden_s...

[View in documentation](modeling_zoedepth.py_docs.md)

### `transformers.models.grounding_dino.modeling_grounding_dino.GroundingDinoMultiheadAttention`

Occurrences: 1

Context: ...ate)          return hidden_state   # Copied from transformers.models.grounding_dino.modeling_grounding_dino.GroundingDinoMultiheadAttention with GroundingDino->ZoeDepth class ZoeDepthMultih...

[View in documentation](modeling_zoedepth.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_zoedepth.py_docs.md)

### `use_batch_norm`

Occurrences: 5

Context: ...config):         super().__init__()          self.use_batch_norm = config.use_batch_norm_in_fusion_residual       ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `use_batch_norm_in_fusion_residual`

Occurrences: 1

Context: ....__init__()          self.use_batch_norm = config.use_batch_norm_in_fusion_residual         use_bias_in_fusion_residual = (          ...

[View in documentation](modeling_zoedepth.py_docs.md)

### `use_bias_in_fusion_residual`

Occurrences: 5

Context: ... config.use_batch_norm_in_fusion_residual         use_bias_in_fusion_residual = (             config.use_bias_in_fusion_residua...

[View in documentation](modeling_zoedepth.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict         output_hidden_states = (             outp...

[View in documentation](modeling_zoedepth.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...tion_head_size).transpose(1, 2)         )         value_layer = (             self.value(values).view(batch_siz...

[View in documentation](modeling_zoedepth.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ... dim=1)         else:             delta_c = torch.zeros_like(bin_centers, device=bin_centers.device)          ...

[View in documentation](modeling_zoedepth.py_docs.md)

