# Keywords: modeling_glpn.py

**File**: `src/transformers/models/glpn/modeling_glpn.py`
**Keywords extracted**: 166

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... from torch import nn  from ...activations import ACT2FN from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_glpn.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoImageProcessor, GLPNForDepthEstimation         >>> import torch ...

[View in documentation](modeling_glpn.py_docs.md)

### `BaseModelOutput`

Occurrences: 4

Context: ...ons import ACT2FN from ...modeling_outputs import BaseModelOutput, DepthEstimatorOutput from ...modeling_utils impo...

[View in documentation](modeling_glpn.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_glpn.py_docs.md)

### `DepthEstimatorOutput`

Occurrences: 3

Context: ... from ...modeling_outputs import BaseModelOutput, DepthEstimatorOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_glpn.py_docs.md)

### `FloatTensor`

Occurrences: 4

Context: ...orward(         self,         pixel_values: torch.FloatTensor,         output_attentions: Optional[bool] = None...

[View in documentation](modeling_glpn.py_docs.md)

### `GLPNAttention`

Occurrences: 2

Context: ...mer.SegformerAttention with Segformer->GLPN class GLPNAttention(nn.Module):     def __init__(self, config, hidden...

[View in documentation](modeling_glpn.py_docs.md)

### `GLPNConfig`

Occurrences: 2

Context: ...ocstring, logging from .configuration_glpn import GLPNConfig   logger = logging.get_logger(__name__)   # Copie...

[View in documentation](modeling_glpn.py_docs.md)

### `GLPNDWConv`

Occurrences: 2

Context: ...egformer.modeling_segformer.SegformerDWConv class GLPNDWConv(nn.Module):     def __init__(self, dim=768):     ...

[View in documentation](modeling_glpn.py_docs.md)

### `GLPNDecoder`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class GLPNDecoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_glpn.py_docs.md)

### `GLPNDecoderStage`

Occurrences: 2

Context: ...queeze(1)          return hybrid_features   class GLPNDecoderStage(nn.Module):     def __init__(self, in_channels, o...

[View in documentation](modeling_glpn.py_docs.md)

### `GLPNDepthEstimationHead`

Occurrences: 2

Context: ...diff_log.mean(), 2))          return loss   class GLPNDepthEstimationHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_glpn.py_docs.md)

### `GLPNDropPath`

Occurrences: 2

Context: ...former.modeling_segformer.SegformerDropPath class GLPNDropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_glpn.py_docs.md)

### `GLPNEfficientSelfAttention`

Occurrences: 2

Context: ...g_segformer.SegformerEfficientSelfAttention class GLPNEfficientSelfAttention(nn.Module):     """SegFormer's efficient self-att...

[View in documentation](modeling_glpn.py_docs.md)

### `GLPNEncoder`

Occurrences: 2

Context: ...utput,) + outputs          return outputs   class GLPNEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_glpn.py_docs.md)

### `GLPNForDepthEstimation`

Occurrences: 4

Context: ...ead on top e.g. for KITTI, NYUv2.     """ ) class GLPNForDepthEstimation(GLPNPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_glpn.py_docs.md)

### `GLPNLayer`

Occurrences: 3

Context: ...gformer.SegformerLayer with Segformer->GLPN class GLPNLayer(nn.Module):     """This corresponds to the Block ...

[View in documentation](modeling_glpn.py_docs.md)

### `GLPNMixFFN`

Occurrences: 2

Context: ...former.SegformerMixFFN with Segformer->GLPN class GLPNMixFFN(nn.Module):     def __init__(self, config, in_fea...

[View in documentation](modeling_glpn.py_docs.md)

### `GLPNModel`

Occurrences: 3

Context: ...   _no_split_modules = []   @auto_docstring class GLPNModel(GLPNPreTrainedModel):     # Copied from transform...

[View in documentation](modeling_glpn.py_docs.md)

### `GLPNOverlapPatchEmbeddings`

Occurrences: 2

Context: ...g_segformer.SegformerOverlapPatchEmbeddings class GLPNOverlapPatchEmbeddings(nn.Module):     """Construct the overlapping patc...

[View in documentation](modeling_glpn.py_docs.md)

### `GLPNPreTrainedModel`

Occurrences: 4

Context: ...elf_attentions,         )   @auto_docstring class GLPNPreTrainedModel(PreTrainedModel):     config: GLPNConfig     base...

