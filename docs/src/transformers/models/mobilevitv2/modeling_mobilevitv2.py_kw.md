# Keywords: modeling_mobilevitv2.py

**File**: `src/transformers/models/mobilevitv2/modeling_mobilevitv2.py`
**Keywords extracted**: 178

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...import Image         >>> from transformers import AutoImageProcessor, MobileViTV2ForSemanticSegmentation          >>> ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `BaseModelOutputWithNoAttention`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithNoAttention,     BaseModelOutputWithPoolingAndNoAttention,   ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `BaseModelOutputWithPoolingAndNoAttention`

Occurrences: 3

Context: ... import (     BaseModelOutputWithNoAttention,     BaseModelOutputWithPoolingAndNoAttention,     ImageClassifierOutputWithNoAttention,     Se...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initialization as init from ...a...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `DeepLab`

Occurrences: 2

Context: ... False          # segmentation architectures like DeepLab and PSPNet modify the strides         # of the cl...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `GroupNorm`

Occurrences: 4

Context: ...r().__init__()         self.layernorm_before = nn.GroupNorm(num_groups=1, num_channels=embed_dim, eps=config....

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... coding=utf-8 # Copyright 2023 Apple Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `Image`

Occurrences: 2

Context: ...     >>> import torch         >>> from PIL import Image         >>> from transformers import AutoImagePro...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `ImageClassifierOutputWithNoAttention`

Occurrences: 3

Context: ...    BaseModelOutputWithPoolingAndNoAttention,     ImageClassifierOutputWithNoAttention,     SemanticSegmenterOutput, ) from ...modeling_...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...ayer on top of the pooled features), e.g. for     ImageNet.     """ ) class MobileViTV2ForImageClassificatio...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...NoAttention]:         r"""         labels (`torch.LongTensor` of shape `(batch_size,)`, *optional*):          ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `MobileViTV2ASPP`

Occurrences: 2

Context: ...gn_corners=False)         return features   class MobileViTV2ASPP(nn.Module):     """     ASPP module defined in De...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `MobileViTV2ASPPPooling`

Occurrences: 2

Context: ...eViTASPPPooling with MobileViT->MobileViTV2 class MobileViTV2ASPPPooling(nn.Module):     def __init__(self, config: Mobile...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `MobileViTV2Config`

Occurrences: 17

Context: ...g, logging from .configuration_mobilevitv2 import MobileViTV2Config   logger = logging.get_logger(__name__)   # Copie...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `MobileViTV2ConvLayer`

Occurrences: 17

Context: ...ileViTConvLayer with MobileViT->MobileViTV2 class MobileViTV2ConvLayer(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `MobileViTV2DeepLabV3`

Occurrences: 2

Context: ...ileViTDeepLabV3 with MobileViT->MobileViTV2 class MobileViTV2DeepLabV3(nn.Module):     """     DeepLabv3 architecture: h...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `MobileViTV2Encoder`

Occurrences: 2

