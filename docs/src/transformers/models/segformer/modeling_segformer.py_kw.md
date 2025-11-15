# Keywords: modeling_segformer.py

**File**: `src/transformers/models/segformer/modeling_segformer.py`
**Keywords extracted**: 157

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...oss, CrossEntropyLoss  from ...activations import ACT2FN from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_segformer.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoImageProcessor, SegformerForSemanticSegmentation         >>> fro...

[View in documentation](modeling_segformer.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss  from ...activations import ACT...

[View in documentation](modeling_segformer.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...ons import ACT2FN from ...modeling_outputs import BaseModelOutput, ImageClassifierOutput, SemanticSegmenterOutput f...

[View in documentation](modeling_segformer.py_docs.md)

### `CityScapes`

Occurrences: 1

Context: ...th an all-MLP decode head on top e.g. for ADE20k, CityScapes.     """ ) class SegformerForSemanticSegmentation...

[View in documentation](modeling_segformer.py_docs.md)

### `ConvModule`

Occurrences: 1

Context: ...)          # the following 3 layers implement the ConvModule of the original implementation         self.linea...

[View in documentation](modeling_segformer.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_segformer.py_docs.md)

### `ConvNext`

Occurrences: 1

Context: ....convnext.modeling_convnext.ConvNextDropPath with ConvNext->Segformer class SegformerDropPath(nn.Module):   ...

[View in documentation](modeling_segformer.py_docs.md)

### `ConvNextDropPath`

Occurrences: 1

Context: ...om transformers.models.convnext.modeling_convnext.ConvNextDropPath with ConvNext->Segformer class SegformerDropPath(...

[View in documentation](modeling_segformer.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss  from ...activations import ACT2FN from ...modeli...

[View in documentation](modeling_segformer.py_docs.md)

### `FloatTensor`

Occurrences: 15

Context: ...ification models.      Args:         loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `labe...

[View in documentation](modeling_segformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 NVIDIA The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_segformer.py_docs.md)

### `Image`

Occurrences: 2

Context: ...rSemanticSegmentation         >>> from PIL import Image         >>> import requests          >>> image_pr...

[View in documentation](modeling_segformer.py_docs.md)

### `ImageClassifierOutput`

Occurrences: 2

Context: ... from ...modeling_outputs import BaseModelOutput, ImageClassifierOutput, SemanticSegmenterOutput from ...modeling_utils i...

[View in documentation](modeling_segformer.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...r on top of the final hidden     states) e.g. for ImageNet.     """ ) class SegformerForImageClassification(...

[View in documentation](modeling_segformer.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...ize // 2,         )          self.layer_norm = nn.LayerNorm(hidden_size)      def forward(self, pixel_values)...

[View in documentation](modeling_segformer.py_docs.md)

### `LongTensor`

Occurrences: 4

Context: ...oatTensor] = None,         labels: Optional[torch.LongTensor] = None,         output_attentions: Optional[bool...

[View in documentation](modeling_segformer.py_docs.md)

### `ModuleList`

Occurrences: 5

Context: ...             )         self.patch_embeddings = nn.ModuleList(embeddings)          # Transformer blocks        ...

[View in documentation](modeling_segformer.py_docs.md)

### `Optional`

Occurrences: 21

Context: ...gFormer model."""  import math from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_segformer.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...nticSegmenterOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_segformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch SegFormer model."""  import math from typing impo...

[View in documentation](modeling_segformer.py_docs.md)

### `SegFormer`

Occurrences: 4

Context: ...s and # limitations under the License. """PyTorch SegFormer model."""  import math from typing import Optiona...

[View in documentation](modeling_segformer.py_docs.md)

### `SegFormerImageClassifierOutput`

Occurrences: 3

Context: ...g   logger = logging.get_logger(__name__)   class SegFormerImageClassifierOutput(ImageClassifierOutput):     """     Base class fo...

[View in documentation](modeling_segformer.py_docs.md)

### `SegformerAttention`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class SegformerAttention(nn.Module):     def __init__(self, config, hidden...

[View in documentation](modeling_segformer.py_docs.md)

### `SegformerConfig`

Occurrences: 3

Context: ...ing, logging from .configuration_segformer import SegformerConfig   logger = logging.get_logger(__name__)   class S...

[View in documentation](modeling_segformer.py_docs.md)

### `SegformerDWConv`

Occurrences: 2

Context: ... if we output them         return outputs   class SegformerDWConv(nn.Module):     def __init__(self, dim=768):     ...

[View in documentation](modeling_segformer.py_docs.md)

### `SegformerDecodeHead`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class SegformerDecodeHead(SegformerPreTrainedModel):     def __init__(self,...

[View in documentation](modeling_segformer.py_docs.md)

### `SegformerDropPath`

Occurrences: 2

Context: ...t.ConvNextDropPath with ConvNext->Segformer class SegformerDropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_segformer.py_docs.md)

### `SegformerEfficientSelfAttention`

Occurrences: 2

Context: ...         return embeddings, height, width   class SegformerEfficientSelfAttention(nn.Module):     """SegFormer's efficient self-att...

[View in documentation](modeling_segformer.py_docs.md)

### `SegformerEncoder`

Occurrences: 2

Context: ...utput,) + outputs          return outputs   class SegformerEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_segformer.py_docs.md)

