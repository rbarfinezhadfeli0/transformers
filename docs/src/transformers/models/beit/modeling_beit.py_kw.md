# Keywords: modeling_beit.py

**File**: `src/transformers/models/beit/modeling_beit.py`
**Keywords extracted**: 279

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_beit.py_docs.md)

### `AutoBackbone`

Occurrences: 2

Context: ... >>> from transformers import AutoImageProcessor, AutoBackbone         >>> import torch         >>> from PIL imp...

[View in documentation](modeling_beit.py_docs.md)

### `AutoImageProcessor`

Occurrences: 6

Context: ...   ```python         >>> from transformers import AutoImageProcessor, BeitForMaskedImageModeling         >>> import to...

[View in documentation](modeling_beit.py_docs.md)

### `AutoModelForMaskedImageModeling`

Occurrences: 1

Context: ...s. As a result, this class is incompatible with [`AutoModelForMaskedImageModeling`], so you     will need to use [`BeitForMaskedIma...

[View in documentation](modeling_beit.py_docs.md)

### `BackboneMixin`

Occurrences: 2

Context: ...ng, torch_int from ...utils.backbone_utils import BackboneMixin from .configuration_beit import BeitConfig   logg...

[View in documentation](modeling_beit.py_docs.md)

### `BackboneOutput`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BackboneOutput,     BaseModelOutput,     BaseModelOutputWithPool...

[View in documentation](modeling_beit.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...modeling_outputs import (     BackboneOutput,     BaseModelOutput,     BaseModelOutputWithPooling,     ImageClassif...

[View in documentation](modeling_beit.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 2

Context: ...rt (     BackboneOutput,     BaseModelOutput,     BaseModelOutputWithPooling,     ImageClassifierOutput,     MaskedLMOutput,  ...

[View in documentation](modeling_beit.py_docs.md)

### `BatchNorm`

Occurrences: 1

Context: ... which are commonly used with a norm layer (e.g., BatchNorm) and activation layer (e.g., ReLU).      Based on...

[View in documentation](modeling_beit.py_docs.md)

### `BeitAttention`

Occurrences: 2

Context: ...ion,     "sdpa": BeitSdpaSelfAttention, }   class BeitAttention(nn.Module):     def __init__(self, config: BeitCo...

[View in documentation](modeling_beit.py_docs.md)

### `BeitBackbone`

Occurrences: 3

Context: ...meworks like DETR and MaskFormer.     """ ) class BeitBackbone(BeitPreTrainedModel, BackboneMixin):     def __in...

[View in documentation](modeling_beit.py_docs.md)

### `BeitConfig`

Occurrences: 19

Context: ...ort BackboneMixin from .configuration_beit import BeitConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_beit.py_docs.md)

### `BeitConvModule`

Occurrences: 9

Context: ... attentions=outputs.attentions,         )   class BeitConvModule(nn.Module):     """     A convolutional block tha...

[View in documentation](modeling_beit.py_docs.md)

### `BeitDropPath`

Occurrences: 2

Context: ...p_prob) * random_tensor     return output   class BeitDropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_beit.py_docs.md)

### `BeitEmbeddings`

Occurrences: 4

Context: ...ob/master/timm/models/vision_transformer.py class BeitEmbeddings(nn.Module):     """     Construct the CLS token, ...

[View in documentation](modeling_beit.py_docs.md)

### `BeitEncoder`

Occurrences: 3

Context: ...eturn relative_position_bias.unsqueeze(0)   class BeitEncoder(nn.Module):     def __init__(self, config: BeitCo...

[View in documentation](modeling_beit.py_docs.md)

### `BeitFCNHead`

Occurrences: 2

Context: ...classifier(output)          return output   class BeitFCNHead(nn.Module):     """     Fully Convolution Network...

[View in documentation](modeling_beit.py_docs.md)

### `BeitForImageClassification`

Occurrences: 2

Context: ... patch tokens) e.g. for ImageNet.     """ ) class BeitForImageClassification(BeitPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_beit.py_docs.md)

### `BeitForMaskedImageModeling`

Occurrences: 5

Context: ...kedImageModeling`], so you     will need to use [`BeitForMaskedImageModeling`] directly if you wish to do masked image modelin...

[View in documentation](modeling_beit.py_docs.md)

### `BeitForSemanticSegmentation`

Occurrences: 5

Context: ...ut)         return output   @auto_docstring class BeitForSemanticSegmentation(BeitPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_beit.py_docs.md)

### `BeitIntermediate`

Occurrences: 2

Context: ... if we output them         return outputs   class BeitIntermediate(nn.Module):     def __init__(self, config: BeitCo...

[View in documentation](modeling_beit.py_docs.md)

### `BeitLayer`

Occurrences: 5

Context: ...    """     The residual connection is defined in BeitLayer instead of here (as is the case with other models...

[View in documentation](modeling_beit.py_docs.md)

### `BeitModel`

Occurrences: 6

Context: ...(     custom_intro="""     Class for outputs of [`BeitModel`].     """ ) class BeitModelOutputWithPooling(Bas...

[View in documentation](modeling_beit.py_docs.md)

### `BeitModelOutputWithPooling`

Occurrences: 3

Context: ...ass for outputs of [`BeitModel`].     """ ) class BeitModelOutputWithPooling(BaseModelOutputWithPooling):     r"""     pooler_...

[View in documentation](modeling_beit.py_docs.md)

### `BeitOutput`

Occurrences: 2

Context: ...den_states)          return hidden_states   class BeitOutput(nn.Module):     def __init__(self, config: BeitCo...

[View in documentation](modeling_beit.py_docs.md)

### `BeitPatchEmbeddings`

Occurrences: 2

Context: ...mask_token = None         self.patch_embeddings = BeitPatchEmbeddings(config)         self.patch_size = config.patch_si...

[View in documentation](modeling_beit.py_docs.md)

### `BeitPooler`

Occurrences: 2

Context: ...g.layer_norm_eps)         )         self.pooler = BeitPooler(config) if add_pooling_layer else None          #...

[View in documentation](modeling_beit.py_docs.md)

### `BeitPreTrainedModel`

Occurrences: 7

Context: ...elf_attentions,         )   @auto_docstring class BeitPreTrainedModel(PreTrainedModel):     config: BeitConfig     base...