[View in documentation](modeling_glpn.py_docs.md)

### `GLPNSelectiveFeatureFusion`

Occurrences: 2

Context: ...ons=encoder_outputs.attentions,         )   class GLPNSelectiveFeatureFusion(nn.Module):     """     Selective Feature Fusion ...

[View in documentation](modeling_glpn.py_docs.md)

### `GLPNSelfOutput`

Occurrences: 2

Context: ...rmer.modeling_segformer.SegformerSelfOutput class GLPNSelfOutput(nn.Module):     def __init__(self, config, hidden...

[View in documentation](modeling_glpn.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 KAIST and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_glpn.py_docs.md)

### `Image`

Occurrences: 3

Context: ...>> import numpy as np         >>> from PIL import Image         >>> import requests          >>> url = "h...

[View in documentation](modeling_glpn.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...ize // 2,         )          self.layer_norm = nn.LayerNorm(hidden_size)      def forward(self, pixel_values)...

[View in documentation](modeling_glpn.py_docs.md)

### `ModuleList`

Occurrences: 5

Context: ...             )         self.patch_embeddings = nn.ModuleList(embeddings)          # Transformer blocks        ...

[View in documentation](modeling_glpn.py_docs.md)

### `Optional`

Occurrences: 9

Context: ...ch GLPN model."""  import math from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_glpn.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...epthEstimatorOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_glpn.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch GLPN model."""  import math from typing import Op...

[View in documentation](modeling_glpn.py_docs.md)

### `SegFormer`

Occurrences: 1

Context: ...ass GLPNEfficientSelfAttention(nn.Module):     """SegFormer's efficient self-attention mechanism. Employs the...

[View in documentation](modeling_glpn.py_docs.md)

### `SegformerAttention`

Occurrences: 1

