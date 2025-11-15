# Keywords: modeling_mobilevit.py

**File**: `src/transformers/models/mobilevit/modeling_mobilevit.py`
**Keywords extracted**: 177

---

## Keyword Index

### `ACT2FN`

Occurrences: 4

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_mobilevit.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...import Image         >>> from transformers import AutoImageProcessor, MobileViTForSemanticSegmentation          >>> ur...

[View in documentation](modeling_mobilevit.py_docs.md)

### `BaseModelOutputWithNoAttention`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithNoAttention,     BaseModelOutputWithPoolingAndNoAttention,   ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `BaseModelOutputWithPoolingAndNoAttention`

Occurrences: 3

Context: ... import (     BaseModelOutputWithNoAttention,     BaseModelOutputWithPoolingAndNoAttention,     ImageClassifierOutputWithNoAttention,     Se...

[View in documentation](modeling_mobilevit.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initialization as init from ...a...

[View in documentation](modeling_mobilevit.py_docs.md)

### `DeepLab`

Occurrences: 2

Context: ... False          # segmentation architectures like DeepLab and PSPNet modify the strides         # of the cl...

[View in documentation](modeling_mobilevit.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_mobilevit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... coding=utf-8 # Copyright 2022 Apple Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_mobilevit.py_docs.md)

### `Image`

Occurrences: 2

Context: ...     >>> import torch         >>> from PIL import Image         >>> from transformers import AutoImagePro...

[View in documentation](modeling_mobilevit.py_docs.md)

### `ImageClassifierOutputWithNoAttention`

Occurrences: 3

Context: ...    BaseModelOutputWithPoolingAndNoAttention,     ImageClassifierOutputWithNoAttention,     SemanticSegmenterOutput, ) from ...modeling_...

[View in documentation](modeling_mobilevit.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...ayer on top of the pooled features), e.g. for     ImageNet.     """ ) class MobileViTForImageClassification(...

[View in documentation](modeling_mobilevit.py_docs.md)

### `LayerNorm`

Occurrences: 4

Context: ...rmediate_size)         self.layernorm_before = nn.LayerNorm(hidden_size, eps=config.layer_norm_eps)         s...

[View in documentation](modeling_mobilevit.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...NoAttention]:         r"""         labels (`torch.LongTensor` of shape `(batch_size,)`, *optional*):          ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `MobileViTASPP`

Occurrences: 2

Context: ...gn_corners=False)         return features   class MobileViTASPP(nn.Module):     """     ASPP module defined in De...

[View in documentation](modeling_mobilevit.py_docs.md)

### `MobileViTASPPPooling`

Occurrences: 2

Context: ...n_states=outputs.hidden_states,         )   class MobileViTASPPPooling(nn.Module):     def __init__(self, config: Mobile...

[View in documentation](modeling_mobilevit.py_docs.md)

### `MobileViTAttention`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class MobileViTAttention(nn.Module):     def __init__(self, config: Mobile...

[View in documentation](modeling_mobilevit.py_docs.md)

### `MobileViTConfig`

Occurrences: 20

Context: ...g, torch_int from .configuration_mobilevit import MobileViTConfig   logger = logging.get_logger(__name__)   def mak...

[View in documentation](modeling_mobilevit.py_docs.md)

### `MobileViTConvLayer`

Occurrences: 15

Context: ...alue += divisor     return int(new_value)   class MobileViTConvLayer(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `MobileViTDeepLabV3`

Occurrences: 2

Context: ..._features)         return pooled_features   class MobileViTDeepLabV3(nn.Module):     """     DeepLabv3 architecture: h...

[View in documentation](modeling_mobilevit.py_docs.md)

### `MobileViTEncoder`

Occurrences: 2

Context: ...eatures), dim=1))         return features   class MobileViTEncoder(nn.Module):     def __init__(self, config: Mobile...

[View in documentation](modeling_mobilevit.py_docs.md)

### `MobileViTForImageClassification`

Occurrences: 2

Context: ...features), e.g. for     ImageNet.     """ ) class MobileViTForImageClassification(MobileViTPreTrainedModel):     def __init__(self,...

[View in documentation](modeling_mobilevit.py_docs.md)

### `MobileViTForSemanticSegmentation`

Occurrences: 4

Context: ...head on top, e.g. for Pascal VOC.     """ ) class MobileViTForSemanticSegmentation(MobileViTPreTrainedModel):     def __init__(self,...

[View in documentation](modeling_mobilevit.py_docs.md)

### `MobileViTIntermediate`

Occurrences: 2

Context: ..._outputs)         return attention_output   class MobileViTIntermediate(nn.Module):     def __init__(self, config: Mobile...

[View in documentation](modeling_mobilevit.py_docs.md)

### `MobileViTInvertedResidual`

Occurrences: 3

Context: ...ivation(features)         return features   class MobileViTInvertedResidual(nn.Module):     """     Inverted residual block (...

[View in documentation](modeling_mobilevit.py_docs.md)

### `MobileViTLayer`

Occurrences: 5

Context: ...dden_states)         return hidden_states   class MobileViTLayer(GradientCheckpointingLayer):     """     MobileVi...

[View in documentation](modeling_mobilevit.py_docs.md)

### `MobileViTMobileNetLayer`

Occurrences: 3

Context: ...atures if self.use_residual else features   class MobileViTMobileNetLayer(nn.Module):     def __init__(         self, confi...

[View in documentation](modeling_mobilevit.py_docs.md)

### `MobileViTModel`

Occurrences: 4

Context: ...init.ones_(module.weight)   @auto_docstring class MobileViTModel(MobileViTPreTrainedModel):     def __init__(self,...

[View in documentation](modeling_mobilevit.py_docs.md)

### `MobileViTOutput`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class MobileViTOutput(nn.Module):     def __init__(self, config: Mobile...

[View in documentation](modeling_mobilevit.py_docs.md)

### `MobileViTPreTrainedModel`

Occurrences: 5

Context: ...states=all_hidden_states)   @auto_docstring class MobileViTPreTrainedModel(PreTrainedModel):     config: MobileViTConfig    ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `MobileViTSelfAttention`

Occurrences: 2

Context: ..._module(features)         return features   class MobileViTSelfAttention(nn.Module):     def __init__(self, config: Mobile...

[View in documentation](modeling_mobilevit.py_docs.md)

### `MobileViTSelfOutput`

Occurrences: 2

Context: ...layer_shape)         return context_layer   class MobileViTSelfOutput(nn.Module):     def __init__(self, config: Mobile...

[View in documentation](modeling_mobilevit.py_docs.md)

### `MobileViTTransformer`

Occurrences: 2

Context: ...idden_states)         return layer_output   class MobileViTTransformer(nn.Module):     def __init__(self, config: Mobile...

[View in documentation](modeling_mobilevit.py_docs.md)

### `MobileViTTransformerLayer`

Occurrences: 2

Context: ...input_tensor         return hidden_states   class MobileViTTransformerLayer(nn.Module):     def __init__(self, config: Mobile...

[View in documentation](modeling_mobilevit.py_docs.md)

### `ModuleList`

Occurrences: 4

Context: ...      super().__init__()          self.layer = nn.ModuleList()         for i in range(num_stages):            ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `Optional`

Occurrences: 13

Context: ...bileViT model."""  import math from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_mobilevit.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...cSegmenterOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging, tor...

[View in documentation](modeling_mobilevit.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...//github.com/apple/ml-cvnets/blob/main/LICENSE """PyTorch MobileViT model."""  import math from typing impo...

[View in documentation](modeling_mobilevit.py_docs.md)

### `SemanticSegmenterOutput`

Occurrences: 3

Context: ...on,     ImageClassifierOutputWithNoAttention,     SemanticSegmenterOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...  if in_channels % groups != 0:             raise ValueError(f"Input channels ({in_channels}) are not divisibl...

[View in documentation](modeling_mobilevit.py_docs.md)

### `__init__`

Occurrences: 36

Context: ...e)   class MobileViTConvLayer(nn.Module):     def __init__(         self,         config: MobileViTConfig,  ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ... ["MobileViTLayer"]      @torch.no_grad()     def _init_weights(self, module: nn.Module) -> None:         """Init...

[View in documentation](modeling_mobilevit.py_docs.md)

### `align_corners`

Occurrences: 4

Context: ...s, size=(new_height, new_width), mode="bilinear", align_corners=False             )             interpolate = Tru...

[View in documentation](modeling_mobilevit.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_mobilevit.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...n[tuple, BaseModelOutputWithNoAttention]:         all_hidden_states = () if output_hidden_states else None          f...

[View in documentation](modeling_mobilevit.py_docs.md)

### `aspp_dropout_prob`

Occurrences: 1

Context: ...    )          self.dropout = nn.Dropout(p=config.aspp_dropout_prob)      def forward(self, features: torch.Tensor) -...

[View in documentation](modeling_mobilevit.py_docs.md)

### `aspp_out_channels`

Occurrences: 2

Context: ...ck_hidden_sizes[-2]         out_channels = config.aspp_out_channels          if len(config.atrous_rates) != 3:       ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `atrous_rates`

Occurrences: 3

Context: ...= config.aspp_out_channels          if len(config.atrous_rates) != 3:             raise ValueError("Expected 3 v...

[View in documentation](modeling_mobilevit.py_docs.md)

### `attention_head_size`

Occurrences: 6

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(hidden_size / config.num_attention_heads)  ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `attention_output`

Occurrences: 4

Context: ...f_outputs = self.attention(hidden_states)         attention_output = self.output(self_outputs)         return attent...

[View in documentation](modeling_mobilevit.py_docs.md)

### `attention_probs`

Occurrences: 4

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_mobilevit.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...v_bias)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)      def forward(self, hidden_states: torch.Tens...

[View in documentation](modeling_mobilevit.py_docs.md)

### `attention_scores`

Occurrences: 4

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_mobilevit.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging, torch_int from .configuration_mobilevit...

[View in documentation](modeling_mobilevit.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...PreTrainedModel):     config: MobileViTConfig     base_model_prefix = "mobilevit"     main_input_name = "pixel_values...

[View in documentation](modeling_mobilevit.py_docs.md)

### `batch_size`

Occurrences: 24

Context: ...en_states: torch.Tensor) -> torch.Tensor:         batch_size, seq_length, _ = hidden_states.shape         quer...

[View in documentation](modeling_mobilevit.py_docs.md)

### `classifier_dropout_prob`

Occurrences: 2

Context: ...ier head         self.dropout = nn.Dropout(config.classifier_dropout_prob, inplace=True)         self.classifier = (       ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `configuration_mobilevit`

Occurrences: 1

Context: ...s import auto_docstring, logging, torch_int from .configuration_mobilevit import MobileViTConfig   logger = logging.get_log...

[View in documentation](modeling_mobilevit.py_docs.md)

### `context_layer`

Occurrences: 7

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `conv_kernel_size`

Occurrences: 2

Context: ...nnels=in_channels,             kernel_size=config.conv_kernel_size,         )          self.conv_1x1 = MobileViTConv...

[View in documentation](modeling_mobilevit.py_docs.md)

### `conv_kxk`

Occurrences: 2

Context: ...     self.downsampling_layer = None          self.conv_kxk = MobileViTConvLayer(             config,        ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `conv_projection`

Occurrences: 2

Context: ...en_size, eps=config.layer_norm_eps)          self.conv_projection = MobileViTConvLayer(             config, in_chan...

[View in documentation](modeling_mobilevit.py_docs.md)

### `conv_stem`

Occurrences: 2

Context: ... self.expand_output = expand_output          self.conv_stem = MobileViTConvLayer(             config,        ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...s.hidden_states,         )   @auto_docstring(     custom_intro="""     MobileViT model with an image classificat...

[View in documentation](modeling_mobilevit.py_docs.md)

### `downsampling_layer`

Occurrences: 4

Context: ...ch_size          if stride == 2:             self.downsampling_layer = MobileViTInvertedResidual(                 conf...

[View in documentation](modeling_mobilevit.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...rror("You have to specify pixel_values")          embedding_output = self.conv_stem(pixel_values)          encoder_o...

[View in documentation](modeling_mobilevit.py_docs.md)

### `encoder_hidden_states`

Occurrences: 2

Context: ...      return_dict=return_dict,         )          encoder_hidden_states = outputs.hidden_states if return_dict else outpu...

[View in documentation](modeling_mobilevit.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...ng_output = self.conv_stem(pixel_values)          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `expand_output`

Occurrences: 7

Context: ...:     def __init__(self, config: MobileViTConfig, expand_output: bool = True):         r"""         expand_output...

[View in documentation](modeling_mobilevit.py_docs.md)

### `expand_ratio`

Occurrences: 1

Context: ...s = make_divisible(int(round(in_channels * config.expand_ratio)), 8)          if stride not in [1, 2]:          ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `expanded_channels`

Occurrences: 6

Context: ...    ) -> None:         super().__init__()         expanded_channels = make_divisible(int(round(in_channels * config.e...

[View in documentation](modeling_mobilevit.py_docs.md)

### `folding`

Occurrences: 2

Context: ...     }         return patches, info_dict      def folding(self, patches: torch.Tensor, info_dict: dict) -> ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `forward`

Occurrences: 18

Context: ...else:             self.activation = None      def forward(self, features: torch.Tensor) -> torch.Tensor:   ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("apple/deeplabv3-mobilevit-small")         >>> mo...

[View in documentation](modeling_mobilevit.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...bilevit import MobileViTConfig   logger = logging.get_logger(__name__)   def make_divisible(value: int, diviso...

[View in documentation](modeling_mobilevit.py_docs.md)

### `global_pool`

Occurrences: 2

Context: ...-> None:         super().__init__()          self.global_pool = nn.AdaptiveAvgPool2d(output_size=1)          se...

[View in documentation](modeling_mobilevit.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...        self.layer = nn.ModuleList()         self.gradient_checkpointing = False          # segmentation architectures lik...

[View in documentation](modeling_mobilevit.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...se_activation]             elif isinstance(config.hidden_act, str):                 self.activation = ACT2FN[c...

[View in documentation](modeling_mobilevit.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 2

Context: ...en_size)         self.dropout = nn.Dropout(config.hidden_dropout_prob)      def forward(self, hidden_states: torch.Tens...

[View in documentation](modeling_mobilevit.py_docs.md)

### `hidden_size`

Occurrences: 36

Context: ...:     def __init__(self, config: MobileViTConfig, hidden_size: int) -> None:         super().__init__()        ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `hidden_sizes`

Occurrences: 3

Context: ...         stride=2,             hidden_size=config.hidden_sizes[0],             num_stages=2,         )         s...

[View in documentation](modeling_mobilevit.py_docs.md)

### `hidden_states`

Occurrences: 53

Context: ...ention_probs_dropout_prob)      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         batch_siz...

[View in documentation](modeling_mobilevit.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...        )             loss_fct = CrossEntropyLoss(ignore_index=self.config.semantic_loss_ignore_index)          ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...(requests.get(url, stream=True).raw)          >>> image_processor = AutoImageProcessor.from_pretrained("apple/deepl...

[View in documentation](modeling_mobilevit.py_docs.md)

### `in_channels`

Occurrences: 48

Context: ...   self,         config: MobileViTConfig,         in_channels: int,         out_channels: int,         kernel_s...

[View in documentation](modeling_mobilevit.py_docs.md)

### `in_projection`

Occurrences: 2

Context: ...")          self.convs = nn.ModuleList()          in_projection = MobileViTConvLayer(             config,        ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `info_dict`

Occurrences: 12

Context: ...atch_size * patch_area, num_patches, -1)          info_dict = {             "orig_size": (orig_height, orig_w...

[View in documentation](modeling_mobilevit.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...torch.nn import CrossEntropyLoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_mobilevit.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...bilevit"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_mobilevit.py_docs.md)

### `input_tensor`

Occurrences: 2

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_mobilevit.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ...(self, config: MobileViTConfig, hidden_size: int, intermediate_size: int) -> None:         super().__init__()        ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `is_tracing`

Occurrences: 2

Context: ..._height) * patch_height)             if torch.jit.is_tracing()             else int(math.ceil(orig_height / pa...

[View in documentation](modeling_mobilevit.py_docs.md)

### `kernel_size`

Occurrences: 18

Context: ...channels: int,         out_channels: int,         kernel_size: int,         stride: int = 1,         groups: in...

[View in documentation](modeling_mobilevit.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...e)             .transpose(1, 2)         )         key_layer = (             self.key(hidden_states)          ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `last_hidden_state`

Occurrences: 8

Context: ...e)          return BaseModelOutputWithNoAttention(last_hidden_state=hidden_states, hidden_states=all_hidden_states)  ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `layer_module`

Occurrences: 6

Context: ...tures: torch.Tensor) -> torch.Tensor:         for layer_module in self.layer:             features = layer_modul...

[View in documentation](modeling_mobilevit.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...orm_before = nn.LayerNorm(hidden_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(hidd...

[View in documentation](modeling_mobilevit.py_docs.md)

### `layer_output`

Occurrences: 6

Context: ...tates = attention_output + hidden_states          layer_output = self.layernorm_after(hidden_states)         lay...

[View in documentation](modeling_mobilevit.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(hidden_size, eps=config.layer_norm...

[View in documentation](modeling_mobilevit.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...fig, hidden_size, intermediate_size)         self.layernorm_before = nn.LayerNorm(hidden_size, eps=config.layer_norm...

[View in documentation](modeling_mobilevit.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...r", align_corners=False             )             loss_fct = CrossEntropyLoss(ignore_index=self.config.seman...

[View in documentation](modeling_mobilevit.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modeling_mobilevit.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...ViTConfig     base_model_prefix = "mobilevit"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `make_divisible`

Occurrences: 2

Context: ...fig   logger = logging.get_logger(__name__)   def make_divisible(value: int, divisor: int = 8, min_value: Optional...

[View in documentation](modeling_mobilevit.py_docs.md)

### `math`

Occurrences: 4

Context: ...in/LICENSE """PyTorch MobileViT model."""  import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `min_value`

Occurrences: 4

Context: ... def make_divisible(value: int, divisor: int = 8, min_value: Optional[int] = None) -> int:     """     Ensure...

[View in documentation](modeling_mobilevit.py_docs.md)

### `mlp_ratio`

Occurrences: 1

Context: ...       intermediate_size=int(hidden_size * config.mlp_ratio),             )             self.layer.append(tra...

[View in documentation](modeling_mobilevit.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_mobilevit.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithNoAttention,     ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...Attention,     SemanticSegmenterOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_mobilevit.py_docs.md)

### `neck_hidden_sizes`

Occurrences: 17

Context: ...           config,             in_channels=config.neck_hidden_sizes[0],             out_channels=config.neck_hidden_s...

[View in documentation](modeling_mobilevit.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_mobilevit.py_docs.md)

### `new_height`

Occurrences: 4

Context: ...orig_height, orig_width = features.shape          new_height = (             torch_int(torch.ceil(orig_height ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `new_value`

Occurrences: 4

Context: ...in_value is None:         min_value = divisor     new_value = max(min_value, int(value + divisor / 2) // divi...

[View in documentation](modeling_mobilevit.py_docs.md)

### `new_width`

Occurrences: 4

Context: .../ patch_height) * patch_height)         )         new_width = (             torch_int(torch.ceil(orig_width /...

[View in documentation](modeling_mobilevit.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...no_split_modules = ["MobileViTLayer"]      @torch.no_grad()     def _init_weights(self, module: nn.Module) ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...per().__init__()          if hidden_size % config.num_attention_heads != 0:             raise ValueError(              ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...           config,             in_channels=config.num_channels,             out_channels=config.neck_hidden_size...

[View in documentation](modeling_mobilevit.py_docs.md)

### `num_features`

Occurrences: 1

Context: ...f.normalization = nn.BatchNorm2d(                 num_features=out_channels,                 eps=1e-5,          ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `num_labels`

Occurrences: 14

Context: ...e:         super().__init__(config)          self.num_labels = config.num_labels         self.mobilevit = Mobi...

[View in documentation](modeling_mobilevit.py_docs.md)

### `num_patch_height`

Occurrences: 7

Context: ...um_patch_width = new_width // patch_width         num_patch_height = new_height // patch_height         num_patches ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `num_patch_width`

Occurrences: 7

Context: ... number of patches along width and height         num_patch_width = new_width // patch_width         num_patch_heig...

[View in documentation](modeling_mobilevit.py_docs.md)

### `num_patches`

Occurrences: 10

Context: ...patch_height = new_height // patch_height         num_patches = num_patch_height * num_patch_width          # c...

[View in documentation](modeling_mobilevit.py_docs.md)

### `num_patches_height`

Occurrences: 2

Context: ...num_patches_width": num_patch_width,             "num_patches_height": num_patch_height,         }         return patc...

[View in documentation](modeling_mobilevit.py_docs.md)

### `num_patches_width`

Occurrences: 2

Context: ...         "num_patches": num_patches,             "num_patches_width": num_patch_width,             "num_patches_heigh...

[View in documentation](modeling_mobilevit.py_docs.md)

### `num_stages`

Occurrences: 12

Context: ...hannels: int, out_channels: int, stride: int = 1, num_stages: int = 1     ) -> None:         super().__init__(...

[View in documentation](modeling_mobilevit.py_docs.md)

### `orig_height`

Occurrences: 7

Context: ...th * patch_height)          batch_size, channels, orig_height, orig_width = features.shape          new_height ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `orig_size`

Occurrences: 2

Context: ..._patches, -1)          info_dict = {             "orig_size": (orig_height, orig_width),             "batch_s...

[View in documentation](modeling_mobilevit.py_docs.md)

### `orig_width`

Occurrences: 7

Context: ...ight)          batch_size, channels, orig_height, orig_width = features.shape          new_height = (         ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `out_channels`

Occurrences: 44

Context: ...obileViTConfig,         in_channels: int,         out_channels: int,         kernel_size: int,         stride: i...

[View in documentation](modeling_mobilevit.py_docs.md)

### `output_hidden_states`

Occurrences: 21

Context: ...elf,         hidden_states: torch.Tensor,         output_hidden_states: bool = False,         return_dict: bool = True, ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `output_size`

Occurrences: 1

Context: ...          self.global_pool = nn.AdaptiveAvgPool2d(output_size=1)          self.conv_1x1 = MobileViTConvLayer(  ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `output_stride`

Occurrences: 2

Context: ...ayer_4 = dilate_layer_5 = False         if config.output_stride == 8:             dilate_layer_4 = True          ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `padding_mode`

Occurrences: 1

Context: ...groups=groups,             bias=bias,             padding_mode="zeros",         )          if use_normalization:...

[View in documentation](modeling_mobilevit.py_docs.md)

### `patch_area`

Occurrences: 7

Context: ...ght = self.patch_width, self.patch_height         patch_area = int(patch_width * patch_height)          batch_...

[View in documentation](modeling_mobilevit.py_docs.md)

### `patch_height`

Occurrences: 15

Context: ...self.patch_width = config.patch_size         self.patch_height = config.patch_size          if stride == 2:     ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `patch_size`

Occurrences: 2

Context: ...er().__init__()         self.patch_width = config.patch_size         self.patch_height = config.patch_size    ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `patch_width`

Occurrences: 15

Context: ... -> None:         super().__init__()         self.patch_width = config.patch_size         self.patch_height = c...

[View in documentation](modeling_mobilevit.py_docs.md)

### `pixel_values`

Occurrences: 9

Context: ...model_prefix = "mobilevit"     main_input_name = "pixel_values"     input_modalities = "image"     supports_grad...

[View in documentation](modeling_mobilevit.py_docs.md)

### `pool_layer`

Occurrences: 2

Context: ...fig.atrous_rates             ]         )          pool_layer = MobileViTASPPPooling(config, in_channels, out_c...

[View in documentation](modeling_mobilevit.py_docs.md)

### `pooled_features`

Occurrences: 4

Context: ...     pyramid = torch.cat(pyramid, dim=1)          pooled_features = self.project(pyramid)         pooled_features =...

[View in documentation](modeling_mobilevit.py_docs.md)

### `pooled_output`

Occurrences: 7

Context: ...ght, width) -> (batch_size, channels)             pooled_output = torch.mean(last_hidden_state, dim=[-2, -1], kee...

[View in documentation](modeling_mobilevit.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ... last_hidden_state=last_hidden_state,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_mobilevit.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_mobilevit.py_docs.md)

### `qkv_bias`

Occurrences: 3

Context: ...near(hidden_size, self.all_head_size, bias=config.qkv_bias)         self.key = nn.Linear(hidden_size, self.a...

[View in documentation](modeling_mobilevit.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...size, seq_length, _ = hidden_states.shape         query_layer = (             self.query(hidden_states)        ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `requests`

Occurrences: 2

Context: ...  Examples:          ```python         >>> import requests         >>> import torch         >>> from PIL imp...

[View in documentation](modeling_mobilevit.py_docs.md)

### `return_dict`

Occurrences: 25

Context: ...      output_hidden_states: bool = False,         return_dict: bool = True,     ) -> Union[tuple, BaseModelOutp...

[View in documentation](modeling_mobilevit.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...       >>> inputs = image_processor(images=image, return_tensors="pt")          >>> with torch.no_grad():         ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `segmentation_head`

Occurrences: 2

Context: ...iTModel(config, expand_output=False)         self.segmentation_head = MobileViTDeepLabV3(config)          # Initializ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `self_outputs`

Occurrences: 2

Context: ...en_states: torch.Tensor) -> torch.Tensor:         self_outputs = self.attention(hidden_states)         attention...

[View in documentation](modeling_mobilevit.py_docs.md)

### `semantic_loss_ignore_index`

Occurrences: 1

Context: ...s_fct = CrossEntropyLoss(ignore_index=self.config.semantic_loss_ignore_index)             loss = loss_fct(upsampled_logits, la...

[View in documentation](modeling_mobilevit.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...orch.Tensor) -> torch.Tensor:         batch_size, seq_length, _ = hidden_states.shape         query_layer = ( ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `shape`

Occurrences: 11

Context: ...        batch_size, seq_length, _ = hidden_states.shape         query_layer = (             self.query(hi...

[View in documentation](modeling_mobilevit.py_docs.md)

### `spatial_size`

Occurrences: 2

Context: ... features: torch.Tensor) -> torch.Tensor:         spatial_size = features.shape[-2:]         features = self.glo...

[View in documentation](modeling_mobilevit.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True     _no_split_modules = ["MobileViTLayer"]...

[View in documentation](modeling_mobilevit.py_docs.md)

### `torch`

Occurrences: 56

Context: ...t math from typing import Optional, Union  import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_mobilevit.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initiali...

[View in documentation](modeling_mobilevit.py_docs.md)

### `torch_int`

Occurrences: 3

Context: ...del from ...utils import auto_docstring, logging, torch_int from .configuration_mobilevit import MobileViTCon...

[View in documentation](modeling_mobilevit.py_docs.md)

### `track_running_stats`

Occurrences: 1

Context: ...0.1,                 affine=True,                 track_running_stats=True,             )         else:             sel...

[View in documentation](modeling_mobilevit.py_docs.md)

### `transformer_layer`

Occurrences: 2

Context: ...)         for _ in range(num_stages):             transformer_layer = MobileViTTransformerLayer(                 conf...

[View in documentation](modeling_mobilevit.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...       >>> from PIL import Image         >>> from transformers import AutoImageProcessor, MobileViTForSemanticSe...

[View in documentation](modeling_mobilevit.py_docs.md)

### `typing`

Occurrences: 1

Context: ... """PyTorch MobileViT model."""  import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_mobilevit.py_docs.md)

### `unfolding`

Occurrences: 2

Context: ...l_size=config.conv_kernel_size         )      def unfolding(self, features: torch.Tensor) -> tuple[torch.Tens...

[View in documentation](modeling_mobilevit.py_docs.md)

### `upsampled_logits`

Occurrences: 2

Context: ...e logits to the images' original size             upsampled_logits = nn.functional.interpolate(                 logi...

[View in documentation](modeling_mobilevit.py_docs.md)

### `use_activation`

Occurrences: 11

Context: ...,         use_normalization: bool = True,         use_activation: Union[bool, str] = True,     ) -> None:         ...

[View in documentation](modeling_mobilevit.py_docs.md)

### `use_normalization`

Occurrences: 5

Context: ... bool = False,         dilation: int = 1,         use_normalization: bool = True,         use_activation: Union[bool,...

[View in documentation](modeling_mobilevit.py_docs.md)

### `use_residual`

Occurrences: 2

Context: ...eError(f"Invalid stride {stride}.")          self.use_residual = (stride == 1) and (in_channels == out_channels)...

[View in documentation](modeling_mobilevit.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if pixel_values is None:             rai...

[View in documentation](modeling_mobilevit.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...e)             .transpose(1, 2)         )         value_layer = (             self.value(hidden_states)        ...

[View in documentation](modeling_mobilevit.py_docs.md)

