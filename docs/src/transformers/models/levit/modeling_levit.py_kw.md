# Keywords: modeling_levit.py

**File**: `src/transformers/models/levit/modeling_levit.py`
**Keywords extracted**: 118

---

## Keyword Index

### `BaseModelOutputWithNoAttention`

Occurrences: 2

Context: ... import nn  from ...modeling_outputs import (     BaseModelOutputWithNoAttention,     BaseModelOutputWithPoolingAndNoAttention,   ...

[View in documentation](modeling_levit.py_docs.md)

### `BaseModelOutputWithPoolingAndNoAttention`

Occurrences: 3

Context: ... import (     BaseModelOutputWithNoAttention,     BaseModelOutputWithPoolingAndNoAttention,     ImageClassifierOutputWithNoAttention,     Mo...

[View in documentation](modeling_levit.py_docs.md)

### `FloatTensor`

Occurrences: 10

Context: ...rOutput(ModelOutput):     r"""     logits (`torch.FloatTensor` of shape `(batch_size, config.num_labels)`):    ...

[View in documentation](modeling_levit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...f-8 # Copyright 2022 Meta Platforms, Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_levit.py_docs.md)

### `ImageClassifierOutputWithNoAttention`

Occurrences: 3

Context: ...    BaseModelOutputWithPoolingAndNoAttention,     ImageClassifierOutputWithNoAttention,     ModelOutput, ) from ...modeling_utils import...

[View in documentation](modeling_levit.py_docs.md)

### `ImageNet`

Occurrences: 2

Context: ...ayer on top of the pooled features), e.g. for     ImageNet.     """ ) class LevitForImageClassification(Levi...

[View in documentation](modeling_levit.py_docs.md)

### `LevitAttention`

Occurrences: 3

Context: ...-1, channels)         return hidden_state   class LevitAttention(nn.Module):     def __init__(self, hidden_sizes, ...

[View in documentation](modeling_levit.py_docs.md)

### `LevitAttentionSubsample`

Occurrences: 2

Context: ...idden_state))         return hidden_state   class LevitAttentionSubsample(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_levit.py_docs.md)

### `LevitClassificationLayer`

Occurrences: 4

Context: ...n_state, hidden_states=all_hidden_states)   class LevitClassificationLayer(nn.Module):     """     LeViT Classification Laye...

[View in documentation](modeling_levit.py_docs.md)

### `LevitConfig`

Occurrences: 2

Context: ...cstring, logging from .configuration_levit import LevitConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_levit.py_docs.md)

### `LevitConvEmbeddings`

Occurrences: 6

Context: ...Optional[tuple[torch.FloatTensor]] = None   class LevitConvEmbeddings(nn.Module):     """     LeViT Conv Embeddings wit...

[View in documentation](modeling_levit.py_docs.md)

### `LevitEncoder`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class LevitEncoder(nn.Module):     """     LeViT Encoder consisting ...

[View in documentation](modeling_levit.py_docs.md)

### `LevitForImageClassification`

Occurrences: 2

Context: ...features), e.g. for     ImageNet.     """ ) class LevitForImageClassification(LevitPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_levit.py_docs.md)

### `LevitForImageClassificationWithTeacher`

Occurrences: 3

Context: ...string(     custom_intro="""     Output type of [`LevitForImageClassificationWithTeacher`].     """ ) class LevitForImageClassificationWit...

[View in documentation](modeling_levit.py_docs.md)

### `LevitForImageClassificationWithTeacherOutput`

Occurrences: 3

Context: ...ImageClassificationWithTeacher`].     """ ) class LevitForImageClassificationWithTeacherOutput(ModelOutput):     r"""     logits (`torch.FloatTe...

[View in documentation](modeling_levit.py_docs.md)

### `LevitMLPLayer`

Occurrences: 4

Context: ...idden_state))         return hidden_state   class LevitMLPLayer(nn.Module):     """     MLP Layer with `2X` expan...

[View in documentation](modeling_levit.py_docs.md)

### `LevitModel`

Occurrences: 4

Context: ... = ["LevitResidualLayer"]   @auto_docstring class LevitModel(LevitPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_levit.py_docs.md)

### `LevitPatchEmbeddings`

Occurrences: 2