### `SegformerForImageClassification`

Occurrences: 2

Context: ...en     states) e.g. for ImageNet.     """ ) class SegformerForImageClassification(SegformerPreTrainedModel):     def __init__(self,...

[View in documentation](modeling_segformer.py_docs.md)

### `SegformerForSemanticSegmentation`

Occurrences: 4

Context: ... top e.g. for ADE20k, CityScapes.     """ ) class SegformerForSemanticSegmentation(SegformerPreTrainedModel):     def __init__(self,...

[View in documentation](modeling_segformer.py_docs.md)

### `SegformerLayer`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class SegformerLayer(nn.Module):     """This corresponds to the Block ...

[View in documentation](modeling_segformer.py_docs.md)

### `SegformerMLP`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class SegformerMLP(nn.Module):     """     Linear Embedding.     """...

[View in documentation](modeling_segformer.py_docs.md)

### `SegformerMixFFN`

Occurrences: 2

Context: ...spose(1, 2)          return hidden_states   class SegformerMixFFN(nn.Module):     def __init__(self, config, in_fea...

[View in documentation](modeling_segformer.py_docs.md)

### `SegformerModel`

Occurrences: 4

Context: ...nput_modalities = "image"   @auto_docstring class SegformerModel(SegformerPreTrainedModel):     def __init__(self,...

[View in documentation](modeling_segformer.py_docs.md)

### `SegformerOverlapPatchEmbeddings`

Occurrences: 2

Context: ...str:         return f"p={self.drop_prob}"   class SegformerOverlapPatchEmbeddings(nn.Module):     """Construct the overlapping patc...

[View in documentation](modeling_segformer.py_docs.md)

### `SegformerPreTrainedModel`

Occurrences: 6

Context: ...elf_attentions,         )   @auto_docstring class SegformerPreTrainedModel(PreTrainedModel):     config: SegformerConfig    ...

[View in documentation](modeling_segformer.py_docs.md)

### `SegformerSelfOutput`

Occurrences: 2

Context: ... (context_layer,)          return outputs   class SegformerSelfOutput(nn.Module):     def __init__(self, config, hidden...

[View in documentation](modeling_segformer.py_docs.md)

### `SemanticSegmenterOutput`

Occurrences: 3

Context: ...ts import BaseModelOutput, ImageClassifierOutput, SemanticSegmenterOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_segformer.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...egression if config.num_labels==1) scores (before SoftMax).         hidden_states (`tuple(torch.FloatTensor...

[View in documentation](modeling_segformer.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ... self.num_attention_heads != 0:             raise ValueError(                 f"The hidden size ({self.hidden_...

[View in documentation](modeling_segformer.py_docs.md)

### `__init__`

Occurrences: 28

Context: ...ied in main path of residual blocks)."""      def __init__(self, drop_prob: Optional[float] = None) -> None:...

[View in documentation](modeling_segformer.py_docs.md)

### `align_corners`

Occurrences: 2

Context: ...der_hidden_states[0].size()[2:], mode="bilinear", align_corners=False             )             all_hidden_states...

[View in documentation](modeling_segformer.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...den_size / self.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_segformer.py_docs.md)

### `all_hidden_states`

Occurrences: 8

Context: ...,     ) -> Union[tuple, BaseModelOutput]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_segformer.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          batc...

[View in documentation](modeling_segformer.py_docs.md)

### `attention_head_size`

Occurrences: 6

Context: ...um_attention_heads})"             )          self.attention_head_size = int(self.hidden_size / self.num_attention_heads...