Context: ... transformers.models.segformer.modeling_segformer.SegformerAttention with Segformer->GLPN class GLPNAttention(nn.Modul...

[View in documentation](modeling_glpn.py_docs.md)

### `SegformerDropPath`

Occurrences: 1

Context: ... transformers.models.segformer.modeling_segformer.SegformerDropPath class GLPNDropPath(nn.Module):     """Drop paths ...

[View in documentation](modeling_glpn.py_docs.md)

### `SegformerEfficientSelfAttention`

Occurrences: 1

Context: ... transformers.models.segformer.modeling_segformer.SegformerEfficientSelfAttention class GLPNEfficientSelfAttention(nn.Module):     ...

[View in documentation](modeling_glpn.py_docs.md)

### `SegformerLayer`

Occurrences: 1

Context: ... transformers.models.segformer.modeling_segformer.SegformerLayer with Segformer->GLPN class GLPNLayer(nn.Module): ...

[View in documentation](modeling_glpn.py_docs.md)

### `SegformerModel`

Occurrences: 2

Context: ... transformers.models.segformer.modeling_segformer.SegformerModel.__init__ with Segformer->GLPN     def __init__(se...

[View in documentation](modeling_glpn.py_docs.md)

### `SegformerOverlapPatchEmbeddings`

Occurrences: 1

Context: ... transformers.models.segformer.modeling_segformer.SegformerOverlapPatchEmbeddings class GLPNOverlapPatchEmbeddings(nn.Module):     ...

[View in documentation](modeling_glpn.py_docs.md)

### `SegformerSelfOutput`

Occurrences: 1

Context: ... transformers.models.segformer.modeling_segformer.SegformerSelfOutput class GLPNSelfOutput(nn.Module):     def __init__...

[View in documentation](modeling_glpn.py_docs.md)

### `SiLogLoss`

Occurrences: 2

Context: ...tate)          return stage_hidden_states   class SiLogLoss(nn.Module):     r"""     Implements the Scale-inv...

[View in documentation](modeling_glpn.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... self.num_attention_heads != 0:             raise ValueError(                 f"The hidden size ({self.hidden_...

[View in documentation](modeling_glpn.py_docs.md)

### `__init__`

Occurrences: 33

Context: ...ied in main path of residual blocks)."""      def __init__(self, drop_prob: Optional[float] = None) -> None:...

[View in documentation](modeling_glpn.py_docs.md)

### `align_corners`

Occurrences: 2

Context: ...le = nn.Upsample(scale_factor=2, mode="bilinear", align_corners=False)      def forward(self, hidden_state, resid...

[View in documentation](modeling_glpn.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...den_size / self.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_glpn.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...s=False,         return_dict=True,     ):         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_glpn.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          batc...

[View in documentation](modeling_glpn.py_docs.md)

### `attention_head_size`

Occurrences: 6

Context: ...um_attention_heads})"             )          self.attention_head_size = int(self.hidden_size / self.num_attention_heads...

[View in documentation](modeling_glpn.py_docs.md)

### `attention_output`

Occurrences: 6

Context: ...tates, height, width, output_attentions)          attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_glpn.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_glpn.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)          self.sr_ratio = sequence_reduction_rati...

[View in documentation](modeling_glpn.py_docs.md)

### `attention_scores`

Occurrences: 4

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_glpn.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from .configuration_glpn import GLPNConf...

[View in documentation](modeling_glpn.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel(PreTrainedModel):     config: GLPNConfig     base_model_prefix = "glpn"     main_input_name = "pixel_values"    ...

[View in documentation](modeling_glpn.py_docs.md)

### `batch_size`

Occurrences: 18

Context: ..._, _, height, width = embeddings.shape         # (batch_size, num_channels, height, width) -> (batch_size, num...

[View in documentation](modeling_glpn.py_docs.md)

### `block_layer`

Occurrences: 2

Context: ..., self.layer_norm)):             embedding_layer, block_layer, norm_layer = x             # first, obtain patch...

[View in documentation](modeling_glpn.py_docs.md)

### `configuration_glpn`

Occurrences: 1

Context: ...rom ...utils import auto_docstring, logging from .configuration_glpn import GLPNConfig   logger = logging.get_logger(_...

[View in documentation](modeling_glpn.py_docs.md)

### `context_layer`

Occurrences: 8

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_glpn.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...    return predicted_depth   @auto_docstring(     custom_intro="""     GLPN Model transformer with a lightweight...

[View in documentation](modeling_glpn.py_docs.md)

### `decoder_hidden_size`

Occurrences: 2

Context: ....hidden_sizes[::-1]         out_channels = config.decoder_hidden_size          self.stages = nn.ModuleList(            ...

[View in documentation](modeling_glpn.py_docs.md)

### `diff_log`

Occurrences: 3

Context: ...       valid_mask = (target > 0).detach()         diff_log = torch.log(target[valid_mask]) - torch.log(pred[...

[View in documentation](modeling_glpn.py_docs.md)

### `drop_path`

Occurrences: 10

Context: ...opied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_glpn.py_docs.md)

### `drop_path_rate`

Occurrences: 1

Context: ...dpr = [x.item() for x in torch.linspace(0, config.drop_path_rate, sum(config.depths), device="cpu")]          # pa...

[View in documentation](modeling_glpn.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...beit.drop_path def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_glpn.py_docs.md)

### `embedding_layer`

Occurrences: 2

Context: ...dings, self.block, self.layer_norm)):             embedding_layer, block_layer, norm_layer = x             # first,...

[View in documentation](modeling_glpn.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...ot None else self.config.use_return_dict          encoder_outputs = self.encoder(             pixel_values,        ...

[View in documentation](modeling_glpn.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_glpn.py_docs.md)

### `final_upsample`

Occurrences: 2

Context: ...       self.stages[0].fusion = None          self.final_upsample = nn.Upsample(scale_factor=2, mode="bilinear", al...

[View in documentation](modeling_glpn.py_docs.md)

### `forward`

Occurrences: 17

Context: ...t__()         self.drop_prob = drop_prob      def forward(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modeling_glpn.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("vinvino02/glpn-kitti")         >>> model = GLPNF...

[View in documentation](modeling_glpn.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...uration_glpn import GLPNConfig   logger = logging.get_logger(__name__)   # Copied from transformers.models.bei...

[View in documentation](modeling_glpn.py_docs.md)

### `global_features`

Occurrences: 3

Context: ....Sigmoid()      def forward(self, local_features, global_features):         # concatenate features along the channe...

[View in documentation](modeling_glpn.py_docs.md)

### `head_in_index`

Occurrences: 1

Context: ...        hidden_states = hidden_states[self.config.head_in_index]          hidden_states = self.head(hidden_states...

[View in documentation](modeling_glpn.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...onv(hidden_features)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_glpn.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 2

Context: ...en_size)         self.dropout = nn.Dropout(config.hidden_dropout_prob)      def forward(self, hidden_states, input_tens...

[View in documentation](modeling_glpn.py_docs.md)

### `hidden_features`

Occurrences: 5

Context: ...ule):     def __init__(self, config, in_features, hidden_features=None, out_features=None):         super().__init_...

[View in documentation](modeling_glpn.py_docs.md)

### `hidden_size`

Occurrences: 34

Context: ... __init__(self, patch_size, stride, num_channels, hidden_size):         super().__init__()         self.proj = ...

[View in documentation](modeling_glpn.py_docs.md)

### `hidden_sizes`

Occurrences: 5

Context: ...hannels=config.num_channels if i == 0 else config.hidden_sizes[i - 1],                     hidden_size=config.hi...

[View in documentation](modeling_glpn.py_docs.md)

### `hidden_state`

Occurrences: 13

Context: ...ear", align_corners=False)      def forward(self, hidden_state, residual=None):         hidden_state = self.conv...

[View in documentation](modeling_glpn.py_docs.md)

### `hidden_states`

Occurrences: 82

Context: ...self.drop_prob = drop_prob      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         return dr...

[View in documentation](modeling_glpn.py_docs.md)

### `hybrid_features`

Occurrences: 2

Context: ...ct hybrid features by adding element-wise         hybrid_features = local_features * attn[:, 0, :, :].unsqueeze(1) ...

[View in documentation](modeling_glpn.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...(requests.get(url, stream=True).raw)          >>> image_processor = AutoImageProcessor.from_pretrained("vinvino02/g...

[View in documentation](modeling_glpn.py_docs.md)

### `in_channel`

Occurrences: 8

Context: ...for each feature.     """      def __init__(self, in_channel=64):         super().__init__()          self.con...

[View in documentation](modeling_glpn.py_docs.md)

### `in_channels`

Occurrences: 6

Context: ...nal_layer1 = nn.Sequential(             nn.Conv2d(in_channels=int(in_channel * 2), out_channels=in_channel, ker...

[View in documentation](modeling_glpn.py_docs.md)

### `in_features`

Occurrences: 4

Context: ...MixFFN(nn.Module):     def __init__(self, config, in_features, hidden_features=None, out_features=None):       ...

[View in documentation](modeling_glpn.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...= "glpn"     main_input_name = "pixel_values"     input_modalities = "image"     _no_split_modules = []   @auto_docs...

[View in documentation](modeling_glpn.py_docs.md)

### `input_tensor`

Occurrences: 1

Context: ...opout_prob)      def forward(self, hidden_states, input_tensor):         hidden_states = self.dense(hidden_state...

[View in documentation](modeling_glpn.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_glpn.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_glpn.py_docs.md)

### `kernel_size`

Occurrences: 8

Context: ...um_channels,             hidden_size,             kernel_size=patch_size,             stride=stride,           ...

[View in documentation](modeling_glpn.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ..._states = self.layer_norm(hidden_states)          key_layer = (             self.key(hidden_states)          ...

[View in documentation](modeling_glpn.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_glpn.py_docs.md)

### `layer_norm`

Occurrences: 6

Context: ... padding=patch_size // 2,         )          self.layer_norm = nn.LayerNorm(hidden_size)      def forward(self...

[View in documentation](modeling_glpn.py_docs.md)

### `layer_output`

Occurrences: 2

Context: ...  mlp_output = self.drop_path(mlp_output)         layer_output = mlp_output + hidden_states          outputs = (...

[View in documentation](modeling_glpn.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...i, blk in enumerate(block_layer):                 layer_outputs = blk(hidden_states, height, width, output_attent...

[View in documentation](modeling_glpn.py_docs.md)

### `local_features`

Occurrences: 3

Context: ...elf.sigmoid = nn.Sigmoid()      def forward(self, local_features, global_features):         # concatenate features...

[View in documentation](modeling_glpn.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...= None         if labels is not None:             loss_fct = SiLogLoss()             loss = loss_fct(predict...

[View in documentation](modeling_glpn.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...ig: GLPNConfig     base_model_prefix = "glpn"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_glpn.py_docs.md)

### `math`

Occurrences: 2

Context: ...er the License. """PyTorch GLPN model."""  import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_glpn.py_docs.md)

### `max_depth`

Occurrences: 1

Context: ...epth = torch.sigmoid(hidden_states) * self.config.max_depth         predicted_depth = predicted_depth.squeeze...

[View in documentation](modeling_glpn.py_docs.md)

### `mlp_hidden_size`

Occurrences: 2

Context: ....layer_norm_2 = nn.LayerNorm(hidden_size)         mlp_hidden_size = int(hidden_size * mlp_ratio)         self.mlp =...

[View in documentation](modeling_glpn.py_docs.md)

### `mlp_output`

Occurrences: 4

Context: ...tates = attention_output + hidden_states          mlp_output = self.mlp(self.layer_norm_2(hidden_states), heig...

[View in documentation](modeling_glpn.py_docs.md)

### `mlp_ratio`

Occurrences: 3

Context: ...ntion_heads, drop_path, sequence_reduction_ratio, mlp_ratio):         super().__init__()         self.layer_n...

[View in documentation](modeling_glpn.py_docs.md)

### `mlp_ratios`

Occurrences: 1

Context: ...tios[i],                         mlp_ratio=config.mlp_ratios[i],                     )                 )      ...

[View in documentation](modeling_glpn.py_docs.md)

### `modeling_beit`

Occurrences: 1

Context: ..._name__)   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop...

[View in documentation](modeling_glpn.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...ort nn  from ...activations import ACT2FN from ...modeling_outputs import BaseModelOutput, DepthEstimatorOutput from...

[View in documentation](modeling_glpn.py_docs.md)

### `modeling_segformer`

Occurrences: 10

Context: ...put   # Copied from transformers.models.segformer.modeling_segformer.SegformerDropPath class GLPNDropPath(nn.Module): ...

[View in documentation](modeling_glpn.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ort BaseModelOutput, DepthEstimatorOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_glpn.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_glpn.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...age, return_tensors="pt")          >>> with torch.no_grad():         ...     outputs = model(**inputs)     ...

[View in documentation](modeling_glpn.py_docs.md)

### `norm_layer`

Occurrences: 2

Context: ...norm)):             embedding_layer, block_layer, norm_layer = x             # first, obtain patch embeddings ...

[View in documentation](modeling_glpn.py_docs.md)

### `num_attention_heads`

Occurrences: 18

Context: ...."""      def __init__(self, config, hidden_size, num_attention_heads, sequence_reduction_ratio):         super().__ini...

[View in documentation](modeling_glpn.py_docs.md)

### `num_channels`

Occurrences: 15

Context: ...s."""      def __init__(self, patch_size, stride, num_channels, hidden_size):         super().__init__()        ...

[View in documentation](modeling_glpn.py_docs.md)

### `num_encoder_blocks`

Occurrences: 3

Context: ...    embeddings = []         for i in range(config.num_encoder_blocks):             embeddings.append(                 ...

[View in documentation](modeling_glpn.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...ation         >>> import torch         >>> import numpy as np         >>> from PIL import Image         >...

[View in documentation](modeling_glpn.py_docs.md)

### `out_channels`

Occurrences: 9

Context: ...       nn.Conv2d(in_channels=int(in_channel * 2), out_channels=in_channel, kernel_size=3, stride=1, padding=1), ...

[View in documentation](modeling_glpn.py_docs.md)

### `out_features`

Occurrences: 4

Context: ...(self, config, in_features, hidden_features=None, out_features=None):         super().__init__()         out_fea...

[View in documentation](modeling_glpn.py_docs.md)

### `output_attentions`

Occurrences: 21

Context: ...en_states,         height,         width,         output_attentions=False,     ):         batch_size, seq_length, _ =...

[View in documentation](modeling_glpn.py_docs.md)

### `output_hidden_states`

Occurrences: 18

Context: ..._values,         output_attentions=False,         output_hidden_states=False,         return_dict=True,     ):         a...

[View in documentation](modeling_glpn.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...[i],                 )             )         self.patch_embeddings = nn.ModuleList(embeddings)          # Transforme...

[View in documentation](modeling_glpn.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...ping patch embeddings."""      def __init__(self, patch_size, stride, num_channels, hidden_size):         supe...

[View in documentation](modeling_glpn.py_docs.md)

### `patch_sizes`

Occurrences: 1

Context: ...Embeddings(                     patch_size=config.patch_sizes[i],                     stride=config.strides[i],...

[View in documentation](modeling_glpn.py_docs.md)

### `pixel_values`

Occurrences: 10

Context: ... nn.LayerNorm(hidden_size)      def forward(self, pixel_values):         embeddings = self.proj(pixel_values)   ...

[View in documentation](modeling_glpn.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     # Copied from transfor...

[View in documentation](modeling_glpn.py_docs.md)

### `post_process_depth_estimation`

Occurrences: 1

Context: ...      >>> post_processed_output = image_processor.post_process_depth_estimation(         ...     outputs,         ...     target_...

[View in documentation](modeling_glpn.py_docs.md)

### `post_processed_output`

Occurrences: 2

Context: ...   >>> # interpolate to original size         >>> post_processed_output = image_processor.post_process_depth_estimation( ...

[View in documentation](modeling_glpn.py_docs.md)

### `predicted_depth`

Occurrences: 14

Context: ...hidden_states = self.head(hidden_states)          predicted_depth = torch.sigmoid(hidden_states) * self.config.max_...

[View in documentation](modeling_glpn.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...size, seq_length, _ = hidden_states.shape         query_layer = (             self.query(hidden_states)        ...

[View in documentation](modeling_glpn.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_glpn.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_glpn.py_docs.md)

### `reserved_hidden_sizes`

Occurrences: 2

Context: ...      # we use features from end -> start         reserved_hidden_sizes = config.hidden_sizes[::-1]         out_channels ...

[View in documentation](modeling_glpn.py_docs.md)

### `return_dict`

Occurrences: 17

Context: ...alse,         output_hidden_states=False,         return_dict=True,     ):         all_hidden_states = () if ou...

[View in documentation](modeling_glpn.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...       >>> inputs = image_processor(images=image, return_tensors="pt")          >>> with torch.no_grad():         ...

[View in documentation](modeling_glpn.py_docs.md)

### `scale_factor`

Occurrences: 2

Context: ...out_channels)         self.upsample = nn.Upsample(scale_factor=2, mode="bilinear", align_corners=False)      def...

[View in documentation](modeling_glpn.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ... height, width, output_attentions=False):         self_attention_outputs = self.attention(             self.layer_norm_1(h...

[View in documentation](modeling_glpn.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ... height, width, output_attentions=False):         self_outputs = self.self(hidden_states, height, width, output_...

[View in documentation](modeling_glpn.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...    if self.sr_ratio > 1:             batch_size, seq_len, num_channels = hidden_states.shape             #...

[View in documentation](modeling_glpn.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...tput_attentions=False,     ):         batch_size, seq_length, _ = hidden_states.shape         query_layer = ( ...

[View in documentation](modeling_glpn.py_docs.md)

### `sequence_output`

Occurrences: 3

Context: ...       return_dict=return_dict,         )         sequence_output = encoder_outputs[0]          if not return_dict:...

[View in documentation](modeling_glpn.py_docs.md)

### `sequence_reduction_ratio`

Occurrences: 12

Context: ..._(self, config, hidden_size, num_attention_heads, sequence_reduction_ratio):         super().__init__()         self.hidden_...

[View in documentation](modeling_glpn.py_docs.md)

### `should_skip`

Occurrences: 2

Context: ...out_channels):         super().__init__()         should_skip = in_channels == out_channels         self.convol...

[View in documentation](modeling_glpn.py_docs.md)

### `sr_ratio`

Occurrences: 2

Context: ...onfig.attention_probs_dropout_prob)          self.sr_ratio = sequence_reduction_ratio         if sequence_re...

[View in documentation](modeling_glpn.py_docs.md)

### `sr_ratios`

Occurrences: 1

Context: ...                  sequence_reduction_ratio=config.sr_ratios[i],                         mlp_ratio=config.mlp_...

[View in documentation](modeling_glpn.py_docs.md)

### `stage_hidden_state`

Occurrences: 5

Context: ...Tensor]:         stage_hidden_states = []         stage_hidden_state = None         for hidden_state, stage in zip(hid...

[View in documentation](modeling_glpn.py_docs.md)

### `stage_hidden_states`

Occurrences: 4

Context: ...ist[torch.Tensor]) -> list[torch.Tensor]:         stage_hidden_states = []         stage_hidden_state = None         fo...

[View in documentation](modeling_glpn.py_docs.md)

### `target_sizes`

Occurrences: 1

Context: ...imation(         ...     outputs,         ...     target_sizes=[(image.height, image.width)],         ... )     ...

[View in documentation](modeling_glpn.py_docs.md)

### `torch`

Occurrences: 28

Context: ...t math from typing import Optional, Union  import torch from torch import nn  from ...activations import ...

[View in documentation](modeling_glpn.py_docs.md)

### `transformers`

Occurrences: 12

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path...

[View in documentation](modeling_glpn.py_docs.md)

### `transformers.models.beit.modeling_beit.drop_path`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_glpn.py_docs.md)

### `transformers.models.segformer.modeling_segformer.SegformerAttention`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.segformer.modeling_segformer.SegformerAttention with Segformer->GLPN class GLPNAttention(nn.Modul...

[View in documentation](modeling_glpn.py_docs.md)

### `transformers.models.segformer.modeling_segformer.SegformerDWConv`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.segformer.modeling_segformer.SegformerDWConv class GLPNDWConv(nn.Module):     def __init__(sel...

[View in documentation](modeling_glpn.py_docs.md)

### `transformers.models.segformer.modeling_segformer.SegformerDropPath`

Occurrences: 1

Context: ...* random_tensor     return output   # Copied from transformers.models.segformer.modeling_segformer.SegformerDropPath class GLPNDropPath(nn.Module):     """Drop paths ...

[View in documentation](modeling_glpn.py_docs.md)

### `transformers.models.segformer.modeling_segformer.SegformerEfficientSelfAttention`

Occurrences: 1

Context: ... return embeddings, height, width   # Copied from transformers.models.segformer.modeling_segformer.SegformerEfficientSelfAttention class GLPNEfficientSelfAttention(nn.Module):     ...

[View in documentation](modeling_glpn.py_docs.md)

### `transformers.models.segformer.modeling_segformer.SegformerLayer`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.segformer.modeling_segformer.SegformerLayer with Segformer->GLPN class GLPNLayer(nn.Module): ...

[View in documentation](modeling_glpn.py_docs.md)

### `transformers.models.segformer.modeling_segformer.SegformerMixFFN`

Occurrences: 1

Context: ... 2)          return hidden_states   # Copied from transformers.models.segformer.modeling_segformer.SegformerMixFFN with Segformer->GLPN class GLPNMixFFN(nn.Module):...

[View in documentation](modeling_glpn.py_docs.md)

### `transformers.models.segformer.modeling_segformer.SegformerModel.__init__`

Occurrences: 1

Context: ...GLPNModel(GLPNPreTrainedModel):     # Copied from transformers.models.segformer.modeling_segformer.SegformerModel.__init__ with Segformer->GLPN     def __init__(self, confi...

[View in documentation](modeling_glpn.py_docs.md)

### `transformers.models.segformer.modeling_segformer.SegformerModel.forward`

Occurrences: 1

Context: ...ost_init()      @auto_docstring     # Copied from transformers.models.segformer.modeling_segformer.SegformerModel.forward     def forward(         self,         pixel_valu...

[View in documentation](modeling_glpn.py_docs.md)

### `transformers.models.segformer.modeling_segformer.SegformerOverlapPatchEmbeddings`

Occurrences: 1

Context: ...     return f"p={self.drop_prob}"   # Copied from transformers.models.segformer.modeling_segformer.SegformerOverlapPatchEmbeddings class GLPNOverlapPatchEmbeddings(nn.Module):     ...

[View in documentation](modeling_glpn.py_docs.md)

### `transformers.models.segformer.modeling_segformer.SegformerSelfOutput`

Occurrences: 1

Context: ...t_layer,)          return outputs   # Copied from transformers.models.segformer.modeling_segformer.SegformerSelfOutput class GLPNSelfOutput(nn.Module):     def __init__...

[View in documentation](modeling_glpn.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ense. """PyTorch GLPN model."""  import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_glpn.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          encoder_outputs = self.encoder(         ...

[View in documentation](modeling_glpn.py_docs.md)

### `valid_mask`

Occurrences: 3

Context: ...mbd      def forward(self, pred, target):         valid_mask = (target > 0).detach()         diff_log = torch....

[View in documentation](modeling_glpn.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...e)             .transpose(1, 2)         )         value_layer = (             self.value(hidden_states)        ...

[View in documentation](modeling_glpn.py_docs.md)