Context: ...orm(embeddings)         return embeddings   class LevitPatchEmbeddings(nn.Module):     """     LeViT patch embeddings, f...

[View in documentation](modeling_levit.py_docs.md)

### `LevitPreTrainedModel`

Occurrences: 5

Context: ...te)         return logits   @auto_docstring class LevitPreTrainedModel(PreTrainedModel):     config: LevitConfig     bas...

[View in documentation](modeling_levit.py_docs.md)

### `LevitResidualLayer`

Occurrences: 5

Context: ...hidden_state)         return hidden_state   class LevitResidualLayer(nn.Module):     """     Residual Block for LeViT ...

[View in documentation](modeling_levit.py_docs.md)

### `LevitStage`

Occurrences: 3

Context: ...en_state)             return hidden_state   class LevitStage(nn.Module):     """     LeViT Stage consisting of...

[View in documentation](modeling_levit.py_docs.md)

### `LevitSubsample`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class LevitSubsample(nn.Module):     def __init__(self, stride, resolu...

[View in documentation](modeling_levit.py_docs.md)

### `LongTensor`

Occurrences: 4

Context: ..._buffer(             "attention_bias_idxs", torch.LongTensor(indices).view(len_points, len_points), persistent...

[View in documentation](modeling_levit.py_docs.md)

### `MLPLayerWithBN`

Occurrences: 8

Context: ...urn embeddings.flatten(2).transpose(1, 2)   class MLPLayerWithBN(nn.Module):     def __init__(self, input_dim, out...

[View in documentation](modeling_levit.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...on,     ImageClassifierOutputWithNoAttention,     ModelOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_levit.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...    )                 )          self.layers = nn.ModuleList(self.layers)      def get_resolution(self):      ...

[View in documentation](modeling_levit.py_docs.md)

### `Optional`

Occurrences: 15

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_levit.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...     ModelOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_levit.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch LeViT model."""  import itertools from dataclasse...