[View in documentation](modeling_beit.py_docs.md)

### `BeitPyramidPoolingBlock`

Occurrences: 2

Context: ...activation(output)          return output   class BeitPyramidPoolingBlock(nn.Module):     def __init__(self, pool_scale: in...

[View in documentation](modeling_beit.py_docs.md)

### `BeitPyramidPoolingModule`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class BeitPyramidPoolingModule(nn.Module):     """     Pyramid Pooling Module (P...

[View in documentation](modeling_beit.py_docs.md)

### `BeitRelativePositionBias`

Occurrences: 4

Context: ...n_bias:             self.relative_position_bias = BeitRelativePositionBias(config, window_size=window_size)      def forward...

[View in documentation](modeling_beit.py_docs.md)

### `BeitSdpaSelfAttention`

Occurrences: 2

Context: ... (context_layer,)          return outputs   class BeitSdpaSelfAttention(BeitSelfAttention):     def forward(         self...

[View in documentation](modeling_beit.py_docs.md)

### `BeitSelfAttention`

Occurrences: 3

Context: ...n embeddings, (patch_height, patch_width)   class BeitSelfAttention(nn.Module):     def __init__(self, config: BeitCo...

[View in documentation](modeling_beit.py_docs.md)

### `BeitSelfOutput`

Occurrences: 2

Context: ...shape)         return context_layer, None   class BeitSelfOutput(nn.Module):     """     The residual connection i...

[View in documentation](modeling_beit.py_docs.md)

### `BeitUperHead`

Occurrences: 2

Context: ...psampled_ppm_out)         return ppm_outs   class BeitUperHead(nn.Module):     """     Unified Perceptual Parsin...

[View in documentation](modeling_beit.py_docs.md)

### `BoolTensor`

Occurrences: 5

Context: ...h.Tensor,         bool_masked_pos: Optional[torch.BoolTensor] = None,     ) -> torch.Tensor:         _, _, hei...

[View in documentation](modeling_beit.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_beit.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 3

Context: ...from torch import Tensor, nn from torch.nn import CrossEntropyLoss  from ... import initialization as init from ...a...

[View in documentation](modeling_beit.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...tWithPooling):     r"""     pooler_output (`torch.FloatTensor` of shape `(batch_size, hidden_size)`):         A...

[View in documentation](modeling_beit.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BackboneOut...

[View in documentation](modeling_beit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2021 Microsoft Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_beit.py_docs.md)

### `Image`

Occurrences: 6

Context: ...     >>> import torch         >>> from PIL import Image         >>> import requests          >>> url = "h...

[View in documentation](modeling_beit.py_docs.md)

### `ImageClassifierOutput`

Occurrences: 3

Context: ...eModelOutput,     BaseModelOutputWithPooling,     ImageClassifierOutput,     MaskedLMOutput,     SemanticSegmenterOutput,...

[View in documentation](modeling_beit.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...l     hidden states of the patch tokens) e.g. for ImageNet.     """ ) class BeitForImageClassification(BeitP...

[View in documentation](modeling_beit.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...Output(config)         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_beit.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ... (1) and which aren't (0).         labels (`torch.LongTensor` of shape `(batch_size,)`, *optional*):          ...

[View in documentation](modeling_beit.py_docs.md)

### `MaskFormer`

Occurrences: 1

Context: ...ackbone, to be used with frameworks like DETR and MaskFormer.     """ ) class BeitBackbone(BeitPreTrainedModel...

[View in documentation](modeling_beit.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...en_layers, device="cpu")]         self.layer = nn.ModuleList(             [                 BeitLayer(        ...

[View in documentation](modeling_beit.py_docs.md)

### `Optional`

Occurrences: 39

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import Tensor, nn...

[View in documentation](modeling_beit.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...cSegmenterOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils import compile_compatible_m...

[View in documentation](modeling_beit.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch BEiT model."""  import collections.abc import mat...

[View in documentation](modeling_beit.py_docs.md)

### `SemanticSegmenterOutput`

Occurrences: 3

Context: ...   ImageClassifierOutput,     MaskedLMOutput,     SemanticSegmenterOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_beit.py_docs.md)

### `Tensor`

Occurrences: 61

Context: ...t Optional, Union  import torch from torch import Tensor, nn from torch.nn import CrossEntropyLoss  from ....

[View in documentation](modeling_beit.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ..._channels != self.num_channels:             raise ValueError(                 "Make sure that the channel dime...

[View in documentation](modeling_beit.py_docs.md)

### `__init__`

Occurrences: 44

Context: ...ied in main path of residual blocks)."""      def __init__(self, drop_prob: Optional[float] = None) -> None:...

[View in documentation](modeling_beit.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...upports_sdpa = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_beit.py_docs.md)

### `add_fpn`

Occurrences: 2

Context: ....patch_embeddings.patch_shape)          if config.add_fpn:             if len(self.config.out_indices) != 4...

[View in documentation](modeling_beit.py_docs.md)

### `add_module`

Occurrences: 2

Context: ...layer in enumerate(self.layers):             self.add_module(str(i), layer)      def forward(self, input: torc...

[View in documentation](modeling_beit.py_docs.md)

### `add_pooling_layer`

Occurrences: 6

Context: ...odel):     def __init__(self, config: BeitConfig, add_pooling_layer: bool = True) -> None:         r"""         add_p...

[View in documentation](modeling_beit.py_docs.md)

### `align_corners`

Occurrences: 18

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modeling_beit.py_docs.md)

### `all_head_size`

Occurrences: 6

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_beit.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...,     ) -> Union[tuple, BaseModelOutput]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_beit.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_beit.py_docs.md)

### `attention_head_size`

Occurrences: 10

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_beit.py_docs.md)

### `attention_output`

Occurrences: 6

Context: ...olate_pos_encoding, resolution         )          attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_beit.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_beit.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 2

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)          self.has_relative_position_bias = bool(...

[View in documentation](modeling_beit.py_docs.md)

### `attention_scores`

Occurrences: 8

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_beit.py_docs.md)

