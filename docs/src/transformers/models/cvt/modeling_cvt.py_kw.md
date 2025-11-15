# Keywords: modeling_cvt.py

**File**: `src/transformers/models/cvt/modeling_cvt.py`
**Keywords extracted**: 138

---

## Keyword Index

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_cvt.py_docs.md)

### `BaseModelOutputWithCLSToken`

Occurrences: 4

Context: ...ial hidden states and attentions.     """ ) class BaseModelOutputWithCLSToken(ModelOutput):     r"""     cls_token_value (`torc...

[View in documentation](modeling_cvt.py_docs.md)

### `BeitDropPath`

Occurrences: 1

Context: ...opied from transformers.models.beit.modeling_beit.BeitDropPath class CvtDropPath(nn.Module):     """Drop paths (...

[View in documentation](modeling_cvt.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_cvt.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_cvt.py_docs.md)

### `CvtAttention`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class CvtAttention(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_cvt.py_docs.md)

### `CvtConfig`

Occurrences: 2

Context: ...docstring, logging from .configuration_cvt import CvtConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_cvt.py_docs.md)

### `CvtConvEmbeddings`

Occurrences: 2

Context: ....__init__()         self.convolution_embeddings = CvtConvEmbeddings(             patch_size=patch_size, num_channels=...

[View in documentation](modeling_cvt.py_docs.md)

### `CvtDropPath`

Occurrences: 2

Context: ...mers.models.beit.modeling_beit.BeitDropPath class CvtDropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_cvt.py_docs.md)

### `CvtEmbeddings`

Occurrences: 2

Context: ...str:         return f"p={self.drop_prob}"   class CvtEmbeddings(nn.Module):     """     Construct the CvT embeddi...

[View in documentation](modeling_cvt.py_docs.md)

### `CvtEncoder`

Occurrences: 2

Context: ...h)         return hidden_state, cls_token   class CvtEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_cvt.py_docs.md)

### `CvtForImageClassification`

Occurrences: 2

Context: ...e [CLS] token) e.g. for ImageNet.     """ ) class CvtForImageClassification(CvtPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_cvt.py_docs.md)

### `CvtIntermediate`

Occurrences: 2

Context: ...en_state)         return attention_output   class CvtIntermediate(nn.Module):     def __init__(self, embed_dim, mlp...

[View in documentation](modeling_cvt.py_docs.md)

### `CvtLayer`

Occurrences: 5

Context: ...    """     The residual connection is defined in CvtLayer instead of here (as is the case with other models...

[View in documentation](modeling_cvt.py_docs.md)

### `CvtModel`

Occurrences: 3

Context: ...config.initializer_range)   @auto_docstring class CvtModel(CvtPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_cvt.py_docs.md)

### `CvtOutput`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class CvtOutput(nn.Module):     def __init__(self, embed_dim, mlp...

[View in documentation](modeling_cvt.py_docs.md)

### `CvtPreTrainedModel`

Occurrences: 4

Context: ..._hidden_states,         )   @auto_docstring class CvtPreTrainedModel(PreTrainedModel):     config: CvtConfig     base_...

[View in documentation](modeling_cvt.py_docs.md)

### `CvtSelfAttention`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class CvtSelfAttention(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_cvt.py_docs.md)

### `CvtSelfAttentionConvProjection`

Occurrences: 2

Context: ...eight, width)         return pixel_values   class CvtSelfAttentionConvProjection(nn.Module):     def __init__(self, embed_dim, ker...

[View in documentation](modeling_cvt.py_docs.md)

### `CvtSelfAttentionLinearProjection`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class CvtSelfAttentionLinearProjection(nn.Module):     def forward(self, hidden_state): ...

[View in documentation](modeling_cvt.py_docs.md)

### `CvtSelfAttentionProjection`

Occurrences: 4

Context: ...mute(0, 2, 1)         return hidden_state   class CvtSelfAttentionProjection(nn.Module):     def __init__(self, embed_dim, ker...

[View in documentation](modeling_cvt.py_docs.md)

### `CvtSelfOutput`

Occurrences: 2

Context: ..._heads * head_dim)         return context   class CvtSelfOutput(nn.Module):     """     The residual connection i...

[View in documentation](modeling_cvt.py_docs.md)

### `CvtStage`

Occurrences: 3

Context: ...layer_output)         return layer_output   class CvtStage(nn.Module):     def __init__(self, config, stage)...

[View in documentation](modeling_cvt.py_docs.md)

### `FloatTensor`

Occurrences: 4

Context: ...odelOutput):     r"""     cls_token_value (`torch.FloatTensor` of shape `(batch_size, 1, hidden_size)`):       ...

[View in documentation](modeling_cvt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2022 Microsoft Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_cvt.py_docs.md)

### `ImageClassifierOutputWithNoAttention`

Occurrences: 3

Context: ...alization as init from ...modeling_outputs import ImageClassifierOutputWithNoAttention, ModelOutput from ...modeling_utils import PreTra...

[View in documentation](modeling_cvt.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...nal hidden state of     the [CLS] token) e.g. for ImageNet.     """ ) class CvtForImageClassification(CvtPre...

[View in documentation](modeling_cvt.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ... padding=padding)         self.normalization = nn.LayerNorm(embed_dim)      def forward(self, pixel_values): ...

[View in documentation](modeling_cvt.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...NoAttention]:         r"""         labels (`torch.LongTensor` of shape `(batch_size,)`, *optional*):          ...

[View in documentation](modeling_cvt.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...puts import ImageClassifierOutputWithNoAttention, ModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_cvt.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...    self.config = config         self.stages = nn.ModuleList([])         for stage_idx in range(len(config.dep...

[View in documentation](modeling_cvt.py_docs.md)

### `Optional`

Occurrences: 12

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_cvt.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ention, ModelOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_cvt.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch CvT model."""  import collections.abc from datacl...

[View in documentation](modeling_cvt.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...       if pixel_values is None:             raise ValueError("You have to specify pixel_values")          enco...

[View in documentation](modeling_cvt.py_docs.md)

### `__init__`

Occurrences: 30

Context: ...ied in main path of residual blocks)."""      def __init__(self, drop_prob: Optional[float] = None) -> None:...

[View in documentation](modeling_cvt.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...ules = ["CvtLayer"]      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_cvt.py_docs.md)

### `add_pooling_layer`

Occurrences: 3

Context: ...tPreTrainedModel):     def __init__(self, config, add_pooling_layer=True):         r"""         add_pooling_layer (bo...

[View in documentation](modeling_cvt.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...t_hidden_states=False, return_dict=True):         all_hidden_states = () if output_hidden_states else None         hi...

[View in documentation](modeling_cvt.py_docs.md)

### `attention_drop_rate`

Occurrences: 8

Context: ... qkv_projection_method,         qkv_bias,         attention_drop_rate,         with_cls_token=True,         **kwargs,  ...

[View in documentation](modeling_cvt.py_docs.md)

### `attention_output`

Occurrences: 6

Context: ...lf.attention(hidden_state, height, width)         attention_output = self.output(self_output, hidden_state)         ...

[View in documentation](modeling_cvt.py_docs.md)

### `attention_probs`

Occurrences: 4

Context: ...k,bhtk->bhlt", [query, key]) * self.scale         attention_probs = torch.nn.functional.softmax(attention_score, di...

[View in documentation](modeling_cvt.py_docs.md)

### `attention_score`

Occurrences: 2

Context: ..._attention(self.projection_value(value))          attention_score = torch.einsum("bhlk,bhtk->bhlt", [query, key]) *...

[View in documentation](modeling_cvt.py_docs.md)

### `auto_docstring`

Occurrences: 7

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from .configuration_cvt import CvtConfig...

[View in documentation](modeling_cvt.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...Model(PreTrainedModel):     config: CvtConfig     base_model_prefix = "cvt"     main_input_name = "pixel_values"     ...

[View in documentation](modeling_cvt.py_docs.md)

### `batch_size`

Occurrences: 18

Context: ...  cls_token_value (`torch.FloatTensor` of shape `(batch_size, 1, hidden_size)`):         Classification token ...

[View in documentation](modeling_cvt.py_docs.md)

### `cls_token`

Occurrences: 24

Context: ...dth):         if self.with_cls_token:             cls_token, hidden_state = torch.split(hidden_state, [1, hei...

[View in documentation](modeling_cvt.py_docs.md)

### `cls_token_value`

Occurrences: 5

Context: ...odelOutputWithCLSToken(ModelOutput):     r"""     cls_token_value (`torch.FloatTensor` of shape `(batch_size, 1, hi...

[View in documentation](modeling_cvt.py_docs.md)

### `collections.abc`

Occurrences: 2

Context: ...der the License. """PyTorch CvT model."""  import collections.abc from dataclasses import dataclass from typing imp...

[View in documentation](modeling_cvt.py_docs.md)

### `configuration_cvt`

Occurrences: 1

Context: ...rom ...utils import auto_docstring, logging from .configuration_cvt import CvtConfig   logger = logging.get_logger(__...

[View in documentation](modeling_cvt.py_docs.md)

### `convolution_embeddings`

Occurrences: 2

Context: ...ut_rate):         super().__init__()         self.convolution_embeddings = CvtConvEmbeddings(             patch_size=patch...

[View in documentation](modeling_cvt.py_docs.md)

### `convolution_projection`

Occurrences: 2

Context: ...if projection_method == "dw_bn":             self.convolution_projection = CvtSelfAttentionConvProjection(embed_dim, kerne...

[View in documentation](modeling_cvt.py_docs.md)

### `convolution_projection_key`

Occurrences: 2

Context: ...lse qkv_projection_method,         )         self.convolution_projection_key = CvtSelfAttentionProjection(             embed_d...

[View in documentation](modeling_cvt.py_docs.md)

### `convolution_projection_query`

Occurrences: 2

Context: ...         self.num_heads = num_heads          self.convolution_projection_query = CvtSelfAttentionProjection(             embed_d...

[View in documentation](modeling_cvt.py_docs.md)

### `convolution_projection_value`

Occurrences: 2

Context: ...thod=qkv_projection_method         )         self.convolution_projection_value = CvtSelfAttentionProjection(             embed_d...

[View in documentation](modeling_cvt.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Base class for model's outputs, with pote...

[View in documentation](modeling_cvt.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ..."  import collections.abc from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_cvt.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...yTorch CvT model."""  import collections.abc from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_cvt.py_docs.md)

### `drop_path`

Occurrences: 6

Context: ...opied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_cvt.py_docs.md)

### `drop_path_rate`

Occurrences: 5

Context: ...te,         drop_rate,         mlp_ratio,         drop_path_rate,         with_cls_token=True,     ):         supe...

[View in documentation](modeling_cvt.py_docs.md)

### `drop_path_rates`

Occurrences: 2

Context: ...=config.drop_rate[self.stage],         )          drop_path_rates = [             x.item() for x in torch.linspace(...

[View in documentation](modeling_cvt.py_docs.md)

### `drop_prob`

Occurrences: 9

Context: ...beit.drop_path def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_cvt.py_docs.md)

### `drop_rate`

Occurrences: 12

Context: ...block.     """      def __init__(self, embed_dim, drop_rate):         super().__init__()         self.dense =...

[View in documentation](modeling_cvt.py_docs.md)

### `dropout_rate`

Occurrences: 3

Context: ...h_size, num_channels, embed_dim, stride, padding, dropout_rate):         super().__init__()         self.convolu...

[View in documentation](modeling_cvt.py_docs.md)

### `dw_bn`

Occurrences: 2

Context: ... kernel_size, padding, stride, projection_method="dw_bn"):         super().__init__()         if projecti...

[View in documentation](modeling_cvt.py_docs.md)

### `embed_dim`

Occurrences: 54

Context: ...     def __init__(self, patch_size, num_channels, embed_dim, stride, padding, dropout_rate):         super()....

[View in documentation](modeling_cvt.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...rror("You have to specify pixel_values")          encoder_outputs = self.encoder(             pixel_values,        ...

[View in documentation](modeling_cvt.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_cvt.py_docs.md)

### `forward`

Occurrences: 16

Context: ...t__()         self.drop_prob = drop_prob      def forward(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modeling_cvt.py_docs.md)

### `from`

Occurrences: 11

Context: ... """PyTorch CvT model."""  import collections.abc from dataclasses import dataclass from typing import O...

[View in documentation](modeling_cvt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...iguration_cvt import CvtConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_cvt.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...size, hidden_size, _ = hidden_state.shape         head_dim = self.embed_dim // self.num_heads         # rear...

[View in documentation](modeling_cvt.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ...ue (`torch.FloatTensor` of shape `(batch_size, 1, hidden_size)`):         Classification token at the output of...

[View in documentation](modeling_cvt.py_docs.md)

### `hidden_state`

Occurrences: 83

Context: ...te)      def forward(self, pixel_values):         hidden_state = self.convolution_embeddings(pixel_values)      ...

[View in documentation](modeling_cvt.py_docs.md)

### `hidden_states`

Occurrences: 8

Context: ...ken_value: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor, ...]] = None  ...

[View in documentation](modeling_cvt.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...modeling_outputs import ImageClas...

[View in documentation](modeling_cvt.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ..._normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_cvt.py_docs.md)

### `input_tensor`

Occurrences: 3

Context: ...t(drop_rate)      def forward(self, hidden_state, input_tensor):         hidden_state = self.dense(hidden_state)...

[View in documentation](modeling_cvt.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_cvt.py_docs.md)

### `kernel_qkv`

Occurrences: 1

Context: ...lf.stage],                     kernel_size=config.kernel_qkv[self.stage],                     padding_q=config...

[View in documentation](modeling_cvt.py_docs.md)

### `kernel_size`

Occurrences: 15

Context: ...f.projection = nn.Conv2d(num_channels, embed_dim, kernel_size=patch_size, stride=stride, padding=padding)      ...

[View in documentation](modeling_cvt.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...tput of the last layer of the model.     """      last_hidden_state: Optional[torch.FloatTensor] = None     cls_token...

[View in documentation](modeling_cvt.py_docs.md)

### `layer_output`

Occurrences: 8

Context: ...norm is also applied after self-attention         layer_output = self.layernorm_after(hidden_state)         laye...

[View in documentation](modeling_cvt.py_docs.md)

### `layer_outputs`

Occurrences: 2

Context: ...1)          for layer in self.layers:             layer_outputs = layer(hidden_state, height, width)             ...

[View in documentation](modeling_cvt.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...orm_before = nn.LayerNorm(embed_dim)         self.layernorm_after = nn.LayerNorm(embed_dim)      def forward(self, ...

[View in documentation](modeling_cvt.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...p_path_rate > 0.0 else nn.Identity()         self.layernorm_before = nn.LayerNorm(embed_dim)         self.layernorm_...

[View in documentation](modeling_cvt.py_docs.md)

### `linear_projection`

Occurrences: 2

Context: ...d_dim, kernel_size, padding, stride)         self.linear_projection = CvtSelfAttentionLinearProjection()      def for...

[View in documentation](modeling_cvt.py_docs.md)

### `loss_fct`

Occurrences: 7

Context: ...fig.problem_type == "regression":                 loss_fct = MSELoss()                 if self.config.num_la...

[View in documentation](modeling_cvt.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...nfig: CvtConfig     base_model_prefix = "cvt"     main_input_name = "pixel_values"     _no_split_modules = ["CvtLay...

[View in documentation](modeling_cvt.py_docs.md)

### `mlp_ratio`

Occurrences: 9

Context: ...ate(nn.Module):     def __init__(self, embed_dim, mlp_ratio):         super().__init__()         self.dense =...

[View in documentation](modeling_cvt.py_docs.md)

### `modeling_beit`

Occurrences: 2

Context: ...] = None   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop...

[View in documentation](modeling_cvt.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...s  from ... import initialization as init from ...modeling_outputs import ImageClassifierOutputWithNoAttention, Mode...

[View in documentation](modeling_cvt.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ssifierOutputWithNoAttention, ModelOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_cvt.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_cvt.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...     _no_split_modules = ["CvtLayer"]      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_cvt.py_docs.md)

### `num_channels`

Occurrences: 19

Context: ...ings.     """      def __init__(self, patch_size, num_channels, embed_dim, stride, padding, dropout_rate):      ...

[View in documentation](modeling_cvt.py_docs.md)

### `num_heads`

Occurrences: 13

Context: ....Module):     def __init__(         self,         num_heads,         embed_dim,         kernel_size,         ...

[View in documentation](modeling_cvt.py_docs.md)

### `num_labels`

Occurrences: 11

Context: ...):         super().__init__(config)          self.num_labels = config.num_labels         self.cvt = CvtModel(c...

[View in documentation](modeling_cvt.py_docs.md)

### `output_hidden_states`

Occurrences: 13

Context: ... stage_idx))      def forward(self, pixel_values, output_hidden_states=False, return_dict=True):         all_hidden_stat...

[View in documentation](modeling_cvt.py_docs.md)

### `padding_kv`

Occurrences: 9

Context: ...,         kernel_size,         padding_q,         padding_kv,         stride_q,         stride_kv,         qkv...

[View in documentation](modeling_cvt.py_docs.md)

### `padding_q`

Occurrences: 8

Context: ...,         embed_dim,         kernel_size,         padding_q,         padding_kv,         stride_q,         st...

[View in documentation](modeling_cvt.py_docs.md)

### `patch_padding`

Occurrences: 1

Context: ...embed_dim[self.stage],             padding=config.patch_padding[self.stage],             dropout_rate=config.drop...

[View in documentation](modeling_cvt.py_docs.md)

### `patch_size`

Occurrences: 13

Context: ...e CvT embeddings.     """      def __init__(self, patch_size, num_channels, embed_dim, stride, padding, dropou...

[View in documentation](modeling_cvt.py_docs.md)

### `patch_sizes`

Occurrences: 1

Context: ...ng = CvtEmbeddings(             patch_size=config.patch_sizes[self.stage],             stride=config.patch_stri...

[View in documentation](modeling_cvt.py_docs.md)

### `patch_stride`

Occurrences: 1

Context: ...atch_sizes[self.stage],             stride=config.patch_stride[self.stage],             num_channels=config.num_...

[View in documentation](modeling_cvt.py_docs.md)

### `pixel_values`

Occurrences: 22

Context: ...= nn.Dropout(dropout_rate)      def forward(self, pixel_values):         hidden_state = self.convolution_embeddi...

[View in documentation](modeling_cvt.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...   self.encoder = CvtEncoder(config)         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_cvt.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.config.num_label...

[View in documentation](modeling_cvt.py_docs.md)

### `projection_key`

Occurrences: 2

Context: ...embed_dim, embed_dim, bias=qkv_bias)         self.projection_key = nn.Linear(embed_dim, embed_dim, bias=qkv_bias) ...

[View in documentation](modeling_cvt.py_docs.md)

### `projection_method`

Occurrences: 5

Context: ...__(self, embed_dim, kernel_size, padding, stride, projection_method="dw_bn"):         super().__init__()         if p...

[View in documentation](modeling_cvt.py_docs.md)

### `projection_query`

Occurrences: 2

Context: ...hod=qkv_projection_method         )          self.projection_query = nn.Linear(embed_dim, embed_dim, bias=qkv_bias) ...

[View in documentation](modeling_cvt.py_docs.md)

### `projection_value`

Occurrences: 2

Context: ...embed_dim, embed_dim, bias=qkv_bias)         self.projection_value = nn.Linear(embed_dim, embed_dim, bias=qkv_bias) ...

[View in documentation](modeling_cvt.py_docs.md)

### `qkv_bias`

Occurrences: 10

Context: ...stride_kv,         qkv_projection_method,         qkv_bias,         attention_drop_rate,         with_cls_to...

[View in documentation](modeling_cvt.py_docs.md)

### `qkv_projection_method`

Occurrences: 11

Context: ..._kv,         stride_q,         stride_kv,         qkv_projection_method,         qkv_bias,         attention_drop_rate,  ...

[View in documentation](modeling_cvt.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_cvt.py_docs.md)

### `rearrange_for_multi_head_attention`

Occurrences: 4

Context: ...ropout = nn.Dropout(attention_drop_rate)      def rearrange_for_multi_head_attention(self, hidden_state):         batch_size, hidden_s...

[View in documentation](modeling_cvt.py_docs.md)

### `return_dict`

Occurrences: 16

Context: ...d(self, pixel_values, output_hidden_states=False, return_dict=True):         all_hidden_states = () if output_h...

[View in documentation](modeling_cvt.py_docs.md)

### `self_attention_output`

Occurrences: 2

Context: ...rward(self, hidden_state, height, width):         self_attention_output = self.attention(             self.layernorm_befo...

[View in documentation](modeling_cvt.py_docs.md)

### `self_output`

Occurrences: 2

Context: ...rward(self, hidden_state, height, width):         self_output = self.attention(hidden_state, height, width)    ...

[View in documentation](modeling_cvt.py_docs.md)

### `sequence_output`

Occurrences: 11

Context: ...       return_dict=return_dict,         )         sequence_output = encoder_outputs[0]          if not return_dict:...

[View in documentation](modeling_cvt.py_docs.md)

### `sequence_output_mean`

Occurrences: 2

Context: ...output = self.layernorm(sequence_output)          sequence_output_mean = sequence_output.mean(dim=1)         logits = se...

[View in documentation](modeling_cvt.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_cvt.py_docs.md)

### `stage_idx`

Occurrences: 2

Context: ...      self.stages = nn.ModuleList([])         for stage_idx in range(len(config.depth)):             self.sta...

[View in documentation](modeling_cvt.py_docs.md)

### `stage_module`

Occurrences: 2

Context: ..._values          cls_token = None         for _, (stage_module) in enumerate(self.stages):             hidden_st...

[View in documentation](modeling_cvt.py_docs.md)

### `stride_kv`

Occurrences: 9

Context: ..._q,         padding_kv,         stride_q,         stride_kv,         qkv_projection_method,         qkv_bias,...

[View in documentation](modeling_cvt.py_docs.md)

### `stride_q`

Occurrences: 8

Context: ...e,         padding_q,         padding_kv,         stride_q,         stride_kv,         qkv_projection_method...

[View in documentation](modeling_cvt.py_docs.md)

### `torch`

Occurrences: 30

Context: ...aclass from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_cvt.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_cvt.py_docs.md)

### `transformers.models.beit.modeling_beit.BeitDropPath`

Occurrences: 1

Context: ...* random_tensor     return output   # Copied from transformers.models.beit.modeling_beit.BeitDropPath class CvtDropPath(nn.Module):     """Drop paths (...

[View in documentation](modeling_cvt.py_docs.md)

### `transformers.models.beit.modeling_beit.drop_path`

Occurrences: 1

Context: ...e[torch.FloatTensor, ...]] = None   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_cvt.py_docs.md)

### `trunc_normal_`

Occurrences: 2

Context: ...module, (nn.Linear, nn.Conv2d)):             init.trunc_normal_(module.weight, mean=0.0, std=self.config.initiali...

[View in documentation](modeling_cvt.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ctions.abc from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_cvt.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if pixel_values is None:             rai...

[View in documentation](modeling_cvt.py_docs.md)

### `with_cls_token`

Occurrences: 10

Context: ...   qkv_bias,         attention_drop_rate,         with_cls_token=True,         **kwargs,     ):         super().__...

[View in documentation](modeling_cvt.py_docs.md)