[View in documentation](modeling_levit.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ..._channels != self.num_channels:             raise ValueError(                 "Make sure that the channel dime...

[View in documentation](modeling_levit.py_docs.md)

### `__init__`

Occurrences: 28

Context: ...e initial patch embedding layer.     """      def __init__(         self, in_channels, out_channels, kernel_...

[View in documentation](modeling_levit.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...t_hidden_states=False, return_dict=True):         all_hidden_states = () if output_hidden_states else None          f...

[View in documentation](modeling_levit.py_docs.md)

### `attention_bias_cache`

Occurrences: 12

Context: ...s.append(attention_offsets[offset])          self.attention_bias_cache = {}         self.attention_biases = torch.nn.Par...

[View in documentation](modeling_levit.py_docs.md)

### `attention_bias_idxs`

Occurrences: 6

Context: ...ets)))         self.register_buffer(             "attention_bias_idxs", torch.LongTensor(indices).view(len_points, len_...

[View in documentation](modeling_levit.py_docs.md)

### `attention_biases`

Occurrences: 6

Context: ...      self.attention_bias_cache = {}         self.attention_biases = torch.nn.Parameter(torch.zeros(num_attention_he...

[View in documentation](modeling_levit.py_docs.md)

### `attention_offsets`

Occurrences: 12

Context: ...ution)))         len_points = len(points)         attention_offsets, indices = {}, []         for p1 in points:      ...

[View in documentation](modeling_levit.py_docs.md)

### `attention_ratio`

Occurrences: 16

Context: ...self, hidden_sizes, key_dim, num_attention_heads, attention_ratio, resolution):         super().__init__()         ...

[View in documentation](modeling_levit.py_docs.md)

### `auto_docstring`

Occurrences: 9

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from .configuration_levit import LevitCo...

[View in documentation](modeling_levit.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del(PreTrainedModel):     config: LevitConfig     base_model_prefix = "levit"     main_input_name = "pixel_values"   ...

[View in documentation](modeling_levit.py_docs.md)

### `batch_norm`

Occurrences: 6

Context: ... groups=groups, bias=False         )         self.batch_norm = nn.BatchNorm2d(out_channels)      def forward(s...

[View in documentation](modeling_levit.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ...  r"""     logits (`torch.FloatTensor` of shape `(batch_size, config.num_labels)`):         Prediction scores ...

[View in documentation](modeling_levit.py_docs.md)

### `bn_weight_init`

Occurrences: 3

Context: ...rnel_size, stride, padding, dilation=1, groups=1, bn_weight_init=1     ):         super().__init__()         self....

[View in documentation](modeling_levit.py_docs.md)

### `classifier_distill`

Occurrences: 2

Context: ...  else torch.nn.Identity()         )         self.classifier_distill = (             LevitClassificationLayer(config.h...

[View in documentation](modeling_levit.py_docs.md)

### `cls_logits`

Occurrences: 8

Context: ...         Prediction scores as the average of the `cls_logits` and `distillation_logits`.     cls_logits (`torc...

[View in documentation](modeling_levit.py_docs.md)

### `configuration_levit`

Occurrences: 1

Context: ...rom ...utils import auto_docstring, logging from .configuration_levit import LevitConfig   logger = logging.get_logger(...

[View in documentation](modeling_levit.py_docs.md)

### `custom_intro`

Occurrences: 3

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Output type of [`LevitForImageClassificat...

[View in documentation](modeling_levit.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...del."""  import itertools from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_levit.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ..."""PyTorch LeViT model."""  import itertools from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_levit.py_docs.md)

### `device_key`

Occurrences: 8

Context: ...lf.attention_bias_idxs]         else:             device_key = str(device)             if device_key not in se...

[View in documentation](modeling_levit.py_docs.md)

### `distill_logits`

Occurrences: 4

Context: ...put = sequence_output.mean(1)         cls_logits, distill_logits = self.classifier(sequence_output), self.classifi...

[View in documentation](modeling_levit.py_docs.md)

### `distillation_logits`

Occurrences: 4

Context: ...on scores as the average of the `cls_logits` and `distillation_logits`.     cls_logits (`torch.FloatTensor` of shape `(...

[View in documentation](modeling_levit.py_docs.md)

### `down_ops`

Occurrences: 11

Context: ...      attention_ratio,         mlp_ratio,         down_ops,         resolution_in,     ):         super().__...

[View in documentation](modeling_levit.py_docs.md)

### `drop_path_rate`

Occurrences: 3

Context: ..., resolution_in),                     self.config.drop_path_rate,                 )             )             if m...

[View in documentation](modeling_levit.py_docs.md)

### `drop_rate`

Occurrences: 6

Context: ...for LeViT     """      def __init__(self, module, drop_rate):         super().__init__()         self.module ...

[View in documentation](modeling_levit.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ...ngs = self.patch_embeddings(pixel_values)         encoder_outputs = self.encoder(             embeddings,          ...

[View in documentation](modeling_levit.py_docs.md)

### `forward`

Occurrences: 14

Context: ...atch_norm = nn.BatchNorm2d(out_channels)      def forward(self, embeddings):         embeddings = self.conv...

[View in documentation](modeling_levit.py_docs.md)

### `from`

Occurrences: 7

Context: ...nse. """PyTorch LeViT model."""  import itertools from dataclasses import dataclass from typing import O...

[View in documentation](modeling_levit.py_docs.md)

### `get_attention_biases`

Occurrences: 4

Context: ...ention_bias_cache = {}  # clear ab cache      def get_attention_biases(self, device):         if self.training:         ...

[View in documentation](modeling_levit.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ation_levit import LevitConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_levit.py_docs.md)

### `get_resolution`

Occurrences: 2

Context: ...self.layers = nn.ModuleList(self.layers)      def get_resolution(self):         return self.resolution_in      def...

[View in documentation](modeling_levit.py_docs.md)

### `hidden_dim`

Occurrences: 7

Context: ... `4X`.     """      def __init__(self, input_dim, hidden_dim):         super().__init__()         self.linear_...

[View in documentation](modeling_levit.py_docs.md)

### `hidden_sizes`

Occurrences: 23

Context: ...beddings(             config.num_channels, config.hidden_sizes[0] // 8, config.kernel_size, config.stride, confi...

[View in documentation](modeling_levit.py_docs.md)

### `hidden_state`

Occurrences: 63

Context: ...nn.BatchNorm1d(output_dim)      def forward(self, hidden_state):         hidden_state = self.linear(hidden_state...

[View in documentation](modeling_levit.py_docs.md)

### `hidden_states`

Occurrences: 8

Context: ...on_logits: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None   clas...

[View in documentation](modeling_levit.py_docs.md)

### `image_size`

Occurrences: 1

Context: ....config = config         resolution = self.config.image_size // self.config.patch_size         self.stages = [...

[View in documentation](modeling_levit.py_docs.md)

### `in_channels`

Occurrences: 2

Context: ...g layer.     """      def __init__(         self, in_channels, out_channels, kernel_size, stride, padding, dila...

[View in documentation](modeling_levit.py_docs.md)

### `in_features`

Occurrences: 1

Context: ...uper().__init__()         self.linear = nn.Linear(in_features=input_dim, out_features=output_dim, bias=False)  ...

[View in documentation](modeling_levit.py_docs.md)

### `input_dim`

Occurrences: 11

Context: ...MLPLayerWithBN(nn.Module):     def __init__(self, input_dim, output_dim, bn_weight_init=1):         super()._...

[View in documentation](modeling_levit.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... "levit"     main_input_name = "pixel_values"     input_modalities = "image"     _no_split_modules = ["LevitResidual...

[View in documentation](modeling_levit.py_docs.md)

### `itertools`

Occurrences: 4

Context: ...r the License. """PyTorch LeViT model."""  import itertools from dataclasses import dataclass from typing imp...

[View in documentation](modeling_levit.py_docs.md)

### `kernel_size`

Occurrences: 6

Context: ..._init__(         self, in_channels, out_channels, kernel_size, stride, padding, dilation=1, groups=1, bn_weight...

[View in documentation](modeling_levit.py_docs.md)

### `key_dim`

Occurrences: 25

Context: ...(nn.Module):     def __init__(self, hidden_sizes, key_dim, num_attention_heads, attention_ratio, resolution...

[View in documentation](modeling_levit.py_docs.md)

### `keys_values`

Occurrences: 2

Context: ... final resolution after downsampling         self.keys_values = MLPLayerWithBN(input_dim, self.out_dim_keys_val...

[View in documentation](modeling_levit.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...e)          return BaseModelOutputWithNoAttention(last_hidden_state=hidden_state, hidden_states=all_hidden_states)   ...

[View in documentation](modeling_levit.py_docs.md)

### `len_points`

Occurrences: 5

Context: ...ct(range(resolution), range(resolution)))         len_points = len(points)         attention_offsets, indices ...

[View in documentation](modeling_levit.py_docs.md)

### `len_points_`

Occurrences: 2

Context: ...out), range(resolution_out)))         len_points, len_points_ = len(points), len(points_)         attention_off...

[View in documentation](modeling_levit.py_docs.md)

### `linear_down`

Occurrences: 2

Context: ...    self.activation = nn.Hardswish()         self.linear_down = MLPLayerWithBN(hidden_dim, input_dim)      def ...

[View in documentation](modeling_levit.py_docs.md)

### `linear_up`

Occurrences: 2

Context: ...den_dim):         super().__init__()         self.linear_up = MLPLayerWithBN(input_dim, hidden_dim)         s...

[View in documentation](modeling_levit.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modeling_levit.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...: LevitConfig     base_model_prefix = "levit"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_levit.py_docs.md)

### `mlp_ratio`

Occurrences: 4

Context: ...attention_heads,         attention_ratio,         mlp_ratio,         down_ops,         resolution_in,     ): ...

[View in documentation](modeling_levit.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...Union  import torch from torch import nn  from ...modeling_outputs import (     BaseModelOutputWithNoAttention,     ...

[View in documentation](modeling_levit.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...OutputWithNoAttention,     ModelOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_levit.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...n_points), persistent=False         )      @torch.no_grad()     def train(self, mode=True):         super()...

[View in documentation](modeling_levit.py_docs.md)

### `num_attention_heads`

Occurrences: 22

Context: ...e):     def __init__(self, hidden_sizes, key_dim, num_attention_heads, attention_ratio, resolution):         super().__...

[View in documentation](modeling_levit.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...layer_1 = LevitConvEmbeddings(             config.num_channels, config.hidden_sizes[0] // 8, config.kernel_size,...

[View in documentation](modeling_levit.py_docs.md)

### `num_labels`

Occurrences: 16

Context: ...`torch.FloatTensor` of shape `(batch_size, config.num_labels)`):         Prediction scores as the average of t...

[View in documentation](modeling_levit.py_docs.md)

### `out_channels`

Occurrences: 3

Context: ..."""      def __init__(         self, in_channels, out_channels, kernel_size, stride, padding, dilation=1, groups...

[View in documentation](modeling_levit.py_docs.md)

### `out_dim_keys_values`

Occurrences: 4

Context: ...lf.attention_ratio = attention_ratio         self.out_dim_keys_values = attention_ratio * key_dim * num_attention_heads...

[View in documentation](modeling_levit.py_docs.md)

### `out_dim_projection`

Occurrences: 6

Context: ... + key_dim * num_attention_heads * 2         self.out_dim_projection = attention_ratio * key_dim * num_attention_heads...

[View in documentation](modeling_levit.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...   self.linear = nn.Linear(in_features=input_dim, out_features=output_dim, bias=False)         self.batch_norm =...

[View in documentation](modeling_levit.py_docs.md)

### `output_dim`

Occurrences: 7

Context: ...hBN(nn.Module):     def __init__(self, input_dim, output_dim, bn_weight_init=1):         super().__init__()   ...

[View in documentation](modeling_levit.py_docs.md)

### `output_hidden_states`

Occurrences: 17

Context: ...self.stages)      def forward(self, hidden_state, output_hidden_states=False, return_dict=True):         all_hidden_stat...

[View in documentation](modeling_levit.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...config)         self.config = config         self.patch_embeddings = LevitPatchEmbeddings(config)         self.encod...

[View in documentation](modeling_levit.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...esolution = self.config.image_size // self.config.patch_size         self.stages = []         self.config.down...

[View in documentation](modeling_levit.py_docs.md)

### `pixel_values`

Occurrences: 12

Context: ...nels = config.num_channels      def forward(self, pixel_values):         num_channels = pixel_values.shape[1]   ...

[View in documentation](modeling_levit.py_docs.md)

### `pooled_output`

Occurrences: 3

Context: ...dden_sizes) -> (batch_size, hidden_sizes)         pooled_output = last_hidden_state.mean(dim=1)          if not r...

[View in documentation](modeling_levit.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ... last_hidden_state=last_hidden_state,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_levit.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_levit.py_docs.md)

### `queries_keys_values`

Occurrences: 4

Context: ...tio * key_dim * num_attention_heads          self.queries_keys_values = MLPLayerWithBN(hidden_sizes, self.out_dim_keys_...

[View in documentation](modeling_levit.py_docs.md)

### `queries_subsample`

Occurrences: 2

Context: ...input_dim, self.out_dim_keys_values)         self.queries_subsample = LevitSubsample(stride, resolution_in)         s...

[View in documentation](modeling_levit.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...tion_heads, len(attention_offsets)))         self.register_buffer(             "attention_bias_idxs", torch.LongTen...

[View in documentation](modeling_levit.py_docs.md)

### `reshape_as`

Occurrences: 1

Context: ...ate = self.batch_norm(hidden_state.flatten(0, 1)).reshape_as(hidden_state)         return hidden_state   class...

[View in documentation](modeling_levit.py_docs.md)

### `resolution_in`

Occurrences: 15

Context: ...         attention_ratio,         stride,         resolution_in,         resolution_out,     ):         super()._...

[View in documentation](modeling_levit.py_docs.md)

### `resolution_out`

Occurrences: 12

Context: ...o,         stride,         resolution_in,         resolution_out,     ):         super().__init__()         self.n...

[View in documentation](modeling_levit.py_docs.md)

### `return_dict`

Occurrences: 23

Context: ...d(self, hidden_state, output_hidden_states=False, return_dict=True):         all_hidden_states = () if output_h...

[View in documentation](modeling_levit.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ... forward(self, hidden_state):         batch_size, seq_length, _ = hidden_state.shape         queries_keys_valu...

[View in documentation](modeling_levit.py_docs.md)

### `sequence_output`

Occurrences: 9

Context: ..._hidden_states, return_dict=return_dict)          sequence_output = outputs[0]         sequence_output = sequence_o...

[View in documentation](modeling_levit.py_docs.md)

### `stage_idx`

Occurrences: 9

Context: ...   self.config.down_ops.append([""])          for stage_idx in range(len(config.depths)):             stage =...

[View in documentation](modeling_levit.py_docs.md)

### `token`

Occurrences: 3

Context: ...op of the final hidden state of the         class token).     distillation_logits (`torch.FloatTensor` of...

[View in documentation](modeling_levit.py_docs.md)

### `torch`

Occurrences: 26

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ...modeling_outputs im...

[View in documentation](modeling_levit.py_docs.md)

### `train`

Occurrences: 4

Context: ...ent=False         )      @torch.no_grad()     def train(self, mode=True):         super().train(mode)    ...

[View in documentation](modeling_levit.py_docs.md)

### `typing`

Occurrences: 1

Context: ... itertools from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_levit.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if pixel_values is None:             rai...

[View in documentation](modeling_levit.py_docs.md)