Context: ...jection(features)         return features   class MobileViTV2Encoder(nn.Module):     def __init__(self, config: Mobile...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `MobileViTV2FFN`

Occurrences: 2

Context: ...t = self.out_proj(out)         return out   class MobileViTV2FFN(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `MobileViTV2ForImageClassification`

Occurrences: 2

Context: ...features), e.g. for     ImageNet.     """ ) class MobileViTV2ForImageClassification(MobileViTV2PreTrainedModel):     def __init__(sel...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `MobileViTV2ForSemanticSegmentation`

Occurrences: 4

Context: ...head on top, e.g. for Pascal VOC.     """ ) class MobileViTV2ForSemanticSegmentation(MobileViTV2PreTrainedModel):     def __init__(sel...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `MobileViTV2InvertedResidual`

Occurrences: 3

Context: ...nvertedResidual with MobileViT->MobileViTV2 class MobileViTV2InvertedResidual(nn.Module):     """     Inverted residual block (...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `MobileViTV2Layer`

Occurrences: 5

Context: ...dden_states)         return hidden_states   class MobileViTV2Layer(GradientCheckpointingLayer):     """     MobileVi...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `MobileViTV2LinearSelfAttention`

Occurrences: 2

Context: ..._module(features)         return features   class MobileViTV2LinearSelfAttention(nn.Module):     """     This layer applies a self...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `MobileViTV2MobileNetLayer`

Occurrences: 3

Context: ...TMobileNetLayer with MobileViT->MobileViTV2 class MobileViTV2MobileNetLayer(nn.Module):     def __init__(         self, confi...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `MobileViTV2Model`

Occurrences: 4

Context: ...init.ones_(module.weight)   @auto_docstring class MobileViTV2Model(MobileViTV2PreTrainedModel):     def __init__(sel...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `MobileViTV2PreTrainedModel`

Occurrences: 5

Context: ...states=all_hidden_states)   @auto_docstring class MobileViTV2PreTrainedModel(PreTrainedModel):     config: MobileViTV2Config  ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `MobileViTV2Transformer`

Occurrences: 2

Context: ...hidden_states         return layer_output   class MobileViTV2Transformer(nn.Module):     def __init__(self, config: Mobile...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `MobileViTV2TransformerLayer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class MobileViTV2TransformerLayer(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `ModuleList`

Occurrences: 4

Context: ...      super().__init__()          self.layer = nn.ModuleList()         for i in range(num_stages):            ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `Optional`

Occurrences: 13

Context: ...PyTorch MobileViTV2 model."""  from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...cSegmenterOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...//github.com/apple/ml-cvnets/blob/main/LICENSE """PyTorch MobileViTV2 model."""  from typing import Optiona...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `SemanticSegmenterOutput`

Occurrences: 3

Context: ...on,     ImageClassifierOutputWithNoAttention,     SemanticSegmenterOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...  if in_channels % groups != 0:             raise ValueError(f"Input channels ({in_channels}) are not divisibl...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `__init__`

Occurrences: 30

Context: ...V2 class MobileViTV2ConvLayer(nn.Module):     def __init__(         self,         config: MobileViTV2Config,...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ..."MobileViTV2Layer"]      @torch.no_grad()     def _init_weights(self, module: nn.Module) -> None:         """Init...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `align_corners`

Occurrences: 2

Context: ...ate(features, size=spatial_size, mode="bilinear", align_corners=False)         return features   class MobileViTV...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...n[tuple, BaseModelOutputWithNoAttention]:         all_hidden_states = () if output_hidden_states else None          f...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `aspp_dropout_prob`

Occurrences: 1

Context: ...    )          self.dropout = nn.Dropout(p=config.aspp_dropout_prob)      def forward(self, features: torch.Tensor) -...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `aspp_out_channels`

Occurrences: 2

Context: ...ncoder_out_channels         out_channels = config.aspp_out_channels          if len(config.atrous_rates) != 3:       ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `atrous_rates`

Occurrences: 3

Context: ...= config.aspp_out_channels          if len(config.atrous_rates) != 3:             raise ValueError("Expected 3 v...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `attention_output`

Occurrences: 2

Context: ...ut = self.layernorm_before(hidden_states)         attention_output = self.attention(layernorm_1_out)         hidden_...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `attn_dropout`

Occurrences: 3

Context: ...    use_activation=False,         )          self.attn_dropout = nn.Dropout(p=config.attn_dropout)         self....

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `attn_unit_dim`

Occurrences: 8

Context: ...channels: int,         out_channels: int,         attn_unit_dim: int,         n_attn_blocks: int = 2,         dil...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from .configuration_mobilevitv2 import M...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `base_attn_unit_dims`

Occurrences: 3

Context: ...,             attn_unit_dim=make_divisible(config.base_attn_unit_dims[0] * config.width_multiplier, divisor=8),        ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...eTrainedModel):     config: MobileViTV2Config     base_model_prefix = "mobilevitv2"     main_input_name = "pixel_valu...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `batch_size`

Occurrences: 24

Context: ..._channels` from an expected input of size :math:`(batch_size, input_channels, height, width)`     """      def...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `block_idx`

Occurrences: 2

Context: ...         self.layer = nn.ModuleList()         for block_idx in range(n_layers):             transformer_layer...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `classifier_dropout_prob`

Occurrences: 1

Context: ...nfig)          self.dropout = nn.Dropout2d(config.classifier_dropout_prob)          self.classifier = MobileViTV2ConvLayer(...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `clip`

Occurrences: 3

Context: ..._value += divisor     return int(new_value)   def clip(value: float, min_val: float = float("-inf"), max...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `cnn_out_dim`

Occurrences: 3

Context: ...   self.patch_height = config.patch_size          cnn_out_dim = attn_unit_dim          if stride == 2:         ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `context_scores`

Occurrences: 4

Context: ...apply softmax along num_patches dimension         context_scores = torch.nn.functional.softmax(query, dim=-1)     ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `context_vector`

Occurrences: 4

Context: ...ed_dim, num_pixels_in_patch, num_patches]         context_vector = key * context_scores         # [batch_size, emb...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `conv_kernel_size`

Occurrences: 1

Context: ...nnels=in_channels,             kernel_size=config.conv_kernel_size,             groups=in_channels,         )       ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `conv_kxk`

Occurrences: 2

Context: ...one          # Local representations         self.conv_kxk = MobileViTV2ConvLayer(             config,      ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `conv_projection`

Occurrences: 2

Context: ...ig.layer_norm_eps)          # Fusion         self.conv_projection = MobileViTV2ConvLayer(             config,      ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `conv_stem`

