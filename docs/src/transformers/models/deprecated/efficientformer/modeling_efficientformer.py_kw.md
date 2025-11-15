# Keywords: modeling_efficientformer.py

**File**: `src/transformers/models/deprecated/efficientformer/modeling_efficientformer.py`
**Keywords extracted**: 159

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...from torch import nn  from ....activations import ACT2FN from ....modeling_outputs import BaseModelOutput,...

[View in documentation](modeling_efficientformer.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...ns import ACT2FN from ....modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling, ImageClassifierOutpu...

[View in documentation](modeling_efficientformer.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 2

Context: ...from ....modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling, ImageClassifierOutput from ....modeling_utils im...

[View in documentation](modeling_efficientformer.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_efficientformer.py_docs.md)

### `EfficientFormer`

Occurrences: 4

Context: ...s and # limitations under the License. """PyTorch EfficientFormer model."""  import itertools from dataclasses impo...

[View in documentation](modeling_efficientformer.py_docs.md)

### `EfficientFormerConfig`

Occurrences: 18

Context: ...ing, ) from .configuration_efficientformer import EfficientFormerConfig   logger = logging.get_logger(__name__)  # Genera...

[View in documentation](modeling_efficientformer.py_docs.md)

### `EfficientFormerConvMlp`

Occurrences: 2

Context: ...den_states)          return hidden_states   class EfficientFormerConvMlp(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_efficientformer.py_docs.md)

### `EfficientFormerConvStem`

Occurrences: 2

Context: ... (context_layer,)          return outputs   class EfficientFormerConvStem(nn.Module):     def __init__(self, config: Effici...

[View in documentation](modeling_efficientformer.py_docs.md)

### `EfficientFormerDenseMlp`

Occurrences: 2

Context: ...es) - hidden_states         return output   class EfficientFormerDenseMlp(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_efficientformer.py_docs.md)

### `EfficientFormerDropPath`

Occurrences: 3

Context: ...p_prob) * random_tensor     return output   class EfficientFormerDropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_efficientformer.py_docs.md)

### `EfficientFormerEncoder`

Occurrences: 2