[View in documentation](modeling_segformer.py_docs.md)

### `attention_output`

Occurrences: 6

Context: ...tates, height, width, output_attentions)          attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_segformer.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_segformer.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)          self.sr_ratio = sequence_reduction_rati...

[View in documentation](modeling_segformer.py_docs.md)

### `attention_scores`

Occurrences: 4

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_segformer.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from .configuration_segformer import Seg...

[View in documentation](modeling_segformer.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...PreTrainedModel):     config: SegformerConfig     base_model_prefix = "segformer"     main_input_name = "pixel_values...

[View in documentation](modeling_segformer.py_docs.md)

### `batch_norm`

Occurrences: 2

Context: ...1,             bias=False,         )         self.batch_norm = nn.BatchNorm2d(config.decoder_hidden_size)     ...

[View in documentation](modeling_segformer.py_docs.md)

### `batch_size`

Occurrences: 32

Context: ...s.         logits (`torch.FloatTensor` of shape `(batch_size, config.num_labels)`):             Classification...

[View in documentation](modeling_segformer.py_docs.md)

### `block_layer`

Occurrences: 2

Context: ..., self.layer_norm)):             embedding_layer, block_layer, norm_layer = x             # first, obtain patch...

[View in documentation](modeling_segformer.py_docs.md)

### `classifier_dropout_prob`

Occurrences: 1