### `attn_bias`

Occurrences: 6

Context: ...)             .transpose(1, 2)         )          attn_bias = None         if self.has_relative_position_bias...

[View in documentation](modeling_beit.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...If you want to get attention weights, please set `attn_implementation='eager'` when loading the model."             )  ...

[View in documentation](modeling_beit.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ...  key_layer,             value_layer,             attn_mask=attn_bias,             dropout_p=self.config.atte...

[View in documentation](modeling_beit.py_docs.md)

### `auto_docstring`

Occurrences: 13

Context: ..._compatible_method_lru_cache from ...utils import auto_docstring, logging, torch_int from ...utils.backbone_utils ...

[View in documentation](modeling_beit.py_docs.md)

### `auxiliary_channels`

Occurrences: 1

Context: ...config.hidden_size         self.channels = config.auxiliary_channels         self.num_convs = config.auxiliary_num_con...

[View in documentation](modeling_beit.py_docs.md)

### `auxiliary_concat_input`

Occurrences: 1

Context: ...iary_num_convs         self.concat_input = config.auxiliary_concat_input         self.in_index = in_index          conv_pa...

[View in documentation](modeling_beit.py_docs.md)

### `auxiliary_head`

Occurrences: 3

Context: ...f.decode_head = BeitUperHead(config)         self.auxiliary_head = BeitFCNHead(config) if config.use_auxiliary_hea...

[View in documentation](modeling_beit.py_docs.md)

### `auxiliary_logits`

Occurrences: 7

Context: ...f.post_init()      def compute_loss(self, logits, auxiliary_logits, labels):         # upsample logits to the images...

[View in documentation](modeling_beit.py_docs.md)

### `auxiliary_loss`

Occurrences: 2

Context: ...     if auxiliary_logits is not None:             auxiliary_loss = loss_fct(upsampled_auxiliary_logits, labels)   ...

[View in documentation](modeling_beit.py_docs.md)

### `auxiliary_loss_weight`

Occurrences: 1

Context: ...y_logits, labels)             loss += self.config.auxiliary_loss_weight * auxiliary_loss          return loss      @auto_...

[View in documentation](modeling_beit.py_docs.md)

### `auxiliary_num_convs`

Occurrences: 1

Context: ...uxiliary_channels         self.num_convs = config.auxiliary_num_convs         self.concat_input = config.auxiliary_conc...

[View in documentation](modeling_beit.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ... auto_docstring, logging, torch_int from ...utils.backbone_utils import BackboneMixin from .configuration_beit imp...

[View in documentation](modeling_beit.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel(PreTrainedModel):     config: BeitConfig     base_model_prefix = "beit"     input_modalities = "image"     main_...

[View in documentation](modeling_beit.py_docs.md)

### `batch_norm_eps`

Occurrences: 1

Context: ...           nn.BatchNorm2d(hidden_size, eps=config.batch_norm_eps),                 nn.GELU(),                 nn.C...

[View in documentation](modeling_beit.py_docs.md)

### `batch_size`

Occurrences: 26

Context: ...    pooler_output (`torch.FloatTensor` of shape `(batch_size, hidden_size)`):         Average of the last laye...

[View in documentation](modeling_beit.py_docs.md)

### `bool_masked_pos`

Occurrences: 15

Context: ...self,         pixel_values: torch.Tensor,         bool_masked_pos: Optional[torch.BoolTensor] = None,     ) -> torc...

[View in documentation](modeling_beit.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 2

Context: ... -> None:         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_beit.py_docs.md)

### `class_pos_embed`

Occurrences: 2

Context: ...         return self.position_embeddings          class_pos_embed = self.position_embeddings[:, :1]         patch_p...

[View in documentation](modeling_beit.py_docs.md)

### `cls_token`

Occurrences: 3

Context: ...-> None:         super().__init__()          self.cls_token = nn.Parameter(torch.zeros(1, 1, config.hidden_si...

[View in documentation](modeling_beit.py_docs.md)

### `cls_tokens`

Occurrences: 2

Context: ...= embeddings * (1 - w) + mask_tokens * w          cls_tokens = self.cls_token.expand(batch_size, -1, -1)      ...

[View in documentation](modeling_beit.py_docs.md)

### `collections.abc`

Occurrences: 4

Context: ...er the License. """PyTorch BEiT model."""  import collections.abc import math from dataclasses import dataclass fro...

[View in documentation](modeling_beit.py_docs.md)

### `compile_compatible_method_lru_cache`

Occurrences: 2

Context: ...port PreTrainedModel from ...pytorch_utils import compile_compatible_method_lru_cache from ...utils import auto_docstring, logging, tor...

[View in documentation](modeling_beit.py_docs.md)

### `compute_loss`

Occurrences: 2

Context: ...inal processing         self.post_init()      def compute_loss(self, logits, auxiliary_logits, labels):         ...

[View in documentation](modeling_beit.py_docs.md)

### `concat_input`

Occurrences: 3

Context: ...m_convs = config.auxiliary_num_convs         self.concat_input = config.auxiliary_concat_input         self.in_i...

[View in documentation](modeling_beit.py_docs.md)

### `configuration_beit`

Occurrences: 1

Context: .....utils.backbone_utils import BackboneMixin from .configuration_beit import BeitConfig   logger = logging.get_logger(_...

[View in documentation](modeling_beit.py_docs.md)

### `context_layer`

Occurrences: 15

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_beit.py_docs.md)

### `conv_cat`

Occurrences: 2

Context: ...s)         if self.concat_input:             self.conv_cat = BeitConvModule(                 self.in_channel...

[View in documentation](modeling_beit.py_docs.md)

### `conv_padding`

Occurrences: 3

Context: ...t_input         self.in_index = in_index          conv_padding = (kernel_size // 2) * dilation         convs = [...

[View in documentation](modeling_beit.py_docs.md)

### `conv_seg`

Occurrences: 1

Context: ...   channels (int): Channels after modules, before conv_seg.         align_corners (bool): align_corners argu...

[View in documentation](modeling_beit.py_docs.md)

### `coords_flatten`

Occurrences: 3

Context: ...  coords = torch.stack(grid)  # 2, Wh, Ww         coords_flatten = torch.flatten(coords, 1)  # 2, Wh*Ww         re...

[View in documentation](modeling_beit.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Class for outputs of [`BeitModel`].     "...

[View in documentation](modeling_beit.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...llections.abc import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_beit.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...odel."""  import collections.abc import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_beit.py_docs.md)

### `decode_head`

Occurrences: 2

Context: ...     # Semantic segmentation head(s)         self.decode_head = BeitUperHead(config)         self.auxiliary_hea...

[View in documentation](modeling_beit.py_docs.md)

### `dim_size`

Occurrences: 6

Context: ...           window_size, interpolate_pos_encoding, dim_size=hidden_states.shape[1]             )          # A...

[View in documentation](modeling_beit.py_docs.md)

### `drop_path`

Occurrences: 5

Context: ...S]* token         will be returned.     """   def drop_path(input: torch.Tensor, drop_prob: float = 0.0, trai...

[View in documentation](modeling_beit.py_docs.md)

### `drop_path_rate`

Occurrences: 5

Context: ... BeitConfig, window_size: Optional[tuple] = None, drop_path_rate: float = 0.0) -> None:         super().__init__()...

[View in documentation](modeling_beit.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...ned.     """   def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_beit.py_docs.md)

### `dropout_p`

Occurrences: 1

Context: ...yer,             attn_mask=attn_bias,             dropout_p=self.config.attention_probs_dropout_prob if self....

[View in documentation](modeling_beit.py_docs.md)

### `embedding_output`

Occurrences: 4

Context: ...ot None else self.config.use_return_dict          embedding_output, _ = self.embeddings(pixel_values, bool_masked_po...

[View in documentation](modeling_beit.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_beit.py_docs.md)

### `encoder_hidden_states`

Occurrences: 8

Context: ...ts)          return output      def forward(self, encoder_hidden_states: torch.Tensor) -> torch.Tensor:         # build l...

[View in documentation](modeling_beit.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...     resolution = pixel_values.shape[2:]          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_beit.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_beit.py_docs.md)

### `feature_maps`

Occurrences: 16

Context: ...        >>> outputs = model(**inputs)         >>> feature_maps = outputs.feature_maps         >>> list(feature_m...

[View in documentation](modeling_beit.py_docs.md)

### `forward`

Occurrences: 23

Context: ...t__()         self.drop_prob = drop_prob      def forward(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modeling_beit.py_docs.md)

### `fpn_bottleneck`

Occurrences: 2

Context: ...    self.fpn_convs.append(fpn_conv)          self.fpn_bottleneck = BeitConvModule(             len(self.in_channel...

[View in documentation](modeling_beit.py_docs.md)

### `fpn_conv`

Occurrences: 2

Context: ...annels, self.channels, kernel_size=1)             fpn_conv = BeitConvModule(self.channels, self.channels, ke...

[View in documentation](modeling_beit.py_docs.md)

### `fpn_convs`

Occurrences: 3

Context: ...self.lateral_convs = nn.ModuleList()         self.fpn_convs = nn.ModuleList()         for in_channels in self...

[View in documentation](modeling_beit.py_docs.md)

### `fpn_outs`

Occurrences: 8

Context: ...rs             )          # build outputs         fpn_outs = [self.fpn_convs[i](laterals[i]) for i in range(...

[View in documentation](modeling_beit.py_docs.md)

### `from`

Occurrences: 25

Context: ...EiT model."""  import collections.abc import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_beit.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("microsoft/beit-base-patch16-224-pt22k")         ...

[View in documentation](modeling_beit.py_docs.md)

### `generate_relative_position_index`

Occurrences: 2

Context: ...e_compatible_method_lru_cache(maxsize=10)     def generate_relative_position_index(self, window_size: tuple[int, int]) -> torch.Tens...

[View in documentation](modeling_beit.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.patch_embed...

[View in documentation](modeling_beit.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...uration_beit import BeitConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_beit.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return None      @auto_docstring  ...

[View in documentation](modeling_beit.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...dden_layers)             ]         )         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_beit.py_docs.md)

### `has_relative_position_bias`

Occurrences: 7

Context: ...onfig.attention_probs_dropout_prob)          self.has_relative_position_bias = bool(window_size)         if self.has_relative_...

[View in documentation](modeling_beit.py_docs.md)

### `head_outputs`

Occurrences: 2

Context: ...lse None          if not return_dict:             head_outputs = (sequence_output, pooled_output) if pooled_outp...

[View in documentation](modeling_beit.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_beit.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...s = None         self.dropout = nn.Dropout(config.hidden_dropout_prob)      # Copied from transformers.models.vit.model...

[View in documentation](modeling_beit.py_docs.md)

### `hidden_size`

Occurrences: 47

Context: ...utput (`torch.FloatTensor` of shape `(batch_size, hidden_size)`):         Average of the last layer hidden stat...

[View in documentation](modeling_beit.py_docs.md)

### `hidden_state`

Occurrences: 12

Context: ...lf, input: torch.Tensor) -> torch.Tensor:         hidden_state = input         for layer in self.layers:        ...

[View in documentation](modeling_beit.py_docs.md)

### `hidden_states`

Occurrences: 71

Context: ...self.drop_prob = drop_prob      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         return dr...

[View in documentation](modeling_beit.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...weighted loss         loss_fct = CrossEntropyLoss(ignore_index=self.config.semantic_loss_ignore_index)         m...

[View in documentation](modeling_beit.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...(requests.get(url, stream=True).raw)          >>> image_processor = AutoImageProcessor.from_pretrained("microsoft/b...

[View in documentation](modeling_beit.py_docs.md)

### `image_size`

Occurrences: 20

Context: ... self.patch_size = config.patch_size         self.image_size = (             config.image_size             if ...

[View in documentation](modeling_beit.py_docs.md)

### `in_channels`

Occurrences: 22

Context: ...     """      def __init__(         self,         in_channels: int,         out_channels: int,         kernel_s...

[View in documentation](modeling_beit.py_docs.md)

### `in_index`

Occurrences: 4

Context: ...  def __init__(         self, config: BeitConfig, in_index: int = 2, kernel_size: int = 3, dilation: Union[i...

[View in documentation](modeling_beit.py_docs.md)

### `init_values`

Occurrences: 4

Context: ....hidden_size, eps=config.layer_norm_eps)          init_values = config.layer_scale_init_value         if init_v...

[View in documentation](modeling_beit.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...torch.nn import CrossEntropyLoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_beit.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...ig: BeitConfig     base_model_prefix = "beit"     input_modalities = "image"     main_input_name = "pixel_values"   ...

[View in documentation](modeling_beit.py_docs.md)

### `input_tensor`

Occurrences: 1

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor, gamma=None) -> torch.Tensor:      ...

[View in documentation](modeling_beit.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_beit.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_beit.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 31

Context: ...ransformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding     def interpolate_pos_encoding(self, embeddings...

[View in documentation](modeling_beit.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...opout_prob if self.training else 0.0,             is_causal=False,             scale=scaling,         )      ...

[View in documentation](modeling_beit.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_beit.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_beit.py_docs.md)

### `kernel_size`

Occurrences: 29

Context: ...projection = nn.Conv2d(num_channels, hidden_size, kernel_size=patch_size, stride=patch_size)      def forward(s...

[View in documentation](modeling_beit.py_docs.md)

### `key_layer`

Occurrences: 4

Context: ...e)             .transpose(1, 2)         )         key_layer = (             self.key(hidden_states)          ...

[View in documentation](modeling_beit.py_docs.md)

### `l_conv`

Occurrences: 2

Context: ..._channels[:-1]:  # skip the top layer             l_conv = BeitConvModule(in_channels, self.channels, kern...

[View in documentation](modeling_beit.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_beit.py_docs.md)

### `lateral_conv`

Occurrences: 2

Context: ...sor:         # build laterals         laterals = [lateral_conv(encoder_hidden_states[i]) for i, lateral_conv in ...

[View in documentation](modeling_beit.py_docs.md)

### `lateral_convs`

Occurrences: 3

Context: ...ng=1,         )         # FPN Module         self.lateral_convs = nn.ModuleList()         self.fpn_convs = nn.Mod...

[View in documentation](modeling_beit.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...() if output_attentions else None          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_beit.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...ore = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.drop_path = BeitDropPath(drop_path_...

[View in documentation](modeling_beit.py_docs.md)

### `layer_output`

Occurrences: 10

Context: ...norm is also applied after self-attention         layer_output = self.layernorm_after(hidden_states)          la...

[View in documentation](modeling_beit.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...       relative_position_bias = None              layer_outputs = layer_module(                 hidden_states,   ...

[View in documentation](modeling_beit.py_docs.md)

### `layer_scale_init_value`

Occurrences: 3

Context: ...fig.layer_norm_eps)          init_values = config.layer_scale_init_value         if init_values > 0:             self.lamb...

[View in documentation](modeling_beit.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...p_path_rate > 0.0 else nn.Identity()         self.layernorm_after = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_beit.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...    self.output = BeitOutput(config)         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_beit.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.lm_head = nn.Linear(config.hidden_size, config.vocab_size...

[View in documentation](modeling_beit.py_docs.md)

### `loss_fct`

Occurrences: 5

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()  # -100 index = padding toke...

[View in documentation](modeling_beit.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modeling_beit.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...refix = "beit"     input_modalities = "image"     main_input_name = "pixel_values"     supports_gradient_checkpoint...

[View in documentation](modeling_beit.py_docs.md)

### `main_loss`

Occurrences: 2

Context: ...x=self.config.semantic_loss_ignore_index)         main_loss = loss_fct(upsampled_logits, labels)         loss...

[View in documentation](modeling_beit.py_docs.md)

### `mask_token`

Occurrences: 5

Context: ...       if config.use_mask_token:             self.mask_token = nn.Parameter(torch.zeros(1, 1, config.hidden_si...

[View in documentation](modeling_beit.py_docs.md)

### `mask_tokens`

Occurrences: 4

Context: ...      if bool_masked_pos is not None:             mask_tokens = self.mask_token.expand(batch_size, seq_len, -1)...

[View in documentation](modeling_beit.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...s = self.lm_head(sequence_output[:, 1:])          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_beit.py_docs.md)

### `math`

Occurrences: 3

Context: ...rch BEiT model."""  import collections.abc import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_beit.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_beit.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BackboneOutput,     BaseModelOutput,...

[View in documentation](modeling_beit.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...dLMOutput,     SemanticSegmenterOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_beit.py_docs.md)

### `modeling_vit`

Occurrences: 1

Context: ..._prob)      # Copied from transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding     def in...

[View in documentation](modeling_beit.py_docs.md)

### `new_context_layer_shape`

Occurrences: 4

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_beit.py_docs.md)

### `new_height`

Occurrences: 5

Context: ... 1:]          dim = embeddings.shape[-1]          new_height = height // self.patch_size         new_width = w...

[View in documentation](modeling_beit.py_docs.md)

### `new_num_relative_distance`

Occurrences: 2

Context: ...ive_distance = self.num_relative_distance         new_num_relative_distance = new_height * new_width + 3          old_sub_tab...

[View in documentation](modeling_beit.py_docs.md)

### `new_relative_position_bias_table`

Occurrences: 2

Context: ...shape(new_num_relative_distance - 3, -1)          new_relative_position_bias_table = torch.cat(             [new_sub_table, old_rela...

[View in documentation](modeling_beit.py_docs.md)

### `new_sub_table`

Occurrences: 4

Context: ...idth, old_height, -1).permute(0, 3, 1, 2)         new_sub_table = nn.functional.interpolate(             old_sub_...

[View in documentation](modeling_beit.py_docs.md)

### `new_width`

Occurrences: 5

Context: ...   new_height = height // self.patch_size         new_width = width // self.patch_size          sqrt_num_posi...

[View in documentation](modeling_beit.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...n_index.*"]     _supports_sdpa = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_beit.py_docs.md)

### `num_attention_heads`

Occurrences: 15

Context: ...g = config         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_beit.py_docs.md)

### `num_channels`

Occurrences: 9

Context: ...class turns `pixel_values` of shape `(batch_size, num_channels, height, width)` into the initial     `hidden_sta...

[View in documentation](modeling_beit.py_docs.md)

### `num_convs`

Occurrences: 3

Context: ...channels = config.auxiliary_channels         self.num_convs = config.auxiliary_num_convs         self.concat_...

[View in documentation](modeling_beit.py_docs.md)

### `num_features`

Occurrences: 1

Context: ...     super()._init_backbone(config)          self.num_features = [config.hidden_size for _ in range(config.num_h...

[View in documentation](modeling_beit.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...n torch.linspace(0, config.drop_path_rate, config.num_hidden_layers, device="cpu")]         self.layer = nn.ModuleLis...

[View in documentation](modeling_beit.py_docs.md)

### `num_labels`

Occurrences: 20

Context: ...e:         super().__init__(config)          self.num_labels = config.num_labels         self.beit = BeitModel...

[View in documentation](modeling_beit.py_docs.md)

### `num_patches`

Occurrences: 13

Context: ....image_size, config.image_size)         )         num_patches = self.patch_embeddings.num_patches         if co...

[View in documentation](modeling_beit.py_docs.md)

### `num_patches_height`

Occurrences: 2

Context: ...ve_position_index.view(-1)]          # patch_size*num_patches_height, patch_size*num_patches_width, num_attention_head...

[View in documentation](modeling_beit.py_docs.md)

### `num_patches_width`

Occurrences: 2

Context: ...      # patch_size*num_patches_height, patch_size*num_patches_width, num_attention_heads         relative_position_bi...

[View in documentation](modeling_beit.py_docs.md)

### `num_positions`

Occurrences: 3

Context: ...    num_patches = embeddings.shape[1] - 1         num_positions = self.position_embeddings.shape[1] - 1          ...

[View in documentation](modeling_beit.py_docs.md)

### `num_relative_distance`

Occurrences: 7

Context: ...      self.window_size = window_size         self.num_relative_distance = (2 * window_size[0] - 1) * (2 * window_size[1] ...

[View in documentation](modeling_beit.py_docs.md)

### `old_height`

Occurrences: 2

Context: ...pport arbitrary window sizes.         """         old_height = 2 * self.window_size[0] - 1         old_width =...

[View in documentation](modeling_beit.py_docs.md)

### `old_num_relative_distance`

Occurrences: 3

Context: ...able = self.relative_position_bias_table          old_num_relative_distance = self.num_relative_distance         new_num_rela...

[View in documentation](modeling_beit.py_docs.md)

### `old_relative_position_bias_table`

Occurrences: 3

Context: ...      new_width = 2 * window_size[1] - 1          old_relative_position_bias_table = self.relative_position_bias_table          old_...

[View in documentation](modeling_beit.py_docs.md)

### `old_sub_table`

Occurrences: 4

Context: ...ve_distance = new_height * new_width + 3          old_sub_table = old_relative_position_bias_table[: old_num_rela...

[View in documentation](modeling_beit.py_docs.md)

### `old_width`

Occurrences: 2

Context: ... old_height = 2 * self.window_size[0] - 1         old_width = 2 * self.window_size[1] - 1          new_height...

[View in documentation](modeling_beit.py_docs.md)

### `out_channels`

Occurrences: 4

Context: ...(         self,         in_channels: int,         out_channels: int,         kernel_size: Union[int, tuple[int, ...

[View in documentation](modeling_beit.py_docs.md)

### `out_features`

Occurrences: 2

Context: ...       ...     "microsoft/beit-base-patch16-224", out_features=["stage1", "stage2", "stage3", "stage4"]         ...

[View in documentation](modeling_beit.py_docs.md)

### `out_indices`

Occurrences: 5

Context: ...False)          # FPNs         if len(self.config.out_indices) != 4:             raise ValueError(             ...

[View in documentation](modeling_beit.py_docs.md)

### `output_attentions`

Occurrences: 38

Context: ...elf,         hidden_states: torch.Tensor,         output_attentions: bool = False,         relative_position_bias: Op...

[View in documentation](modeling_beit.py_docs.md)

### `output_hidden_states`

Occurrences: 33

Context: ...         output_attentions: bool = False,         output_hidden_states: bool = False,         interpolate_pos_encoding: ...

[View in documentation](modeling_beit.py_docs.md)

### `patch_embeddings`

Occurrences: 7

Context: ...:             self.mask_token = None         self.patch_embeddings = BeitPatchEmbeddings(config)         self.patch_...

[View in documentation](modeling_beit.py_docs.md)

### `patch_height`

Occurrences: 6

Context: ..., width = pixel_values.shape         embeddings, (patch_height, patch_width) = self.patch_embeddings(pixel_value...

[View in documentation](modeling_beit.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...s_embed = self.position_embeddings[:, :1]         patch_pos_embed = self.position_embeddings[:, 1:]          dim = ...

[View in documentation](modeling_beit.py_docs.md)

### `patch_resolution`

Occurrences: 3

Context: ...       batch_size = pixel_values.shape[0]         patch_resolution = self.config.image_size // self.config.patch_siz...

[View in documentation](modeling_beit.py_docs.md)

### `patch_shape`

Occurrences: 5

Context: ...ze[1]) * (image_size[0] // patch_size[0])         patch_shape = (image_size[0] // patch_size[0], image_size[1] ...

[View in documentation](modeling_beit.py_docs.md)

### `patch_size`

Occurrences: 31

Context: ...ddings = BeitPatchEmbeddings(config)         self.patch_size = config.patch_size         self.image_size = (  ...

[View in documentation](modeling_beit.py_docs.md)

### `patch_tokens`

Occurrences: 2

Context: ...nal hidden states of the patch tokens             patch_tokens = hidden_states[:, 1:, :]             pooled_outp...

[View in documentation](modeling_beit.py_docs.md)

### `patch_width`

Occurrences: 6

Context: ...l_values.shape         embeddings, (patch_height, patch_width) = self.patch_embeddings(pixel_values)         ba...

[View in documentation](modeling_beit.py_docs.md)

### `pixel_values`

Occurrences: 25

Context: ...), dim=1)      def forward(         self,         pixel_values: torch.Tensor,         bool_masked_pos: Optional[...

[View in documentation](modeling_beit.py_docs.md)

### `pool_scale`

Occurrences: 5

Context: ...idPoolingBlock(nn.Module):     def __init__(self, pool_scale: int, in_channels: int, channels: int) -> None:  ...

[View in documentation](modeling_beit.py_docs.md)

### `pool_scales`

Occurrences: 9

Context: ...g Module (PPM) used in PSPNet.      Args:         pool_scales (tuple[int]): Pooling scales used in Pooling Pyra...

[View in documentation](modeling_beit.py_docs.md)

### `pooled_output`

Occurrences: 9

Context: ..._output = self.layernorm(sequence_output)         pooled_output = self.pooler(sequence_output) if self.pooler is ...

[View in documentation](modeling_beit.py_docs.md)

### `pooler_output`

Occurrences: 3

Context: ...Pooling(BaseModelOutputWithPooling):     r"""     pooler_output (`torch.FloatTensor` of shape `(batch_size, hidde...

[View in documentation](modeling_beit.py_docs.md)

### `position_embeddings`

Occurrences: 9

Context: ...se_absolute_position_embeddings:             self.position_embeddings = nn.Parameter(torch.zeros(1, num_patches + 1, co...

[View in documentation](modeling_beit.py_docs.md)

### `post_init`

Occurrences: 5

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_beit.py_docs.md)

### `ppm_out`

Occurrences: 2

Context: ... = []         for ppm in self.blocks:             ppm_out = ppm(x)             upsampled_ppm_out = nn.funct...

[View in documentation](modeling_beit.py_docs.md)

### `ppm_outs`

Occurrences: 3

Context: ..., x: torch.Tensor) -> list[torch.Tensor]:         ppm_outs = []         for ppm in self.blocks:             ...

[View in documentation](modeling_beit.py_docs.md)

### `prediction_scores`

Occurrences: 4

Context: ..._output = self.layernorm(sequence_output)         prediction_scores = self.lm_head(sequence_output[:, 1:])          m...

[View in documentation](modeling_beit.py_docs.md)

### `prev_shape`

Occurrences: 2

Context: ...nge(used_backbone_levels - 1, 0, -1):             prev_shape = laterals[i - 1].shape[2:]             laterals[...

[View in documentation](modeling_beit.py_docs.md)

### `psp_forward`

Occurrences: 2

Context: ...size=3,             padding=1,         )      def psp_forward(self, inputs):         x = inputs[-1]         psp...

[View in documentation](modeling_beit.py_docs.md)

### `psp_modules`

Occurrences: 2

Context: ...kernel_size=1)          # PSP Module         self.psp_modules = BeitPyramidPoolingModule(             self.pool...

[View in documentation](modeling_beit.py_docs.md)

### `psp_outs`

Occurrences: 5

Context: ...ard(self, inputs):         x = inputs[-1]         psp_outs = [x]         psp_outs.extend(self.psp_modules(x)...

[View in documentation](modeling_beit.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import compile_compatible_method_lru_cache from ....

[View in documentation](modeling_beit.py_docs.md)

### `query_layer`

Occurrences: 4

Context: ...size, seq_length, _ = hidden_states.shape         query_layer = (             self.query(hidden_states)        ...

[View in documentation](modeling_beit.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_beit.py_docs.md)

### `relative_coords`

Occurrences: 8

Context: ...en = torch.flatten(coords, 1)  # 2, Wh*Ww         relative_coords = coords_flatten[:, :, None] - coords_flatten[:, ...

[View in documentation](modeling_beit.py_docs.md)

### `relative_position_bias`

Occurrences: 29

Context: ...self.has_relative_position_bias:             self.relative_position_bias = BeitRelativePositionBias(config, window_size=wi...

[View in documentation](modeling_beit.py_docs.md)

### `relative_position_bias_table`

Occurrences: 3

Context: ... - 1) * (2 * window_size[1] - 1) + 3         self.relative_position_bias_table = nn.Parameter(             torch.zeros(self.num_...

[View in documentation](modeling_beit.py_docs.md)

### `relative_position_index`

Occurrences: 9

Context: ...coords[:, :, 0] *= 2 * window_size[1] - 1         relative_position_index = torch.zeros(size=(window_area + 1,) * 2, dtype=...

[View in documentation](modeling_beit.py_docs.md)

### `requests`

Occurrences: 6

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_beit.py_docs.md)

### `requires_grad`

Occurrences: 2

Context: ...ter(init_values * torch.ones(config.hidden_size), requires_grad=True)             self.lambda_2 = nn.Parameter(in...

[View in documentation](modeling_beit.py_docs.md)

### `reshape_hidden_states`

Occurrences: 1

Context: ...self.out_features:                 if self.config.reshape_hidden_states:                     hidden_state = hidden_state[...

[View in documentation](modeling_beit.py_docs.md)

### `return_dict`

Occurrences: 40

Context: ...lution: Optional[tuple[int, int]] = None,         return_dict: bool = True,     ) -> Union[tuple, BaseModelOutp...

[View in documentation](modeling_beit.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ... >>> pixel_values = image_processor(images=image, return_tensors="pt").pixel_values         >>> # create random bo...

[View in documentation](modeling_beit.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...size)         context_layer = torch.nn.functional.scaled_dot_product_attention(             query_layer,             key_layer, ...

[View in documentation](modeling_beit.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...sor], tuple[torch.Tensor, torch.Tensor]]:         self_attention_outputs = self.attention(             self.layernorm_befo...

[View in documentation](modeling_beit.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...sor], tuple[torch.Tensor, torch.Tensor]]:         self_outputs = self.attention(             hidden_states, outp...

[View in documentation](modeling_beit.py_docs.md)

### `semantic_loss_ignore_index`

Occurrences: 1

Context: ...s_fct = CrossEntropyLoss(ignore_index=self.config.semantic_loss_ignore_index)         main_loss = loss_fct(upsampled_logits, l...

[View in documentation](modeling_beit.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...atch_embeddings(pixel_values)         batch_size, seq_len, _ = embeddings.size()          if bool_masked_po...

[View in documentation](modeling_beit.py_docs.md)

### `seq_len_dim`

Occurrences: 1

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = BeitAttention(config...

[View in documentation](modeling_beit.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...states` (patch embeddings) of shape `(batch_size, seq_length, hidden_size)` to be consumed by a     Transforme...

[View in documentation](modeling_beit.py_docs.md)

### `sequence_output`

Occurrences: 11

Context: ...oding=interpolate_pos_encoding,         )         sequence_output = encoder_outputs[0]         sequence_output = se...

[View in documentation](modeling_beit.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...    new_width = width // self.patch_size          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_beit.py_docs.md)

### `stage_names`

Occurrences: 1

Context: ... = ()         for stage, hidden_state in zip(self.stage_names, hidden_states):             if stage in self.out...

[View in documentation](modeling_beit.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ... "image"     main_input_name = "pixel_values"     supports_gradient_checkpointing = True     _no_split_modules = ["BeitLayer"]     ...

[View in documentation](modeling_beit.py_docs.md)

### `torch`

Occurrences: 100

Context: ...aclass from typing import Optional, Union  import torch from torch import Tensor, nn from torch.nn import...

[View in documentation](modeling_beit.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...n  import torch from torch import Tensor, nn from torch.nn import CrossEntropyLoss  from ... import initiali...

[View in documentation](modeling_beit.py_docs.md)

### `torch_int`

Occurrences: 4

Context: ...che from ...utils import auto_docstring, logging, torch_int from ...utils.backbone_utils import BackboneMixin...

[View in documentation](modeling_beit.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ut(config.hidden_dropout_prob)      # Copied from transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate...

[View in documentation](modeling_beit.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding`

Occurrences: 1

Context: ...ut(config.hidden_dropout_prob)      # Copied from transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding     def interpolate_pos_encoding(self, embeddings...

[View in documentation](modeling_beit.py_docs.md)

### `turns`

Occurrences: 1

Context: ...atchEmbeddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channel...

[View in documentation](modeling_beit.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...ens             w = bool_masked_pos.unsqueeze(-1).type_as(mask_tokens)             embeddings = embeddings ...

[View in documentation](modeling_beit.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_beit.py_docs.md)

### `upsampled_auxiliary_logits`

Occurrences: 2

Context: ...     if auxiliary_logits is not None:             upsampled_auxiliary_logits = nn.functional.interpolate(                 auxi...

[View in documentation](modeling_beit.py_docs.md)

### `upsampled_logits`

Occurrences: 2

Context: ...ample logits to the images' original size         upsampled_logits = nn.functional.interpolate(             logits, ...

[View in documentation](modeling_beit.py_docs.md)

### `upsampled_ppm_out`

Occurrences: 2

Context: ....blocks:             ppm_out = ppm(x)             upsampled_ppm_out = nn.functional.interpolate(                 ppm_...

[View in documentation](modeling_beit.py_docs.md)

### `use_absolute_position_embeddings`

Occurrences: 1

Context: ...lf.patch_embeddings.num_patches         if config.use_absolute_position_embeddings:             self.position_embeddings = nn.Parame...

[View in documentation](modeling_beit.py_docs.md)

### `use_auxiliary_head`

Occurrences: 1

Context: ...lf.auxiliary_head = BeitFCNHead(config) if config.use_auxiliary_head else None          # Initialize weights and apply...

[View in documentation](modeling_beit.py_docs.md)

### `use_mask_token`

Occurrences: 1

Context: ...eros(1, 1, config.hidden_size))         if config.use_mask_token:             self.mask_token = nn.Parameter(torch...

[View in documentation](modeling_beit.py_docs.md)

### `use_mean_pooling`

Occurrences: 3

Context: ... (excluding the *[CLS]* token) if         *config.use_mean_pooling* is set to True. If set to False, then the final ...

[View in documentation](modeling_beit.py_docs.md)

### `use_relative_position_bias`

Occurrences: 1

Context: ...                window_size=window_size if config.use_relative_position_bias else None,                     drop_path_rate=dpr...

[View in documentation](modeling_beit.py_docs.md)

### `use_return_dict`

Occurrences: 5

Context: ..._dict if return_dict is not None else self.config.use_return_dict          embedding_output, _ = self.embeddings(pi...

[View in documentation](modeling_beit.py_docs.md)

### `use_shared_relative_position_bias`

Occurrences: 1

Context: ...         self.has_relative_position_bias = config.use_shared_relative_position_bias         if self.has_relative_position_bias:      ...

[View in documentation](modeling_beit.py_docs.md)

### `used_backbone_levels`

Occurrences: 4

Context: ...n_states))          # build top-down path         used_backbone_levels = len(laterals)         for i in range(used_backb...

[View in documentation](modeling_beit.py_docs.md)

### `value_layer`

Occurrences: 4

Context: ...e)             .transpose(1, 2)         )         value_layer = (             self.value(hidden_states)        ...

[View in documentation](modeling_beit.py_docs.md)

### `vision_transformer`

Occurrences: 3

Context: ...tman/pytorch-image-models/blob/master/timm/models/vision_transformer.py class BeitEmbeddings(nn.Module):     """     C...

[View in documentation](modeling_beit.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...lf.lm_head = nn.Linear(config.hidden_size, config.vocab_size)          # Initialize weights and apply final pr...

[View in documentation](modeling_beit.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...         if output_attentions:             logger.warning_once(                 f"{self.__class__.__name__} does...

[View in documentation](modeling_beit.py_docs.md)

### `window_area`

Occurrences: 2

Context: ...on index for each token inside the window         window_area = window_size[0] * window_size[1]         grid = ...

[View in documentation](modeling_beit.py_docs.md)

### `window_size`

Occurrences: 48

Context: ...dule):     def __init__(self, config: BeitConfig, window_size: Optional[tuple] = None) -> None:         super()...

[View in documentation](modeling_beit.py_docs.md)