Context: ...attentions)          return hidden_states   class EfficientFormerEncoder(nn.Module):     def __init__(self, config: Effici...

[View in documentation](modeling_efficientformer.py_docs.md)

### `EfficientFormerFlat`

Occurrences: 2

Context: ...str:         return f"p={self.drop_prob}"   class EfficientFormerFlat(nn.Module):     def __init__(self):         super...

[View in documentation](modeling_efficientformer.py_docs.md)

### `EfficientFormerForImageClassification`

Occurrences: 2

Context: ...""",     EFFICIENTFORMER_START_DOCSTRING, ) class EfficientFormerForImageClassification(EfficientFormerPreTrainedModel):     def __init__...

[View in documentation](modeling_efficientformer.py_docs.md)

### `EfficientFormerForImageClassificationWithTeacher`

Occurrences: 3

Context: ...Output(ModelOutput):     """     Output type of [`EfficientFormerForImageClassificationWithTeacher`].      Args:         logits (`torch.FloatTensor`...

[View in documentation](modeling_efficientformer.py_docs.md)

### `EfficientFormerForImageClassificationWithTeacherOutput`

Occurrences: 4

Context: ...=outputs.attentions,         )   @dataclass class EfficientFormerForImageClassificationWithTeacherOutput(ModelOutput):     """     Output type of [`Effici...

[View in documentation](modeling_efficientformer.py_docs.md)

### `EfficientFormerIntermediateStage`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class EfficientFormerIntermediateStage(nn.Module):     def __init__(self, config: Effici...

[View in documentation](modeling_efficientformer.py_docs.md)

### `EfficientFormerLastStage`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class EfficientFormerLastStage(nn.Module):     def __init__(self, config: Effici...

[View in documentation](modeling_efficientformer.py_docs.md)

### `EfficientFormerMeta3D`

Occurrences: 2

Context: ...nspose(1, 2)         return hidden_states   class EfficientFormerMeta3D(nn.Module):     def __init__(self, config: Effici...

[View in documentation](modeling_efficientformer.py_docs.md)

### `EfficientFormerMeta3DLayers`

Occurrences: 2

Context: ...utput,) + outputs          return outputs   class EfficientFormerMeta3DLayers(nn.Module):     def __init__(self, config: Effici...

[View in documentation](modeling_efficientformer.py_docs.md)

### `EfficientFormerMeta4D`

Occurrences: 3

Context: ...urn outputs          return hidden_states   class EfficientFormerMeta4D(nn.Module):     def __init__(self, config: Effici...

[View in documentation](modeling_efficientformer.py_docs.md)

### `EfficientFormerMeta4DLayers`

Occurrences: 3

Context: ...yer_output))          return layer_output   class EfficientFormerMeta4DLayers(nn.Module):     def __init__(self, config: Effici...

[View in documentation](modeling_efficientformer.py_docs.md)

### `EfficientFormerModel`

Occurrences: 4

Context: ...p.",     EFFICIENTFORMER_START_DOCSTRING, ) class EfficientFormerModel(EfficientFormerPreTrainedModel):     def __init__...

[View in documentation](modeling_efficientformer.py_docs.md)

### `EfficientFormerPatchEmbeddings`

Occurrences: 2

Context: ...GE_CLASS_EXPECTED_OUTPUT = "Egyptian cat"   class EfficientFormerPatchEmbeddings(nn.Module):     """     This class performs downs...

[View in documentation](modeling_efficientformer.py_docs.md)

### `EfficientFormerPooling`

Occurrences: 2

Context: ...vation(features)          return features   class EfficientFormerPooling(nn.Module):     def __init__(self, pool_size: int...

[View in documentation](modeling_efficientformer.py_docs.md)

### `EfficientFormerPreTrainedModel`

Occurrences: 5

Context: ...attentions=all_self_attentions,         )   class EfficientFormerPreTrainedModel(PreTrainedModel):     """     An abstract class t...

[View in documentation](modeling_efficientformer.py_docs.md)

### `EfficientFormerSelfAttention`

Occurrences: 2

Context: ...rm(embeddings)          return embeddings   class EfficientFormerSelfAttention(nn.Module):     def __init__(self, dim: int, key_...

[View in documentation](modeling_efficientformer.py_docs.md)

### `FloatTensor`

Occurrences: 13

Context: ...ING = r"""     Args:         pixel_values (`torch.FloatTensor` of shape `(batch_size, num_channels, height, wid...

[View in documentation](modeling_efficientformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...=utf-8 # Copyright 2022 Snapchat Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_efficientformer.py_docs.md)

### `ImageClassifierOutput`

Occurrences: 4

Context: ...port BaseModelOutput, BaseModelOutputWithPooling, ImageClassifierOutput from ....modeling_utils import PreTrainedModel fr...

[View in documentation](modeling_efficientformer.py_docs.md)

### `ImageNet`

Occurrences: 2

Context: ...nal     hidden state of the [CLS] token) e.g. for ImageNet.     """,     EFFICIENTFORMER_START_DOCSTRING, ) ...

[View in documentation](modeling_efficientformer.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...solution,         )          self.layernorm1 = nn.LayerNorm(dim, eps=config.layer_norm_eps)         self.laye...

[View in documentation](modeling_efficientformer.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...self.register_buffer("attention_bias_idxs", torch.LongTensor(idxs).view(num_points, num_points))      @torch.n...

[View in documentation](modeling_efficientformer.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ...mport PreTrainedModel from ....utils import (     ModelOutput,     add_code_sample_docstrings,     add_start_do...

[View in documentation](modeling_efficientformer.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...meta3d_blocks)         ]         self.blocks = nn.ModuleList(             [EfficientFormerMeta3D(config, confi...

[View in documentation](modeling_efficientformer.py_docs.md)

### `Optional`

Occurrences: 24

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_efficientformer.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ...geClassifierOutput from ....modeling_utils import PreTrainedModel from ....utils import (     ModelOutput,     add_...

[View in documentation](modeling_efficientformer.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """PyTorch EfficientFormer model."""  import itertools from ...

[View in documentation](modeling_efficientformer.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ..._channels != self.num_channels:             raise ValueError(                 "Make sure that the channel dime...

[View in documentation](modeling_efficientformer.py_docs.md)

### `__init__`

Occurrences: 36

Context: ...ls, height/stride, width/stride]     """      def __init__(self, config: EfficientFormerConfig, num_channels...

[View in documentation](modeling_efficientformer.py_docs.md)

### `add_code_sample_docstrings`

Occurrences: 4

Context: ...odel from ....utils import (     ModelOutput,     add_code_sample_docstrings,     add_start_docstrings,     add_start_docstrin...

[View in documentation](modeling_efficientformer.py_docs.md)

### `add_start_docstrings`

Occurrences: 4

Context: ... ModelOutput,     add_code_sample_docstrings,     add_start_docstrings,     add_start_docstrings_to_model_forward,     l...

[View in documentation](modeling_efficientformer.py_docs.md)

### `add_start_docstrings_to_model_forward`

Occurrences: 4

Context: ..._sample_docstrings,     add_start_docstrings,     add_start_docstrings_to_model_forward,     logging, ) from .configuration_efficientform...

[View in documentation](modeling_efficientformer.py_docs.md)

### `all_attention_outputs`

Occurrences: 4

Context: ...ns: bool = False) -> tuple[torch.Tensor]:         all_attention_outputs = () if output_attentions else None          for ...

[View in documentation](modeling_efficientformer.py_docs.md)

### `all_hidden_states`

Occurrences: 9

Context: ...t: bool = True,     ) -> BaseModelOutput:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_efficientformer.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          if o...

[View in documentation](modeling_efficientformer.py_docs.md)

### `apply_norm`

Occurrences: 2

Context: ...tFormerConfig, num_channels: int, embed_dim: int, apply_norm: bool = True):         super().__init__()        ...

[View in documentation](modeling_efficientformer.py_docs.md)

### `attention_bias_idxs`

Occurrences: 3

Context: ...ttention_offsets)))         self.register_buffer("attention_bias_idxs", torch.LongTensor(idxs).view(num_points, num_poi...

[View in documentation](modeling_efficientformer.py_docs.md)

### `attention_biases`

Occurrences: 4

Context: ...xs.append(attention_offsets[offset])         self.attention_biases = torch.nn.Parameter(torch.zeros(num_heads, len(a...

[View in documentation](modeling_efficientformer.py_docs.md)

### `attention_offsets`

Occurrences: 6

Context: ...ution)))         num_points = len(points)         attention_offsets = {}         idxs = []         for point_1 in poi...

[View in documentation](modeling_efficientformer.py_docs.md)

### `attention_output`

Occurrences: 3

Context: ...rnorm1(hidden_states), output_attentions)         attention_output = self_attention_outputs[0]         outputs = sel...

[View in documentation](modeling_efficientformer.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ... self.ab.to(self.attention_biases.device)         attention_probs = (torch.matmul(query_layer, key_layer.transpose(...

[View in documentation](modeling_efficientformer.py_docs.md)

### `attention_ratio`

Occurrences: 6

Context: ...t__(self, dim: int, key_dim: int, num_heads: int, attention_ratio: int, resolution: int):         super().__init__(...

[View in documentation](modeling_efficientformer.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...s.     """      config: EfficientFormerConfig     base_model_prefix = "efficientformer"     main_input_name = "pixel_...

[View in documentation](modeling_efficientformer.py_docs.md)

### `batch_norm_eps`

Occurrences: 5

Context: ... self.norm = nn.BatchNorm2d(embed_dim, eps=config.batch_norm_eps) if apply_norm else nn.Identity()      def forwar...

[View in documentation](modeling_efficientformer.py_docs.md)

### `batch_size`

Occurrences: 13

Context: ... two stages. For the input tensor with the shape [batch_size, num_channels,     height, width] it produces out...

[View in documentation](modeling_efficientformer.py_docs.md)

### `batchnorm_after`

Occurrences: 4

Context: ... kernel_size=3, stride=2, padding=1)         self.batchnorm_after = nn.BatchNorm2d(out_channels, eps=config.batch_n...

[View in documentation](modeling_efficientformer.py_docs.md)

### `batchnorm_before`

Occurrences: 4

Context: ... kernel_size=3, stride=2, padding=1)         self.batchnorm_before = nn.BatchNorm2d(out_channels // 2, eps=config.ba...

[View in documentation](modeling_efficientformer.py_docs.md)

### `block_idx`

Occurrences: 4

Context: ...op_paths = [             config.drop_path_rate * (block_idx + sum(config.depths[:-1]))             for block_...

[View in documentation](modeling_efficientformer.py_docs.md)

### `class`

Occurrences: 24

Context: ..." _IMAGE_CLASS_EXPECTED_OUTPUT = "Egyptian cat"   class EfficientFormerPatchEmbeddings(nn.Module):     ""...

[View in documentation](modeling_efficientformer.py_docs.md)

### `cls_logits`

Occurrences: 8

Context: ...          Prediction scores as the average of the cls_logits and distillation logits.         cls_logits (`tor...

[View in documentation](modeling_efficientformer.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...  output_type=BaseModelOutputWithPooling,         config_class=_CONFIG_FOR_DOC,         modality="vision",      ...

[View in documentation](modeling_efficientformer.py_docs.md)

### `configuration_efficientformer`

Occurrences: 1

Context: ...docstrings_to_model_forward,     logging, ) from .configuration_efficientformer import EfficientFormerConfig   logger = logging.g...

[View in documentation](modeling_efficientformer.py_docs.md)

### `context_layer`

Occurrences: 7

Context: ..._probs = attention_probs.softmax(dim=-1)          context_layer = torch.matmul(attention_probs, value_layer).tran...

[View in documentation](modeling_efficientformer.py_docs.md)

### `count_include_pad`

Occurrences: 1

Context: ...ol2d(pool_size, stride=1, padding=pool_size // 2, count_include_pad=False)      def forward(self, hidden_states: torc...

[View in documentation](modeling_efficientformer.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...del."""  import itertools from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_efficientformer.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ... EfficientFormer model."""  import itertools from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_efficientformer.py_docs.md)

### `distillation_classifier`

Occurrences: 2

Context: ...entity()         # Distillation head         self.distillation_classifier = (             nn.Linear(config.hidden_size, con...

[View in documentation](modeling_efficientformer.py_docs.md)

### `distillation_logits`

Occurrences: 7

Context: ...en state of the             class token).         distillation_logits (`torch.FloatTensor` of shape `(batch_size, confi...

[View in documentation](modeling_efficientformer.py_docs.md)

### `downsample_pad`

Occurrences: 1

Context: ...fig.downsample_stride,             padding=config.downsample_pad,         )         self.norm = nn.BatchNorm2d(emb...

[View in documentation](modeling_efficientformer.py_docs.md)

### `downsample_patch_size`

Occurrences: 1

Context: ...        embed_dim,             kernel_size=config.downsample_patch_size,             stride=config.downsample_stride,    ...

[View in documentation](modeling_efficientformer.py_docs.md)

### `downsample_stride`

Occurrences: 1

Context: ....downsample_patch_size,             stride=config.downsample_stride,             padding=config.downsample_pad,      ...

[View in documentation](modeling_efficientformer.py_docs.md)

### `drop_path`

Occurrences: 24

Context: ...(hidden_state)          return hidden_state   def drop_path(input: torch.Tensor, drop_prob: float = 0.0, trai...

[View in documentation](modeling_efficientformer.py_docs.md)

### `drop_path_rate`

Occurrences: 2

Context: ...nit__()         drop_paths = [             config.drop_path_rate * (block_idx + sum(config.depths[:-1]))          ...

[View in documentation](modeling_efficientformer.py_docs.md)

### `drop_paths`

Occurrences: 4

Context: ...FormerConfig):         super().__init__()         drop_paths = [             config.drop_path_rate * (block_id...

[View in documentation](modeling_efficientformer.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...hidden_state   def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_efficientformer.py_docs.md)

### `embed_dim`

Occurrences: 3

Context: ...config: EfficientFormerConfig, num_channels: int, embed_dim: int, apply_norm: bool = True):         super()._...

[View in documentation](modeling_efficientformer.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...rror("You have to specify pixel_values")          embedding_output = self.patch_embed(pixel_values)         encoder_...

[View in documentation](modeling_efficientformer.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...g_output = self.patch_embed(pixel_values)         encoder_outputs = self.encoder(             embedding_output, out...

[View in documentation](modeling_efficientformer.py_docs.md)

### `expanded_key_dim`

Occurrences: 3

Context: ....total_key_dim = key_dim * num_heads         self.expanded_key_dim = int(attention_ratio * key_dim)         self.tot...

[View in documentation](modeling_efficientformer.py_docs.md)

### `expected_output`

Occurrences: 3

Context: ...ONFIG_FOR_DOC,         modality="vision",         expected_output=_EXPECTED_OUTPUT_SHAPE,     )     def forward(   ...

[View in documentation](modeling_efficientformer.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_efficientformer.py_docs.md)

### `forward`

Occurrences: 18

Context: ...rm_eps) if apply_norm else nn.Identity()      def forward(self, pixel_values: torch.Tensor) -> torch.Tensor...

[View in documentation](modeling_efficientformer.py_docs.md)

### `from`

Occurrences: 8

Context: ...Torch EfficientFormer model."""  import itertools from dataclasses import dataclass from typing import O...

[View in documentation](modeling_efficientformer.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...  configuration. Check out the [`~PreTrainedModel.from_pretrained`] method to load the model weights. """  EFFICIEN...

[View in documentation](modeling_efficientformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...r import EfficientFormerConfig   logger = logging.get_logger(__name__)  # General docstring _CONFIG_FOR_DOC = ...

[View in documentation](modeling_efficientformer.py_docs.md)

### `head_outputs`

Occurrences: 2

Context: ..._output)          if not return_dict:             head_outputs = (sequence_output,)             return head_outp...

[View in documentation](modeling_efficientformer.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...features)         self.activation = ACT2FN[config.hidden_act]         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_efficientformer.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 2

Context: ...den_act]         self.dropout = nn.Dropout(config.hidden_dropout_prob)         self.linear_out = nn.Linear(hidden_featu...

[View in documentation](modeling_efficientformer.py_docs.md)

### `hidden_features`

Occurrences: 13

Context: ...ntFormerConfig,         in_features: int,         hidden_features: Optional[int] = None,         out_features: Opti...

[View in documentation](modeling_efficientformer.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ... = int(self.expanded_key_dim * num_heads)         hidden_size = self.total_expanded_key_dim + self.total_key_di...

[View in documentation](modeling_efficientformer.py_docs.md)

### `hidden_sizes`

Occurrences: 9

Context: ...            [EfficientFormerMeta3D(config, config.hidden_sizes[-1], drop_path=drop_path) for drop_path in drop_p...

[View in documentation](modeling_efficientformer.py_docs.md)

### `hidden_state`

Occurrences: 16

Context: ...eps=config.batch_norm_eps)      def forward(self, hidden_state: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_efficientformer.py_docs.md)

### `hidden_states`

Occurrences: 73

Context: ... self.attention_bias_idxs]      def forward(self, hidden_states: torch.Tensor, output_attentions: bool = False) -...

[View in documentation](modeling_efficientformer.py_docs.md)

### `in_features`

Occurrences: 10

Context: ...f,         config: EfficientFormerConfig,         in_features: int,         hidden_features: Optional[int] = No...

[View in documentation](modeling_efficientformer.py_docs.md)

### `intermediate_stages`

Occurrences: 6

Context: ... range(num_intermediate_stages)         ]         intermediate_stages = []          for i in range(num_intermediate_sta...

[View in documentation](modeling_efficientformer.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...nse. """PyTorch EfficientFormer model."""  import itertools from dataclasses import dataclass from typing imp...

[View in documentation](modeling_efficientformer.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_efficientformer.py_docs.md)

### `kernel_size`

Occurrences: 3

Context: ... num_channels,             embed_dim,             kernel_size=config.downsample_patch_size,             stride=...

[View in documentation](modeling_efficientformer.py_docs.md)

### `key_dim`

Occurrences: 10

Context: ...tion(nn.Module):     def __init__(self, dim: int, key_dim: int, num_heads: int, attention_ratio: int, resol...

[View in documentation](modeling_efficientformer.py_docs.md)

### `key_layer`

Occurrences: 4

Context: ...kv = self.qkv(hidden_states)         query_layer, key_layer, value_layer = qkv.reshape(batch_size, sequence_l...

[View in documentation](modeling_efficientformer.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...one)          return BaseModelOutput(             last_hidden_state=layer_output[0],             hidden_states=all_hi...

[View in documentation](modeling_efficientformer.py_docs.md)

### `last_stage`

Occurrences: 2

Context: ...= nn.ModuleList(intermediate_stages)         self.last_stage = EfficientFormerLastStage(config)      def forwa...

[View in documentation](modeling_efficientformer.py_docs.md)

### `layer_module`

Occurrences: 6

Context: ... = () if output_attentions else None          for layer_module in self.blocks:             if isinstance(hidden_...

[View in documentation](modeling_efficientformer.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...   self.layernorm1 = nn.LayerNorm(dim, eps=config.layer_norm_eps)         self.layernorm2 = nn.LayerNorm(dim, eps=...

[View in documentation](modeling_efficientformer.py_docs.md)

### `layer_output`

Occurrences: 23

Context: ...hts          if self.use_layer_scale:             layer_output = hidden_states + self.drop_path(                ...

[View in documentation](modeling_efficientformer.py_docs.md)

### `layer_scale_init_value`

Occurrences: 4

Context: ...         self.layer_scale_1 = nn.Parameter(config.layer_scale_init_value * torch.ones(dim), requires_grad=True)           ...

[View in documentation](modeling_efficientformer.py_docs.md)

### `linear_in`

Occurrences: 2

Context: ...es = hidden_features or in_features          self.linear_in = nn.Linear(in_features, hidden_features)        ...

[View in documentation](modeling_efficientformer.py_docs.md)

### `linear_out`

Occurrences: 2

Context: ....Dropout(config.hidden_dropout_prob)         self.linear_out = nn.Linear(hidden_features, out_features)      d...

[View in documentation](modeling_efficientformer.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modeling_efficientformer.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...fig     base_model_prefix = "efficientformer"     main_input_name = "pixel_values"     supports_gradient_checkpoint...

[View in documentation](modeling_efficientformer.py_docs.md)

### `mlp_expansion_ratio`

Occurrences: 2

Context: ...m_eps)          mlp_hidden_dim = int(dim * config.mlp_expansion_ratio)         self.mlp = EfficientFormerDenseMlp(confi...

[View in documentation](modeling_efficientformer.py_docs.md)

### `mlp_hidden_dim`

Occurrences: 4

Context: ...ayerNorm(dim, eps=config.layer_norm_eps)          mlp_hidden_dim = int(dim * config.mlp_expansion_ratio)         s...

[View in documentation](modeling_efficientformer.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...t nn  from ....activations import ACT2FN from ....modeling_outputs import BaseModelOutput, BaseModelOutputWithPoolin...

[View in documentation](modeling_efficientformer.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...OutputWithPooling, ImageClassifierOutput from ....modeling_utils import PreTrainedModel from ....utils import (   ...

[View in documentation](modeling_efficientformer.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...r(idxs).view(num_points, num_points))      @torch.no_grad()     def train(self, mode=True):         super()...

[View in documentation](modeling_efficientformer.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ..._dim=config.key_dim,             num_heads=config.num_attention_heads,             attention_ratio=config.attention_rat...

[View in documentation](modeling_efficientformer.py_docs.md)

### `num_channels`

Occurrences: 12

Context: ... For the input tensor with the shape [batch_size, num_channels,     height, width] it produces output tensor wit...

[View in documentation](modeling_efficientformer.py_docs.md)

### `num_heads`

Occurrences: 9

Context: ...):     def __init__(self, dim: int, key_dim: int, num_heads: int, attention_ratio: int, resolution: int):    ...

[View in documentation](modeling_efficientformer.py_docs.md)

### `num_intermediate_stages`

Occurrences: 3

Context: ...).__init__()         self.config = config         num_intermediate_stages = len(config.depths) - 1         downsamples = [ ...

[View in documentation](modeling_efficientformer.py_docs.md)

### `num_labels`

Occurrences: 16

Context: ...):         super().__init__(config)          self.num_labels = config.num_labels         self.efficientformer ...

[View in documentation](modeling_efficientformer.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...age_idx: int):         super().__init__()         num_layers = (             config.depths[stage_idx] if stage...

[View in documentation](modeling_efficientformer.py_docs.md)

### `num_points`

Occurrences: 3

Context: ...ct(range(resolution), range(resolution)))         num_points = len(points)         attention_offsets = {}     ...

[View in documentation](modeling_efficientformer.py_docs.md)

### `out_channels`

Occurrences: 6

Context: ...def __init__(self, config: EfficientFormerConfig, out_channels: int):         super().__init__()          self.c...

[View in documentation](modeling_efficientformer.py_docs.md)

### `out_features`

Occurrences: 9

Context: ...   hidden_features: Optional[int] = None,         out_features: Optional[int] = None,     ):         super().__i...

[View in documentation](modeling_efficientformer.py_docs.md)

### `output_attentions`

Occurrences: 32

Context: ...   def forward(self, hidden_states: torch.Tensor, output_attentions: bool = False) -> tuple[torch.Tensor]:         ba...

[View in documentation](modeling_efficientformer.py_docs.md)

### `output_hidden_states`

Occurrences: 21

Context: ...elf,         hidden_states: torch.Tensor,         output_hidden_states: bool = False,         output_attentions: bool = ...

[View in documentation](modeling_efficientformer.py_docs.md)

### `output_type`

Occurrences: 3

Context: ...(         checkpoint=_CHECKPOINT_FOR_DOC,         output_type=BaseModelOutputWithPooling,         config_class=...

[View in documentation](modeling_efficientformer.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...modules = ["EfficientFormerMeta4D"]          self.patch_embed = EfficientFormerConvStem(config, config.hidden_s...

[View in documentation](modeling_efficientformer.py_docs.md)

### `performs`

Occurrences: 1

Context: ...atchEmbeddings(nn.Module):     """     This class performs downsampling between two stages. For the input te...

[View in documentation](modeling_efficientformer.py_docs.md)

### `pixel_values`

Occurrences: 15

Context: ...ly_norm else nn.Identity()      def forward(self, pixel_values: torch.Tensor) -> torch.Tensor:         batch_siz...

[View in documentation](modeling_efficientformer.py_docs.md)

### `pool_size`

Occurrences: 8

Context: ...tFormerPooling(nn.Module):     def __init__(self, pool_size: int):         super().__init__()         self.po...

[View in documentation](modeling_efficientformer.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      @add_start_docstrings_to_model_forward(EFF...

[View in documentation](modeling_efficientformer.py_docs.md)

### `query_layer`

Occurrences: 4

Context: ...ape         qkv = self.qkv(hidden_states)         query_layer, key_layer, value_layer = qkv.reshape(batch_size,...

[View in documentation](modeling_efficientformer.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_efficientformer.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...(num_heads, len(attention_offsets)))         self.register_buffer("attention_bias_idxs", torch.LongTensor(idxs).vie...

[View in documentation](modeling_efficientformer.py_docs.md)

### `requires_grad`

Occurrences: 4

Context: ...(config.layer_scale_init_value * torch.ones(dim), requires_grad=True)             self.layer_scale_2 = nn.Paramet...

[View in documentation](modeling_efficientformer.py_docs.md)

### `return_dict`

Occurrences: 22

Context: ...         output_attentions: bool = False,         return_dict: bool = True,     ) -> BaseModelOutput:         a...

[View in documentation](modeling_efficientformer.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...ns: bool = False) -> tuple[torch.Tensor]:         self_attention_outputs = self.token_mixer(self.layernorm1(hidden_states)...

[View in documentation](modeling_efficientformer.py_docs.md)

### `sequence_length`

Occurrences: 6

Context: ...alse) -> tuple[torch.Tensor]:         batch_size, sequence_length, num_channels = hidden_states.shape         qkv =...

[View in documentation](modeling_efficientformer.py_docs.md)

### `sequence_output`

Occurrences: 10

Context: ...en_states=output_hidden_states         )          sequence_output = encoder_outputs[0]         sequence_output = se...

[View in documentation](modeling_efficientformer.py_docs.md)

### `stage_idx`

Occurrences: 6

Context: ...def __init__(self, config: EfficientFormerConfig, stage_idx: int):         super().__init__()         num_lay...

[View in documentation](modeling_efficientformer.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...tformer"     main_input_name = "pixel_values"     supports_gradient_checkpointing = False   EFFICIENTFORMER_START_DOCSTRING = r""" ...

[View in documentation](modeling_efficientformer.py_docs.md)

### `token`

Occurrences: 5

Context: ...on top of the final     hidden state of the [CLS] token) e.g. for ImageNet.     """,     EFFICIENTFORMER_...

[View in documentation](modeling_efficientformer.py_docs.md)

### `token_mixer`

Occurrences: 4

Context: ... = 0.0):         super().__init__()          self.token_mixer = EfficientFormerSelfAttention(             dim=c...

[View in documentation](modeling_efficientformer.py_docs.md)

### `torch`

Occurrences: 62

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ....activations import...

[View in documentation](modeling_efficientformer.py_docs.md)

### `torch_device`

Occurrences: 1

Context: ...ayer.permute(0, 2, 1, 3)          # set `model.to(torch_device)` won't change `self.ab.device`, if there is no f...

[View in documentation](modeling_efficientformer.py_docs.md)

### `total_expanded_key_dim`

Occurrences: 4

Context: ...dim = int(attention_ratio * key_dim)         self.total_expanded_key_dim = int(self.expanded_key_dim * num_heads)         ...

[View in documentation](modeling_efficientformer.py_docs.md)

### `total_key_dim`

Occurrences: 2

Context: ...o         self.scale = key_dim**-0.5         self.total_key_dim = key_dim * num_heads         self.expanded_key_d...

[View in documentation](modeling_efficientformer.py_docs.md)

### `train`

Occurrences: 3

Context: ...oints, num_points))      @torch.no_grad()     def train(self, mode=True):         super().train(mode)    ...

[View in documentation](modeling_efficientformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ... itertools from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_efficientformer.py_docs.md)

### `use_layer_scale`

Occurrences: 8

Context: ...f drop_path > 0.0 else nn.Identity()         self.use_layer_scale = config.use_layer_scale         if config.use_la...

[View in documentation](modeling_efficientformer.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if pixel_values is None:             rai...

[View in documentation](modeling_efficientformer.py_docs.md)

### `value_layer`

Occurrences: 4

Context: ...kv(hidden_states)         query_layer, key_layer, value_layer = qkv.reshape(batch_size, sequence_length, self.n...

[View in documentation](modeling_efficientformer.py_docs.md)

### `with`

Occurrences: 12

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modeling_efficientformer.py_docs.md)