Occurrences: 2

Context: ..., divisor=8, min_value=16         )          self.conv_stem = MobileViTV2ConvLayer(             config,      ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...s.hidden_states,         )   @auto_docstring(     custom_intro="""     MobileViTV2 model with an image classific...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `d_model`

Occurrences: 4

Context: ..._(self, config: MobileViTV2Config, n_layers: int, d_model: int) -> None:         super().__init__()        ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `downsampling_layer`

Occurrences: 4

Context: ...nit_dim          if stride == 2:             self.downsampling_layer = MobileViTV2InvertedResidual(                 co...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `embed_dim`

Occurrences: 29

Context: ...:              Model configuration object         embed_dim (`int`):             `input_channels` from an exp...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...rror("You have to specify pixel_values")          embedding_output = self.conv_stem(pixel_values)          encoder_o...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `encoder_hidden_states`

Occurrences: 2

Context: ...      return_dict=return_dict,         )          encoder_hidden_states = outputs.hidden_states if return_dict else outpu...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `encoder_out_channels`

Occurrences: 2

Context: ...fig) -> None:         super().__init__()          encoder_out_channels = make_divisible(512 * config.width_multiplier, d...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...ng_output = self.conv_stem(pixel_values)          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ... torch.nn.functional.relu(value) * context_vector.expand_as(value)         out = self.out_proj(out)         r...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `expand_output`

Occurrences: 6

Context: ...    def __init__(self, config: MobileViTV2Config, expand_output: bool = True):         r"""         expand_output...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `expand_ratio`

Occurrences: 1

Context: ...s = make_divisible(int(round(in_channels * config.expand_ratio)), 8)          if stride not in [1, 2]:          ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `expanded_channels`

Occurrences: 6

Context: ...    ) -> None:         super().__init__()         expanded_channels = make_divisible(int(round(in_channels * config.e...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `feature_map`

Occurrences: 5

Context: ...ivation=False,         )      def unfolding(self, feature_map: torch.Tensor) -> tuple[torch.Tensor, tuple[int, ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `ffn_dims`

Occurrences: 4

Context: ...  ffn_multiplier = config.ffn_multiplier          ffn_dims = [ffn_multiplier * d_model] * n_layers          ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `ffn_dropout`

Occurrences: 4

Context: ...ed_dim: int,         ffn_latent_dim: int,         ffn_dropout: float = 0.0,     ) -> None:         super().__in...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `ffn_latent_dim`

Occurrences: 6

Context: ...obileViTV2Config,         embed_dim: int,         ffn_latent_dim: int,         ffn_dropout: float = 0.0,     ) -> ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `ffn_multiplier`

Occurrences: 3

Context: ...int) -> None:         super().__init__()          ffn_multiplier = config.ffn_multiplier          ffn_dims = [ffn_...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `folding`

Occurrences: 2

Context: ... return patches, (img_height, img_width)      def folding(self, patches: torch.Tensor, output_size: tuple[i...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `forward`

Occurrences: 15

Context: ...else:             self.activation = None      def forward(self, features: torch.Tensor) -> torch.Tensor:   ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("apple/mobilevitv2-1.0-imagenet1k-256")         >...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...vitv2 import MobileViTV2Config   logger = logging.get_logger(__name__)   # Copied from transformers.models.mob...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `global_pool`

Occurrences: 2

Context: ...-> None:         super().__init__()          self.global_pool = nn.AdaptiveAvgPool2d(output_size=1)          se...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...        self.layer = nn.ModuleList()         self.gradient_checkpointing = False          # segmentation architectures lik...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...se_activation]             elif isinstance(config.hidden_act, str):                 self.activation = ACT2FN[c...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `hidden_states`

Occurrences: 39

Context: ...self.embed_dim = embed_dim      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         # (batch_...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...        )             loss_fct = CrossEntropyLoss(ignore_index=self.config.semantic_loss_ignore_index)          ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...(requests.get(url, stream=True).raw)          >>> image_processor = AutoImageProcessor.from_pretrained("apple/mobil...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `img_height`

Occurrences: 2

Context: ...uple[int, int]]:         batch_size, in_channels, img_height, img_width = feature_map.shape         patches = ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `img_width`

Occurrences: 2

Context: ...t]]:         batch_size, in_channels, img_height, img_width = feature_map.shape         patches = nn.function...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `in_channels`

Occurrences: 51

Context: ... self,         config: MobileViTV2Config,         in_channels: int,         out_channels: int,         kernel_s...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `in_dim`

Occurrences: 2

Context: ...e[int, int]) -> torch.Tensor:         batch_size, in_dim, patch_size, n_patches = patches.shape         pa...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `in_features`