Context: ....ReLU()          self.dropout = nn.Dropout(config.classifier_dropout_prob)         self.classifier = nn.Conv2d(config.decod...

[View in documentation](modeling_segformer.py_docs.md)

### `configuration_segformer`

Occurrences: 1

Context: ...rom ...utils import auto_docstring, logging from .configuration_segformer import SegformerConfig   logger = logging.get_log...

[View in documentation](modeling_segformer.py_docs.md)

### `context_layer`

Occurrences: 8

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_segformer.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...puts.attentions,         )   @auto_docstring(     custom_intro="""     SegFormer Model transformer with an image...

[View in documentation](modeling_segformer.py_docs.md)

### `decode_head`

Occurrences: 2

Context: ...f.segformer = SegformerModel(config)         self.decode_head = SegformerDecodeHead(config)          # Initiali...

[View in documentation](modeling_segformer.py_docs.md)

### `decoder_hidden_size`

Occurrences: 6

Context: ...)         self.proj = nn.Linear(input_dim, config.decoder_hidden_size)      def forward(self, hidden_states: torch.Tens...

[View in documentation](modeling_segformer.py_docs.md)

### `drop_path`

Occurrences: 10

Context: ...opied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_segformer.py_docs.md)

### `drop_path_decays`

Occurrences: 2

Context: ...ig          # stochastic depth decay rule         drop_path_decays = [             x.item() for x in torch.linspace(...

[View in documentation](modeling_segformer.py_docs.md)

### `drop_path_rate`

Occurrences: 1

Context: ...       x.item() for x in torch.linspace(0, config.drop_path_rate, sum(config.depths), device="cpu")         ]     ...

[View in documentation](modeling_segformer.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...beit.drop_path def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_segformer.py_docs.md)

### `embedding_layer`

Occurrences: 2

Context: ...dings, self.block, self.layer_norm)):             embedding_layer, block_layer, norm_layer = x             # first,...

[View in documentation](modeling_segformer.py_docs.md)

### `encoder_hidden_state`

Occurrences: 16

Context: ...pe[0]          all_hidden_states = ()         for encoder_hidden_state, mlp in zip(encoder_hidden_states, self.linear_c)...

[View in documentation](modeling_segformer.py_docs.md)

### `encoder_hidden_states`

Occurrences: 6

Context: ...      self.config = config      def forward(self, encoder_hidden_states: torch.FloatTensor) -> torch.Tensor:         batc...

[View in documentation](modeling_segformer.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...ot None else self.config.use_return_dict          encoder_outputs = self.encoder(             pixel_values,        ...

[View in documentation](modeling_segformer.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_segformer.py_docs.md)

### `forward`

Occurrences: 14

Context: ...t__()         self.drop_prob = drop_prob      def forward(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modeling_segformer.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("nvidia/segformer-b0-finetuned-ade-512-512")     ...

[View in documentation](modeling_segformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...gformer import SegformerConfig   logger = logging.get_logger(__name__)   class SegFormerImageClassifierOutput(...

[View in documentation](modeling_segformer.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...onv(hidden_features)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_segformer.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 2

Context: ...en_size)         self.dropout = nn.Dropout(config.hidden_dropout_prob)      def forward(self, hidden_states, input_tens...

[View in documentation](modeling_segformer.py_docs.md)

### `hidden_features`

Occurrences: 5

Context: ...ule):     def __init__(self, config, in_features, hidden_features=None, out_features=None):         super().__init_...

[View in documentation](modeling_segformer.py_docs.md)

### `hidden_size`

Occurrences: 33

Context: ... __init__(self, patch_size, stride, num_channels, hidden_size):         super().__init__()         self.proj = ...

[View in documentation](modeling_segformer.py_docs.md)

### `hidden_sizes`

Occurrences: 7

Context: ...hannels=config.num_channels if i == 0 else config.hidden_sizes[i - 1],                     hidden_size=config.hi...

[View in documentation](modeling_segformer.py_docs.md)

### `hidden_states`

Occurrences: 90

Context: ...g.num_labels==1) scores (before SoftMax).         hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_segformer.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ... > 1:                 loss_fct = CrossEntropyLoss(ignore_index=self.config.semantic_loss_ignore_index)          ...

[View in documentation](modeling_segformer.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...rt Image         >>> import requests          >>> image_processor = AutoImageProcessor.from_pretrained("nvidia/segf...

[View in documentation](modeling_segformer.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...        self.linear_fuse = nn.Conv2d(             in_channels=config.decoder_hidden_size * config.num_encoder_b...

[View in documentation](modeling_segformer.py_docs.md)

### `in_features`

Occurrences: 4

Context: ...MixFFN(nn.Module):     def __init__(self, config, in_features, hidden_features=None, out_features=None):       ...

[View in documentation](modeling_segformer.py_docs.md)

### `input_dim`

Occurrences: 3

Context: ...      def __init__(self, config: SegformerConfig, input_dim):         super().__init__()         self.proj = ...

[View in documentation](modeling_segformer.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...gformer"     main_input_name = "pixel_values"     input_modalities = "image"   @auto_docstring class SegformerModel(...

[View in documentation](modeling_segformer.py_docs.md)

### `input_tensor`

Occurrences: 1

Context: ...opout_prob)      def forward(self, hidden_states, input_tensor):         hidden_states = self.dense(hidden_state...

[View in documentation](modeling_segformer.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_segformer.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_segformer.py_docs.md)

### `kernel_size`

Occurrences: 4

Context: ...um_channels,             hidden_size,             kernel_size=patch_size,             stride=stride,           ...

[View in documentation](modeling_segformer.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ..._states = self.layer_norm(hidden_states)          key_layer = (             self.key(hidden_states)          ...

[View in documentation](modeling_segformer.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_segformer.py_docs.md)

### `layer_norm`

Occurrences: 6

Context: ... padding=patch_size // 2,         )          self.layer_norm = nn.LayerNorm(hidden_size)      def forward(self...

[View in documentation](modeling_segformer.py_docs.md)

### `layer_output`

Occurrences: 2

Context: ...  mlp_output = self.drop_path(mlp_output)         layer_output = mlp_output + hidden_states          outputs = (...

[View in documentation](modeling_segformer.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...i, blk in enumerate(block_layer):                 layer_outputs = blk(hidden_states, height, width, output_attent...

[View in documentation](modeling_segformer.py_docs.md)

### `linear_c`

Occurrences: 2

Context: ...zes[i])             mlps.append(mlp)         self.linear_c = nn.ModuleList(mlps)          # the following 3 ...

[View in documentation](modeling_segformer.py_docs.md)

### `linear_fuse`

Occurrences: 2

Context: ...odule of the original implementation         self.linear_fuse = nn.Conv2d(             in_channels=config.decod...

[View in documentation](modeling_segformer.py_docs.md)

### `loss_fct`

Occurrences: 4

Context: ...   if self.config.num_labels > 1:                 loss_fct = CrossEntropyLoss(ignore_index=self.config.seman...

[View in documentation](modeling_segformer.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modeling_segformer.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...merConfig     base_model_prefix = "segformer"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_segformer.py_docs.md)

### `math`

Occurrences: 3

Context: ...e License. """PyTorch SegFormer model."""  import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_segformer.py_docs.md)

### `mlp_hidden_size`

Occurrences: 2

Context: ....layer_norm_2 = nn.LayerNorm(hidden_size)         mlp_hidden_size = int(hidden_size * mlp_ratio)         self.mlp =...

[View in documentation](modeling_segformer.py_docs.md)

### `mlp_output`

Occurrences: 4

Context: ...tates = attention_output + hidden_states          mlp_output = self.mlp(self.layer_norm_2(hidden_states), heig...

[View in documentation](modeling_segformer.py_docs.md)

### `mlp_ratio`

Occurrences: 3

Context: ...ntion_heads, drop_path, sequence_reduction_ratio, mlp_ratio):         super().__init__()         self.layer_n...

[View in documentation](modeling_segformer.py_docs.md)

### `mlp_ratios`

Occurrences: 1

Context: ...tios[i],                         mlp_ratio=config.mlp_ratios[i],                     )                 )      ...

[View in documentation](modeling_segformer.py_docs.md)

### `modeling_beit`

Occurrences: 1

Context: ...] = None   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop...

[View in documentation](modeling_segformer.py_docs.md)

### `modeling_convnext`

Occurrences: 1

Context: ...tput   # Copied from transformers.models.convnext.modeling_convnext.ConvNextDropPath with ConvNext->Segformer class S...

[View in documentation](modeling_segformer.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...pyLoss  from ...activations import ACT2FN from ...modeling_outputs import BaseModelOutput, ImageClassifierOutput, Se...

[View in documentation](modeling_segformer.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ClassifierOutput, SemanticSegmenterOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_segformer.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_segformer.py_docs.md)

### `norm_layer`

Occurrences: 2

Context: ...norm)):             embedding_layer, block_layer, norm_layer = x             # first, obtain patch embeddings ...

[View in documentation](modeling_segformer.py_docs.md)

### `num_attention_heads`

Occurrences: 18

Context: ...."""      def __init__(self, config, hidden_size, num_attention_heads, sequence_reduction_ratio):         super().__ini...

[View in documentation](modeling_segformer.py_docs.md)

### `num_channels`

Occurrences: 18

Context: ... the output of each stage) of shape `(batch_size, num_channels, height, width)`. Hidden-states (also            ...

[View in documentation](modeling_segformer.py_docs.md)

### `num_encoder_blocks`

Occurrences: 5

Context: ...    embeddings = []         for i in range(config.num_encoder_blocks):             embeddings.append(                 ...

[View in documentation](modeling_segformer.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...nsor` (one for each layer) of shape `(batch_size, num_heads, patch_size,             sequence_length)`.      ...

[View in documentation](modeling_segformer.py_docs.md)

### `num_labels`

Occurrences: 18

Context: ...          Classification (or regression if config.num_labels==1) loss.         logits (`torch.FloatTensor` of ...

[View in documentation](modeling_segformer.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...den_size * config.num_encoder_blocks,             out_channels=config.decoder_hidden_size,             kernel_si...

[View in documentation](modeling_segformer.py_docs.md)

### `out_features`

Occurrences: 4

Context: ...(self, config, in_features, hidden_features=None, out_features=None):         super().__init__()         out_fea...

[View in documentation](modeling_segformer.py_docs.md)

### `output_attentions`

Occurrences: 26

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_attentions=True` is passed or when `config.output_attentions...

[View in documentation](modeling_segformer.py_docs.md)

### `output_hidden_states`

Occurrences: 23

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modeling_segformer.py_docs.md)

### `patch_embeddings`

Occurrences: 4

Context: ...[i],                 )             )         self.patch_embeddings = nn.ModuleList(embeddings)          # Transforme...

[View in documentation](modeling_segformer.py_docs.md)

### `patch_size`

Occurrences: 5

Context: ...for each layer) of shape `(batch_size, num_heads, patch_size,             sequence_length)`.              Atte...

[View in documentation](modeling_segformer.py_docs.md)

### `patch_sizes`

Occurrences: 1

Context: ...Embeddings(                     patch_size=config.patch_sizes[i],                     stride=config.strides[i],...

[View in documentation](modeling_segformer.py_docs.md)

### `pixel_values`

Occurrences: 12

Context: ... nn.LayerNorm(hidden_size)      def forward(self, pixel_values):         embeddings = self.proj(pixel_values)   ...

[View in documentation](modeling_segformer.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_segformer.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...size, seq_length, _ = hidden_states.shape         query_layer = (             self.query(hidden_states)        ...

[View in documentation](modeling_segformer.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_segformer.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests          >>> image_processor = AutoImageProcessor...

[View in documentation](modeling_segformer.py_docs.md)

### `reshape_last_stage`

Occurrences: 3

Context: ...== len(self.patch_embeddings) - 1 and self.config.reshape_last_stage             ):                 hidden_states = hi...

[View in documentation](modeling_segformer.py_docs.md)

### `return_dict`

Occurrences: 24

Context: ...ut_hidden_states: Optional[bool] = False,         return_dict: Optional[bool] = True,     ) -> Union[tuple, Bas...

[View in documentation](modeling_segformer.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...       >>> inputs = image_processor(images=image, return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modeling_segformer.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ... height, width, output_attentions=False):         self_attention_outputs = self.attention(             self.layer_norm_1(h...

[View in documentation](modeling_segformer.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ... height, width, output_attentions=False):         self_outputs = self.self(hidden_states, height, width, output_...

[View in documentation](modeling_segformer.py_docs.md)

### `semantic_loss_ignore_index`

Occurrences: 2

Context: ...s_fct = CrossEntropyLoss(ignore_index=self.config.semantic_loss_ignore_index)                 loss = loss_fct(upsampled_logits...

[View in documentation](modeling_segformer.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...    if self.sr_ratio > 1:             batch_size, seq_len, num_channels = hidden_states.shape             #...

[View in documentation](modeling_segformer.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...tput_attentions=False,     ):         batch_size, seq_length, _ = hidden_states.shape         query_layer = ( ...

[View in documentation](modeling_segformer.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ... `(batch_size, num_heads, patch_size,             sequence_length)`.              Attentions weights after the atte...

[View in documentation](modeling_segformer.py_docs.md)

### `sequence_output`

Occurrences: 12

Context: ...       return_dict=return_dict,         )         sequence_output = encoder_outputs[0]          if not return_dict:...

[View in documentation](modeling_segformer.py_docs.md)

### `sequence_reduction_ratio`

Occurrences: 12

Context: ..._(self, config, hidden_size, num_attention_heads, sequence_reduction_ratio):         super().__init__()         self.hidden_...

[View in documentation](modeling_segformer.py_docs.md)

### `sr_ratio`

Occurrences: 2

Context: ...onfig.attention_probs_dropout_prob)          self.sr_ratio = sequence_reduction_ratio         if sequence_re...

[View in documentation](modeling_segformer.py_docs.md)

### `sr_ratios`

Occurrences: 1

Context: ...                  sequence_reduction_ratio=config.sr_ratios[i],                         mlp_ratio=config.mlp_...

[View in documentation](modeling_segformer.py_docs.md)

### `torch`

Occurrences: 33

Context: ...t math from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_segformer.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss  from ...

[View in documentation](modeling_segformer.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...[tuple[torch.FloatTensor]] = None   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path...

[View in documentation](modeling_segformer.py_docs.md)

### `transformers.models.beit.modeling_beit.drop_path`

Occurrences: 1

Context: ...[tuple[torch.FloatTensor]] = None   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_segformer.py_docs.md)

### `transformers.models.convnext.modeling_convnext.ConvNextDropPath`

Occurrences: 1

Context: ...* random_tensor     return output   # Copied from transformers.models.convnext.modeling_convnext.ConvNextDropPath with ConvNext->Segformer class SegformerDropPath(...

[View in documentation](modeling_segformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ... """PyTorch SegFormer model."""  import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_segformer.py_docs.md)

### `upsampled_logits`

Occurrences: 3

Context: ...e logits to the images' original size             upsampled_logits = nn.functional.interpolate(                 logi...

[View in documentation](modeling_segformer.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          encoder_outputs = self.encoder(         ...

[View in documentation](modeling_segformer.py_docs.md)

### `valid_mask`

Occurrences: 2

Context: ...elif self.config.num_labels == 1:                 valid_mask = ((labels >= 0) & (labels != self.config.semanti...

[View in documentation](modeling_segformer.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...e)             .transpose(1, 2)         )         value_layer = (             self.value(hidden_states)        ...

[View in documentation](modeling_segformer.py_docs.md)