Occurrences: 1

Context: ...        self.classifier = (             nn.Linear(in_features=out_channels, out_features=config.num_labels)    ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `in_projection`

Occurrences: 2

Context: ...")          self.convs = nn.ModuleList()          in_projection = MobileViTV2ConvLayer(             config,      ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...torch.nn import CrossEntropyLoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `input_channels`

Occurrences: 2

Context: ...on object         embed_dim (`int`):             `input_channels` from an expected input of size :math:`(batch_siz...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `input_dim`

Occurrences: 2

Context: ...        # [batch_size, patch_height, patch_width, input_dim] --> [batch_size, input_dim, patch_height, patch_...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...levitv2"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `kernel_size`

Occurrences: 22

Context: ...channels: int,         out_channels: int,         kernel_size: int,         stride: int = 1,         groups: in...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `last_hidden_state`

Occurrences: 8

Context: ...e)          return BaseModelOutputWithNoAttention(last_hidden_state=hidden_states, hidden_states=all_hidden_states)  ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `layer_module`

Occurrences: 6

Context: ...tures: torch.Tensor) -> torch.Tensor:         for layer_module in self.layer:             features = layer_modul...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...(num_groups=1, num_channels=embed_dim, eps=config.layer_norm_eps)         self.attention = MobileViTV2LinearSelfAt...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `layer_output`

Occurrences: 6

Context: ...tates = attention_output + hidden_states          layer_output = self.layernorm_after(hidden_states)         lay...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...elf.dropout1 = nn.Dropout(p=dropout)         self.layernorm_after = nn.GroupNorm(num_groups=1, num_channels=embed_d...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ... -> None:         super().__init__()         self.layernorm_before = nn.GroupNorm(num_groups=1, num_channels=embed_d...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...r", align_corners=False             )             loss_fct = CrossEntropyLoss(ignore_index=self.config.seman...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...2Config     base_model_prefix = "mobilevitv2"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `make_divisible`

Occurrences: 15

Context: ... transformers.models.mobilevit.modeling_mobilevit.make_divisible def make_divisible(value: int, divisor: int = 8, ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `max_val`

Occurrences: 4

Context: ...lip(value: float, min_val: float = float("-inf"), max_val: float = float("inf")) -> float:     return max(m...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `min_val`

Occurrences: 4

Context: ...   return int(new_value)   def clip(value: float, min_val: float = float("-inf"), max_val: float = float("i...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `min_value`

Occurrences: 6

Context: ... def make_divisible(value: int, divisor: int = 8, min_value: Optional[int] = None) -> int:     """     Ensure...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `modeling_mobilevit`

Occurrences: 6

Context: ...__)   # Copied from transformers.models.mobilevit.modeling_mobilevit.make_divisible def make_divisible(value: int, div...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithNoAttention,     ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...Attention,     SemanticSegmenterOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `n_attn_blocks`

Occurrences: 8

Context: ...hannels: int,         attn_unit_dim: int,         n_attn_blocks: int = 2,         dilation: int = 1,         stri...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `n_layers`

Occurrences: 4

Context: ...    def __init__(self, config: MobileViTV2Config, n_layers: int, d_model: int) -> None:         super().__in...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `n_patches`

Occurrences: 2

Context: ...h.Tensor:         batch_size, in_dim, patch_size, n_patches = patches.shape         patches = patches.reshape...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `new_value`

Occurrences: 4

Context: ...in_value is None:         min_value = divisor     new_value = max(min_value, int(value + divisor / 2) // divi...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ..._split_modules = ["MobileViTV2Layer"]      @torch.no_grad()     def _init_weights(self, module: nn.Module) ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...elf.layernorm_before = nn.GroupNorm(num_groups=1, num_channels=embed_dim, eps=config.layer_norm_eps)         sel...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `num_features`

Occurrences: 1

Context: ...f.normalization = nn.BatchNorm2d(                 num_features=out_channels,                 eps=1e-5,          ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `num_groups`

Occurrences: 3

Context: ...__()         self.layernorm_before = nn.GroupNorm(num_groups=1, num_channels=embed_dim, eps=config.layer_norm_...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `num_labels`

Occurrences: 14

Context: ...e:         super().__init__(config)          self.num_labels = config.num_labels         self.mobilevitv2 = Mo...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `num_patches`

Occurrences: 11

Context: ...   # (batch_size, embed_dim, num_pixels_in_patch, num_patches) --> (batch_size, 1+2*embed_dim, num_pixels_in_pa...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `num_pixels_in_patch`

Occurrences: 12

Context: ...> torch.Tensor:         # (batch_size, embed_dim, num_pixels_in_patch, num_patches) --> (batch_size, 1+2*embed_dim, num...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `num_stages`

Occurrences: 4

Context: ...hannels: int, out_channels: int, stride: int = 1, num_stages: int = 1     ) -> None:         super().__init__(...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `out_channels`

Occurrences: 48

Context: ...ileViTV2Config,         in_channels: int,         out_channels: int,         kernel_size: int,         stride: i...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...(             nn.Linear(in_features=out_channels, out_features=config.num_labels)             if config.num_labe...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ... = nn.Dropout(p=config.attn_dropout)         self.out_proj = MobileViTV2ConvLayer(             config=config...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `output_hidden_states`

Occurrences: 21

Context: ...elf,         hidden_states: torch.Tensor,         output_hidden_states: bool = False,         return_dict: bool = True, ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `output_size`

Occurrences: 6

Context: ...th)      def folding(self, patches: torch.Tensor, output_size: tuple[int, int]) -> torch.Tensor:         batch_...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `output_stride`

Occurrences: 2

Context: ...ayer_4 = dilate_layer_5 = False         if config.output_stride == 8:             dilate_layer_4 = True          ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `padding_mode`

Occurrences: 1

Context: ...groups=groups,             bias=bias,             padding_mode="zeros",         )          if use_normalization:...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `patch_height`

Occurrences: 8

Context: ...self.patch_width = config.patch_size         self.patch_height = config.patch_size          cnn_out_dim = attn_u...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...er().__init__()         self.patch_width = config.patch_size         self.patch_height = config.patch_size    ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `patch_width`

Occurrences: 8

Context: ... -> None:         super().__init__()         self.patch_width = config.patch_size         self.patch_height = c...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `pixel_values`

Occurrences: 9

Context: ...del_prefix = "mobilevitv2"     main_input_name = "pixel_values"     input_modalities = "image"     supports_grad...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `pool_layer`

Occurrences: 2

Context: ...fig.atrous_rates             ]         )          pool_layer = MobileViTV2ASPPPooling(config, in_channels, out...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `pooled_features`

Occurrences: 4

Context: ...     pyramid = torch.cat(pyramid, dim=1)          pooled_features = self.project(pyramid)         pooled_features =...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `pooled_output`

Occurrences: 7

Context: ...ght, width) -> (batch_size, channels)             pooled_output = torch.mean(last_hidden_state, dim=[-2, -1], kee...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ... last_hidden_state=last_hidden_state,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `qkv_proj`

Occurrences: 2

Context: ...-> None:         super().__init__()          self.qkv_proj = MobileViTV2ConvLayer(             config=config...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `requests`

Occurrences: 2

Context: ...  Examples:          ```python         >>> import requests         >>> import torch         >>> from PIL imp...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `return_dict`

Occurrences: 25

Context: ...      output_hidden_states: bool = False,         return_dict: bool = True,     ) -> Union[tuple, BaseModelOutp...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...       >>> inputs = image_processor(images=image, return_tensors="pt")          >>> with torch.no_grad():         ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `segmentation_head`

Occurrences: 2

Context: ...V2Model(config, expand_output=False)         self.segmentation_head = MobileViTV2DeepLabV3(config)          # Initial...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `semantic_loss_ignore_index`

Occurrences: 1

Context: ...s_fct = CrossEntropyLoss(ignore_index=self.config.semantic_loss_ignore_index)             loss = loss_fct(upsampled_logits, la...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `spatial_size`

Occurrences: 2

Context: ... features: torch.Tensor) -> torch.Tensor:         spatial_size = features.shape[-2:]         features = self.glo...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `split_size_or_sections`

Occurrences: 1

Context: ...hes]         query, key, value = torch.split(qkv, split_size_or_sections=[1, self.embed_dim, self.embed_dim], dim=1)      ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True     _no_split_modules = ["MobileViTV2Layer...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `torch`

Occurrences: 46

Context: ...l."""  from typing import Optional, Union  import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ...al, Union  import torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initiali...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `track_running_stats`

Occurrences: 1

Context: ...0.1,                 affine=True,                 track_running_stats=True,             )         else:             sel...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `transformer_layer`

Occurrences: 2

Context: ...    for block_idx in range(n_layers):             transformer_layer = MobileViTV2TransformerLayer(                 co...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.mobilevit.modeling_mobilevit.make_divisibl...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `transformers.models.mobilevit.modeling_mobilevit.MobileViTASPPPooling`

Occurrences: 1

Context: ...=outputs.hidden_states,         )   # Copied from transformers.models.mobilevit.modeling_mobilevit.MobileViTASPPPooling with MobileViT->MobileViTV2 class MobileViTV2ASPP...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `transformers.models.mobilevit.modeling_mobilevit.MobileViTConvLayer`

Occurrences: 1

Context: ...max(min_val, min(max_val, value))   # Copied from transformers.models.mobilevit.modeling_mobilevit.MobileViTConvLayer with MobileViT->MobileViTV2 class MobileViTV2Conv...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `transformers.models.mobilevit.modeling_mobilevit.MobileViTDeepLabV3`

Occurrences: 1

Context: ...s)         return pooled_features   # Copied from transformers.models.mobilevit.modeling_mobilevit.MobileViTDeepLabV3 with MobileViT->MobileViTV2 class MobileViTV2Deep...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `transformers.models.mobilevit.modeling_mobilevit.MobileViTInvertedResidual`

Occurrences: 1

Context: ...features)         return features   # Copied from transformers.models.mobilevit.modeling_mobilevit.MobileViTInvertedResidual with MobileViT->MobileViTV2 class MobileViTV2Inve...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `transformers.models.mobilevit.modeling_mobilevit.MobileViTMobileNetLayer`

Occurrences: 1

Context: ...f self.use_residual else features   # Copied from transformers.models.mobilevit.modeling_mobilevit.MobileViTMobileNetLayer with MobileViT->MobileViTV2 class MobileViTV2Mobi...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `transformers.models.mobilevit.modeling_mobilevit.make_divisible`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.mobilevit.modeling_mobilevit.make_divisible def make_divisible(value: int, divisor: int = 8, ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...in/LICENSE """PyTorch MobileViTV2 model."""  from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `unfolding`

Occurrences: 2

Context: ...         use_activation=False,         )      def unfolding(self, feature_map: torch.Tensor) -> tuple[torch.T...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `upsampled_logits`

Occurrences: 2

Context: ...e logits to the images' original size             upsampled_logits = nn.functional.interpolate(                 logi...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `use_activation`

Occurrences: 17

Context: ...,         use_normalization: bool = True,         use_activation: Union[bool, str] = True,     ) -> None:         ...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `use_normalization`

Occurrences: 11

Context: ... bool = False,         dilation: int = 1,         use_normalization: bool = True,         use_activation: Union[bool,...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `use_residual`

Occurrences: 2

Context: ...eError(f"Invalid stride {stride}.")          self.use_residual = (stride == 1) and (in_channels == out_channels)...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if pixel_values is None:             rai...

[View in documentation](modeling_mobilevitv2.py_docs.md)

### `width_multiplier`

Occurrences: 12

Context: ...ake_divisible(             clip(value=32 * config.width_multiplier, min_val=16, max_val=64), divisor=8, min_value=16...

[View in documentation](modeling_mobilevitv2.py_docs.md)

